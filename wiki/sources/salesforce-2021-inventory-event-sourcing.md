---
type: "source"
company: "Salesforce"
year: 2021
year_note: "Ngày đăng 2021-12-16 (datePublished)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.salesforce.com/event-sourcing-for-an-inventory-availability-solution-3cc0daf5a742"
tags: "Inventory, Event sourcing, Optimistic concurrency, Snapshot, Multi-tenant"
concepts: ["order-inventory-va-reservation", "event-sourcing-va-cqrs", "multi-tenancy-va-co-lap-tenant"]
fulltext: true
---
# Inventory của Salesforce: event sourcing để không bán quá số lượng (Salesforce, 2021)

**[[salesforce]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.salesforce.com/event-sourcing-for-an-inventory-availability-solution-3cc0daf5a742)

> Theo Salesforce, 2021. Kho lưu trữ nền (ZOS) là hệ nội bộ, bài không mô tả bên trong.

## Bối cảnh
Commerce Cloud cần một hệ tồn kho multi-tenant dùng chung cho nhiều sản phẩm: hàng nghìn tenant, có tenant tới hàng tỉ bản ghi, hàng trăm reservation mỗi giây. Reservation không được trùng và không được bán quá số lượng; ngược lại, số tồn kho hiển thị được phép cũ tới **60 giây**.

## Thay đổi chính
Mỗi cặp SKU–địa điểm là một chuỗi event bất biến (nhập hàng, giữ chỗ), kèm snapshot đã gộp.

Giữ chỗ một món:
1. Service đọc sequence number mới nhất và báo lỗi nếu ID của event đã có.
2. Service đọc snapshot, áp các event chưa gộp để ra số có thể bán.
3. Service từ chối nếu không đủ hàng.
4. Service ghi event với sequence number cộng một. Unique constraint trên (địa điểm, SKU, sequence) khiến chỉ một request thắng.
5. Request thua làm lại từ đầu, có giới hạn số lần.

Tồn kho theo **nhóm địa điểm** là một view riêng, cập nhật bằng cách subscribe event log. Bản đầu cộng lúc đọc và quá chậm.

## Vì sao
- **Không lock dòng:** khi sắp hết hàng, nhiều request chờ cùng một dòng sẽ chậm hoặc timeout.
- **Không dùng bảng thường cộng CDC:** cần audit log, và event log đã là audit log. Cách này cũng tránh phải ghi database rồi gửi message trong hai bước không atomic.
- **Loại Kafka** vì không chặn được event trùng và khó đọc hết event của một SKU; **EventStore** vì ghi nhiều khó scale; **Cassandra** vì lightweight transaction chậm.

Version của service được đóng vào từng event, nên khi một bản release có bug, team lọc ra event bị ảnh hưởng và replay.

## Cái giá
Team mất thời gian học event sourcing và phải giữ hai thứ là log và snapshot. Trang web có thể báo còn hàng mà lúc đặt đã hết. Bài không nêu số đo latency hay tỉ lệ retry khi tranh chấp cao.

## Bài học cho SWE
- Khi thiết kế tồn kho thì tách yêu cầu nhất quán của hiển thị và của giữ chỗ (vì chỉ bước giữ chỗ cần đúng tuyệt đối).
- Khi lưu event lâu dài thì ghi kèm version của code đã tạo ra nó (vì sửa hậu quả của bug cần biết event nào bị ảnh hưởng).

## Liên quan
- [[order-inventory-va-reservation]] · [[event-sourcing-va-cqrs]] · [[multi-tenancy-va-co-lap-tenant]]
- [[grab-2020-fare-storage-event-sourcing]] (cùng cách kiểm version khi ghi)
