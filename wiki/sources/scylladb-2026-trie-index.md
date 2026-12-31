---
type: "source"
company: "ScyllaDB"
year: 2026
year_note: "Bài đăng 30/6/2026."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.scylladb.com/2026/06/30/trie-index-3x-more-throughput/"
tags: "SSTable, Trie index, Page cache, Benchmark"
concepts: ["storage-engine", "key-value-store"]
fulltext: true
---
# Đổi index của SSTable từ danh sách phẳng sang trie (ScyllaDB, 2026)

**[[scylladb]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.scylladb.com/2026/06/30/trie-index-3x-more-throughput/)

> Bài của nhà cung cấp, số liệu tự đo trên bản đang phát triển. Bảng tóm tắt và phụ lục của bài lệch nhau: ví dụ bài test partition lớn ghi +61% ở một chỗ và +50% ở chỗ kia.

## Bối cảnh
ScyllaDB lưu dữ liệu trong SSTable. Để tìm một partition, định dạng cũ đi ba bước: bản tóm tắt nằm trọn trong RAM, một đoạn của file index trên đĩa, rồi file dữ liệu. Hai chỗ tốn:
- bản tóm tắt luôn chiếm RAM và **không bao giờ bị đẩy ra**;
- index lưu trọn từng key, nên một lần tra phải quét một đoạn dài.

## Thay đổi chính
Định dạng mới thay cả hai bằng một **trie** trên đĩa, tương thích với định dạng BTI của Cassandra. Phần đầu chung của các key chỉ lưu một lần.

Một lần đọc đi như sau:
1. Đổi key thành chuỗi byte có thứ tự trùng thứ tự CQL.
2. Đi từ gốc trie qua thường 2–6 trang 4 KB. Trang trên cùng hầu như đã ở trong cache, nên thực tế 0–1 lần đọc đĩa.
3. Tới file dữ liệu, hoặc tới trie thứ hai theo clustering key nếu partition lớn.

Khi ghi, node cha được xếp cùng trang với các con, để một lần đọc lấy cả nhánh. ScyllaDB còn gộp chuỗi ký tự dài thành một node, thay vì mỗi ký tự một node như bản Cassandra; họ nói nhờ vậy ghi key dài nhanh hơn nhiều.

## Vì sao nhanh hơn
Index đặc hơn thì vừa cache hơn; cache miss thì đọc ít trang hơn; và tốn ít CPU hơn. Ở cùng một mức tải, lượng đọc đĩa giảm từ khoảng 240 xuống 33 MB/s.

## Kết quả
Đo trên 3 node, lấy throughput cao nhất khi p99 phía client còn dưới 10 ms:
- tải điển hình, cache 20%: 130k lên 170k ops/s;
- key-value nhỏ, trường hợp chọn để có lợi cho trie: 90k lên khoảng 300k;
- partition lớn: 23k lên 37k.

## Cái giá
Tạo index tốn CPU hơn lúc flush và compaction. Khi mọi thứ đều cache hit hoặc đều cache miss, trie gần như không giúp gì.

## Bài học cho SWE
- Khi index chiếm RAM cố định thì thử đưa nó về dạng trang có thể bị đẩy khỏi cache (vì phần hay dùng tự ở lại, phần còn lại trả RAM cho dữ liệu).
- Khi đọc benchmark storage thì hỏi cache hit rate (vì lợi ích ở đây nằm trọn ở khoảng giữa 0% và 100%).

## Liên quan
- [[storage-engine]] · [[key-value-store]]
- [[scylladb-2026-storage-io-pitfalls]] · [[discord-2023-trillions-messages]] (một người dùng lớn)
