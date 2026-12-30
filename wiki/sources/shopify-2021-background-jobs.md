---
type: "source"
company: "Shopify"
year: 2021
year_note: "Ngày 8/7/2021 theo metadata của trang."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://shopify.engineering/high-availability-background-jobs"
tags: "Background job, Idempotency, Outbox, Checkpoint, Resque"
concepts: ["job-queue-va-workflow", "idempotency-va-dedup", "giao-dich-phan-tan", "deploy-va-release-an-toan"]
fulltext: true
---
# Background job hứa gì, không hứa gì, và job dài gặp 40 lần deploy mỗi ngày (Shopify, 2021)

**[[shopify]] · 2021 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/high-availability-background-jobs)

> Phần lớn là kiến thức chung; số liệu là theo Shopify, 2021.

## Bối cảnh
Shopify đẩy vào queue hàng chục nghìn job mỗi giây, và nhận đỉnh tới 170.000 request mỗi giây. Queue đứng giữa làm bộ đệm: ảnh tải lên dồn dập thì queue dài ra, còn người dùng vẫn tải ảnh bình thường.

## Những gì queue không lo giúp
- **Chạy hai lần.** Worker im lặng thì không biết nó chết hay chỉ chậm. Hoặc giao lại và có thể chạy hai lần, hoặc không giao lại và có thể không chạy. Chọn giao lại thì job phải idempotent.
- **Queue không nằm trong transaction.** Job vào Redis trước khi MySQL commit thì worker không thấy dữ liệu. Vào sau commit mà process chết ở giữa thì job không bao giờ chạy. Cách chữa là outbox: ghi job vào một bảng trong cùng transaction, scheduler đẩy sang queue sau. Đổi lại database gánh thêm tải.
- **Tham số job là một hợp đồng.** Trong lúc deploy, bên gửi và bên nhận chạy hai phiên bản code. Đổi tham số phải qua nhiều bước, cho tới khi job kiểu cũ đã chạy hết.
- **Thứ tự.** Job lỗi quay lại muộn hơn. Cho job này gọi job kế thì giữ được thứ tự, nhưng chuỗi dài rất khó debug.

## Job dài và deploy
Resque không cho tắt worker khi job đang chạy, nên không deploy được. Sidekiq thì cắt job và chạy lại **từ đầu**. Shopify deploy khoảng 40 lần mỗi ngày, nên job dài có thể không bao giờ xong.

Họ thấy phần lớn job dài đều lặp qua một tập dữ liệu lớn, và viết một extension cho Rails, đã open source:

1. Job xử lý từng phần tử.
2. Sau mỗi vòng, nó ghi checkpoint.
3. Có lệnh dừng thì job tự quay lại queue.
4. Lần sau chạy tiếp từ checkpoint.

Khi đã dừng được bất cứ lúc nào, họ còn hãm được job lúc database quá tải, và dời dữ liệu giữa các shard an toàn.

## Bài học cho SWE
- Khi job chạy lâu hơn khoảng cách giữa hai lần deploy thì cho nó checkpoint (vì chạy lại từ đầu thì không bao giờ xong).
- Khi đặt job sau một lần ghi database thì tính cả lúc process chết ở giữa (vì queue không nằm trong transaction đó).

## Liên quan
- [[job-queue-va-workflow]] · [[idempotency-va-dedup]] · [[giao-dich-phan-tan]] · [[deploy-va-release-an-toan]]
- [[shopify-2020-monolith-state]] · [[slack-2017-scale-job-queue]]
