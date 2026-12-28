---
type: "source"
company: "Airbnb"
year: 2026
year_note: "Ngày đăng 2026-05-19 (article:published_time)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://airbnb.tech/infrastructure/scaling-airbnbs-identity-graph-with-a-unified-knowledge-graph-infrastructure/"
tags: "Graph database, JanusGraph, DynamoDB, Gremlin, Shadow traffic, Tail latency"
concepts: ["mo-hinh-hoa-du-lieu", "chon-database-theo-workload", "migration-khong-downtime"]
fulltext: true
---
# Identity graph của Airbnb: từ bảng quan hệ tới graph platform nội bộ (Airbnb, 2026)

**[[airbnb]] · 2026 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://airbnb.tech/infrastructure/scaling-airbnbs-identity-graph-with-a-unified-knowledge-graph-infrastructure/)

> Theo Airbnb, 2026.

## Bối cảnh
Identity graph nối các user với nhau để Trust & Safety tìm tài khoản liên quan. Năm 2026 đồ thị có 7 tỉ node, 11 tỉ edge, thêm khoảng 5 triệu edge mỗi ngày; phần lớn query đi 4–8 hop.

## Thay đổi chính
Ba thế hệ lưu trữ:
1. Database quan hệ cho entity, cộng key-value store giữ danh sách edge dạng JSON. Đồ thị càng dày thì càng khó scale và càng đắt.
2. Năm 2021: graph database SaaS bên thứ ba. Scale ngang tốt hơn, nhưng tail latency dài, phải reboot thủ công định kỳ, khó tune và khó phân quyền chi tiết.
3. Từ 2024: platform nội bộ dùng **JanusGraph trên DynamoDB**, OpenSearch làm index, mỗi tenant một namespace.

- **Tách graph logic khỏi storage:** JanusGraph cho thay storage backend, nên Airbnb giữ quyền sửa query engine mà không phải tự vận hành kho phân tán.
- **Sửa engine:** transaction dùng conditional write của DynamoDB thay cho lock mặc định, đọc song song cho query fan-out lớn, thêm tracing.
- **Viết lại query phía client:** bỏ bước `Path`, vì JanusGraph không batch được bước này; thay bằng điều kiện loại vòng lặp.

## Vì sao
Mật độ đồ thị không đều: gặp node fan-out lớn thì lượng dữ liệu đọc tăng vọt, nên P95/P99 xấu đi nhanh hơn P50, và query chậm chiếm tài nguyên của cả hệ. Cả hai engine đều nói Gremlin nên so được bằng shadow traffic, nhưng cùng một query lại có hiệu năng rất khác, vì mỗi engine tối ưu một kiểu.

Kết quả: nhanh hơn ở mọi dạng query, không còn phải reboot, và load test đạt write QPS gấp 10 lần hệ cũ.

## Cái giá
Các tối ưu nằm trong một fork nội bộ của JanusGraph. Bài không nêu công sức bảo trì fork, latency tuyệt đối hay chi phí.

## Bài học cho SWE
- Khi quan hệ được đọc theo nhiều hop thì đừng lưu edge thành blob trong key-value store (vì chi phí tăng theo mật độ đồ thị).
- Khi đổi engine mà giữ ngôn ngữ query thì vẫn phải đo và viết lại từng query (vì cùng cú pháp không có nghĩa là cùng plan).

## Liên quan
- [[mo-hinh-hoa-du-lieu]] · [[chon-database-theo-workload]] · [[migration-khong-downtime]]
- [[paypal-2021-graph-database-chong-gian-lan]] (cũng Gremlin trên một kho key-value)
