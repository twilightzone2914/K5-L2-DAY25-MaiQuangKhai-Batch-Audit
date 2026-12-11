# TK-1 · Lỗi thu nhỏ kích thước toàn bộ class Car tại lo4 (L-SIZE)

- **Mã:** TK-1
- **Batch:** lo4
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** Toàn bộ 135 box `Car` của `lo4` bị thu nhỏ khoảng 0,85× so với kích thước thật (`median_lwh = [3.54, 1.486, 1.274] m`, `0,0%` đạt Bảng 4.3, `e3_rate = 35,6%`).
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_size`, `in_table_4_3_car = 0.0`); `ket-qua/audit_log.csv` dòng 8–9 (`P3`, Vòng 2); trên CVAT góc Top và Side cho thấy khung box bị bóp nhỏ lọt thỏm vào trong cụm điểm LiDAR của thân xe.
- **Ví dụ:** `s03f52`, `p31` (`pp_id=638`, kích thước `3,73 × 1,63 × 1,23 m`); `s04f27`, `p7` (`pp_id=405`, kích thước `3,92 × 1,57 × 1,23 m`).
- **Tác động:** Toàn bộ 135 box `Car` của `lo4` đều bị thiếu chiều dài/rộng/cao, làm mất phần đầu/đuôi/nóc xe nếu Release trực tiếp.
- **Đề nghị:** Kiểm tra lại tham số hậu xử lý/scale đầu ra cho class `Car` trong pipeline pre-label `lo4`.
- **Đã làm:** Đã chạy `fix_lot.py` phóng to `Car` theo hệ số `1,1765` với `--keep-base` vào `ket-qua/lo4_fixed.json` (trung vị tăng lên `4,16 × 1,75 × 1,50 m`, `64%` đạt Bảng 4.3, hết cờ `L-SIZE`) và được `P4` xác minh lại ở Vòng 3 (`s04f07:p20`, `s05f09:p13` vừa xe).
