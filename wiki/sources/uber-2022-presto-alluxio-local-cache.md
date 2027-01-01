---
type: "source"
company: "Uber"
year: 2022
year_note: "Ngày 26/10/2022 ghi trên trang."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/speed-up-presto-with-alluxio-local-cache/"
tags: "Presto, Alluxio, Hudi, Consistent hashing, NVMe"
concepts: ["olap-va-query-engine", "cache-va-invalidation"]
fulltext: true
---
# Cache trên đĩa của worker Presto: chọn bảng nào đáng cache (Uber, 2022)

**[[uber]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.uber.com/us/en/blog/speed-up-presto-with-alluxio-local-cache/)

> Số liệu là theo Uber, 2022; một tác giả thuộc Alluxio.

## Bối cảnh
Presto ở Uber có 9.000 người dùng mỗi ngày, 500.000 query và khoảng 50 PB dữ liệu đọc mỗi ngày, trên 20 cluster với 7.000 node. Dữ liệu nằm ở HDFS, nên query nào cũng phải đọc qua network.

Họ gắn Alluxio vào ngay trong worker như một thư viện và dùng đĩa NVMe của máy làm cache. Lúc viết, cách này chạy trên ba cluster, mỗi cluster hơn 200 node.

## Ba chỗ vướng
**Dữ liệu đổi mà cache không biết.** Bảng Hudi bị sửa liên tục, trong khi cache key chỉ là đường dẫn file. Uber thêm **giờ sửa cuối** vào key: file đổi thì key đổi. Bản cũ vẫn chiếm chỗ cho tới khi bị đẩy ra. Giữa lúc xem giờ sửa và lúc đọc vẫn có một khe nhỏ, nhưng khe này có từ trước khi dùng cache.

**Thêm bớt node làm hỏng cả cache.** Presto chọn worker bằng phép chia lấy dư, nên mất một node là gần như mọi key đổi chỗ. Họ chuyển sang consistent hashing theo ID node, kèm replica.

**Đĩa quá nhỏ.** Mỗi node chỉ có 500 GB, cho 50 PB đọc mỗi ngày. Cache tất cả thì cache chỉ lo đẩy dữ liệu ra. Uber viết một bộ lọc ghi rõ **bảng nào** và **bao nhiêu partition** được cache, ưu tiên bảng hay đọc và ít đổi. Hit rate từ khoảng **65% lên hơn 90%**.

## Metadata theo từng file
Ban đầu thông tin về cache chỉ nằm trong RAM, restart là mất. Họ thêm một file metadata trên đĩa, giữ giờ sửa cuối và phạm vi của file (database, schema, bảng, partition). Nhờ đó cache sống qua restart và đặt được quota cho từng bảng.

## Cái giá
- Danh sách bảng viết tay, phải sửa khi cách đọc đổi.
- Truyền số đo của cache ngược về Presto làm object sống lâu hơn và GC lâu hơn; lúc viết chưa sửa xong.
- Bài không nêu query nhanh hơn bao nhiêu.

## Bài học cho SWE
- Khi cache nhỏ hơn dữ liệu rất nhiều thì chọn thứ được vào cache (vì để mọi thứ vào thì chúng đẩy nhau ra).
- Khi file có thể bị ghi đè thì đưa version hoặc giờ sửa vào cache key (vì khỏi phải đi xoá cache).

## Liên quan
- [[olap-va-query-engine]]
- [[cache-va-invalidation]]
- [[netflix-2014-presto-tren-aws]] (từng kết luận cache không đáng) · [[uber-2023-hdfs-datanode-cache]]
