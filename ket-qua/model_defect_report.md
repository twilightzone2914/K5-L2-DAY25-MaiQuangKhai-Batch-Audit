# Báo cáo lỗi model · Nhóm N15

## 1. Tóm tắt

Qua kiểm định 6 lô pre-label PointPillars, nhóm phát hiện 3 lô có lỗi cả lô rõ rệt đã được sửa sạch bằng `fix_lot.py`: `lo6` bị nâng độ cao toàn lô (`L-Z`, `dz = -0,5 m`), `lo3` bị ngược hướng `180°` trên toàn bộ `Cyclist` (`L-YAW`, `dyaw = 3,141593`), và `lo4` bị thu nhỏ `Car` `0,85×` (`L-SIZE`, `scale_lwh = 1,1765`). Lô `lo5` sạch ở cấp độ cả lô (`L-NONE`), chỉ có lỗi lẻ (`E2`, `E4`, `E6`). Hai lô `lo1` (`L-Z` trên `Cyclist` `+0,444 m`, `L-XY` `0,29–0,31 m`) và `lo2` (`L-XY` `Car` `0,481 m`) mới chỉ xóa box ma hoặc giữ nguyên để theo dõi; kết quả kiểm định Vòng 3 của `P3` cho thấy box vẫn chưa ôm trọn xe và chưa chạm đất nên cần xem xét kỹ ở bước QC/quyết định T6.

## 2. Lỗi theo class × khoảng cách × batch

*(Số lượng `box bị gắn cờ / tổng số box` trong phạm vi `≤ 50 m`, nguồn `ket-qua/flags.csv` trước sửa.)*

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 10/29 | 22/55 | 24/57 | `ket-qua/flags.csv` (trước sửa) |
| lo1 | Cyclist | 7/9 | 23/35 | 8/25 | `ket-qua/flags.csv` (trước sửa) |
| lo1 | Pedestrian | 0/1 | 2/3 | 4/5 | `ket-qua/flags.csv` (trước sửa) |
| lo2 | Car | 1/17 | 3/17 | 4/27 | `ket-qua/flags.csv` (trước sửa) |
| lo2 | Truck | 0/3 | 1/3 | 0/2 | `ket-qua/flags.csv` (trước sửa) |
| lo2 | Bus | 0/0 | 0/0 | 1/2 | `ket-qua/flags.csv` (trước sửa) |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 | `ket-qua/flags.csv` (trước sửa) |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 | `ket-qua/flags.csv` (trước sửa) |
| lo3 | Car | 4/31 | 6/43 | 23/64 | `ket-qua/flags.csv` (trước sửa) |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 | `ket-qua/flags.csv` (trước sửa) |
| lo3 | Pedestrian | 0/0 | 1/3 | 2/4 | `ket-qua/flags.csv` (trước sửa) |
| lo4 | Car | 17/28 | 24/51 | 24/56 | `ket-qua/flags.csv` (trước sửa) |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 | `ket-qua/flags.csv` (trước sửa) |
| lo4 | Pedestrian | 0/0 | 0/2 | 2/3 | `ket-qua/flags.csv` (trước sửa) |
| lo5 | Car | 8/29 | 17/36 | 16/58 | `ket-qua/flags.csv` (trước sửa) |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 | `ket-qua/flags.csv` (trước sửa) |
| lo5 | Pedestrian | 2/2 | 3/6 | 2/2 | `ket-qua/flags.csv` (trước sửa) |
| lo6 | Car | 29/32 | 32/51 | 32/45 | `ket-qua/flags.csv` (trước sửa) |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 | `ket-qua/flags.csv` (trước sửa) |
| lo6 | Pedestrian | 0/0 | 2/3 | 2/2 | `ket-qua/flags.csv` (trước sửa) |

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | `model` / `quy trình` | `Cyclist` bị nâng đáy (`median_ground_gap = +0,444 m`), cả `Car` và `Cyclist` đều có `shift_xy ≈ 0,30 m`, kèm box ma `E6` (`s03f49:p3`, `s01f59:p39`); Vòng 3 `s01f59:p15` và `s03f49:p6` vẫn không ôm trọn xe và không chạm đất. |
| lo2 | `cảm biến` / `model` | `Car` có `shift_xy = 0,481 m` (`dx = +0,461 m`), hiệu ứng chữ L LiDAR làm tâm điểm lệch về mặt gần cảm biến; Vòng 3 `s05f28:p31` và `s04f12:p9` vẫn không ôm trọn xe và chưa chạm đất. |
| lo3 | `quy trình` | Toàn bộ `38` `Cyclist` bị đảo ngược yaw `180°` (`7/17 = 41,2%` cặp lệch `> 135°` so với `Car` trong `8 m`), xác nhận tại `s01f33:p9` và `s03f14:p17`; sau `--dyaw 3.141593` giảm còn `17,6%` (`L-NONE`). |
| lo4 | `quy trình` | Toàn bộ `135` `Car` bị thu nhỏ `0,85×` (`median = 3,54 × 1,49 × 1,27 m`, `0%` đạt Bảng 4.3), xác nhận tại `s03f52:p31` và `s04f27:p7`; sau `--scale-lwh 1.1765 --keep-base` tăng lên `64%` đạt Bảng 4.3. |
| lo5 | `model` | Không có lỗi cả lô (`L-NONE`), chỉ xuất hiện lỗi cố hữu của PointPillars: box ma bụi cây `E6` (`s05f19:p19`, `s05f19:p31`), nhầm class `E4` (`s04f58:p19`), sai kích thước/độ cao lẻ (`s04f13:p17`, `s05f19:p26`). |
| lo6 | `quy trình` | Toàn bộ `192` box bị dịch lên `+0,5 m` (`Car median_base = -1,23 m`, `ground_gap = +0,527 m`), xác nhận tại `s03f57:p16`; sau `dz = -0,5` đáy `Car` về `-1,73 m` (`gap = +0,018 m`). |

## 4. So với Day 24

- **Ở Day 24 (và T1 `s02f46`):** Lỗi chủ yếu là sai sót từng box của người gán hoặc model trên từng frame đơn lẻ: box ma trong bụi cây (`p6, p7, p9, p10`), box chìm ít điểm (`p8`), thiếu vật thật (`E5`, 1 box), box hơi lơ lửng (`p4`), nên phải rà từng box một.
- **Ở Day 25:** Ngoài các lỗi cố hữu lặp lại của PointPillars (`E6` vẽ nhầm vào bụi cây ven đường, `E2` lơ lửng ở khoảng cách xa `30–50 m`, `E5` bỏ sót `Pedestrian`/`Cyclist` xa, hiệu ứng chữ L của LiDAR), xuất hiện các **lỗi hệ thống cấp độ cả lô** (`L-Z` ở `lo6`, `L-YAW` ở `lo3`, `L-SIZE` ở `lo4`) do sai tham số quy trình/hậu xử lý. Các lỗi này chỉ cần phát hiện bằng thống kê cả lô + mở 2–3 box xác nhận rồi sửa hàng loạt bằng một phép biến đổi.

## 5. Chưa xem

- **`Bus` (`n = 2`) và `Truck` (`n = 8`) ở `lo2`:** Số mẫu quá nhỏ (riêng `Bus` chỉ có ở `30–50 m`) nên chưa đủ mở rộng kiểm tra từng xe ở T4.
- **`Pedestrian` vùng xa `30–50 m` và các box `> 50 m`:** Ở `lo1`, `lo2`, `lo4`, `lo6` chỉ có `2–5` box `Pedestrian` ở vùng xa; các box `> 50 m` nằm ngoài phạm vi QC nên chưa kiểm tra trực tiếp trên CVAT.
- **Tỷ lệ thiếu box (`E5`) toàn bộ 6 lô:** Script tự động chỉ đo được trên các box model đã sinh ra, không đếm được vật thật bị model bỏ sót nếu không mở từng frame trên camera.
