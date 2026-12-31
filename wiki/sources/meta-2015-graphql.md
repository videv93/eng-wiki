---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-09-14 (trong URL); GraphQL được dựng từ 2012. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/09/14/core-infra/graphql-a-data-query-language/"
tags: "GraphQL, REST, FQL, News Feed, Mobile, Schema, Introspection, Versionless API, Relay, GraphiQL"
concepts: ["kien-truc-frontend", "batching-va-round-trip", "api-design-va-graphql"]
fulltext: true
---
# GraphQL: A data query language (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/09/14/core-infra/graphql-a-data-query-language/)

> Theo Facebook, 2015: bài kể lý do có GraphQL (2012) nhân dịp công bố spec. Bối cảnh rời HTML5 sang native: [[meta-2012-rebuilding-ios-app]]. Về sau ở công ty khác: [[netflix-2020-graphql-federation]].

## Bối cảnh
- 2012 Facebook viết lại app mobile từ vỏ bọc mobile web sang native, và lần đầu cần News Feed dạng API dữ liệu (trước đó chỉ có HTML). REST resource và FQL (API kiểu SQL) đều lệch với cách app nghĩ về dữ liệu (đồ thị object, model như NSObject/JSON), lại phải viết nhiều code chuẩn bị dữ liệu trên server và parse trên client.

## Thay đổi chính
- **GraphQL:** client gửi query dạng chuỗi, server trả JSON có hình đúng như query. Các tính chất bài nêu:
  - phân cấp, đi theo quan hệ giữa object trong một query, nơi REST cần nhiều round-trip;
  - strongly typed, báo lỗi trước khi chạy; introspection cho codegen, Relay và IDE GraphiQL;
  - là protocol, không phải storage: mỗi field là một hàm bất kỳ, dùng lại ranking và database sẵn có của News Feed;
  - không version: thêm field mới không ảnh hưởng client cũ, field cũ deprecate nhưng vẫn chạy.
- Quy mô 2015: hàng trăm tỉ API call mỗi ngày, hàng triệu request/giây, gần 1.000 version app đã phát hành; ba năm app vẫn dùng cùng một version API. 2015 công bố spec draft và GraphQL.js.

## Vì sao
- Data shape do query của client quyết định nên server đơn giản và tổng quát hơn, và tiến hoá được bằng cách thêm/deprecate field thay vì tăng số version. Đi theo quan hệ trong một query tránh nhiều round-trip, vốn tốn trên mobile network.
- Bài không nêu cái giá phía server (chi phí resolver, kiểm soát query đắt).

## Bài học cho SWE
- Khi một API phải phục vụ rất nhiều version client cùng lúc thì cho client khai báo field nó cần và chỉ thêm/deprecate field (vì đó là cách Facebook giữ ba năm app trên một version API).

## Liên quan
- [[api-design-va-graphql]]
- [[kien-truc-frontend]] · [[batching-va-round-trip]]
- [[meta-2012-rebuilding-ios-app]] · [[meta-2015-react-native-android]] · [[netflix-2020-graphql-federation]]
