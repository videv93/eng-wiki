---
type: "source"
company: "Amazon"
year: 2019
year_note: "Ngày trên trang 2019-12-05."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/"
tags: "Timeout, Retry, Exponential backoff, Jitter, Token bucket, Idempotent"
concepts: ["timeout-va-tail-latency", "hot-partition-va-thundering-herd", "idempotency-va-dedup", "load-shedding-va-backpressure"]
fulltext: true
---
# Timeout, retry và jitter: cách Amazon chọn số (Amazon, 2019)

**[[amazon]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

> Theo Amazon, 2019.

## Bối cảnh
Theo Amazon, mọi lời gọi ra ngoài process nên có timeout, kể cả gọi trong cùng một server. Cái khó là chọn số. Quá cao thì vẫn giữ tài nguyên. Quá thấp thì chỉ cần backend chậm đi một chút, mọi request đều retry và thành outage.

## Chọn timeout
Chọn tỉ lệ timeout nhầm chấp nhận được, ví dụ 0,1%, rồi lấy đúng percentile đó của service bên dưới, tức p99,9. Cách này sai trong vài trường hợp:

- **Client ở xa, qua internet:** phải cộng thêm network latency.
- **p99,9 sát p50:** cộng thêm một khoảng dư, vì latency nhích lên là timeout hàng loạt.
- **Timeout không bao hết việc:** có thư viện bỏ sót DNS hoặc TLS handshake.

Có lần một hệ thống đặt timeout khoảng 20 ms và cứ deploy xong là có vài request lỗi. Server mới phải mở kết nối TLS, riêng việc đó đã quá 20 ms. Họ sửa bằng cách mở sẵn kết nối trước khi nhận traffic.

## Retry là ích kỷ
Client retry là lấy thêm thời gian của server cho riêng mình. Nếu 5 tầng service đều thử 3 lần, database ở dưới cùng nhận **243 lần** tải.

Cách Amazon làm:

- Với thao tác rẻ, chỉ retry ở **một** tầng; số lần thử có giới hạn. Đổi lại, retry ở tầng trên cùng có thể bỏ phí việc đã làm.
- Dùng token bucket ở client: còn token thì retry, hết thì chỉ retry ở một tốc độ cố định. AWS SDK có sẵn từ 2016.
- Chỉ retry thao tác có side effect khi API idempotent.

Họ dè dặt với circuit breaker, vì nó thêm một chế độ chạy khó test và có thể kéo dài lúc phục hồi.

## Jitter
Backoff chưa đủ: các client cùng lỗi sẽ cùng nghỉ rồi cùng quay lại. Jitter thêm phần ngẫu nhiên để rải chúng ra.

Việc chạy định kỳ cũng cần jitter, nhưng nên **cố định theo từng host**. Khi có quá tải thì nó lặp theo một kiểu, on-call dễ nhận ra.

## Bài học cho SWE
- Khi chọn timeout thì bắt đầu từ tỉ lệ lỗi chấp nhận được rồi tra percentile (vì con số khi đó có nghĩa, không phải đoán).
- Khi có nhiều tầng thì chỉ cho một tầng retry (vì số lần thử nhân với nhau qua từng tầng).
- Khi timeout hay xảy ra ngay sau deploy thì xem nó có tính cả lúc mở kết nối không (vì TLS handshake có thể dài hơn cả request).

## Liên quan
- [[timeout-va-tail-latency]]
- [[hot-partition-va-thundering-herd]] · [[idempotency-va-dedup]] · [[load-shedding-va-backpressure]]
- [[uber-2026-chong-retry-storm]] (chọn tầng retry tự động) · [[stripe-2019-dns-vpc-resolver]]
