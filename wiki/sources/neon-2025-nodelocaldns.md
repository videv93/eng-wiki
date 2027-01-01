---
type: "source"
company: "Neon"
year: 2025
year_note: "Ngày đăng 2025-12-01 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://neon.com/blog/improving-dns-performance-with-nodelocaldns"
tags: "Kubernetes, CoreDNS, NodeLocal DNSCache, iptables"
concepts: ["dns-va-network", "cache-va-invalidation"]
fulltext: true
---
# Cache DNS trên từng node cắt 97% query (Neon, 2025)

**[[neon]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://neon.com/blog/improving-dns-performance-with-nodelocaldns)

> Số liệu là theo Neon, 2025; vendor kể vận hành của chính mình.

## Bối cảnh
Neon chạy hàng trăm nghìn Postgres trong pod Kubernetes, và pod bật tắt theo khách. Pod nào khởi động cũng phải tra DNS, nên tải lên CoreDNS tăng theo **số database**. Hơn 95% query đã có sẵn trong cache của CoreDNS, nghĩa là phần lớn chuyến đi qua network là thừa.

## Thay đổi chính
Neon chạy `node-local-dns`, một bản CoreDNS chỉ làm cache, trên mỗi node. Nó chiếm IP của DNS ngay trên node đó, nên pod không phải đổi gì và có thể bật tắt khi đang chạy.

| Tại CoreDNS trung tâm | Trước | Sau |
|---|---|---|
| Query mỗi giây | khoảng 2.000 | khoảng 60 |
| p99 | khoảng 1,5 ms | 240 µs |
| p99,9 | 10–20 ms | dưới 2 ms |

Tải qua network giờ tăng theo **số node**. p90 gần như không đổi. Cái giá là thêm bộ nhớ trên mỗi node.

## Hai điều bất ngờ
**Ít nhiễu nên thấy bug.** Query giảm rồi, họ mới nhận ra nhiều câu trả lời "không tồn tại". Một image có `/etc/hosts` sai làm tên nội bộ lọt ra DNS, và resolver còn thử thêm từng search domain. Họ chặn ngay trên node, rồi sửa image sau.

**Race lúc deploy.** Manifest tạo Service và pod cache cùng lúc. Trên vài node, kube-proxy cài rule iptables chậm, nên cache chưa tới được CoreDNS và báo lỗi trong vài giây. Họ khuyên tạo Service trước, pod sau. Cluster dùng Cilium thì làm ngược lại.

Lỗi này thấy được nhờ cache nối lên CoreDNS bằng TCP. Với UDP thì không phân biệt được kết nối hỏng với trả lời chậm.

## Bài học cho SWE
- Khi cache trung tâm trúng gần hết thì đưa cache về từng node (vì phần còn lại của latency nằm ở đường đi).
- Khi vừa giảm được tải thì xem lại log (vì lỗi từng bị chìm giờ nổi lên).

## Liên quan
- [[dns-va-network]]
- [[cache-va-invalidation]]
- [[asos-2021-aks-hieu-nang-phan-2]] (cùng hướng, khi AKS chưa hỗ trợ) · [[linkedin-2025-dns-caching-layer]] · [[neon-2025-aws-cni-outage]]
