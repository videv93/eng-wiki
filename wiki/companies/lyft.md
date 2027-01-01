---
type: "company"
name: "Lyft"
years: "2018–2022"
sources: 6
---
# Lyft

## Mạch tiến hoá
Năm 2019, Amundsen, công cụ tìm dữ liệu dựa trên metadata, xếp hạng bảng theo số lần được query và lấy "ai hay dùng" từ audit log; metadata cơ bản công khai cho mọi người, metadata giàu chỉ cho người có quyền [[lyft-2019-amundsen]]. Nền tảng ML gồm Feature Service từ cuối 2017, một định nghĩa feature cho cả training lẫn serving [[lyft-2021-ml-feature-serving]], và LyftLearn trên Kubernetes cho training và batch prediction, không giới hạn thư viện mỗi team [[lyft-2021-lyftlearn-training-kubernetes]]. Trước các nền tảng ML 2021, đội Fraud (2018) đã thấy hạ tầng giới hạn model: hệ số logistic regression chép tay vào code, rồi phải serialize GBDT và tách decision service nguyên khối [[lyft-2018-fraud-shallow-sang-deep]]. Năm 2022, team bảo mật dùng graph để lần lỗ hổng tới đúng image cha đã mang nó vào [[lyft-2022-vulnerability-cascade]]. Năm 2019, Lyft kể việc Presto thay Redshift cho dashboard, với một gateway đứng trước nhiều cluster [[lyft-2019-presto-infrastructure]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 3. Quy mô lớn | Feature Service (Q4 2017): feature định nghĩa bằng SQL, nạp batch (Flyte) và stream (Flink), DynamoDB + Redis cho tra cứu, nhân bản sang Hive cho training (bài 3/2021). | [[lyft-2021-ml-feature-serving]] |
| 2018 | 3. Quy mô lớn | Chống gian lận: hệ số chép tay → GBDT serialize → TensorFlow; tách decision service nguyên khối (bài 7/2018). | [[lyft-2018-fraud-shallow-sang-deep]] |
| 2019 | 2. Tăng trưởng | Amundsen: tìm dữ liệu kiểu search engine, xếp hạng theo lượt query, metadata hành vi từ audit log; thời gian tìm còn khoảng 5%. | [[lyft-2019-amundsen]] |
| 2019 | 3. Quy mô lớn | Presto Gateway trước nhiều cluster, bảo trì không downtime. | [[lyft-2019-presto-infrastructure]] |
| 2021 | 3. Quy mô lớn | LyftLearn trên Kubernetes: notebook lên trong vài giây, container model có version, train song song theo tham số, chi phí mỗi lần train hiện cho người dùng. | [[lyft-2021-lyftlearn-training-kubernetes]] |
| 2022 | 3. Quy mô lớn | Graph các container image cho biết lỗ hổng đến từ image cha nào; chỉ quét thứ đang chạy. | [[lyft-2022-vulnerability-cascade]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[data-quality-va-catalog]]
- [[nen-tang-ml]]
- [[olap-va-query-engine]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[supply-chain-va-lo-hong]]
