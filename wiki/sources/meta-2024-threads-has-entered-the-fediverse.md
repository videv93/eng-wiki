---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-03-21 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Giao thức và tích hợp"
url: "https://engineering.fb.com/2024/03/21/networking-traffic/threads-has-entered-the-fediverse/"
tags: "Threads, Fediverse, ActivityPub, Federation, Quote posts, FEP-e232, Misskey, Interoperability"
concepts: ["realtime-va-fan-out", "xac-thuc-va-phan-quyen"]
fulltext: true
---
# Threads liên thông với fediverse qua ActivityPub (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2024/03/21/networking-traffic/threads-has-entered-the-fediverse/)

> Theo Meta, 2024. Bài là thông báo bản beta kèm vài quyết định kỹ thuật; không có số đo.

## Bối cảnh
Threads liên thông với fediverse bằng ActivityPub (chuẩn W3C), giao thức server-to-server cho các server phi tập trung gửi nội dung cho nhau; mỗi server tự đặt chuẩn cộng đồng và chính sách kiểm duyệt (2024).

## Thay đổi chính
Bản beta cho user 18+ có profile công khai tự bật chia sẻ sang fediverse; bài của họ xem được trên các server ActivityPub như Mastodon. Giai đoạn đầu chưa có chiều ngược lại:
- User Threads chưa thấy ai like bài mình hay reply từ fediverse; muốn xem phải vào server kia.
- Không federate: bài giới hạn reply, reply cho bài không federate, bài có poll, repost của bài không federate.
- Threads không federate mọi post; vì reply có thể federate hoặc không, họ thêm UI và thông báo để user hiểu điều gì xảy ra, và hai nhóm user vẫn tương tác được.

Quyết định về quote post (ActivityPub chưa có spec chính thức):
1. Có nhiều cách không chính thức: FEP-e232 (biểu diễn inline quote giống mention), property `quoteURL`, `_misskey_quote` của Misskey (xây trên FEP-e232), và cách nối "RE: <URL>" vào nội dung cho server không hỗ trợ.
2. Threads cài cả FEP-e232 và `_misskey_quote`, chọn cái sau vì tên nói rõ nó không phải key chính thức và vì Misskey, Firefish và có thể server khác đã hỗ trợ.
3. Quote từ post đã federate chứa permalink "RE: <URL>" cùng biểu diễn có cấu trúc để nền tảng khác tự lấy và hiển thị; nếu post gốc không federate thì chỉ có permalink.

## Vì sao
Quote post không có spec nên mỗi server tự làm; Threads chọn tương thích với các cách đang dùng thay vì đặt chuẩn mới, và làm theo từng giai đoạn để xây an toàn.

## Cái giá
Dùng key không phải chuẩn chính thức. Kế hoạch sau: nội dung chảy từ fediverse vào Threads, follower hợp nhất; bài nêu chưa có mốc thời gian. Bài không nêu cách xử lý moderation hay tải federation.

## Bài học cho SWE
- Khi giao thức mở chưa có spec cho một tính năng thì cài các cách đang được dùng và đặt tên key cho thấy nó không chính thức (vì tương thích nhiều server hơn mà vẫn đổi được khi có chuẩn).
- Khi người dùng chọn bật liên thông thì thiết kế rõ UI cho tương tác giữa người bật và không bật (vì reply có thể không federate).

## Liên quan
- [[realtime-va-fan-out]] · [[xac-thuc-va-phan-quyen]]
- [[meta-2023-ha-tang-threads]]
