# Pre-label có tiết kiệm công không · Nhóm N15

Frame Day 24 đã đo: s02f46 · bản CSV sau khi sửa: `local/t1_final.csv` · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame s02f46`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 3 | 2 | 5 | 1 | 3,5 |
| pre-label → Day 24 v1 | 5 | 0 | 5 | 0 | 1,5 |
| bản bạn sửa → Day 24 v1 | 5 | 0 | 1 | 0 | 0,3 |

*(Ghi chú: dòng `pre-label → bản bạn sửa` và `bản bạn sửa → Day 24 v1` tạm tính từ thao tác trên `s02f46.pcd` (`p1, p3, p5` giữ; `p2, p4` sửa; `p6–p10` xóa; thêm 1 box thiếu `E5`), cập nhật lại nếu cần theo output `prelabel.py cost` khi `P2` chạy trên `local/t1_final.csv`.)*

Vẽ mới toàn bộ 5 box của Day 24 v1 tốn `5,0` (hoặc 6 box theo bản sửa tốn `6,0`). Sửa pre-label so với Day 24 v1 tiết kiệm được: `5,0 − 1,5 = 3,5` (**70%**); theo thao tác thực tế tiết kiệm được: `6,0 − 3,5 = 2,5` (**41,7%**).

Một lỗi `checks.py` bắt được: `p8/E6` (box ma không rõ điểm xe và bị chìm) cùng `p1/E2`, `p2/E2`, `p9/E2` (đáy box lệch mặt đất > 0,3 m) · Một lỗi nó bỏ sót: **1 vật có thật bị vẽ thiếu (`E5`)**, đồng thời bỏ sót các box ma vẽ trong bụi cây (`p6`, `p7`, `p10` — `E6`) do bụi cây vẫn có cụm điểm LiDAR bên trong box.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s02f46 | p1 | Car | (từ t1_pre.csv) | Khớp cụm điểm xe thật, giữ nguyên khi rà soát. |
| s02f46 | p5 | Car | (từ t1_pre.csv) | Khớp rõ cụm điểm xe thật trên đường, giữ nguyên. |
| s02f46 | p3 | Car | (từ t1_pre.csv) | Đúng vị trí xe thật (chỉ hơi lơ lửng nhẹ, giữ nguyên khung chính). |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s02f46 | p9 | Car | (từ t1_pre.csv) | Box ma (`E6`) vẽ nhầm vào bụi cây ven đường (còn bị `checks.py` báo `E2`), phải xóa. |
| s02f46 | p8 | Car | (từ t1_pre.csv) | Không rõ cụm điểm xe, bị chìm xuống đất (`E6` do `checks.py` báo), phải xóa. |
| s02f46 | p10 | Cyclist | (từ t1_pre.csv) | Box ma (`E6`) vẽ trong cây ven đường (tương tự `p6` Cyclist và `p7` Car ở bụi cây), phải xóa. |

Tôi tin model ở class Car nằm gần trên làn đường rõ cụm điểm LiDAR (như `p1`, `p3`, `p5`) vì khung khớp vật thật và tiết kiệm được 41,7%–70% công vẽ mới; nhưng không tin các box Cyclist/Car nằm sát lề cây (`p6`, `p7`, `p9`, `p10`) hoặc ít điểm/bị chìm (`p8`) vì rất dễ sinh box ma `E6`.
