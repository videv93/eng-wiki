---
type: "source"
company: "Allegro"
year: 2022
year_note: "Bài đăng 6/2022, theo đường dẫn."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.allegro.tech/2022/06/graphql-perf-tradeoffs.html"
tags: "GraphQL, Resolver, Data loader, Slow query log, Caching"
concepts: ["api-design-va-graphql", "batching-va-round-trip", "observability-va-monitoring"]
fulltext: true
---
# GraphQL làm hỏng cách đo và cách cache quen thuộc (Allegro, 2022)

**[[allegro]] · 2022 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://blog.allegro.tech/2022/06/graphql-perf-tradeoffs.html)

> Theo Allegro, 2022.

## Bối cảnh
Allegro dùng GraphQL làm API gateway cho vài hệ nội bộ, phía sau phần lớn là REST. Mẹo tăng tốc quen thuộc của REST không còn dùng được, vì chỉ có **một endpoint**, và gần như query nào cũng khác nhau.

## Thiết kế resolver
- Field cùng nguồn với ID thì lấy hết ngay ở resolver của query. Có thể thừa vài field, nhưng REST phía sau đằng nào cũng tính đủ, và bớt được một lần kết nối.
- Field ở nguồn khác thì tách resolver riêng để chạy song song.

Tách nhiều resolver sinh ra N+1: ba user là bốn lần gọi. **Data loader** gom các ID lại rồi gọi một lần.

## Đo thế nào
Endpoint luôn trả 200, và p95 chung trộn query lấy ba field với query lấy mười nghìn object. Con số đó gần như vô nghĩa. Ba mức thay thế:
1. Đo theo từng query.
2. **Slow query log:** query quá ngưỡng thì ghi lại kèm tham số. Rẻ và tìm ra nhanh, nhưng vẫn phải tự xem nó chậm vì to hay vì lỗi.
3. Đo từng resolver. Chỉ rõ nhất nguồn nào chậm, nhưng thu thập tốn kém.

## Cache: họ bỏ gần hết
- **HTTP cache:** thêm hay bớt một field là thành request khác, nên ít khi trúng.
- **Cache ở client:** cần ID duy nhất, mà một số object của họ không có. Bỏ.
- **Cache chung ở server:** nhiều client và dữ liệu đổi thường xuyên. Bỏ.

Còn lại là cache trong phạm vi một request.

## Cái giá
Phần lớn những thứ này thư viện không làm sẵn, team phải tự viết. Bài không nêu số latency trước và sau.

## Bài học cho SWE
- Khi có một endpoint cho mọi thứ thì đo theo query và nguồn dữ liệu (vì p95 chung chỉ phản ánh ai đang hỏi gì).
- Khi thiết kế schema thì cho object một ID duy nhất (vì cache ở client dựa vào nó).

## Liên quan
- [[api-design-va-graphql]] · [[batching-va-round-trip]] · [[observability-va-monitoring]]
- [[dream11-2021-graphql-at-scale]] · [[shopify-2026-graphql-breadth-first]]
