# Phiên làm việc · Day 24

- **Mã nhóm:** Nhom11
- **Lớp:** K5-L2
- **Số thành viên (N):** 5 (30 frame, chia thành 5 phần việc `L1`–`L5`, mỗi phần việc 6 frame)
- **SEED (Coach cấp):** AC-_MUFc (Coach bảo chỉ cần lấy 30 frame khác nhau là được, còn mã này dựa vào day 14)
- **SHA256 danh sách frame:** `713f11adaacf6f422f1ea0b606f10df13891434a6dd0cbb3bdd80f28bbace356`

## Thành viên và vai phụ trách cố định

| Thứ tự | Mã vai | Họ và tên           | MSSV        | Phần việc (T) | Vai phụ trách cả buổi                                                         |
| ------ | ------ | ------------------- | ----------- | ------------- | ----------------------------------------------------------------------------- |
| 1      | TV1    | Trương Thành Đức    | 2A202603034 | L1            | Guideline owner (`guideline_v0.md`, `guideline_v1.md`, `cr_form.csv`)         |
| 2      | TV2    | Phạm Đức Việt       | 2A202603265 | L2            | Audit lead (`audit_log_r1.csv`, `audit_log_r2.csv`, `member_report_v0/v1.md`) |
| 3      | TV3    | Nguyễn Phương Nga   | 2A202603335 | L3            | Script lead (`checks.py`, `script_report.md`)                                 |
| 4      | TV4    | Trần Trọng Hoàng Vũ | 2A202603261 | L4            | QA lead (`qc5.csv`, `qc5-frames.csv`, `decision.md`/`qc5.pdf`)                |
| 5      | TV5    | Nguyễn Thái Đức     | 2A202603293 | L5            | Điều phối lịch chuyền, đồng hồ, kiểm tên tệp và snapshot                      |

## Bảng phần việc và lịch chuyền vòng 1 (`schedule.csv`)

| Phần việc | 6 mã frame (Coach cấp)                      | Task ID (CVAT local) | T (Lượt 1) | K1 (Lượt 2) | K2 (Lượt 3) |
| --------- | ------------------------------------------- | -------------------- | ---------- | ----------- | ----------- |
| L1        | `s03f00 s03f01 s03f02 s03f03 s03f04 s03f05` | 41                   | TV1        | TV2         | TV3         |
| L2        | `s03f06 s03f07 s03f08 s03f09 s03f10 s03f11` | 36                   | TV2        | TV3         | TV4         |
| L3        | `s03f12 s03f13 s03f14 s03f15 s03f16 s03f17` | 15                   | TV3        | TV4         | TV5         |
| L4        | `s03f18 s03f19 s03f20 s03f21 s03f22 s03f23` | 23                   | TV4        | TV5         | TV1         |
| L5        | `s03f24 s03f25 s03f26 s03f27 s03f28 s03f29` | 28                   | TV5        | TV1         | TV2         |

## Thay đổi lịch chuyền vòng 2 (`schedule_r2.csv`)

- **Thời điểm cập nhật:** phút 145 (sau đơn đổi yêu cầu của Coach).
- **Quy tắc đổi lịch:** Giữ nguyên tác giả `T` và 6 frame của từng phần việc, **đổi chỗ `K1` và `K2`** (`python scripts/session.py local/frames.txt TV1 TV2 TV3 TV4 TV5 --round 2 --out ket-qua/schedule_r2.csv`).

| Phần việc | T (Lượt 1) | K1 vòng 2 (Lượt 2) | K2 vòng 2 (Lượt 3) |
| --------- | ---------- | ------------------ | ------------------ |
| L1        | TV1        | TV3                | TV2                |
| L2        | TV2        | TV4                | TV3                |
| L3        | TV3        | TV5                | TV4                |
| L4        | TV4        | TV1                | TV5                |
| L5        | TV5        | TV2                | TV1                |
