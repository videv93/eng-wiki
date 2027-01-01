---
type: "source"
company: "Grab"
year: 2018
year_note: "Ngày đăng 2018-01-29 (`datePublished`)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.grab.com/deep-dive-into-database-timeouts-in-rails"
tags: "Ruby on Rails, MySQL, Connection pool, connect_timeout, read_timeout, Toxiproxy"
concepts: ["timeout-va-tail-latency", "connection-pooling-va-database-proxy", "failover-va-replica", "su-co-va-postmortem"]
fulltext: true
---
# Một database phụ failover, cả app Rails đứng vì timeout mặc định (Grab, 2018)

**[[grab]] · 2018 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/deep-dive-into-database-timeouts-in-rails)

> Số liệu là theo Grab, 2018.

## Bối cảnh
Một app Rails nội bộ của Grab nối tới nhiều database MySQL. Một database phụ bị failover do lỗi phần cứng. Lẽ ra chỉ endpoint dùng nó bị ảnh hưởng, nhưng cả app đứng, và failover xong vẫn đứng cho tới khi có người restart.

## Hai timeout dài tới mức như không có
| Tuỳ chọn | Chờ việc gì | Mặc định |
|---|---|---|
| `checkout_timeout` | Lấy một kết nối rảnh trong pool | 5 giây |
| `connect_timeout` | Mở kết nối mới | 120 giây |
| `read_timeout` | Đọc dữ liệu từ kết nối đang có | 3 × 10 phút |

## Chuyện gì đã xảy ra
1. Database chết, nhưng pool vẫn tưởng kết nối cũ dùng được.
2. Request đọc từ kết nối đó và chờ `read_timeout`, tức 30 phút.
3. Mỗi request như vậy giữ một thread. Hết thread thì request tới database **khoẻ** cũng phải chờ.
4. Thread nào thoát ra thì mở kết nối mới. DNS chưa kịp cập nhật thì lại chờ thêm 120 giây.

Họ dựng lại lỗi bằng app có hai thread và Toxiproxy để cắt dữ liệu. Chỉ hai request vào database hỏng là cả app treo. Thử nghiệm cũng cho thấy khi pool có sẵn kết nối cũ, một request chờ `read_timeout` **cộng** `connect_timeout`.

## Thay đổi chính
Đặt cả hai về 5 giây. Trên staging, họ tự kích failover và các endpoint khác không còn treo.

Bẫy nhỏ: để tuỳ chọn trống khác với không viết dòng đó. Để trống thì 5 phút sau vẫn chưa dừng.

Bài không nêu vì sao chọn 5 giây.

## Bài học cho SWE
- Khi app nối tới nhiều database thì đặt timeout cho từng kết nối (vì thread là thứ dùng chung, một database chết giữ hết thread của các đường còn lại).
- Khi tính thời gian chờ tệ nhất thì cộng các timeout nối tiếp nhau (vì request chờ kết nối cũ xong còn chờ mở kết nối mới).
- Khi chỉnh timeout thì tự kích failover ở staging để kiểm (vì mặc định nguy hiểm chỉ lộ ra lúc dependency chết).

## Liên quan
- [[timeout-va-tail-latency]]
- [[connection-pooling-va-database-proxy]] · [[failover-va-replica]] · [[su-co-va-postmortem]]
- [[doordash-2018-enforce-timeout]]
