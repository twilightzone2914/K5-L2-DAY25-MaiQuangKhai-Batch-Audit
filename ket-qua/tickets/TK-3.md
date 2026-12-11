# TK-3 · Box ma (E6) vẽ nhầm vào tán cây/bụi rậm ven đường ở nhiều lô

- **Mã:** TK-3
- **Batch:** lo1, lo3, lo4, lo5, lo6
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** Model PointPillars liên tục sinh box ma `Cyclist` (và một số `Pedestrian`) ngay trên cụm điểm tán cây/bụi rậm ven đường (tỷ lệ `E6` ở `Cyclist` đạt `5,8–6,0%` tại `lo1`, `11,1–22,2%` ở `Pedestrian` `lo1`), đồng thời gây nhiễu khiến rule `L-YAW` và `L-Z` bật cảnh báo giả.
- **Bằng chứng:** `ket-qua/audit_log.csv` dòng 3–4 (`lo6` `P1`), dòng 7 (`lo3` `P3`), dòng 10 (`lo4` `P3`), dòng 12 (`lo5` `P1`), dòng 15–16 (`lo1` `P2`), dòng 25 và 27 (`lo5` `P4`); ảnh camera tại các vị trí chiếu đều chỉ là cây/bụi rậm, không có người hay xe.
- **Ví dụ:** `lo3` `s01f33`, `p23` (`pp_id=802`); `lo4` `s03f52`, `p6` (`pp_id=432`); `lo6` `s05f41`, `p22` và `s01f56`, `p6`; `lo1` `s03f49`, `p3` (`pp_id=231`); `lo5` `s05f19`, `p19` (`pp_id=388`).
- **Tác động:** Tạo đối tượng giả trên lề đường và làm lệch các chỉ số thống kê cả lô (như kéo trung vị độ cao `Cyclist` lên cao ở `lo4` hoặc tăng tỷ lệ ngược hướng ở `lo6`).
- **Đề nghị:** Đội model bổ sung lọc điểm nền/tán cây hoặc tăng ngưỡng confidence `pp_score` cho `Cyclist`/`Pedestrian` ở khu vực ngoài mặt đường.
- **Đã làm:** Nhóm đã xóa các box ma đã xác minh trong `lo1_fixed.json` (2 box), `lo3_fixed.json` (1 box), `lo4_fixed.json` (1 box), `lo6_fixed.json` (2 box); các box ma còn lại ở các lô chưa mở hết vẫn cần lưu ý khi QC.
