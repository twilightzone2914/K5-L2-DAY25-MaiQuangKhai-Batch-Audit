# Ghi chú script · Nhóm N15

P2 phụ trách T3 theo `TEAM.md`. Yêu cầu: `ngay-25/lab-25.md`, mục T3; ngưỡng và lịch sử điều chỉnh: `ket-qua/audit_plan.md`, mục 2 và 5. Các cờ dưới đây là lý do chọn box để kiểm tra T4, chưa phải chẩn đoán cuối cùng.

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

Chạy tại gốc repo, trong venv của Day 25:

```powershell
python check_setup.py --data data --counts
python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
python -m labkit --checkpoint script
```

- Chỉ xét tâm box có bán kính ngang `≤ 50 m`. Đầu vào có 1.092 box; còn 1.060 box trong phạm vi chấm (lo1: 219, lo2: 114, lo3: 183, lo4: 170, lo5: 182, lo6: 192). Chênh lệch 32 box so với thống kê T2 là do lọc phạm vi, không phải xóa/sửa dữ liệu.
- `flags.csv` có 516 dòng cảnh báo box; một box có thể có nhiều dòng nếu vi phạm nhiều luật. Luật box: E2 khi đáy lệch mặt đất > 0,30 m; E3 khi một cạnh nằm ngoài Bảng 4.3 đã nới ±15%; E6 khi có < 5 điểm bên trong. Tỷ lệ theo mã đếm mỗi box một lần cho mỗi mã.
- `batch_report.json` giữ cấu trúc `{lot, flag, type, evidence}`. Ở mục đầu tiên của mỗi lô, `evidence.class_statistics` chứa mọi class hiện diện kể cả class ít mẫu và lô không bật cờ. Có `n`, trung vị `(l,w,h)`, tỷ lệ đạt Bảng 4.3, trung vị đáy/mặt đất, số điểm, độ lệch tâm có hướng, tỷ lệ yaw và E2/E3/E6.
- `error_rates_near` và `error_rates_far` dùng mẫu số riêng của vùng `< 30 m` và `30–50 m`; vùng rỗng ghi `null`, không ghi tỷ lệ 0 giả. Mã không được script kiểm (E1/E4/E5/E7/E8) không được xem là có tỷ lệ lỗi bằng 0.
- `evidence.comparison_other_lots` so cùng class với trung vị của từng lô còn lại có `n ≥ 5`, mỗi lô một trọng số; có danh sách lô, trung vị các chỉ số và chênh lệch kích thước theo %. Đây là đối chiếu, không phải nhãn chuẩn: các lô tham chiếu cũng có thể sai. Truck/Bus chỉ có ở lo2 nên không có lô khác để so; giá trị không đo được ghi `null`.

| Hàm | Mã | Ngưỡng thực tế | Bằng chứng trong báo cáo gốc |
|---|---|---|---|
| `batch_rule_base` | L-Z | Class có n ≥ 5; độ lệch trung vị đáy với REF_BASE > 0,25 m và độ lệch với mặt đất cục bộ > 0,25 m nếu có. Mặt đất chỉ lấy box < 30 m. | lo6: ground gap Car +0,527 m, Cyclist +0,818 m, Pedestrian +0,682 m; lo1 Cyclist +0,444 m; lo4 Cyclist +0,404 m. |
| `batch_rule_size` | L-SIZE | Class có n ≥ 15; trung vị một cạnh ngoài Bảng 4.3 hoặc tỷ lệ đạt bảng < 25%. | lo4 Car: median [3,540; 1,486; 1,274] m; tỷ lệ đạt 0%; E3 35,6%. Kích thước lệch [-12,33%; -14,45%; -14,84%] so với trung vị Car ở các lô còn lại. |
| `batch_rule_xy` | L-XY | Box < 30 m, có ≥ 20 điểm bên trong; ≥ 5 box hợp lệ; hypot(median(dx), median(dy)) > 0,25 m. | lo2 Car: [+0,461; +0,137] m, độ lệch 0,481 m; Truck 0,366 m. lo1 Car 0,293 m, Cyclist 0,308 m. |
| `batch_rule_yaw` | L-YAW | Cyclist lệch > 135° so với Car gần nhất trong 8 m ở > 25% cặp, ≥ 5 cặp; hoặc l < w ở > 5% Car/Truck/Bus/Cyclist khi class có n ≥ 5. | lo3: 7/17 cặp = 41,2%; lo6: 10/27 = 37,0%; lo1: 9/35 = 25,7%. Cần camera xác nhận ít nhất 2 lần theo T3. |

Tóm tắt cờ: lo1 L-Z/L-XY/L-YAW; lo2 L-XY; lo3 L-YAW; lo4 L-Z/L-SIZE; lo5 chưa có cờ cả lô; lo6 L-Z/L-YAW. Bổ sung số đo không làm đổi danh sách cờ so với bản trước.

**Khác biệt với kế hoạch ban đầu:** kế hoạch dùng OR cho L-Z, n ≥ 5/85%/chênh 10% cho kích thước và 0,20 m cho XY; script đang dùng các ngưỡng thận trọng ở bảng trên. Đã ghi vào lịch sử thay đổi lúc 16:08 ngày 11/12/2026 ở `audit_plan.md`, giữ nguyên giả thuyết ban đầu. Số liệu đối chiếu vẫn được xuất để nhóm xem các ca dưới ngưỡng tự động.

## 2. Cảnh báo nhầm đã thấy và ca chưa được xác nhận

- Theo nhật ký T4 hiện có của P1 (`audit_log.csv`), hai Cyclist lo6 `s05f41:p22` và `s01f56:p6` là cây ven đường; đã xóa theo `fix_log.csv`. Đây là ví dụ box ma có thể làm nhiễu tín hiệu yaw, không phải bằng chứng rằng mọi Cyclist của lo6 bị đảo hướng. Cờ L-YAW còn lại phải kiểm camera; chưa kết luận toàn bộ cờ đó là nhầm.
- Pedestrian gần vuông khiến dấu hiệu `l < w` dễ báo nhầm chiều xe; script loại Pedestrian khỏi phép kết luận L-YAW. lo5 Pedestrian có median length khoảng 0,98 m và tỷ lệ đạt Bảng 4.3 chỉ 20%, nhưng n = 10; script vẫn lưu số đo, không tự kết luận L-SIZE. Chưa có review trực tiếp để xác nhận class này đúng hoàn toàn.
- Chỉ so REF_BASE có thể nghi sai L-Z ở lo3 Pedestrian (n = 7, median base khoảng -1,73 m) dù mặt đất cục bộ không cùng lệch. Luật hiện kết hợp mặt đất cục bộ để giảm báo nhầm; khi thiếu mặt đất, mức tin cậy thấp hơn và phải mở view bên.
- Tâm điểm LiDAR thường nằm gần mặt xe hướng về cảm biến (hiệu ứng chữ L), không trùng tâm hình học. Ví dụ lo6 Car có shift_xy 0,196 m nhưng Cyclist chỉ 0,032 m. Không lấy trực tiếp vector này làm tham số dịch toàn lô khi chưa kiểm tra Top/camera và các class khác.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- E5 (vật thật không có box) không thể được phát hiện bằng cách chỉ duyệt các box có sẵn. E4 (nhầm class), box ma E6 có nhiều điểm trong cây, và yaw đầu–đuôi cần xem ảnh camera/point cloud; tỷ lệ E2/E3/E6 ở đây là tỷ lệ cảnh báo, không phải tỷ lệ lỗi thật.
- Mặt đất lấy percentile 5 của vùng quanh box; dốc, vật cản hoặc ít điểm có thể làm sai ước lượng. Tâm points_in chỉ dùng các điểm đã nằm trong box, nên box lệch xa khỏi vật thật hoặc chứa điểm không phải vật có thể làm sai vector dịch. Cần xác nhận Side/Front với L-Z và Top/camera với L-XY.
- Mẫu ít (đặc biệt Bus lo2 chỉ có 2 box trong 50 m) được xuất thống kê nhưng không đủ cơ sở kết luận lỗi hệ thống. Trung vị liên lô cũng không thay được nhãn chuẩn; nhiều lô có cùng lỗi model sẽ cùng làm lệch tham chiếu.
- P2 vòng 1 đọc lo3/lo4, vòng 2 mở/sửa lo1/lo2, vòng 3 xác minh lo6 theo TEAM.md. Mỗi lần mở phải ghi audit_log.csv; không ghi nhận đã review nếu chưa mở thật. Nghi lỗi cả lô: tối đa 3 box xác nhận; sau sửa: ít nhất 2 box khác để xác minh. Yaw cần camera ít nhất 2 lần. Giữ tổng ngân sách 40 lượt của nhóm.
- Chưa xuất báo cáo sau sửa ở T3 để tránh coi bộ fixed chưa đầy đủ là kết quả cuối. Khi nhóm gom đủ các bản đã sửa, P2 chạy lệnh dưới và bổ sung nhận xét trước/sau từ review thật:

```powershell
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
```

## Bàn giao T3

Các tệp P2 chuẩn bị: `src/batch_checks.py`, `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/script_note.md`; lịch sử ngưỡng nằm trong `ket-qua/audit_plan.md`. Số liệu T1 đã được cập nhật ở `ket-qua/prelabel_report.md`. Đã chạy `python -X utf8 -m labkit --checkpoint script`: đạt cấu trúc hồ sơ mốc script; `check_setup.py --data data --counts` cũng đạt. Đã đối chiếu ID box và mẫu số tỷ lệ E2/E3/E6 theo class/vùng với flags.csv; đủ 6 lô, 1.060 box và 516 cảnh báo. Nếu terminal Windows báo UnicodeEncodeError khi in tiếng Việt, dùng `python -X utf8` cho lệnh tương ứng. Chưa có kết luận QC hoặc xác minh T4 thay cho người review.
