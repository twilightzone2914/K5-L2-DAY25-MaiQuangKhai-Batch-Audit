# Quyết định cho 6 batch · Nhóm N15

Seed QC: `random.seed("N15")` · lệnh: `python scripts/qc_sample.py draw data --group N15 --fixed ket-qua --out ket-qua/qc.csv` · số box: 60

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---|---|
| lo1 | Rework | L-XY | 2 | 0 | quy trình | Script đo tâm lệch 0,29 m (Car) và 0,31 m (Cyclist), lo3 lo4 lo5 chưa tới 0,1 m. Vòng 3 mở 2 box đều không ôm trọn vật. Nhóm mới xóa 2 box ma, chưa dịch lại cả lô |
| lo2 | Release | L-NONE | 3 | 0 | | Script báo Car lệch 0,48 m nhưng Cyclist chỉ 0,06 m. Mở 3 Car ở vòng 2 thì box khớp xe, lệch mỗi xe một hướng. Vòng 3 có 2 box lệch, QC 11 box không có E7 |
| lo3 | Release | L-YAW, đã sửa | 5 | 4 | | Cyclist ngược đầu 41% xuống 18% sau khi xoay 180°. Mở lại 2 box thấy đúng hướng |
| lo4 | Release | L-SIZE, đã sửa | 0 | 4 | | Car từ 3,54 × 1,49 × 1,27 m lên 4,16 × 1,75 × 1,50 m. Trong Bảng 4.3 từ 0% lên 64%. Mở lại 2 box thấy vừa xe |
| lo5 | Release | L-NONE | 0 | 5 | | Đáy Car −1,62 m, chuẩn −1,74 m, lệch 0,12 m. Kích thước Car 4,12 × 1,74 × 1,50 m, không cần sửa |
| lo6 | Release | L-Z, đã sửa | 1 | 6 | | Car hở đất 0,53 m xuống 0,02 m sau khi hạ 0,5 m. Mở lại 2 box thấy gần chạm đất |

Luật quyết định nhóm dùng: giữ luật trong README, không đổi.

## Vì sao không theo gợi ý Rework của script ở lo3, lo4, lo5, lo6

`qc_sample.py summary` gợi ý Rework cho 4 lô này vì E6 lặp quá 30% mẫu: lo3 4/11, lo4 4/9, lo5 4/9, lo6 7/10. Phần lớn là box ma model vẽ vào cây với bụi ven đường. Lô nào cũng gặp nên nhóm coi là lỗi của model, đã ghi ở TK-3, không phải lỗi riêng của lô. Mấy lỗi cả lô thật (L-YAW, L-SIZE, L-Z) thì sửa xong rồi.

## Chỗ còn chưa chắc

- lo3 sai nhiều nhất trong mẫu, 9/11 box, nhưng mỗi box một kiểu (E2, E3, E4, E6), không có E1 nào.
- lo1 trong QC chỉ có 2 lỗi chính và không ai ghi E7, ngược với vòng 3. Nhóm chưa kiểm lại được.
- lo6 có thể hạ hơi quá tay, Car còn hở 0,02 m trong khi lô khác tầm 0,1 m.
- Cờ L-Z của lo1 và lo4 chỉ đến từ Cyclist với Pedestrian, Car chỉ cao hơn đất 0,1 m nên nhóm không tính là lỗi cả lô.
- lo6 sau khi sửa vẫn còn cờ L-YAW (32% Cyclist ngược với Car gần nhất). P1 mở 2 box thì ra cây ven đường, QC 10 box cũng không có E1 nên nhóm coi là báo nhầm.
