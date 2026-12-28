---
type: "source"
company: "Notion"
year: 2025
year_note: "Ngày đăng 2025-12-11 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.notion.com/blog/how-we-made-notion-available-offline"
tags: "Offline, SQLite, Reference counting, Push update, Local-first"
concepts: ["embedded-database-va-local-first", "collaborative-editing"]
fulltext: true
---
# Notion offline: phải nhớ vì sao một trang được giữ lại (Notion, 2025)

**[[notion]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.notion.com/blog/how-we-made-notion-available-offline)

> Theo Notion, 2025. Bài không nêu số liệu dùng thật.

## Bối cảnh
Notion đã dùng SQLite trên máy làm **cache**: thiếu gì thì hỏi server. Offline thì không hỏi được, nên một trang phải có đủ mọi record nó cần. Trang chưa đủ thì không cho mở.

## Vì sao một danh sách không đủ
Ý đầu tiên là một tập trang offline, bật thì thêm, tắt thì bỏ. Nó sai khi một trang có hai lý do: người dùng bật tay, và hệ tự tải vì vừa mở. Tắt lý do thứ nhất thì trang mất luôn. Thêm nữa, bật offline cho một database sẽ kéo theo tối đa 50 trang bên trong.

## Thay đổi chính
Hai bảng trên máy:
- một bảng cho các trang đang offline;
- một bảng cho **từng lý do**: gốc nào kéo theo, qua trang cha nào, loại gì.

Trang chỉ bị bỏ khi lý do cuối cùng biến mất.

## Giữ cho mới
Hỏi server định kỳ không scale, nên:
1. Server gửi tin lên channel của trang khi trang đổi.
2. Client đang theo dõi channel tải phần mới.
3. Client vừa online lại so thời điểm tải cuối với server, chỉ tải trang đã cũ.
4. Sau mỗi lần tải, client đối chiếu bảng lý do với cấu trúc mới và thêm bớt dòng.

## Vì sao
Cấu trúc đổi liên tục; có lý do ghi rõ thì chỉ sửa vài dòng thay vì dựng lại cả cây.

## Cái giá
Database lớn chỉ có 50 trang đầu của view là đọc được khi offline.

## Bài học cho SWE
- Khi một thứ được giữ vì nhiều nguyên nhân thì lưu từng nguyên nhân (vì một cờ bật/tắt không biết còn ai cần nó).
- Khi biến cache thành kho offline thì đặt lại cam kết trước (vì cache được phép thiếu, kho offline thì không).

## Liên quan
- [[embedded-database-va-local-first]] · [[collaborative-editing]]
- [[notion-2026-crdt-soan-thao]] (phần giải xung đột) · [[notion-2024-wasm-sqlite]]
