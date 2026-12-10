# Guideline Gán Nhãn 3D Cuboid · v1 (Nhóm 11 · K5-L2)

- **Phiên bản:** `v1` (cập nhật từ `v0` sau T5 & Đơn đổi yêu cầu A phút 145) · **Phụ trách:** `TV1` (Guideline owner) · **Áp dụng:** Dây chuyền Vòng 2 (`L1`–`L5`, lịch `schedule_r2.csv`) và nghiệm thu QC 5.
- **Phạm vi & quy ước:** Dữ liệu VF, cuboid **Shape** thẳng đứng (`rx = ry = 0`). Giữ kiểm toàn cục trong **`≤ 50 m`** để nghiệm thu QC 5 và đối chiếu Gold; áp dụng **ngưỡng kích thước siết chặt** trong **`≤ 30 m`** theo `DX-04`.

## Changelog (`v0 → v1`, chỉ áp dụng CR `da_duyet`)

| Mã CR | Rule ID cập nhật | Tóm tắt thay đổi đã áp dụng vào `v1` | Trạng thái |
| --- | --- | --- | --- |
| `DX-01` | `[R-N11-02]` | Bổ sung tiêu chí xóa hộp ma trên dải cây xanh, tường tôn, vách/cột nhà chờ BRT ngay cả khi số điểm `≥ 5`. | `da_duyet` · Đã áp dụng |
| `DX-02` | `[R-N11-05]` | Chuẩn hóa nhận diện `Truck` cho xe van chở hàng kín (`h ≥ 1,85 m`, không kính khách) và xe tải thùng hở phải ôm trọn cabin + thùng hàng. | `da_duyet` · Đã áp dụng |
| `DX-04` | `[R-N11-06]` | **Đơn đổi yêu cầu A:** Trong `≤ 30 m`, siết dung sai kích thước xuống **`±5%` (`Car`/`Truck`/`Bus`)** và **`±10%` (`Pedestrian`/`Cyclist`)**. | `da_duyet` · Đã áp dụng |
| `DX-03` | `[R-N11-02]` | *Chưa duyệt (`cho_duyet`) — **không áp dụng**, giữ nguyên quy tắc `v0` cho ca `> 35 m` sau hàng cây (đánh dấu `ambiguous_pending=yes` nếu lọt vào mẫu QC).* | `cho_duyet` · Giữ `v0` |

## 1. Năm lớp cố định & ngưỡng kích thước Bảng 4.3 (`v1`)

| Lớp | Dài `l` (m) | Rộng `w` (m) | Cao `h` (m) | Dung sai `≤ 30 m` (`DX-04`) | Dung sai `30–50 m` |
| --- | --- | --- | --- | :---: | :---: |
| `Car` | `3,8 – 5,3` | `1,7 – 2,1` | `1,4 – 2,1` | `±5%` | `±15%` |
| `Truck` | `2,0 – 16,0` | `1,5 – 2,6` | `0,8 – 4,1` | `±5%` | `±15%` |
| `Bus` | `10,0 – 18,5` | `2,5 – 3,1` | `3,0 – 3,5` | `±5%` | `±15%` |
| `Cyclist` | `1,6 – 3,5` | `0,5 – 1,5` | `1,4 – 2,0` | `±10%` | `±15%` |
| `Pedestrian` | `0,3 – 0,9` | `0,3 – 0,9` | `0,9 – 1,95` | `±10%` | `±15%` |

## 2. Bộ quy tắc đo được (`v1`)

| Rule ID | Chủ đề | Tiêu chí bắt buộc & ngưỡng đo (`v1`) |
| --- | --- | --- |
| `[R-N11-01]` | Che khuất (`occluded`) | Đặt `occluded=1` khi **≥ 20%** thân vật bị che; `occluded=0` khi **< 15%**. Giữ đủ kích thước thật, không cắt cụt hộp. |
| `[R-N11-02]` | Thưa điểm & hộp ma *(cập nhật `DX-01`)* | Gán mọi vật trong `≤ 50 m` có **≥ 5 điểm** (hoặc thấy rõ trên camera). **Xóa ngay mọi hộp ma** đặt lên dải cây xanh, tường tôn, hàng rào trắng, mặt tiền hoặc vách/cột kính trạm BRT dù có `≥ 5` điểm (xác minh `cam05`–`cam08` + cổng `R_WALL_HEDGE`). |
| `[R-N11-03]` | Hướng đầu xe (`yaw`) | Mũi tên `+x` chỉ đúng đầu vật (đối chiếu đèn/kính lái trên `cam01`/`cam09`). Lệch `≤ 30°` đạt; `30°–90°` (`E1` chính); **`> 90°`** (`E1` nặng). |
| `[R-N11-04]` | Đáy chạm mặt đường | Kiểm trên góc Side: `|bottom - road_ground_z| ≤ 0,30 m` (mục tiêu tinh chỉnh vòng 2 **`≤ 0,20 m`**). Dời cả hộp, không kéo riêng cạnh đáy. |
| `[R-N11-05]` | Ranh giới lớp *(cập nhật `DX-02`)* | Xe tải thùng hở (ôm trọn cả cabin + thùng) và xe van chở hàng kín (`h ≥ 1,85 m`, không kính khách, ví dụ van Huolala) → **`Truck`**; SUV/MPV chở khách → `Car`; xe buýt dài `≥ 10 m` → `Bus`; người lái xe hai bánh → `Cyclist`; người đi bộ/dắt xe → `Pedestrian`. |
| `[R-N11-06]` | Kích thước, tâm & cổng QC *(cập nhật `DX-04`)* | Trong `≤ 30 m`, `l, w, h` phải nằm trong Bảng 4.3 `±5%` (`Car`/`Truck`/`Bus`) hoặc `±10%` (`Pedestrian`/`Cyclist`). Không chồng hộp (`BEV-IoU > 0,30`). **Cổng QC bắt buộc:** trước khi chuyền lượt ở Vòng 2 phải chạy `ket-qua/checks.py` và xử lý sạch cờ hoặc ghi lý do giữ lại. |

## 3. Mã lỗi & nhật ký Vòng 2
Giữ nguyên 8 mã lỗi `E1`–`E8` như `v0`. Nhật ký `ket-qua/audit_log_r2.csv` bổ sung cột `co_bi_script_co` (`co`/`khong`) để đo hiệu quả cổng QC.

