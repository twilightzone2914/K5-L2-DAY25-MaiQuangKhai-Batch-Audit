# Pre-label có tiết kiệm công không · Nhóm N15

Frame Day 24 đã đo: `s02f46` · task CVAT `88`, job `163` ·

Báo cáo theo T1 trong `ngay-25/lab-25.md` và mẫu `templates/prelabel_report.md`. P2 chạy phép đo; nhận xét hình ảnh do P3/P4 review trên CVAT. Số liệu dưới đây lấy từ ba lệnh `cost`, thay cho số tạm tính trong bản trước.

## Kết quả ba phép so sánh

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 3 | 2 | 5 | 0 | 2,5 |
| pre-label → Day 24 v1 | 5 | 0 | 5 | 0 | 1,5 |
| bản bạn sửa → Day 24 v1 | 3 | 2 | 0 | 0 | 1,0 |

Pre-label có 10 box; bản sửa và Day 24 v1 đều có 5 box. Vẽ mới toàn bộ bản sửa tốn `1 × 5 = 5,0`; sửa pre-label tốn `0,3 × 5 + 0,5 × 2 = 2,5`, tiết kiệm `2,5`, tương đương **50%**. Đối chiếu trực tiếp với Day 24 v1 tốn `1,5`, tiết kiệm **70%** so với vẽ mới 5 box. Từ bản sửa về Day 24 v1 còn tốn `1,0` (tiết kiệm 80% so với vẽ lại); đây là độ lệch còn lại với bản tham chiếu, không phải tỷ lệ tiết kiệm công sửa pre-label thực tế.

Theo phép ghép của `cost` (BEV IoU ≥ 0,5 và các ngưỡng sửa trong `scripts/prelabel.py`), `p1`, `p4`, `p5` thuộc nhóm giữ; `p2`, `p3` thuộc nhóm sửa; `p6`–`p10` bị xóa; không có box thêm. “Giữ nguyên” là tên nhóm theo ngưỡng của script, vẫn có thể có thay đổi nhỏ dưới ngưỡng. Ví dụ `p3` tăng chiều rộng từ `1,8764` lên `2,0586` m và chiều cao từ `1,4669` lên `1,7220` m. ID CSV cuối lần lượt tương ứng `p1 → 36362`, `p2 → 36363`, `p3 → 36364`, `p4 → 36365`, `p5 → 36366`.

## Lỗi checks.py bắt được và bỏ sót

Chạy từ repo Day 24, dùng pre-label của T1:

Kết quả: `10` cuboid, `4` cảnh báo:

| Frame | box_id | Mã lỗi | Luật |
|---|---|---|---|
| s02f46 | p1 | E2 | R_DAY |
| s02f46 | p2 | E2 | R_DAY |
| s02f46 | p8 | E6 | R_GHOST |
| s02f46 | p9 | E2 | R_DAY |

- **Một lỗi bắt được:** `p8/E6`, luật `R_GHOST`. Theo nhận xét P3/P4, box không khớp xe thật và bị chìm; pre-label chỉ có 23 điểm trong box. Box bị xóa khỏi bản cuối, phù hợp với cảnh báo box ma.
- **Một lỗi bỏ sót:** `p6/E6` (Cyclist). P3/P4 nhận xét box nằm trong bụi cây ven đường và đã xóa; `checks.py` không gắn cờ cho `p6`. Pre-label vẫn đếm được 164 điểm bên trong, cho thấy có điểm trong box chưa đủ để kết luận có đúng vật thể. Tương tự, `p7` và `p10` bị xóa nhưng không có cảnh báo.
- `p1` có cảnh báo E2 nhưng thuộc nhóm giữ theo ngưỡng `cost`. Không coi mọi cảnh báo là lỗi đã được xác nhận; quyết định dựa trên review và bản xuất cuối.

**Vật có thật bị model bỏ sót:** bản nhận xét P3/P4 trước đó ghi nhận 1 vật thiếu (`E5`). Tuy nhiên, `local/t1_final.csv` hiện chỉ chứa 5 box ghép được với pre-label, không có box mới, nên kết quả đo là `added = 0`. Chưa có vị trí/class của vật thiếu trong bản ghi để đối chiếu; ghi nhận E5 này chưa được xác minh trong snapshot cuối và không được tính thành một box đã thêm.

## 3 box tôi tin

`box_id` dưới đây là ID trong `t1_pre.csv` (`p1`–`p10`). `pp_id` gốc trong JSON là `0`–`9`, nên `pN` tương ứng `pp_id = N − 1`. Điểm `pp_score` lấy từ trường `score` của `local/t1_pp.json`; CSV không chứa cột điểm.

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---:|---|
| s02f46 | p1 | Car | 0,9522 | P3/P4 thấy cụm điểm xe thật; có 427 điểm và box còn trong bản cuối, thuộc nhóm giữ theo cost. Vẫn cần xem cảnh báo E2 của R_DAY. |
| s02f46 | p5 | Car | 0,8746 | P3/P4 thấy rõ xe thật trên đường; có 268 điểm, còn trong bản cuối và thuộc nhóm giữ theo cost. |
| s02f46 | p3 | Car | 0,9325 | P3/P4 xác nhận xe thật; có 267 điểm. Tin sự hiện diện/class, nhưng kích thước cần sửa: bản cuối tăng rộng và cao nên cost xếp vào nhóm sửa. |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---:|---|
| s02f46 | p9 | Car | 0,5415 | P3/P4 nhận xét box ma trong bụi cây ven đường; R_DAY báo E2; box bị xóa khỏi bản cuối. |
| s02f46 | p8 | Car | 0,5883 | Chỉ có 23 điểm, R_GHOST báo E6; P3/P4 không thấy cụm điểm xe thật và đã xóa. |
| s02f46 | p10 | Cyclist | 0,5006 | P3/P4 nhận xét box nằm trong cây ven đường, tương tự p6; có 101 điểm nhưng không được checks.py gắn cờ; box bị xóa. |

Trên frame này, tôi tin hơn vào việc model phát hiện Car trên làn đường có cụm điểm xe rõ (p1, p3, p5), nhưng vẫn phải kiểm kích thước và đáy box. Các box Cyclist/Car ở bụi cây hoặc có ít điểm cần soi trực tiếp vì script có thể bỏ sót box ma. Pre-label giúp giảm 50% công theo công thức của lab trên bản sửa đã xuất; kết luận này chỉ áp dụng cho frame s02f46 và chưa bao gồm việc bổ sung vật E5 chưa được xác minh.
