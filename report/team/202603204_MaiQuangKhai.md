# Báo cáo cá nhân · Day 25

- **Họ và tên:** Mai Quang Khải
- **MSSV:** `202603204` (`2A202603204`)
- **Nhóm:** `N15` · **Lớp:** `K5-L2` · **Mã vai:** `P1` (Phụ trách hướng dẫn, kế hoạch, luật quyết định, `diagnosis.json`, soát mốc Git)

## 1. Phần việc đã thực hiện

- Thiết lập môi trường `.venv` (`cvat-sdk 2.84.0` khớp CVAT `2.84.1`), giải mã dữ liệu 6 lô vào `data/`, tạo Task CVAT `48` (`D25-N15-lo6`).
- Hoàn thiện phân công nhóm 4 người trong [`TEAM.md`](../../TEAM.md) và lập kế hoạch kiểm định [`ket-qua/audit_plan.md`](../../ket-qua/audit_plan.md) (push trước 15:00 tại commit `2d38582`).
- Khởi tạo các quy tắc đo cả lô (`batch_rule_base`, `batch_rule_size`, `batch_rule_xy`, `batch_rule_yaw`) trong [`src/batch_checks.py`](../../src/batch_checks.py), xuất `batch_report.json` và `script_note.md`.
- Thực hiện T4: đọc báo cáo Vòng 1 (`lo1`, `lo2`); mở 3 box kiểm chứng & sửa `lo6` ở Vòng 2 (`lo6_fixed.json`, `--dz -0.5` và xóa 2 box ma cây `s05f41:p22`, `s01f56:p6`); mở 2 box xác minh `lo5` ở Vòng 3 (`D25-N15-V3-lo5`, Task `49`). Tổng ngân sách `P1` đã dùng: **5 lượt** (`audit_log.csv`).
- Thực hiện T6: đẩy `lo6_fixed.json` lên Task `50` (`D25-N15-QC-lo6`) và chấm đủ **10 box QC của `lo6`** (`2 OK`, `7 E6`, `1 E3 nhe`) vào [`ket-qua/qc.csv`](../../ket-qua/qc.csv); tổng hợp [`ket-qua/diagnosis.json`](../../ket-qua/diagnosis.json) đủ 6 lô, soát `labkit --checkpoint lock` và đẩy tag `lock-d25` (`3421e32`).

## 2. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Dùng chung kết quả đo `prelabel_report.md` của nhóm (`s02f46`: công sửa 2,5 vs vẽ mới 5,0, giảm 50%) | `check_setup.py --counts` cho thấy 6 lô có 145–220 box/lô, `lo2` là lô duy nhất có `Truck` (11) và `Bus` (4) | Đưa số liệu `--counts` và sai số tự nhiên PointPillars vào `audit_plan.md` |
| Lô của tôi ở vòng 1 (`lo1`, `lo2`) | `lo1` nghi `L-Z`, `L-XY`, `L-YAW`; `lo2` nghi `L-XY` | `batch_report.json`: `lo1` `Cyclist` `ground_gap +0,444 m`, `Car` `shift_xy 0,293 m`; `lo2` `Car` `shift_xy 0,481 m` | Chuyển `P2` mở CVAT xác minh trên view Side/Front và Top + camera ở Vòng 2 |
| Lô của tôi ở vòng 2 (`lo6`) | `lo6` bị lỗi cả lô **`L-Z`** (`+0,5 m`); không bị `L-YAW` | `s03f57:p16` (`Car`) đáy bay cao hơn mặt đất `~0,5 m`; `s05f41:p22` và `s01f56:p6` (`Cyclist`) thực chất là cây ven đường (`E6`) | Sửa `--dz -0.5` và drop 2 box cây ra `lo6_fixed.json`; `P2` đã xác minh Vòng 3 (`s04f47:p8`, `s05f41:p7`) đạt |
| Lô của tôi ở vòng 3 (`lo5`) | `lo5` giữ **`L-NONE`** (chỉ có lỗi lẻ rải rác) | Mở 2 box trên `D25-N15-V3-lo5`: `s04f13:p17` (`Car`) bo thiếu kích thước (`E3`), `s01f18:p13` (`Cyclist`) là box ma cây (`E6`) | Giữ nguyên không sửa cả lô; chuyển 2 ví dụ lỗi lẻ cho `P3` đưa vào phiếu lỗi `TK-3` |
| Một cảnh báo của script mà tôi cho là nhầm | `lo6:L-YAW` (`cyclist_opposite_yaw_rate = 37,0%`, 10/27 cặp) | Mở camera kiểm chứng 2 box `Cyclist` bị cờ (`s05f41:p22`, `s01f56:p6`) thì cả 2 đều là **cây ven đường (`E6`)**, và QC `10` box cũng không có `E1` | Bác bỏ `L-YAW` cho `lo6`, chỉ giữ `L-Z` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `s04f13:p17` (`Car` trong `lo5`) | Số đo `ground_gap = 0,0 m`, `333` điểm LiDAR, đúng class `Car`; nhưng khi soi kỹ 3 mặt cắt Top/Side/Front thấy box bo không chuẩn, không bao trọn hết vật (`E3`) | Ghi nhận lỗi lẻ `E3` vào `audit_log.csv` để đưa vào báo cáo lỗi model |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: ban đầu thấy `lo6` vừa có cờ `L-YAW` (`37%`) vừa có tới `7/10` box `E6` trong mẫu QC nên từng cân nhắc `Rework`; nhưng khi đối chiếu ảnh camera (`s05f41:p22`, `s01f56:p6`) và thấy tỷ lệ `E6` cao đồng đều ở `lo3` (`4/11`), `lo4` (`4/9`), `lo5` (`4/9`) do lỗi cố hữu vẽ vào tán cây của PointPillars, tôi giữ quyết định `Release` cho `lo6` vì lỗi `L-Z` đã sửa sạch (`ground_gap` `Car` từ `+0,527 m` về `+0,018 m`). Điều còn bỏ sót/chưa kiểm hết là tỷ lệ box ma `E6` có `≥ 5` điểm LiDAR trên toàn bộ 6 lô và mâu thuẫn giữa Vòng 3 (`E7`) và QC (`0 E7`) ở `lo1`.

## 3. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - **Khác biệt:** Lỗi cả lô (`L-*`) là sai lệch **lặp có hệ thống trên nhiều box của cả một class hoặc toàn lô** (thường khắc phục được bằng một phép biến đổi chung trong `fix_lot.py`), còn lỗi một box (`E1`–`E8`) chỉ là sai sót **rải rác trên từng vật thể đơn lẻ** (như box ma ở bụi cây `E6`, bo thiếu kích thước `E3`) và không làm lô thành hỏng.
   - **Ví dụ xác minh:** Mã **`L-Z`** trên **`lo6`**. Trên bản gốc `data/lo6/prelabel.json`, `batch_report.json` ghi nhận đáy box (`z - h/2`) lệch dương đồng loạt: `Car` có `median_base = -1,230 m` (so với `REF_BASE = -1,74 m`) và `median_ground_gap = +0,527 m` (`n_ground = 79` box trong `< 30 m`); `Cyclist` có `median_ground_gap = +0,818 m` (`n_ground = 40`). Quan sát trực quan `s03f57:p16` trên Side/Front xác nhận đáy box bay cao hơn mặt đất `~0,5 m`.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - **Tiêu chuẩn giữ / hoàn tác:** Giữ phép sửa khi chạy lại `batch_checks.py --fixed` thấy cờ lỗi cả lô biến mất, các chỉ số trung vị tiến sát chuẩn mặt đất/Bảng 4.3, số cờ box giảm (và không phát sinh sai lệch mới trên class khác), đồng thời xác minh trực quan trên **ít nhất 2 box khác** đạt yêu cầu. Hoàn tác ngay nếu chỉ số xấu đi hoặc công sửa vượt `1,2` lần bản gốc.
   - **Số liệu trước/sau trên `lo6` (phép sửa `fix_lot.py --dz -0.5`):**
     - *Trước sửa:* `Car` `median_base = -1,23 m`, `median_ground_gap = +0,527 m`, gắn cờ `lo6:L-Z`, tổng số cờ box 6 lô là `516`.
     - *Sau sửa (`lo6_fixed.json`):* `Car` `median_base = -1,73 m` (lệch chỉ `0,01 m` so với `REF_BASE = -1,74 m`), `med_gap = +0,018 m`, cờ `lo6:L-Z` biến mất hoàn toàn, tổng cờ box giảm từ `516` xuống `454` (giảm `62` cờ trên `lo6`).
     - *Cách xác minh trên box khác:* Đẩy `ket-qua/lo6_fixed.json` lên CVAT ở Vòng 3 và để thành viên khác (`P2`) mở 2 box chưa mở ở Vòng 2 (`s04f47:p8` `gap +0,603 → +0,103 m`, `s05f41:p7` `gap +0,567 → +0,067 m`), xác nhận trên Side/Front và camera đáy hộp đã gần chạm mặt đường.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Nhóm bắt buộc chọn quyết định **`Hold`** (giữ nguyên `Hold` đến lúc nộp, vẫn kiểm hết cả 7 box của lô đó và bù thêm từ lô khác cho đủ `60` box QC), đồng thời ghi rõ trường **`qc_shortfall`** (nêu lý do chỉ còn 7 box đủ điều kiện trong bán kính `50 m` sau sửa) và **`root_cause`** phù hợp trong **`ket-qua/diagnosis.json`**, kèm giải trình trong **`ket-qua/decision.md`**.
