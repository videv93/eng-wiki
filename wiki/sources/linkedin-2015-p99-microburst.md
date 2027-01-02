---
type: "source"
company: "LinkedIn"
year: 2015
year_note: "Ngày đăng 2015-04-08 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://www.linkedin.com/blog/engineering/optimization/who-moved-my-99th-percentile-latency"
tags: "Tail latency, Microburst, NIC, tcpdump, Cache server, Hedging"
concepts: ["timeout-va-tail-latency", "observability-va-monitoring", "he-thong-do-tre-thap"]
fulltext: true
---
# p99 xấu vì network đầy trong vài trăm mili giây mà biểu đồ theo giây không thấy (LinkedIn, 2015)

**[[linkedin]] · 2015 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/optimization/who-moved-my-99th-percentile-latency)

> Số liệu là theo LinkedIn, 2015.

## Bối cảnh
Một hệ thống có cache đứng trước database cluster bị latency cao ở đuôi suốt vài tháng. Xem qua vài lần không ra nguyên nhân.

Đuôi quan trọng hơn vẻ ngoài của nó. Nếu một request của user gọi 10 request con, và mỗi request con có 1% khả năng chậm, thì gần **10%** request của user bị chậm.

## Cách truy
1. **Dựng lại ở môi trường nhỏ**, tắt log và ghi đĩa để loại I/O, phát cùng một bài tải nhiều lần.
2. **Đo từng chặng** bằng `ping`. Chỉ chiều vào cache server là chậm, với cả TCP, UDP lẫn ICMP.
3. **Loại dần từng lớp:** NIC không rớt packet nào, chỉ tải 5–40 MB/s trên đường 1 Gbps. Chỉnh scheduler và interrupt cũng không ra gì.
4. **Nhìn lại thước đo:** metric lấy theo từng giây, còn lần chậm chỉ dài 30 ms.

Tính lại từ `tcpdump` theo từng **mili giây** thì thấy các đợt dồn gần 100 kB/ms, tức khoảng 80% đường truyền.

## Vì sao
Cache miss thì cache server hỏi database cluster, và mọi node trả lời cùng lúc. Đường vào đầy trong chốc lát. Request nào đến lúc đó cũng phải chờ tới 30 ms, kể cả request có sẵn trong cache.

## Thay đổi chính
Trong môi trường thử, họ gắn hai NIC: một cho API gọi vào, một cho database trả về. Phía API về dưới 1 ms. Phía database vẫn dồn, vì họ muốn giữ throughput.

Các cách khác được nêu: network 10 Gbps, nén dữ liệu, QoS. Bài không nêu cách nào đã lên production.

## Hedging sẽ làm tệ hơn
Gửi trùng request là mẹo quen thuộc để tránh server chậm. Ở đây nó sinh thêm traffic, tức là thêm đợt dồn.

## Bài học cho SWE
- Khi lần chậm ngắn hơn chu kỳ của metric thì đo mịn hơn (vì trung bình theo giây giấu mất đợt dồn vài trăm mili giây).
- Khi định dùng hedging thì tìm nguyên nhân trước (vì nếu chậm do chính tải của mình thì gửi thêm chỉ làm nặng hơn).
- Khi một request hỏi nhiều node cùng lúc thì tính cả lúc chúng trả lời cùng lúc (vì bên nhận là nơi bị dồn).

## Liên quan
- [[timeout-va-tail-latency]]
- [[observability-va-monitoring]] · [[he-thong-do-tre-thap]]
- [[linkedin-2016-followfeed]] (chỗ hedging có ích) · [[globalpayments-2025-request-hedging]]
