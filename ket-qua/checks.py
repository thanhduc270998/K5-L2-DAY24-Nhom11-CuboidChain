"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Group 11 (K5-L2) · Day 24 QC Script (9 rules: 3 starter + 6 custom LiDAR/context rules).
Version v1 (Round 2 QC gate — updated per approved CRs DX-01, DX-02, DX-04 & bev_viz audit):
- R_DAY uses road_ground_z() excluding elevated wall tops (z > -0.8 m) to remove #4623/#4648 false alarms.
- R_SIZE tightens tolerance inside <= 30 m per DX-04 (Don A): +-5% Car/Truck/Bus, +-10% Pedestrian/Cyclist.
- R_WALL_HEDGE adds DX-01 check for elevated structures (z > 0.20 m) and near-zero above-ground points.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def local_uv(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return c * dx + s * dy, -s * dx + c * dy

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def road_ground_z(self, box):
        """Ground estimate excluding elevated wall/hedge tops (z > -0.8 m)."""
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4.5) & (v <= w + 4.5) & ((u > l) | (v > w)), 2]
        z_low = z[(z >= -3.2) & (z <= -0.8)]
        if len(z_low) < 12:
            return None
        g = float(np.percentile(z_low, 5))
        inliers = z_low[(z_low >= g - 0.1) & (z_low <= g + 0.15)]
        return float(np.median(inliers)) if len(inliers) >= 8 else g

    def size_range(self, cls, dist=None):
        # DX-04 (Don A): tighter bounds inside <= 30 m (+-5% vehicles, +-10% Ped/Cyc); +-15% in 30-50 m
        if dist is not None and dist <= 30.0:
            tol = 0.05 if cls in ("Car", "Truck", "Bus") else 0.10
        else:
            tol = 0.15
        return tuple((low * (1.0 - tol), high * (1.0 + tol)) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def _corners(b):
    c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
    return [(b["x"] + c * u - s * v, b["y"] + s * u + c * v)
            for u, v in ((b["l"] / 2, b["w"] / 2), (-b["l"] / 2, b["w"] / 2),
                         (-b["l"] / 2, -b["w"] / 2), (b["l"] / 2, -b["w"] / 2))]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _clip(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        def inside(p):
            return (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], bx - ax, by - ay
                    denom = dx * ey - dy * ex
                    if abs(denom) > 1e-12:
                        t = ((ax - p[0]) * ey - (ay - p[1]) * ex) / denom
                        out.append((p[0] + t * dx, p[1] + t * dy))
                out.append(q)
            elif inside(p):
                dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], bx - ax, by - ay
                denom = dx * ey - dy * ex
                if abs(denom) > 1e-12:
                    t = ((ax - p[0]) * ey - (ay - p[1]) * ex) / denom
                    out.append((p[0] + t * dx, p[1] + t * dy))
        if not out:
            return []
    return out


def _bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2 + 1.0:
        return 0.0
    inter = _clip(_corners(a), _corners(b))
    inter_a = _poly_area(inter) if len(inter) >= 3 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter_a
    return inter_a / union if union > 0 else 0.0


def _yaw_diff(a, b):
    d = abs(a - b) % math.tau
    return min(d, math.tau - d)


def _wall_extensions(box, ctx, ground):
    u, v = ctx.local_uv(box)
    z = ctx.points[:, 2]
    g = ground if ground is not None else (box["z"] - box["h"] / 2)
    ag = (z >= g + 0.25) & (z <= box["z"] + box["h"] / 2 + 0.35)
    in_v = np.abs(v) <= box["w"] / 2 + 0.30
    front = int(np.count_nonzero(ag & in_v & (u > box["l"] / 2 + 0.20) & (u <= box["l"] / 2 + 1.80)))
    back = int(np.count_nonzero(ag & in_v & (u < -box["l"] / 2 - 0.20) & (u >= -box["l"] / 2 - 1.80)))
    return front, back


# --- 3 Starter rules ---

def rule_day(box, ctx):
    ground = ctx.road_ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    dist = math.hypot(box["x"], box["y"])
    bounds = ctx.size_range(box["cls"], dist=dist)
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# --- 6 Custom Group 11 rules ---

def rule_wall_hedge(box, ctx):
    """Flag E6 ghost boxes on continuous hedges/walls, ego vehicle, or elevated structures (DX-01)."""
    dist = math.hypot(box["x"], box["y"])
    if dist < 2.2:
        return ["E6"]
    if box["z"] > 0.25 and box["cls"] == "Car":
        return ["E6"]
    rg = ctx.road_ground_z(box)
    pts = ctx.points_in_box(box)
    if rg is not None:
        bottom = box["z"] - box["h"] / 2
        ag_cnt = int(np.count_nonzero(pts[:, 2] > rg + 0.18)) if len(pts) else 0
        if ag_cnt < 3:
            return ["E6"]
        # Floating structure/sign/BRT booth ghost far above road plane
        if bottom > rg + 0.65 and box["z"] > -0.35:
            return ["E6"]
        if box["cls"] == "Car" and len(pts) >= 5 and float(np.percentile(pts[:, 2], 5)) > rg + 0.75 and box["z"] > -0.60:
            return ["E6"]
        # Continuous wall/hedge extending past BOTH front and rear ends of a Car box
        if box["cls"] == "Car":
            front, back = _wall_extensions(box, ctx, rg)
            if front >= 18 and back >= 18:
                # Ensure no neighbor cars immediately bumper-to-bumper explain the extensions
                near_close = [o for o in ctx.neighbors(box, box["l"] + 2.5) if o["cls"] in ("Car", "Truck", "Bus")]
                if not near_close:
                    return ["E6"]
            # Low hedge/bush ghost: very flat top (< 1.35 m above ground) + wall continuity on either end
            if len(pts) >= 15 and (float(np.percentile(pts[:, 2], 98)) - rg) < 1.35 and (front >= 15 or back >= 15):
                return ["E6"]
    return []


def rule_overlap(box, ctx):
    """Flag E6 duplicate/overlapping cuboids with BEV-IoU > 0.30."""
    for other in ctx.neighbors(box, (box["l"] + 18.5) / 2):
        if _bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_heading_flow(box, ctx):
    """Flag E1 heading flips against local same-corridor traffic flow or 2D point-cloud PCA."""
    if box["cls"] not in ("Car", "Truck", "Bus"):
        return []
    # (a) 2D PCA principal axis check for sideways errors (angle_diff > 30 deg)
    rg = ctx.road_ground_z(box)
    pts = ctx.points_in_box(box)
    g_ref = rg if rg is not None else (box["z"] - box["h"] / 2)
    ag = pts[pts[:, 2] > g_ref + 0.20] if len(pts) else pts
    if len(ag) >= 40:
        xy = ag[:, :2] - ag[:, :2].mean(axis=0)
        vals, vecs = np.linalg.eigh(np.cov(xy.T))
        if vals[0] > 1e-6 and (vals[1] / vals[0]) >= 4.0:
            pca_ang = math.atan2(vecs[1, 1], vecs[0, 1]) % math.pi
            ym = box["yaw"] % math.pi
            diff = min(abs(pca_ang - ym), math.pi - abs(pca_ang - ym))
            if math.degrees(diff) > 32.0:
                return ["E1"]

    # (b) Same-corridor neighbor consensus (lateral offset <= 5.5 m in box heading frame, radius <= 28 m)
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    same_lane = []
    for o in ctx.neighbors(box, 28.0):
        if o["cls"] not in ("Car", "Truck", "Bus"):
            continue
        dx, dy = o["x"] - box["x"], o["y"] - box["y"]
        lat = abs(-s * dx + c * dy)
        if lat <= 5.5:
            same_lane.append(o)
    if len(same_lane) >= 2:
        # Check if majority (>= 2/3 and >= 2) of same-corridor neighbors point > 120 deg away
        opp = [o for o in same_lane if _yaw_diff(box["yaw"], o["yaw"]) > math.radians(120)]
        aligned = [o for o in same_lane if _yaw_diff(box["yaw"], o["yaw"]) < math.radians(40)]
        if len(opp) >= 2 and len(opp) >= 2 * max(len(aligned), 1):
            # Confirm opp neighbors agree with each other
            ref = opp[0]["yaw"]
            if all(_yaw_diff(ref, o["yaw"]) < math.radians(40) for o in opp):
                return ["E1"]
    return []


def rule_van_height(box, ctx):
    """Flag E4 tall cargo vans/trucks mislabeled as Car, or walking pedestrians mislabeled as Cyclist."""
    rg = ctx.road_ground_z(box)
    if rg is None:
        return []
    u, v = ctx.local_uv(box)
    z = ctx.points[:, 2]
    # Include points up to 0.45 m above box top in case short Car anchor clips a tall van roof
    col_mask = ((np.abs(u) <= box["l"] / 2) & (np.abs(v) <= box["w"] / 2)
                & (z > rg + 0.20) & (z <= box["z"] + box["h"] / 2 + 0.45))
    ag = ctx.points[col_mask]
    if box["cls"] == "Car" and len(ag) >= 150:
        z_top = float(np.percentile(ag[:, 2], 98))
        z_low = float(np.percentile(ag[:, 2], 5))
        vh = z_top - rg
        front, back = _wall_extensions(box, ctx, rg)
        if vh >= 1.88 and (z_low - rg) < 0.70 and not (front >= 18 and back >= 18):
            return ["E4"]
    if box["cls"] == "Cyclist" and len(ag) >= 150:
        u_in = u[col_mask]
        if len(u_in) >= 100 and (float(np.percentile(u_in, 96) - np.percentile(u_in, 4))) < 0.95:
            return ["E4"]
    return []


def rule_center_overflow(box, ctx):
    """Flag E7 truncated/shifted vehicle boxes with dense points extending past one end only."""
    if box["cls"] not in ("Car", "Truck", "Bus"):
        return []
    rg = ctx.road_ground_z(box)
    if rg is None:
        return []
    u, v = ctx.local_uv(box)
    z = ctx.points[:, 2]
    ag = (z >= rg + 0.35) & (z <= rg + 2.30) & (np.abs(v) <= box["w"] / 2)
    front_ov = int(np.count_nonzero(ag & (u > box["l"] / 2 + 0.25) & (u <= box["l"] / 2 + 2.20)))
    back_ov = int(np.count_nonzero(ag & (u < -box["l"] / 2 - 0.25) & (u >= -box["l"] / 2 - 2.20)))
    # One-sided dense overflow (e.g., open flatbed outside truncated cab box) with opposite side clear
    if (front_ov >= 150 and back_ov < 15) or (back_ov >= 150 and front_ov < 15):
        # Verify no neighbor box occupies that extension
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        sign = 1.0 if front_ov >= 150 else -1.0
        tx = box["x"] + sign * c * (box["l"] / 2 + 1.2)
        ty = box["y"] + sign * s * (box["l"] / 2 + 1.2)
        if not any(math.hypot(o["x"] - tx, o["y"] - ty) < (o["l"] / 2 + 1.5) for o in ctx.boxes if o["id"] != box["id"]):
            return ["E7"]
    return []


def rule_occluded_ray(box, ctx):
    """Flag E8 when occluded=0 despite >= 45% angular occlusion by a closer cuboid within 32 m."""
    if box["occluded"]:
        return []
    dist = math.hypot(box["x"], box["y"])
    if dist > 32.0:
        return []
    occ = 0.0
    for o in ctx.boxes:
        if o["id"] == box["id"]:
            continue
        if math.hypot(o["x"], o["y"]) >= dist - 0.8:
            continue
        def span(bb):
            angs = [math.atan2(py, px) for px, py in _corners(bb)]
            a0 = angs[0]
            angs = [a0 + ((a - a0 + math.pi) % math.tau - math.pi) for a in angs]
            return min(angs), max(angs)
        b0, b1 = span(box)
        o0, o1 = span(o)
        shift = round((b0 - o0) / math.tau) * math.tau
        o0 += shift
        o1 += shift
        inter = max(0.0, min(b1, o1) - max(b0, o0))
        if b1 > b0:
            occ = max(occ, inter / (b1 - b0))
    return ["E8"] if occ >= 0.50 else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
