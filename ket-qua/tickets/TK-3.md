# TK-3 · lo1: mọi box lệch ngang khoảng 0,5 m

- **Mã:** TK-3
- **Batch:** lo1
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** box khớp điểm LiDAR nhất khi dịch thêm x −0,37 m, y +0,36 m (khoảng 0,52 m), giống nhau ở Car và Cyclist.
- **Bằng chứng:** `batch_report.json` mục lo1 (`batch_rule_xy`); `fix_log.csv` dòng lo1. Chưa xem trong CVAT.
- **Ví dụ:** s04f15 p1 (Car, pp_id 64: 894 điểm trong box, sau sửa 2777), s04f15 p22 (Car, pp_id 72: 200 → 922), s05f39 p29 (Car, pp_id 650: 139 → 852).
- **Tác động:** cả 220 box của lô; lệch quá ngưỡng 0,3 m nên gần như box nào cũng phải sửa tay.
- **Đề nghị:** kiểm tra ma trận hiệu chỉnh hoặc phép đổi toạ độ cảm biến dùng cho lô này.
- **Đã làm:** `lo1_fixed.json` dịch dx = −0,37, dy = +0,36 cho mọi box; cờ E6 giảm từ 18 xuống 5.
