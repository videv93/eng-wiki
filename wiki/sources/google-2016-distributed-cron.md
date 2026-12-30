---
type: "source"
company: "Google"
year: 2016
year_note: "Chương trong sách SRE, xuất bản 2016; trang web không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://sre.google/sre-book/distributed-periodic-scheduling/"
tags: "Cron, Paxos, Leader election, Idempotency, Thundering herd"
concepts: ["cron-va-scheduling", "failover-va-replica", "consensus-va-consistency", "idempotency-va-dedup"]
fulltext: true
---
# Cron phân tán của Google: thà bỏ một lần còn hơn chạy hai lần (Google, 2016)

**[[google]] · 2016 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://sre.google/sre-book/distributed-periodic-scheduling/)

> Theo Google, chương trong sách SRE (2016).

## Bối cảnh
Cron trên một máy hỏng theo máy đó. Đưa nó lên cả data center thì khó hơn: khởi chạy một job là gửi nhiều RPC tới scheduler của data center, và có thể **chỉ một phần RPC thành công**.

Job cũng không giống nhau. Dọn rác chạy hai lần thì không sao; gửi newsletter hai lần thì không thu lại được. Google chọn mặc định **bỏ qua còn hơn chạy lặp**, vì bỏ lỡ thì chủ job còn chạy bù được.

## Một lần chạy diễn ra thế nào
Dịch vụ có ba replica, đồng thuận bằng Paxos; chỉ leader được khởi chạy job.
1. Tới giờ, leader ghi "bắt đầu lần chạy này" vào Paxos và **chờ quorum xác nhận**.
2. Leader gửi RPC tới scheduler, tên job tính sẵn từ tên cron và giờ dự kiến.
3. Leader ghi "đã xong" vào Paxos.
4. Leader chết giữa chừng thì leader mới tra theo tên những job đã tạo, chỉ tạo phần còn thiếu.

## Vì sao
- Không chờ quorum thì replica khác không biết job đã chạy, và chạy lại sau failover.
- Tên phải chứa giờ dự kiến. Nếu không, leader mới thấy một job ngắn đã xong và tưởng chưa chạy.
- State nằm trong chính dịch vụ, không ở distributed filesystem, để cron vẫn sống khi hệ khác hỏng.
- Failover phải dưới một phút, vì đó là chu kỳ ngắn nhất.

## Nửa đêm
Ai cũng đặt job hằng ngày vào 0 giờ, tạo thundering herd. Google thêm dấu `?` vào crontab: hệ thống tự chọn giờ bằng hash. Tải vẫn nhiều đỉnh, vì có job buộc phải đúng giờ.

## Cái giá
Log Paxos chỉ nằm trên đĩa cục bộ; mất cả ba máy thì mất phần từ snapshot gần nhất.

## Bài học cho SWE
- Khi khởi chạy việc ở hệ khác thì đặt tên từ lịch dự kiến (vì failover xong còn tra được đã làm chưa).
- Khi cho người dùng đặt lịch thì có lựa chọn "lúc nào cũng được" (vì nếu không họ sẽ chọn nửa đêm).

## Liên quan
- [[consensus-va-consistency]]
- [[idempotency-va-dedup]]
- [[cron-va-scheduling]] · [[failover-va-replica]]
- [[slack-2023-cron-tin-cay]] (dùng leader election có sẵn của Kubernetes)
