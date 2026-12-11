# TEAM · Day 25

- Mã nhóm: N15
- Lớp: K5-L2
- Fork public: `https://github.com/twilightzone2914/K5-L2-DAY25-MaiQuangKhai-Batch-Audit`

Mỗi người có một mã vai `P1` … `P4`; dùng đúng mã này trong mọi nhật ký (`audit_log.csv`, `fix_log.csv`, `qc.csv`), không ghi tên thật khi mô tả lỗi. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

*(Ghi chú MSSV: sử dụng phần số `202603xxx` của mã học viên `2A202603xxx` để khớp trình kiểm tra tự động `labkit` và tên tệp `report/team/<MSSV>_<HoTen>.md`.)*

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 202603204 | Mai Quang Khải | P1 | Phụ trách hướng dẫn & kế hoạch (`ket-qua/audit_plan.md` push trước 15:00, mã lỗi, luật quyết định, `ket-qua/diagnosis.json`, nhắc giờ/soát tên tệp & mốc Git); giữ task CVAT `lo6` |
| 202603215 | Nguyễn Gia Huy | P2 | Phụ trách script & máy chung (`src/batch_checks.py`, `scripts/fix_lot.py`, `ket-qua/batch_report.json`, `ket-qua/batch_report_sau_sua.json`, `ket-qua/script_note.md`, chạy `prelabel.py cost` & `checks.py` ở T1); giữ đủ 6 lô trên máy chung và task CVAT `lo1`, `lo2` |
| 202603238 | Nguyễn Quốc Khánh | P3 | Phụ trách nhật ký & báo cáo lỗi model (xử lý mẫu T1 và viết `ket-qua/prelabel_report.md`, gom `ket-qua/audit_log.csv` ≤ 40 lượt, `ket-qua/fix_log.csv`, `ket-qua/model_defect_report.md`, ≥ 3 phiếu `ket-qua/tickets/TK-*.md`); giữ task CVAT `lo3`, `lo4` |
| 202603228 | Đoàn Quang Minh | P4 | Phụ trách QC & tổng hợp trình bày (phối hợp T1, rút mẫu & tổng hợp `ket-qua/qc.csv` ≥ 60 box và ≥ 8 box/lô, `ket-qua/decision.md`, `report/team/group_report.md`, slide `ket-qua/present.pdf`); giữ task CVAT `lo5` |

## Chia vòng

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | Mai Quang Khải (`P1`) |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | Nguyễn Gia Huy (`P2`) |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | Nguyễn Quốc Khánh (`P3`) |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | Đoàn Quang Minh (`P4`) |
| Phần việc thành viên thứ 5 (chia trong nhóm 4): nhắc giờ, đổi vòng, tên tệp, slide | `P1` nhắc giờ (`timer-lab-25.html`), đổi vòng & soát tên tệp bằng `labkit`; `P4` tổng hợp slide `ket-qua/present.pdf` |

## Quy trình vận hành máy & mốc tự soát (`CHECKPOINTS.md`)

| Máy | Dữ liệu `data/` | Task CVAT gốc (không tạo lại khi đổi vòng) | Lệnh kiểm môi trường & chấm QC ở T6 |
| --- | --- | --- | --- |
| Máy `P2` *(máy chung)* | Đủ 6 lô (`lo1` … `lo6`) | `D25-N15-lo1`, `D25-N15-lo2` | `check_setup.py --data data`; chạy script toàn lô, rút mẫu QC, chấm QC `lo1`, `lo2` |
| Máy `P3` | `lo3`, `lo4` | `D25-N15-lo3`, `D25-N15-lo4` | `check_setup.py --data data --lots lo3 lo4`; chấm QC `lo3`, `lo4` |
| Máy `P4` | `lo5` | `D25-N15-lo5` | `check_setup.py --data data --lots lo5`; chấm QC `lo5` |
| Máy `P1` | `lo6` | `D25-N15-lo6` | `check_setup.py --data data --lots lo6`; chấm QC `lo6` |

- **T1 (14:10–14:40):** `P2` tạo pre-label cho 1 frame Day 24 + đẩy task T1 + chạy `checks.py` Day 24 & 3 lệnh `prelabel.py cost`; `P3` và `P4` sửa 10 box đầu theo `pp_id` trên CVAT và hoàn tất `ket-qua/prelabel_report.md`.
- **T2 (14:40–15:00):** `P2` chạy `check_setup.py --data data --counts`; `P1` hoàn tất `ket-qua/audit_plan.md`, chạy `python -m labkit --checkpoint plan` và **push trước 15:00**.
- **T3 (15:00–15:50):** `P2` viết `src/batch_checks.py`, xuất `ket-qua/batch_report.json`, `ket-qua/flags.csv`, viết `ket-qua/script_note.md`, soát `--checkpoint script`.
- **T4 (15:50–16:45):** Làm lô nào thì sang ngồi máy đang giữ task gốc của lô đó, không tạo lại task. Cuối T4 chuyển `lo<n>_fixed.json` về máy chung `P2` để xuất `ket-qua/batch_report_sau_sua.json`, cập nhật chỗ cảnh báo nhầm/bỏ sót vào `ket-qua/script_note.md`; `P3` chốt `audit_log.csv` & `fix_log.csv`, soát `--checkpoint audit`.
- **T5–T6 (16:45–17:25):** `P3` hoàn tất `model_defect_report.md` + ≥ 3 `tickets/TK-*.md`; `P4` rút mẫu `qc_sample.py draw data --group N15 --fixed ket-qua --out ket-qua/qc.csv`, cả 4 máy chấm phần lô mình giữ rồi gom về `qc.csv` + `decision.md` (ghi `random.seed("N15")`); `P1` chốt `diagnosis.json`, chạy `git add TEAM.md src ket-qua` + `python -m labkit --checkpoint lock`, tag và push **`lock-d25` trước 17:25** (từ sau mốc này tuyệt đối không sửa các tệp đã khóa).
- **T7–T8 (17:25–18:00):** Mỗi người ghi một quyết định mình đã đổi sau khi mở box và "điều tôi bỏ sót" đưa vào Slide 4 của `ket-qua/present.pdf`; nếu đổi phán quyết sau phản biện chỉ ghi vào `ket-qua/verdict_revised.json`; hoàn tất `report/team/group_report.md` và 4 báo cáo cá nhân `report/team/<MSSV>_<HoTen>.md` (kèm 3 câu Exit Ticket), chạy `--checkpoint submit` và push tag **`submit-d25`**.
