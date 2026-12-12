# TK-2 · lo4: box Car nhỏ hơn thực tế

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** Car có trung vị 3,54 × 1,49 × 1,27 m (n=135), nhỏ hơn các lô khác khoảng 14%; không box nào nằm trong Bảng 4.3.
- **Bằng chứng:** `batch_report.json` mục lo4 (`batch_rule_size`); `fix_log.csv` dòng lo4. Chưa xem trong CVAT.
- **Ví dụ:** s04f07 p6 (pp_id 156, 4,06 × 1,58 × 1,29 m), s05f09 p5 (pp_id 419, 4,00 × 1,52 × 1,24 m), s04f27 p7 (pp_id 405, 3,92 × 1,57 × 1,23 m).
- **Tác động:** 135 box Car; box không bao hết điểm của xe (trung vị 46 điểm trong box, sau sửa 110).
- **Đề nghị:** kiểm tra bước giải mã kích thước của class Car (anchor hoặc hệ số tỉ lệ) cho lô này.
- **Đã làm:** `lo4_fixed.json` phóng Car 1,16 lần, giữ nguyên đáy box; cờ E3 giảm từ 49 xuống 2.
