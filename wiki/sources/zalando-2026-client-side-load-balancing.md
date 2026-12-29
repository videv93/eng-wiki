---
type: "source"
company: "Zalando"
year: 2026
year_note: "Tháng 6/2026 theo URL bài gốc."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.zalando.com/posts/2026/06/client-side-load-balancing.html"
tags: "Client-side load balancing, Consistent hashing, Little's Law, Zone-aware routing"
concepts: ["service-mesh-va-load-balancing", "cache-va-invalidation", "data-placement-va-locality", "he-thong-do-tre-thap"]
fulltext: true
---
# Đưa load balancing vào trong process, rồi học cách đo "bận" (Zalando, 2026)

**[[zalando]] · 2026 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://engineering.zalando.com/posts/2026/06/client-side-load-balancing.html)

> Số liệu là theo Zalando, 2026.

## Bối cảnh
Product Read API có một endpoint batch, tách một request thành tới 100 lời gọi nội bộ. Mỗi lời gọi đi qua Skipper, load balancer dùng chung của cluster. Skipper chỉ thêm vài trăm micro giây, nhưng batch phải chờ lời gọi **chậm nhất trong một trăm**. Khi có incident, không ai biết lỗi ở Skipper hay ở mình.

## Chuyển vào trong process
Skipper định tuyến theo consistent hashing để tận dụng cache trong pod. Thư viện mới phải tạo ra **đúng hash ring đó**, nếu không cùng một sản phẩm sẽ nằm ở hai pod trong lúc chuyển và tải DynamoDB tăng gấp đôi. Unit test chạy ở mọi build để giữ hai bên khớp nhau.

Danh sách pod lấy bằng watch của Kubernetes, không poll. API của Kubernetes chết thì dùng danh sách cuối cùng. Rollout 1% → 100%, lỗi thì tự rơi về Skipper.

Hơn một triệu request mỗi giây rời Skipper, và số pod Skipper cho phần này từ hơn 50 còn 8.

## Pod mới vào từ từ
Mỗi lần scale tạo một ring mới, nhận traffic tăng dần trong 30 giây. Pod ở đúng vị trí cuối cùng ngay từ đầu, nên cache nó nạp là cache nó sẽ dùng.

## Đo "bận" thế nào
Khi pod vượt trần tải, request đi tiếp dọc ring. Vấn đề là đo tải bằng gì:

| Tín hiệu | Với 1.000 request, mỗi cái 1 ms, trong một giây |
|---|---|
| Đang mở | 0, vì đo đúng lúc nghỉ |
| Số request | 1.000, trông rất bận |
| **Occupancy**: tổng thời gian xử lý chia cho cửa sổ | 1,0, đúng |

Họ thử số request trước, và nó đẩy request đi lung tung làm hỏng cache hit. Occupancy dựa trên Little's Law, nhân thêm hệ số khi pod chậm hơn trung bình. Request chỉ được đi tối đa 10 bước, để lúc nhiều pod cùng chậm không biến thành hỗn loạn.

Nhờ đo đúng, ngưỡng autoscale nâng từ 50% lên 65% CPU, bớt hơn 25% số pod, tiết kiệm hơn 1.000 USD mỗi ngày.

## Cái giá
- **Zone-aware routing đang tắt.** Lần đầu bật ngay lúc deploy, pod phải gánh cả danh mục của zone với cold cache. Lần sau, trần tải tính theo trung bình toàn cluster nên coi mọi pod cùng zone là quá tải, và request tràn xuống DynamoDB. Chưa biết tiền network tiết kiệm được có bù nổi chi phí đọc tăng thêm.
- Ring cũ, quyền truy cập, CPU, báo động lúc nửa đêm giờ là của team.

Tác giả khuyên gần như mọi người **đừng tự làm**. Họ làm vì fan-out nhân rủi ro lên một trăm lần, và request từ ngoài vào vẫn đi qua Skipper.

## Bài học cho SWE
- Khi cân tải thì đo thời gian bận, không đếm request (vì hit 1 ms và miss 100 ms không nặng như nhau).
- Khi gọi đi thì log cả pod và node đích (vì nhờ đó họ mới thấy network của từng node đứng vài giây).

## Liên quan
- [[service-mesh-va-load-balancing]] · [[cache-va-invalidation]] · [[data-placement-va-locality]] · [[he-thong-do-tre-thap]]
- [[zalando-2025-event-driven-sang-api]] (chính API này) · [[vimeo-2016-bounded-load-consistent-hashing]] · [[doordash-2024-zone-aware-routing]]
