---
type: "source"
company: "Netflix"
year: 2016
year_note: "Đăng 12/12/2016 theo dòng 'Originally published' cuối bài; tải bản Wayback 2023. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://netflixtechblog.com/netflix-conductor-a-microservices-orchestrator-2e8d4771bf40"
tags: "orchestration vs choreography, workflow engine, JSON DSL, Decider, state machine, dyno-queues, Dynomite, Elasticsearch, worker polling, idempotent, Amazon SWF, Step Functions"
concepts: ["event-driven-va-message-queue", "monolith-va-microservices", "job-queue-va-workflow"]
fulltext: true
---
# Netflix Conductor: A microservices orchestrator

**[[netflix]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://netflixtechblog.com/netflix-conductor-a-microservices-orchestrator-2e8d4771bf40)

> Bài công bố open source Conductor.

## Bối cảnh
- Content Platform Engineering chạy các quy trình nghiệp vụ bất đồng bộ trải qua nhiều microservice, có cái kéo dài **nhiều ngày**: nhận nội dung từ studio, ingest IMF, dựng title mới, encode và đẩy lên CDN.
- Trước đó các quy trình được điều phối tuỳ biến: pub/sub, gọi REST trực tiếp, và một database giữ trạng thái. Khi số service và độ phức tạp tăng thì không còn nhìn thấy quy trình.

## Thay đổi chính
- **Bỏ choreography ngang hàng, dùng orchestrator trung tâm.** Theo Netflix, pub/sub chỉ ổn cho luồng đơn giản: luồng nghiệp vụ nằm rải trong code của nhiều app, các bên ngầm giả định về input/output và SLA của nhau, và gần như không trả lời được "phim này còn thiếu bước nào để setup xong".
- **Workflow khai báo bằng JSON DSL** có version (task worker và task điều khiển: fork, join, decision, sub-workflow); **task definition** giữ timeout, số lần retry, kiểu retry, chính sách khi hết giờ.
- **Decider** là state machine: mỗi sự kiện (task xong, task lỗi) thì ghép blueprint với trạng thái hiện tại để lên lịch task tiếp theo. Queue task là **dyno-queues trên Dynomite**; lưu trữ Dynomite, index thực thi trên Elasticsearch để tìm kiếm theo input/output.
- **Worker là hàm stateless, idempotent**, tự **poll** lấy việc. Poll cho phép worker tự điều tiết (backpressure) và autoscale theo độ sâu queue; Conductor có API xem lượng việc chờ của từng loại worker.
- UI hiện từng workflow: đường đã đi, thời điểm lên lịch/nhận/xong của mỗi task, lý do lỗi, số lần retry, host chạy.
- Bỏ Amazon SWF vì cần blueprint khai báo thay cho decider viết bằng code, cần UI, synchronous API khi cần, index để tìm workflow. Step Functions mới ra có vài tính năng tương tự.
- Số liệu: dùng gần một năm, đã điều phối hơn **2,6 triệu process flow (2016)**.

## Vì sao
- Câu hỏi "quy trình đang ở đâu" cần một nơi giữ trạng thái; khi trạng thái nằm rải trong nhiều service, không ai trả lời được.

## Bài học cho SWE
- Choreography bằng sự kiện giảm coupling lúc đầu nhưng làm luồng nghiệp vụ vô hình; orchestration tập trung đổi lại một thành phần trung tâm phải high availability, nhưng stateful, retry, timeout và UI ở một chỗ.
- Worker kéo việc (pull) thay vì bị đẩy (push) là cách rẻ để có backpressure và autoscale theo queue.
- Retry ở orchestrator chỉ an toàn khi task idempotent.

## Liên quan
- [[job-queue-va-workflow]]
- [[event-driven-va-message-queue]] · [[monolith-va-microservices]]
- Quan sát workflow bất đồng bộ ở Netflix 2021: [[netflix-2021-observability-async-workflow]]
- Priority queue cho workflow media ở Netflix 2022: [[netflix-2022-timestone-priority-queue]]
