---
type: "source"
company: "Meta"
year: 2008
year_note: "Ngày đăng 2008-11-19 (trong URL); counter chạy trong ngày bầu cử Mỹ 4/11/2008. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "1. Nền tảng"
url: "https://engineering.fb.com/2008/11/19/web/how-to-hack-out-an-election-counter/"
tags: "Scribe, memcached, Hot key, Key replication, Polling, Aggregation script"
concepts: ["hot-partition-va-thundering-herd", "realtime-va-fan-out", "counter-va-aggregation-gan-dung"]
fulltext: true
---
# How to Hack Out an Election Counter (2008)

**[[meta]] · 2008 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2008/11/19/web/how-to-hack-out-an-election-counter/)

> Theo Facebook, bầu cử Mỹ 2008.

## Bối cảnh
- Counter "I voted!" được chốt một ngày trước bầu cử, phải chịu hàng triệu click và tự cập nhật trên hàng triệu browser.

## Thay đổi chính
1. Web tier ghi mỗi click vào Scribe.
2. Một script tail log, cộng theo bang, ghi vào một key memcached; heartbeat báo khi script chết.
3. Browser poll mỗi 10 giây; key được nhân 20 bản trên nhiều server memcached.

Scribe flush 30 giây một lần nên số nhảy chậm; client được sửa để mỗi 7 giây tiến một phần ba khoảng cách tới số thật.

## Vì sao
- Mọi browser hỏi cùng một key; nhân bản để không server nào sập. Kết quả: hơn 5,4 triệu click, hơn 3,6 tỉ request trong chưa tới 24 giờ. Bài không nêu tải từng server.

## Bài học cho SWE
- Khi hàng triệu client đọc một key, nhân key ra nhiều cache server.

## Liên quan
- [[counter-va-aggregation-gan-dung]]
- [[hot-partition-va-thundering-herd]] · [[realtime-va-fan-out]]
- [[meta-2008-scribe-open-source]] · [[meta-2008-scaling-memcached]]
