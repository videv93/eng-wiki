---
type: "source"
company: "LinkedIn"
year: 2013
year_note: "Ngày đăng 2013-02-19 (ghi trong bài). Bài ngoài sheet, lấy ở đợt 55."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://engineering.linkedin.com/architecture/restli-restful-service-architecture-scale"
tags: "Rest.li, REST+JSON, IDL, R2, Netty, D2, ZooKeeper, Client-side load balancing, Batch operations, API evolution"
concepts: ["nen-tang-noi-bo-cho-service", "monolith-va-microservices"]
fulltext: true
---
# Rest.li: RESTful Service Architecture at Scale

**[[linkedin]] · 2013 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.linkedin.com/architecture/restli-restful-service-architecture-scale)

## Bối cảnh
- LinkedIn cần một cách chuẩn để mô tả resource trong kiến trúc SOA cho client viết bằng nhiều ngôn ngữ, chịu được vài nghìn QPS mỗi instance, bất đồng bộ, và cho phép interface tiến hoá lâu dài.

## Thay đổi chính
- **Rest.li:** framework Java REST+JSON, thiết kế theo entity với động từ kiểu HTTP, **batch operation** chuẩn, client và server type-safe, IDL mô tả resource, kiểm tra tương thích khi API đổi.
- **R2:** lớp transport REST bất đồng bộ, hiện thực HTTP bằng Netty.
- **D2 (Dynamic Discovery):** ZooKeeper làm registry service và host; client tự lấy thông tin mới nhất và **load balancing ở phía client**, tránh server quá tải.
- Đã dùng hơn một năm (2013); mọi service mới viết bằng Rest.li và LinkedIn chủ động chuyển **toàn bộ** service cũ, gồm following, recommendation và network update stream trên homepage.

## Bài học cho SWE
- Chuẩn hoá giao thức giữa service (verb, batch, IDL, kiểm tương thích) là điều kiện để có hàng trăm service; discovery + load balancing phía client bỏ được load balancer phần cứng ở giữa.

## Liên quan
- [[linkedin-2015-restli-2x-nang-cap-giao-thuc]] · [[linkedin-2015-brief-history-scaling]] · [[linkedin-2017-project-waterbear]] (degrader của D2) · [[linkedin-2020-dark-canaries]]
- [[nen-tang-noi-bo-cho-service]] · [[monolith-va-microservices]]
