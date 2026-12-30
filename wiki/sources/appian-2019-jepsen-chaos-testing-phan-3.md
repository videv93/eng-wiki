---
type: "source"
company: "Appian"
year: 2019
year_note: "Trang không ghi ngày; năm lấy theo hai phần đầu của series."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://careers.appian.com/blog/the-tech-corner/chaos-testing-a-distributed-system-with-jepsen-part-iii/"
tags: "Jepsen, Raft, PreVote, Kafka, Linearizability"
concepts: ["consensus-va-consistency", "kiem-thu-do-tin-cay", "failover-va-replica", "idempotency-va-dedup"]
fulltext: true
---
# Jepsen tìm ra gì trong data store của Appian (Appian, 2019)

**[[appian]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://careers.appian.com/blog/the-tech-corner/chaos-testing-a-distributed-system-with-jepsen-part-iii/)

> Theo Appian; đây là phần cuối, kể lỗi và cách sửa.

## Bối cảnh
Data store của Appian dùng Raft cho leader election và Kafka làm transaction log. Test chỉ đọc và ghi **một key**, vậy mà đủ lộ ba vấn đề.

## Lỗi 1: node quay lại làm leader mất chức
Chia năm node thành hai nửa trong 5 giây. Bên thiểu số không nghe thấy leader nên cứ bầu mãi, mỗi lần tăng số term. Khi nối lại được, leader đang khoẻ gặp một term cao hơn và tự từ chức, nên lệnh ghi hỏng **sau khi** network đã lành.

Sửa bằng PreVote của Raft: hỏi trước xem có thắng nổi không, không thì đừng tăng term. Leader election chậm hơn một chút.

## Lỗi 2: lệnh ghi báo lỗi mà vẫn có hiệu lực
1. Leader ghi được vào Kafka.
2. Nó bị kill trước khi kịp trả lời.
3. Client nhận timeout, coi như hỏng.
4. Các replica đọc Kafka và áp dụng lệnh đó.

Theo Appian đây là bản chất của hệ dựa trên log, server không sửa gọn được. Lỗi như "không có leader" là chắc chắn chưa ghi; timeout thì **không biết**. Người gọi phải retry tới khi xong, hoặc chấp nhận lệnh có thể đã chạy.

## Lỗi 3: 5 giây mất Kafka thành hơn hai phút
Leader gửi mỗi lệnh kèm offset nó chờ đợi; offset thật khác đi nghĩa là có leader khác đang ghi, nên lệnh bị bỏ. Cơ chế này chống split-brain.

Khi Kafka bị chặn, thư viện client tự retry và ghi một message hai lần. Bản thừa làm lệch offset, mọi lệnh sau bị từ chối nhưng vẫn rơi vào log, khiến offset mong đợi không bao giờ đuổi kịp. Tải càng cao thì càng không hồi.

Appian giảm timeout của client từ 30 xuống 10 giây, và khi thấy lệch thì **tạm dừng nhận ghi**, xếp vào queue cho tới khi đọc kịp log.

## Kết quả
Chín kiểu gây lỗi chạy xen nhau trong nhiều tháng, không thấy vấn đề mới.

## Cái giá
Khi Kafka chập chờn, hệ chủ động ngừng ghi một lúc ngắn để đổi lấy việc không treo lâu.

## Bài học cho SWE
- Khi client nhận timeout thì coi kết quả là chưa biết, không phải thất bại (vì lệnh có thể đã vào log).
- Khi hệ chống lệch bằng cách từ chối thì kèm một đường để nó đuổi kịp (vì lệnh bị từ chối vẫn có thể làm lệch thêm).

## Liên quan
- [[consensus-va-consistency]] · [[kiem-thu-do-tin-cay]] · [[failover-va-replica]] · [[idempotency-va-dedup]]
- [[appian-2019-jepsen-chaos-testing-phan-1]] · [[appian-2019-jepsen-chaos-testing-phan-2]] · [[jepsen-2013-kafka-0-8]]
