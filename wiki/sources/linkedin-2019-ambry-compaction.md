---
type: "source"
company: "LinkedIn"
year: 2019
year_note: "Thân bài không ghi ngày; năm suy từ câu \"ba năm trước\" khi nhắc lần open source Ambry (2016)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.linkedin.com/blog/engineering/data-management/introducing-data-compaction-in-ambry"
tags: "Ambry, Object store, Compaction, Append-only log, Page cache"
concepts: ["storage-engine", "data-retention-va-xoa-du-lieu", "object-storage-va-file-system"]
fulltext: true
---
# Compaction cho Ambry: đổi cách chia file trước, dọn rác sau (LinkedIn, 2019)

**[[linkedin]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/data-management/introducing-data-compaction-in-ambry)

> Số liệu là theo LinkedIn.

## Bối cảnh
Ambry là object store bất biến của LinkedIn, cỡ petabyte. Gần 10% object có TTL một tuần, và 30–40% hết hạn hoặc bị xoá trong 3–6 tháng.

Dữ liệu nằm trong một log append-only. Xoá chỉ ghi thêm tombstone; hết TTL thì chỉ ngừng phục vụ. Cả hai trường hợp, byte cũ vẫn chiếm đĩa. Trước đó muốn lấy lại chỗ phải làm tay qua replication, có thể kèm downtime.

## Thay đổi chính
**Đổi log trước.** Ban đầu log là một file bằng cả partition. Viết lại nó cần chỗ trống bằng cả partition và phải ngừng ghi. LinkedIn chia log thành các segment cùng cỡ, mỗi segment có index riêng. Ghi mới chỉ chạm segment cuối, nên các segment khác viết lại được độc lập, với chỗ tạm bằng một segment.

**Một vòng compaction:**
1. Prepare: kiểm tra danh sách segment, giữ chỗ tạm, tạo file theo dõi tiến độ.
2. Copy: chép object còn hiệu lực sang segment mới, có throttle, ghi tiến độ để crash thì chạy tiếp.
3. Switch: thay nguyên tử trong index, không giữ lock. Request chỉ vào log qua index nên đổi index là đổi hết.
4. Cleanup: chờ request đang đọc xong rồi trả segment cũ về kho chỗ tạm.

**Chọn segment nào:**
- *CompactAll* quét hết. Tốn I/O, nhưng bảo đảm xoá sạch trong thời hạn và lộ ra đĩa hỏng.
- *StatsBased* so lượng phải chép với số segment thu về. Rẻ hơn, nhưng không hứa dọn hết.

Thread và bandwidth được giới hạn theo từng đĩa, vì nhiều partition chung một đĩa.

## Rollout
Bug ở đây là mất dữ liệu. LinkedIn viết công cụ so log trước và sau, so replica với nhau, và cố ý giết process ở nhiều điểm. Thứ tự: dữ liệu giả, staging vài tuần, một server production nhiều tuần, một site, mọi site trừ một, rồi toàn cầu.

## Cái giá
- Throttle đặt theo traffic trung bình nên giờ cao điểm vẫn làm chậm request.
- Compaction đẩy hot data và index ra khỏi page cache. Flush thường xuyên hơn chỉ đỡ một phần.
- Đĩa trong cluster không đồng đều, nên một mức throttle chung không hợp, còn chỉnh từng server thì dễ sai.
- Segment to thì thu chỗ chậm; nhỏ thì quá nhiều file.

## Bài học cho SWE
- Khi cần dọn rác mà không ngừng ghi thì chia dữ liệu thành segment đóng kín trước (vì chỗ tạm và phạm vi viết lại bằng một segment).
- Khi tác vụ nền dùng chung đĩa với request thì tính cả page cache, không chỉ I/O (vì throttle đúng bandwidth vẫn có thể làm request mất cache).

## Liên quan
- [[object-storage-va-file-system]]
- [[storage-engine]] · [[data-retention-va-xoa-du-lieu]]
- [[cockroach-2026-pebble-value-separation]] (cũng chọn file nào đáng viết lại) · [[redpanda-2026-kafka-compaction-lech-replica]]
