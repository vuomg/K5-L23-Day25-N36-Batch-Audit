# TK-7 · Nhiều lô: box ma trên cây, hàng rào, xe đỗ

- **Mã:** TK-7
- **Batch:** lo1–lo6
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** box đặt trên bụi cây, hàng rào, cột, xe máy hoặc xe đạp đỗ, mặt đường trống. Mẫu QC có 28/60 box ma (tính cả box trên xe thu ở TK-6).
- **Bằng chứng:** `qc.csv`; 41–54% box Car ở lo1, lo3–lo6 không được 3 detector vote (lo2: 15%). Không có vote chỉ là dấu hiệu, không phải bằng chứng một mình.
- **Ví dụ:** lo3 s01f33 p24 (bãi xe máy), lo4 s02f06 p13 (mặt đường trống), lo6 s03f57 p37 (bụi cây).
- **Tác động:** tăng công xoá box khi gán lại.
- **Đề nghị:** xem lại ngưỡng score khi tạo pre-label và bổ sung mẫu nền (cây, hàng rào, xe đỗ) khi huấn luyện.
- **Đã làm:** chưa sửa. Lỗi lẻ rải trên mọi lô, không phải lỗi cả lô.
