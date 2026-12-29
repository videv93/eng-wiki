---
type: "source"
company: "Notion"
year: 2026
year_note: "Ngày đăng 2026-09-18 (trên trang); hệ lên production tháng 7/2025."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.notion.com/blog/how-notion-handles-concurrent-editing-with-crdts"
tags: "CRDT, RGA, Peritext, Tombstone, Text slice"
concepts: ["collaborative-editing"]
fulltext: true
---
# Notion chuyển sang CRDT, và chỗ khó là tách một block làm hai (Notion, 2026)

**[[notion]] · 2026 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://www.notion.com/blog/how-notion-handles-concurrent-editing-with-crdts)

> Theo Notion, 2026.

## Bối cảnh
Tới 2025, hai người sửa cùng một block trong Notion thì **người ghi sau thắng**, người kia mất chữ. Chuyện đó ít lộ ra vì mỗi đoạn văn là một block riêng. Chế độ offline sẽ làm nó xảy ra thường xuyên.

## Cách biểu diễn chữ
Notion dùng một CRDT dạng cây tên RGA:
- Mỗi đoạn chữ gõ liền có một ID cố định; chèn là "đặt sau ID này".
- Xoá chỉ để lại tombstone, vì người đang offline có thể còn nhắc tới ID đó.
- Hai người chèn cùng chỗ thì xếp theo Lamport clock, rồi theo session.

Chữ đậm và link là thao tác gắn vào hai đầu một khoảng. Gõ tiếp sau chữ đậm thì vẫn đậm; gõ tiếp sau link thì không thuộc link.

## Khi block bị tách
Một người nhấn Enter giữa đoạn, người kia vẫn đang gõ ở cuối đoạn cũ. Phần đó giờ nằm ở **block khác**, nên gửi thao tác kèm ID block là sai địa chỉ.
1. Chữ thuộc về một nguồn gốc cố định, tách với block đang chứa nó.
2. Server giữ bảng ánh xạ từ nguồn gốc ra các block đang có mảnh của nó.
3. Mỗi lần tách, hai mảnh được thêm nhãn L hoặc R.
4. Thao tác mang theo nhãn, server tìm block có nhãn **bắt đầu bằng** nhãn đó.

## Vì sao cần nhãn
Không có nhãn, một đoạn bị tách 99 lần buộc server nạp 100 block để chèn một ký tự. Khớp theo tiền tố thì vẫn đúng khi mảnh đích vừa bị tách thêm.

## Kết quả
Chạy production từ tháng 7/2025, xử lý hàng triệu thao tác mỗi phút.

## Cái giá
CRDT giữ được mọi chữ, không giữ được ý: hai câu sửa khác nhau có thể ghép thành câu không ai định viết. Bài không nêu dung lượng của tombstone hay cách chuyển dữ liệu cũ.

## Bài học cho SWE
- Khi dữ liệu có thể đổi chỗ trong lúc người khác đang sửa thì gắn thao tác vào danh tính của dữ liệu (vì vị trí chứa nó đã khác lúc thao tác tới nơi).
- Khi sắp cho sửa offline thì xem lại luật giải xung đột (vì "người sau thắng" chấp nhận được lúc online có thể xoá cả buổi làm việc).

## Liên quan
- [[collaborative-editing]]
- [[figma-2019-multiplayer]] (giữ "người sau thắng" vì không phải trình soạn văn bản) · [[notion-2021-data-model-block]]
