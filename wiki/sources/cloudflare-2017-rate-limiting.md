---
type: "source"
company: "Cloudflare"
year: 2017
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://blog.cloudflare.com/counting-things-a-lot-of-different-things/"
tags: "Rate limiting, Sliding window, Anycast, Memcached"
concepts: ["load-shedding-va-backpressure", "cdn-va-edge"]
fulltext: true
---
# Rate limiting ở edge cho hàng triệu domain (Cloudflare, 2017)

**[[cloudflare]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://blog.cloudflare.com/counting-things-a-lot-of-different-things/)

> Theo Cloudflare, 2017.

## Bối cảnh
Khách của Cloudflare đặt rule giới hạn request theo IP client. Module rate limit của NGINX chỉ đếm trong một server, còn gom mọi bộ đếm về một điểm trung tâm thì latency quá cao và khó giữ availability.

## Thay đổi chính
- Đếm riêng trong từng PoP: anycast thường đưa một IP nguồn tới cùng PoP, dù có thể trúng server khác nhau trong đó.
- Mỗi PoP dùng cluster memcached sau Twemproxy, chia key bằng consistent hashing.
- Sliding window xấp xỉ: chỉ giữ bộ đếm phút trước và phút này. Ví dụ 15 giây vào phút mới, phút trước 42 request, phút này 18, ước lượng là 42 × 45/60 + 18 = 49,5.
- Đếm chạy bất đồng bộ. Vượt ngưỡng thì ghi một cờ chặn để cả PoP áp dụng; request chỉ kiểm cờ này, và server nhớ cờ trong bộ nhớ cho tới khi hết hạn.

## Vì sao
- Leaky bucket chính xác hơn nhưng có hai tham số khó chỉnh, và cần nhiều thao tác mà giao thức memcached (chỉ `GET`, `SET`, `INCR`) không làm atomic được.
- Lưu timestamp từng request thì chính xác nhưng tốn bộ nhớ và xử lý.
- Đọc bộ đếm ngay trong request path sẽ làm chậm traffic hợp lệ, và một đợt tấn công lớn sẽ đè sập memcached.

## Đánh đổi
Phép xấp xỉ giả định request phân bố đều trong phút trước. Theo phân tích 400 triệu request từ 270.000 nguồn: 0,003% bị cho qua hoặc chặn sai, lệch trung bình 6% so với rate thật, 3 nguồn hơi vượt ngưỡng (dưới 15%) lọt qua, không nguồn nào dưới ngưỡng bị chặn. Theo Cloudflare năm 2017, hệ này đã đỡ đợt tấn công 400.000 request mỗi giây vào một domain.

## Bài học cho SWE
- Khi limiter nằm trên request path thì tách việc đếm khỏi việc quyết định chặn (vì tải tấn công không được biến thành tải đọc store).
- Khi chấp nhận xấp xỉ thì đo sai số trên traffic thật (vì đó là cách biết hai con số mỗi bộ đếm đã đủ).

## Liên quan
- [[load-shedding-va-backpressure]]
- [[cdn-va-edge]]
