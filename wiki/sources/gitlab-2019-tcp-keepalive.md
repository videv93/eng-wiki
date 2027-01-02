---
type: "source"
company: "GitLab"
year: 2019
year_note: "Ngày đăng 2019-11-15 (trong URL)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://about.gitlab.com/blog/2019/11/15/tracking-down-missing-tcp-keepalives/"
tags: "TCP keepalive, Docker, Go, TLS, GitLab Runner, Wireshark"
concepts: ["transport-protocol", "su-co-va-postmortem", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Log CI biến mất vì một kết nối TLS không có keepalive (GitLab, 2019)

**[[gitlab]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://about.gitlab.com/blog/2019/11/15/tracking-down-missing-tcp-keepalives/)

> Theo GitLab, 2019.

## Bối cảnh
Một job kiểm tra code trên CI thất bại mà không in ra gì. Chạy trên máy cá nhân thì lỗi hiện đầy đủ. Nhiều người gặp, không ai biết lỗi thật hay flaky test.

## Lần ra nguyên nhân
1. **Nghi một feature flag** mới đổi cách lưu log. Bật hay tắt đều lỗi, nên loại.
2. **So hai runner:** runner nói chuyện với Docker ngay trên máy thì chạy đúng; runner gọi Docker **từ xa qua HTTPS** thì mất log.
3. **Nhớ tới Google Cloud:** kết nối im 10 phút là bị bỏ. Job có `sleep 601` mất log, `sleep 599` thì không.
4. **Chỉnh keepalive ở kernel:** không có tác dụng gì.
5. **Bắt packet, giải mã TLS:** phải tắt các cipher có forward secrecy mới đọc được. Kết nối im hoàn toàn, không có keepalive nào.
6. **Tình cờ** build lại runner bằng Go mới hơn thì hết lỗi.

## Vì sao không có keepalive
- Client của Docker **có** đặt keepalive 30 giây, nhưng chỉ khi kết nối có kiểu `net.TCPConn`. Qua TLS thì kiểu là `tls.Conn`, nên đoạn này bị bỏ qua mà không báo gì.
- Go trước 1.12 không tự bật keepalive, và cũng không theo cấu hình kernel. Từ 1.12, Go mặc định gửi mỗi 15 giây, nên che được lỗi của Docker.

Vậy lỗi chỉ hiện khi đủ ba điều: runner build bằng Go cũ, Docker ở xa, và job im lặng lâu hơn hạn của network.

## Cách sửa
GitLab build runner bằng Go 1.12.13. Họ gọi đây là đi vòng: lỗi trong client của Docker vẫn còn.

## Bài học cho SWE
- Khi một kết nối có thể im lặng lâu thì bật keepalive ngắn hơn hạn idle của network, rồi bắt packet để chắc là nó được gửi (vì cấu hình ở kernel có thể bị runtime bỏ qua).
- Khi code kiểm tra kiểu cụ thể của kết nối thì báo ra lúc không khớp (vì thêm TLS là kiểu đổi, và tính năng tắt trong im lặng).
- Khi lỗi lúc có lúc không thì tìm thời gian ngưỡng bằng `sleep` (vì 599 đúng, 601 sai là chỉ thẳng vào timeout).

## Liên quan
- [[transport-protocol]]
- [[su-co-va-postmortem]] · [[ci-va-build-quy-mo-lon]]
- [[grab-2017-dns-go-cgo]] (một mặc định khác của Go)
