# Báo cáo nhóm · Day 25

- Mã nhóm: N36 · Level: K5-L23
- Phân công: [TEAM.md](../../TEAM.md)
- Có dùng Claude Code hỗ trợ trong quá trình làm.

## Sáu lô

Cột QC ghi số lỗi `chinh` hoặc `nang` trên số box mẫu.

| Lô | Chẩn đoán | Phép sửa giữ lại | Kết quả QC | Quyết định |
|---|---|---|---|---|
| lo1 | L-XY, mọi class | dx −0,37; dy +0,36 | 4/8 | Release |
| lo2 | L-NONE | không | 2/11 | Release |
| lo3 | L-YAW, Cyclist | xoay 180° | 5/10 | Release |
| lo4 | L-SIZE, Car | phóng 1,16, giữ đáy | 3/9 | Release |
| lo5 | L-NONE | không | 9/12 | Release |
| lo6 | L-Z, mọi class | dz −0,46 | 7/10 | Release |

Phần lớn lỗi QC là box ma. Đây là lỗi lẻ có ở mọi lô, nên nhóm không theo gợi ý Rework của `qc_sample.py`; lý do và rủi ro ghi trong [quyết định](../../ket-qua/decision.md).

## Dẫn chứng

- [Kế hoạch](../../ket-qua/audit_plan.md) và [ghi chú script](../../ket-qua/script_note.md)
- [Báo cáo trước sửa](../../ket-qua/batch_report.json) và [sau sửa](../../ket-qua/batch_report_sau_sua.json)
- [Nhật ký sửa](../../ket-qua/fix_log.csv), [nhật ký mở box](../../ket-qua/audit_log.csv) và [mẫu QC](../../ket-qua/qc.csv)
- [Báo cáo lỗi model](../../ket-qua/model_defect_report.md), phiếu lỗi trong [tickets](../../ket-qua/tickets/)
- [Quyết định](../../ket-qua/decision.md)

## Kết luận và điều nhóm bỏ sót

Coach chưa công bố đáp án cho nhóm trong hồ sơ này nên chưa đối chiếu được. Phần còn thiếu đã biết:

- T1 chưa làm đúng đề.
- Kế hoạch push sau hạn 15:00.
- Thiếu box (E5) và đánh dấu bị che (E8) chưa được đánh giá.
