---
type: "source"
company: "CapitalOne"
year: 2021
year_note: "datePublished 2021-02-10 trong metadata trang; nghiên cứu bắt đầu khoảng tháng 8/2019 (bài nói ngay lúc Aurora Multi-Master GA)."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.capitalone.com/tech/software-engineering/comparing-dynamodb-and-aurora-global-database-and-aurora-multi-master/"
tags: "DynamoDB, Global Tables, Aurora Global Database, Multi-region, Failover, Dual write"
concepts: ["failover-va-replica", "chon-database-theo-workload", "migration-khong-downtime"]
fulltext: true
---
# Moving to DynamoDB to Increase Application Resiliency

**[[capitalone]] · 2021 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://www.capitalone.com/tech/software-engineering/comparing-dynamodb-and-aurora-global-database-and-aurora-multi-master/)

## Bối cảnh
- Một team ở Capital One chạy stack **active-active ở hai region AWS (East, West)**, service tự failover gần như tức thì, **trừ PostgreSQL**: primary ở một region, read replica ở region kia, promote mất **10–15 phút**.
- Ràng buộc: chỉ dùng database **managed** trên AWS (không tự vận hành MongoDB, Cassandra).

## Các lựa chọn đã cân nhắc
| Lựa chọn | Ưu | Nhược (lúc đánh giá, 2019) |
|---|---|---|
| Aurora Global Database | Failover chéo region khoảng 1 phút (AWS công bố RPO 1 giây, RTO < 1 phút) | Khi đó chỉ tương thích MySQL (sau có Postgres) |
| Aurora Multi-Master | Nhiều primary | Chỉ trong một region |
| DynamoDB | Active-active đa region (Global Tables), không cần failover | Mô hình dữ liệu mới, phải viết lại tầng persistence |

- Aurora Global được team thích sớm và đã PoC tốt, nhưng **DynamoDB là lựa chọn duy nhất active-active đa region** nên được chọn.

## Thay đổi chính
- **Global Tables** đồng bộ giữa region bằng stream, eventual consistency, replication latency khoảng 1 giây (đúng khi tải bình thường, tăng khi tải nặng).
- Mô hình NoSQL: thiết kế bảng **theo access pattern**, thường một bảng nhiều loại entity với prefix key (`tri#id`...). Không hợp cho reporting/ad-hoc query; cần stream sang kho khác nếu cần báo cáo.
- Vướng mắc: DynamoDB không có null/rỗng (dùng cấu trúc đánh dấu null), không có kiểu ngày (lưu chuỗi ISO UTC để sort được). Sửa thiết kế bảng vài lần: dùng composite key + timestamp làm sort key; bỏ filter (gây scan) để dùng query. `ReturnConsumedCapacity` giúp tối ưu.
- **Chế độ hai database:** ứng dụng đọc/ghi cả DynamoDB và PostgreSQL nhưng **chỉ trả dữ liệu PostgreSQL**. Chạy production vài tuần không lỗi rồi tắt PostgreSQL.

## Kết quả (theo team, 2021)
- Thời gian failover của ứng dụng giảm **99%**; bỏ hẳn quy trình và script failover cho tầng dữ liệu, vì mỗi region ghi vào bảng của mình.
- Hiệu năng query bằng hoặc tốt hơn (một phần do thiết kế cũ chưa tối ưu).

## Bài học cho SWE
- Ở stack active-active, database single-primary thường là phần **failover chậm nhất**. Muốn bỏ hẳn failover thì phải đổi mô hình dữ liệu ([[failover-va-replica]]).
- Đổi sang active-active eventual consistency nghĩa là chấp nhận xung đột ghi và mất khả năng query linh hoạt ([[chon-database-theo-workload]]).
- Dual write với bên cũ làm nguồn sự thật là cách chạy thử kho mới trên traffic thật ([[migration-khong-downtime]]).

## Liên quan
- [[capitalone-2020-active-active-shared-nothing]]
- [[failover-va-replica]] · [[chon-database-theo-workload]] · [[migration-khong-downtime]]
