# Kế hoạch kiểm định · Nhóm N36

Lập khi mới biết số box theo class của từng lô, chưa xem số đo hay mở box nào.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- H1 (độ cao): có ít nhất một lô bị L-Z trên Car, vì đây là class đông nhất (82–142 box mỗi lô) nên lỗi đặt đáy box sẽ ảnh hưởng nhiều nhất. Bác bỏ nếu trung vị đáy Car của cả 6 lô lệch không quá 0,15 m so với trung vị chung.
- H2 (kích thước): có ít nhất một lô bị L-SIZE trên Car. Bác bỏ nếu trung vị dài, rộng, cao của Car ở cả 6 lô lệch không quá 8% so với trung vị chung.
- H3 (hướng): lo1 bị L-YAW trên Cyclist, vì lo1 có nhiều Cyclist nhất (69/220 box). Bác bỏ nếu tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m không cao hơn trung vị các lô khác quá 20 điểm phần trăm.
- H4 (vị trí): có ít nhất một lô bị L-XY. Bác bỏ nếu độ lệch trung vị (theo x và y) giữa tâm box và tâm điểm LiDAR bên trong của cả 6 lô khác trung vị chung không quá 0,25 m.
- H5 (mẫu nhỏ): Bus (4 box) và Truck (11 box), chỉ có ở lo2, quá ít để kết luận lỗi cả lô. Bác bỏ nếu ≥ 2/3 số box mở của một trong hai class cùng mắc một lỗi rõ ràng.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car, Cyclist, Pedestrian, Truck, Bus | đáy tham chiếu trong README và trung vị 6 lô | lệch > 0,15 m |
| Trung vị (đáy box − mặt đất quanh box) | Car, Cyclist | các lô khác | khác > 0,15 m |
| Trung vị dài, rộng, cao | Car, Cyclist | trung vị 6 lô và Bảng 4.3 | lệch > 8% |
| Trung vị độ lệch x, y giữa tâm box và tâm điểm bên trong | Car | các lô khác | khác > 0,25 m |
| Tỉ lệ quay ngược (> 135°) so với Car gần nhất trong 8 m | Cyclist | các lô khác | cao hơn > 20 điểm phần trăm |
| Tỉ lệ box bị cờ E2, E3, E6 | mọi class | các lô khác | gấp đôi trung vị |

Chỉ cảnh báo trên class có từ 10 box trở lên trong lô.

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 4 | 2 | 1 | 7 |
| lo3 | 0 | 4 | 2 | 1 | 7 |
| lo4 | 0 | 4 | 2 | 1 | 7 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 0 | 6 |
| **Cộng** | 0 | 24 | 12 | 4 | **40** |

Cách rút box: lô có cảnh báo thì mở 3 box lệch nhiều nhất theo chỉ số bị cảnh báo và 1 box ngẫu nhiên (seed 36); lô không có cảnh báo thì mở 4 box ngẫu nhiên (seed 36). Lô không sửa thì lượt vòng 3 chuyển sang dự phòng.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một lô: mở tối đa 3 box bị cảnh báo, xem góc nhìn bên và camera để xác nhận trước khi sửa cả lô.
- Coi lô không có lỗi hàng loạt khi không chỉ số nào vượt ngưỡng; vẫn mở ngẫu nhiên 4 box để tránh bỏ sót.
- Kết luận là lỗi hàng loạt khi chỉ số vượt ngưỡng trên class có ≥ 10 box, khác rõ các lô còn lại, và ít nhất 2/3 box mở để xác nhận cùng mắc lỗi đó.
- Sau khi sửa: mở ít nhất 2 box khác để xác minh. Chỉ số xấu đi thì hoàn tác.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- thay đổi 15:15: độ cao chỉ xét (đáy box − mặt đất quanh box) > 0,3 m ở mọi class có đủ mẫu, thay cho ngưỡng 0,15 m so với đáy tham chiếu, vì đáy tham chiếu cảnh báo nhầm lo1, lo3, lo4 (đường dốc, người đi bộ trên vỉa hè) và riêng Cyclist của lo1 chênh 0,31 m trong khi Car chỉ 0,08 m.
- thay đổi 15:15: kích thước dùng trung bình nhân ba tỉ lệ dài, rộng, cao (ngưỡng 8%), vì xét từng cạnh thì lo2 bị cảnh báo chỉ do chiều dài.
- thay đổi 15:15: vị trí đo bằng phép dịch chung làm nhiều điểm LiDAR lọt vào box nhất, thay cho tâm điểm, vì tâm điểm luôn lệch về mặt gần cảm biến.
- thay đổi 15:15: hướng đo bằng tỉ lệ cặp Cyclist–Car trong 8 m ngược chiều (ngưỡng 60%), vì cách "Car gần nhất" chỉ chênh 1 điểm phần trăm quanh ngưỡng.
- thay đổi 03:53 (2026-12-13): mở box bằng ảnh camera có box chiếu lên thay cho CVAT, vì nhóm chưa mở được box trong buổi lab.
- thay đổi 03:53 (2026-12-13): lo3 dùng 20 lượt thay vì 7, vì nhiều Cyclist bị cây và lan can che, và 6 Car được mở để kiểm phép chiếu; lo2 còn 2 và lo5 còn 3 lượt để tổng đúng 40.
