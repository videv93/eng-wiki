---
type: "source"
company: "Meta"
year: 2008
year_note: "Ngày đăng 2008-12-12 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "2. Tăng trưởng"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2008/12/12/core-infra/scaling-memcached-at-facebook/"
tags: "memcached, UDP, Lock contention, Connection buffer pool, Interrupt polling, Linux kernel"
concepts: ["cache-va-invalidation", "batching-va-round-trip"]
fulltext: true
---
# Scaling memcached at Facebook (2008)

**[[meta]] · 2008 · 2. Tăng trưởng · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2008/12/12/core-infra/scaling-memcached-at-facebook/)

> Số liệu là "theo Facebook", năm 2008.

## Bối cảnh
- memcached đứng trước database để giảm tải; năm 2008 Facebook có hơn 800 server memcached, khoảng 28 TB RAM. Hàng nghìn web server, mỗi máy trăm process Apache, tạo ra hàng trăm nghìn TCP connection tới memcached.

## Thay đổi chính
- **Buffer:** bỏ buffer riêng cho từng connection, dùng pool buffer chung theo thread; lấy lại vài GB RAM mỗi server cho dữ liệu.
- **UDP cho get:** chuyển get sang UDP, tự làm flow control cho multi-get. Lock của một socket UDP dùng chung bị tranh chấp, nên mỗi thread có socket trả lời riêng thay vì sửa kernel.
- **Network interrupt:** một core bị bão hoà vì soft interrupt; họ trộn interrupt với polling (poll khi vào driver và trong idle loop) để chia việc network đều cho mọi core.
- **Máy 8 core:** global lock thống kê thành per-thread; lock của transmit queue được batch dequeue rồi nhả lock trước khi gửi.

## Vì sao
- Khi số connection và số core tăng, bottleneck dời từ memcached sang kernel và lock dùng chung. Kết quả theo Facebook: từ 50 nghìn lên 200 nghìn request UDP/giây với latency trung bình 173 µs.

## Bài học cho SWE
- Đo xem lock nào đang chiếm CPU trước khi thêm máy.
- Batch thao tác dưới lock để chia chi phí lấy lock cho nhiều gói.

## Liên quan
- [[cache-va-invalidation]] · [[batching-va-round-trip]]
- [[meta-2014-mcrouter]] · [[meta-2013-tao]]
