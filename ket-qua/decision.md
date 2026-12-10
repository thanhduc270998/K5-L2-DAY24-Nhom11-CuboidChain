# Biên bản Nghiệm thu QC 5 & Quyết định Lô · Nhóm 11 (K5-L2)

## 1. Thông tin lô đã khóa (`v1`)

| Hạng mục | Giá trị đã đối chiếu |
| --- | --- |
| **Mã lô và nhóm** | `DAY24-NHOM11-S03` · Nhóm 11 (`K5-L2`) |
| **Task / job & manifest** | CVAT local `L1:#41`, `L2:#36`, `L3:#15`, `L4:#23`, `L5:#28` · Manifest `schedule_r2.csv` (`SHA256 = 713f11adaacf6f422f1ea0b606f10df13891434a6dd0cbb3bdd80f28bbace356`) |
| **Bộ snapshot `v1` đã khóa** | `ket-qua/snapshots/r2_L1_K2.csv` → `r2_L5_K2.csv` (**345 cuboid** `≤ 50 m`: `272 Car`, `40 Cyclist`, `23 Truck`, `7 Pedestrian`, `3 Bus`) |
| **Mã băm SHA256 bộ `v1`** | `a69c97eeab6fb141498fc389f257c7160e2b3e51fd89d13ea6ddb1a8dfb88430` |
| **Phiên bản guideline** | `ket-qua/guideline_v1.md` (`DX-01`, `DX-02`, `DX-04` đã duyệt; `DX-03` chờ duyệt) |
| **Tổng số frame trong lô** | `30` frame (`s03f00`–`s03f29`) |
| **Đối chiếu phiên bản & phạm vi** | Đã đối chiếu (`scope = yes`, `logs = yes`) |
| **Người ký (QA lead)** | `TV4` · Trần Trọng Hoàng Vũ (QA lead) |

---

## 2. Kết quả kiểm tra Mẫu Cuboid (`ket-qua/qc5.csv`)

- **Phương pháp bốc mẫu:** Lấy mẫu ngẫu nhiên phân tầng cố định **`seed = 2411`** trên toàn bộ `345` cuboid `≤ 50 m` của bản khóa `v1` (`13` cuboid/phần việc × `5` phần việc = **`65` cuboid duy nhất**).
- **Kiểm tra hạn ngạch:**
  - Tổng cuboid duy nhất: **`65`** (yêu cầu `≥ 60` → **Đạt**)
  - Phần việc ít mẫu nhất (`minPart`): **`13`** (`L1=13, L2=13, L3=13, L4=13, L5=13`, yêu cầu `≥ 10` → **Đạt**)
  - Cuboid trong frame bẫy/khó (`s03f16, s03f18–21, s03f28–29`): **`19`** (yêu cầu `≥ 6` → **Đạt**)
  - Độ phủ lớp `Truck`/`Bus` & dải `30–50 m`: **`9`** (`7 Truck` + `2 Bus`: `#9502`, `#9503`) và **`25` cuboid** ở `30–50 m` (`coverage = yes` → **Đạt**)

| Chỉ số mẫu cuboid | Kết quả (`n = 65`) | Ngưỡng QC 5 |
| --- | ---: | --- |
| Lỗi nặng (`severeBoxes`) | **0** | `0` (`> 0` → Rework) |
| Lỗi chính (`majorBoxes`) | **0** (`0,0%`; **Wilson 95% CI: `0,0–5,6%`**) | `≤ 5%` (`> 5%` → Rework) |
| Lỗi nhẹ (`minorBoxes`) | **0** | Ghi nhận theo dõi |
| Cuboid chờ phân xử (`pendingBoxes`) | **1** (`QC-55`: `L5 · s03f24 #4963`, `Cyclist`, `37,1 m`) | `0` (`> 0` → Hold) |

---

## 3. Kết quả Quét Frame tìm `E5` (`ket-qua/qc5-frames.csv`)

- **Danh sách chốt trước (`5` frame, `1` frame/phần việc, ưu tiên frame thưa & frame khó):** `s03f03` (`L1`), `s03f11` (`L2`), `s03f16` (`L3`), `s03f21` (`L4`), `s03f29` (`L5`).
- **Kết quả quét (`scanned = 5/5`, `frameCoverage = yes`):**
  - Số frame có `E5` xác minh: **`0/5` frame đã quét** (`severeE5 = 0`, `majorE5 = 0`, `pendingE5 = 0`).
  - Toàn bộ vật trọng yếu trong 5 frame quét (xe MPV `#9101` ở `s03f03`, xe tải thùng hở `#2479` ở `s03f16`, người đi bộ `#9402` ở `s03f21`, xe buýt 12 m `#9503` ở `s03f29`) đều đã được gán đủ hộp ở bản `v1`.

---

## 4. Quyết định chính thức (khớp hàm `decide()` của `docs/qc5.html`)

> ### **QUYẾT ĐỊNH: HOLD · Có ca chờ phân xử.**
> *Kết quả xuất từ luật `docs/qc5.html`:* `Hold · Có ca chờ phân xử. Lỗi chính trong mẫu: 0/65 (0%) (khoảng tin cậy 95%: 0–5,6%). Frame có E5 xác minh: 0/5 frame đã quét.`

### Căn cứ & hành động tiếp theo để chuyển sang `Release`
1. **Không kích hoạt `Rework`:** Không có lỗi nặng trong mẫu cuboid (`0/65`), không có `E5` nặng (`0/5` frame), tỷ lệ lỗi chính `0/65 = 0,0% ≤ 5%` (với lưu ý thống kê khoảng tin cậy Wilson 95% là `0,0–5,6%` ở cỡ mẫu `n = 65`).
2. **Lý do giữ `Hold`:** Mẫu ngẫu nhiên bốc trúng ca **`QC-55`** (`L5 · s03f24 #4963`, `Cyclist` sau hàng cây dải phân cách tại `37,1 m`, `27` điểm LiDAR, `dz = +0,00 m`) thuộc phạm vi đề xuất **`DX-03`** đang ở trạng thái **`cho_duyet`** trong `ket-qua/cr_form.csv`, nên bắt buộc đánh dấu `ambiguous_pending = yes` theo mục 8.4–8.5.
3. **Điều kiện giải tỏa `Hold` → `Release`:** Xin Coach phân xử chính thức `DX-03` (giữ `v0` xác nhận giữ hộp `#4963` hoặc duyệt loại trừ `> 35 m` sau hàng cây) rồi cập nhật trạng thái phân xử của `QC-55` và ký xác nhận lại mà không cần làm lại toàn lô.

---
**Người ký xác nhận:** `TV4` · Trần Trọng Hoàng Vũ (QA lead) · **Đơn vị:** Nhóm 11 (`K5-L2`)

