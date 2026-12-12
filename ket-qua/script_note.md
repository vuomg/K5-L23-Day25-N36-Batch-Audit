# Ghi chú script · Nhóm N36

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

| Quy tắc | Ngưỡng cảnh báo | Bắt được |
|---|---|---|
| `batch_rule_base` (L-Z) | trung vị (đáy box − mặt đất quanh box) > 0,3 m ở cả Car và Cyclist | lo6: Car 0,52 m, Cyclist 0,56 m (các lô khác, Car: 0,05–0,14 m) |
| `batch_rule_size` (L-SIZE) | tỉ lệ kích thước (trung bình nhân dài, rộng, cao) lệch > 8% so với mức thường gặp của model | lo4 Car: 3,54 × 1,49 × 1,27 m, tỉ lệ 0,86; 0% nằm trong Bảng 4.3 |
| `batch_rule_xy` (L-XY) | phép dịch khớp điểm LiDAR nhất > 0,25 m ở cả Car và Cyclist | lo1: Car (−0,37; 0,33), Cyclist (−0,36; 0,38) |
| `batch_rule_yaw` (L-YAW) | > 60% cặp Cyclist–Car (cách ≤ 8 m, cùng trục đường) ngược chiều, tối thiểu 10 cặp | lo3: 73% trên 11 cặp. Số cặp ít, đã xác nhận bằng ảnh camera (5/5 Cyclist nhìn rõ quay ngược) |

## 2. Cảnh báo nhầm đã thấy

- Quy tắc mẫu ban đầu (so đáy box với đáy tham chiếu, ngưỡng 0,25 m) cảnh báo L-Z cho lo1, lo3, lo4, lo6. Chỉ lo6 hở thật so với mặt đất; ba lô kia do mặt đường địa phương và vài người đi bộ.
- Sau khi sửa vị trí lo1, Cyclist của lo1 hở 0,31 m (trước đó 0,21 m) vì vòng đo mặt đất dịch theo box, còn Car hở 0,08 m. Nhóm đổi quy tắc để đòi mọi class cùng hở.
- Nếu xét từng cạnh, lo2 bị coi là sai kích thước vì Car dài hơn 8,6% so với các lô khác, nhưng rộng và cao bình thường.
- lo4 trước sửa có phép dịch tốt nhất cho Car (−0,32; −0,11) dù không lệch vị trí: box quá nhỏ làm phép khớp trôi về phía mặt nhìn thấy. Sau khi sửa kích thước, phép dịch về (−0,03; −0,03).
- Quy tắc từng box E2 cảnh báo nhiều cả ở lô không lỗi độ cao (lo2: 15 box, lo3: 47, lo5: 61), nên không dùng một mình số cờ E2 để kết luận.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- Lỗi độ cao chỉ ở một class bị bỏ qua do quy tắc đòi mọi class cùng hở.
- Hướng: chỉ so Cyclist với Car, không phát hiện Car quay ngược; đường hai chiều cũng tạo cặp ngược chiều. Nhóm bù bằng ảnh camera.
- Box ma (E6), thiếu box (E5), sai class (E4): không có quy tắc cả lô, dựa vào lượt mở box và QC. QC cho thấy box ma là lỗi lẻ lớn nhất (28/60), kể cả box nằm trên xe thu dữ liệu mà script không cảnh báo.
- Đối chiếu thêm bằng 3 detector bỏ phiếu (`src/vote_detect.py`, `src/vote_review.py`): xác nhận L-XY, L-SIZE, L-Z; không kết luận được L-YAW vì ngay lô không lỗi cũng có 10–50% box bị vote cho là ngược đầu.
- Bus và Truck (chỉ ở lo2, dưới 10 box mỗi class) không được xét.
- lo2 không có `pp_score` và `pp_id`, kích thước khác các lô còn lại; script không cảnh báo, nên mở thêm vài box để tìm vật bị bỏ sót.
- Hệ toạ độ: README mô tả trục VF (x sang trái, đầu xe phía −y), nhưng file sáu lô dùng x là phía trước, y sang trái. Box chỉ khớp ảnh camera và `calib.json` theo cách này. Các quy tắc cả lô không phụ thuộc quy ước này.
