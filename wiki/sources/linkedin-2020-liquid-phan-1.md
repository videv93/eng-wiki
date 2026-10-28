---
type: "source"
company: "LinkedIn"
year: 2020
year_note: "URL /blog/2020/; bài nói đội đã làm LIquid bốn năm (khoảng 2016→2020). Bài ngoài sheet, lấy ở đợt 55."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.linkedin.com/blog/2020/liquid-the-soul-of-a-new-graph-database-part-1"
tags: "Graph database, Second degree network, Economic graph, Triple store, Inverted index, Single writer, Wait-free, Graph log, Virtual time, Snapshot consistency"
concepts: ["chon-database-theo-workload", "realtime-va-fan-out"]
fulltext: true
---
# LIquid: The soul of a new graph database, Part 1

**[[linkedin]] · 2020 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.linkedin.com/blog/2020/liquid-the-soul-of-a-new-graph-database-part-1)

## Bối cảnh
- Theo LinkedIn, giá trị của đồ thị nằm chủ yếu ở **network cấp 2**: bạn của bạn, thường ít nhất 50.000 entity (người, trường, công ty). Network cấp 1 (vài trăm kết nối) để trong bảng hay KV là đủ; network cấp 3 quá lớn và khó hành động.
- Network cấp 2 **không materialize sẵn được**: quá lớn, và mỗi lần ghi phải khuếch đại khoảng 250 lần (một lần cho mỗi kết nối cấp 1). Tính lúc cần thì là join cực thưa, khoảng 250 lookup ngẫu nhiên vào B-tree cỡ terabyte.
- LinkedIn đã làm một loạt graph service ngày càng tổng quát: đầu tiên chỉ lưu `(source, dest, score)`, sau thêm loại cạnh (việc làm, học vấn) nhưng cạnh chỉ có 2 đầu số nguyên và 64 bit thuộc tính. LIquid (đội làm bốn năm tới 2020) là hệ tổng quát đầu tiên: một service tự động thay các query viết tay từng cộng thêm vài trăm ms vào thời gian tải trang.

## Thay đổi chính
- Đi từ đồ thị object trong bộ nhớ (cách ứng dụng MVC vẫn làm) và lý do OODB thất bại thập niên 1990: không có ngôn ngữ query khai báo, snapshot nhất quán quá đắt khi vượt một máy, schema theo kế thừa khó tiến hoá.
- **Cạnh tổng quát là bộ ba chuỗi** `(subject, predicate, object)`, ví dụ `("urn:author:1234", "wrote", "urn:book:4567")`; định danh bền là chuỗi do người dùng cấp, DB ánh xạ sang số nội bộ. Chỉ có một schema nên không có bài toán schema evolution.
- **Một writer, cấu trúc wait-free:** mọi cạnh được append vào một **graph log**; offset trong log đóng vai trò thời gian ảo. Mỗi đỉnh trong index là một mini-log các cạnh liên quan, kèm offset. Query chọn một offset rồi đọc lùi, bỏ cạnh mới hơn: nhất quán "tính đến offset X" mà không cần khoá hay compare-and-swap. Xoá là append tombstone.
- Theo bài, một writer không phải nút cổ chai vì dữ liệu do con người tạo ra thay đổi ở tốc độ con người.
- Kết quả trả về là một **subgraph** (tập cạnh); ứng dụng tự dựng thành cấu trúc mình cần.

## Bài học cho SWE
- Khi một truy vấn quan trọng (network cấp 2) không materialize được vì write amplification, phải làm cho việc tính lúc đọc đủ rẻ: index trong RAM, truy cập cạnh với chi phí như chase con trỏ.
- Log append-only + offset làm phiên bản là cách lấy snapshot nhất quán rẻ khi chỉ có một writer.

## Liên quan
- [[linkedin-2020-liquid-phan-2]] · [[linkedin-2023-liquid-ket-noi]] · [[linkedin-2015-brief-history-scaling]] (member graph là service đầu tiên tách khỏi Leo)
- [[chon-database-theo-workload]] · [[realtime-va-fan-out]]
