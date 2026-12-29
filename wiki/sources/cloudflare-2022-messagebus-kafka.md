---
type: "source"
company: "Cloudflare"
year: 2022
year_note: "Ngày trong metadata: 2022-07-19."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.cloudflare.com/using-apache-kafka-to-process-1-trillion-messages/"
tags: "Kafka, Protobuf, Schema registry, Partition skew, Lag alert"
concepts: ["event-driven-va-message-queue", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Messagebus: bọc Kafka cho cả công ty dùng, và cái giá của việc bọc quá kín (Cloudflare, 2022)

**[[cloudflare]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://blog.cloudflare.com/using-apache-kafka-to-process-1-trillion-messages/)

> Số liệu là theo Cloudflare, 2022. Bài chỉ nói về message giữa các service, không gồm log.

## Bối cảnh
Cloudflare dùng Kafka từ 2014. Tới 2022 họ có 14 cluster, khoảng 330 node, và đã xử lý hơn một nghìn tỉ message giữa các service. Cluster dùng chung nhất tên là Messagebus. Team Application Services phải làm sao để các team khác dùng được mà không cần giỏi Kafka.

## Thay đổi chính
- **Thư viện client** bằng Go, có sẵn cấu hình và tự xoay chứng chỉ mTLS.
- **Connector:** khai báo nguồn, bước biến đổi và đích qua biến môi trường là có một service chạy được.
- **Kho schema chung** bằng Protobuf, thay cho JSON. Mỗi lần merge đều kiểm breaking change và sinh code. Kho này còn ghi team nào sở hữu message nào, để biết gọi ai khi có chuyện.
- **Topic tạo bằng pull request.** Merge xong thì có luôn topic, biểu đồ và alert lag.

## Vì sao alert lag được bật sẵn
Lag ở đây tính bằng **thời gian** giữa message vừa ghi và message vừa đọc xong. Một alert này bắt được ba lỗi khác nhau: consumer không chạy, consumer không theo kịp, và consumer chạy nhưng không ack.

## Chỗ hỏng
Thư viện giấu Kafka hơi quá. Một thay đổi cấu hình trông vô hại đã dồn phần lớn message vào **một partition**. Trong một consumer group, mỗi partition chỉ có một consumer đọc, nên thêm máy không giúp được và message bị xử lý trễ. Sau đó họ sửa thư viện để khó lặp lại lỗi này.

## Cái giá
Mỗi topic chỉ chứa một loại message. Quy tắc này dễ hiểu nhưng sinh ra rất nhiều topic, mỗi topic lại có nhiều partition và ít nhất ba bản sao, nên topic ít traffic vẫn tốn máy.

## Bài học cho SWE
- Khi bọc một hệ phức tạp cho người khác dùng thì vẫn để lộ những lựa chọn ảnh hưởng tới tải, như partition key (vì người dùng sẽ đổi nó mà không biết hậu quả).
- Khi chỉ kịp làm một alert cho consumer thì chọn lag theo thời gian (vì nó bắt được nhiều kiểu lỗi nhất).

## Liên quan
- [[event-driven-va-message-queue]] · [[nen-tang-noi-bo-cho-service]]
- [[cloudflare-2023-kafka-consumer-restarts]] (năm sau, health check cho consumer) · [[doordash-2022-iguazu-kafka-flink]]
