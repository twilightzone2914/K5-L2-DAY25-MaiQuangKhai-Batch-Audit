# Kế hoạch kiểm định · Nhóm N15

- **Lớp:** K5-L2 · **Thành viên:** `P1` (Mai Quang Khải), `P2` (Nguyễn Gia Huy), `P3` (Nguyễn Quốc Khánh), `P4` (Đoàn Quang Minh)
- **Thống kê đầu vào (`check_setup.py --data data --counts`):**
  - `lo1`: 6 frame, 220 box (`Car`: 142, `Cyclist`: 69, `Pedestrian`: 9)
  - `lo2`: 6 frame, 145 box (`Bus`: 4, `Car`: 82, `Cyclist`: 34, `Pedestrian`: 14, `Truck`: 11)
  - `lo3`: 6 frame, 183 box (`Car`: 138, `Cyclist`: 38, `Pedestrian`: 7)
  - `lo4`: 6 frame, 170 box (`Car`: 135, `Cyclist`: 30, `Pedestrian`: 5)
  - `lo5`: 6 frame, 182 box (`Car`: 123, `Cyclist`: 49, `Pedestrian`: 10)
  - `lo6`: 6 frame, 192 box (`Car`: 128, `Cyclist`: 59, `Pedestrian`: 5)

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

*(Lưu ý tách lỗi cố hữu của model PointPillars KITTI — xảy ra đồng đều trên cả 6 lô như `size_pad_m`, sót `Pedestrian`/`Cyclist` xa >30 m, box ma bụi cây, tách nhầm `Bus` — khỏi lỗi cài cắm của từng lô bằng cách luôn đối chiếu chéo với trung vị liên lô.)*

- **H1 (`L-Z` · Sai độ cao đáy box):** Có ít nhất một lô bị lệch cao độ toàn lô (mọi box trong một hoặc nhiều class bị nâng lên hoặc chìm xuống so với mặt đường `z ≈ -1,7 m`) do sai tham số `delta_z` / `ground_mode`. **Bác bỏ nếu** trên mọi class có `n ≥ 5`, `|median(z - h/2) - REF_BASE[class]| ≤ 0,25 m` và độ lệch trung vị so với mặt đất cục bộ `|median(base - ground_z)| ≤ 0,25 m` (trên các box có `ground_z` hợp lệ trong `< 30 m`), đồng thời không lệch rõ so với các lô còn lại.
- **H2 (`L-SIZE` · Sai kích thước cả lô):** Có lô bị co giãn kích thước `(length, width, height)` trên cả một class (đặc biệt lưu ý `lo2` là lô duy nhất có `Truck` `n=11` và `Bus` `n=4` vốn nhạy cảm với luật hậu xử lý `vf_class` từ Day 14, hoặc `Car`/`Cyclist` ở các lô còn lại). **Bác bỏ nếu** trung vị `(l, w, h)` của từng class (`n ≥ 5`) nằm trong khoảng Bảng 4.3, sai khác `≤ 10%` so với trung vị liên lô của các lô bình thường, và tỷ lệ box nằm trong Bảng 4.3 đạt `≥ 85%`.
- **H3 (`L-XY` · Lệch vị trí trên mặt bằng):** Có lô bị dịch chuyển tọa độ `(x, y)` có hệ thống khiến cuboid trượt khỏi cụm điểm LiDAR. Do LiDAR chỉ quét 1–2 mặt phía gần cảm biến (tạo hiệu ứng chữ L làm tâm điểm hơi lệch về phía xe thu), chỉ xét trên các box gần/đủ dày (`< 30 m`, `points_in ≥ 20`) và kiểm tra độ lệch **có hướng** `(median(dx), median(dy))`. **Bác bỏ nếu** `hypot(median(dx), median(dy)) ≤ 0,20 m` (và không lệch trội so với mức sai số tự nhiên ~0,13 m của PointPillars ở các lô khác).
- **H4 (`L-YAW` · Ngược hướng hoặc xoay trục `90°/180°` cả lô):** Có lô bị đảo ngược hướng `yaw` trên một class (đặc biệt `Cyclist` ở các lô mật độ cao như `lo1` `n=69`, `lo6` `n=59`, `lo5` `n=49`) hoặc xoay ngang `length < width`. **Bác bỏ nếu** tỷ lệ `length < width` `< 5%`, tỷ lệ `Cyclist` lệch `> 135°` so với `Car` gần nhất trong `8 m` nhỏ hơn `25%` (khi có `≥ 5` cặp lân cận), và soi ảnh camera ở T4 không thấy đảo đầu–đuôi hệ thống (loại trừ xe đi ngược chiều thật).

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
| --- | --- | --- | --- |
| Trung vị đáy box (`z − h/2`) và `base − ground_z` | `Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian` (`n ≥ 5`) | `REF_BASE` trong README, `ctx.ground_z` (`< 30 m`) & liên lô | `|median − REF_BASE| > 0,25 m` hoặc `|median(base − ground_z)| > 0,25 m` |
| Trung vị kích thước `(l, w, h)` & tỷ lệ trong Bảng 4.3 | Từng class (`n ≥ 5`) | Bảng 4.3 & trung vị liên lô | Trung vị lệch `> 10%` liên lô hoặc `< 85%` box đạt Bảng 4.3 |
| Vector lệch tâm `(median(dx), median(dy))` giữa box và `points_in` | Từng class (`n ≥ 5`, `< 30 m`, `≥ 20` điểm) | Tâm `ctx.points_in(box)` & sai số tự nhiên (~0,13 m) | `hypot(median(dx), median(dy)) > 0,20 m` (lệch cùng hướng có hệ thống) |
| Tỷ lệ `Cyclist` quay ngược (`> 135°`) so với `Car` lân cận & tỷ lệ `length < width` | `Cyclist` (có `Car` trong `8 m`, `≥ 5` cặp) & toàn class | `yaw` của `Car` gần nhất (`ctx.neighbors`) | `> 25%` cặp có `|Δyaw| > 135°` hoặc `> 5%` box có `l < w` (cần mở camera xác nhận) |
| Tỷ lệ box bị cảnh báo theo mã `E2`, `E3`, `E6` | Từng class trong từng lô | Các lô còn lại (tách riêng vùng `< 30 m` và `30–50 m`) | Tỷ lệ `E2`/`E3` vượt `30%` trên class có `n ≥ 5` |

## 3. Ngân sách 40 lần mở box

*(T1 chỉ mở frame Day 24, không mở box thuộc 6 lô hôm nay nên `T1 đã mở = 0`.)*

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 1 | 6 |
| lo4 | 0 | 3 | 2 | 1 | 6 |
| lo5 | 0 | 3 | 2 | 2 | 7 |
| lo6 | 0 | 3 | 2 | 2 | 7 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Cách rút box: Dùng `random.seed("N15")` cho phần ngẫu nhiên; ở Vòng 2, ưu tiên tối đa 3 box có cờ/độ lệch nặng nhất trong `< 30 m` của class bị cảnh báo (hoặc 2–3 box ngẫu nhiên nếu lô không bị cảnh báo); ở Vòng 3, mở lại ít nhất 2 box **khác** sau sửa để xác minh. Lượt dự phòng (`10` lượt) chỉ dùng khi gặp ca mơ hồ giữa lỗi `L-YAW` (cần soi ảnh camera phân biệt xe ngược chiều thật) hoặc ranh giới `Hold`/`Rework`.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một batch: mở tối đa **3 box**, kiểm tra đủ góc nhìn **Side/Front** (cho `L-Z`, `L-SIZE`) và **Top + ảnh camera** (cho `L-YAW`, `L-XY`) để xác nhận trước khi sửa cả batch; nếu cả 3 box xác nhận cùng quy luật sai thì dừng mở thêm và tiến hành sửa bằng `scripts/fix_lot.py`.
- Coi batch không có lỗi hàng loạt khi không có `batch_rule_*` nào bật cờ vượt trội so với các lô bình thường khác (loại trừ lỗi cố hữu của model PointPillars trên cả 6 lô) và việc mở ngẫu nhiên 2–3 box ở Vòng 2 không phát hiện lỗi lặp hệ thống.
- Kết luận là lỗi hàng loạt khi có số đo từ `batch_report.json` vượt ngưỡng trên class đủ mẫu (`n ≥ 5`) đồng thời lệch rõ hơn hẳn các lô bình thường khác, **và** được xác nhận bằng quan sát trực tiếp trong CVAT ở Vòng 2.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- **thay đổi 16:08 ngày 11/12/2026 (P2):** ghi nhận ngưỡng sàng lọc thực tế của script T3 để phân biệt lỗi tự nhiên của model với nghi vấn lỗi cả lô. Với `L-Z`, dùng đồng thời độ lệch `REF_BASE > 0,25 m` và độ lệch mặt đất cục bộ `> 0,25 m` nếu có số đo mặt đất; thiếu số đo thì chỉ dùng `REF_BASE`. Với `L-SIZE`, yêu cầu `n ≥ 15` và trung vị ngoài Bảng 4.3 hoặc tỷ lệ đạt bảng `< 25%`; mức `85%` và sai khác kích thước liên lô `10%` ở kế hoạch ban đầu vẫn được dùng để đối chiếu số liệu, chưa tự chuyển thành kết luận lỗi. Với `L-XY`, dùng ngưỡng `> 0,25 m` thay cho `> 0,20 m` để giảm ảnh hưởng tâm điểm LiDAR lệch về mặt gần cảm biến. Chỉ dùng dấu hiệu `length < width` cho Car/Truck/Bus/Cyclist, không dùng cho Pedestrian gần vuông. Lý do: lo5 Pedestrian chỉ 20% đạt Bảng 4.3 nhưng có 10 box, chưa đủ bằng chứng co giãn toàn class; lo6 Car có độ lệch tâm tự nhiên 0,196 m trong khi Cyclist 0,032 m. Các khác biệt này cần review T4 để xác nhận; không coi cờ script là đáp án. Giữ nguyên các giả thuyết ban đầu và ngân sách 40 lượt.
- **Bổ sung ở cùng mốc (P2):** lưu đầy đủ số đo từng class kể cả luật không bật cờ, tỷ lệ E2/E3/E6 ở `< 30 m` và `30–50 m`, cùng trung vị các lô còn lại để đối chiếu. Không mở thêm box và không thay đổi ngân sách.
