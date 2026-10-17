---
type: "company"
name: "OpenAI"
years: "2018–2023"
sources: 3
---
# OpenAI

## Mạch tiến hoá
Hạ tầng nghiên cứu của OpenAI chạy trên Kubernetes: từ 2.500 node (2018), nơi etcd, agent giám sát và ARP cache lần lượt vỡ [[openai-2018-kubernetes-2500-node]], lên một cụm 7.500 node (2021) với API server ngoài cụm, gang scheduling và health check GPU [[openai-2021-kubernetes-7500-node]]. Năm 2023, một bug trong thư viện redis-py làm lộ dữ liệu giữa user ChatGPT qua cache dùng chung [[openai-2023-su-co-chatgpt-20-3]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 2. Tăng trưởng | Kubernetes 2.500 node: etcd sang SSD cục bộ, giảm poll của agent, tách etcd cho Events, anti-affinity KubeDNS. | [[openai-2018-kubernetes-2500-node]] |
| 2021 | 3. Quy mô lớn | Một cụm 7.500 node: mạng pod native, 5 API server, EndpointSlices, preflight GPU, team taints, gang scheduling. | [[openai-2021-kubernetes-7500-node]] |
| 2023 | 3. Quy mô lớn | Sự cố ChatGPT 20/3: kết nối Redis bẩn khi request bị huỷ trả dữ liệu của user khác; thêm kiểm tra chủ sở hữu. | [[openai-2023-su-co-chatgpt-20-3]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[hot-partition-va-thundering-herd]]
- [[nen-tang-noi-bo-cho-service]]
- [[scale-doc-truoc]]
- [[su-co-va-postmortem]]
- [[tu-dong-hoa-van-hanh]]
