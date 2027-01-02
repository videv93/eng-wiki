---
type: "source"
company: "Netflix"
year: 2012
year_note: "Ngày đăng gốc 2012-02-29 (ghi cuối bài)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://medium.com/netflix-techblog/fault-tolerance-in-a-high-volume-distributed-system-91ab4faae74a"
tags: "Timeout, Retry, Thread pool, Semaphore, Circuit breaker, Fallback"
concepts: ["timeout-va-tail-latency", "load-shedding-va-backpressure", "monolith-va-microservices"]
fulltext: true
---
# Bọc mọi lời gọi dependency để một service chậm không kéo sập API (Netflix, 2012)

**[[netflix]] · 2012 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://medium.com/netflix-techblog/fault-tolerance-in-a-high-volume-distributed-system-91ab4faae74a)

> Số liệu là theo Netflix, 2012.

## Bối cảnh
Netflix API nhận hơn 1 tỉ call mỗi ngày, mỗi call sinh trung bình 6 call xuống hàng chục dependency. Nếu 30 dependency đều đạt 99,99% uptime thì cộng lại vẫn hỏng hơn 2 giờ mỗi tháng.

Dependency **chậm** nguy hiểm nhất: nó giữ request thread, và chỉ vài giây là hết thread của cả API.

## Thay đổi chính
Mỗi call đi qua một lớp bọc tên `DependencyCommand`:

1. **Circuit breaker** từ chối ngay nếu dependency đang lỗi nhiều, ví dụ 50% trong 10 giây.
2. **Thread pool riêng** cho từng dependency. Pool đầy thì từ chối, không chờ. Việc không gọi network thì dùng semaphore cho nhẹ.
3. **Hai tầng timeout:** ở network và ở thread.
4. **Fallback** khi có bất kỳ lỗi nào ở trên: cache cũ, ghi vào queue để làm sau, giá trị mặc định, hoặc trả rỗng.

## Chọn số thế nào
| Dependency | Timeout network | Timeout thread |
|---|---|---|
| Không có lý do chính đáng để chạm p99,5 | Thấp hơn p99,5, rồi retry ngay | 300 ms, trùm cả lần retry |
| Đôi khi chậm là đúng (cache miss) | Cao hơn p99,5, ví dụ 325 ms, retry 0–1 lần | Từ 350 ms |

Pool để 10 thread cho lúc dồn; bình thường chỉ 1–2 thread bận, với median 40 ms.

## Vì sao cần cả hai tầng
Timeout ở thread chặn được mọi kiểu treo, kể cả khi client library cấu hình sai. Nhưng thiếu timeout ở network thì call treo vẫn chiếm dần thread pool.

## Cái giá
Thêm thread là thêm overhead. Netflix chấp nhận, vì nhờ đó các call chạy song song được.

## Bài học cho SWE
- Khi gọi nhiều dependency thì cho mỗi cái một pool riêng (vì một cái chậm chỉ được phép dùng hết phần của nó).
- Khi viết fallback thì cũng giới hạn nó (vì fallback lỡ gọi network có thể tự làm sập app).

## Liên quan
- [[timeout-va-tail-latency]]
- [[load-shedding-va-backpressure]] · [[monolith-va-microservices]]
- [[grab-2019-bulkhead-fallback]] · [[shopify-2020-circuit-breaker-cau-hinh-sai]]
