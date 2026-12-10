# Báo cáo Script Kiểm Lỗi (`checks.py`) · Nhóm 11 (K5-L2)

- **Phụ trách:** `TV3` · Nguyễn Phương Nga (Script lead)
- **Tệp script:** `ket-qua/checks.py` (**9 luật** = 3 luật starter + 6 luật mới của nhóm, thuần hình học LiDAR & ngữ cảnh frame)
- **Công cụ đo:** `scripts/script_eval.py` chạy trên đủ **10 snapshot trước lượt kiểm** (`r1_L1..L5_T.csv` nối với lượt 2, `r1_L1..L5_K1.csv` nối với lượt 3; **không** đo trên `_K2`).

---

## 1. Danh sách 9 luật trong `ket-qua/checks.py`

| Luật | Nguồn | Mã lỗi | Nguyên lý hình học / ngữ cảnh |
| --- | --- | --- | --- |
| `R_DAY` | Starter | `E2` | So đáy hộp (`z - h/2`) với `ground_z(box)` vòng quanh hộp (`±4 m`), gắn cờ khi `|dz| > 0,30 m`. |
| `R_SIZE` | Starter | `E3` | Kiểm tra `l, w, h` nằm trong khung Bảng 4.3 `±15%` (vòng 2 siết thêm trong `≤ 30 m` theo `DX-04`). |
| `R_PTS` | Starter | `E6` | Gắn cờ khi số điểm LiDAR trong hộp `< 5`. |
| `R_WALL_HEDGE` | Nhóm 11 | `E6` | Bắt hộp ma ego (`dist < 2,2 m`), hộp lơ lửng trên kết cấu/trạm BRT (`bottom > g + 0,65 m`), hoặc hộp nằm trên hàng rào/bụi cây liên tục có ≥ 18 điểm nối tiếp ở **cả hai đầu** trước/sau hộp. |
| `R_OVERLAP` | Nhóm 11 | `E6` | Tính `BEV-IoU` chính xác bằng thuật toán cắt đa giác Sutherland–Hodgman giữa các cặp hộp cùng frame, gắn cờ khi `BEV-IoU > 0,30`. |
| `R_HEADING_FLOW` | Nhóm 11 | `E1` | Kiểm tra (a) lệch trục chính PCA 2D `> 32°` với cụm điểm dài (`λ1/λ2 ≥ 4`, `n ≥ 40`) và (b) ngược chiều `> 120°` so với đa số (≥ 2/3, ≥ 2) xe cùng hành lang (`|Δv| ≤ 5,5 m`, bán kính `28 m`). |
| `R_VAN_HEIGHT` | Nhóm 11 | `E4` | Bắt xe van/tải chở hàng bị gán nhầm `Car` (`z_98 - ground ≥ 1,88 m`, loại trừ tường/hàng rào) và người đi bộ bị gán nhầm `Cyclist` (độ trải dọc `< 0,95 m`). |
| `R_CENTER_OVERFLOW` | Nhóm 11 | `E7` | Bắt hộp cắt cụt/lệch tâm có ≥ 150 điểm trên mặt đất trồi ra ngoài **một đầu duy nhất** (`0,25–2,20 m`) trong khi đầu đối diện trống `< 15` điểm và không có hộp lân cận. |
| `R_OCCLUDED_RAY` | Nhóm 11 | `E8` | Chiếu cung góc từ tâm LiDAR `(0,0)` qua các hộp gần hơn; gắn cờ khi `occluded=0` nhưng tỷ lệ che khuất góc `≥ 50%` trong `≤ 32 m`. |

---

## 2. Kết quả đo Vòng 1 (`ket-qua/script_eval_r1.json`)

- **So với starter 3 luật** (`recall = 56/152 = 36,8%`, `precision_toi_thieu = 56/116 = 48,3%`), bộ **9 luật** nâng **recall tổng lên `112/152 = 73,7%`** (gấp đôi starter), `precision_toi_thieu = 112/319 = 35,1%`.
- **Dòng ngoài mẫu đo (`audit_ngoai_mau`):** `5` dòng `E5` (thiếu vật, không có `box_id` trong snapshot trước sửa; `152/152 = 100%` dòng có hộp đều khớp đúng snapshot).

### 2.1 Theo mã lỗi (mỗi lỗi chỉ đếm 1 lần)

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) |
| --- | ---: | ---: | ---: | --- | --- |
| `E1` | 31 | 44 | 21 | **67,7%** (`21/31`) | 47,7% (`21/44`) |
| `E2` | 54 | 111 | 54 | **100,0%** (`54/54`) | 48,6% (`54/111`) |
| `E3` | 3 | 4 | 2 | **66,7%** (`2/3`) | 50,0% (`2/4`) |
| `E4` | 13 | 37 | 5 | **38,5%** (`5/13`) | 13,5% (`5/37`) |
| `E6` | 33 | 33 | 13 | **39,4%** (`13/33`) | 39,4% (`13/33`) |
| `E7` | 2 | 10 | 1 | **50,0%** (`1/2`) | 10,0% (`1/10`) |
| `E8` | 16 | 80 | 16 | **100,0%** (`16/16`) | 20,0% (`16/80`) |
| **Tổng** | **152** | **319** | **112** | **73,7%** (`112/152`) | **35,1%** (`112/319`) |

### 2.2 Theo từng luật

| Luật | Số cờ | Khớp | Precision tối thiểu (tử/mẫu) | Ghi chú |
| --- | ---: | ---: | --- | --- |
| `R_DAY` | 111 | 54 | 48,6% (`54/111`) | Cờ `khop=0` chủ yếu là lỗi K1 bỏ lọt ở `_T` (K2 mới ghi ở `_K1`) và 2 ca tường che đất `#4623/#4648`. |
| `R_HEADING_FLOW` | 44 | 21 | 47,7% (`21/44`) | Luật mới bắt tốt nhất nhóm lỗi nặng `E1` trên đường 1 chiều `L1`–`L3`. |
| `R_WALL_HEDGE` | 32 | 13 | 40,6% (`13/32`) | Bắt trúng các hộp ma hàng rào xanh & dải phân cách; bỏ sót vài hộp ma ở biên xa mật độ điểm thưa. |
| `R_SIZE` | 4 | 2 | 50,0% (`2/4`) | Bắt đúng lỗi K1 sửa hỏng `#5730` và xe tải cắt cụt `#2479` (cờ trên `_T` của `#2479` chưa khớp vì K1 bỏ lọt). |
| `R_OCCLUDED_RAY` | 80 | 16 | 20,0% (`16/80`) | Recall 100%, nhưng gắn cờ cả các xe xếp hàng xa bị che góc LiDAR dù người kiểm chỉ sửa ca rõ. |
| `R_VAN_HEIGHT` | 37 | 5 | 13,5% (`5/37`) | Bắt đúng xe van Huolala `#2419`, `#2428`, `#5794`, nhưng hay nhầm với SUV/MPV chở khách cao ~1,9 m. |
| `R_CENTER_OVERFLOW` | 10 | 1 | 10,0% (`1/10`) | Bắt đúng xe tải thùng hở cắt cụt `#2479` (`s03f16`), cờ nhầm trên hộp ma cạnh tường (`#5758`, `#5772`). |
| `R_PTS` | 1 | 0 | 0,0% (`0/1`) | Bắt hộp `#8601` ở `r1_L4_K1.csv` do chưa hạ đáy sau khi xoay; không có ca `< 5` điểm thật nào sót đến K1. |
| `R_OVERLAP` | 0 | 0 | `null` (`0/0`) | `null` vì mẫu số bằng `0` (dữ liệu vòng 1 không có cặp hộp trùng `BEV-IoU > 0,30`). Xem ca tự tạo ở Mục 4. |

---

## 3. Phân tích cờ đúng và cờ nhầm (đã xác minh qua `scripts/bev_viz.py`)

### 3.1 Ba ví dụ cờ đúng tiêu biểu (`khop_audit = 1`)
1. **`r1_L1_T.csv · s03f01 #4623 · E1 / R_HEADING_FLOW`:** Xe con làn trái cách 33,4 m có `yaw = 92°` ngược 180° so với dòng xe cùng hành lang (`~270°`); kiểm trên `bev_viz` và `cam01` xác nhận lỗi ngược đầu nặng.
2. **`r1_L2_K1.csv · s03f08 #5761 · E6 / R_WALL_HEDGE`:** Hộp `Car` đặt trên hàng rào cây xanh mép phải (`x = -6,19 m`), có `45` điểm kéo dài phía trước và `143` điểm phía sau trong hành lang thân hộp → xác minh `cam08` là hộp ma.
3. **`r1_L3_K1.csv · s03f16 #2479 · E3 / R_SIZE` & `E7 / R_CENTER_OVERFLOW`:** Xe tải thùng hở bị PointPillars cắt cụt chỉ ôm cabin (`l = 2,95 m < 3,23 m`) để lộ toàn bộ thùng hàng hàng trăm điểm LiDAR phía sau hộp; cả hai luật cùng bắt chính xác.

### 3.2 Hai ví dụ cờ nhầm tiêu biểu (`khop_audit = 0`, đã mở `bev_viz`)
1. **`r1_L1_T.csv · s03f01 #4623 · E2 / R_DAY` (và `s03f03 #4648`):** Mở `ket-qua/bev/r1_L1_T/s03f01_4623.png` thấy đường nét đứt `mặt đất ≈ +0,22 m` cao hơn hẳn nóc xe! Nguyên nhân: bức tường rào tôn bên cạnh che tia LiDAR xuống mặt đường quanh `33,4 m`, làm `ground_z()` bốc nhầm phân vị 5% trên đỉnh tường → báo `dz = -2,35 m` dù đáy hộp (`-2,13 m`) thực tế sát nền đường (`-2,03 m`). **Hành động ở v1:** lọc điểm tường `z > -0,8 m` trong `rule_day`.
2. **`r1_L1_K1.csv · s03f03 #9101 · E4 / R_VAN_HEIGHT`:** Xe MPV chở khách màu bạc (`h = 1,85 m`, nóc điểm cao `1,89 m`) bị `R_VAN_HEIGHT` gắn cờ nghi `Truck`, nhưng `cam08` xác nhận là xe chở khách có hàng kính bên → phải giữ `Car`. Đây là lý do cờ `E4` chỉ dùng để cảnh báo kiểm camera, không tự đổi lớp.

*(Lưu ý thêm về cận dưới precision: nhiều cờ `khop_audit = 0` trên `_T` như `r1_L3_T.csv s03f16 #2479 (E3)` hay `r1_L2_T.csv s03f11 #5794 (E2, E4)` thực chất là **lỗi thật** mà K1 bỏ lọt và K2 mới bắt ở lượt 3 — chứng minh script phát hiện sớm hơn 1 lượt kiểm.)*

---

## 4. Minh họa luật mới bằng ca tự tạo (tách riêng ngoài số đo thực)

Vì tập snapshot vòng 1 không có cặp cuboid trùng nhau (`R_OVERLAP` có `co = 0`, `precision = null`), nhóm dựng ca kiểm thử tổng hợp ngoài dữ liệu VF (`ground = -1,75 m`, 600 điểm thân xe tại `x = 10,0 m, y = 0,0 m`):
- Hộp `syn1` (`x=10,0, y=0,0, l=4,4, w=1,8`) và hộp trùng lệch nhẹ `syn2` (`x=10,5, y=0,2, l=4,4, w=1,8`) có **`BEV-IoU = 0,65 > 0,30`** → `rule_overlap` trả về `['E6']` cho cả `syn1` và `syn2`.
- Hộp tách rời `syn3` (`x=-12,0, y=5,0`) không giao nhau → `rule_overlap` trả về `[]`.

---

## 5. Cập nhật `checks.py` v1 & Kết quả Cổng QC Vòng 2 (`ket-qua/script_eval_r2.json`)

### 5.1 Thay đổi giữa `checks.py` v0 → v1 (theo `DX-01`, `DX-02`, `DX-04` và kết quả `bev_viz`)
1. **`R_DAY`:** Chuyển sang dùng `road_ground_z()` (lọc bỏ đỉnh tường `z > -0,8 m`), loại hoàn toàn cờ nhầm trên `#4623` và `#4648`.
2. **`R_SIZE` (`DX-04` Đơn A):** Siết dung sai trong `≤ 30 m` xuống **`±5%`** (`Car`/`Truck`/`Bus`) và **`±10%`** (`Pedestrian`/`Cyclist`); giữ `±15%` ở dải `30–50 m`.
3. **`R_WALL_HEDGE` (`DX-01`):** Bổ sung điều kiện xóa hộp ma kết cấu trên cao (`z > 0,25 m`) và hộp có `< 3` điểm trên mặt đất (`ag_cnt < 3`).

### 5.2 Kết quả đo Vòng 2 (`10` snapshot `r2_L1..L5_T/K1.csv`, `ket-qua/audit_log_r2.csv`)
- **Tổng hợp:** `audit_so_duoc = 18`, `audit_ngoai_mau = {"E5": 1}` (`#9501` xe buýt ở `34,4 m`), `khop = 18`, `co = 71`, **Recall = `18/18 = 100,0%`**, **Precision tối thiểu = `18/71 = 25,4%`**.
- **Tỷ lệ bắt qua cổng QC trong `audit_log_r2.csv`:** `18/19` dòng có `co_bi_script_co = co` (`94,7%`), chỉ duy nhất `1` dòng `E5` (`khong`).

| Mã lỗi | Audit R2 | Số cờ R2 | Khớp R2 | Recall R2 (tử/mẫu) | Precision tối thiểu R2 (tử/mẫu) |
| --- | ---: | ---: | ---: | --- | --- |
| `E1` | 1 | 9 | 1 | **100,0%** (`1/1`) | 11,1% (`1/9`) |
| `E2` | 5 | 9 | 5 | **100,0%** (`5/5`) | 55,6% (`5/9`) |
| `E3` | 4 | 5 | 4 | **100,0%** (`4/4`) | **80,0%** (`4/5`) |
| `E4` | 1 | 25 | 1 | **100,0%** (`1/1`) | 4,0% (`1/25`) |
| `E6` | 1 | 11 | 1 | **100,0%** (`1/1`) | 9,1% (`1/11`) |
| `E7` | 0 | 4 | 0 | `null` (`0/0`, không có lỗi E7 trong R2) | 0,0% (`0/4`) |
| `E8` | 6 | 8 | 6 | **100,0%** (`6/6`) | **75,0%** (`6/8`) |
| **Tổng** | **18** | **71** | **18** | **100,0%** (`18/18`) | **25,4%** (`18/71`) |

### 5.3 Theo dõi số cờ qua Cổng QC trên bản cuối `v1` (`r2_L1..L5_K2.csv`)
- Số cờ giảm liên tục qua từng lượt chuyền: `T` (`43` cờ) → `K1` (`28` cờ) → `K2` (`24` cờ giữ lại có lý do xác minh).
- Cụ thể **24 cờ giữ lại** ở bản `v1` (`L1: 1`, `L2: 2`, `L3: 2`, `L4: 19`, `L5: 0`) đã được rà soát bằng camera và ghi rõ lý do không sửa:
  - `12` cờ `R_VAN_HEIGHT`: xe SUV/MPV chở khách cao `1,88–2,00 m` (có hàng kính hành khách, ví dụ `#9101`, `#8581`, `#8621`, `#8633`, `#8635`), xác nhận đúng lớp `Car`.
  - `4` cờ `R_HEADING_FLOW`: xe đang rẽ tại ngã tư lớn (`#8576`, `#8599`) hoặc ít xe cùng làn trong `28 m` (`#5786`, `#5797`), xác nhận đúng hướng trên `cam06`/`cam09`.
  - `4` cờ `R_WALL_HEDGE` & `1` cờ `R_DAY` (`#8601`, `#8605`, `#8646`, `#8651`): xe thật ở ngã tư có tường/dốc đường hoặc xe lân cận sát cạnh tạo điểm nối đuôi.
  - `2` cờ `R_CENTER_OVERFLOW` (`#2455`, `#2492`): xe đứng sát sau xe khác trong làn trái (`< 2,2 m`) nên điểm xe sau lọt vào vùng kiểm tra kéo dài.
  - `1` cờ `R_PTS` (`#8627`, `s03f20`, `36,8 m`): xe thật ở xa bị xe phía trước che khuất một phần trên LiDAR nhưng thấy rõ trên `cam09`.
