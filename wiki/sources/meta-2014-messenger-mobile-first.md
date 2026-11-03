---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-10-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2014/10/09/production-engineering/building-mobile-first-infrastructure-for-messenger/"
tags: "Messenger, Iris, Sync protocol, Snapshot + delta, MQTT, Thrift, Ordered queue, MySQL semi-sync replication, Tiered storage"
concepts: ["realtime-va-fan-out", "event-driven-va-message-queue"]
fulltext: true
---
# Building Mobile-First Infrastructure for Messenger (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2014/10/09/production-engineering/building-mobile-first-infrastructure-for-messenger/)

> Số liệu là "theo Facebook", năm 2014. Storage cũ: [[meta-2011-messages-back-end]]; bước sau: [[meta-2018-messenger-storage]].

## Bối cảnh
- Protocol cũ là pull: app nhận push notification nhẹ, rồi gửi query HTTPS phức tạp và nhận JSON rất lớn chứa cả conversation, tốn data trên network đắt và bandwidth thấp.
- Server ghi message xuống disk rồi app mới đọc từ disk, nên một storage tier vừa phục vụ realtime vừa giữ toàn bộ lịch sử; cách này không scale cho sync realtime.

## Thay đổi chính
- **Client: snapshot + delta push qua MQTT.** App lấy snapshot một lần (thường là lần pull HTTPS duy nhất), rồi nhận delta qua MQTT, áp vào bản local. Payload đổi từ JSON sang Thrift, nhỏ đi khoảng 50%.
- **Server: Iris là queue có thứ tự toàn phần theo user, mỗi đích một con trỏ:**
1. Mỗi update (message mới, đã đọc...) được enqueue một lần vào Iris.
2. Iris đẩy song song tới app và tới storage tier; gửi thành công thì con trỏ của đích đó tiến lên.
3. Phone offline hay disk outage thì chỉ con trỏ đó đứng yên; message mới vẫn vào queue.
- **Storage theo độ mới:** message mới nhất từ memory của Iris; khoảng một tuần từ backing store của queue; lịch sử cũ từ disk tier.
- Backing store xây trên MySQL và flash, semi-sync replication: xử lý lỗi phần cứng database dưới 30 giây, enqueue nhanh hơn ghi disk tier một bậc.

## Vì sao
- Con trỏ riêng cho mỗi đích tách tốc độ của app khỏi tốc độ ghi disk, nên latency ghi disk không chặn realtime. Snapshot + delta bỏ các lần fetch HTTPS lớn. Bài không nêu cái giá của Iris.
- Kết quả: data không phải media giảm khoảng 40%; số người gặp lỗi khi gửi giảm khoảng 20% nhờ ít nghẽn network.

## Bài học cho SWE
- Khi cùng một chuỗi update phải tới nhiều đích có tốc độ khác nhau thì dùng một queue có thứ tự với con trỏ riêng mỗi đích, vì đích chậm không còn chặn đích nhanh.

## Liên quan
- [[realtime-va-fan-out]] · [[event-driven-va-message-queue]]
- [[meta-2011-messages-application-server]] · [[meta-2009-chat-stability]]
