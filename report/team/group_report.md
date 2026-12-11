# Báo cáo nhóm · Day 25 · Batch Audit

- **Mã nhóm:** `N15` · **Lớp / Level:** `K5-L2`
- **URL fork public:** `https://github.com/twilightzone2914/K5-L2-DAY25-MaiQuangKhai-Batch-Audit`
- **Phân công thành viên:** Xem chi tiết tại [`TEAM.md`](../../TEAM.md) (`P1` Mai Quang Khải `202603204`, `P2` Nguyễn Gia Huy `202603215`, `P3` Nguyễn Quốc Khánh `202603238`, `P4` Đoàn Quang Minh `202603228`).

## 1. Tổng hợp 6 batch (chẩn đoán, phép sửa, QC và quyết định)

- **Ngân sách mở box T4:** Đã dùng **`32/40`** lượt (`opened=Y` trong [`ket-qua/audit_log.csv`](../../ket-qua/audit_log.csv), còn dư `8` lượt; `P1`: 5, `P2`: 8, `P3`: 10, `P4`: 9).
- **QC T6:** Rút mẫu `60` box trong bán kính `50 m` bằng `random.seed("N15")` ([`ket-qua/qc.csv`](../../ket-qua/qc.csv), đủ `≥ 9` box mỗi lô).

| Batch | Chẩn đoán ban đầu | Phép sửa giữ lại (`final_file`) | Kết quả QC (`qc.csv`) | Quyết định | Nguyên nhân gốc |
| --- | --- | --- | --- | --- | --- |
| `lo1` | `L-XY` (`Car` `0,293 m`, `Cyclist` `0,308 m`) | Mới xóa 2 box ma `Cyclist` (`lo1_fixed.json`), chưa dịch cả lô | `10` box: `0` nặng, `2` chính (`E6` 1/10) | **Rework** | `quy trình` |
| `lo2` | `L-NONE` (nhiễu `L-XY` `Car` `0,481 m` do hiệu ứng chữ L) | Giữ nguyên (`lo2_fixed.json`, SHA khớp gốc) | `11` box: `0` nặng, `3` chính (`E3` 3/11, `0` `E7`) | **Release** | `model` |
| `lo3` | `L-YAW` (`Cyclist` ngược `180°`, `41,2%`) | Xoay `Cyclist` `dyaw = 3,141593` + xóa 1 box ma (`lo3_fixed.json`) | `11` box: `4` nặng, `5` chính (`E6` 4/11, `0` `E1`) | **Release** | `quy trình` |
| `lo4` | `L-SIZE` (`Car` thu nhỏ `0,85×`, `0%` Bảng 4.3) | Phóng `Car` `scale = 1,1765 --keep-base` + xóa 1 box ma (`lo4_fixed.json`) | `9` box: `4` nặng, `0` chính (`E6` 4/9, `0` `E3`) | **Release** | `quy trình` |
| `lo5` | `L-NONE` (`Car` đáy `-1,62 m`, `4,12×1,74×1,50 m`) | Giữ nguyên pre-label gốc (`""`) | `9` box: `5` nặng, `0` chính (`E6` 4/9) | **Release** | `model` |
| `lo6` | `L-Z` (toàn lô nâng `+0,5 m`, `Car` `gap +0,527 m`) | Hạ toàn lô `dz = -0,5` + xóa 2 box ma (`lo6_fixed.json`) | `10` box: `6` nặng, `1` chính (`E6` 7/10, `0` `E2`) | **Release** | `quy trình` |

## 2. Dẫn chứng trong thư mục bài nộp ([`ket-qua/`](../../ket-qua/))

- **T1 (Đo mốc đối chiếu):** [`prelabel_report.md`](../../ket-qua/prelabel_report.md) — trên frame Day 24 `s02f46`, công sửa pre-label là `2,5` so với `5,0` khi vẽ mới (giảm `50%`).
- **T2 (Kế hoạch & ngân sách):** [`audit_plan.md`](../../ket-qua/audit_plan.md) — đã push trước 15:00 (`2d38582`), tổng phân bổ `40` lượt soi.
- **T3 (Script đo cả lô):** [`src/batch_checks.py`](../../src/batch_checks.py), [`batch_report.json`](../../ket-qua/batch_report.json), [`flags.csv`](../../ket-qua/flags.csv), [`script_note.md`](../../ket-qua/script_note.md).
- **T4 (Mở box, sửa & xác minh):** [`audit_log.csv`](../../ket-qua/audit_log.csv), [`fix_log.csv`](../../ket-qua/fix_log.csv), [`batch_report_sau_sua.json`](../../ket-qua/batch_report_sau_sua.json), các tệp `lo1_fixed.json`, `lo2_fixed.json`, `lo3_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json`.
- **T5 (Báo cáo lỗi model & phiếu lỗi):** [`model_defect_report.md`](../../ket-qua/model_defect_report.md) và 4 phiếu [`TK-1.md`](../../ket-qua/tickets/TK-1.md), [`TK-2.md`](../../ket-qua/tickets/TK-2.md), [`TK-3.md`](../../ket-qua/tickets/TK-3.md), [`TK-4.md`](../../ket-qua/tickets/TK-4.md).
- **T6 (QC & khóa bài `lock-d25`):** [`qc.csv`](../../ket-qua/qc.csv), [`decision.md`](../../ket-qua/decision.md), [`diagnosis.json`](../../ket-qua/diagnosis.json).
- **T7–T8 (Trình bày & báo cáo cá nhân):** [`present.pdf`](../../ket-qua/present.pdf) và 4 báo cáo cá nhân trong [`report/team/`](./).

## 3. Kết luận sau phản biện và điều nhóm bỏ sót

- **Giữ nguyên phán quyết đã khóa tại `lock-d25` (không tạo `verdict_revised.json`):**
  - Ba lô có lỗi cả lô đã sửa sạch (`lo3: L-YAW`, `lo4: L-SIZE`, `lo6: L-Z`) đều được xác minh Vòng 3 trên 2 box khác và không còn lặp lỗi gốc trong QC (`0 E1` ở `lo3`, `0 E3` ở `lo4`, `0 E2` ở `lo6`).
  - Tỷ lệ `E6 > 30%` trong `qc.csv` ở `lo3` (`4/11`), `lo4` (`4/9`), `lo5` (`4/9`), `lo6` (`7/10`) là lỗi cố hữu của model PointPillars vẽ nhầm vào cây/bụi rậm ven đường trên mọi lô (đã ghi ở `TK-3`), nên theo luật README vẫn giữ `Release`.
  - `lo1` giữ `Rework` (`root_cause: quy trình`) vì Vòng 3 ghi nhận box vẫn không ôm trọn xe và chưa chạm đất, trong khi nhóm chưa thực hiện phép dịch ngang cả lô cho `L-XY`.
- **Điều nhóm bỏ sót / chưa kiểm hết:**
  - Chưa đo được tỷ lệ thiếu box thật (`E5`) và tỷ lệ box ma trong tán cây có `≥ 5` điểm LiDAR trên toàn bộ 6 lô do giới hạn ngân sách `40` lượt.
  - Chưa kiểm riêng đủ sâu nhóm mẫu nhỏ `Bus` (`n=2`) và `Truck` (`n=8`) ở `lo2`, cũng như chưa đối chiếu lại mâu thuẫn giữa Vòng 3 (`E7`) và QC (`0 E7`) ở `lo1`.
  - Phép hạ `lo6` (`dz = -0,5 m`) đưa `Car` về hở đất `0,02 m` (hơi sát mặt đường hơn mức `~0,10 m` ở các lô sạch khác).
