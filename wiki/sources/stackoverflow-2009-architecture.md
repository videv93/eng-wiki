---
type: "source"
company: "Stack Overflow"
year: 2009
year_note: "Bài HighScalability ngày 2009-08-05 (theo URL). Lấy toàn văn từ Wayback 2023; phần bảng số liệu (Stats) bị mất khi trích xuất, chỉ còn số trong phần thảo luận."
stage: "1. Khởi đầu"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://highscalability.com/blog/2009/8/5/stack-overflow-architecture.html"
tags: "Scale up, Two-tier, SQL Server, Microsoft stack, NoSQL, Multi-tenancy"
concepts: ["sharding-va-tach-database", "chi-phi-ha-tang", "chon-database-theo-workload"]
fulltext: true
---
# Stack Overflow Architecture (2009)

**[[stack-overflow]] · 2009 · 1. Khởi đầu · Độ khó: Dễ** — [bài gốc](https://highscalability.com/blog/2009/8/5/stack-overflow-architecture.html)

> Nguồn thứ cấp: Todd Hoff (HighScalability) tóm tắt podcast và blog của Jeff Atwood, Joel Spolsky. Nhận định ghi "theo Stack Overflow qua lời kể của HighScalability" hoặc "theo HighScalability". Ảnh chụp 7 năm trước [[stackoverflow-2016-architecture]].

## Bối cảnh
- 2009, Stack Overflow khoảng **16 triệu page view/tháng**, Alexa hạng khoảng 1.666; cùng hạ tầng chạy thêm Server Fault và Super User.
- Kiến trúc **hai tầng**: web server (ASP.NET MVC, C#) gọi thẳng database (SQL Server); toàn bộ stack Microsoft.
- Phần cứng (2009): hai web server 1U 4 core, 8 GB RAM; một database server 2U 8 core, **48 GB RAM** (vừa nâng lên).

## Thay đổi chính
- Không có thay đổi kiến trúc: điểm của bài là lựa chọn **scale up** (mua máy to hơn, thêm RAM) thay vì scale out lúc mọi người đang đổ xô sang NoSQL.
- Theo Joel Spolsky (qua HighScalability), họ đạt hiệu năng tương đương các site cỡ tương tự với **khoảng 1/10 phần cứng**.
- Còn nhiều đường lùi nếu cần scale: cache, thêm web server, đĩa nhanh hơn, denormalize, thêm RAM, partition một phần.

## Vì sao
- Theo Jeff Atwood: **"phần cứng rẻ, lập trình viên đắt"**; nâng RAM DB lên 48 GB rẻ hơn thời gian kỹ sư.
- Theo HighScalability: Stack Overflow ở "điểm ngọt" của scale up: lượng user tự giới hạn (lập trình viên), không lưu nhiều media, không có đồ thị xã hội phức tạp.
- **NoSQL khó** (theo HighScalability): mất aggregate, secondary index, query liên partition, giao dịch vượt một record; mọi bản denormalize phải tự cập nhật và tự xử lý lỗi một phần.
- Giấy phép Microsoft đi kèm scale up: khi phải scale out ra hàng chục core, chi phí license sẽ "cắn".

## Bài học cho SWE
- Scale up là lựa chọn hợp lệ cho một lớp bài toán khá lớn; đừng scale out "phòng hờ" khi chưa cần ([[sharding-va-tach-database]]).
- So chi phí phần cứng với chi phí kỹ sư, không chỉ so giá máy ([[chi-phi-ha-tang]]).
- Database quan hệ làm sẵn nhiều thứ mà NoSQL bắt mình tự viết; chỉ đổi khi workload thật sự đòi ([[chon-database-theo-workload]]).
- Người đọc bình luận chỉ ra điểm yếu: database là **single point of failure**. Scale up giải quyết hiệu năng, không giải quyết sẵn sàng.

## Liên quan
- [[stackoverflow-2016-architecture]] (7 năm sau: vẫn scale up, thêm cache, Redis, Elasticsearch) · [[stackoverflow-2023-teams-len-azure]]
- [[sharding-va-tach-database]] · [[chi-phi-ha-tang]] · [[chon-database-theo-workload]]
