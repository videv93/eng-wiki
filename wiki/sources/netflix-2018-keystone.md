---
type: "source"
company: "Netflix"
year: 2018
year_note: "Năm theo queue; trang tải được không có ngày. Bài nêu 130 triệu thuê bao."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://medium.com/netflix-techblog/keystone-real-time-stream-processing-platform-a3ee651812a"
tags: "Keystone, Flink, Declarative reconciliation, Titus, Self-healing"
concepts: ["stream-processing", "nen-tang-noi-bo-cho-service", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Keystone: khai báo trạng thái mong muốn, nền tảng tự đưa hàng nghìn job streaming về đó (Netflix, 2018)

**[[netflix]] · 2018 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://medium.com/netflix-techblog/keystone-real-time-stream-processing-platform-a3ee651812a)

> Theo Netflix, 2018. Bài tổng quan, không nêu số đo độ tin cậy.

## Bối cảnh
Keystone chuyển hàng nghìn tỉ event mỗi ngày giữa các microservice của Netflix và chạy hàng nghìn job. Có hai dịch vụ: định tuyến event tới Elasticsearch, Hive hay Kafka, và nơi để team tự viết job Flink. Người dùng gồm cả kỹ sư hệ phân tán lẫn người phân tích. Team nền tảng không thể tự tay trông từng job.

## Khai báo rồi đối chiếu
1. Người dùng khai báo job mình muốn, qua UI hoặc API.
2. Khai báo được lưu ở **một** nơi làm source of truth, là AWS RDS.
3. Control plane so trạng thái thật với khai báo và gọi Spinnaker để deploy.
4. Lệch ở đâu, vì lỗi hay vì người dùng vừa đổi, thì đưa về khai báo.

Hệ quả là mọi lệnh nên idempotent: chạy lại không hại gì. Netflix nói nếu một cluster Kafka hỏng vì ZooKeeper lỗi, họ dựng lại được chỉ từ source of truth.

## Cô lập từng job
Mỗi job có một cluster Flink riêng trên container. Phần dùng chung chỉ còn ZooKeeper và S3 để lưu checkpoint. Job hỏng thì không kéo job khác theo.

## Tự hồi phục
Trong mỗi cluster có một health monitor lo các ca hay gặp:
- Flink và hệ container thấy số container khác nhau: tắt container lệch.
- Không bầu được leader: xử lý ở job manager.
- Một task manager cứ chết đi sống lại: thay nó.
- Container mất network: tắt nó.

## Để người dùng chọn đánh đổi
Khi deploy lại, job không state chọn giữa ít trễ và ít trùng. Job có state chọn chạy tiếp từ checkpoint hay làm lại từ đầu. Nền tảng không quyết thay, vì mỗi use case cần một kiểu.

## Cái giá
- Backfill bằng cách đổi nguồn sang data warehouse chỉ nên dùng cho job không state. Job có state chỉ tua lại được về checkpoint.
- Cho cả nền tảng lẫn người dùng test hết các layer vẫn là việc khó, chưa xong.

## Bài học cho SWE
- Khi phải vận hành hàng nghìn job giống nhau thì lưu trạng thái mong muốn và đối chiếu liên tục (vì cùng một vòng lặp lo được cả deploy lẫn sửa lỗi).
- Khi phục vụ nhiều nhóm người dùng thì để lộ các đánh đổi thành lựa chọn (vì không có một mức trễ và trùng nào hợp cho tất cả).

## Liên quan
- [[stream-processing]] · [[nen-tang-noi-bo-cho-service]] · [[tu-dong-hoa-van-hanh]]
- [[netflix-2022-data-mesh-platform]] (nền tảng về sau) · [[meta-2020-turbine]] (cũng quản lý hàng nghìn pipeline)
