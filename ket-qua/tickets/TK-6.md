# TK-6 · Cả sáu lô: box đặt trên xe thu dữ liệu

- **Mã:** TK-6
- **Batch:** lo1–lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** 31 box có tâm cách gốc cảm biến dưới 2 m, tức nằm trên chính xe thu (lo1 6, lo2 1, lo3 7, lo4 5, lo5 5, lo6 7).
- **Bằng chứng:** `qc.csv` các dòng ghi "box đặt trên chính xe thu dữ liệu" (lo2, lo4, lo6).
- **Ví dụ:** lo2 s05f28 p26 (Truck), lo4 s05f09 p8 (Car), lo6 s04f47 p15 (Car).
- **Tác động:** người gán phải xoá tay ở nhiều frame; nếu lọt vào dữ liệu huấn luyện thì model học cả thân xe mình là vật thể.
- **Đề nghị:** lọc điểm thân xe trước khi chạy model, hoặc bỏ box có tâm dưới 2 m ở bước tạo pre-label.
- **Đã làm:** chưa xoá, vì tệp sửa chỉ chứa phép sửa cả lô theo lỗi `L-*`.
