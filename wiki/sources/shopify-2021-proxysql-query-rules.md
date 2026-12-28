---
type: "source"
company: "Shopify"
year: 2021
year_note: "Ngày đăng 2021-04-20 (datePublished)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://shopify.engineering/dynamic-proxysql-query-rules"
tags: "ProxySQL, MySQL, Query rule, Dry run, Sidecar, Control plane"
concepts: ["connection-pooling-va-database-proxy", "xu-ly-su-co-va-on-call"]
fulltext: true
---
# Query rule động trên hàng nghìn ProxySQL của Shopify (Shopify, 2021)

**[[shopify]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/dynamic-proxysql-query-rules)

> Theo Shopify, 2021.

## Bối cảnh
Ứng dụng Shopify nối tới MySQL qua ProxySQL. Proxy đứng giữa nên sửa được query mà không cần deploy code: chuyển sang replica, viết lại, hoặc chặn theo regex. Lúc có incident đây là đường nhanh nhất, nhưng phải gõ SQL vào **hàng nghìn** instance.

## Thay đổi chính
Đường đi của một rule:
1. Kỹ sư nhập rule trên web app; app ghi vào key-value store toàn cục, là source of truth.
2. Sidecar cạnh mỗi ProxySQL poll store, so với danh sách đang giữ.
3. Sidecar sửa bảng rule của ProxySQL bằng SQL.

**Dry run:** Shopify sửa fork ProxySQL để một rule chỉ ghi log query khớp và việc nó định làm. Thấy đúng mới bật thật. Log được thưa dần theo cấp số nhân (lần 1, 2, 4, 8...), để regex quá rộng không làm proxy chậm vì ghi log.

## Vì sao
Rule sai rất nguy hiểm: chặn nhầm query gây downtime, viết lại sai gây hỏng dữ liệu. Thiết kế vì vậy tính trước từng kiểu hỏng:
- **Store sập:** sidecar chạy tiếp với danh sách đã cache, chỉ không nhận rule mới. Rule có **TTL** tuỳ chọn vẫn tự hết hạn.
- **Sidecar và ProxySQL lệch nhau:** xoá sạch rule ở cả hai rồi nạp lại từ store.
- **Rule không được phép vắng mặt:** đặt trong file cấu hình lúc khởi động, không đi qua công cụ này.

## Cái giá
Khi nạp lại, rule biến mất trong chốc lát: Shopify chọn mọi proxy giống nhau hơn là rule luôn có mặt. Họ cũng phải giữ một fork ProxySQL. Bài không nêu thời gian để một rule tới đủ các instance.

## Bài học cho SWE
- Khi có công cụ can thiệp nóng vào production thì làm dry run trước khi làm cho nó nhanh (vì công cụ nhanh cũng phát tán lỗi nhanh).
- Khi rule tạm được thêm trong incident thì gắn TTL (vì không ai nhớ dọn sau khi incident qua).

## Liên quan
- [[connection-pooling-va-database-proxy]] · [[xu-ly-su-co-va-on-call]]
- [[shopify-2026-redis-sang-mysql]] (dùng ProxySQL để đo ai giữ connection)
