# Quyết định cho 6 batch · Nhóm N36

Seed QC: `random.seed("N36")` · lệnh: `python scripts/qc_sample.py draw data --group N36 --fixed ket-qua --out ket-qua/qc.csv` · số box: 60, đã chấm đủ.

Cách chấm: xem box trên ảnh camera và điểm LiDAR, có thêm ý kiến của 3 detector bỏ phiếu (cột `note`, `vote k/3`). Vote chỉ là ý kiến thứ hai, không phải nhãn đúng.

| Batch | Quyết định | Lỗi hàng loạt | Mẫu QC | Số lỗi `chinh` | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---:|---|---|
| lo1 | Release | L-XY, đã sửa | 8 | 4 | 0 | cảm biến | dịch tốt nhất (−0,37; 0,36) → (0; 0); vote: Car lệch (+0,31; −0,36) → (−0,06; 0,00) |
| lo2 | Release | L-NONE | 11 | 1 | 1 | | không chỉ số nào vượt ngưỡng; thêm 1 lỗi `nhe` (E7) |
| lo3 | Release | L-YAW trên Cyclist, đã sửa | 10 | 5 | 0 | model | 5/5 Cyclist nhìn rõ quay ngược; cặp ngược chiều 73% → 27% |
| lo4 | Release | L-SIZE trên Car, đã sửa | 9 | 1 | 2 | model | Car dài 3,54 → 4,11 m; vote: tỉ lệ kích thước 0,79 → 0,92 |
| lo5 | Release | L-NONE | 12 | 8 | 1 | | không chỉ số cả lô nào vượt ngưỡng |
| lo6 | Release | L-Z, đã sửa | 10 | 6 | 1 | quy trình | hở mặt đất 0,52 → 0,06 m (Car); vote: đáy lệch +0,45 → −0,01 m |

## Khác với gợi ý của `qc_sample.py`

Lệnh `summary` gợi ý **Rework** cho lo1, lo3, lo4, lo5, lo6 vì E6 (box ma) chiếm hơn 30% mẫu; chỉ lo2 được gợi ý Release.

| Batch | E6 trong mẫu | Box Car không được vote (trên mọi Car trong 50 m, sau sửa) | Gợi ý của lệnh |
|---|---:|---:|---|
| lo1 | 4/8 | 54% | Rework |
| lo2 | 2/11 | 15% | Release |
| lo3 | 4/10 | 54% | Rework |
| lo4 | 3/9 | 41% | Rework |
| lo5 | 8/12 | 53% | Rework |
| lo6 | 7/10 | 54% | Rework |

Nhóm vẫn chọn Release vì:

- Box ma không phải thứ phép sửa còn để sót: nó có ở cả lô có lỗi và lô không có lỗi cả lô (lo5).
- Tỉ lệ Car không được vote gần bằng nhau ở lo1, lo3, lo5, lo6 (53–54%), lo4 thấp hơn (41%). Không lô nào trong nhóm này lệch rõ so với các lô còn lại.
- Chênh lệch E6 giữa các lô trong mẫu (3/9 đến 7/10) nằm trong dao động của mẫu 8–12 box.
- README: "Các lô khác của cùng model cũng lệch y như vậy → Release"; RUBRIC: lỗi lẻ mà model nào cũng có không làm lô hỏng. Box ma được ghi vào [phiếu TK-6 và TK-7](tickets/) và [báo cáo lỗi model](model_defect_report.md).

Rủi ro của quyết định này:

- "Release" ở đây nghĩa là không còn lỗi cả lô, **không** có nghĩa lô đã sạch. Người gán vẫn phải xoá nhiều box ma, nhất là ở lo5 và lo6.
- Nếu coach coi tỉ lệ box ma cao là lô còn hỏng thì các lô trên phải là Rework.
- lo2 ít box ma hơn hẳn. File lo2 không có `pp_score`, nên nhóm không chắc nó cùng nguồn với năm lô kia.
- Một số box lo5 chấm với độ chắc thấp vì ảnh bị che.

Luật quyết định nhóm dùng: luật trong README.
