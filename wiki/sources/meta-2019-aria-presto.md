---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-06-10 (trong URL); bài tả prototype, chưa lên production. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2019/06/10/data-infrastructure/aria-presto/"
tags: "Aria, Presto, PrestoDB, Table scan, ORC, Hive connector, Subfield pruning, Adaptive filter ordering, Row skipping, Stream reader, Record reader"
concepts: ["query-planner-va-hieu-nang-truy-van", "olap-va-query-engine"]
fulltext: true
---
# Aria Presto: Making table scan more efficient (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2019/06/10/data-infrastructure/aria-presto/)

> Số liệu là "theo Facebook", năm 2019, từ một prototype.

## Bối cảnh
- Aria nhắm giảm CPU time 2–3 lần cho query Hive trên table ORC. Gần 60% CPU time của Presto toàn cầu nằm ở table scan, nên scan được làm trước.
- Ba chỗ lãng phí: map hàng nghìn key (thường do ML) bị giải mã hết dù query đọc vài key; filter chạy theo thứ tự viết trong SQL; filter khớp ít dòng mà các cột sau vẫn bị đọc hết rồi bỏ.

## Thay đổi chính
Filter dời từ engine xuống Hive connector; một rule của optimizer gom subfield query dùng để connector chỉ giải mã phần đó (`counts["red"]` chỉ ra map một key).
1. **Record reader** chọn thứ tự cột: filter hiệu quả nhất trước, cột không filter sau cùng.
2. **Stream reader** của mỗi cột nhận mảng số dòng, đọc giá trị từ ORC, áp filter đơn trên cột đó, trả mảng số dòng còn sống.
3. **Stream reader kế tiếp** chỉ đọc các dòng trong mảng đó, nhảy qua phần còn lại ngay khi giải mã.
4. **Record reader** đánh giá filter nhiều cột, đổi thứ tự theo hiệu quả đo được, rồi dùng mảng cuối để lấy dữ liệu; cột chỉ dùng để filter không được giữ.

## Vì sao
- Filter mạnh chạy trước thì cột sau đọc ít dòng hơn, và skip trong reader rẻ hơn đọc rồi vứt từng giá trị.
- Kết quả: prototype cho khoảng 20% CPU cho cả query trên một mẫu nhỏ workload production.
- Bài không nêu cái giá của việc dời filter vào connector.

## Bài học cho SWE
- Khi phần lớn CPU nằm ở scan, đẩy filter và projection xuống reader và để thứ tự filter tự thích nghi, vì việc rẻ nhất là không giải mã dữ liệu sẽ bị bỏ.

## Liên quan
- [[query-planner-va-hieu-nang-truy-van]]
- [[olap-va-query-engine]]
- [[meta-2013-presto]] · [[meta-2018-hyperloglog-presto]]
