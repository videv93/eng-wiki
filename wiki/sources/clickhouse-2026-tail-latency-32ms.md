---
type: "source"
company: "ClickHouse"
year: 2026
year_note: "Ngày đăng 2026-10-13 (trên trang); `datePublished` ghi 2026-10-16."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://clickhouse.com/blog/chasing-32ms-tail-latency-clickhouse"
tags: "ClickHouse, TCP, Congestion window, TCP_NODELAY, tshark, netns"
concepts: ["timeout-va-tail-latency", "transport-protocol", "batching-va-round-trip"]
fulltext: true
---
# 32 ms thừa sau mỗi lần kết nối nằm yên (ClickHouse, 2026)

**[[clickhouse]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://clickhouse.com/blog/chasing-32ms-tail-latency-clickhouse)

> Số liệu là theo ClickHouse, 2026.

## Bối cảnh
Một khách ở cách server khoảng 32 ms. Query đơn giản lẽ ra mất một round-trip, nhưng nếu kết nối nằm yên từ 2 giây thì query kế tiếp mất khoảng 64 ms, tức hai round-trip.

## Vì sao
1. Kết nối nằm yên đủ lâu thì Linux đưa congestion window về mức ban đầu, ở khách này là 8 segment.
2. Sau kết quả, server còn gửi log, tiến độ, số liệu profile, rồi mới tới `EndOfStream`. Client phải chờ packet cuối này.
3. ClickHouse bật `TCP_NODELAY`, nên mỗi lần ghi nhỏ thành một packet riêng.
4. Hết 8 packet, server phải dừng chờ client xác nhận. Đó là round-trip thừa.

Kết quả thật ra đã về sau 33 ms. Phần chờ còn lại chỉ để nhận tín hiệu kết thúc.

## Cách tái hiện
Họ dựng một network namespace trên Linux, thêm 32 ms bằng `tc`, đặt cửa sổ ban đầu bằng 8, rồi cho một client cứ 2 giây query một lần. Lỗi hiện ra ở mọi lần đo.

## Chọn cách sửa
| Cách | Vì sao chọn hay bỏ |
|---|---|
| Tắt số liệu profile, tắt việc thu cửa sổ khi nằm yên, tăng cửa sổ ban đầu | Khách khó tự chỉnh những thứ này |
| `TCP_CORK` | Chỉ có trên Linux, kernel vẫn quyết định lúc gửi |
| **Gom các packet cuối thành một lần ghi** | Nằm trong code server, khách không phải làm gì |

Sau khi sửa, số packet từ 50 còn 25, phần chờ cuối từ khoảng 32 ms còn khoảng 1 ms.

## Cái giá
Không gom được tất cả. Tiến độ của query phải gửi ngay, gom lại thì client thấy số cũ.

## Bài học cho SWE
- Khi latency thừa đúng bằng một RTT thì đếm packet (vì có thể server đang chờ xác nhận, không phải query chậm).
- Khi bật `TCP_NODELAY` thì tự gom các lần ghi nhỏ (vì mỗi lần ghi thành một packet và chiếm chỗ trong congestion window).
- Khi đo query thì tách lúc có dòng đầu với lúc kết thúc (vì engine có thể đã xong từ lâu).

## Liên quan
- [[timeout-va-tail-latency]]
- [[transport-protocol]] · [[batching-va-round-trip]]
- [[neon-2023-giam-round-trip-ket-noi]] · [[gitlab-2019-tcp-keepalive]]
