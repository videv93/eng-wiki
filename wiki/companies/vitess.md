---
type: "company"
name: "Vitess (PlanetScale/CNCF)"
years: "2015–2026"
sources: 8
---
# Vitess (PlanetScale/CNCF)

## Mạch tiến hoá
Dự án open source, sinh ra ở YouTube khoảng 2010 khi tầng định tuyến shard được tách khỏi ứng dụng [[planetscale-2026-lich-su-shard-postgres]]. Bài 2022 giải thích bước cut-over của online schema change: đệm query bằng ACL có hạn, đổi tên bảng để ghi trở nên bất khả, bắt kịp binlog, rồi đổi tên bảng mới vào; bước nào cũng quay lui được [[vitess-2022-cut-over-online-ddl]]. Failover tự động do VTOrc đảm nhận từ 2022 [[vitess-2022-vtorc]]; năm 2026 ERS được làm cứng để không thất bại vì một replica trễ và không tự chọn bên khi split-brain [[vitess-2026-emergency-reparent]]. Gốc của Vitess là YouTube: năm 2015, khi đưa Vitess lên Kubernetes, bài giới thiệu cách shard theo khoảng keyspace ID và resharding trong suốt mà theo Vitess YouTube đã dùng cho gần như mọi database MySQL [[vitess-2015-cloud-native-sharding]]. Năm 2021, nâng Protobuf APIv2 làm CPU tăng tới 19%, nên Vitess viết trình sinh code tối ưu dạng plugin chạy cạnh upstream thay vì giữ fork bị bỏ rơi [[vitess-2021-protobuf-generator-go]]. Năm 2016, Vitess chỉ ra có thể làm 2PC trên MySQL bằng cách để proxy giữ redo log [[vitess-2016-2pc-tren-mysql]]. Tới 2024, global index được giữ đúng bằng thứ tự commit thay cho 2PC [[vitess-2024-consistent-lookup-vindex]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2010 | 2. Tăng trưởng | YouTube tách tầng định tuyến shard khỏi ứng dụng thành Vitess (theo bài tổng quan của PlanetScale). | [[planetscale-2026-lich-su-shard-postgres]] |
| 2015 | 3. Quy mô lớn | Vitess 2.0 trên Kubernetes: shard theo khoảng keyspace ID, resharding trong suốt bằng filtered replication, cutover khoảng một giây. | [[vitess-2015-cloud-native-sharding]] |
| 2016 | 3. Quy mô lớn | Đề xuất dựng Prepare của 2PC trên MySQL bằng redo log ở proxy. | [[vitess-2016-2pc-tren-mysql]] |
| 2021 | 4. Điều chỉnh | vtprotobuf: plugin cạnh trình sinh Protobuf APIv2 thay fork Gogo không còn bảo trì, thêm memory pool; CPU unmarshal 7,17 s → 0,63 s trên VReplication. | [[vitess-2021-protobuf-generator-go]] |
| 2022 | 3. Quy mô lớn | Cut-over online DDL nhiều lớp: buffering ACL 10 giây, stall 100 ms, RENAME đục lỗ, bắt kịp binlog, audit để khôi phục. | [[vitess-2022-cut-over-online-ddl]] |
| 2022 | 3. Quy mô lớn | VTOrc: orchestrator gốc của Vitess, dùng topology server và shard lock. | [[vitess-2022-vtorc]] |
| 2024 | 3. Quy mô lớn | Global index nhất quán không cần 2PC, nhờ commit theo thứ tự. | [[vitess-2024-consistent-lookup-vindex]] |
| 2026 | 4. Điều chỉnh | EmergencyReparentShard v25: bỏ qua tablet không thể thắng, sắp theo quan hệ trội GTID, split-brain do người chọn. | [[vitess-2026-emergency-reparent]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[deploy-va-release-an-toan]]
- [[doi-ngon-ngu-va-runtime]]
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[migration-khong-downtime]]
- [[quan-ly-fleet-va-migrate-code]]
- [[rpc-va-schema-evolution]]
- [[sharding-va-tach-database]]
- [[tu-dong-hoa-van-hanh]]
