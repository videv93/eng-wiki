---
type: "source"
company: "Grab"
year: 2019
year_note: "Ngày đăng 2019-03-11 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.grab.com/context-deadlines-and-how-to-set-them"
tags: "Go, Context, Deadline propagation, Retry, Circuit breaker, Cascading failure"
concepts: ["timeout-va-tail-latency", "load-shedding-va-backpressure", "rpc-va-schema-evolution"]
fulltext: true
---
# Truyền deadline theo request, và công thức đặt timeout cho cả chuỗi (Grab, 2019)

**[[grab]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.grab.com/context-deadlines-and-how-to-set-them)

> Theo Grab, 2019. Các con số là ví dụ minh hoạ trong bài, không phải số đo production.

## Bối cảnh
A gọi B, B gọi C, mỗi service tự đặt timeout 1 giây. Nếu B mất 800 ms thì A chỉ còn chờ 200 ms, nhưng C không biết và vẫn làm tiếp tới 800 ms vô ích. A lại retry, nên B và C càng nặng. Đó là một đường dẫn tới cascading failure.

## Deadline đi theo request
`context` của Go mang hạn chót qua từng service. C biết còn bao nhiêu thời gian, và được báo khi A đã bỏ.

Nhưng server phải **tự kiểm** `ctx.Done()`; theo Grab, thực tế ít nơi làm. Và khi thấy timeout, khó biết do service dưới chậm hay do service trên đã tiêu gần hết thời gian.

## Đặt số thế nào
- **Một lời gọi:** lấy p99 trong SLA làm timeout, tức chấp nhận tối đa 1% lỗi.
- **Thêm retry:** p99 là 600 ms, median là 50 ms. Lần đầu chờ 600 ms, lần hai chờ 50 ms. Tổng 650 ms, tỉ lệ lỗi từ 1% còn khoảng 0,5%.
- **Cả chuỗi:** timeout của service trên phải dài hơn tổng của service dưới, **tính cả retry**. C cần 1 giây, thử 2 lần, nghỉ 500 ms ở giữa thì A phải cho 2.500 ms.

Muốn nhanh hơn thì rút ngắn từ service trong cùng ra ngoài.

## Deadline và circuit breaker
Nên mở breaker khi chính lời gọi đó quá timeout của nó, không phải khi hạn chót từ trên truyền xuống đã hết. Nếu không, một client đặt timeout quá ngắn sẽ làm breaker mở cho mọi client khác.

Cái giá là client cấu hình sai dễ lãng phí tài nguyên hơn.

## Khi nào không truyền deadline
Việc nên làm cho xong dù client đã bỏ thì dùng context mới, tách khỏi request, nhưng vẫn phải có timeout riêng.

## Bài học cho SWE
- Khi có chuỗi service thì tính timeout từ trong ra ngoài, gồm cả retry (vì service trên bỏ sớm thì service dưới làm việc thừa).
- Khi retry thì kiểm deadline trước mỗi lần thử (vì client có thể đã bỏ đi).
- Khi gắn circuit breaker thì tách lỗi của server khỏi lỗi hết hạn do client (vì gộp lại thì một client cấu hình sai ảnh hưởng mọi client).

## Liên quan
- [[timeout-va-tail-latency]]
- [[load-shedding-va-backpressure]] · [[rpc-va-schema-evolution]]
- [[grab-2019-bulkhead-fallback]] · [[dropbox-2019-courier-grpc]] (bắt buộc khai báo deadline)
