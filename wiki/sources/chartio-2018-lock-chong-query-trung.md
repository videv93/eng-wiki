---
type: "source"
company: "Chartio"
year: 2018
year_note: "Bài kể đã deploy cuối quý 2/2018; trang không ghi ngày."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://chartio.com/blog/eliminating-duplicate-queries-using-distributed-locking/"
tags: "Redis, Distributed lock, Cache, Duplicate query"
concepts: ["consensus-va-consistency", "cache-va-invalidation"]
fulltext: true
---
# Lock trên Redis để nhiều server không chạy cùng một query (Chartio, 2018)

**[[chartio]] · 2018 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://chartio.com/blog/eliminating-duplicate-queries-using-distributed-locking/)

> Số liệu là theo Chartio, 2018.

## Bối cảnh
Chartio dựng dashboard trên database của khách: hơn 100.000 dashboard, 2 triệu biểu đồ. Nhiều biểu đồ trên một dashboard dùng chung query, nên database của khách chạy query đó nhiều lần. Với BigQuery, mỗi lần đều tính tiền.

Các request rơi vào nhiều server khác nhau, nên không server nào biết server khác đang chạy cùng query.

## Thay đổi chính
Khoá cache là hash của câu SQL kèm ID dashboard. Trước khi chạy query:
1. Server thử đặt lock cho khoá đó trong Redis, chỉ thành công nếu chưa ai giữ, và lock tự hết hạn.
2. Có lock thì xem cache trước; chưa có mới chạy query, ghi cache rồi nhả lock.
3. Không có lock thì chờ. Khi lock được nhả, lấy kết quả từ cache.
4. Chờ quá 30 giây thì thôi, tự chạy query luôn.

Mỗi lock mang một giá trị ngẫu nhiên, để server chỉ xoá lock do chính mình đặt, không xoá nhầm lock của người khác sau khi lock mình hết hạn.

## Vì sao lock hỏng cũng không sao
Bước 4 cho thấy lock chỉ để **tiết kiệm**, không để bảo đảm đúng. Mất lock thì tệ nhất là chạy thừa một query, tức quay về như cũ.

## Kết quả
Tỉ lệ cache hit từ 14% lên 22% số query. Trong các query trùng, 90% đọc được từ cache.

## Cái giá
Query trùng phải chờ query đầu xong, nên một query chậm giữ chân mọi biểu đồ dùng nó.

## Bài học cho SWE
- Khi dùng lock để tránh làm thừa thì cho nó hết giờ và đi tiếp (vì làm trùng một lần rẻ hơn là treo).
- Khi nhiều server cùng thiếu một cache thì cho một server đi lấy (vì cache miss đồng thời nhân tải lên nguồn).

## Liên quan
- [[consensus-va-consistency]] · [[cache-va-invalidation]]
- [[zalando-2016-newsletter-redis-lock]] (cùng ý, chờ bằng list của Redis)
