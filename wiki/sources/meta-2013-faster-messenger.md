---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-11-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2013/11/13/android/building-a-faster-messenger/"
tags: "Messenger, Startup time, Tracing, Dependency injection, Bytecode rewriting, ASM, Performance regression test"
concepts: ["kien-truc-frontend", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Building a faster Messenger (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2013/11/13/android/building-a-faster-messenger/)

> Số liệu là theo Facebook, 2013.

## Bối cảnh
- Messenger đưa trở lại thành app riêng cho người nhắn tin nhiều; mục tiêu là startup và tốc độ trên Android và iOS.

## Thay đổi chính
- **iOS:** FBTracer đo wall-clock lúc khởi động, có dashboard; gỡ tính năng không dùng hoặc dời sang thread nền; rà code chung với app Facebook để binary Messenger chỉ chứa phần cần cho nhắn tin.
- **Android:** framework dependency injection làm startup chậm 30%. Dùng ASM sửa bytecode sau khi compile: tìm binding gỡ được an toàn, thêm static method tạo object, đổi lời gọi injector thành gọi static method.
- Dùng lại một view controller cho mọi hội thoại, tạo sẵn khi ở inbox; dời phát âm thanh khỏi main thread; tối ưu schema và query contacts.
- **Test startup trên mỗi diff:** máy Gingerbread và ICS gắn Mac mini, chạy startup 40 lần lấy trung bình, bắt thay đổi tới 100 ms.

## Vì sao
- Giữ được DI để test ở quy mô lớn mà vẫn lấy lại 30% thời gian khởi động.
- Hai ngày sau khi chạy test, thấy một diff logging không liên quan nhanh hơn 400 ms; merge ngay vào release branch.

## Bài học cho SWE
- Khi framework tiện cho test làm chậm runtime, biến đổi ở bước build (sửa bytecode) thay vì bỏ framework, vì vẫn giữ được khả năng test.
- Khi startup hay bị regression, chạy đo startup lặp nhiều lần trên thiết bị thật cho mỗi diff, vì regression bắt sớm thì biết diff nào gây ra.

## Liên quan
- [[kien-truc-frontend]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2012-rebuilding-android-app]] · [[meta-2014-messenger-mobile-first]]
