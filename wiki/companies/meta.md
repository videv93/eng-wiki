---
type: "company"
name: "Meta"
years: "2013–2026"
sources: 6
---
# Meta

## Mạch tiến hoá
Facebook khởi đầu trên LAMP với mỗi trường đại học một DB; mở rộng bằng Memcache, rồi TAO, rồi data center riêng, edge cạnh ISP và region nhiều toà nhà. Giai đoạn 2010–2020 là các ca góc của hệ phân tán: bất nhất cache giữa region, quản lý fleet hàng triệu máy, che lỗi phần cứng [[meta-2025-tien-hoa-ha-tang]]. Ở tầng MySQL, họ bật GTID cho mọi server năm 2014 và phải sửa MySQL để nâng cấp không downtime [[meta-2014-mysql-gtid]]. Năm 2026, hệ ingestion vài PB/ngày từ MySQL vào warehouse được chuyển từ pipeline do từng team sở hữu sang một dịch vụ do nền tảng quản lý, qua shadow và reverse shadow [[meta-2026-migrate-data-ingestion]]. Từ 2020, AI thay đổi mọi giả định về hạ tầng (cluster GPU đồng bộ thay vì phần cứng rẻ cộng phần mềm che lỗi) [[meta-2025-tien-hoa-ha-tang]]. Ở phía vận hành, năm 2025 Meta mô tả DrP, nền tảng biến playbook điều tra sự cố thành code chạy tự động khi alert bắn [[meta-2025-drp-root-cause]]. Ở tầng phần cứng, năm 2021 Meta mô tả cách tự phát hiện và khắc phục lỗi PCIe trên hàng triệu linh kiện, với rate limit để automation không rút máy hàng loạt [[meta-2021-pcie-faults]]. Một mốc sớm hơn: năm 2011–2013 Facebook gom các backend search riêng về Unicorn, một inverted index trên đồ thị xã hội, làm nền cho Graph Search [[meta-2013-graph-search]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2004 | 1. Khởi đầu | LAMP; mỗi trường đại học một DB; social graph liên trường; Memcache rồi TAO. | [[meta-2025-tien-hoa-ha-tang]] |
| 2010 | 3. Quy mô lớn | Nhiều DC, edge, region: cache invalidation giữa region, Twine/Shard Manager, Kraken/Taiji/Maelstrom. | [[meta-2025-tien-hoa-ha-tang]] |
| 2011–2013 | 3. Quy mô lớn | Unicorn mở rộng thành search engine (2011), mọi backend search cũ chuyển sang trước khi ra Graph Search (bài 3/2013); cạnh đồ thị làm từ khoá, static rank. | [[meta-2013-graph-search]] |
| 2014 | 3. Quy mô lớn | GTID trên mọi MySQL (fb-mysql), báo 12 bug lên upstream; failover trong 30 giây không mất dữ liệu. | [[meta-2014-mysql-gtid]] |
| 2021 | 3. Quy mô lớn | Phát hiện và khắc phục tự động lỗi PCIe trên hàng triệu linh kiện: ngưỡng theo nền tảng, khắc phục theo bậc, rate limit. | [[meta-2021-pcie-faults]] |
| 2022 | 4. Điều chỉnh | LLM: job training 128 → 4k GPU; cluster 24k H100 (2023), 129k H100 bằng cách dọn 5 DC. | [[meta-2025-tien-hoa-ha-tang]] |
| 2025 | 3. Quy mô lớn | DrP: playbook điều tra thành code, tự chạy khi alert bắn; 300+ team, 50.000 phân tích/ngày, MTTR giảm 20–80% (theo Meta). | [[meta-2025-drp-root-cause]] |
| 2026 | 4. Điều chỉnh | Chuyển hệ ingestion MySQL → warehouse (CDC) sang dịch vụ tự quản: shadow → reverse shadow → dọn dẹp. | [[meta-2026-migrate-data-ingestion]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[ha-tang-tim-kiem]]
- [[migration-khong-downtime]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
- [[tu-dong-hoa-van-hanh]]
- [[xu-ly-su-co-va-on-call]]
