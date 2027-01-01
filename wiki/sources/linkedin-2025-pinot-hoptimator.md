---
type: "source"
company: "LinkedIn"
year: 2025
year_note: "Ngày 18/4/2025 ghi trên trang; hệ chạy production từ 8/2024."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.linkedin.com/blog/engineering/infrastructure/powering-apache-pinot-ingestion-with-hoptimator"
tags: "Apache Pinot, Hoptimator, Flink SQL, Kafka, Airflow"
concepts: ["olap-va-query-engine", "stream-processing"]
fulltext: true
---
# Pinot tự dựng pipeline nạp dữ liệu cho mình (LinkedIn, 2025)

**[[linkedin]] · 2025 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://www.linkedin.com/blog/engineering/infrastructure/powering-apache-pinot-ingestion-with-hoptimator)

> Theo LinkedIn, 2025.

## Bối cảnh
Server của Pinot vừa nạp từ Kafka vừa trả lời query. Cách này cho dữ liệu tươi dưới một giây, nhưng server phải trả giá cho dữ liệu đầu vào không hợp:

- bản ghi có nhiều trường thừa vẫn phải giải mã hết;
- dòng không cần vẫn phải đọc rồi bỏ;
- Kafka partition lệch thì có server nóng, server rảnh.

Lượng vào tăng thì phải thêm server, dù đĩa còn trống. Trước đây team Pinot nhờ **bên phát dữ liệu** viết riêng job và topic cho Pinot. Những job đó rồi thành việc của team ứng dụng.

## Thay đổi chính
Đảo vai: bên nhận tự đặt hàng dữ liệu. Khi một bảng được đưa lên production:

1. Airflow xem các query thật trong lúc bảng chạy thử để ước lượng chi phí và cấp chỗ.
2. Một model đề xuất số partition và key để chia.
3. Airflow gọi Subscription API của Hoptimator với các yêu cầu đó.
4. Hoptimator dựng job Flink SQL, Kafka topic và quyền đọc; đoạn nào trùng với pipeline khác thì dùng chung.
5. Pinot đọc topic mới: chỉ có trường cần, chia đều, khớp cột partition của bảng.

Bảng đổi schema hay cần thêm partition thì DAG sửa subscription. Xoá subscription thì tài nguyên mồ côi được dọn. Theo LinkedIn, việc dựng pipeline từ hàng tuần còn vài phút, và mọi bảng production mới đều mặc định đi đường này.

## Cái giá
Mỗi bảng thêm một job Flink và một topic, do team nền tảng vận hành thay cho team ứng dụng. Bài không nêu chi phí phần thêm này, cũng không đo mức giảm CPU trên Pinot. Lọc dòng và cộng trước lúc đó vẫn là kế hoạch.

## Bài học cho SWE
- Khi một kho dữ liệu cần đầu vào đúng dạng thì để chính nó sở hữu bước chuẩn bị (vì logic riêng của nó sẽ không rải ra các team khác).
- Khi server vừa nạp vừa phục vụ query thì bỏ phần thừa trước khi tới server (vì CPU nạp và CPU query là một).

## Liên quan
- [[olap-va-query-engine]]
- [[stream-processing]]
- [[linkedin-2014-pinot]] · [[uber-2021-pinot-real-time-ingestion]]
