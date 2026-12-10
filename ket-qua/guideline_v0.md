# Guideline Gán Nhãn 3D Cuboid · v0 (Nhóm 11 · K5-L2)

- **Phiên bản:** `v0` · **Phụ trách:** `TV1` (Guideline owner) · **Áp dụng:** Dây chuyền Vòng 1 (`L1`–`L5`)
- **Phạm vi & quy ước:** Dữ liệu VF, chế độ **Shape** từng frame (không track/nội suy), cuboid thẳng đứng (`rx = ry = 0`), bán kính ngang tâm hộp **`≤ 50 m`**. Hệ trục: `+x` trái, `+y` sau, `+z` lên; `yaw` tính từ `+x` ngược chiều kim đồng hồ (rad).

## 1. Năm lớp cố định & khung kích thước Bảng 4.3 (m, dung sai v0 ±15%)

| Lớp | Dài `l` (m) | Rộng `w` (m) | Cao `h` (m) | Phạm vi nhận diện nhanh |
| --- | --- | --- | --- | --- |
| `Car` | `3,8 – 5,3` | `1,7 – 2,1` | `1,4 – 2,1` | Sedan, hatchback, SUV, MPV chở khách |
| `Truck` | `2,0 – 16,0` | `1,5 – 2,6` | `0,8 – 4,1` | Xe tải, xe bán tải có thùng hàng hở, xe van chở hàng kín |
| `Bus` | `10,0 – 18,5` | `2,5 – 3,1` | `3,0 – 3,5` | Xe buýt / xe khách thân dài |
| `Cyclist` | `1,6 – 3,5` | `0,5 – 1,5` | `1,4 – 2,0` | 1 hộp bao cả người đang ngồi lái và xe hai bánh |
| `Pedestrian` | `0,3 – 0,9` | `0,3 – 0,9` | `0,9 – 1,95` | Người đi bộ, đứng, hoặc đang dắt xe chân chạm đất |

## 2. Bộ quy tắc đo được (Rule ID)

| Rule ID | Chủ đề | Tiêu chí bắt buộc & ngưỡng đo |
| --- | --- | --- |
| `[R-N11-01]` | Che khuất (`occluded`) | Đặt `occluded=1` khi **≥ 20%** thân vật bị che; `occluded=0` khi **< 15%** (dải 15–20% ghi chú camera). Giữ nguyên kích thước thật, không cắt cụt hộp theo phần lộ. |
| `[R-N11-02]` | Thưa điểm & hộp ma | Gán mọi vật trong `≤ 50 m` có **≥ 5 điểm LiDAR** trong hộp (hoặc thấy rõ trên camera dù bị che). Xóa hộp `< 5` điểm không có vật trên camera hoặc chỉ chứa mặt đường/tường/cây. |
| `[R-N11-03]` | Hướng đầu xe (`yaw`) | Mũi tên `+x` chỉ về đầu vật (đối chiếu đèn pha/đèn hậu/kính lái trên camera; xe đỗ theo đầu xe). Đạt chuẩn khi lệch **`≤ 30°`**; `30°–90°` là `E1` chính; **`> 90°`** (ngược đầu) là `E1` nặng. |
| `[R-N11-04]` | Đáy chạm mặt đường | Kiểm trên view Side: khoảng hở/chìm giữa đáy hộp (`z - h/2`) và hàng điểm mặt đường **`≤ 0,30 m`** (ưu tiên tinh chỉnh `≤ 0,20 m`). Chỉnh bằng cách dời **cả hộp**, không kéo riêng cạnh đáy. |
| `[R-N11-05]` | Ranh giới lớp | Bán tải thùng hở & van chở hàng → `Truck`; SUV/MPV chở khách → `Car`; xe khách dài `≥ 10 m` → `Bus`. Người ngồi lái xe hai bánh → `Cyclist`; người dắt xe → `Pedestrian`. |
| `[R-N11-06]` | Kích thước, tâm & trùng | Các cạnh `l, w, h` lệch **`≤ 15%`** so với vật và trong Bảng 4.3 `±15%`. Tâm hộp khớp cụm điểm (lệch mắt `≤ 0,30 m`, mục tiêu `BEV-IoU ≥ 0,70`). Không chồng 2 hộp cùng vật (`BEV-IoU > 0,30`). |

## 3. Bảng mã lỗi chung (`E1`–`E8`) cho nhật ký kiểm

| Mã | Lỗi | Tiêu chí nhận ra | Mức mặc định | Rule liên quan |
| --- | --- | --- | --- | --- |
| `E1` | Sai hướng | Lệch `> 90°` = ngược đầu (`nang`); lệch `30°–90°` (`chinh`) | `nang` / `chinh` | `[R-N11-03]` |
| `E2` | Sai đáy `z` | Đáy hộp lơ lửng hoặc chìm `> 0,30 m` so với mặt đường | `chinh` | `[R-N11-04]` |
| `E3` | Sai kích thước | `l`, `w` hoặc `h` lệch `> 15%` hoặc ngoài Bảng 4.3 `±15%` | `chinh` | `[R-N11-06]` |
| `E4` | Sai lớp | Gán nhầm lớp (`Pedestrian ↔ Cyclist` là `nang`; cặp khác là `chinh`) | `nang` / `chinh` | `[R-N11-05]` |
| `E5` | Thiếu vật | Vật đủ điều kiện trong `≤ 50 m` chưa có hộp (`≤ 30 m`: `nang`; `30–50 m`: `chinh`) | `nang` / `chinh` | `[R-N11-02]` |
| `E6` | Hộp ma / trùng | Không có vật thật (`< 5` điểm, nền/cây/tường) hoặc 2 hộp chồng cùng 1 vật | `chinh` | `[R-N11-02]`, `[R-N11-06]` |
| `E7` | Lệch tâm | Mắt thường lệch `> 0,30 m` so với cụm điểm (khi so Gold: `BEV-IoU ∈ [0,50; 0,70)`) | `chinh` | `[R-N11-06]` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai quy tắc che khuất 15–20% | `nhe` | `[R-N11-01]` |

> **Kỷ luật thay đổi & ca mơ hồ:** Mọi đề xuất sửa quy tắc phải ghi vào `cr_form.csv` và chỉ áp dụng sau khi Coach duyệt (`da_duyet`). Ca mơ hồ ghi rõ bằng chứng camera/LiDAR và chuyển phân xử (không tự ý đổi quy tắc bằng miệng).

