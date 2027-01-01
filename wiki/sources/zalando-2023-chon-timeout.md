---
type: "source"
company: "Zalando"
year: 2023
year_note: "Ngày đăng 2023-07-26 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.zalando.com/posts/2023/07/all-you-need-to-know-about-timeouts.html"
tags: "Timeout, Retry, SLA, Java, Resilience4j, Idempotency-Key"
concepts: ["timeout-va-tail-latency", "idempotency-va-dedup"]
fulltext: true
---
# Chọn timeout cho lời gọi giữa các microservice (Zalando, 2023)

**[[zalando]] · 2023 · 3. Quy mô lớn · Độ khó: Cơ bản** — [bài gốc](https://engineering.zalando.com/posts/2023/07/all-you-need-to-know-about-timeouts.html)

> Theo Zalando, 2023. Bài hướng dẫn, không kể một hệ thống cụ thể.

## Bối cảnh
Nhiều thư viện để timeout mặc định rất dài, ví dụ HttpClient của Java chờ vô hạn. Bình thường không ai thấy. Tới khi một service bên dưới treo thì thread pool cạn.

## Hai timeout khác nhau
| | Đo việc gì | Đặt theo |
|---|---|---|
| Connection timeout | Bắt tay TCP | Chất lượng network, thường lấy RTT × 3 |
| Request timeout | Service xử lý và trả lời | Latency đo được của service đó |

Lỗi hay gặp là để hai số này bằng nhau, trong khi bắt tay nhanh hơn xử lý rất nhiều.

## Chọn request timeout
1. Xem SLA của API, nhưng chỉ coi là điểm khởi đầu.
2. Chạy thử API ở shadow mode để lấy p50, p99, p99,9.
3. Chọn tỉ lệ timeout nhầm chấp nhận được. Nếu là 0,1% thì trần là p99,9.
4. Giữ nguyên trần đó, hoặc hạ thấp hơn và bật retry.

## Gọi nối tiếp hai service
SLA là 1.000 ms, hai service đều có p99,9 là 700 ms.

- **Chia đều**, mỗi bên 500 ms: chắc chắn giữ SLA, nhưng có request bị cắt oan.
- **Một giới hạn chung** 1 giây, mỗi bên vẫn được tới 700 ms: ít cắt oan hơn, vì hai service hiếm khi cùng chậm.

## Có nên retry không
Nhìn khoảng cách giữa p50 và đuôi. p99 xa p50 thì retry có ích, vì lần sau nhiều khả năng rơi vào pod nhanh. p99 sát p50 thì đừng, vì lần sau cũng chậm như vậy.

Chỉ retry lỗi 5xx và timeout, không retry 4xx. Thao tác ghi cần `Idempotency-Key`. Hỏi chủ API trước khi bật.

## Cái giá
Timeout dài hơn thì throughput có thể giảm, vì mỗi request giữ thread và kết nối lâu hơn.

## Bài học cho SWE
- Khi gọi ra ngoài thì luôn tự đặt timeout (vì mặc định của thư viện thường quá dài hoặc vô hạn).
- Khi gọi nhiều service nối tiếp thì đặt một giới hạn chung (vì chia đều sẽ cắt oan những request vẫn kịp SLA).

## Liên quan
- [[timeout-va-tail-latency]]
- [[idempotency-va-dedup]]
- [[amazon-2019-timeout-retry-jitter]] · [[grab-2019-context-deadline]] · [[zalando-2026-thundering-herd-circuit-breaker]]
