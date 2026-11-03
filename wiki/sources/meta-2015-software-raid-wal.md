---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-12-28 (trong URL); code vào kernel Linux 4.4. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2015/12/28/core-infra/improving-software-raid-with-a-write-ahead-log/"
tags: "Software RAID, RAID 5, Write hole, Write-ahead log, SSD log, Rebuild, Read-modify-write, Full stripe write, Linux md, Checksum"
concepts: ["batching-va-round-trip", "failover-va-replica"]
fulltext: true
---
# Improving software RAID with a write-ahead log (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2015/12/28/core-infra/improving-software-raid-with-a-write-ahead-log/)

> Số liệu là "theo Facebook", năm 2015; số throughput là test của bài với SSD M.2 khoảng 450 MB/s ghi đỉnh, chunk 256 K.

## Bối cảnh
- Hardware RAID khó quản lý (không biết ngay disk nào lỗi, có khi phải tới tận máy). Software RAID 5/6 có ba vấn đề riêng:
  - Write hole: mất điện giữa lúc ghi làm data và parity lệch nhau; hỏng thêm một disk thì rebuild ghi đè cả dữ liệu lành bằng dữ liệu hỏng.
  - Rebuild sau mất điện đọc cả disk, mất vài giờ tới vài ngày; bitmap của software RAID rút ngắn việc này nhưng thêm một lần ghi kèm flush disk cache lớn cho mọi I/O.
  - Ghi không đủ stripe phải read-modify-write, kể cả ghi tuần tự có fsync.

## Thay đổi chính
- **Ghi data và parity vào log trên SSD trước, rồi mới ghi xuống RAID disk:**
1. RAID layer ghi metadata block và data/parity block vào log; metadata có magic number, sequence number, checksum của chính nó và của data/parity, vị trí trên RAID disk.
2. Chỉ khi log đã nằm trên media bền (không chỉ trong disk cache) thì data/parity mới được ghi xuống RAID disk.
3. Reclaim xả phần đã bền trên RAID disk khỏi log.
4. Sau mất điện, rebuild bỏ phần log không nhất quán và dùng phần nhất quán để phục hồi.
- Checksum data/parity cho phép ghi log không theo thứ tự, bỏ một lần flush cache đắt. Mất log disk thì array chuyển read-only. Code vào Linux 4.4.

## Vì sao
- Data/parity chỉ chạm RAID disk sau khi đã ghi vào log, nên array luôn nhất quán dù có hỏng disk. Rebuild chỉ cần lượng dữ liệu trong log (vài GB thay vì vài TB). Log còn cho phép gom nhiều lần ghi thành full stripe, nhưng phần này chưa làm.
- Cái giá theo bài: array 5 disk giữ throughput nhưng jitter hơn; array 15 disk giảm khoảng 25% vì lệnh flush cache của SATA SSD không phải lệnh NCQ (bỏ flush thì còn giảm khoảng 10%). Mỗi stripe đi qua state machine thêm hai lần, có thể thành vấn đề với storage nhanh.

## Bài học cho SWE
- Khi ghi nhiều phần phải nhất quán với nhau (data và parity) mà có thể bị cắt giữa chừng thì ghi vào một log có checksum trên media bền trước, vì recovery khi đó chỉ cần replay phần log còn nhất quán thay vì quét toàn bộ.

## Liên quan
- [[batching-va-round-trip]] · [[failover-va-replica]]
- [[meta-2013-flashcache]] · [[meta-2021-power-loss-siren]]
