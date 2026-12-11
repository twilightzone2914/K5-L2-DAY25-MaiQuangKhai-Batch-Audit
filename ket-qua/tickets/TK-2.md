# TK-2 · Lỗi đảo ngược hướng yaw 180° trên Cyclist tại lo3 (L-YAW)

- **Mã:** TK-2
- **Batch:** lo3
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-YAW
- **Hiện tượng:** Class `Cyclist` trong `lo3` bị đảo ngược hướng `yaw` 180°, với `41,2%` (`7/17` cặp) lệch `> 135°` so với `Car` gần nhất trong bán kính `8 m`.
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_yaw`, `cyclist_opposite_yaw_rate = 0.412`); `ket-qua/audit_log.csv` dòng 5–6 (`P3`, Vòng 2); đối chiếu ảnh camera và góc Top trên CVAT xác nhận mũi tên hướng của `Cyclist` bị quay ngược so với chiều di chuyển thật.
- **Ví dụ:** `s01f33`, `p9` (`pp_id=861`); `s03f14`, `p17` (`pp_id=101`, lệch `-177,1°` so với `Car` cạnh đó).
- **Tác động:** Làm sai hướng di chuyển dự đoán của toàn bộ 38 box `Cyclist` trong `lo3`, ảnh hưởng trực tiếp tới các bài toán theo dõi và dự đoán quỹ đạo nếu Release.
- **Đề nghị:** Kiểm tra lại quy ước trục `yaw` khi xuất nhãn `Cyclist` trong pipeline tạo pre-label.
- **Đã làm:** Đã xoay `Cyclist` một góc `3,141593` rad (`180°`) và xóa 1 box ma `s01f33:p23` vào `ket-qua/lo3_fixed.json` (tỷ lệ ngược hướng giảm xuống `17,6%`, `3/17`, lô về trạng thái `L-NONE`); `P4` đã mở lại `s03f45:p2` và `s05f24:p9` ở Vòng 3 xác nhận hướng đúng.
