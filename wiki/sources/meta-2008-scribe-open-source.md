---
type: "source"
company: "Meta"
year: 2008
year_note: "Ngày đăng 2008-10-24 (trong URL), lúc open source Scribe. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2008/10/24/web/facebook-s-scribe-technology-now-open-source/"
tags: "Scribe, Log aggregation, Thrift, Spool to disk, Fan-in, Category, At-most-once delivery"
concepts: ["event-driven-va-message-queue", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Facebook's Scribe technology now open source (2008)

**[[meta]] · 2008 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2008/10/24/web/facebook-s-scribe-technology-now-open-source/)

> Theo Facebook, 2008. Scribe năm 2019: [[meta-2019-scribe]].

## Bối cảnh
- Khoảng 2006, vài tỉ message/ngày (access log, stat, action cho News Feed) đi qua nhiều hệ thống, cái nào cũng quá tải. Facebook dựng Scribe làm hệ thống chung; năm 2008 nó chạy hơn 100 use case, hàng chục tỉ message/ngày.

## Thay đổi chính
- **Topology tự do:** server xếp thành directed graph, mỗi server chỉ biết server kế tiếp. Thêm tầng fan-in hay batch trước khi qua data center khác chỉ là đổi config.
- **Tin cậy vừa đủ:** mất kết nối thì spool xuống disk, nhưng không sync từng message, nên crash có thể mất ít dữ liệu.
- **Data model:** message là hai string, category và nội dung; category mới thành file mới. Level, timestamp, schema để ngoài Scribe.
- Dựng trên Thrift, log được từ PHP, Python, C++, Java.

## Vì sao
- Bỏ đảm bảo tuyệt đối thì khỏi protocol nặng, scale dễ hơn; model đơn giản nên lên hàng trăm use case mà không sửa code. Cái giá theo bài: catch up khi hàng chục tới hàng trăm GB dồn lại sau khi network trục trặc là phần khó nhất.

## Bài học cho SWE
- Khi gom log cho nhiều use case, chấp nhận mất ít dữ liệu khi crash và giữ model ở mức category + bytes, vì mỗi use case muốn level và schema khác nhau.

## Liên quan
- [[event-driven-va-message-queue]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2019-scribe]] · [[meta-2008-election-counter]]
