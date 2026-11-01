---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-04-12 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2011/04/12/core-infra/scaling-the-messages-application-back-end/"
tags: "Facebook Messages, Cell, ZooKeeper, Consistent hashing, HBase, Write-through cache, Discovery service"
concepts: ["sharding-va-tach-database", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Scaling the Messages Application Back End (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2011/04/12/core-infra/scaling-the-messages-application-back-end/)

## Bối cảnh
- Messages mới gộp email, SMS, Chat và Inbox; cần một stack viết lại từ đầu, realtime, high availability, chở được lịch sử tin nhắn của hàng triệu user.

## Thay đổi chính
- **Application server là cửa duy nhất** cho mọi đọc/ghi của một user, nên cache của nó là write-through và giữ toàn bộ "ảnh gần đây" của user, hit rate cao.
- **Cell:** hệ chia thành nhiều cell, mỗi cell một cluster application server, một nhóm ZooKeeper và một HBase riêng làm metadata store. Trong cell, mỗi server đăng ký N token trên consistent hash ring; server chết thì hàng xóm nhận user.
- **Data access layer:** log theo thời gian là source of truth của dữ liệu user, cộng snapshot đã serialize; store bên dưới cắm thay được.
- **Discovery service** giữ ánh xạ user → cell; client trong service này theo dõi ZooKeeper để tính server đúng.
- Service phụ: MTA proxy tách email/đính kèm vào Haystack, service xoá cache đếm tin trong memcache ở mọi data center, và công cụ bật/tắt cell, rolling deploy.

## Vì sao
- Theo Facebook, cell giúp scale từng phần, giới hạn phạm vi lỗi (metadata store hỏng chỉ ảnh hưởng ít user), nâng cấp dễ và đặt cell ở data center khác để disaster recovery.

## Bài học cho SWE
- Một chủ duy nhất cho mỗi user thì cache write-through đơn giản và đúng.
- Cell gói cả compute lẫn storage là đơn vị scale và đơn vị lỗi.

## Liên quan
- [[sharding-va-tach-database]] · [[do-tin-cay-va-multi-region]]
- [[meta-2014-hydrabase]] · [[meta-2018-messenger-storage]] · [[meta-2009-haystack-luu-tru-anh]]
