---
type: "source"
company: "LinkedIn"
year: 2025
year_note: "Ngày đăng 2025-04-16 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://www.linkedin.com/blog/engineering/infrastructure/building-a-resilient-dns-client-for-web-scale-infrastructure"
tags: "DNS, Go, NSCD, Cache, Health check"
concepts: ["dns-va-network", "cache-va-invalidation", "observability-va-monitoring"]
fulltext: true
---
# DNS client tự viết, chạy trên mọi host (LinkedIn, 2025)

**[[linkedin]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.linkedin.com/blog/engineering/infrastructure/building-a-resilient-dns-client-for-web-scale-infrastructure)

> Theo LinkedIn, 2025.

## Bối cảnh
LinkedIn dùng NSCD để cache DNS trên từng host. Khi fleet lớn lên, NSCD khó debug và gần như không cho thấy gì bên trong. systemd-resolved và Unbound cũng không đủ về độ tin cậy, khả năng scale và observability. Họ viết **DCL** (DNS Caching Layer) bằng Go, lắng nghe ở `localhost:53`.

## DCL làm gì khi DNS server phía trên có vấn đề
| Tình huống | Cách xử lý |
|---|---|
| Server chậm | Timeout tính theo latency đo được, thay cho 5 giây mặc định |
| Server lỗi nhiều | Tách ra, hỏi lại ngay server khoẻ, health check định kỳ rồi mới cho quay lại |
| Server quá tải | Lùi dần theo cấp số nhân |
| Record sắp hết hạn | Làm mới trước khi hết hạn |
| DCL restart | Giữ lại cache, nên không dồn query lên server |

Theo LinkedIn, việc tách server lỗi đã chặn được vài incident lớn: server cấu hình sai, không còn khoẻ nhưng client vẫn kết nối được.

## Rollout một thứ có mặt ở mọi host
Một bug ở đây có thể làm hỏng hàng nghìn host cùng lúc.

1. Cài DCL khắp fleet, chưa cho nhận traffic thật.
2. Chuyển dần từ NSCD sang, bắt đầu với ít host.
3. Tắt NSCD khi đã kiểm chứng xong.

Một checker riêng chạy cạnh DCL. DCL lỗi thì host chuyển sang không dùng cache; quá 15 phút thì bật lại NSCD. Đường lùi cuối này chưa phải dùng lần nào.

## Nhìn từ phía client
Alert đặt ở server quá nhiễu, vì có host chỉ hỏi lác đác, có host proxy tới 100.000 query mỗi giây. Giờ họ gộp số đo của cả fleet và chỉ gọi on-call khi **5% tổng số query** thất bại. Khi cần, engineer bật tracing để biết **process nào** đã gửi một query. Thời gian phát hiện outage giảm từ hàng giờ xuống hàng phút.

## Kết quả và cái giá
DCL đã phục vụ mọi query DNS nội bộ hơn một năm, hàng triệu query mỗi giây, phần lớn trả lời dưới 1 ms. Log chi tiết cho từng query thì quá đắt để giữ thành metric, nên metric chỉ có ít label, phần còn lại nằm ở log. Bài không nêu công sức viết và bảo trì.

## Bài học cho SWE
- Khi một agent chạy trên mọi host thì đặt checker và đường lùi ở ngoài nó (vì agent hỏng không tự cứu được mình).
- Khi từng nguồn quá nhiễu để alert thì gộp cả fleet lại (vì tỉ lệ lỗi chung mới cho biết có đáng gọi người dậy không).

## Liên quan
- [[dns-va-network]]
- [[cache-va-invalidation]] · [[observability-va-monitoring]]
- [[neon-2025-nodelocaldns]] (cache DNS trên node, dùng đồ có sẵn) · [[stripe-2019-dns-vpc-resolver]]
