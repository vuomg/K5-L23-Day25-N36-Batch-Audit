# TEAM · Day 25

- Mã nhóm: N36
- Lớp: K5-L23

Mỗi người có một mã vai `P1` … `P4`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202604052 | Nguyễn Quốc Vương (`vuomg`) | P1 | lo1; 15 box QC; 10 lượt mở box; kế hoạch và slide |
| 2A202604053 | Ngô Trí Anh (`AnhNgo1702`) | P2 | lo3; 15 box QC; 10 lượt mở box; script |
| 2A202603207 | Nguyễn Thái Dương (`Duongbotroll`) | P3 | lo4; 15 box QC; 10 lượt mở box; nhật ký sửa và báo cáo lỗi model |
| 2A202603345 | Nguyễn Tuấn Dũng (`dungn201100-eng`) | P4 | lo6; 15 box QC; 10 lượt mở box; quyết định và báo cáo nhóm |

## Chia vòng

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

## Chia đều việc rà soát

Mỗi người kiểm một lô đã sửa, 15 box trong `qc.csv` và 10 lượt mở box trong `audit_log.csv`. Số dòng tính từ dòng dữ liệu đầu tiên, không kể dòng tiêu đề.

| Mã vai | Lô đã sửa | Dòng `qc.csv` | Dòng `audit_log.csv` | Phiếu lỗi | Người kiểm chéo |
| --- | --- | --- | --- | --- | --- |
| P1 | lo1 | 1–15 | 1–10 | TK-3, TK-5 | P2 |
| P2 | lo3 | 16–30 | 11–20 | TK-4, TK-6 | P3 |
| P3 | lo4 | 31–45 | 21–30 | TK-2, TK-7 | P4 |
| P4 | lo6 | 46–60 | 31–40 | TK-1 | P1 |

## Tệp mỗi người phụ trách

Người phụ trách xem lại, sửa chỗ chưa đúng và tự commit phần của mình bằng tài khoản git của mình.

| Mã vai | Tệp |
| --- | --- |
| P1 | `TEAM.md`, `ket-qua/audit_plan.md`, `present.pdf`, `lo1_fixed.json` |
| P2 | `src/batch_checks.py`, `src/vote_detect.py`, `src/vote_review.py`, `ket-qua/script_note.md`, `batch_report*.json`, `flags.csv`, `lo3_fixed.json` |
| P3 | `ket-qua/model_defect_report.md`, `fix_log.csv`, `lo4_fixed.json` |
| P4 | `ket-qua/decision.md`, `diagnosis.json`, `prelabel_report.md`, `lo6_fixed.json`, `report/team/group_report.md` |

`qc.csv` và `audit_log.csv` dùng chung: mỗi người chỉ sửa đúng các dòng của mình. Mỗi người còn một báo cáo riêng `report/team/<MSSV>_<HoTen>.md`.

Cột `reviewer` trong nhật ký: chỉ đổi thành mã vai ở những box bạn đã tự mở xem.

## Vai trò

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Nguyễn Quốc Vương |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Ngô Trí Anh |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Nguyễn Thái Dương |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Nguyễn Tuấn Dũng |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
