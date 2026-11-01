---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-02-22 (trong URL). Lấy cho dòng thời gian của Meta (đợt 61); phần disaster readiness có bài tiếp năm 2022."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2021/02/22/production-engineering/foqs-scaling-a-distributed-priority-queue/"
tags: "FOQS, Priority queue, MySQL, Sharding, Shard Manager, Lease, Prefetch Buffer, Pull model, Circuit breaker, Multi-tenant"
concepts: ["event-driven-va-message-queue", "multi-tenancy-va-co-lap-tenant"]
fulltext: true
---
# FOQS: Scaling a distributed priority queue (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2021/02/22/production-engineering/foqs-scaling-a-distributed-priority-queue/)

> Số liệu là "theo Facebook", đầu năm 2021.

## Bối cảnh
- Hàng nghìn microservice cần chạy việc async: dời việc sang giờ thấp điểm, chia nhỏ việc encode video hay dịch bài, gửi việc giữa service. Tất cả cần một priority queue dùng chung, bền và đa tenant.

## Thay đổi chính
- **Item = một row MySQL** trên MySQL đã shard; Shard Manager giao mỗi shard cho đúng một host FOQS. Item ID chứa shard ID + primary key, nên ack/nack được route thẳng tới host sở hữu shard.
- **Mô hình:** namespace là đơn vị tenant, có capacity bảo đảm (enqueue/phút) và nằm trên một tier; topic là priority queue logic tạo ra chỉ bằng cách enqueue, sắp theo priority rồi deliver_after.
- **Enqueue:** buffer trong RAM, một worker mỗi shard insert vào MySQL; circuit breaker ngừng đẩy vào shard chậm hoặc lỗi nhiều.
- **Dequeue:** mỗi shard giữ index trong RAM các item sẵn sàng; Prefetch Buffer chạy nền, k-way merge giữa các shard, đánh dấu "delivered" để tránh giao hai lần, nạp theo tốc độ dequeue của từng topic.
- **Lease:** hết lease mà chưa ack/nack thì giao lại (at-least-once) hoặc xoá (at-most-once). Nack có thể kèm delay để client làm exponential backoff.
- **Pull thay vì push:** workload khác nhau từ mili giây tới vài ngày, từ hàng chục tới hơn 10 triệu item/phút, có ràng buộc region; pull để consumer tự chọn nhịp và nơi xử lý, thêm routing layer để tìm item.
- **Checkpoint cho query theo timestamp:** chặn cả hai đầu điều kiện `WHERE` để MySQL không phải giữ history list dài vì lock mọi row cũ.
- **DR:** mỗi shard nhân bản async sang hai region, binlog ghi sync sang tòa nhà khác cùng region; enqueue được forward khỏi host quá tải, rate limit mỗi namespace áp toàn cầu.

## Vì sao
- Gần một nghìn tỉ item mỗi ngày, backlog từng lên hàng trăm tỉ item khi hệ phía sau hỏng. Dựng trên MySQL có sẵn để hưởng replication và vận hành đã quen.

## Bài học cho SWE
- Mã hoá vị trí (shard) vào ID để route mà không cần tra thêm.
- Với query quét theo thời gian trên MySQL, giữ checkpoint làm cận dưới.

## Liên quan
- [[event-driven-va-message-queue]] · [[multi-tenancy-va-co-lap-tenant]]
- [[meta-2022-foqs-disaster-ready]] · [[meta-2020-shard-manager]]
