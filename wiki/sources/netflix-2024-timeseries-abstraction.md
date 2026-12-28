---
type: "source"
company: "Netflix"
year: 2024
year_note: "Năm theo queue (bài đăng 10/2024 theo ví dụ trong bài)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://netflixtechblog.com/introducing-netflix-timeseries-data-abstraction-layer-31552f6326f8"
tags: "Time series, Cassandra, Elasticsearch, Partitioning, Tombstone, Idempotency"
concepts: ["time-series-storage", "data-retention-va-xoa-du-lieu", "hot-partition-va-thundering-herd", "chon-database-theo-workload"]
fulltext: true
---
# TimeSeries Abstraction: lớp event theo thời gian của Netflix (Netflix, 2024)

**[[netflix]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://netflixtechblog.com/introducing-netflix-timeseries-data-abstraction-layer-31552f6326f8)

> Theo Netflix, 2024. Hệ này lưu event bất biến, không phải metric; metric ở Netflix do Atlas lo.

## Bối cảnh
Trace, lượt xem, impression: nhiều team Netflix cùng cần ghi event theo thời gian với tốc độ cao, giữ hàng petabyte và đọc lại trong vài mili giây. Thay vì mỗi team tự thiết kế bảng Cassandra, một service chung lo việc đó, lúc đỉnh gần **15 triệu event/giây**.

## Thay đổi chính
Dữ liệu trong Cassandra được chia ba mức:
- **Time slice:** mỗi khoảng thời gian là một bảng riêng, cũng là đơn vị xoá.
- **Time bucket:** chia nhỏ trong slice, để đọc một khoảng chỉ chạm vài partition.
- **Event bucket:** chia tiếp khi một series bị ghi dồn, tránh hot partition.

Elasticsearch là index tuỳ chọn cho search và aggregate. Người dùng chỉ thấy API, nên kho bên dưới thay được.

Mỗi dataset tự chọn độ bền: ghi có ack, hoặc gom trong queue ở RAM vài giây rồi ghi theo lô, chấp nhận mất event khi máy chết.

## Vì sao
- **Không dùng TTL theo dòng:** TTL tạo tombstone làm range scan chậm. Drop cả bảng thì không có tombstone, và đổi retention chỉ là một thao tác ở control plane.
- **Chặn ghi quá cũ:** quá hạn ghi, một slice thành bất biến và có thể nén, compact lại, cache.
- **Partition sai thì sửa cho slice sau:** ước lượng lúc tạo dataset hay lệch, nên control plane đổi cấu hình cho các slice tương lai.
- **Mọi lần ghi đều idempotent** nhờ thời điểm và ID của event, nên client gửi thêm một request thứ hai khi request đầu chậm quá SLO.

## Cái giá
Dữ liệu sống lâu hơn retention một chút, vì cả bảng phải hết hạn mới drop được. Đọc khoảng dài phải quét nhiều partition song song. Slice cũ chưa chia lại được.

## Bài học cho SWE
- Khi dữ liệu xoá theo tuổi thì cho mỗi khoảng thời gian một bảng (vì drop bảng không để lại tombstone).
- Khi không đoán được tải thì gắn cấu hình partition theo khoảng thời gian (vì sai chỉ ảnh hưởng một khoảng).

## Liên quan
- [[time-series-storage]] · [[data-retention-va-xoa-du-lieu]] · [[hot-partition-va-thundering-herd]] · [[chon-database-theo-workload]]
- [[netflix-2018-time-series-storage-phan-2]] (chia theo tuổi, tự làm trong một ứng dụng) · [[netflix-2014-atlas]]
