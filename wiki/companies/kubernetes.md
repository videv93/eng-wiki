---
type: "company"
name: "Kubernetes"
years: "2018–2026"
sources: 2
---
# Kubernetes

## Mạch tiến hoá
Hai nguồn của dự án Kubernetes trong wiki đều kể quyết định kiến trúc nằm bên trong nền tảng mà nhiều công ty khác dựng lên trên. Năm 2018, kube-proxy dùng iptables (danh sách luật vốn cho firewall) là nút cổ chai thật của cụm 5.000 node dù control plane đã hỗ trợ cỡ đó; chế độ IPVS dùng bảng băm lên GA ở bản 1.11 [[kubernetes-2018-ipvs-load-balancing]]. Bài năm 2026 giải thích vì sao controller không làm sập API server: mọi lần đọc đi vào cache cục bộ dựng bằng list + watch, ghi mới đi thẳng server; cái giá là đọc có thể cũ và bộ nhớ phải được giới hạn chủ động [[kubernetes-2026-controller-runtime-cache]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 3. Quy mô lớn | kube-proxy chế độ IPVS lên GA (1.11): bảng băm thay cho danh sách luật iptables, vốn là nút cổ chai ở cụm 5.000 node. | [[kubernetes-2018-ipvs-load-balancing]] |
| 2026 | 3. Quy mô lớn | Giải thích cache của controller-runtime: list + watch theo resourceVersion, RealFIFO, index ngược, đọc cache/ghi server, kiểm soát bộ nhớ. | [[kubernetes-2026-controller-runtime-cache]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[nen-tang-noi-bo-cho-service]]
- [[scale-doc-truoc]]
