---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-04-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2016/04/13/ios/building-and-managing-ios-model-objects-with-remodel/"
tags: "iOS, Objective-C, Remodel, Code generation, Immutable value object, Type safety, NSCoding, Builder, Plugin, Algebraic data type, TypeScript, GCD"
concepts: ["kien-truc-frontend", "doi-ngon-ngu-va-runtime"]
fulltext: true
---
# Building and managing iOS model objects with Remodel (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/04/13/ios/building-and-managing-ios-model-objects-with-remodel/)

> Theo Facebook, 2016. Facebook open source Remodel; phần lớn bài gốc là code ví dụ của một app nhắn tin giả định.

## Bối cảnh
- Trong code Objective-C của Facebook, data hay được truyền bằng dictionary hoặc object viết tay. Dictionary không type-safe: compiler không kiểm field có mặt hay đúng type, truyền `NSNumber` vào chỗ `nickname` vẫn build được nhưng dễ crash lúc chạy. Object viết tay thì tốn công và dễ sai: một model immutable có `description` và `NSCoding` nhắc mỗi attribute bảy lần (header, initializer, encode, decode, description), còn `decodeObjectForKey` trả `id` nên có thể ra object sai type rồi crash về sau. Theo bài, việc lặp đi lặp lại làm người viết lơ là, và đó là lúc lỗi lọt vào.

## Thay đổi chính
1. **Developer khai schema trong file `.value`;** script Remodel sinh class Objective-C có property readonly, initializer, `description` và coding. Thêm property thành sửa một dòng.
2. **Mặc định sinh immutable value model,** với ba lý do bài nêu:
   - *Model đơn giản:* tách state (model) khỏi behavior (class một việc như `MessageSender`, `ConversationCustomizer`). Khi cả `Conversation` lẫn `Message` cùng có method gửi, người đọc không biết object nào thực sự gửi, và code dễ dồn thành object monolithic; tách ra thì người làm phần gửi và người làm phần quản lý thread sửa hai file khác nhau.
   - *Immutable:* model mutable sửa được từ mọi nơi. Property `atomic` không mô hình được thao tác get rồi set atomic; view quên reload khi data đổi có thể crash `UITableView` (`NSInternalInconsistencyException`, out-of-bounds khi xoá) hoặc hiện data lệch. Gom update path về một chỗ, kèm GCD thì update chạy trên một background queue và báo model mới qua listener.
   - *So sánh theo value:* so nội dung thay vì pointer để biết sub-object nào đổi; model dùng được làm key của `NSDictionary`, phần tử `NSSet`, và immutable nên `NSCopying` là hiển nhiên.
3. **Plugin bật/tắt theo từng model** bằng `includes`/`excludes`, ví dụ bỏ `RMCoding`, thêm `RMBuilder`. Builder giúp test chỉ đặt vài property cần thiết và tạo object với một phần property.
4. **Developer viết plugin riêng bằng JavaScript** (hoặc ngôn ngữ compile ra JS) theo API đơn giản; plugin thêm property, field hay cả file mới. Ví dụ `DictionaryCreator` sinh hàm tạo `NSDictionary`, tự cập nhật khi schema đổi.
5. **File `.adtValue` sinh algebraic data type:** nội dung tin nhắn là đúng một trong ảnh, sticker, text; object sinh ra có method `match` nhận một handler cho mỗi trường hợp.

## Vì sao
- Model sinh từ một schema thì mỗi attribute chỉ khai một chỗ, phần lặp lại do máy viết. Theo Facebook, khi codebase lớn lên, các tính chất này buộc tách data khỏi behavior, cho programming model đơn giản hơn, mở đường thử multi-threading lock-free và làm unit test dễ viết hơn.
- Một model `.value` có trường `type` và các field "chỉ set khi type là X" bắt consumer kiểm type trước mỗi lần đọc, dễ tạo object sai và không rõ phải validate bao nhiêu; ADT gói việc kiểm type và lấy dữ liệu vào một bước `match`.
- Remodel viết bằng TypeScript: JavaScript phổ biến và hợp functional programming, TypeScript thêm strong type và generics lúc compile.
- Bài không nêu số liệu (số model, số lỗi giảm) hay cái giá của immutable model; chỉ ghi plugin ví dụ chưa compile được khi model có type không phải pointer.

## Bài học cho SWE
- Khi cùng một attribute phải viết tay ở nhiều chỗ (header, initializer, coding, description) thì sinh code từ một schema (vì việc lặp tẻ nhạt dễ làm sai, và thêm property chỉ còn một dòng).
- Khi nhiều object có thể sửa cùng một model thì dùng model immutable và một update path tập trung (vì property `atomic` không bảo vệ được get-rồi-set, và view lỡ cập nhật có thể crash).
- Khi test chỉ cần vài property thì tạo object qua builder thay vì gọi initializer (vì thêm property mới sẽ không bắt sửa mọi test).

## Liên quan
- [[kien-truc-frontend]] · [[doi-ngon-ngu-va-runtime]]
- [[meta-2015-moments-client-data-model]] · [[meta-2016-ios-memory-leak-detection]] · [[meta-2014-flow-type-checker]]
