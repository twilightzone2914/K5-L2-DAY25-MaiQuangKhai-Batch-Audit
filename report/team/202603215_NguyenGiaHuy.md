# Báo cáo cá nhân · Nguyễn Gia Huy

- MSSV: 202603215
- Nhóm: N15 · Vai: P2

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Với frame `s02f46`, sửa pre-label tốn 2,5 đơn vị công, giảm 50% so với vẽ mới 5 box. | Em chạy ba lệnh `cost` và `checks.py`; P3/P4 review trên CVAT. Bản sửa giữ 3, sửa 2, xóa 5, thêm 0 box. Script bắt được `p8/E6` nhưng bỏ sót `p6/E6` trong bụi cây. | Đối chiếu vật bị model bỏ sót: nhóm có ghi nhận E5 nhưng chưa xác minh được vị trí/class và bản xuất chưa có box thêm. |
| Lô của tôi ở vòng 1 | `lo3` nghi `L-YAW` trên Cyclist; `lo4` nghi `L-SIZE` trên Car. Đây là kết quả đọc báo cáo, chưa phải xác nhận qua hình ảnh. | `lo3` có 7/17 cặp lệch hướng, tương đương 41,2%. Car ở `lo4` có kích thước trung vị 3,540 × 1,486 × 1,274 m, tỷ lệ đạt Bảng 4.3 là 0%. | Chuyển P3 kiểm tra box thật trước khi chọn phép xoay hoặc đổi kích thước. |
| Lô của tôi ở vòng 2 | Xóa riêng 2 box ma Cyclist ở `lo1`; giữ nguyên `lo2` vì ba mẫu chưa chứng minh được lỗi dịch cả lô. | `lo1`: `s03f49:p3` (`pp_id=231`) và `s01f59:p39` (`pp_id=523`) chiếu vào cây, không thấy người/xe. Sau xóa còn 218/220 box. Ba Car ở `lo2` vẫn khớp xe trên camera, khoảng hở đáy 0,097–0,141 m; vector lệch tâm điểm không cùng hướng. | Bàn giao P3 xác minh box khác. `lo1` vẫn còn cờ `L-Z`, `L-XY`; `lo2` còn `L-XY`, nên chưa kết luận hai lô đã sạch. |
| Lô của tôi ở vòng 3 | Giữ phép hạ `lo6` xuống 0,5 m của P1 trên các mẫu đã xác minh. | Hai Car khác mẫu P1 đã mở: `s04f47:p8` có khoảng hở đáy 0,603 → 0,103 m; `s05f41:p7` giảm 0,567 → 0,067 m. Box khớp xe và đáy gần mặt đường trên CVAT/camera. | Theo dõi cờ `L-YAW` và độ cao Cyclist còn lại; hai mẫu Car chưa đủ để kết luận mọi class đều đúng. |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ `L-YAW` ở `lo1` chưa đủ căn cứ để xoay cả class Cyclist. | Hai box ma trong cây làm tăng số cặp nghi lệch hướng. Sau khi xóa, tỷ lệ giảm từ 9/35 (25,7%) xuống 7/33 (21,2%) và hết cờ, dù không xoay box nào. | Giữ việc xóa box ma; cần kiểm tra Cyclist thật trước khi kết luận có lỗi hướng cả class. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Box Cyclist `lo1/s03f49:p3` (`pp_id=231`) còn trong pre-label nhưng sau khi kiểm tra phải xóa vì là E6. | Box có nhiều điểm nên không bị luật E6 ít điểm bắt được; các view CVAT và camera08/09 cho thấy đó là cây, không có người hoặc xe tương ứng. | Xóa riêng box này, ghi vào `audit_log.csv` và `fix_log.csv`; không dùng số điểm làm bằng chứng duy nhất để giữ box. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

Chưa đối chiếu với đáp án T7.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi một box chỉ xảy ra ở một vật thể, như box ma E6 trong cây ở `lo1`. Lỗi cả lô là sai lệch có hệ thống trên nhiều box của lô hoặc một class. Ví dụ `lo6` có `L-Z`: trung vị đáy Car khoảng −1,23 m, cao hơn mức tham chiếu −1,74 m khoảng 0,51 m. Có thể đối chiếu số đo trong `batch_report.json` và kiểm tra đáy box với mặt đường để xác minh.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Em so sánh số đo trước/sau và mở ít nhất hai box khác các mẫu dùng để chẩn đoán. Với `lo6`, sau khi P1 hạ 0,5 m, khoảng hở đáy của `s04f47:p8` giảm 0,603 → 0,103 m, còn `s05f41:p7` giảm 0,567 → 0,067 m. Hai box khớp xe trên camera và gần mặt đường nên giữ phép sửa. Nếu số đo xấu đi hoặc box bị chìm, lệch khỏi xe thì cần hoàn tác và kiểm tra lại tham số.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Nhóm chọn `Hold` và giữ đến lúc nộp vì chưa đủ 8 box/lô. Vẫn chấm hết 7 box vào `qc.csv`, bù mẫu từ lô khác cho đủ 60 nếu còn đủ box. Ghi lý do vào `qc_shortfall` của lô trong `diagnosis.json`, kèm `root_cause`, và giải thích trong `decision.md`. Nếu cả 6 lô chưa đủ 60 thì xem hết và ghi số thực tế.

Dẫn chứng: [kết quả T1](../../ket-qua/prelabel_report.md), [nhật ký T4](../../ket-qua/audit_log.csv), [ghi chú và số đo trước/sau sửa](../../ket-qua/script_note.md), [phiếu cá nhân](../../ngay-25/phieu-ca-nhan.md), [quy định QC thiếu mẫu](../../ngay-25/lab-25.md#t6--qc-và-quyết-định-17101725).
