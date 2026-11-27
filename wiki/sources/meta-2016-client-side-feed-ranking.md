---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-10-20 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2016/10/20/networking-traffic/client-side-ranking-to-more-efficiently-show-people-stories-in-feed/"
tags: "News Feed, Client-side ranking, Persistent cache, Emerging markets, Poor network, Media preloading, Mobile"
concepts: ["kien-truc-frontend", "cache-va-invalidation"]
fulltext: true
---
# Client-side ranking to more efficiently show people stories in feed (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/10/20/networking-traffic/client-side-ranking-to-more-efficiently-show-people-stories-in-feed/)

> Theo Facebook, 2016.

## Bối cảnh
- Trước đây server rank toàn bộ News Feed; client hiện từng batch đúng thứ tự đó, story chưa xem nằm trong persistent cache cũng theo thứ tự ấy. Ở thị trường mới nổi, feed đầy spinner và ô xám vì media được gửi không tính tới chất lượng kết nối.
- Nguyên tắc mới: network nhanh là phần cộng thêm, không phải điều kiện; story chỉ có giá trị khi media đã tải xong.

## Thay đổi chính
1. **Client chọn story kế tiếp mỗi lần cuộn qua một story,** từ pool gồm story mới của server và story chưa xem trong persistent cache.
2. **Story server gửi thêm được rank trên client** và chèn đúng chỗ.
3. **Client tạm hạ hạng story có media chưa tải xong** (ảnh, video, link preview); video có thể không tự phát khi network kém.

## Vì sao
- Lúc ảnh tải xong, story đã rank sẵn có thể kém liên quan hơn story mới từ server, nên chọn lại mỗi lần cuộn giữ feed sát hơn. Server chậm thì cache vẫn cấp story cho pool; chỉ hiện story đủ media nên ít spinner, ô xám.
- Bài không nêu số đo kết quả hay chi phí của việc rank trên client.

## Bài học cho SWE
- Khi client hay gặp network chậm thì cho client chọn lại thứ tự từ những gì đã có trên máy (vì thứ tự server định sẵn không biết media nào đã tải).
- Khi xếp nội dung trên mobile thì coi story là sẵn sàng khi media đã tải, không phải khi metadata về (vì story thiếu media chỉ hiện spinner và ô xám).

## Liên quan
- [[kien-truc-frontend]] · [[cache-va-invalidation]]
- [[meta-2016-facebook-lite]] · [[meta-2015-android-device-network-classes]]
