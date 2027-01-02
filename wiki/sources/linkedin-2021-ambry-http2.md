---
type: "source"
company: "LinkedIn"
year: 2021
year_note: "Ngày đăng 2021-08-24 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://www.linkedin.com/blog/engineering/optimization/http-2-in-infrastructure-ambry-network-stack-refactoring"
tags: "Ambry, HTTP/2, Netty, TLS, Multiplexing, Flow control"
concepts: ["transport-protocol", "object-storage-va-file-system", "migration-khong-downtime"]
fulltext: true
---
# Ambry: 30 kết nối còn 4 nhờ HTTP/2 trong data center (LinkedIn, 2021)

**[[linkedin]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/optimization/http-2-in-infrastructure-ambry-network-stack-refactoring)

> Theo LinkedIn, 2021.

## Bối cảnh
Ambry là object store của LinkedIn, giữ hàng chục PB. Frontend nói chuyện với storage node bằng giao thức tự viết trên TCP, mỗi kết nối chỉ chở một request tới khi nhận xong response.

Cách này ổn khi chỉ có vài trăm node. Bật TLS lên thì mỗi kết nối bận lâu hơn, pool cạn, request mới phải chờ và latency nhảy vọt. Tăng pool thì tốn heap, kéo theo GC. TLS mặc định của Java cũng tốn CPU.

## Thay đổi chính
- **Netty + HTTP/2.** Netty có TLS chạy bằng thư viện native; HTTP/2 cho nhiều request đi chung một kết nối.
- **Giữ nguyên message cũ**, chỉ bọc vào frame HTTP/2, nên không phải viết lại phần parse.
- **Rollout:** storage node mở cả hai giao thức trên hai port. Frontend chuyển dần từng nhóm, lỗi thì quay về port cũ.

## Một kết nối là chưa đủ
Lý thuyết nói HTTP/2 chỉ cần một kết nối. LinkedIn đo thì không phải, vì bên dưới vẫn là TCP với giới hạn buffer và head-of-line blocking của nó:

| Kết nối tới mỗi node | Throughput (MB/s) |
|---|---|
| 1 | 732 |
| 2 | 891 |
| 4 | 963 |
| 8 | 971 |

Họ chọn 4, thay cho 30 trước đây. Nhiều kết nối cũng tránh việc một kết nối đứt là mất liên lạc.

## Kết quả
| | TLS trên socket cũ | HTTP/2 |
|---|---|---|
| Latency p95 tới storage | 100 ms | 38 ms |
| CPU | 7–10% | 4% |
| Bộ nhớ | 6,6 GB | 4,9 GB |

Theo LinkedIn, lợi ích đến từ **cả** TLS native lẫn multiplexing. Bài không tách mỗi phần đóng góp bao nhiêu.

## Mặc định không hợp với file lớn
Flow control mặc định của HTTP/2 là 64 KB, trong khi một blob có thể tới 4 MB, nên một request phải qua nhiều round-trip. Họ nâng cửa sổ, kích thước frame và TCP buffer lên 4 MB. Lúc đầu frame vẫn nhỏ, vì Netty còn bị chặn bởi một ngưỡng khác, `WriteBufferHighWaterMark`.

## Bài học cho SWE
- Khi pool kết nối cạn thì xem mỗi kết nối bận vì gì trước khi tăng pool (vì tăng pool chỉ đổi bệnh này lấy bệnh khác là GC).
- Khi dùng HTTP/2 giữa các service để chở dữ liệu lớn thì đo số kết nối và chỉnh flow control (vì mặc định của nó không dành cho object hàng MB).
- Khi đổi một tham số mà không thấy tác dụng thì tìm ngưỡng thứ hai (vì giá trị thật là số nhỏ nhất trong các giới hạn).

## Liên quan
- [[transport-protocol]]
- [[object-storage-va-file-system]] · [[migration-khong-downtime]]
- [[linkedin-2019-ambry-compaction]] · [[cloudflare-2021-rest-sang-grpc-kubernetes]]
