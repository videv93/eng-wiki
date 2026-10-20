---
type: "company"
name: "Lyft"
years: "2019–2021"
sources: 3
---
# Lyft

## Mạch tiến hoá
Năm 2019, Amundsen, công cụ tìm dữ liệu dựa trên metadata, xếp hạng bảng theo số lần được query và lấy "ai hay dùng" từ audit log; metadata cơ bản công khai cho mọi người, metadata giàu chỉ cho người có quyền [[lyft-2019-amundsen]]. Nền tảng ML gồm Feature Service từ cuối 2017, một định nghĩa feature cho cả training lẫn serving [[lyft-2021-ml-feature-serving]], và LyftLearn trên Kubernetes cho training và batch prediction, không giới hạn thư viện mỗi team [[lyft-2021-lyftlearn-training-kubernetes]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 3. Quy mô lớn | Feature Service (Q4 2017): feature định nghĩa bằng SQL, nạp batch (Flyte) và stream (Flink), DynamoDB + Redis cho tra cứu, nhân bản sang Hive cho training (bài 3/2021). | [[lyft-2021-ml-feature-serving]] |
| 2019 | 2. Tăng trưởng | Amundsen: tìm dữ liệu kiểu search engine, xếp hạng theo lượt query, metadata hành vi từ audit log; thời gian tìm còn khoảng 5%. | [[lyft-2019-amundsen]] |
| 2021 | 3. Quy mô lớn | LyftLearn trên Kubernetes: notebook lên trong vài giây, container model có version, train song song theo tham số, chi phí mỗi lần train hiện cho người dùng. | [[lyft-2021-lyftlearn-training-kubernetes]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[nen-tang-ml]]
- [[pipeline-du-lieu-va-analytics]]
