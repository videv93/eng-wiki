---
type: "source"
company: "Vitess"
year: 2016
year_note: "Ngày trong URL: 2016-06-07."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://vitess.io/blog/2016-06-07-distributed-transactions-in-vitess/"
tags: "2PC, Prepare, Redo log, MySQL, Semi-sync, Sharding"
concepts: ["giao-dich-phan-tan", "sharding-va-tach-database"]
fulltext: true
---
# Dựng bước Prepare của 2PC trên một MySQL không hỗ trợ nó (Vitess, 2016)

**[[vitess]] · 2016 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://vitess.io/blog/2016-06-07-distributed-transactions-in-vitess/)

> Theo Vitess, 2016. Đây là bài chứng minh ý tưởng, chưa phải báo cáo vận hành.

## Bối cảnh
Khi đó Vitess chỉ commit chéo shard kiểu best-effort, nên có thể commit được một nửa. 2PC cần database hỗ trợ **Prepare**, mà XA của MySQL trước 5.7 chạy sai với replication.

## Prepare phải hứa điều gì
1. Không tự huỷ transaction.
2. Không từ chối commit.
3. Crash xong thì đưa transaction về lại trạng thái đã prepare.

MySQL gần như có sẵn hai điều đầu: câu lệnh đã chạy xong thì commit hầu như không thất bại. Chỉ thiếu điều thứ ba.

## Cách bù điều thứ ba
1. VTTablet, proxy đứng trước MySQL, nhớ mọi câu lệnh của transaction.
2. Khi nhận prepare, nó ghi danh sách đó vào bảng `redo_log` bằng **một transaction khác**. Ghi hỏng thì prepare hỏng.
3. MySQL crash, hoặc failover sang replica: proxy đọc redo log và chạy lại từng transaction, rồi mới nhận traffic.
4. Transaction manager nối lại và chốt commit hay rollback.

## Cấu hình phải tránh
- Group replication: commit có thể hỏng vì xung đột lock.
- Semi-sync có timeout: Vitess khuyên bỏ timeout. Thiếu ack thì coi database như đã chết và failover.

## Cái giá
Bài để ngỏ nhiều việc: transaction manager chết, lưu quyết định commit ở đâu, isolation level. Trường hợp hiếm mà mất transaction thì vẫn cần người sửa tay.

## Bài học cho SWE
- Khi một hệ thiếu tính năng cần cho protocol thì tách protocol thành từng lời hứa (vì có thể chỉ thiếu một, và bù được từ bên ngoài).

## Liên quan
- [[giao-dich-phan-tan]] · [[sharding-va-tach-database]]
- [[etsy-2023-payments-vitess-phan-3]] (vài năm sau, chọn chế độ transaction của Vitess cho dữ liệu thanh toán)
