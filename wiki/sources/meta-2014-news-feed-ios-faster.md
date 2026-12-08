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
- Sau khi app iOS chuyển sang native (2012) và thêm nhiều phần, News Feed chậm dần qua mỗi bản.
- Instrument từng bước tải feed cho thấy bottleneck ở model layer: Core Data đã phình lên hàng trăm entity.

## Thay đổi chính
- Core Data lưu dạng normalized trên SQLite: mỗi object trong JSON là một fetch-or-create, mỗi lần lưu chạm hàng chục index. Facebook thay bằng model layer riêng ("PONSO") theo ba nguyên tắc:
  1. **Immutable:** đổi một field là tạo object mới, không cần lock, thread safety gần như miễn phí.
  2. **Denormalized:** serialize bằng NSCoding, mỗi phần app một cache riêng, hết tranh chấp một store chung.
  3. **Consistency opt-in, asynchronous:** phần cần consistency đưa model cho một consistency controller; bản cập nhật được tính trên background queue, không chặn main thread.
- **Migration** (để A/B test được):
  1. Script sinh một protocol cho từng loại object.
  2. Object Core Data và PONSO cùng adopt protocol đó.
  3. Code feed chuyển dần từ class Core Data sang protocol.
  4. Rollout dần bằng Airlock. Theo Facebook, feed nhanh hơn khoảng 50% (tiêu đề bài); đoạn launch lại ghi "nearly twice as fast", bài không nói đo metric nào.

## Vì sao
- Theo Facebook, app chỉ là cache của dữ liệu trên server và dữ liệu tải về đã mới nhất, nên normalization đầy đủ và fetch-or-create không cần thiết.
- Cái giá: bỏ synchronous consistency của Core Data, chấp nhận eventual consistency bất đồng bộ; mặc định không bảo đảm gì, phần nào cần thì opt-in.

## Bài học cho SWE
- Khi client chỉ là cache của dữ liệu server, cân nhắc thay ORM normalized bằng model immutable lưu denormalized theo màn hình, vì mỗi lần ghi không còn chạm index của cả object graph.
- Khi thay model layer dưới một màn hình lớn, đặt một interface chung cho cả bản cũ và mới rồi chuyển code dần, vì như vậy A/B test được trước khi bỏ hẳn bản cũ.

## Liên quan
- [[kien-truc-frontend]] · [[cache-va-invalidation]]
- [[meta-2012-rebuilding-ios-app]] · [[meta-2014-ios-file-corruption]]
