---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-03-22 (trong URL). \"Threads\" ở đây là app nhắn tin của Instagram ra mắt 2019, không phải Threads năm 2023. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2021/03/22/networking-traffic/cutting-threads-send-latency-in-half/"
tags: "Instagram, Threads, Send latency, Write-through cache, Cross-region round trip, Request routing, A/B test, HTTP header"
concepts: ["do-tin-cay-va-multi-region", "batching-va-round-trip"]
fulltext: true
---
# Cutting Threads' send latency in half (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2021/03/22/networking-traffic/cutting-threads-send-latency-in-half/)

> Số liệu là "theo Facebook" (team Media Infrastructure của Instagram), năm 2021. Bài chỉ kể một trong nhiều cải tiến giúp giảm nửa send latency.

## Bối cảnh
- Threads, app nhắn tin của Instagram (2019), gửi media trên hạ tầng sẵn có, vốn không tối ưu cho send latency (từ lúc bấm gửi tới lúc người khác thấy).
- Endpoint "configure" ghi thông tin ingestion của media vào datastore và nằm trên critical path. Ở một region, endpoint này chạy lâu gấp bốn lần region kia, phần lớn là chờ I/O từ database metadata.

## Thay đổi chính
1. **Database metadata** là write-through cache tối ưu cho đọc: mỗi lần ghi phải đi tới backing store nằm ở region nhanh, nên request ở region chậm trả một round-trip liên region cho từng lần ghi.
2. **Team** route cả web request của endpoint configure sang region nhanh, để mọi lần ghi diễn ra gần backing store.
3. **Client** gắn một HTTP header riêng cho user trong nhóm test của A/B test; **routing layer** thấy header thì ép route sang region nhanh, vì nó không hỗ trợ A/B test theo user.

## Vì sao
- Không đặt được backing store ở region chậm, nên round-trip là bắt buộc; route cả request thì gộp nhiều round-trip ghi thành một.
- Kết quả: send latency của các request này giảm trung bình khoảng 29%. Bài không nêu cái giá cho phần còn lại của request khi chạy xa user hơn.

## Bài học cho SWE
- Khi một endpoint ghi nhiều lần vào store có backing ở region khác, route cả request tới region đó, vì trả một round-trip rẻ hơn trả mỗi lần ghi một round-trip.

## Liên quan
- [[do-tin-cay-va-multi-region]] · [[batching-va-round-trip]]
- [[meta-2020-messenger-lightspeed]]
