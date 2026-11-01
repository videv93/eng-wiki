---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-10-07 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2019/10/07/data-infrastructure/scribe/"
tags: "Scribe, Log transport, Buffered queue, Scribed, LogDevice, Category, Bucket, Write quota, Multi-tenant"
concepts: ["event-driven-va-message-queue", "multi-tenancy-va-co-lap-tenant"]
fulltext: true
---
# Scribe: Transporting petabytes per hour via a distributed, buffered queueing system (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2019/10/07/data-infrastructure/scribe/)

> Số liệu là "theo Facebook", năm 2019.

## Bối cảnh
- Hàng triệu máy sinh vài PB log mỗi giờ, cần chuyển tới warehouse và hệ stream processing ở nơi khác. Scribe (hơn mười năm tuổi) nhận hơn 2,5 TB/giây và trả ra hơn 7 TB/giây. Kiến trúc đã thành hơn 40 thành phần, nên bản open source bị lưu trữ.

## Thay đổi chính
- **Hai write path:** qua daemon local Scribed (buffer trên RAM và đĩa khi mất network) hoặc thẳng tới Write Service để latency thấp hơn và không phụ thuộc một process local, đổi lại queue trong RAM của producer đầy thì mất log.
- **Write Service** không giữ thứ tự giữa các máy; nó gom log theo category thành batch, chọn storage cluster sao cho mỗi category nằm trong một tập con cluster vừa đủ cho cả write lẫn read availability. Chấp nhận mất một ít log trước khi tới storage bền để giữ throughput cao; ai cần chặt hơn thì chọn cấu hình chậm hơn.
- **Storage:** chuyển từ HDFS (chạm giới hạn scale) sang LogDevice, giữ vài ngày làm buffer để đọc hoặc replay.
- **Đọc:** Read Service gộp nhiều partition, chỉ sắp thứ tự "thô" (log cách nhau trong khoảng N phút, thường 30); ai cần thứ tự chính xác thì dùng stream processing phía sau. Reader chọn chờ cluster chậm hay bỏ qua.
- **Scale và multi-tenant:** tự tăng số partition theo lượng ghi; bucket để nhiều consumer chia nhau một category. Mỗi category có write quota: vượt thì bị chặn, chỉ nhận một phần hoặc bị backpressure; phát hiện category bị đọc lặp nhiều lần vì tốn bandwidth giữa region. Quota tự nới theo tăng trưởng tự nhiên.

## Vì sao
- Theo Facebook, họ giữ Scribe thay vì chuyển sang hệ messaging khác vì nó tự quản, tự scale và tự hồi phục, những thứ hệ khác phải nhờ công cụ bên thứ ba.

## Bài học cho SWE
- Nói rõ đảm bảo nào bị nới (thứ tự, mất ít log) để đổi lấy availability và throughput.

## Liên quan
- [[event-driven-va-message-queue]] · [[multi-tenancy-va-co-lap-tenant]]
- [[meta-2017-logdevice]] · [[meta-2013-wormhole-pubsub]]
