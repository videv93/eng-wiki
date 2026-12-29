---
type: "source"
company: "Notion"
year: 2021
year_note: "Ngày đăng 2021-05-18 (datePublished trên trang)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.notion.com/blog/data-model-behind-notion"
tags: "Data model, Block, Tree, Permission, Local cache, WebSocket"
concepts: ["mo-hinh-hoa-du-lieu", "realtime-va-fan-out", "embedded-database-va-local-first"]
fulltext: true
---
# The data model behind Notion's flexibility (Notion, 2021)

**[[notion]] · 2021 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://www.notion.com/blog/data-model-behind-notion)

> Theo Notion, 2021. Bài mô tả data model và đường đi của một block, không phải một lần migrate.

## Bối cảnh
Notion muốn người dùng di chuyển, lồng và đổi dạng thông tin ở mức nhỏ hơn "trang". Vì vậy đơn vị lưu trữ là **block**: đoạn văn, to-do, hàng trong database, cả trang đều là block.

## Thay đổi chính
- **Một record cho mọi loại nội dung:** ID (UUID v4), `properties`, `type`, `content` (mảng ID các con, có thứ tự) và `parent`.
- **Tách `properties` khỏi `type`:** đổi loại block chỉ đổi `type`. To-do đã đánh dấu chuyển thành heading rồi chuyển lại vẫn còn dấu, vì property không dùng tới thì bị bỏ qua chứ không bị xoá.
- **Hai con trỏ ngược chiều:** `content` trỏ xuống để render, `parent` trỏ lên để tính quyền.
- **Thụt lề là cấu trúc:** indent chuyển block vào `content` của block đứng trước.

Write path khi tạo một block:
1. Client sinh ID, gom thao tác tạo block và sửa `content` của cha vào một transaction, áp ngay lên state cục bộ.
2. TransactionQueue giữ transaction trong IndexedDB hoặc SQLite tới khi server nhận hoặc từ chối.
3. API `saveTransactions` nạp dữ liệu "before", dựng "after", kiểm quyền và tính nhất quán, rồi commit cả nhóm.
4. MessageStore báo version mới qua WebSocket; client khác thấy lệch version thì gọi `syncRecordValues` để lấy bản mới.

## Vì sao
Không dùng `content` cho quyền vì hai lý do. Ban đầu một block được phép nằm trong nhiều mảng `content`, nên không rõ nó kế thừa quyền từ đâu. Và tìm tổ tiên bằng cách quét mọi mảng `content` thì chậm, nhất là ở client.

## Cái giá
Hai chiều con trỏ phải khớp nhau, và lúc viết bài vẫn còn vài trường hợp lệch đang dọn. Đọc một trang (`loadPageChunk`) phải đi đệ quy xuống cây, xấu nhất là nhiều lượt vào database dù có nhiều cache layer. Bài không nêu số liệu về scale hay latency.

## Bài học cho SWE
- Khi người dùng được đổi loại của một object thì lưu thuộc tính độc lập với loại (vì đổi qua đổi lại không làm mất dữ liệu).
- Khi cùng một cây phục vụ hai câu hỏi ngược chiều (render, quyền) thì lưu cả hai chiều con trỏ, và coi việc giữ chúng khớp nhau là một phần của write path.

## Liên quan
- [[embedded-database-va-local-first]]
- [[mo-hinh-hoa-du-lieu]] · [[realtime-va-fan-out]]
- [[notion-2021-shard-postgres]] (kho chứa các block này)
