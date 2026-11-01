---
type: "source"
company: "Shopify"
year: 2018
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://shopify.engineering/implementing-chatops-into-our-incident-management-procedure"
tags: "Incident management, ChatOps, IMOC, Incident Command System, Slack bot, On-call"
concepts: ["xu-ly-su-co-va-on-call", "tu-dong-hoa-van-hanh"]
fulltext: true
year_note: "datePublished 2018-02-13 trên shopify.engineering; bài nhắc talk SREcon 2017 của tác giả"
---
# Implementing ChatOps into our Incident Management Procedure

**[[shopify]] · 2018 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://shopify.engineering/implementing-chatops-into-our-incident-management-procedure)

## Bối cảnh
- Production engineer (PE) của Shopify được coi là chuyên gia xử lý incident, nhưng xử lý incident vẫn rối và mệt: gặp lỗi mới, bám vào triệu chứng, quên các thói quen tốt khi bị áp lực.
- Shopify có lịch on-call riêng cho **IMOC** (incident manager on call) và một chatbot hỗ trợ IMOC.

## Thay đổi chính
- **Mô hình vai trò** rút gọn từ Incident Command System (ICS):
  - **IMOC** chỉ huy: lo liên lạc, giữ cho việc xử lý tiến lên, leo thang khi cần, theo dõi đến cùng. **IMOC trực để điều phối, không trực để sửa**; sửa là việc của chuyên gia từng thành phần.
  - **SRM** (Support Response Manager) lo liên lạc ra bên ngoài với merchant.
  - Nhóm vận hành: các chuyên gia thành phần trực tiếp sửa.
- **Quy trình:** alert page → xác nhận → IMOC mở incident → liên lạc, tìm và đẩy bản sửa → đóng incident, viết tài liệu gián đoạn dịch vụ → điều tra, họp RCA → hoàn thành mọi action item thì incident mới thực sự kết thúc.
- **Bot Spy** (dựa trên Lita, Ruby; nối với Slack, PagerDuty, StatusPage, GitHub qua webhook):
  - `spy page`, `spy pager ack` để gọi và nhận page ngay trong chat.
  - `spy start incident` gắn incident vào kênh **#war-room**, tự báo SRM, hiện các vấn đề đang mở trước đó. Mục đích: một chỗ thảo luận duy nhất, tránh nhiều cuộc thảo luận song song.
  - `spy incident tldr`: ai trong công ty cũng hỏi được đang có incident gì, ai tham gia, bắt đầu khi nào.
  - **Thao tác khắc phục từ kênh chat**: cân lại traffic, failover data center, blackhole job, deploy lock. Ai cũng thấy thao tác nào đã chạy.
  - `spy incident stop` sinh tài liệu gián đoạn dịch vụ từ các ghi chú gắn emoji 📝.
- **Chăm sóc IMOC:** nhắc cập nhật status page nếu incident kéo dài; nếu IMOC đã xử lý quá một khoảng thời gian định trước, bot gọi nhóm IMOC vào hỗ trợ (chống kiệt sức).

## Vì sao
- Theo Shopify, các bước xử lý incident **không nên dựa vào trí nhớ** của người đang chịu áp lực; bot nhắc và làm hộ các bước lặp lại.
- Gom thảo luận và thao tác vào một kênh giúp mọi người cùng hiểu tình hình, tránh nhầm lẫn ai đang làm gì.

## Bài học cho SWE
- Tách vai **chỉ huy** khỏi vai **sửa**: người chỉ huy giữ bức tranh chung và liên lạc, không chui vào debug ([[xu-ly-su-co-va-on-call]]).
- Đưa thao tác giảm thiểu (failover, deploy lock) vào kênh chat vừa nhanh vừa để lại dấu vết công khai ([[tu-dong-hoa-van-hanh]]).
- Mệt mỏi của on-call engineer là rủi ro vận hành; có thể phát hiện bằng thời lượng và tự gọi người thay.

## Liên quan
- [[shopify-2018-pods]] (cùng năm: pod và failover data center mà Spy gọi được)
- [[airbnb-2022-incident-management-slack]] · [[booking-2017-incidents-day-after]] · [[dropbox-2021-incident-management]]
- [[xu-ly-su-co-va-on-call]] · [[tu-dong-hoa-van-hanh]]
