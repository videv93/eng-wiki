---
type: "source"
company: "Allegro"
year: 2024
year_note: "Bài đăng 5/2024, theo đường dẫn."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.allegro.tech/2024/05/couchbase-subdocuments-bottleneck.html"
tags: "Couchbase, Sub-document API, Autoscaling, Worker thread, Cache warm-up"
concepts: ["key-value-store", "hot-partition-va-thundering-herd"]
fulltext: true
---
# Sub-document của Couchbase: bớt network, đổi lại một thread cháy (Allegro, 2024)

**[[allegro]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://blog.allegro.tech/2024/05/couchbase-subdocuments-bottleneck.html)

> Benchmark chạy trên Docker cục bộ; Allegro nói rõ chỉ để tìm bottleneck, không để đánh giá Couchbase.

## Bối cảnh
Một gateway của Allegro tự scale theo traffic. Mỗi instance mới nạp cache từ Couchbase ba node lúc khởi động. Đúng lúc scale lên thì timeout 3 giây xuất hiện, tức là thêm máy lại làm hệ tệ hơn.

Triệu chứng khó hiểu: CPU và RAM của Couchbase thấp, client khác gọi nhiều gấp mười vẫn ổn. Lỗi chỉ ở instance mới và chỉ với **một node**. Cầm máu tạm: tắt autoscaler, scale tay, bỏ bớt loại request.

## Chuỗi nguyên nhân
1. Lúc nạp cache, instance đọc rất nhiều phần của cùng một document, nên mọi request dồn về một node.
2. Chúng dùng sub-document API: chỉ lấy vài trường, cho nhẹ network.
3. Phía server, Couchbase giải nén document rồi **parse JSON từ đầu cho mỗi trường**. Trường càng gần cuối thì càng chậm.
4. Driver mặc định mở một connection tới mỗi node, và mỗi connection gắn với một worker thread. Vậy cả đống parse chạy trên một core.
5. Thread đó nghẽn, request dồn lại tới mức đầy cả buffer network phía client.

CPU trung bình không cho thấy gì vì các core khác rảnh. Dấu hiệu đúng là phần rảnh **nhỏ nhất** trong các core tụt về 0%.

## Đo
Đọc document nhỏ bình thường đạt 6.000–7.000 request mỗi giây. Đọc 10 trường nằm cuối một document 310 KB chỉ còn 125. Nhân ngược lại ra khoảng 375 MB/s, hơi cao hơn tốc độ mà thư viện parse JSON tự công bố, và gần như không đổi giữa các lần thử. Tức là giới hạn nằm ở việc parse.

## Cái giá
Một connection một thread giúp khoanh client ồn ào. Nhưng thread được chia lần lượt cho connection, nên client khác không may chung thread cũng chậm theo. Bài chưa kể cách sửa lâu dài.

## Bài học cho SWE
- Khi API hứa đọc một phần thì hỏi server làm gì để lấy phần đó (vì bớt byte trên network có thể đổi bằng CPU phía database).
- Khi hệ chậm mà CPU trung bình thấp thì xem từng core hoặc từng thread (vì trung bình che mất một thread đã đầy).

## Liên quan
- [[key-value-store]] · [[hot-partition-va-thundering-herd]]
- [[allegro-2024-couchbase-ttl-replication-lag]] (bài Couchbase khác của họ) · [[allegro-2018-su-co-khuyen-mai-1-zloty]]
