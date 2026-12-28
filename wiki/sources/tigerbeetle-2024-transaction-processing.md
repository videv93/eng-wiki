---
type: "source"
company: "TigerBeetle"
year: 2024
year_note: "Ngày đăng 2024-07-23 (trong URL); bài viết nhân dịp gọi vốn Series A."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://tigerbeetle.com/blog/2024-07-23-rediscovering-transaction-processing-from-history-and-first-principles"
tags: "OLTP, Debit/Credit, Jim Gray, TPS, Row lock, Network RTT, Contention, Hot row, Batching, Two-phase commit, Deterministic simulation"
concepts: ["batching-va-round-trip", "hot-partition-va-thundering-herd", "chon-database-theo-workload", "ledger-va-doi-soat-tien"]
fulltext: true
---
# Rediscovering Transaction Processing From History and First Principles

**[[tigerbeetle]] · 2024 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://tigerbeetle.com/blog/2024-07-23-rediscovering-transaction-processing-from-history-and-first-principles)

> Bài của nhà sáng lập TigerBeetle (Joran Dirk Greef) nhân dịp gọi vốn; vừa kể lý do ra đời vừa quảng bá sản phẩm. Mọi nhận định về giới hạn của database đa dụng là **theo TigerBeetle**. Bài sau về quy mô: [[tigerbeetle-2026-trillion-transactions]].

## Bối cảnh
- Năm 1985, Jim Gray đề xuất đo OLTP bằng **TPS** và gắn TPS với **giá thành mỗi transaction**. "Transaction" chuẩn của ông không phải SQL transaction mà là **DebitCredit**: ghi nợ một tài khoản, ghi sổ kép, trả lời terminal. Mỗi giao dịch cập nhật account (ngẫu nhiên), ghi history (tuần tự), cập nhật teller và **branch** (ngẫu nhiên).
- Năm 2020, tác giả tư vấn cho một payments switch của ngân hàng trung ương (Mojaloop, Quỹ Gates): hàng nghìn dòng code bao quanh một database đa dụng để ghi nợ/có. Nhiệm vụ là tìm bottleneck.

## Phát hiện: row lock nhân với round-trip
- Mỗi giao dịch tài chính sinh **10–20 câu SQL** qua lại network trong khi **giữ row lock**: đọc số dư hai dòng, giữ lock, chuyển dữ liệu lên application layer, quyết định đủ tiền hay không ở ngoài database, ghi số dư mới, ghi bản ghi giao dịch.
- Thêm phần cứng không tăng được throughput. Theo tác giả, giới hạn nằm ở **concurrency control**: row lock tương tác với RTT. Ví dụ 2 RTT × 0,5 ms thì khoá bị giữ ít nhất 1 ms, tức tối đa khoảng 1000 giao dịch/giây trên mỗi dòng.
- Tệ hơn, giống tài khoản "branch" trong benchmark của Gray, doanh nghiệp có hàng chục triệu khách để ghi nợ nhưng chỉ vài **tài khoản nội bộ** để ghi có. Những hot row này bị lock trong hầu hết giao dịch, **serialize** cả hệ và xoá mất lợi ích của scale ngang. OLTP vốn có **tranh chấp nội tại**.
- Bối cảnh tăng tải: thanh toán tức thời ở Ấn Độ tăng 7000 lần trong 7 năm lên 14 tỉ giao dịch/tháng (số liệu 2024); Pix ở Brazil, FedNow ở Mỹ; năng lượng, game, tính tiền cloud theo giây.

## Thiết kế của TigerBeetle
- Debit/credit là **primitive hạng nhất**. Một debit/credit là 128 byte (2 cache line); một request 1 MiB chứa tới **8000 giao dịch**, xử lý trong **một round-trip, không row lock**. Theo TigerBeetle, việc trước cần ít nhất 8000 câu SQL nay là 1 query: đây là ý tưởng "1000 lần" của họ, "không làm gì đặc biệt".
- Không bỏ được hẳn round-trip (nhúng database vào tiến trình vẫn cần replication và đồng thuận) nhưng **khấu hao** được.
- Primitive phong phú hơn: giao dịch pending để giữ tiền rồi post, tự hoàn khi hết hạn; theo tác giả, TigerBeetle làm điều phối viên two-phase commit tốt.
- An toàn: Protocol-Aware Recovery (2018) cho lỗi storage, theo "Power of Ten" của NASA (cấp phát bộ nhớ tĩnh, hơn 6000 assertion), chạy trong **deterministic simulator** với model checking trên chính code.
- Từ 2020 đến production mất 4 năm; khách đầu tiên là một nhà cung cấp năng lượng.

## Vì sao
- Postgres, MySQL, SQLite (20–30 năm tuổi) tốt cho ứng dụng nhưng, theo TigerBeetle, được thiết kế cho thời kỳ ít giao dịch hơn ba bậc; extension hay stored procedure không gỡ được gốc là lock giữ qua network.

## Bài học cho SWE
- Trần throughput của giao dịch tương tác trên hot row là `1 / (thời gian giữ khoá)`; thời gian giữ lock gồm cả RTT tới ứng dụng ([[hot-partition-va-thundering-herd]]).
- Đưa quyết định vào trong database và **gom nhiều giao dịch vào một request** đổi bài toán từ "giảm network latency" sang "khấu hao network latency" ([[batching-va-round-trip]]).
- Workload ghi sổ kép có hình riêng (ít hot row, nhiều cold row); chọn engine theo hình đó thay vì mặc định database đa dụng ([[chon-database-theo-workload]]).
- So sánh với [[deno-2023-deno-kv-internals]]: giao dịch không tương tác gói điều kiện và lệnh ghi thành một lô, cũng để bỏ round-trip giữa lúc giữ trạng thái.

## Liên quan
- [[ledger-va-doi-soat-tien]]
- [[tigerbeetle-2026-trillion-transactions]] · [[deno-2023-deno-kv-internals]]
- [[batching-va-round-trip]] · [[hot-partition-va-thundering-herd]] · [[chon-database-theo-workload]] · [[giao-dich-phan-tan]]
