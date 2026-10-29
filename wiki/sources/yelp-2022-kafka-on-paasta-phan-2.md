---
type: "source"
company: "Yelp"
year: 2022
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineeringblog.yelp.com/2022/03/kafka-on-paasta-part-two.html"
tags: "Kafka, Migration, Kubernetes, Cruise Control, Darklaunch"
concepts: ["migration-khong-downtime", "nen-tang-noi-bo-cho-service", "event-driven-va-message-queue", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Kafka on PaaSTA: Running Kafka on Kubernetes at Yelp (Part 2 - Migration)

**[[yelp]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineeringblog.yelp.com/2022/03/kafka-on-paasta-part-two.html)

> Phần 2 (migration). Phần 1 (kiến trúc): [[yelp-2021-kafka-on-paasta-phan-1]].

## Bối cảnh
Chuyển các cluster Kafka đang chạy từ EC2 sang Kubernetes (PaaSTA) mà **producer và consumer không bị gián đoạn**. Ba thành phần phải thay:

| Thành phần | EC2 | PaaSTA |
|---|---|---|
| Điểm vào cluster | ELB | service mesh của Yelp |
| Cân bằng cluster | thuật toán rebalance trong kafka-utils | Cruise Control |
| Tự đặt số partition | cron job (Puppet) | job Tron |

Nhiều hệ nội bộ đọc file `kafka_discovery`; họ chỉ đổi `broker_list` trỏ sang điểm vào của mesh để giữ tương thích, và nhân dịp bỏ Puppet làm source of truth.

## Các bước
1. Dựng load balancer trên mesh cho mỗi cluster, quảng bá cả broker EC2: client có **hai đường vào**; xoá cache discovery cũ.
2. Dựng Cruise Control với **self-healing tắt** (không để hai thuật toán rebalance cùng chạy); dựng instance PaaSTA nhưng tắt việc operator gọi Cruise Control.
3. Với cluster N broker, **thêm N broker PaaSTA**: cluster tạm gấp đôi. Tắt rebalance cũ.
4. Một **helper service** gọi API `remove_broker` của Cruise Control để dời partition khỏi từng broker EC2 một.
5. Hết dữ liệu thì thu ASG về 0, bỏ ELB khỏi config. Hạ tầng AWS quản bằng Terraform nên rollback chỉ là `git revert`. Cuối cùng bật self-healing.

## Đánh đổi và rủi ro
- **Gấp đôi cluster** tốn tiền tạm thời và làm cluster lớn càng lớn, nhưng nhanh hơn kiểu thêm một bớt một (vốn cần sửa logic operator và tự ghép cặp broker cùng AZ). Phương án MirrorMaker sang cluster mới bị loại vì bước copy dữ liệu dài.
- **Rollback** là đảo ngược từng bước (dùng `add_broker`). Cả migrate lẫn rollback đều **phụ thuộc Cruise Control khoẻ**: cấp dư tài nguyên, giám sát, có instance dự phòng. Từng gặp Cruise Control hỏng vì partition offline; giảm cửa sổ lookback giúp nó dựng lại mô hình nhanh hơn.
- **Darklaunch:** clone một cluster bằng MirrorMaker rồi migrate thử trọn vẹn ở non-prod, rồi ở prod; sau đó migrate thật dev và staging trước production.

## Bài học cho SWE
- Migrate hệ có trạng thái: dựng đường mới song song, **chuyển dữ liệu bằng chính cơ chế rebalance của hệ**, rồi mới gỡ đường cũ ([[migration-khong-downtime]]).
- Tắt mọi tự động hoá có thể tranh nhau trong lúc migrate, bật lại khi xong.
- Công cụ migrate cũng là một điểm hỏng; cấp dư và có bản dự phòng cho nó ([[nen-tang-noi-bo-cho-service]]).

## Liên quan
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[event-driven-va-message-queue]]
- [[tu-dong-hoa-van-hanh]]
- Phần trước: [[yelp-2021-kafka-on-paasta-phan-1]]
