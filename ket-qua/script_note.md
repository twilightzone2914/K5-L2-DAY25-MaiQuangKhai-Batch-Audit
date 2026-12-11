# Ghi chú script · Nhóm N15

1. **Quy tắc đo cả batch bắt được gì, với ngưỡng nào:**
   - `batch_rule_base` (`L-Z`, ngưỡng `|median_base - REF_BASE| > 0,25 m` kết hợp `|median(base - ground_z)| > 0,25 m` trong `< 30 m`): bắt được `lo6` lơ lửng toàn lô (`Car` `ground_gap = +0,527 m`, `Cyclist` `+0,818 m`, `Pedestrian` `+0,682 m`), `lo1` (`Cyclist` `+0,444 m`), và `lo4` (`Cyclist` `+0,404 m`).
   - `batch_rule_size` (`L-SIZE`, ngưỡng `n ≥ 15` và trung vị `(l, w, h)` ngoài Bảng 4.3 hoặc tỷ lệ đạt Bảng 4.3 `< 25%`): bắt rõ `lo4` `Car` bị thu nhỏ toàn bộ (`median_lwh = [3.54, 1.486, 1.274]`, `in_table_4_3 = 0,0`, `e3_rate = 0,36`).
   - `batch_rule_xy` (`L-XY`, ngưỡng `shift_xy > 0,25 m` trên box `< 30 m` có `≥ 20` điểm LiDAR): bắt được `lo2` (`Car` `shift_xy = 0,481 m` `[+0,461, +0,137]`, `Truck` `0,366 m`) và `lo1` (`Car` `0,293 m`, `Cyclist` `0,308 m`).
   - `batch_rule_yaw` (`L-YAW`, ngưỡng tỷ lệ `Cyclist` lệch `> 135°` so với `Car` gần nhất trong `8 m` vượt `25%` khi `≥ 5` cặp, hoặc `l < w` `> 5%`): gắn cờ cảnh báo để kiểm tra camera tại `lo3` (`41,2%`, 7/17 cặp), `lo6` (`37,0%`, 10/27 cặp) và `lo1` (`25,7%`, 9/35 cặp).

2. **Cảnh báo nhầm đã thấy (batch nào, vì sao):**
   - Ở bản thử ban đầu: `Pedestrian` có kích thước gần vuông và được PointPillars nới `size_pad_m = 0,1` nên `l < w` xảy ra `14–40%` trên mọi lô và `median_l` ở `lo5`/`lo6` đạt `0,95–0,98 m` (> `0,90 m`), gây cảnh báo nhầm `L-YAW`/`L-SIZE`; sau khi giới hạn `l < w` cho xe dài và yêu cầu `n ≥ 15` cho `L-SIZE`, cảnh báo nhầm ở `lo5` đã hết.
   - `batch_rule_base` mẫu ban đầu chỉ so `REF_BASE` làm `lo3` `Pedestrian` (`n=7`, `base = -1,73 m`) bị cờ nhầm `L-Z`, trong khi `Car`/`Cyclist` của `lo3` đều bình thường; kết hợp thêm `median_ground_gap` đã loại bỏ cảnh báo nhầm này.
   - `batch_rule_yaw` mới chỉ dựa vào `Car` lân cận trong `8 m`, nên có thể báo nhầm ở các lô có nhiều xe máy/xe đạp chạy ngược chiều thật hoặc đỗ ngược chiều (`lo1` `25,7%`, `lo3` `41,2%`, `lo6` `37,0%`); cần mở ảnh camera ở T4 để xác nhận.
   - `batch_rule_xy` trên `Car` có thể bị nhiễu nhẹ bởi hiệu ứng chữ L của LiDAR (tâm cụm điểm lệch về mặt gần cảm biến, ví dụ `lo6` `Car` `0,196 m` trong khi `Cyclist` chỉ `0,032 m`).

3. **Thứ script không bắt được và cách nhóm bù bằng cách mở box:**
   - Script không nhìn được ảnh camera nên không phân biệt được `Cyclist` quay ngược là **lỗi `L-YAW` cả lô** hay **xe đi ngược chiều thật**, cũng không bắt được **box ma ở hàng cây/bụi rậm (`E6`)**, **thiếu box (`E5`)**, hoặc **nhầm `Car`/`Truck`/`Bus` (`E4`)** (đặc biệt `lo2` có `Truck` `n=8` và `Bus` `n=2`).
   - Nhóm bù bằng cách dùng ngân sách mở box ở T4: soi View Top + **ảnh camera** cho các ca `L-YAW` (`lo3`, `lo6`, `lo1`) và `lo2` (`Car`/`Truck`/`Bus`), soi **Side/Front** cho `L-Z`/`L-SIZE` (`lo6`, `lo4`, `lo1`), và mở ngẫu nhiên 2–3 box ở lô sạch (`lo5`) để kiểm tra chéo.
