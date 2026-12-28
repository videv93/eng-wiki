---
type: concept
name: Collaborative editing
sources: [figma-2019-multiplayer, canva-2021-rsocket-gateway, figma-2022-multiplayer-journal, canva-2024-con-tro-chuot-realtime, notion-2025-offline-mode, notion-2026-crdt-soan-thao]
---
# Collaborative editing

## Bài toán
Nhiều người sửa cùng một tài liệu, ai cũng muốn thấy thay đổi của mình ngay. Vậy client phải áp thay đổi trước khi server đồng ý, và hệ phải làm cho mọi bản cuối cùng giống nhau mà không làm mất việc của ai. Offline kéo dài thời gian lệch từ mili giây tới nhiều ngày.

## Diễn tiến theo thời gian
- **2019 · Figma:** bỏ OT, mượn ý của CRDT nhưng để server định thứ tự; giá trị tới sau thắng ở mức từng property. [[figma-2019-multiplayer]]
- **2021 · Canva:** một WebSocket gateway cho mọi tính năng realtime, mỗi channel có backpressure riêng. [[canva-2021-rsocket-gateway]]
- **2022 · Figma:** journal ghi thay đổi khoảng 0,5 giây một lần, thay cho mất tới 60 giây khi server sập. [[figma-2022-multiplayer-journal]]
- **2020→2024 · Canva:** con trỏ chuột đi qua Redis PubSub, rồi chuyển sang nối thẳng bằng WebRTC. [[canva-2024-con-tro-chuot-realtime]]
- **2025 · Notion:** chế độ offline buộc phải có luật giải xung đột tốt hơn "người sau thắng". [[notion-2025-offline-mode]]
- **2025→2026 · Notion:** CRDT cho văn bản, kể cả khi một block đang sửa bị tách làm hai. [[notion-2026-crdt-soan-thao]]

## Các lựa chọn và đánh đổi
| Luật giải xung đột | Hợp khi | Cái giá | Nguồn |
|---|---|---|---|
| Người sau thắng, theo property | Có server trung tâm; đơn vị sửa nhỏ | Hai người gõ một đoạn chữ thì mất một bản | [[figma-2019-multiplayer]] |
| CRDT dạng chuỗi | Văn bản, offline lâu | Tombstone; giữ chữ nhưng không chắc giữ ý | [[notion-2026-crdt-soan-thao]] |
| OT | Văn bản dài, ít tốn bộ nhớ | Nhiều tổ hợp trạng thái, khó làm đúng (theo Figma) | [[figma-2019-multiplayer]] |

| Đường truyền | Hợp cho | Cái giá | Nguồn |
|---|---|---|---|
| WebSocket qua server | Thay đổi tài liệu, cần kiểm và lưu | Connection dài, deploy và cân tải khó | [[canva-2021-rsocket-gateway]] |
| WebRTC nối thẳng | Con trỏ, tin mất được | Khoảng một nửa vẫn qua server trung chuyển | [[canva-2024-con-tro-chuot-realtime]] |

## Quy tắc rút ra
1. **Chọn đơn vị xung đột nhỏ trước khi chọn thuật toán.** Property nhỏ thì luật đơn giản vẫn đủ. [[figma-2019-multiplayer]]
2. **Danh tính của dữ liệu tách khỏi vị trí của nó.** Dời hay tách không được làm mất thay đổi đang tới. [[figma-2019-multiplayer]] [[notion-2026-crdt-soan-thao]]
3. **Tin tài liệu phải bền, tin hiện diện thì không.** Đừng trả cùng một giá cho cả hai. [[canva-2024-con-tro-chuot-realtime]]
4. **State trong RAM cần journal.** [[figma-2022-multiplayer-journal]]

## Câu hỏi mở
- Chưa có nguồn chạy OT ở production kể từ phía của họ; nhận định về OT ở đây là của Figma.
- Chưa có nguồn nêu chi phí lưu tombstone sau nhiều năm.
- Quyền truy cập đổi giữa lúc đang sửa offline: chưa nguồn nào bàn.
- Liên hệ: [[realtime-va-fan-out]], [[embedded-database-va-local-first]], [[load-shedding-va-backpressure]].
