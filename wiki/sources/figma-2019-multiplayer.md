---
type: "source"
company: "Figma"
year: 2019
year_note: "Ngày đăng 2019-10-16 (trên trang); hệ được làm từ khoảng bốn năm trước đó."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.figma.com/blog/how-figmas-multiplayer-technology-works/"
tags: "Multiplayer, CRDT, Last-writer-wins, Fractional indexing, WebSocket"
concepts: ["collaborative-editing", "realtime-va-fan-out"]
fulltext: true
---
# Multiplayer của Figma: mượn ý của CRDT, bỏ phần không cần (Figma, 2019)

**[[figma]] · 2019 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://www.figma.com/blog/how-figmas-multiplayer-technology-works/)

> Theo Figma, 2019.

## Bối cảnh
Figma muốn nhiều người sửa một file cùng lúc. **OT**, cách của Google Docs, mạnh cho văn bản dài nhưng sinh ra quá nhiều tổ hợp trạng thái. Figma không phải trình soạn văn bản, nên họ tìm thứ đơn giản hơn và dựng một prototype ba client ảo để thử trước.

## Mô hình
File là một cây object; mỗi object là một tập property. Mỗi file do **một process trên server** quyết định thứ tự.
- Hai người sửa hai property khác nhau thì không xung đột.
- Sửa cùng một property thì giá trị tới server sau thắng.

CRDT thật dành cho hệ không có trung tâm và phải trả thêm bộ nhớ. Figma có server, nên bỏ được timestamp và các phần đó.

## Ba chỗ khó
- **Nhấp nháy:** client áp thay đổi của mình ngay. Nếu nhận thêm giá trị cũ từ server thì màn hình giật, nên client bỏ qua cập nhật trùng với thay đổi chưa được xác nhận.
- **Chuyển object sang cha khác:** lưu liên kết tới cha trên chính object con. Xoá rồi tạo lại sẽ mất thay đổi người khác đang làm.
- **Vòng lặp:** hai người cùng lúc đặt A vào B và B vào A. Server từ chối thay đổi tạo vòng; trong lúc chờ, client tạm giấu cả hai.

Thứ tự giữa các con là một phân số, nên chèn vào giữa chỉ cần lấy trung bình.

## Offline
Khi nối lại, client tải file mới rồi áp lại các sửa đổi offline lên trên.

## Cái giá
- Hai người gõ vào cùng một đoạn chữ thì chỉ giữ một bản.
- Object có thể biến mất trong chốc lát ở ca vòng lặp.
- Dữ liệu của object đã xoá nằm trong undo của người xoá, không ở server.

## Bài học cho SWE
- Khi đã có server làm trung tâm thì để nó định thứ tự (vì phần lớn độ phức tạp của CRDT là để không cần trung tâm).
- Khi chọn cách giải xung đột thì chọn đơn vị xung đột trước (vì property nhỏ thì "người sau thắng" hiếm khi làm ai mất việc).

## Liên quan
- [[collaborative-editing]] · [[realtime-va-fan-out]]
- [[figma-2022-multiplayer-journal]] (thêm độ bền cho chính hệ này) · [[notion-2026-crdt-soan-thao]] (chọn CRDT thật cho văn bản)
