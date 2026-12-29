---
type: "source"
company: "Grafana Labs"
year: 2021
year_note: "Ngày 2021-05-11 trong URL."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://grafana.com/blog/2021/05/11/how-shuffle-sharding-in-cortex-leads-to-better-scalability-and-more-isolation-for-prometheus"
tags: "Cortex, Shuffle sharding, Multi-tenancy, Quorum, Simulation"
concepts: ["cell-based-va-blast-radius", "multi-tenancy-va-co-lap-tenant", "time-series-storage"]
fulltext: true
---
# Shuffle sharding trong Cortex: chọn bao nhiêu node cho mỗi tenant (Grafana Labs, 2021)

**[[grafana]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://grafana.com/blog/2021/05/11/how-shuffle-sharding-in-cortex-leads-to-better-scalability-and-more-isolation-for-prometheus)

> Theo Grafana Labs, 2021 (nhà cung cấp Grafana Cloud).

## Bối cảnh
Cortex là hệ lưu metric multi-tenant, replication factor 3, ghi và đọc theo quorum. Mọi tenant rải trên mọi node, nên **hai node hỏng cùng lúc là mọi tenant mất dịch vụ**. Cluster càng nhiều node thì xác suất đó càng cao, và Grafana Labs đã lên hàng trăm node. Một query độc hại của một tenant cũng có thể hạ cả cluster.

## Thay đổi chính
Hash tenant ID để chọn một nhóm node riêng, rồi replicate như cũ trong nhóm đó. Với 52 node và nhóm bốn node, chỉ khoảng 2,5% cặp tenant chung hai node.

## Chọn kích thước nhóm
Hai mục tiêu kéo ngược nhau:
- Ít node thì cô lập tốt.
- Nhiều node thì tải đều, node dùng hết công suất hơn, rẻ hơn.

Grafana Labs cho số node **tỉ lệ với số series** của tenant, rồi mô phỏng cluster 60–70 node với 1.000 tenant:

| Series mỗi shard | Lệch tải giữa các node | Tenant bị ảnh hưởng khi mất hai node |
|---|---|---|
| 20.000 | khoảng 20% | khoảng 2% |
| 40.000 | gấp hai lần | dưới 1% |

Họ chạy production ở mức 20.000–30.000.

## Vì sao
Tenant có kích thước rất khác nhau. Cùng một số node cho mọi tenant thì tenant lớn đè lên nhóm của nó.

## Cái giá
Vẫn có một phần tenant mất dịch vụ khi hai node hỏng. Bài dựa vào mô phỏng, không kể một incident thật sau khi bật.

## Bài học cho SWE
- Khi cluster multi-tenant lớn dần thì tính lại xác suất quorum hỏng (vì thêm node làm tăng khả năng có hai node hỏng cùng lúc).
- Khi chọn số node mỗi tenant thì mô phỏng bằng phân bố tenant thật (vì cô lập và cân tải đổi chỗ cho nhau, không có giá trị đúng sẵn).

## Liên quan
- [[cell-based-va-blast-radius]] · [[multi-tenancy-va-co-lap-tenant]] · [[time-series-storage]]
- [[amazon-2020-shuffle-sharding-route-53]] (nơi Grafana Labs học ý tưởng)
