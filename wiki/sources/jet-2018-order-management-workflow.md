---
type: "source"
company: "Jet"
year: 2018
year_note: "Trang không ghi ngày trong bản đọc được; năm theo bản Wayback sớm nhất (2018-11-13)."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://medium.com/jettech/microservices-to-workflows-the-evolution-of-jets-order-management-system-9e5669bd53ab"
tags: "Workflow engine, Order management, Event sourcing, Idempotency, DSL"
concepts: ["order-inventory-va-reservation", "monolith-va-microservices", "event-sourcing-va-cqrs", "job-queue-va-workflow"]
fulltext: true
---
# Hệ quản lý order của Jet: từ hàng chục microservice sang workflow (Jet, 2018)

**[[jet]] · 2018 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://medium.com/jettech/microservices-to-workflows-the-evolution-of-jets-order-management-system-9e5669bd53ab)

> Theo Jet, 2018. Bài mở đầu một series; nhiều chi tiết được hẹn ở bài sau.

## Bối cảnh
Order Management System của Jet lo tạo order, thu tiền, giao hàng, lịch sử và hoàn trả. Mỗi luồng nghiệp vụ trải trên nhiều microservice nối bằng pub/sub, event sourcing và HTTP. Khi lên tới hàng chục service, logic của gần như mọi tính năng bị xé ra nhiều nơi, nên khó debug và phát triển chậm.

## Thay đổi chính
Từ tháng 1/2017 Jet xây **OMS 2.0**, một workflow engine riêng. Mỗi luồng là một DAG viết bằng DSL trên F#, gồm trigger, metadata (retry, lock) và các step.

Một workflow chạy qua ba service scale độc lập:
1. Trigger nhận event (Kafka, service bus, REST) và đổi thành input.
2. Executor chạy step, trả về state, output và **danh sách side effect** thay vì tự gọi ra ngoài.
3. Side effect executor thực hiện các side effect đó.

- **Journal là source of truth:** mọi thay đổi state được ghi thành event, dùng để phục hồi, truy vết và dựng test từ lần chạy cũ.
- **Workflow đang chạy giữ nguyên version** nó bắt đầu, nên deploy bản mới không ảnh hưởng order dở dang.
- **Lỗi ngoài dự kiến vào manual review** để người xem rồi gửi lại.

## Vì sao
Trước đây mỗi microservice phải tự lo idempotency, retry, metric và scale. Dồn các phần đó xuống infrastructure layer thì mỗi luồng chỉ còn nghiệp vụ. Jet không dùng workflow engine có sẵn vì, theo họ, các lựa chọn khi đó thiếu khả năng mở rộng hoặc theo dõi state, và cần khớp với Azure cùng F#.

## Cái giá
Jet phải tự nuôi một platform. Throughput bị giới hạn bởi số partition giữa các service lõi. Bài không nêu throughput, tỉ lệ lỗi hay cách chuyển order đang chạy từ hệ cũ.

## Bài học cho SWE
- Khi một luồng nghiệp vụ trải trên nhiều service thì gom phần điều phối vào một định nghĩa đọc được (vì không ai nhìn thấy cả luồng nếu nó nằm rải trong code).
- Khi phải deploy lúc workflow đang chạy thì ghim version cho từng lần chạy (vì nếu không, order dở dang sẽ gặp định nghĩa mới giữa chừng).

## Liên quan
- [[job-queue-va-workflow]]
- [[order-inventory-va-reservation]] · [[monolith-va-microservices]] · [[event-sourcing-va-cqrs]]
- [[mercari-2019-giao-dich-thanh-toan]] (state machine cho giao dịch)
