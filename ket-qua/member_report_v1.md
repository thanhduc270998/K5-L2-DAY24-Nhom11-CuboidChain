# Báo cáo điểm yếu v1 · Nhóm 11 (K5-L2)

- **Nguồn:**
  - Vòng 1: `ket-qua/audit_log_r1.csv` (**157 dòng**), `ket-qua/audit_report_r1.json` (**81 lỗi tác giả duy nhất**, **70 bỏ lọt sau K1**, **2 K1 gây thêm**).
  - Vòng 2: `ket-qua/audit_log_r2.csv` (**19 dòng**, trong đó **18/19 = 94,7%** bị cổng `checks.py` v1 gắn cờ; 1 dòng còn lại là `E5` thiếu xe buýt `#9501`), `ket-qua/audit_report_r2.json` (**16 lỗi tác giả duy nhất**, **5 bỏ lọt sau K1**, **0 K1 gây thêm**).
- **Lưu ý thay đổi bối cảnh giữa hai vòng:** Vòng 2 áp dụng `guideline_v1.md` (thêm `DX-01`, `DX-02` và siết dung sai kích thước `≤ 30 m` theo `DX-04` Đơn A), dùng cổng QC `checks.py` v1 trước mỗi lượt chuyền và **hoán đổi K1/K2** theo `ket-qua/schedule_r2.csv` (`L1: TV3/TV2`, `L2: TV4/TV3`, `L3: TV5/TV4`, `L4: TV1/TV5`, `L5: TV2/TV1`). Số hộp bản `_T` thay đổi từ `376` (R1) xuống `345` (R2) do đã xóa sạch hộp ma vòng 1, nên chỉ số cá nhân được chuẩn hóa trên cùng đơn vị **lỗi tác giả / 10 hộp `_T`**.

---

## Bảng 1 · Mã lỗi × Tác giả Vòng 2 (`nguon_loi = T`, theo `audit_report_r2.json`)

| Tác giả | Phần việc | Số hộp `_T` (R2) | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng R2 | So với R1 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `TV1` | `L1` | 71 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | **2** | 16 → 2 (−87,5%) |
| `TV2` | `L2` | 69 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 2 | **5** | 12 → 5 (−58,3%) |
| `TV3` | `L3` | 74 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 2 | **5** | 28 → 5 (−82,1%) |
| `TV4` | `L4` | 104 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | **3** | 20 → 3 (−85,0%) |
| `TV5` | `L5` | 27 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | **1** | 5 → 1 (−80,0%) |
| **Tổng** | **L1–L5** | **345** | **0** | **4** | **4** | **1** | **0** | **1** | **0** | **6** | **16** | **81 → 16 (−80,2%)** |

*(3 dòng còn lại của `audit_log_r2.csv` có `nguon_loi = PL`: `#8627` `E1`, `#4993` `E2`, `#9501` `E5`.)*

---

## Bảng 2 · Lỗi bị bỏ lọt & gây thêm × Người kiểm K1 Vòng 2 (đã đổi cặp K1/K2)

| Người kiểm K1 | Phần việc kiểm R2 (R1) | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Bỏ lọt R2 (R1) | Gây thêm R2 (R1) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `TV1` | `L4` (R1: `L5`) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** (7) | **0** (0) |
| `TV2` | `L5` (R1: `L1`) | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | **2** (12) | **0** (0) |
| `TV3` | `L1` (R1: `L2`) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** (12) | **0** (1) |
| `TV4` | `L2` (R1: `L3`) | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | **2** (21) | **0** (0) |
| `TV5` | `L3` (R1: `L4`) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** (18) | **0** (1) |
| **Tổng** | **L1–L5** | **0** | **1** | **1** | **0** | **1** | **0** | **0** | **2** | **5** (70) | **0** (2) |

---

## Bảng 3 · Đối chiếu mục tiêu cải thiện từng thành viên (công thức Rubric 7 điểm)

Công thức chuẩn: $\text{Tỷ lệ đạt} = \operatorname{clamp}\!\left(\frac{\text{R2} - \text{R1}}{\text{Mục tiêu} - \text{R1}},\, 0,\, 1\right)$ trên cùng đơn vị **lỗi tác giả / 10 hộp `_T`**.

| Thành viên | Chỉ số theo dõi (đơn vị: lỗi/10 hộp) | Vòng 1 (tử/mẫu) | Mục tiêu R2 | Kết quả Vòng 2 (tử/mẫu) | Tỷ lệ đạt mục tiêu |
| --- | --- | ---: | ---: | ---: | ---: |
| `TV1` | `E1` tác giả / 10 hộp (`L1`) | `0,79` (`6/76`) | `0,15` | **`0,00`** (`0/71`) | **100,0%** (`1,000`) |
| `TV2` | `E6` tác giả / 10 hộp (`L2`) | `0,66` (`5/76`) | `0,15` | **`0,00`** (`0/69`) | **100,0%** (`1,000`) |
| `TV3` | `E4` tác giả / 10 hộp (`L3`) | `0,84` (`7/83`) | `0,20` | **`0,14`** (`1/74`) | **100,0%** (`1,000`) |
| `TV4` | `E2` tác giả / 10 hộp (`L4`) | `0,86` (`9/105`) | `0,20` | **`0,10`** (`1/104`) | **100,0%** (`1,000`) |
| `TV5` | `E6` tác giả / 10 hộp (`L5`) | `1,11` (`4/36`) | `0,30` | **`0,37`** (`1/27`) | **91,4%** (`0,914`) |
| **Trung bình nhóm** | **5 thành viên** | — | — | — | **98,3%** (`6,88 / 7,00` điểm) |

---

## Ba kết luận có số liệu sau Vòng 2
1. **Lỗi tác giả giảm 80,2% (từ `81` xuống `16` lỗi) và lỗi bỏ lọt sau K1 giảm 92,9% (từ `70` xuống `5` lỗi):** nhờ kết hợp tiêu chí rõ của `guideline_v1.md` (`DX-01`, `DX-02`, `DX-04`) và cổng QC bắt buộc bằng `checks.py` v1 (bắt trực tiếp `18/18 = 100%` lỗi có hộp ở Vòng 2).
2. **Xóa sạch lỗi kiểm quá tay (`nguon_loi = K1` giảm từ `2` về `0`):** sau khi `TV3` và `TV5` áp dụng quy trình chạy `R_SIZE` / `R_DAY` trước khi lưu, không còn ca K1 sửa đúng thành sai nào phát sinh ở lượt 3 Vòng 2.
3. **Điểm còn cần chú ý sau khi siết `DX-04` và đổi cặp K1/K2:** lỗi `E3` tăng tương đối trong cơ cấu vòng 2 (`4/19 = 21,1%`) do ngưỡng mới `±5%` trong `≤ 30 m`; đồng thời `E5` (xe buýt `#9501` ở `34,4 m`) là lỗi duy nhất lọt qua cổng script (`co_bi_script_co = khong`), khẳng định quét frame bằng mắt vẫn không thể thay thế.

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình, **không dùng để xếp hạng thành viên**.

