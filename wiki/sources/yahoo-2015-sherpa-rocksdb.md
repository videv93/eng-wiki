---
type: "source"
company: "Yahoo"
year: 2015
year_note: "Thân bài không ghi ngày; năm suy từ số thứ tự bài trên Tumblr, nên có thể lệch."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://yahooeng.tumblr.com/post/120730204806/sherpa-scales-new-heights"
tags: "Sherpa, RocksDB, Flash, Service tier, ZeroMQ"
concepts: ["key-value-store", "storage-engine"]
fulltext: true
---
# Sherpa: hai tầng dịch vụ và RocksDB thay storage cũ (Yahoo, 2015)

**[[yahoo]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://yahooeng.tumblr.com/post/120730204806/sherpa-scales-new-heights)

> Theo Yahoo, do product manager của Sherpa viết; phần so chi phí với cloud là của họ.

## Bối cảnh
Sherpa là key-value store dùng chung của Yahoo: hơn 2.000 bảng, 1 nghìn tỉ record, hơn 1 triệu query mỗi giây, tăng 30–40% mỗi năm. Nhu cầu tách thành hai nhóm:
- nhóm coi Sherpa là source of truth, cần bền;
- nhóm quảng cáo và cá nhân hoá, có bản gốc ở Hadoop, mất thì nạp lại, nhưng cần đọc trong 1–2 ms và p99 dưới 10 ms.

## Thay đổi chính
- **Chia hai tầng.** Sherpa HD giữ đĩa quay và nhiều bản sao. Sherpa LL dùng PCIe flash và ít bản sao hơn để bù giá.
- **Storage engine** thành LSM trên RocksDB, mỗi shard một column family. Bloom filter và level 0 trong RAM giảm nửa latency đọc. Riêng lúc compaction phải chỉnh thêm nhiều mới giữ được latency đều.
- **Tách HTTP khỏi xử lý.** Trước kia logic nằm trong Apache. Nay Nginx giữ REST cho ứng dụng cũ, phần xử lý chạy song song qua ZeroMQ.
- **Client biết đường.** Proxy trong ứng dụng nhớ shard nào ở node nào và gọi thẳng, bớt một chặng qua router.

Họ thử LL trong RAM trước, rồi thấy flash cũng đạt mục tiêu với giá rẻ hơn khoảng 5 lần. Throughput mỗi node tăng hơn 20 lần.

## Cái giá
Tầng nhanh ít bản sao hơn, nên chỉ hợp dữ liệu dựng lại được. Bài không tách phần đóng góp của từng thay đổi.

## Bài học cho SWE
- Khi người dùng một kho khác nhau về độ bền thì hỏi bản gốc nằm ở đâu rồi chia tầng (vì dữ liệu nạp lại được không cần trả giá cho nhiều bản sao).

## Liên quan
- [[key-value-store]] · [[storage-engine]]
- [[meta-2013-rocksdb]] · [[meta-2021-zippydb]]
