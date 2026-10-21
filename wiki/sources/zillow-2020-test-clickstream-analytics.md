---
type: "source"
company: "Zillow"
year: 2020
year_note: "datePublished 2020-11-18 trong bản Wayback (2021). Ngoài sheet; tìm qua Wayback CDX của zillow.com/engineering/ và zillow.com/tech/."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.zillow.com/tech/how-zillow-tests-clickstream-analytics/"
tags: "Analytics event testing, Google Analytics, Data Streaming Platform test instance, Kafka topic, Selenium functional tests, passive schema tests every 5 min, Kafka Connect to S3"
concepts: ["pipeline-du-lieu-va-analytics", "observability-va-monitoring"]
fulltext: true
---
# How Zillow Tests Clickstream Analytics

**[[zillow]] · 2020 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://www.zillow.com/tech/how-zillow-tests-clickstream-analytics/)

## Bối cảnh
- Event analytics (page view, sự kiện) do dev gắn vào trang, gửi Google Analytics, rồi được kéo từ BigTable về data lake (bảng Hive). Zillow chưa có schema chung cho event.
- Dev đổi tên event (đổi chữ hoa, đổi cách gọi), xoá tính năng làm event ngừng bắn, hoặc thiếu trường: consumer phía sau hỏng mà không ai biết.

## Thay đổi chính
- Ở môi trường test, mọi microservice gửi event cho cả nhà cung cấp analytics lẫn **bản test của Data Streaming Platform**; DSP ghi vào **topic Kafka** (và Kafka Connect lưu S3), nên event đọc được ngay.
- **Test chức năng:** Selenium + ChromeDriver thao tác trang như người dùng, kiểm UI, rồi đọc topic Kafka theo anonymous ID để kiểm đúng event đã bắn với đủ dữ liệu. Nhược điểm: timing có thể làm event mất, tín hiệu không ổn định.
- **Test thụ động:** chạy **5 phút một lần**, đọc lại 10 phút gần nhất của topic và kiểm mỗi event đủ yêu cầu schema (ví dụ AnonymousId khác null); test phức tạp hơn kiểm chuỗi event (Contact phải đi sau PageView trang chi tiết nhà).

## Vì sao
- Event analytics là đầu vào của pipeline dữ liệu nhưng được sinh ở front-end; cần kiểm như một hợp đồng trước khi ship ([[pipeline-du-lieu-va-analytics]], [[observability-va-monitoring]]).

## Bài học cho SWE
- Dùng chính hạ tầng streaming làm nơi quan sát event trong test.
- Kết hợp test chức năng (đúng hành vi) và test thụ động liên tục (đúng schema) vì test chức năng hay chập chờn.

## Liên quan
- [[zillow-2020-data-streaming-platform]] · [[zillow-2018-clickstream-pipeline]] · [[zillow-2024-streeteasy-certified-datasets]]
- [[pipeline-du-lieu-va-analytics]] · [[observability-va-monitoring]]
