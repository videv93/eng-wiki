---
type: "company"
name: "Box"
years: "2018–2018"
sources: 1
---
# Box

## Mạch tiến hoá
Dịch vụ lưu trữ và chia sẻ file cho doanh nghiệp; nguồn duy nhất trong wiki là bài 11/2018 về hạ tầng analytics. Box coi S3 là source of truth cho dữ liệu analytics, nên tính nhất quán cuối của `list()` (lúc đó) biến thành nguy cơ mất dữ liệu ở bước dedupe và ETL; họ viết Snitch, một filesystem kế thừa S3A với metastore DynamoDB, và phải ép mọi thành phần dùng nó qua cấu hình Hadoop chung [[box-2018-snitch-s3-consistency]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| ~2017 | 3. Quy mô lớn | Snitch: S3A + metastore DynamoDB phát hiện và chờ list nhất quán, salt lock chống hot partition, ép qua core-site.xml; chạy hơn một năm (bài 11/2018). | [[box-2018-snitch-s3-consistency]] |

## Concept liên quan
- [[hot-partition-va-thundering-herd]]
- [[object-storage-va-file-system]]
- [[pipeline-du-lieu-va-analytics]]
