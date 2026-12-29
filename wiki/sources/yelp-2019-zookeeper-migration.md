---
type: "source"
company: "Yelp"
year: 2019
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineeringblog.yelp.com/2019/01/migrating-kafkas-zookeeper-with-no-downtime.html"
tags: "Kafka, ZooKeeper, Migration, Quorum"
concepts: ["event-driven-va-message-queue", "migration-khong-downtime", "consensus-va-consistency"]
fulltext: true
---
# Dời Kafka sang ZooKeeper riêng bằng cách tách đôi một ensemble (Yelp, 2019)

**[[yelp]] · 2019 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineeringblog.yelp.com/2019/01/migrating-kafkas-zookeeper-with-no-downtime.html)

> Theo Yelp, 2019.

## Bối cảnh
Kafka của Yelp dùng chung ZooKeeper với các hệ khác như SmartStack và PaaSTA; tải tăng nên họ tách ZooKeeper riêng cho Kafka mà không để Kafka ngừng.

## Thay đổi chính
Ví dụ với ensemble ba node, cluster đích ban đầu rỗng:
1. Cho hai node đích gia nhập cluster nguồn thành năm node (node đích thứ ba để tắt nhằm giữ quorum); dữ liệu tự replicate sang.
2. Rolling restart ZooKeeper, rồi đổi `zookeeper.connect` của Kafka sang địa chỉ đích và rolling restart Kafka.
3. Ghi lại config cuối cùng cho hai phía, chưa restart.
4. Dùng iptables cắt đường giữa hai phía; hai node đích không đủ đa số nên không bầu được leader.
5. Restart đồng thời cả ba node đích để chạy leader election riêng.
6. Restart cluster nguồn với config ba node, gỡ luật iptables.

Với Kafka, ZooKeeper chỉ không dùng được từ lúc cắt network tới khi bầu xong leader.

## Kiểm chứng
Trước khi làm thật: stress test phân tán với message đánh số để đếm mất mát, dựng cluster tạm trên EC2 để chạy lại quy trình nhiều lần, và chạy zk-smoketest nền trong từng bước.

## Cái giá
Sau bước tách không quay lại được nếu không chép dữ liệu giữa hai cluster, có thể mất dữ liệu hoặc ngừng Kafka. Cluster đích phải rỗng; chuyển client vào cluster đã có dữ liệu thì dùng cách chặn rồi chép. Theo Yelp, nếu hẹn được downtime thì làm đơn giản hơn nhiều.

## Bài học cho SWE
- Khi cần tách một cluster consensus thì tận dụng replication của chính nó để chép dữ liệu (vì không phải tự sync).
- Khi quy trình có điểm không quay lại thì diễn tập nhiều lần trên cluster dựng tạm (vì lúc thật không có đường lùi).

## Liên quan
- [[consensus-va-consistency]]
- [[event-driven-va-message-queue]] · [[migration-khong-downtime]]
