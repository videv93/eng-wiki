---
type: "company"
name: "OpenAI"
years: "2018–2026"
sources: 5
---
# OpenAI

## Mạch tiến hoá
Hạ tầng nghiên cứu của OpenAI chạy trên Kubernetes: từ 2.500 node (2018), nơi etcd, agent giám sát và ARP cache lần lượt vỡ [[openai-2018-kubernetes-2500-node]], lên một cluster 7.500 node (2021) với API server ngoài cluster, gang scheduling và health check GPU [[openai-2021-kubernetes-7500-node]]. Năm 2023, một bug trong thư viện redis-py làm lộ dữ liệu giữa user ChatGPT qua cache dùng chung [[openai-2023-su-co-chatgpt-20-3]]. Ngày 11/12/2024, một service telemetry mới làm sập control plane của phần lớn cluster lớn và kéo theo mọi dịch vụ [[openai-2024-su-co-12-12]]. Năm 2026, một team để Codex viết toàn bộ code rồi dựng Symphony để điều phối agent theo issue thay vì theo phiên tương tác [[openai-2026-symphony]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 2. Tăng trưởng | Kubernetes 2.500 node: etcd sang SSD cục bộ, giảm poll của agent, tách etcd cho Events, anti-affinity KubeDNS. | [[openai-2018-kubernetes-2500-node]] |
| 2021 | 3. Quy mô lớn | Một cluster 7.500 node: network pod native, 5 API server, EndpointSlices, preflight GPU, team taints, gang scheduling. | [[openai-2021-kubernetes-7500-node]] |
| 2023 | 3. Quy mô lớn | Incident ChatGPT 20/3: kết nối Redis bẩn khi request bị huỷ trả dữ liệu của user khác; thêm kiểm tra chủ sở hữu. | [[openai-2023-su-co-chatgpt-20-3]] |
| 2024 | 3. Quy mô lớn | Incident 11/12: service telemetry làm quá tải API server Kubernetes, DNS hỏng, mọi dịch vụ ngừng khoảng 4 giờ; bị khoá ngoài control plane. | [[openai-2024-su-co-12-12]] |
| 2026 | 4. Điều chỉnh | Symphony: board Linear làm control plane cho Codex, mỗi issue mở luôn có một agent chạy; open source dạng SPEC.md (năm theo Wayback). | [[openai-2026-symphony]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[coding-agent-trong-engineering]]
- [[deploy-va-release-an-toan]]
- [[dns-va-network]]
- [[hot-partition-va-thundering-herd]]
- [[kiem-thu-do-tin-cay]]
- [[nen-tang-noi-bo-cho-service]]
- [[scale-doc-truoc]]
- [[su-co-va-postmortem]]
- [[tu-dong-hoa-van-hanh]]
