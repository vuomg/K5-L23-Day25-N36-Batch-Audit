# TK-1 · lo6: mọi box nổi cao hơn mặt đường

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** đáy box Car cao hơn mặt đất quanh box 0,52 m (trung vị, n=128), Cyclist 0,56 m (n=59); ở các lô khác Car chỉ 0,05–0,14 m.
- **Bằng chứng:** `batch_report.json` mục lo6 (`batch_rule_base`); `fix_log.csv` dòng lo6. Chưa xem trong CVAT.
- **Ví dụ:** s01f43 p10 (Car, pp_id 185), s01f43 p19 (Car, pp_id 996), s01f43 p23 (Cyclist, pp_id 99).
- **Tác động:** cả 192 box của lô, mọi class; nếu Release bản gốc thì vị trí 3D của mọi vật sai gần nửa mét theo chiều cao.
- **Đề nghị:** kiểm tra giá trị độ cao cảm biến / phép đổi trục z khi sinh pre-label cho lô này.
- **Đã làm:** `lo6_fixed.json` dịch dz = −0,46 m cho mọi box; độ hở còn 0,06 m (Car) và 0,10 m (Cyclist).
