---
type: "source"
company: "Shopify"
year: 2022
year_note: "Ngày đăng 2022-04-20 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://shopify.engineering/mobius-shopify-unified-edge"
tags: "Edge, NGINX, Lua, Kubernetes, TLS"
concepts: ["cdn-va-edge", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Sáu đường vào gộp còn một (Shopify, 2022)

**[[shopify]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/mobius-shopify-unified-edge)

> Theo Shopify, 2022.

## Bối cảnh
Traffic vào Shopify theo hơn sáu đường: monolith, ứng dụng có edge, ứng dụng không có edge, phần chứa PII phải ở đúng vùng, API cần mTLS. Mỗi tính năng edge phải làm lại từng ấy lần, hoặc chọn đường nào được hưởng. Khi lỗi thì khó lần ra request đã đi lối nào.

## Thay đổi chính
Hai lớp được thiết kế cùng lúc và chia việc rõ:

| | Möbius (edge, chạy trên vendor) | Shopify Front End (routing) |
|---|---|---|
| Lo việc | Kết thúc TCP, TLS gần user; chặn DDoS | Đưa request tới đúng cluster |
| Gửi đi đâu | Routing cluster có latency thấp nhất | Cluster đang chạy ứng dụng đó |
| Làm bằng | API của vendor | NGINX và Lua, nhiều region |

**Khai một lần, cấu hình hai nơi:**
1. Controller trong từng Kubernetes cluster báo domain của ứng dụng về một API trung tâm.
2. API dùng dữ liệu đó để cấu hình routing.
3. Cũng API đó gọi vendor: xác minh domain, lấy chứng chỉ, trỏ về lớp routing.

Trước đây chủ ứng dụng phải làm bước 3 bằng tay.

**Load balancing nằm ở lớp routing, không nằm ở DNS.** Nhờ vậy dời traffic gần như tức thì, không chờ TTL và không để client tự quyết.

## Chuyển sang
Mọi thứ tự động, trừ bước cuối là đổi DNS. Shopify cố ý để chủ ứng dụng tự làm bước này để họ chịu trách nhiệm, và cho họ xem log cùng trạng thái domain trước và sau khi chuyển.

## Cái giá
Ứng dụng mà chính Möbius hoặc lớp routing cần để chạy thì **không được** đi qua chúng, nếu không hai bên chờ nhau và không bên nào lên được. Bài không nêu số liệu về latency hay chi phí.

## Bài học cho SWE
- Khi có nhiều đường vào thì gộp trước rồi mới thêm tính năng (vì mỗi đường nhân đôi công làm và công debug).
- Khi dựng một lớp mà mọi thứ đi qua thì liệt kê những gì lớp đó phụ thuộc, và cho chúng đi đường khác (vì vòng phụ thuộc chỉ lộ ra lúc có incident).

## Liên quan
- [[cdn-va-edge]]
- [[nen-tang-noi-bo-cho-service]]
- [[spotify-2020-cdn-services]] · [[shopify-2017-checkout-throttle-phan-1]] (cũng NGINX và Lua)
