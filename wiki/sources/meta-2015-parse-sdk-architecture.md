---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-08-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/08/13/core-infra/the-parse-sdk-what-s-inside/"
tags: "Parse, Mobile SDK, Bolts, Task, Promise, Asynchronous API, Controller, Object state, Local Datastore, Open source"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# The Parse SDK: What's inside? (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/08/13/core-infra/the-parse-sdk-what-s-inside/)

> Theo Facebook, 2015. Bài đăng trước trên blog Parse, ngày team Parse open source SDK Android và iOS/OS X.

## Bối cảnh
- SDK phải gọi network, ghi disk và trả dữ liệu cho UI, tất cả bất đồng bộ và ngoài main thread. Team muốn thêm tính năng mà không breaking change, và giữ code testable khi codebase lớn dần.

## Thay đổi chính
1. **Gần như mọi API nội bộ trả `Task`** (Bolts, promise ghép được): save chuỗi `ParseObject` phụ thuộc nhau tuần tự, save các batch không liên quan song song, ghép cả hai thành một thao tác.
2. **Object instance giữ API public không đổi:** get/set property, save, fetch, delete.
3. **State gom bản trên server, mutation ở local và cache local.** Instance đưa state cho controller, nhận state mới rồi tự cập nhật.
4. **Controller định nghĩa thao tác của từng type,** serialize state sang REST format và chuyển cho networking. Local Datastore chỉ là một `ParseQueryController` khác, query ngay trên máy.

## Vì sao
- Instance còn nguyên thì tầng dưới refactor, thêm tính năng mà không breaking change. Serialization nằm ở controller nên instance và state gọn hơn, code instrument được để test. Bài không nêu cái giá của kiến trúc này hay số đo nào.

## Bài học cho SWE
- Khi SDK public phải thêm tính năng mà không làm vỡ code developer thì giữ object public mỏng, đẩy logic xuống controller trao đổi state (vì API surface còn nguyên thì tầng dưới đổi tự do).
- Khi cần nguồn dữ liệu khác thì viết thêm implementation của controller thay vì sửa object (vì Local Datastore chỉ cần một `ParseQueryController` mới).

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2015-moments-client-data-model]] · [[meta-2012-js-sdk-async-loading]]
