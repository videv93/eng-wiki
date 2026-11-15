---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-10-24 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2013/10/24/core-infra/under-the-hood-building-posts-search/"
tags: "Graph Search, Unicorn, Posts index, HBase, MapReduce, Wormhole, Flash, Inverted index, Query rewriting"
concepts: ["ha-tang-tim-kiem", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Under the Hood: Building posts search (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2013/10/24/core-infra/under-the-hood-building-posts-search/)

> Số liệu là theo Facebook, 2013. Phần còn thiếu khi Graph Search beta ra mắt: [[meta-2013-graph-search-beta]].

## Bối cảnh
- Mỗi ngày thêm 1 tỉ post; index post có hơn 1.000 tỉ post, hàng trăm TB.
- Wall post, ảnh, check-in lưu thời gian, địa điểm, tag theo schema khác nhau (70 loại dữ liệu cần index), nằm trong MySQL production.

## Thay đổi chính
1. **Thu dữ liệu** từ MySQL, theo dõi tải database, **bỏ qua cache**.
2. **Build index:** lưu vào HBase, chạy MapReduce Hadoop song song thành index cho Unicorn, tách document data (dùng cho ranking) khỏi inverted index.
3. **Cập nhật:** subscribe thay đổi MySQL qua Wormhole, cập nhật post bằng cùng logic thu dữ liệu nhưng **đi qua cache**.
4. **Serving:** phần lớn index trên flash, cấu trúc truy cập nhiều nhất giữ trong RAM.
5. **Ranking:** query rewriting thêm mệnh đề tuỳ chọn, rồi model chấm hơn trăm feature.

## Vì sao
- Trước đó mọi index search của Facebook nằm hết trong RAM; giữ hơn 700 TB trong RAM cần trải index trên nhiều rack, và chi phí phối hợp giữa các máy khiến team Unicorn chuyển sang flash.
- Dùng chung logic để tránh lặp code. Bulk đọc dữ liệu cũ hầu như không có trong cache; cập nhật đọc dữ liệu vừa được truy cập.

## Bài học cho SWE
- Khi backfill dữ liệu cũ từ database production, đọc vòng qua cache, còn cập nhật realtime thì đi qua cache, vì dữ liệu cũ chỉ gây miss.
- Khi index quá lớn cho RAM, đưa phần lớn sang flash và giữ cấu trúc nóng nhất trong RAM, vì trải index trên nhiều rack tốn chi phí phối hợp.

## Liên quan
- [[ha-tang-tim-kiem]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2013-graph-search]] · [[meta-2013-graph-search-ranking]] · [[meta-2013-wormhole-pubsub]]
