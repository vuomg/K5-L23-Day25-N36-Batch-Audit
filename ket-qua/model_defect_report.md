# Báo cáo lỗi model · Nhóm N36

## 1. Tóm tắt

Bốn lô có lỗi cả lô và đã sửa, mỗi lô bằng một phép biến đổi: lo1 lệch ngang khoảng 0,5 m ở mọi class, lo3 Cyclist quay ngược đầu, lo4 box Car nhỏ hơn thường lệ 14%, lo6 box nổi cao khoảng 0,46 m. lo2 và lo5 không có chỉ số cả lô nào vượt ngưỡng.

Sau khi sửa, lỗi lẻ lớn nhất còn lại là **box ma**: 28/60 box trong mẫu QC, trong đó có box đặt ngay trên xe thu dữ liệu.

Cách kiểm: 40 lượt mở box trên ảnh camera, 60 box QC trên ảnh camera và điểm LiDAR, đối chiếu thêm với 3 detector bỏ phiếu.

## 2. Lỗi theo class × khoảng cách × batch

Mỗi ô là số box bị ít nhất một cờ E2, E3 hoặc E6 trên tổng số box. Lô đã sửa ghi "trước → sau". Khoảng cách tính theo mặt bằng. Ba cờ này không đo hướng, nên lỗi của lo3 không hiện ở đây.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 10/29 → 11/29 | 22/55 → 20/55 | 24/57 → 22/57 | flags.csv |
| lo1 | Cyclist | 7/9 → 7/9 | 23/35 → 23/35 | 8/25 → 8/25 | flags.csv |
| lo2 | Car | 1/17 | 3/17 | 4/27 | flags.csv |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 | flags.csv |
| lo3 | Car | 4/31 | 6/43 | 23/64 | flags.csv |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 | flags.csv |
| lo4 | Car | 17/28 → 11/28 | 24/51 → 15/51 | 24/56 → 13/56 | flags.csv |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 | flags.csv |
| lo5 | Car | 8/29 | 17/36 | 16/58 | flags.csv |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 | flags.csv |
| lo6 | Car | 29/32 → 8/32 | 32/51 → 19/51 | 32/45 → 14/45 | flags.csv |
| lo6 | Cyclist | 9/9 → 5/9 | 25/31 → 21/31 | 6/19 → 9/19 | flags.csv |

Lỗi vị trí của lo1 ít thể hiện qua ba cờ này (chủ yếu qua E6: 18 → 5); bằng chứng chính là độ khớp điểm LiDAR (Car 0,54 → 0,74; Cyclist 0,48 → 0,81). Tỉ lệ cờ cao còn lại ở Cyclist chủ yếu là E2, xuất hiện cả ở lô không lỗi độ cao.

### 2.1 Đối chiếu bằng 3 detector bỏ phiếu

Ba detector OpenPCDet huấn luyện trên nuScenes (TransFusion-L, VoxelNeXt, CenterPoint-PointPillar) chạy trên cùng điểm LiDAR, lấy từ repo `cuboid-qc` (`src/vote_detect.py`, `src/vote_review.py`). Một box được coi là có vote khi ít nhất 2 detector đồng ý. Bảng dưới là Car trong 50 m, trung vị của (box pre-label − box vote) trên các box có vote.

| Batch | Car có vote / tổng | Lệch x; y (m) | Lệch đáy (m) | Tỉ lệ dài; rộng; cao |
|---|---:|---|---:|---|
| lo1 | 63/141 → 65/142 | +0,31; −0,36 → −0,06; 0,00 | 0,03 | 0,91; 0,92; 0,91 |
| lo2 | 52/61 | +0,07; 0,00 | −0,05 | 0,93; 0,97; 0,92 |
| lo3 | 64/138 | 0,00; −0,05 | 0,02 | 0,93; 0,93; 0,91 |
| lo4 | 80/135 | −0,04; −0,02 | −0,01 | 0,79; 0,80; 0,78 → 0,92; 0,93; 0,91 |
| lo5 | 58/123 | 0,00; −0,02 | 0,00 | 0,93; 0,94; 0,94 |
| lo6 | 59/128 | −0,09; −0,04 | +0,45 → −0,01 | 0,91; 0,94; 0,91 |

Vote xác nhận độc lập ba phép sửa của lo1, lo4, lo6: sau sửa, ba lô này ngang với các lô không có lỗi đó.

Giới hạn của vote:

- Không kết luận được về hướng: ngay ở lô không lỗi, 10–50% box bị vote cho là ngược đầu. lo3 vì vậy dựa vào ảnh camera.
- Khớp Cyclist và Pedestrian rất kém (ví dụ 6/69 Cyclist ở lo1), nên "0 vote" một mình không chứng minh box ma.
- Detector học trên nuScenes, khác cảm biến và khác quy ước kích thước.

### 2.2 QC 60 box (sau sửa)

| Class | Box ma (E6) | Ghi chú |
|---|---:|---|
| Car | 15/36 | bụi cây, hàng rào, xe máy hoặc xe đạp đỗ, mặt đường trống, xe thu dữ liệu |
| Cyclist | 9/18 | phần lớn là bụi cây, cọc, hàng rào |
| Pedestrian | 3/3 | cột, thân cây, vật đứng mảnh |
| Truck | 1/2 | box trên xe thu dữ liệu |
| Bus | 0/1 | |

Ngoài E6 còn: 2 lỗi sai class (lo3 xe tải nhỏ gắn nhãn Car; lo5 người đứng cạnh xe đạp gắn nhãn Cyclist) và 1 lỗi lệch tâm ở lo2.

### 2.3 Box trên xe thu dữ liệu

Có 31 box có tâm cách gốc cảm biến dưới 2 m, tức nằm trên chính xe thu: lo1 6, lo2 1 (Truck), lo3 7, lo4 5, lo5 5, lo6 7. Lỗi này lặp ở cả sáu lô và lọc được bằng một điều kiện khoảng cách ([TK-6](tickets/TK-6.md)).

## 3. Nguyên nhân gốc

Đây là suy luận từ dạng lỗi, chưa kiểm được trên pipeline tạo pre-label.

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | cảm biến (hiệu chỉnh hoặc phép đổi toạ độ) | mọi class lệch cùng một vector trong hệ toạ độ cảm biến, không phụ thuộc hướng của box |
| lo3 | model (nhầm đầu đuôi trên Cyclist) | chỉ Cyclist quay ngược; 6 Car mở ở cùng lô đều đúng hướng |
| lo4 | model (kích thước dự đoán cho Car) | chỉ Car co nhỏ; Cyclist cùng lô 1,90 × 0,68 × 1,77 m, bình thường |
| lo6 | quy trình (sai độ cao cảm biến khi tạo pre-label) | mọi class cùng nổi một khoảng gần bằng nhau |

Điểm yếu chung của model, thấy ở nhiều lô nên không tính là lỗi riêng của lô:

- Box ma, gồm cả box trên xe thu dữ liệu ([TK-6](tickets/TK-6.md), [TK-7](tickets/TK-7.md)).
- Box Car ngắn hơn nhãn chuẩn VF (khoảng 4,0 m so với 4,42 m).

## 4. So với Day 24

Số Day 24 lấy từ hồ sơ nhóm N26, mới đo trên phần L4 lượt kiểm K1 nên là số tạm.

- **Ngược đầu (E1):** Day 24 script bắt 0/5 lỗi ngược đầu. Hôm nay lỗi này lặp lại thành lỗi cả lô ở lo3, và chỉ số hình học vẫn yếu (11 cặp); vote 3 detector cũng không phân định được. Phải xem ảnh camera mới chắc.
- **Lệch tâm (E7):** Day 24 luật lệch tâm bắn 12 cờ, chỉ 3 khớp audit (precision 25%), vì LiDAR chỉ thấy mặt gần nên tâm điểm luôn lệch. Hôm nay đổi cách đo sang phép dịch làm nhiều điểm lọt vào box nhất, tách được lo1 khỏi năm lô còn lại.
- **Khác nhau:** lỗi người gán ở Day 24 rải từng box (đáy, che khuất, thiếu box); lỗi cả lô hôm nay lặp trên cả class và sửa được bằng một phép biến đổi.

## 5. Chưa xem

- Chưa mở box nào trực tiếp trong CVAT.
- lo5: ba box mở trong lượt audit đều bị che; một số box QC của lô này chấm với độ chắc thấp.
- lo3 sau sửa: hai Cyclist mở để xác minh đều không nhìn rõ; box QC lo3 s05f12 p4 đúng hướng.
- Bus và Truck của lo2 (dưới 10 box mỗi class) không được xét.
- Thiếu box (E5) và đánh dấu bị che (E8) chưa được đánh giá. Box ngoài 50 m không được xét.
