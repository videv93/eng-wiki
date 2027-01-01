---
type: "source"
company: "Uber"
year: 2021
year_note: "Ngày 29/7/2021 ghi trên trang."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/pinot-real-time-ingestion/"
tags: "Apache Pinot, HDFS, Helix, Segment completion protocol"
concepts: ["olap-va-query-engine", "failover-va-replica"]
fulltext: true
---
# HDFS chết mà Pinot vẫn nạp: lấy segment từ máy bên cạnh (Uber, 2021)

**[[uber]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.uber.com/us/en/blog/pinot-real-time-ingestion/)

> Theo Uber, 2021; làm cùng team Pinot của LinkedIn.

## Bối cảnh
Server của Pinot đọc Kafka, gom thành segment, và khi đầy thì nộp lên. Trong các replica, đúng một bản được chọn để nộp; các bản khác tự dựng hoặc tải về.

Ban đầu segment đi qua **controller**, rồi controller ghi vào ổ đĩa gắn ngoài. Uber đổi sang HDFS, nạp được tới 100.000 message mỗi giây với ba server. Còn hai vấn đề:

- Nộp không được thì **ngừng đọc Kafka**. HDFS bảo trì vài giờ là dữ liệu realtime trễ vài giờ.
- Mọi segment vẫn đi qua controller.

## Thay đổi chính
Việc ghi lên HDFS không còn là điều kiện để đi tiếp. Giao thức đã bảo đảm ít nhất một server có segment hoàn chỉnh, nên server đó làm nguồn dự phòng.

Khi một server cần segment:

1. Nó lấy từ HDFS trước, nếu metadata có đường dẫn.
2. Không được thì hỏi Helix xem server nào đang giữ segment đó.
3. Nó tải từ một server bất kỳ trong danh sách.

Server cũng ghi thẳng lên HDFS, không qua controller nữa.

## Lỗi mới do thiết kế mới
Danh sách của Helix cập nhật bất đồng bộ. Server hỏi quá sớm sẽ thấy không ai giữ segment. Uber cho retry với thời gian chờ tăng dần.

## Kết quả
Họ cố ý làm HDFS không ghi được, và việc nạp vẫn chạy bình thường. Trên một cluster hơn 100 bảng realtime, traffic network ở controller giảm **hơn 10 lần**.

## Cái giá
Segment chưa lên HDFS thì luôn phải tải từ server khác, tốn CPU và network của máy đang phục vụ query. Uber định làm job quét để đẩy bù, nhưng hoãn: dữ liệu realtime thường giữ dưới một tuần, còn quét metadata thì nặng cho ZooKeeper.

## Bài học cho SWE
- Khi replica đã giữ bản đầy đủ thì đừng để storage ngoài chặn write path (vì hệ sẽ dừng theo nó).
- Khi bỏ một dependency cứng thì tự làm hỏng nó để thử (vì đường dự phòng chưa chạy thì chưa biết).

## Liên quan
- [[olap-va-query-engine]]
- [[failover-va-replica]]
- [[uber-2024-pinot-low-latency]] · [[linkedin-2025-pinot-hoptimator]]
