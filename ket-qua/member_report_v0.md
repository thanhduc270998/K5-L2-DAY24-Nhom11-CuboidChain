# Báo cáo điểm yếu v0 · Nhóm 11 (K5-L2)

- **Nguồn:** `ket-qua/audit_log_r1.csv` (**157 dòng** lỗi thực đo: 85 dòng lượt 2 + 72 dòng lượt 3) và `ket-qua/audit_report_r1.json` (**81 lỗi tác giả duy nhất** sau khử trùng ID, **70 lỗi còn tồn sau K1**, **2 lỗi do K1 gây thêm**).
- **Cơ sở đo lường chung:** Tỷ lệ lỗi tác giả trên **10 hộp** thuộc bản `_T` (`so_loi / so_hop_T × 10`), dùng chung một định nghĩa và đơn vị cho cả Vòng 1 và Vòng 2.

---

## Bảng 1 · Mã lỗi × Tác giả (`nguon_loi = T`, khử trùng theo `box_id`)

| Tác giả | Phần việc | Số hộp `_T` | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `TV1` | `L1` | 76 | 6 | 4 | 0 | 0 | 1 | 1 | 0 | 4 | **16** |
| `TV2` | `L2` | 76 | 0 | 5 | 0 | 1 | 0 | 5 | 0 | 1 | **12** |
| `TV3` | `L3` | 83 | 1 | 6 | 2 | 7 | 0 | 4 | 2 | 6 | **28** |
| `TV4` | `L4` | 105 | 2 | 9 | 0 | 1 | 1 | 2 | 0 | 5 | **20** |
| `TV5` | `L5` | 36 | 1 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | **5** |
| **Tổng** | **L1–L5** | **376** | **10** | **24** | **2** | **9** | **2** | **16** | **2** | **16** | **81** |

*(Ghi chú: 73 dòng còn lại trong `audit_log_r1.csv` có `nguon_loi = PL` từ pre-label chưa sửa, 2 dòng có `nguon_loi = K1`, và 1 cặp trùng `(s03f23, #8666, E2, T)` giữa lượt 2–3 được `audit_report.py` tự khử trùng.)*

---

## Bảng 2 · Lỗi bị bỏ lọt & gây thêm × Người kiểm K1 (K1 bỏ, K2 mới bắt ở lượt 3)

| Người kiểm K1 | Phần việc kiểm | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng bỏ lọt | Gây thêm (`nguon_loi=K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `TV1` | `L5` | 3 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | **7** | **0** |
| `TV2` | `L1` | 4 | 3 | 0 | 0 | 0 | 3 | 0 | 2 | **12** | **0** |
| `TV3` | `L2` | 2 | 6 | 0 | 1 | 0 | 2 | 0 | 1 | **12** | **1** (`s03f07 #5730 E3`) |
| `TV4` | `L3` | 3 | 4 | 1 | 3 | 0 | 5 | 1 | 4 | **21** | **0** |
| `TV5` | `L4` | 0 | 10 | 0 | 0 | 2 | 1 | 0 | 5 | **18** | **1** (`s03f18 #8572 E2`) |
| **Tổng** | **L1–L5** | **12** | **25** | **1** | **4** | **2** | **13** | **1** | **12** | **70** | **2** |

---

## Mỗi người một điểm yếu, một hành động đo được & mục tiêu Vòng 2

| Thành viên | Điểm yếu chính ở Vòng 1 (có số) | Chỉ số Vòng 1 (lỗi/10 hộp) | Hành động đo được ở Vòng 2 | Mục tiêu Vòng 2 |
| --- | --- | ---: | --- | ---: |
| `TV1` | Lỗi `E1` ngược đầu chiếm **6/16** lỗi tác giả (`L1`: 6 lỗi / 76 hộp `_T`) | `0,79` | Đối chiếu `cam01`/`cam09` cho mọi xe `> 20 m` và xử lý 100% cờ `R_HEADING_FLOW` trước khi lưu. | `≤ 0,15` (`E1` tác giả / 10 hộp) |
| `TV2` | Lỗi `E6` hộp ma hàng rào chiếm **5/12** lỗi tác giả (`L2`: 5 lỗi / 76 hộp `_T`) | `0,66` | Soi `cam07`/`cam08` dọc hàng rào mép phải theo `DX-01` và chạy cổng `R_WALL_HEDGE` trước khi chuyền. | `≤ 0,15` (`E6` tác giả / 10 hộp) |
| `TV3` | Lỗi `E4` sai lớp xe tải/van chiếm **7/28** lỗi tác giả (`L3`: 7 lỗi / 83 hộp `_T`); K1 gây thêm 1 `E3` | `0,84` | Kiểm camera & cờ `R_VAN_HEIGHT` cho mọi xe nóc `> 1,85 m` theo `DX-02`; rà `R_SIZE` trước khi lưu. | `≤ 0,20` (`E4` tác giả / 10 hộp) |
| `TV4` | Lỗi `E2` sai đáy `z` chiếm **9/20** lỗi tác giả (`L4`: 9 lỗi / 105 hộp `_T`) | `0,86` | Kiểm góc Side cho toàn bộ hộp ngã tư, dời cả hộp đạt `|dz| ≤ 0,20 m` và qua cổng `R_DAY`. | `≤ 0,20` (`E2` tác giả / 10 hộp) |
| `TV5` | Lỗi `E6` hộp ma dải phân cách/BRT chiếm **4/5** lỗi tác giả (`L5`: 4 lỗi / 36 hộp `_T`); K1 bỏ lọt 10 `E2` | `1,11` | Soi `cam05`/`cam06`/`cam07` xóa sạch hộp ma cây xanh/vách BRT theo `DX-01` và qua cổng `checks.py`. | `≤ 0,30` (`E6` tác giả / 10 hộp) |

---

## Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc đã gửi (`ket-qua/cr_form.csv`)

| Mã lỗi | Số lần (R1) | Quy tắc v0 gây mơ hồ / cần siết | Mã đề xuất (`cr_form.csv`) | Trạng thái |
| --- | ---: | --- | --- | --- |
| `E6` (hàng rào/BRT) | 33 | `[R-N11-02]` chưa nêu tiêu chí loại trừ hộp ma dải cây xanh, tường tôn, vách kính BRT | `DX-01` | `da_duyet` |
| `E4` / `E3` (van/tải) | 13 / 3 | `[R-N11-05]` cần rõ tiêu chí van chở hàng kín (`h ≥ 1,85 m`) và xe tải thùng hở ôm cả thùng | `DX-02` | `da_duyet` |
| `E6` (xe đạp sau cây) | 3 | `[R-N11-02]` ca `Cyclist` sau bụi cây ở `> 35 m` khó tách cụm điểm | `DX-03` | `cho_duyet` |
| `E3` (Đơn đổi YC A) | 3 | `[R-N11-06]` siết dung sai kích thước `≤ 30 m` xuống `±5%` (Car/Truck/Bus) & `±10%` (Ped/Cyc) | `DX-04` | `da_duyet` |

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình và chất lượng nhãn ở Vòng 2, **không dùng để xếp hạng thành viên**.

