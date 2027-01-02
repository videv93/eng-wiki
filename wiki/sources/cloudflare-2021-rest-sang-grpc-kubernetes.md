---
type: "source"
company: "Cloudflare"
year: 2021
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.cloudflare.com/moving-k8s-communication-to-grpc/"
tags: "gRPC, Protobuf, HTTP/2, Kubernetes, DNS"
concepts: ["rpc-va-schema-evolution", "transport-protocol"]
fulltext: true
---
# Chuyển REST sang gRPC, và ứng dụng gần như không nhanh hơn (Cloudflare, 2021)

**[[cloudflare]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://blog.cloudflare.com/moving-k8s-communication-to-grpc/)

> Theo Cloudflare, team DNS; benchmark Protobuf chạy trên laptop.

## Bối cảnh
Team DNS của Cloudflare dời các service nền từ máy vật lý và Mesos sang Kubernetes. Các pod gọi nhau bằng REST. Khi thêm endpoint, code client ngày càng nhiều phần lặp, và gửi một DNS zone lớn qua HTTP hay vướng giới hạn kích thước.

Họ kiểm soát cả hai đầu, nên đổi được giao thức.

## Thay đổi chính
- Hợp đồng nằm trong file Protobuf, code hai phía được sinh ra. Gọi service khác giống gọi một hàm.
- Zone lớn được stream thay vì gửi một khối.
- NetworkPolicy của Kubernetes chỉ chặn tới mức pod. Muốn giới hạn ai gọi hàm nào, họ gắn một interceptor kiểm credential cho **từng RPC**, đặt trước mọi handler.

## Kết quả, kể cả phần không như mong đợi
Trên laptop, giải mã dữ liệu rất lớn bằng Protobuf nhanh hơn JSON hơn 200 lần. Trong ứng dụng thật thì **gần như không thấy gì**. Theo họ, các pod vốn ở rất gần nhau, và phần lớn lời gọi mang ít dữ liệu.

Chỗ đổi rõ là write path đưa record ra edge: các đợt latency tăng vọt ít hơn và thấp hơn, có thể nhờ HTTP/2 gửi nhiều request trên một kết nối.

## Cái giá
Lúc viết bài, REST vẫn còn, nên hai kiểu chạy song song. Bài không nêu số latency trước và sau.

## Bài học cho SWE
- Khi đổi giao thức vì performance thì đo trong ứng dụng thật (vì serialize nhanh gấp trăm lần cũng vô nghĩa nếu nó không phải bottleneck).
- Khi cần phân quyền theo hàm thì kiểm ở RPC layer (vì network policy không thấy tên hàm).

## Liên quan
- [[rpc-va-schema-evolution]]
- [[transport-protocol]]
- [[dropbox-2019-courier-grpc]] · [[cloudflare-2024-migrate-dns-db]]
