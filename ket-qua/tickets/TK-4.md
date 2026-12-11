# TK-4 · Sai độ cao cả lô lo6 (L-Z) và tồn đọng lệch vị trí/độ cao tại lo1, lo2

- **Mã:** TK-4
- **Batch:** lo6, lo1, lo2
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** Toàn bộ 192 box của `lo6` bị nâng cao hơn mặt đường khoảng `+0,5 m` (`Car median_ground_gap = +0,527 m`, `e2_rate = 71,1%`); ngoài ra `lo1` vẫn còn `L-Z` trên `Cyclist` (`+0,444 m`) cùng `L-XY` (`0,29–0,31 m`), và `lo2` có `L-XY` trên `Car` (`shift_xy = 0,481 m`, `dx = +0,461 m`).
- **Bằng chứng:** `ket-qua/batch_report.json` và `ket-qua/batch_report_sau_sua.json`; `ket-qua/audit_log.csv` dòng 2 (`lo6` `P1` Vòng 2), dòng 21–22 (`lo6` `P2` Vòng 3), và 4 dòng cuối (`P3` Vòng 3 trên `lo1`, `lo2` xác nhận box vẫn không ôm trọn xe và không chạm đất).
- **Ví dụ:** `lo6` `s03f57`, `p16` (lơ lửng `+0,5 m`); `lo1` `s01f59`, `p15` (`pp_id=198`, `Car`) và `s03f49`, `p6` (`pp_id=823`, `Cyclist`); `lo2` `s05f28`, `p31` (`Car`) và `s04f12`, `p9` (`Car`).
- **Tác động:** Box không bám mặt đường hoặc trượt khỏi cụm điểm LiDAR làm sai lệch vị trí 3D của xe; với `lo1` và `lo2`, lỗi vẫn tồn tại trên bản `_fixed.json` nên chưa thể kết luận sạch hoàn toàn.
- **Đề nghị:** Kiểm tra lại tham số hiệu chuẩn mặt đất (`ground_z`) và hiệu chỉnh tâm cụm điểm (bù hiệu ứng chữ L LiDAR) trong pipeline pre-label.
- **Đã làm:** Đã hạ toàn bộ `lo6` xuống `dz = -0,5 m` vào `ket-qua/lo6_fixed.json` (đáy `Car` về `-1,73 m`, `gap = +0,018 m`, hết cờ `L-Z`); `lo1` và `lo2` mới xử lý/giữ nguyên ở mức Vòng 2 và đã ghi nhận kết quả kiểm tra Vòng 3 của `P3` để quyết định ở T6.
