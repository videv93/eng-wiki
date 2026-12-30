---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-04-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2017/04/18/web/relay-modern-simpler-faster-more-extensible/"
tags: "Relay, Relay Modern, GraphQL, React, React Native, Persisted query, Compiler, Ahead-of-time, Mutation, Cache eviction, Garbage collection, Marketplace, TTI, Open source"
concepts: ["kien-truc-frontend", "batching-va-round-trip", "api-design-va-graphql"]
fulltext: true
---
# Relay Modern: Simpler, faster, more extensible (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2017/04/18/web/relay-modern-simpler-faster-more-extensible/)

> Theo Facebook, 2017. GraphQL mà Relay dựa vào: [[meta-2015-graphql]]; Relay trong bản facebook.com mới: [[meta-2020-facebook-com-tech-stack]].

## Bối cảnh
- Relay là framework JavaScript ghép React với GraphQL. Không có framework, app lớn dần thì khó quản network request, error handling, data consistency, và sửa nhỏ cũng phải đụng khắp codebase.
- Relay dựa trên hai ý: **colocation** (mỗi container giữ cả React component lẫn GraphQL fragment nó cần) và **declarative data fetching** (developer khai cần dữ liệu gì, Relay lo load, cache, update).
- Relay ban đầu nhắm desktop và tablet. Trên mobile yếu, API linh hoạt của nó khó đạt hiệu năng mong muốn; developer còn chê API quá "magical", khó học và khó đoán.

## Thay đổi chính
1. **Query thành static, gửi bằng ID:** lấy ý từ app iOS/Android native (dùng GraphQL từ 2012), vốn phải nối chuỗi để dựng query, có khi dài hàng chục nghìn dòng, rồi upload qua connection chậm, trong khi mọi máy gửi gần như cùng query. Relay compiler gom fragment khắp app, dựng query, lưu sẵn lên server, sinh artifact cho runtime; app chỉ gửi ID cùng variable.
2. **Compiler tối ưu trước khi chạy:** flattening bỏ field trùng, constant inlining cắt sẵn nhánh điều kiện đã biết, nên server có thể chạy query nhanh hơn và runtime xử lý kết quả nhanh hơn.
3. **Mutation tường minh:** classic Relay lấy "fat query" (mọi thứ có thể đổi) giao với các query đã chạy để tính phần cần refetch. Relay Modern bắt developer khai đúng field cần lấy sau mutation và cách cập nhật cache, cho phép logic tuỳ ý (ví dụ sort danh sách ở client).
4. **Garbage collection cho cache:** dữ liệu không còn view nào dùng bị evict, để cache của app sống lâu không phình mãi; developer không phải tự quản.
5. **Tách ba package:** `relay-compiler`, `relay-runtime` và `react-relay`.

## Vì sao
- Query static thì dựng một lần lúc phát triển; app không còn nối và upload chuỗi query dài. App native đi trước nhờ đó giảm mạnh network traffic, chạy nhanh hơn nhiều.
- Fat query khó đoán mutation nào được sinh và cần query động lúc runtime, chặn đường tối ưu query static; khai tường minh làm hệ dễ đoán và nhanh hơn.
- Rollout theo lối "innovate in place" học từ React: compatibility API cho dùng API mới trong app classic Relay, khi cả một phần app đã chuyển thì bật runtime Modern. Tab Marketplace của app Facebook chuyển dần trong lúc team vẫn làm feature; bật runtime xong, TTI trên Android cải thiện trung bình 900 ms.
- Cái giá: bỏ fat query (bài thừa nhận nó tiện trong một số trường hợp), nên developer phải tự khai field và cách cập nhật cache sau mỗi mutation. Trong lúc dùng compatibility API, app chưa có static query hay core nhỏ hơn, chỉ có API đơn giản hơn.

## Bài học cho SWE
- Khi mọi client gửi gần như cùng một query lớn qua connection chậm thì lưu query sẵn ở server lúc build và chỉ gửi ID cùng variable (vì cách đó bỏ được overhead dựng và upload query, giảm mạnh network traffic).
- Khi một API "thông minh" tự suy ra việc cần làm mà developer thấy khó đoán thì đổi sang API tường minh (vì fat query khó đoán và cần query động, chặn tối ưu static).
- Khi đổi lớn một framework đang chạy trong nhiều app thì cho API mới chạy trong app cũ qua compatibility API, rồi bật runtime mới từng phần (vì theo Facebook, đổi từng bước thì không bỏ ai lại phía sau).

## Liên quan
- [[api-design-va-graphql]]
- [[kien-truc-frontend]] · [[batching-va-round-trip]]
- [[meta-2015-graphql]] · [[meta-2015-react-native]] · [[meta-2016-react-native-performance]] · [[meta-2020-facebook-com-tech-stack]]
