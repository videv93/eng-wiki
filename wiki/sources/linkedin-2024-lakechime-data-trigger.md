---
type: "source"
company: "LinkedIn"
year: 2024
year_note: "Ngày 2/5/2024 ghi trên trang."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://www.linkedin.com/blog/engineering/data-management/lakechime-a-data-trigger-service-for-modern-data-lakes"
tags: "Data trigger, Apache Iceberg, Hive, Airflow, Incremental compute"
concepts: ["cdc-va-lakehouse", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# LakeChime: pipeline biết dữ liệu đã tới bằng cách nào (LinkedIn, 2024)

**[[linkedin]] · 2024 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://www.linkedin.com/blog/engineering/data-management/lakechime-a-data-trigger-service-for-modern-data-lakes)

> Theo LinkedIn, 2024.

## Bối cảnh
Mỗi ngày hàng trăm nghìn pipeline chạy trên lake của LinkedIn, cái sau chờ dữ liệu của cái trước. Với bảng Hive, tín hiệu "đã có dữ liệu" là lúc một **partition được đăng ký**. Tín hiệu đó có hai lỗ:

- **Thô.** Partition theo ngày thì consumer chỉ chạy được mỗi ngày.
- **Chỉ báo một lần.** Partition đăng ký rồi vẫn có dữ liệu thêm vào. Đăng ký sớm thì người đọc nhận thiếu, đăng ký muộn thì mọi người phải chờ.

Iceberg báo theo **snapshot**, tức mỗi lần commit, nên mịn hơn. Nhưng LinkedIn còn rất nhiều pipeline dựa vào partition, không chuyển một lượt được.

## Thay đổi chính
LakeChime là một service đứng giữa, không phụ thuộc kiểu bảng:

1. Bên ghi đăng ký một event mỗi khi dữ liệu đổi, chứa cả partition lẫn snapshot ID, cùng tag như "đã đủ 99%".
2. LakeChime lưu event vào một relational database.
3. Airflow hỏi LakeChime theo điều kiện của từng pipeline.
4. Có event khớp thì pipeline chạy và nhận danh sách event đó.

| Trigger | Hỏi gì | Nhìn khoảng nào |
|---|---|---|
| Partition | Partition này đã có chưa? | Từ đầu tới giờ |
| Snapshot | Bảng có gì mới không? | Từ lần chạy trước tới giờ |

## Vì sao
- Mỗi event có cả hai thông tin, nên pipeline cũ vẫn chờ partition trên bảng Iceberg. Bảng đổi định dạng mà consumer không phải sửa.
- Mỗi event giữ ID của snapshot trước nó. Nối lại là ra đoạn cần đọc, và Spark chỉ xử lý phần đổi. Không có event thì bỏ luôn job.
- Metadata của Iceberg nằm trong file, còn Hive dùng MySQL. Lưu event trong database để chịu được lượng hỏi lớn.

## Cái giá
Người viết pipeline vẫn phải tự nghĩ logic tăng dần, mà theo LinkedIn thì khó. Họ định cho Coral tự đổi SQL batch sang dạng tăng dần. Bài không nêu số đo sau khi dùng.

## Bài học cho SWE
- Khi migrate định dạng mà consumer dựa vào tín hiệu cũ thì phát cả tín hiệu cũ lẫn mới (vì hai bên đổi được độc lập).
- Khi dữ liệu còn tới thêm sau tín hiệu đầu thì báo mỗi lần đổi (vì báo một lần bắt phải chọn giữa sớm và đủ).

## Liên quan
- [[cdc-va-lakehouse]] · [[pipeline-du-lieu-va-analytics]]
- [[linkedin-2022-opal-mutable-dataset]] · [[grab-2026-data-lake-iceberg]] (cùng bài toán Hive sang Iceberg)
