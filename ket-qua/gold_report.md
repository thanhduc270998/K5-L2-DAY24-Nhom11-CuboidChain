# Báo cáo Đối chiếu Gold ẩn & Chuyển tiếp Dây chuyền · Nhóm 11 (K5-L2)

- **Bộ snapshot `v1` khóa nộp đối chiếu Gold:** `ket-qua/snapshots/r2_L1_K2.csv` → `r2_L5_K2.csv` (**345 cuboid** trên `30` frame `s03f00`–`s03f29`)
- **Mã băm SHA256 bộ `v1`:** `a69c97eeab6fb141498fc389f257c7160e2b3e51fd89d13ea6ddb1a8dfb88430`
- **Lưu ý trung thực dữ liệu:** Theo `RULES.md` và `SUBMISSION.md`, nhãn Gold ẩn chỉ do Coach nắm giữ và chiếu tại phút 200 (T8). Các ô có nhãn `[CHỜ COACH CHIẾU T8]` dưới đây được giữ trống có chủ đích để điền đúng số từ bảng Coach công bố, **không tự ước lượng hay bịa số Gold**.

---

## 1. Bảng kết quả đối chiếu Gold ẩn (điền từ bảng Coach chiếu ở T8)

| Lớp | Số hộp `v1` (`r2_K2`) | Số hộp Gold | F1 (`BEV-IoU ≥ 0,50`) | Ghi chú E7 (`0,50 ≤ IoU < 0,70`) |
| --- | ---: | ---: | ---: | --- |
| `Car` | 272 | `[CHỜ COACH CHIẾU T8]` | `[CHỜ COACH CHIẾU T8]` | `[CHỜ COACH CHIẾU T8]` |
| `Cyclist` | 40 | `[CHỜ COACH CHIẾU T8]` | `[CHỜ COACH CHIẾU T8]` | `[CHỜ COACH CHIẾU T8]` |
| `Truck` | 23 | `[CHỜ COACH CHIẾU T8]` | `[CHỜ COACH CHIẾU T8]` | `[CHỜ COACH CHIẾU T8]` |
| `Pedestrian` | 7 | `[CHỜ COACH CHIẾU T8]` | `[CHỜ COACH CHIẾU T8]` | `[CHỜ COACH CHIẾU T8]` |
| `Bus` | 3 | `[CHỜ COACH CHIẾU T8]` | `[CHỜ COACH CHIẾU T8]` | `[CHỜ COACH CHIẾU T8]` |
| **Tổng / F1 có trọng số** | **345** | `[CHỜ COACH CHIẾU T8]` | `[CHỜ COACH CHIẾU T8]` | — |

| Chỉ số hình học & chuyển tiếp theo Gold | Kết quả từ bảng Coach chiếu | Ngưỡng điểm tối đa (`RUBRIC.md`) |
| --- | --- | --- |
| Số ca ngược đầu (`yaw` lệch `> 90°`) | `[CHỜ COACH CHIẾU T8]` | `0` ca (`4/4` điểm) |
| Sai số đáy trung bình (`m`) | `[CHỜ COACH CHIẾU T8]` | `≤ 0,20 m` |
| Sai số kích thước tương đối trung bình (`%`) | `[CHỜ COACH CHIẾU T8]` | `≤ 15%` |
| Chuyển tiếp `T → K1` / `K1 → K2`: Bắt thật (`sai → đúng`) | `[CHỜ COACH CHIẾU T8]` | — |
| Chuyển tiếp `T → K1` / `K1 → K2`: Gây thêm (`đúng → sai`) | `[CHỜ COACH CHIẾU T8]` | — |
| Chuyển tiếp `T → K1` / `K1 → K2`: Bỏ lọt (`sai → sai`) | `[CHỜ COACH CHIẾU T8]` | — |

---

## 2. Số liệu tự kiểm thực đo trước khi mở Gold (`r0 → v0 → v1`)

| Phần việc | `r0` (Pre-label) | `v0` (`r1_K2`) | `v1` (`r2_K2`) | Giữ nguyên (`kept`) | Sửa (`edited`) | Xóa (`deleted`) | Thêm (`added`) | Chi phí sửa (`r0→v1`) | Tiết kiệm |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `L1` (`s03f00–05`) | 78 | 71 | 71 | 44 | 26 | 8 | 1 | `16,4` | **76,9%** |
| `L2` (`s03f06–11`) | 84 | 69 | 69 | 43 | 26 | 15 | 0 | `17,5` | **74,6%** |
| `L3` (`s03f12–17`) | 87 | 74 | 74 | 46 | 25 | 16 | 3 | `20,3` | **72,6%** |
| `L4` (`s03f18–23`) | 107 | 104 | 104 | 77 | 23 | 7 | 4 | `17,6` | **83,1%** |
| `L5` (`s03f24–29`) | 40 | 30 | 27 | 14 | 10 | 16 | 3 | `12,8` | **52,6%** |
| **Toàn nhóm (30 frame)** | **396** | **348** | **345** | **224** | **110** | **62** | **11** | **`84,6`** | **75,5%** |

- **Biến động số hộp trong `≤ 30 m` vs `30–50 m`:** `r0` (`288` trong `≤ 30 m` + `108` ngoài `30 m`) → `v1` (`245` trong `≤ 30 m` + `100` ngoài `30 m`). Mức giảm `-43` hộp trong `≤ 30 m` đến từ việc xóa sạch hộp ma hàng rào cây xanh, dải phân cách và vách kính trạm BRT (`E6`), bù lại bằng thêm mới `Bus` (`#9502`, `#9503`), `Truck` (`#9301`), `Car` (`#9101`, `#9401`) và `Pedestrian` (`#9402`).
- **Hiệu suất gán & kiểm:** `345` cuboid hoàn thành trong `85` phút (`45′` T3 + `40′` T6) = **`243,5` cuboid/giờ** cả nhóm (**`48,7` cuboid/giờ/người**).

---

## 3. Ba nhận xét có số liệu từ nhật ký, snapshot và dấu hiệu rủi ro khi so Gold

1. **Rủi ro tồn đọng sau `v1` tập trung ở dải `30–50 m` và ca chờ phân xử `DX-03`:** Trong `345` cuboid của `v1`, có **`100` hộp (`29,0%`)** nằm ở dải `30–50 m` thưa điểm và **`1` ca chờ phân xử** đã ghi trong QC 5 (`QC-55 · s03f24 #4963`, `Cyclist` sau hàng cây ở `37,1 m`), kèm `1` hộp xa bị che khuất mạnh (`s03f20 #8627` ở `36,8 m`, cờ `R_PTS`). Sau khi Coach chiếu Gold, nhóm sẽ đối chiếu ngay các ca này xem là lỗi sót hình học `E7` hay sai số ranh giới lớp.
2. **Thao tác kiểm quá tay gây thêm lỗi (`đúng → sai`) và cách phòng tránh:** Nhật ký Vòng 1 ghi nhận **`2/72` dòng lượt 3 (`2,8%`)** có `nguon_loi = K1` do K1 sửa hỏng hộp đúng: `TV3` kéo nhầm cạnh bên thu hẹp chiều rộng xe `s03f07 #5730` xuống `1,32 m` (`E3`) và `TV5` nâng nhầm cả hộp `s03f18 #8572` cao thêm `+0,46 m` (`E2`). Ở Vòng 2, nhờ bắt buộc chạy cổng `ket-qua/checks.py` (`R_SIZE`, `R_DAY`) trước khi lưu và chuyền lượt, số ca K1 gây thêm lỗi đã giảm về **`0/5` (`0,0%`)**.
3. **Đồng thuận cao giữa 3 lượt không bảo đảm đúng (bài học về lỗi thừa hưởng từ pre-label):** Có **`187/345` hộp (`54,2%`)** giữ nguyên toàn bộ 7 tham số hình học + lớp + `occluded` từ `r0` đến tận `r2_K2` (cả T, K1, K2 không ai sửa). Đặc biệt, nhóm đã lọc trước **`10+` ca đồng thuận ở cự ly `> 30 m`** dễ ẩn lỗi lệch tâm `E7` hoặc sai hướng/lớp từ PointPillars (ví dụ `s03f00 #4609` ở `33,4 m` có tâm điểm lệch ngang `v_mid = -0,53 m`, `s03f09 #5775` ở `49,3 m` chỉ có `31` điểm, `s03f12 #2424` ở `48,4 m`). Khi Coach mở Gold ở T8, nhóm sẽ kiểm tra trực tiếp nhóm `187` hộp "không ai sửa" này để tách bạch đồng thuận nội bộ (IAA) với độ đúng thực tế.

