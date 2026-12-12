# Pre-label có tiết kiệm công không · Nhóm N36

> **T1 chưa làm đúng đề.** Nhóm chưa tạo pre-label cho một frame mới và chưa sửa tay 10 box. Số dưới đây là số đo đã có ở Day 24 (hồ sơ nhóm N26, 30 frame), dùng để thay thế.

Frame Day 24 đã đo: 30 frame, phần L1–L5 (không phải một frame) · bản sau khi sửa: các snapshot `r1_L*_T.csv` của Day 24 · lệnh: `python scripts/prelabel.py cost …`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản sau lượt tác giả (Day 24) | 293 | 63 | 135 | 60 | 132 |
| pre-label → Day 24 v1 | chưa đo | | | | |
| bản bạn sửa → Day 24 v1 | chưa đo | | | | |

Vẽ mới toàn bộ tốn 1 × 416 box. Sửa pre-label tiết kiệm được: khoảng 68%.

Một lỗi `checks.py` bắt được: đáy box sai độ cao (E2), 5/5 lỗi trong audit L4 · Một lỗi nó bỏ sót: box ngược đầu (E1), 0/5.

## 3 box tôi tin

Box lấy từ sáu lô Day 25, kiểm bằng ảnh camera (ghi ở `audit_log.csv`).

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| lo3 s04f59 | p12 | Car | trống | box ôm đúng xe, đầu box đúng phía đầu xe |
| lo6 s03f57 | p16 | Car | trống | sau sửa đáy box chạm đường |
| lo4 s04f27 | p2 | Car | 0,94 | sau sửa box ôm xe |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| lo3 s03f45 | p2 | Cyclist | 0,71 | box quay ngược người đi xe |
| lo1 s05f39 | p32 | Car | trống | box Car nằm trên đuôi xe buýt |
| lo4 s05f09 | p5 | Car | trống | bản gốc box cắt vào thân xe |

Tôi tin model ở Car gần, không bị che, sau khi đã gỡ lỗi cả lô, vì box ôm đúng xe trên ảnh. Không tin hướng của Cyclist: điểm 0,71 vẫn ngược đầu.
