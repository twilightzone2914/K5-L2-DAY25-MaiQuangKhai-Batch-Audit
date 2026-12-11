# Báo cáo cá nhân · Nguyễn Quốc Khánh

MSSV 202603238 · nhóm N15 · vai P3

## Việc tôi đã làm

- **T1 (Frame `s02f46`):** Mở review 10 box trên CVAT cùng `P4` (giữ 3, sửa 2, xóa 5 box ma trong bụi cây/ít điểm), ghi nhận lỗi `checks.py` bắt được (`p8/E6`, `p1/p2/p9 E2`) và bỏ sót (`p6/E6`, `p7`, `p10`), khởi tạo `ket-qua/prelabel_report.md` trước khi `P2` bổ sung số đo `cost` và `pp_score`.
- **T4 (3 vòng, giữ `lo3` và `lo4` trên máy cá nhân):**
  - Vòng 1 (`lo5`): Đọc `batch_report.json` xác nhận `L-NONE` (không có cảnh báo cả lô), bàn giao cho `P4` mở ngẫu nhiên 2–3 box kiểm tra chéo.
  - Vòng 2 (`lo3`, `lo4`): Mở 6 box trên CVAT. Tại `lo3`, xác nhận `s01f33:p9` (`pp_id=861`) và `s03f14:p17` (`pp_id=101`) bị ngược hướng `180°`, và `s01f33:p23` (`pp_id=802`) là box ma không có người; chạy `fix_lot.py` xoay toàn bộ `Cyclist` `dyaw=3.141593` và xóa `s01f33:p23` ra `ket-qua/lo3_fixed.json`. Tại `lo4`, xác nhận `s03f52:p31` (`pp_id=638`) và `s04f27:p7` (`pp_id=405`) bị thu nhỏ lọt trong cụm điểm, còn `s03f52:p6` (`pp_id=432`) là box ma vẽ trong tán cây; chạy `fix_lot.py` phóng to `Car` `scale=1.1765 --keep-base` và xóa `s03f52:p6` ra `ket-qua/lo4_fixed.json`.
  - Vòng 3 (`lo1`, `lo2`): Kiểm tra `lo1_fixed.json` (`s01f59:p15` `pp_id=198`, `s03f49:p6` `pp_id=823`) và `lo2_fixed.json` (`s05f28:p31`, `s04f12:p9`), ghi nhận box vẫn chưa ôm trọn xe và chưa chạm đất để nhóm xét ở T6.
- **Quản lý nhật ký & T5:** Gom và dọn trùng `ket-qua/audit_log.csv` (32/40 lượt mở) và `ket-qua/fix_log.csv`; viết `ket-qua/model_defect_report.md` (bảng lỗi `flags.csv` theo khoảng cách `<15m`, `15–30m`, `30–50m`, nguyên nhân gốc 6 lô, so sánh Day 24) và 4 phiếu lỗi `ket-qua/tickets/TK-1.md` … `TK-4.md`.
- **T6 (QC):** Đẩy `lo3_fixed.json`, `lo4_fixed.json` lên task mới trên CVAT và chấm 20 box (`lo3`: 11 box — 2 `OK`, 4 `E6`, 2 `E2`, 2 `E3`, 1 `E4`; `lo4`: 9 box — 5 `OK`, 4 `E6`) vào `ket-qua/qc.csv` trước mốc `lock-d25`.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame `s02f46` | Pre-label giúp giảm ~50% công sửa nhưng nhiều box ma ở lề cây | 5/10 box bị xóa (`p6–p10`), phần lớn vẽ vào bụi cây hoặc ít điểm (`p8` chỉ có 23 điểm) | Lọc điểm tán cây ven đường ở bước hậu xử lý |
| Lô của tôi ở vòng 1 (`lo5`) | `L-NONE` (sạch cấp cả lô) | Không có rule `batch_rule_*` nào vượt ngưỡng; `Car` `base=-1,62 m`, `4,12×1,74×1,50 m` | Báo `P4` mở ngẫu nhiên kiểm tra lỗi lẻ ở Vòng 2 |
| Lô của tôi ở vòng 2 (`lo3`, `lo4`) | `lo3` bị `L-YAW` (`Cyclist`); `lo4` bị `L-SIZE` (`Car`) | `lo3`: `s01f33:p9` & `s03f14:p17` quay ngược `180°` (`41,2%` cặp lệch `>135°`); `lo4`: `Car` `3,54×1,49×1,27 m` (`0%` Bảng 4.3) | Chạy `fix_lot.py` xuất `_fixed.json` và chuyển `P4` xác minh Vòng 3 |
| Lô của tôi ở vòng 3 (`lo1`, `lo2`) | `lo1` còn tồn đọng `L-Z`/`L-XY`; `lo2` vẫn có box lệch cụm điểm | `lo1` (`s01f59:p15`, `s03f49:p6`) và `lo2` (`s04f12:p9`, `s05f28:p31`) box không ôm trọn xe / hở đất | Ghi nhận vào `fix_log.csv` để T6 quyết định `Rework` cho `lo1` |
| Một cảnh báo của script mà tôi cho là nhầm | `L-Z` trên `Cyclist` ở `lo4` | `Car` `lo4` chạm đất bình thường (`ground_gap = +0,092 m`); mở `s03f52:p6` (`pp_id=432`) thấy là box ma vẽ trên tán cây cao kéo trung vị lên | Xóa box ma `s03f52:p6`, không dịch `dz` cả lô `lo4` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo3` `s01f33:p23` (`pp_id=802`) | Nằm trong cặp nghi `L-YAW`, thoạt nhìn khoảng cách gần `18,9 m` nhưng soi camera không có người/xe, chỉ là bụi cây | Ghi `E6` và xóa khỏi `lo3_fixed.json` |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: ban đầu mở ngẫu nhiên `Cyclist` ở `lo3` toàn gặp box ma trong cây nên tưởng `L-YAW` là cảnh báo giả, đến khi tra đúng cặp gần `Car` (`s01f33:p9`, `s03f14:p17`) mới thấy `Cyclist` thật bị ngược `180°`; ngoài ra khi chấm QC vẫn còn tỷ lệ `E6` khá cao ở `lo3` (`4/11`) và `lo4` (`4/9`) do box ma ven đường của model gốc.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi một box chỉ xảy ra đơn lẻ trên từng vật thể cụ thể (ví dụ `s01f33:p23` ở `lo3` là box ma `E6` vẽ vào cây), không áp dụng phép biến đổi chung cho toàn lô. Lỗi cả lô là sai lệch hệ thống lặp lại trên toàn bộ một class hoặc cả lô, sửa được bằng một phép biến đổi hàng loạt. Ví dụ tại `lo3` (`L-YAW` trên `Cyclist`), tỷ lệ `Cyclist` lệch `yaw > 135°` so với `Car` gần nhất trong `8 m` là `41,2%` (`7/17` cặp), và sau khi xoay `dyaw = 3,141593` rad thì giảm còn `17,6%` (`3/17` cặp) — người khác có thể chạy `python src/batch_checks.py data --fixed ket-qua` để kiểm tra lại chỉ số này trong `batch_report.json` và `batch_report_sau_sua.json`.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Quyết định giữ hay hoàn tác dựa trên hai bằng chứng đồng thời: (1) chỉ số tổng hợp cả lô sau sửa trong `batch_report_sau_sua.json` phải cải thiện rõ rệt (hết cờ lỗi, không bật cờ mới), và (2) mở kiểm tra trực tiếp ít nhất 2 box **khác** với các box đã dùng để chẩn đoán ở Vòng 2. Ví dụ tại `lo4`, sau khi phóng `Car` với hệ số `1,1765` (`--keep-base`), trung vị kích thước `Car` tăng từ `3,54 × 1,49 × 1,27 m` (`0%` đạt Bảng 4.3) lên `4,16 × 1,75 × 1,50 m` (`64%` đạt Bảng 4.3, hết cờ `L-SIZE`); ở Vòng 3, `P4` mở 2 box khác (`s04f07:p20` và `s05f09:p13`) xác nhận box vừa xe và đáy chạm đất nên giữ bản sửa (nếu chỉ số xấu đi hoặc box bị phình quá thân xe thì hoàn tác).

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Nhóm chọn **`Hold`** vì không đạt ngưỡng tối thiểu `8` box/lô trong bán kính `50 m` (lệnh `qc_sample.py draw` lấy hết 7 box đó và bù từ lô khác cho đủ 60 box). Nhóm vẫn chấm hết 7 box này vào `ket-qua/qc.csv`, ghi rõ lý do thiếu mẫu vào trường `qc_shortfall` (ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`) kèm `root_cause` trong `ket-qua/diagnosis.json` (và giải thích trong `ket-qua/decision.md`), giữ `Hold` cho đến lúc nộp bài.
