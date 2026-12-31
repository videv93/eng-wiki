---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-11-21 (trong URL), bài công bố open source. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2013/11/21/core-infra/under-the-hood-building-and-open-sourcing-rocksdb/"
tags: "RocksDB, Embedded database, LSM tree, LevelDB, Flash, Compaction, Write amplification"
concepts: ["chon-database-theo-workload", "storage-engine"]
fulltext: true
---
# Under the Hood: Building and open-sourcing RocksDB (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2013/11/21/core-infra/under-the-hood-building-and-open-sourcing-rocksdb/)

> Bài công bố open source; số đo là "theo Facebook", năm 2013.

## Bối cảnh
- Nhiều ứng dụng của Facebook cần đọc dữ liệu realtime. Với flash, đọc local tốn khoảng 50 µs, ngang một lượt đi qua network trong data center, nên gọi database qua network có thể chậm gấp đôi. Server lại có nhiều core và flash đạt hàng triệu IOPS, mà lock contention và context switch của database truyền thống không khai thác hết.

## Thay đổi chính
- **Embedded key-value store** viết bằng C++, fork từ LevelDB của Google: dữ liệu theo LSM tree, ghi vào chỗ mới, compaction nền gộp bản trùng và xử lý delete marker. Không phải database phân tán, chỉ là engine một node.
- **Ít lock để scale theo core:** MVCC chỉ cho read-only transaction, tách read path khỏi read-write path.
- **Cắm thay được:** codec nén, compaction filter (ví dụ hết hạn key), cấu trúc giữ write, định dạng file; hai kiểu compaction (level và universal) đánh đổi read/write/space amplification; compaction multi-threaded; merge operator biến read-modify-write thành chỉ ghi.

## Vì sao
- So với B-tree cập nhật tại chỗ, engine tối ưu cho ghi nén tốt hơn và ít write amplification hơn, flash bền hơn. Theo Facebook, compaction single-threaded của LevelDB gây write stall và latency p99 cao; RocksDB nhanh hơn 10 lần khi ghi ngẫu nhiên và bulk load, đọc ngẫu nhiên nhanh hơn 30%. Lúc đó đã quản gần 1 PB dữ liệu.

## Bài học cho SWE
- Khi storage nhanh ngang network, đưa dữ liệu về local có thể đáng hơn gọi service.
- Đánh đổi read, write và space amplification là lựa chọn theo workload.

## Liên quan
- [[chon-database-theo-workload]]
- [[storage-engine]]
- [[meta-2016-myrocks]] · [[meta-2017-innodb-sang-myrocks]] · [[meta-2021-zippydb]]
