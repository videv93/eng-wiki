---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-05-29 (trong URL); thiết kế Kerberos từ năm 2012, sau đó chuyển sang mutual TLS. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2019/05/29/security/service-encryption/"
tags: "Service encryption, Mutual TLS, Kerberos, KDC, X.509, Internal CA, ICA, Session ticket, STEK, Key rotation, Tupperware, Thrift, Connection pool, Late socket binding"
concepts: ["bao-mat-ha-tang-va-secret", "xac-thuc-va-phan-quyen"]
fulltext: true
---
# Building Facebook's service encryption infrastructure (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2019/05/29/security/service-encryption/)

> Số liệu là "theo Facebook", năm 2019.

## Bối cảnh
- Hàng nghìn service nói chuyện qua Thrift, hàng tỉ request mỗi giây, chạy trong container do Tupperware quản lý. Facebook kiểm soát máy, network và switch, nên encryption là một lớp defense in depth; mục tiêu là vẫn an toàn kể cả khi attacker vào được host.
- Năm 2012 Facebook chọn Kerberos: protocol trưởng thành, còn TLS 1.2 khi đó chưa chứng minh được ở quy mô lớn. Client xin ticket từ KDC cho từng cặp client-server; Facebook thêm cache ticket trong Thrift, pre-fetch và tune thread pool.
- Khi scale, Kerberos gây lỗi vận hành: service fan-out lớn phải xin ticket từ KDC liên tục, KDC hỏng là client đột ngột không gọi được server; library Kerberos dùng synchronous I/O nên client cần thread pool, và thread pool không theo kịp tải dồn từng đợt, gây delay lớn.

## Thay đổi chính
Facebook thiết kế lại trên mutual TLS với certificate X.509 và một internal CA (ICA) vừa ký certificate vừa cấp ticket key.
1. **Hệ provisioning host** lấy từ ICA một host certificate quyền cao (chỉ root đọc được) để chứng minh service chạy trên host nào.
2. **Agent của Tupperware**, ngay trước khi start service, dùng certificate đó mở mutual TLS tới ICA, gửi CSR kèm token đã ký; **ICA** kiểm host và Tupperware rồi cấp identity certificate (identity nằm trong một X.509 extension riêng).
3. **Job định kỳ trong container** dùng identity certificate gọi ICA lấy STEK (session ticket encryption key); **ICA** derive STEK bằng KDF từ secret của nó và identity, trả về ba key previous/current/next.
4. **Service** phát ticket bằng key current, nhận ticket ký bằng previous và next, reload khi key đổi.
5. **Server** nhận cả TLS lẫn plaintext trên cùng port bằng cách nhìn vài byte đầu; một cơ chế out-of-band bật TLS phía client khi biết server đã hỗ trợ.

**Khi rollout:**
- Vài service gửi một loạt request lúc khởi động. Connection pool ngây thơ mở connection mới cho mỗi request chưa có connection sẵn; TLS mở chậm hơn plaintext trên event loop nên host cạn file descriptor. Cách sửa: late socket binding (xếp request của cùng host vào queue, multiplex khi connection lên) và handshake trên thread pool riêng, vì mỗi thao tác trên event loop phải cỡ 10 micro giây.
- Lỗi finished message không khớp trong private network hoá ra do một lệnh AVX hỏng trên một CPU duy nhất; Facebook thêm kiểm tra sớm lúc provisioning.


## Vì sao
- Certificate không gắn với cặp client-server, nên lấy được lúc dựng container. Lỗi khi đó thành lỗi start service (service discovery không gửi traffic tới container hỏng) thay vì lỗi request.
- Lúc mở connection không gọi thêm service nào, nên connection chỉ hỏng khi chính service hỏng; Kerberos thì phụ thuộc KDC.
- STEK derive tập trung nên host ở các data center khác nhau có cùng key mà không phải nói chuyện với nhau, chính sách chia ticket đặt ở một chỗ, chủ service không phải cấu hình gì. Ticket cho phép resume bằng symmetric crypto (rẻ hơn một bậc), giữ CPU khi cả data center reconnect. Lấy ticket thất bại thì rơi về full handshake chứ không fail connection.
- Mỗi host một certificate riêng, ngắn hạn, private key không rời host; ICA có API đổi certificate cũ lấy mới nếu chưa bị thu hồi.
- Cái giá theo bài: delegation càng lâu càng ít phụ thuộc ICA nhưng càng khó thu hồi; ai có STEK có thể giải mã traffic và giả danh service dùng chung STEK, nên mỗi service một STEK và xoay thường xuyên.
- Kết quả: độ tin cậy với lỗi không do ứng dụng từ 99,99% lên gần 100%; Fizz (TLS 1.3) giảm CPU 10–15% so với TLS 1.2 ở vài service request cao.

## Bài học cho SWE
- Khi credential cho service-to-service phụ thuộc một server trung tâm trên request path, chuyển việc lấy credential ra lúc start, vì lỗi khi đó chặn deploy chứ không chặn request.
- Khi bật TLS cho service dùng connection pool trên event loop, gộp request chờ cùng host và tách handshake khỏi event loop, vì handshake chậm hơn biến burst request thành bão connection.

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[xac-thuc-va-phan-quyen]]
- [[meta-2018-fizz-tls13]] · [[meta-2019-twine]] · [[meta-2022-anonymous-credential-service]]
