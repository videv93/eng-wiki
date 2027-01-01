---
type: "source"
company: "Shopify"
year: 2020
year_note: "Ngày đăng 2020-02-18 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://shopify.engineering/circuit-breaker-misconfigured"
tags: "Circuit breaker, Semian, Redis, Timeout, Ruby on Rails"
concepts: ["timeout-va-tail-latency", "load-shedding-va-backpressure"]
fulltext: true
---
# Circuit breaker cấu hình sai thì cũng như không có (Shopify, 2020)

**[[shopify]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://shopify.engineering/circuit-breaker-misconfigured)

> Số liệu là theo Shopify, 2020.

## Bối cảnh
Shopify cho mỗi dependency một fallback. Redis giữ session chết thì trang vẫn hiện, chỉ mất phần session. Nhưng fallback chỉ chạy **sau khi** timeout. Với timeout 2 giây, một worker từ 5 request mỗi giây còn nửa request mỗi giây.

Thư viện Semian của họ thêm circuit breaker: lỗi vài lần thì báo lỗi ngay, khỏi chờ. Điều bài này chỉ ra là breaker vẫn tốn thời gian chờ, và tốn bao nhiêu tuỳ cấu hình.

## Breaker tốn thời gian ở đâu
1. **Lúc mở:** mỗi Redis phải timeout đủ `error_threshold` lần. Với 40 Redis, timeout 1 giây, ngưỡng 3 thì mất ít nhất khoảng 2 phút.
2. **Lúc đang mở:** cứ hết `error_timeout`, breaker cho một request thật đi thử. Dependency còn chết thì request đó lại chờ hết timeout. Điều này lặp lại với **từng** breaker.

## Ví dụ: 42 Redis cùng chết
Worker có 2 thread, timeout thường là 250 ms.

| | Ban đầu | Sau khi chỉnh |
|---|---|---|
| `error_timeout` (nghỉ bao lâu rồi dò tiếp) | 2 giây | 30 giây |
| `half_open_resource_timeout` (timeout của lần thử) | 250 ms | 50 ms |
| Công suất worker cần thêm | **263%** | **4%** |

Cần thêm 263% nghĩa là sập. Tác giả chọn 50 ms vì 99% request tới Redis xong trong khoảng đó. Các số này tính từ một công thức; một lần thử thật cho kết quả gần khớp.

## Cái giá
- `error_timeout` dài thì phục hồi chậm hơn, và lỡ mở nhầm cũng chịu lâu hơn.
- `error_threshold` thấp thì mở nhanh, nhưng dễ mở nhầm vì một lỗi thoáng qua.
- `success_threshold` cao giúp breaker không đóng mở liên tục khi dependency chỉ hỏng một phần.

Theo tác giả, Hystrix khi đó không có hai tuỳ chọn `half_open_resource_timeout` và `success_threshold`.

## Bài học cho SWE
- Khi có nhiều instance cùng loại thì tính cho lúc tất cả cùng chết (vì thời gian chờ cộng dồn theo từng breaker).
- Khi breaker dò xem dependency sống chưa thì dùng timeout ngắn hơn bình thường (vì mỗi lần dò hỏng đều giữ thread).
- Khi đặt tên breaker thì đặt theo từng instance (vì một Redis chết không nên chặn mọi Redis).

## Liên quan
- [[timeout-va-tail-latency]]
- [[load-shedding-va-backpressure]]
- [[netflix-2012-fault-tolerance]] · [[zalando-2026-thundering-herd-circuit-breaker]] · [[allegro-2024-circuit-breaker]]
