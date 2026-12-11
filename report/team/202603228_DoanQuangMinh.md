# Báo cáo cá nhân · Đoàn Quang Minh

MSSV 202603228 · nhóm N15 · vai P4

## Việc tôi đã làm

- Giữ task lo5 trên máy mình. Mở 5 box ở vòng 2: 1 box đúng (793), 1 box lơ lửng nhẹ (169), 2 box ma (754, 388) và 1 box sai loại (657). Lỗi mỗi box một kiểu nên tôi để lo5 là L-NONE, không sửa cả lô.
- Vòng 3 xác minh lo3 và lo4 sau khi P3 sửa. Mở 4 box (277, 483, 238, 674), cả 4 đều ổn nên giữ bản sửa.
- Rút mẫu QC 60 box với seed N15, chấm 9 box của lo5: 4 đúng, 4 box ma, 1 ngược đầu.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame s02f46 | Sửa pre-label đỡ hơn vẽ mới, công 2,5 so với 5,0 | 10 box thì xóa 5, sửa 2, giữ 3. Mấy box bị xóa có box nằm trong bụi cây | Bớt được box ma thì còn đỡ công hơn |
| Vòng 1 · lo6 | L-Z | Car cao hơn mặt đất khoảng 0,53 m, các lô khác chỉ tầm 0,1 m | P1 đã hạ 0,5 m |
| Vòng 2 · lo5 | L-NONE | Đáy Car lệch 0,12 m so với chuẩn, dưới ngưỡng 0,25 m. Kích thước bình thường | Box ma hơi nhiều, đưa vào phiếu lỗi |
| Vòng 3 · lo3, lo4 | Bản sửa đúng | lo3 xe đã quay đúng chiều, lo4 box vừa xe và chạm đất | Giữ nguyên |
| Một cảnh báo của script mà tôi cho là nhầm | L-Z ở lo4 | Chỉ Cyclist bị cao, còn Car cao hơn đất có 0,09 m. P3 mở ra cũng thấy có box ma trong tán cây | Không hạ cả lô |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | 657 (lo5, s04f58) | Số đo ổn, hở đất 0,14 m. Xem cam09 thì là công nhân với xe đẩy chứ không phải ô tô | Ghi E4, lỗi lẻ nên không sửa cả lô |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: lúc đầu tôi nghĩ lo5 khá sạch, đến lúc chấm QC lại ra 4/9 box ma. Xem sang lo3 (4/11), lo4 (4/9), lo6 (7/10) cũng y vậy nên tôi nghĩ là do model, không phải riêng lo5. Box 751 ở xa 42 m tôi cũng chưa chắc có ngược đầu thật không.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào?**

Lỗi một box thì chỉ box đó sai, ví dụ box 754 ở lo5 là bụi cây mà model nhận thành người. Lỗi cả lô thì gần như box nào cũng sai giống nhau, sửa một lần cho cả lô được. Ví dụ lo4 bị L-SIZE: 135 Car có trung vị 3,54 × 1,49 × 1,27 m, không box nào nằm trong Bảng 4.3, trong khi Car lo5 là 4,12 × 1,74 × 1,50 m. Ai muốn kiểm tra thì chạy `batch_checks.py` xem lại số này.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác?**

Tôi xem số trước và sau, rồi mở box khác với box đã dùng để sửa. Ở lo4, phóng to Car 1,1765 lần thì tỉ lệ nằm trong Bảng 4.3 tăng từ 0% lên 64%, trung vị thành 4,16 × 1,75 × 1,50 m. Tôi mở lại box 238 và 674 thấy vừa xe, đáy chạm đất nên giữ. Nếu số xấu đi hoặc mở ra thấy box to hơn xe thì tôi hoàn tác.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Chọn Hold, vì chưa đủ 8 box. Vẫn chấm hết 7 box đó, rồi ghi `qc_shortfall` trong `diagnosis.json`, kiểu "Còn 7 box trong bán kính 50 m sau sửa", kèm `root_cause`. Giữ Hold đến lúc nộp.
