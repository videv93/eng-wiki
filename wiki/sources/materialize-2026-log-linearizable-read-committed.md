---
type: "source"
company: "Materialize"
year: 2026
year_note: "Ngày ghi trong bài: 13/10/2026."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://materialize.com/blog/building-a-linearizable-log-on-read-committed/"
tags: "PostgreSQL, Isolation level, Linearizability, Metastable failure, Lean"
concepts: ["consensus-va-consistency", "giao-dich-phan-tan", "migration-khong-downtime"]
fulltext: true
---
# Bỏ SERIALIZABLE mà vẫn linearizable, và chứng minh được (Materialize, 2026)

**[[materialize]] · 2026 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://materialize.com/blog/building-a-linearizable-log-on-read-committed/)

> Số liệu là theo Materialize, đo lại trên một máy RDS db.r6g.2xlarge.

## Incident
Materialize giữ metadata của mỗi object trong PostgreSQL, dưới dạng log đánh số. Muốn đổi trạng thái thì thêm một dòng với điều kiện dòng trước vẫn là mới nhất (compare-and-set). Tháng 6, một hệ do khách tự vận hành có latency từ vài mili giây nhảy lên **30 giây** và không tự hồi.

Nguyên nhân nằm ở isolation `SERIALIZABLE`:
1. PostgreSQL ghi nhận mọi thứ transaction đã đọc bằng SIRead lock, giữ tới khi mọi transaction chồng thời gian với nó xong.
2. Mỗi lần ghi phải dò các lock này.
3. Transaction chậm đi một chút thì lock dồn lại, dò lâu hơn, transaction lại chậm hơn.

Đây là metastable failure: hết nguyên nhân ban đầu mà hệ vẫn kẹt, phải bớt tải mới ra. Máy to hơn chỉ dời ngưỡng.

## Thay đổi chính
Chạy ở `READ COMMITTED` và dựa vào một bất biến: số thứ tự của một log luôn **liền nhau**. Khi đó "có dòng N và chưa có dòng N+1" đồng nghĩa N là mới nhất. Vế đầu là một `SELECT`, vế sau do primary key canh.

Hai kẽ hở phải bịt:
- **Dọn log cũ chen vào giữa.** Dòng N bị xoá ngay trước khi chèn N+1 thì log đứt đoạn. Câu lệnh giữ lock nhẹ trên dòng N; nó chỉ chặn việc xoá, không chặn người ghi khác.
- **Lần ghi đầu.** Chưa có dòng trước để giữ, nên chèn kèm một dòng đánh số −1 không bao giờ bị dọn; người tới sau sẽ đụng nó.

## Chứng minh rồi mới đổi
Họ mô hình hoá hành vi của PostgreSQL bằng Lean 4 và chứng minh mọi cách đan xen đều tương đương một thứ tự tuần tự. Lần ghi đầu là chỗ phải làm lại nhiều nhất.

Rollout cũng nằm trong lập luận. Trộn query cũ và mới có thể sai, nên bản mới ban đầu vẫn chạy `SERIALIZABLE`; chỉ khi bản cũ tắt hết mới bật cờ đổi isolation.

## Kết quả
Cũ sập sau khoảng 4.300 compare-and-set mỗi giây. Mới chạy tới 13.000 mà chưa chạm trần, và quá tải thì chậm rồi tự hồi.

## Cái giá
Tính đúng nay nằm trong câu SQL và bất biến của bảng, không còn do isolation lo hộ. Cờ vẫn tắt mặc định.

## Bài học cho SWE
- Khi hệ không hồi sau khi hết tải đột biến thì tìm vòng tự nuôi (vì sửa nguyên nhân ban đầu không ngăn được lần sau).
- Khi hạ isolation level thì viết ra bất biến thay thế nó (vì mỗi câu lệnh giờ có thể thấy hai thời điểm khác nhau).

## Liên quan
- [[consensus-va-consistency]] · [[giao-dich-phan-tan]] · [[migration-khong-downtime]]
- [[jepsen-2020-postgresql-12-3]] · [[tigerbeetle-2026-trillion-transactions]]
