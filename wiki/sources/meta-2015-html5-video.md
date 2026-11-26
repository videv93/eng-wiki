---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-12-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/12/18/web/why-we-chose-to-move-to-html5-video/"
tags: "HTML5 video, Flash, Logging parity, Browser bugs, SPDY, Gradual rollout, Page load time"
concepts: ["kien-truc-frontend", "migration-khong-downtime"]
fulltext: true
---
# Why we chose to move to HTML5 video (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2015/12/18/web/why-we-chose-to-move-to-html5-video/)

> Theo Facebook, 2015.

## Bối cảnh
- Facebook thay player Flash bằng HTML5 cho mọi video trên web (Flash chỉ còn cho game), vì không phải compile lại, dùng được hạ tầng test web (jest, WebDriver) và hỗ trợ screen reader.

## Thay đổi chính
- **Log tương đương:** một test suite chạy cùng kịch bản trên hai player rồi so log.
- **Bug trình duyệt:** bug SPDY của Chrome làm News Feed ngừng tải video khi tải quá nhiều cùng lúc; giảm số video tải đồng thời, huỷ ngay khi không cần.
- **Rollout theo trình duyệt:** trình duyệt cũ chạy HTML5 tệ hơn Flash, nên mở dần theo browser, version, OS.
- Sửa regression page load trước khi ship. Theo Facebook, video phát nhanh hơn và tương tác tăng.

## Vì sao
- Log của player nuôi view count và quyết định video nào được hiển thị, nên bản HTML5 phải log tương đương bản Flash.
- Bài không nêu số đo cho các cải thiện (thời gian bắt đầu phát, tương tác, page load).

## Bài học cho SWE
- Khi thay component sinh dữ liệu cho hệ khác thì chạy cùng kịch bản trên bản cũ và mới rồi so output (vì khác biệt cài đặt nhỏ khiến log tương đương khó hơn tưởng).
- Khi client đa dạng thì rollout theo nhóm browser/version (vì browser cũ chạy HTML5 tệ hơn Flash: nhiều lỗi hơn, tải lâu hơn).

## Liên quan
- [[kien-truc-frontend]] · [[migration-khong-downtime]]
- [[meta-2015-live-video-broadcasting]] · [[meta-2010-bigpipe]]
