---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-10-31 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2014/10/31/ios/making-news-feed-nearly-50-faster-on-ios/"
tags: "iOS, Core Data, SQLite, Immutable model, Denormalization, Eventual consistency, A/B test"
concepts: ["kien-truc-frontend", "cache-va-invalidation"]
fulltext: true
---
# Making News Feed nearly 50% faster on iOS (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2014/10/31/ios/making-news-feed-nearly-50-faster-on-ios/)

> Số liệu là theo Facebook, 2014. Bản native đầu tiên: [[meta-2012-rebuilding-ios-app]].

## Bối cảnh
- Sau khi chuyển app iOS từ HTML5 sang native (2012) rồi viết lại thêm Timeline, Groups, Pages, Search, News Feed chậm dần qua mỗi bản phát hành.
- Instrument từng bước tải feed (network, parse, xử lý dữ liệu, layout, tạo view) cho thấy bottleneck ở model layer: Core Data đã phình từ vài chục lên hàng trăm entity, Pages có hơn 100 field.

## Thay đổi chính
- Core Data lưu dạng normalized trên SQLite: mỗi object trong JSON là một fetch-or-create, mỗi lần lưu chạm hàng chục index. Facebook thay bằng model layer riêng ("PONSO") theo ba nguyên tắc:
  1. **Immutable:** đổi một field là tạo object mới, không cần lock, thread safety gần như miễn phí.
  2. **Denormalized:** serialize bằng NSCoding, mỗi phần app một cache riêng, hết tranh chấp một store chung.
  3. **Consistency opt-in, asynchronous:** mặc định không đảm bảo; phần nào cần thì đưa model cho một consistency controller tính bản cập nhật trên background queue, không chặn main thread.
- **Migration:** script sinh protocol cho từng loại object; cả object Core Data lẫn PONSO cùng adopt, code feed chuyển dần sang protocol để A/B test được. Rollout bằng Airlock; feed nhanh gần gấp đôi.

## Vì sao
- App chỉ là cache của dữ liệu nằm trên server, dữ liệu tải về đã mới nhất, nên normalization đầy đủ và synchronous consistency của ORM là chi phí thừa; eventual consistency là đủ.

## Bài học cho SWE
- Khi client chỉ là cache của dữ liệu server, cân nhắc bỏ ORM normalized để dùng model immutable, lưu denormalized theo từng màn hình, vì mỗi lần ghi khi ấy không phải cập nhật index của cả object graph.
- Khi thay model layer dưới một màn hình lớn, đặt một interface chung cho cả bản cũ và mới rồi chuyển code dần, vì như vậy A/B test được trước khi bỏ hẳn bản cũ.

## Liên quan
- [[kien-truc-frontend]] · [[cache-va-invalidation]]
- [[meta-2012-rebuilding-ios-app]] · [[meta-2014-ios-file-corruption]]
