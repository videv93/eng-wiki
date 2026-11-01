---
type: "source"
company: "Slack"
year: 2022
year_note: "Năm theo sheet 'Tất cả bài'; bản Wayback sớm nhất 2022-02-11. Ngoài Roadmap đọc."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://slack.engineering/building-self-driving-kafka-clusters-using-open-source-components/"
tags: "Kafka, Cruise Control, Kafka Manager, offset exporter, Chef, Terraform, ASG, Zookeeper 3.6, Consul KV, partition count bội số broker, replication throttle, jumbo frames, cutover sang cluster mới, tách cluster, d3en"
concepts: ["event-driven-va-message-queue", "tu-dong-hoa-van-hanh", "hot-partition-va-thundering-herd"]
fulltext: true
---
# Building Self-driving Kafka clusters using open source components

**[[slack]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://slack.engineering/building-self-driving-kafka-clusters-using-open-source-components/)

## Bối cảnh
- Kafka ở Slack là xương sống của Job Queue ([[slack-2017-scale-job-queue]]), pipeline log, trace, billing, analytics. Năm 2018 mỗi team tự chạy cluster Kafka riêng: nhiều phiên bản, lặp công sức.
- Dự án chuẩn hoá về một phiên bản (Kafka 2.0.1), một team nhỏ quản lý, nên phải tự động hoá tối đa. Quy mô (2022): khoảng **0,7 PB** trên **10 cluster**, hàng trăm node, hàng triệu message/giây, 6,5 Gbps lúc cao điểm; chi phí chủ yếu là phần cứng và **network**.

## Thay đổi chính
- **Provision tái lập được:** Chef cấu hình host, Terraform tạo ASG; bỏ gói Debian, tự build binary từ bản fork nội bộ lên S3. Zookeeper từng phải dựng tay (dễ dựng nhầm nhiều node cùng AZ); nâng lên **ZK 3.6** (thay node không cần restart cả cluster) và cấp ID duy nhất qua **Consul KV** trước khi node vào cluster, nên ZK cũng chạy bằng ASG.
- **Hot spot là gốc của mất ổn định:**
  - Đặt **số partition là bội số của số broker** và số consumer đều trên các node; khi thêm broker/consumer thì chỉnh lại để vẫn là bội số.
  - **Giới hạn bandwidth replication** khi rebalance (trước đó nó ăn hết tài nguyên của producer/consumer lúc cao điểm), và chỉ chuyển ít partition mỗi lần, thay đổi nhỏ liên tục.
  - **Cruise Control** (của LinkedIn) tự rebalance khi cluster lệch dần do lỗi cục bộ.
- **Chaos với dark traffic** trước khi cutover: làm bão hoà tài nguyên, tắt broker có kiểm soát. Phát hiện phục hồi bị giới hạn bởi **packet per second** → bật jumbo frames; lộ bug trong consumer dùng Sarama (Go) → chuyển một số sang client Confluent; ZK lỗi lan nhanh thành lỗi Kafka → **mỗi cluster Kafka một cluster ZK riêng**.
- **Tự phục vụ:** Kafka Manager cho mọi người xem metadata và tự tạo topic, tăng partition; offset exporter ra Prometheus và dashboard lag theo topic/consumer; gộp runbook thành một trang, dashboard thành một. Ít phải SSH vào broker hơn, cũng tốt cho bảo mật.
- **Nâng cấp bằng cutover, không nâng tại chỗ:** dựng cluster mới, kiểm bằng dark traffic, dừng ghi vào cluster cũ, ghi sang cluster mới, tắt cluster cũ khi hết retention. Cùng quy trình dùng để chuyển topic giữa cluster và thử loại EC2 mới.
- **Tách cluster chính (đầu 2021):** cluster 90 broker chạm trần network khoảng **40.000 pps**, pipeline log trễ hằng ngày. Tách ba topic lớn nhất sang cluster nhỏ trên d3en: **20 broker** đạt hiệu năng tương đương, khoảng **2,5 lần** hiệu quả hơn. Latency log xấu nhất từ khoảng **1,5 giờ xuống 3–4 phút**; alert on-call của pipeline log từ **71 xuống 9** một tháng.

## Vì sao
- Team nhỏ chỉ trụ được nếu thao tác thường ngày (rebalance, thay broker, tạo topic, trả lời "consumer có theo kịp không") không cần người.

## Bài học cho SWE
- Phân bố đều là điều kiện của tự động hoá: số partition không chia hết cho số broker thì có hot broker, và mọi thao tác quản trị khuếch đại hot spot đó.
- Thao tác bảo trì phải có rate limiting (replication throttle, ít partition mỗi lần) để không cạnh tranh với tải thật.
- Cluster lớn dùng chung đến một lúc thành nguồn noisy neighbor; cluster nhỏ chuyên dụng làm thao tác nhanh hơn và có fault isolation.
- Nâng cấp bằng dựng mới rồi chuyển đổi lấy lại được khả năng kiểm chứng trước khi chịu tải thật, đổi lại phải phối hợp consumer.

## Liên quan
- [[event-driven-va-message-queue]] · [[tu-dong-hoa-van-hanh]] · [[hot-partition-va-thundering-herd]]
- Job Queue dùng Kafka làm lớp đệm: [[slack-2017-scale-job-queue]]
