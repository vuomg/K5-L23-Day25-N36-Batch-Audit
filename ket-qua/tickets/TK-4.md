# TK-4 · lo3: Cyclist quay ngược đầu

- **Mã:** TK-4
- **Batch:** lo3
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-YAW
- **Hiện tượng:** 5/5 Cyclist nhìn rõ trên ảnh đều có đầu box ngược với hướng người đi; 73% cặp Cyclist–Car cách ≤ 8 m ngược chiều (11 cặp), các lô khác tối đa 52%.
- **Bằng chứng:** `batch_report.json` mục lo3; `audit_log.csv` các dòng lo3 mã E1. Cyclist ở lo6 và lo2 mở cùng cách đều đúng hướng (3/3).
- **Ví dụ:** s03f45 p2 (pp_id 277), s05f24 p9 (pp_id 483), s03f45 p34 (pp_id 565).
- **Tác động:** 38 box Cyclist; sai hướng làm sai dự đoán chuyển động.
- **Đề nghị:** kiểm tra đầu ra hướng (yaw) của class Cyclist ở bước tạo pre-label cho lô này.
- **Đã làm:** `lo3_fixed.json` xoay mọi Cyclist thêm 180°; cặp ngược chiều còn 27%. Box QC s05f12 p4 sau sửa đúng hướng người đi; hai box mở riêng để xác minh không nhìn rõ. Vote 3 detector không phân định được hướng.
