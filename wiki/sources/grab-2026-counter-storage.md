---
type: "source"
company: "Grab"
year: 2026
year_note: "Ngày đăng 2026-07-03 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/counter-service-storage-migration"
tags: "Aerospike, Data model, Shadow read, Rust, Time bucket"
concepts: ["counter-va-aggregation-gan-dung", "migration-khong-downtime", "chon-database-theo-workload"]
fulltext: true
---
# Grab đổi kho cho counter: phần lợi đến từ schema (Grab, 2026)

**[[grab]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.grab.com/counter-service-storage-migration)

> Theo Grab, 2026.

## Bối cảnh
Counter Service trả lời các câu như "thẻ này thanh toán hỏng mấy lần trong 90 phút qua" cho hệ chống gian lận, khoảng một tỉ request mỗi ngày. Số được giữ theo ba cỡ: 15 phút, giờ, ngày. Câu hỏi 90 phút lấy một bucket giờ và hai bucket 15 phút.

Mỗi event phải đọc ba bảng, cộng trong RAM rồi ghi lại, tức bốn lượt network. Đội database chọn chuyển sang Aerospike.

## Chép nguyên schema thì hỏng
Aerospike giữ index trong RAM, **64 byte cho mỗi record**. Mỗi bucket một record thì thành hàng tỉ record, và RAM cạn trước.

## Thay đổi chính
Mỗi counter ở mỗi cỡ là **một record**, bên trong là map từ thời điểm sang số đếm.
- Ghi là một thao tác atomic trên server: tăng một ô và xoá các ô đã cũ.
- Đọc lấy cả map rồi lọc ở client; map đủ nhỏ nên không đáng kể.
- TTL của record chỉ còn là lưới an toàn cho counter không còn ai ghi.

## Đổi kho không downtime
1. Tách mọi code đụng tới driver vào một module, chưa đổi hành vi.
2. Writer ghi kho cũ như thường, ghi thêm kho mới ở nền.
3. Reader trả kết quả kho cũ, đọc kho mới để so, tăng dần từ 5% tới 100%.
4. Chuyển traffic thật theo phần trăm; đổi config là quay lại được.

## Thử rồi bỏ
Chuyển index từ RAM sang NVMe để rẻ hơn thì p99 vọt lên, theo I/O của các hot key chứ không theo QPS. Họ quay lại index trong RAM.

## Kết quả
Đĩa từ khoảng 3 TB còn 1 TB, p99 đọc giảm khoảng 50%, chi phí mỗi node giảm 45–50%. Theo Grab, phần lớn đến từ schema, không phải từ database.

## Cái giá
Replica giảm từ 3 xuống 2, nên hỏng nhiều AZ cùng lúc sẽ mất số; Grab chấp nhận vì event mới sẽ bù dần. Client Rust còn non: không phân giải lại DNS, thay cả cluster thì phải restart.

## Bài học cho SWE
- Khi đổi database thì thiết kế lại schema theo cách nó tính chi phí (vì số record rẻ ở hệ này có thể là RAM ở hệ kia).
- Khi sắp đổi kho thì tách lớp truy cập dữ liệu thành một bước riêng (vì chỉ khi đó mới chạy hai kho song song được).

## Liên quan
- [[counter-va-aggregation-gan-dung]] · [[migration-khong-downtime]] · [[chon-database-theo-workload]]
- [[grab-2025-counter-service-rust]] (viết lại chính service này bằng Rust)
