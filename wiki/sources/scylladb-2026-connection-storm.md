---
type: "source"
company: "ScyllaDB"
year: 2026
year_note: "Ngày đăng 2026-07-01 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://www.scylladb.com/2026/07/01/cutting-p99-during-connection-storms/"
tags: "ScyllaDB, Connection storm, Admission control, Password hashing, Raft, Cooperative scheduling"
concepts: ["timeout-va-tail-latency", "load-shedding-va-backpressure", "hot-partition-va-thundering-herd", "connection-pooling-va-database-proxy"]
fulltext: true
---
# Restart một node, client nối lại ồ ạt, latency từ 4 ms lên 5 giây (ScyllaDB, 2026)

**[[scylladb]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.scylladb.com/2026/07/01/cutting-p99-during-connection-storms/)

> Số liệu là theo ScyllaDB, 2026, đo trên bản của chính họ.

## Bối cảnh
Client của ScyllaDB nối thẳng tới từng CPU core, nên cluster lớn có thể có hàng triệu kết nối. Bình thường không sao. Nhưng ở một khách, mỗi lần restart node là latency ở đuôi lên **5 giây** trong khoảng một phút, so với 4 ms thường ngày.

Lỗi này tự nuôi mình: kết nối mới dồn vào, không cái nào kịp xong trước timeout, client nối lại, queue càng dài.

## Thay đổi chính
| Chỗ nghẽn | Cách sửa | Kết quả |
|---|---|---|
| Làm dở hàng nghìn kết nối cùng lúc | Mỗi lần chỉ nhận vài kết nối đang cần CPU (mặc định 8); chờ quá 1 phút thì bỏ | Kết nối đã nhận được làm cho xong |
| Cache quyền tự làm mới theo chu kỳ, có lúc 3.000 lượt đọc nội bộ mỗi giây | Một cache chung, cập nhật theo lần ghi qua Raft | Tải nội bộ biến mất sau lúc nạp |
| Hash mật khẩu chiếm CPU không nhả | Fork code hash của musl, chèn điểm nhường CPU | Request khác chen vào được |
| Việc trước lúc đăng nhập tranh CPU với query | Một mức ưu tiên thấp riêng cho driver | Latency lớn nhất từ 225 ms còn 41 ms |

Thử cuối dùng chín node, khoảng 380.000 kết nối, rồi restart một node: theo họ, latency thấp hơn trước 1.000 lần.

## Hai lần chọn ở phần hash
| Cách | Kết nối mỗi giây mỗi shard |
|---|---|
| Thư viện gốc, không nhường CPU | 244 |
| Đẩy sang một thread riêng | 41 |
| Fork musl, có nhường CPU | 198 |

Thread riêng làm số kết nối mở được giảm 6 lần, dù mới thử với 10 CPU, nên bị bỏ.

## Cái giá
Tốc độ mở kết nối giảm khoảng 20%, và họ phải tự giữ một bản fork của code bảo mật. Throughput của query không đổi.

## Bài học cho SWE
- Khi client nối lại ồ ạt thì giới hạn số kết nối đang xử lý dở (vì làm mọi cái cùng lúc thì không cái nào kịp timeout).
- Khi dùng cooperative scheduling thì tìm việc tốn CPU nằm trong thư viện ngoài (vì nó không tự nhường, mọi request khác phải chờ).
- Khi đã có rate limit cho request thì xem riêng phần mở kết nối (vì nó chạy trước khi biết client là ai và thuộc ưu tiên nào).

## Liên quan
- [[timeout-va-tail-latency]]
- [[load-shedding-va-backpressure]] · [[hot-partition-va-thundering-herd]] · [[connection-pooling-va-database-proxy]]
- [[zalando-2026-thundering-herd-circuit-breaker]] · [[scylladb-2026-storage-io-pitfalls]]
