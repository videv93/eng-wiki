---
type: "company"
name: "Zerodha"
years: "2020–2021"
sources: 3
---
# Zerodha

## Mạch tiến hoá
Công ty môi giới chứng khoán Ấn Độ, khách tăng hơn 3 lần trong một năm (2020–2021). Theo CTO, họ trụ được nhờ các nguyên tắc lẽ thường: interface ổn định, viết lại thường xuyên (ticker viết lại ít nhất 5 lần), đóng băng tính năng để dọn nợ, PubSub giữa phòng ban, tự host phần mềm mã nguồn mở [[zerodha-2021-scale-bang-le-thuong]]. Theo bài 2021, Console chạy trên Postgres từ 2013, một cặp master-replica nhiều năm, rồi đầu năm 2020 được shard theo năm tài chính bằng `postgres_fdw`; một Postgres khác làm hot cache cho báo cáo [[zerodha-2021-working-with-postgresql]]. Cuối 2020, Zerodha kể việc đặt Veto trước OMS để từ chối lệnh sai sớm, và chuyển luật của đội rủi ro từ một DSL biểu thức sang Go nạp bằng plugin [[zerodha-2020-business-dsl]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2013 | 1. Khởi đầu | Dùng PostgreSQL từ khi bắt đầu xây stack; nhiều năm chỉ một cặp master-replica. | [[zerodha-2021-working-with-postgresql]] |
| 2015 | 2. Tăng trưởng | Ra mắt Kite (Python) với khoảng 1.000 user đồng thời; API sạch sau thành Kite Connect. | [[zerodha-2021-scale-bang-le-thuong]] |
| 2020 | 3. Quy mô lớn | Shard DB Console (gần 20 TB) theo năm tài chính bằng postgres_fdw trong dưới 2 giờ; Postgres làm hot cache. | [[zerodha-2021-working-with-postgresql]] |
| 2020 | 3. Quy mô lớn | Veto: reverse proxy kiểm tra lệnh trước OMS; luật bỏ DSL govaluate sang Go plugin (503 vs 907 ns/op), test đi kèm từng luật, hot reload. | [[zerodha-2020-business-dsl]] |
| 2021 | 3. Quy mô lớn | Hơn 1 triệu user đồng thời; ticker và Console viết lại bằng Go; tự host FOSS. | [[zerodha-2021-scale-bang-le-thuong]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[deploy-va-release-an-toan]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[realtime-va-fan-out]]
- [[sharding-va-tach-database]]
