---
type: "source"
company: "Shopify"
year: 2017
year_note: "Ngày đăng 2017-08-29 (datePublished)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://shopify.engineering/integrating-with-amazon-how-we-bridged-two-different-commerce-domain-models"
tags: "Domain model, Integration, Message ordering, REST, RPC"
concepts: ["mo-hinh-hoa-du-lieu", "event-driven-va-message-queue", "webhook-va-event-delivery"]
fulltext: true
---
# Integrating with Amazon: nối hai domain model khác nhau (Shopify, 2017)

**[[shopify]] · 2017 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/integrating-with-amazon-how-we-bridged-two-different-commerce-domain-models)

> Theo Shopify, 2017.

## Bối cảnh
App kênh Amazon của Shopify đăng sản phẩm lên Amazon, sync order về Shopify và đẩy fulfillment, refund ngược lại. Để hoãn việc shard, team đặt constraint: **không lưu order**.

## Thay đổi chính
Constraint đó không giữ được, vì hai hệ khác nhau ở cả giao thức lẫn domain model:
- **Giao thức:** Shopify dùng REST, ghi synchronous, báo bằng webhook. Amazon MWS dùng RPC, ghi asynchronous, app phải poll để biết kết quả.
- **Thứ tự:** order chỉ được fulfill sau khi Amazon xử lý xong acknowledgement. App bên thứ ba trên Shopify có thể fulfill ngay khi thấy order, nên webhook đến trước acknowledgement và Amazon trả lỗi. App giờ **giữ fulfillment lại** cho tới khi acknowledgement xong.
- **Độ chi tiết:** Amazon đòi refund theo từng item kèm giá, phí ship, thuế; Shopify cho merchant nhập một con số tổng. App **lưu order gốc của Amazon** để điền phần thiếu.

## Vì sao
Cả hai lỗi đều cần nhớ thứ đã xảy ra trước đó: đã acknowledge chưa, order gốc gồm những gì. App không có state thì không trả lời được, nên team chấp nhận lưu order trong database bền.

## Cái giá
Dữ liệu của app tăng theo số order, đúng điều constraint ban đầu muốn tránh. Bài không nêu số order hay dung lượng.

## Bài học cho SWE
- Khi nối hai hệ có mức chi tiết khác nhau thì lưu bản gốc của bên chi tiết hơn (vì chiều ngược lại sẽ cần phần đã bị lược bỏ).
- Khi một bên ghi asynchronous thì giữ event phụ thuộc lại tới khi bước trước được xác nhận (vì bên kia không biết thứ tự này).

## Liên quan
- [[webhook-va-event-delivery]]
- [[mo-hinh-hoa-du-lieu]] · [[event-driven-va-message-queue]]
- [[mercari-2025-tich-hop-san-pham-b2c]] (cùng bài toán: đổi model ở ranh giới)
