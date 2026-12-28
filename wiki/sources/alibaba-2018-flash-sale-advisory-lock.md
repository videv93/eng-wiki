---
type: "source"
company: "Alibaba"
year: 2018
year_note: "Ngày đăng 2018-10-22 (hiện trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.alibabacloud.com/blog/double-eleven-technology-series-flash-sales-optimization-on-postgresql_594096"
tags: "PostgreSQL, Advisory lock, Row lock, Flash sale, Benchmark"
concepts: ["order-inventory-va-reservation", "hot-partition-va-thundering-herd"]
fulltext: true
---
# Flash sale trên PostgreSQL: advisory lock thay cho chờ row lock (Alibaba, 2018)

**[[alibaba]] · 2018 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.alibabacloud.com/blog/double-eleven-technology-series-flash-sales-optimization-on-postgresql_594096)

> Theo Alibaba Cloud, 2018 (nhà cung cấp). Số liệu là pgbench với 64 client, không phải tải Double 11 thật.

## Bối cảnh
Flash sale dồn rất nhiều request vào một dòng tồn kho: 1 triệu người tranh 100 chiếc iPhone thì hầu hết request chắc chắn thua. Với `UPDATE` thường, người thua vẫn phải xếp hàng chờ row lock của người đang giữ.

## Thay đổi chính
Đặt **advisory lock** của PostgreSQL trước row lock. Đây là lock trên một số nguyên do ứng dụng chọn, ở đây là ID sản phẩm:
1. Request chạy `UPDATE ... WHERE id = X AND pg_try_advisory_xact_lock(X)`.
2. Request nào lấy được lock thì đi tiếp tới row lock và trừ hàng.
3. Request không lấy được thì hàm trả `false` ngay, không dòng nào được sửa, không chờ.

| Cách | Request/giây trên một dòng | CPU còn trống |
|---|---|---|
| `FOR UPDATE NOWAIT` | 86.000 | 54,5% |
| Advisory lock | 391.000 | 66,2% |

Phương án gộp nhiều request thành một update bị loại, vì phải sửa kernel của database và một request lỗi kéo hỏng cả nhóm.

## Vì sao
Advisory lock không đọc dữ liệu và chạy rất ít code, nên từ chối một request rẻ hơn nhiều so với đi tới row lock rồi báo lỗi và rollback.

## Cái giá
- Con số 391.000 chủ yếu là request **bị từ chối**. Số lần trừ hàng thật trên một sản phẩm khoảng 6.100 mỗi giây; bài cho là đủ vì hàng flash sale thường dưới 1.000 món.
- Người bị từ chối có thể gặp lỗi dù hàng vẫn còn. Bài không nêu cách retry.
- Câu lệnh trong benchmark không kiểm tồn kho và số đếm xuống âm; dùng thật phải thêm điều kiện còn hàng (nhận xét của wiki).

## Bài học cho SWE
- Khi phần lớn request chắc chắn thua thì từ chối trước khi chạm row lock (vì chờ lock chỉ tốn connection và CPU).
- Khi đọc benchmark tranh chấp cao thì tách số request được trả lời khỏi số lần ghi thành công (vì hai số lệch nhau hàng chục lần).

## Liên quan
- [[order-inventory-va-reservation]] · [[hot-partition-va-thundering-herd]]
- [[shopify-2026-redis-sang-mysql]] (cùng bài toán, chia một hàng thành nhiều hàng)
