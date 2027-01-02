---
type: "company"
name: "Kubernetes"
years: "2018–2026"
sources: 6
---
# Kubernetes

## Mạch tiến hoá
Hai nguồn đầu của dự án Kubernetes trong wiki kể quyết định kiến trúc nằm bên trong nền tảng mà nhiều công ty khác dựng lên trên. Năm 2018, kube-proxy dùng iptables (danh sách luật vốn cho firewall) là bottleneck thật của cluster 5.000 node dù control plane đã hỗ trợ cỡ đó; chế độ IPVS dùng hash table lên GA ở bản 1.11 [[kubernetes-2018-ipvs-load-balancing]]. Bài năm 2026 giải thích vì sao controller không làm sập API server: mọi lần đọc đi vào cache cục bộ dựng bằng list + watch, ghi mới đi thẳng server; cái giá là đọc có thể cũ và bộ nhớ phải được giới hạn chủ động [[kubernetes-2026-controller-runtime-cache]]. Năm 2026 còn có hai thay đổi ở tầng vận hành của chính dự án: API khai báo để ghi lại toàn bộ object cũ khi đổi storage version [[kubernetes-2026-storage-version-migration]], và việc viết lại công cụ promote image mà mọi bản phát hành phụ thuộc, theo từng pha, không ai nhận ra [[kubernetes-2026-viet-lai-image-promoter]]. Một bài khách năm 2024 (Cozystack) cho thấy cách mở rộng khác CRD: extension API server không dùng etcd, dịch resource công khai sang HelmRelease nội bộ [[kubernetes-2024-cozystack-api-server]]. Cũng năm 2024, streaming của `kubectl` rời SPDY (proxy hiện đại không hỗ trợ) sang WebSocket, bật dần qua ba bản [[kubernetes-2024-spdy-sang-websockets]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 3. Quy mô lớn | kube-proxy chế độ IPVS lên GA (1.11): hash table thay cho danh sách luật iptables, vốn là bottleneck ở cluster 5.000 node. | [[kubernetes-2018-ipvs-load-balancing]] |
| 2024 | 3. Quy mô lớn | (Bài khách, Cozystack) Extension API server qua aggregation layer: kind động theo tên Helm chart, proxy hai chiều sang HelmRelease, RBAC theo kind. | [[kubernetes-2024-cozystack-api-server]] |
| 2024 | 4. Điều chỉnh | Streaming của kubectl (exec/attach/cp/port-forward) đổi SPDY → WebSocket qua feature gate từ v1.29, mặc định ở v1.31. | [[kubernetes-2024-spdy-sang-websockets]] |
| 2026 | 3. Quy mô lớn | Giải thích cache của controller-runtime: list + watch theo resourceVersion, RealFIFO, index ngược, đọc cache/ghi server, kiểm soát bộ nhớ. | [[kubernetes-2026-controller-runtime-cache]] |
| 2026 | 4. Điều chỉnh | Storage version migration GA (1.37): controller tự ghi lại object cũ sang storage version mới, cần trước khi gỡ version CRD hay sau khi bật mã hoá. | [[kubernetes-2026-storage-version-migration]] |
| 2026 | 4. Điều chỉnh | Viết lại kpromo qua chín pha, không đổi giao diện: pipeline bảy pha tuần tự hết lỗi rate limit, code nhỏ đi 20%, 17 giờ → 15 phút. | [[kubernetes-2026-viet-lai-image-promoter]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[deploy-va-release-an-toan]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[scale-doc-truoc]]
- [[transport-protocol]]
- [[xac-thuc-va-phan-quyen]]
