---
type: "company"
name: "GitHub"
years: "2021–2026"
sources: 3
---
# GitHub

## Mạch tiến hoá
Rails + một MySQL; sau đó tách vài tính năng, thêm replica, ProxySQL; nhưng lõi vẫn là cluster `mysql1` được scale dọc liên tục. Từ 2019 họ **tách ảo** bằng schema domain + linter rồi dời vật lý bằng Vitess hoặc write-cutover tự viết; tải mỗi host giảm một nửa [[github-2021-partitioning-mysql]]. Song song, số developer gấp đôi làm quy trình deploy qua chatops vỡ, nên họ chuyển sang deploy tự động nhiều tầng canary [[github-2021-cai-thien-deploy]]. Hai bài cho thấy hai trục scale: dữ liệu và tổ chức. Năm 2026, bản tự host GitHub Enterprise Server bỏ cụm Elasticsearch trải qua primary và replica (gây khoá khi bảo trì) để dùng Cross Cluster Replication [[github-2026-search-ha-ghes]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| trước 2011 ("hơn 10 năm trước") | 1. Khởi đầu | Ruby on Rails + một MySQL chứa phần lớn dữ liệu. | [[github-2021-partitioning-mysql]] |
| 2019 | 3. Quy mô lớn | `mysql1` 950K query/giây; bắt đầu schema domain, query/transaction linter. | [[github-2021-partitioning-mysql]] |
| 2020 | 3. Quy mô lớn | Developer gấp đôi làm chatops vỡ; deploy dạng máy trạng thái: canary 2% → 20% → 100%, gate 5 phút. | [[github-2021-cai-thien-deploy]] |
| 2021 | 3. Quy mô lớn | Dời 130 bảng bận nhất sang cluster riêng (write-cutover vài chục ms); tải mỗi host giảm 50%. | [[github-2021-partitioning-mysql]] |
| 2026 | 4. Điều chỉnh | Search HA cho GitHub Enterprise Server: bỏ cụm Elasticsearch trải hai node, dùng cụm một node + Cross Cluster Replication. | [[github-2026-search-ha-ghes]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[failover-va-replica]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
