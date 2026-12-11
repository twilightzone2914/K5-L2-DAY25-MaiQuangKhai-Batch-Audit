# Báo cáo cá nhân · Đoàn Quang Minh

- MSSV: 202603228
- Nhóm: N15 · Vai: P4

## Phần việc em phụ trách

Trong buổi lab này em giữ task lo5 trên máy mình và phụ trách phần QC của nhóm. Cụ thể em đã làm những việc sau:

**Kiểm tra lo5 (vòng 2).** Em mở 5 box để xem trên CVAT. Trong đó box 793 đúng, box 169 hơi lơ lửng, box 754 và 388 thì model vẽ vào bụi cây, còn box 657 ghi là ô tô nhưng xem camera thì là công nhân đứng cạnh xe đẩy. Vì mỗi box sai một kiểu và script cũng không báo gì ở lo5, em kết luận lô này là L-NONE và giữ nguyên pre-label gốc.

**Xác minh lo3 và lo4 (vòng 3).** Sau khi P3 sửa xong, em mở thêm 4 box khác để kiểm tra lại. Hai box Cyclist ở lo3 (277, 483) đã quay đúng hướng, hai box Car ở lo4 (238, 674) đã vừa với xe và chạm đất. Em thống nhất giữ bản sửa của P3.

**QC và quyết định.** Em rút mẫu 60 box cho cả nhóm với seed N15, sau đó chấm 9 box của lo5. Kết quả có 4 box đúng, 4 box ma và 1 box ngược đầu. Khi các bạn chấm xong thì em tổng hợp lại và viết `decision.md`.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame s02f46 | Sửa pre-label đỡ công hơn vẽ mới, 2,5 so với 5,0 | Pre-label có 10 box, nhóm xóa 5, sửa 2 và giữ 3 | Các box bị xóa là box ma, nếu model bớt lỗi này thì sẽ đỡ công hơn nữa |
| Lô của tôi ở vòng 1 (lo6) | Lô bị L-Z | Car cao hơn mặt đất khoảng 0,53 m, các lô khác chỉ khoảng 0,1 m | Cần hạ cả lô xuống, P1 đã hạ 0,5 m |
| Lô của tôi ở vòng 2 (lo5) | L-NONE | Đáy Car chỉ lệch chuẩn 0,12 m, chưa tới ngưỡng 0,25 m, kích thước cũng bình thường | Không sửa cả lô, các box sai ghi vào nhật ký |
| Lô của tôi ở vòng 3 (lo3, lo4) | Bản sửa đã đúng | lo3 xe quay đúng chiều, lo4 box vừa với xe | Giữ bản sửa của P3 |
| Một cảnh báo của script mà tôi cho là nhầm | L-Z ở lo4 | Chỉ có Cyclist bị cao, còn Car chỉ cách đất 0,09 m. P3 mở ra thì có box vẽ vào tán cây | Không hạ cả lô, chỉ xóa box ma |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Box 657 ở lo5 | Số đo cho thấy box chạm đất bình thường, nhưng xem cam09 thì không có ô tô | Ghi lỗi E4, vì là lỗi lẻ nên không sửa cả lô |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: em đã kiểm tra lại lo5 vài lần vì sợ mình kết luận nhầm. Lúc chấm QC em thấy có tới 4 trên 9 box là box ma, nên khá phân vân có nên để Release không. Sau khi xem kết quả của lo3, lo4 và lo6 cũng có nhiều box ma như vậy thì em nghĩ đây là lỗi chung của model, không phải riêng lo5. Ngoài ra box 751 ở khá xa nên em ghi là ngược đầu nhưng chưa chắc chắn hoàn toàn.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã L-\* và một số đo đủ để người khác xác minh kết luận của bạn.**

Theo em, lỗi một box là chỉ riêng box đó bị sai, các box xung quanh vẫn bình thường. Ví dụ box 754 ở lo5 bị vẽ vào bụi cây, chỉ cần ghi lại box đó là được. Còn lỗi cả lô là nhiều box trong cùng một class bị sai giống nhau, nên có thể sửa một lần cho cả lô.

Ví dụ lo4 bị L-SIZE: 135 box Car có kích thước trung vị là 3,54 × 1,49 × 1,27 m và không box nào nằm trong Bảng 4.3, trong khi Car ở lo5 là 4,12 × 1,74 × 1,50 m. Mọi người có thể chạy `batch_checks.py` trên lo4 gốc để kiểm tra lại số này.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Em dựa vào hai thứ là số đo trước và sau khi sửa, cùng với việc mở box thật ra xem. Với lo4, sau khi P3 phóng to Car lên 1,1765 lần thì tỉ lệ box nằm trong Bảng 4.3 tăng từ 0% lên 64%, kích thước trung vị thành 4,16 × 1,75 × 1,50 m.

Sau đó em mở box 238 và 674, là hai box P3 chưa xem lúc sửa, thì thấy box vừa với xe và đáy chạm đất nên đồng ý giữ. Nếu chỉ số xấu đi, hoặc mở ra thấy box to hơn xe nhiều, thì em sẽ đề nghị hoàn tác.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Nhóm sẽ chọn Hold, vì 7 box chưa đủ mức tối thiểu 8 box mỗi lô. Nhóm vẫn chấm hết 7 box đó, rồi ghi lý do vào mục `qc_shortfall` của lô trong `diagnosis.json`, ví dụ "Còn 7 box trong bán kính 50 m sau sửa", kèm theo `root_cause`. Quyết định Hold này giữ đến lúc nộp bài.
