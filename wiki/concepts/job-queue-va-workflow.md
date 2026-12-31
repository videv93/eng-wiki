---
type: concept
name: Job queue và workflow
sources: [netflix-2016-conductor-orchestrator, slack-2017-scale-job-queue, twilio-2017-ratequeue, jet-2018-order-management-workflow, netflix-2022-timestone-priority-queue, gusto-2019-sidekiq-poison-pill, airbnb-2019-dynein-delayed-job-queue, gitlab-2020-scale-sidekiq, shopify-2021-background-jobs, uber-2021-cadence-multi-tenant, grab-2024-membership-temporal, inngest-2023-durable-workflow-khong-can-queue, inngest-2024-queue-cong-bang, monzo-2024-queue-tren-kafka, airbnb-2026-skipper-workflow-engine, coinbase-2026-temporal-cloud, cloudflare-2026-workflows-v2]
---
# Job queue và workflow

## Bài toán
Việc nào không cần xong trước khi trả lời người dùng thì đẩy ra chạy nền. Bắt đầu chỉ cần một queue và vài worker. Rồi ba câu hỏi tới lần lượt:

- Worker chết giữa chừng thì job **mất, hay chạy hai lần**?
- Một job xấu hoặc một khách ồn ào có **chặn mọi job khác** không?
- Khi một việc gồm nhiều bước, kéo dài nhiều ngày, **ai nhớ đang ở bước nào**? Từ đây sinh ra workflow engine, hay còn gọi là durable execution.

## Diễn tiến theo thời gian
- **2016 · Netflix:** Conductor, orchestrator trung tâm thay cho các service tự gọi nhau qua pub/sub, vì không ai nhìn thấy trọn quy trình. [[netflix-2016-conductor-orchestrator]]
- **2016→2017 · Slack:** queue trên Redis đầy bộ nhớ thì lấy job ra cũng không được; đặt Kafka phía trước. [[slack-2017-scale-job-queue]]
- **2017 · Twilio:** mỗi người gửi một queue có rate limit, tự failover từng shard Redis. [[twilio-2017-ratequeue]]
- **2017→2018 · Jet:** workflow engine tự viết, side effect tách khỏi các step. [[jet-2018-order-management-workflow]]
- **2018→2022 · Netflix:** Timestone, priority queue chỉ giao mỗi message cho một worker. [[netflix-2022-timestone-priority-queue]]
- **2019 · Gusto:** job của worker chết được chạy lại trước tiên, nên một job độc giết hết worker. [[gusto-2019-sidekiq-poison-pill]]
- **2019 · Airbnb:** Dynein thay một Resque dùng chung bằng mỗi service một SQS queue. [[airbnb-2019-dynein-delayed-job-queue]]
- **2019→2020 · GitLab:** gom queue Sidekiq theo tính chất của job thay vì theo từng class. [[gitlab-2020-scale-sidekiq]]
- **2021 · Shopify:** job dài phải checkpoint, vì mỗi ngày deploy 40 lần. [[shopify-2021-background-jobs]]
- **2021 · Uber:** Cadence hạ ưu tiên khách ồn ào và tách họ sang queue ảo. [[uber-2021-cadence-multi-tenant]]
- **2022→2024 · Grab:** gói hội viên rời SQS, cron và Redis lock sang Temporal. [[grab-2024-membership-temporal]]
- **2023 · Inngest:** workflow engine là queue cộng với việc nhớ kết quả từng step. [[inngest-2023-durable-workflow-khong-can-queue]]
- **2024 · Inngest:** queue hai layer, worker xáo trộn thứ tự để không tranh nhau. [[inngest-2024-queue-cong-bang]]
- **2024 · Monzo:** ngữ nghĩa queue trên Kafka, message hỏng sang dead letter. [[monzo-2024-queue-tren-kafka]]
- **2026 · Airbnb:** Skipper, workflow engine nhúng trong service, dùng chính database của service. [[airbnb-2026-skipper-workflow-engine]]
- **2026 · Coinbase:** rời cluster Temporal dùng chung, vì batch của team này là p95 của team kia. [[coinbase-2026-temporal-cloud]]
- **2026 · Cloudflare:** Workflows V2 bỏ điểm điều phối duy nhất của mỗi tài khoản. [[cloudflare-2026-workflows-v2]]

## Các lựa chọn và đánh đổi
**Queue, hay workflow engine?**

| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Queue và worker | Đơn giản, ai cũng hiểu | Tự lo retry, trạng thái, thứ tự giữa các bước | [[shopify-2021-background-jobs]] |
| State machine trên queue | Dùng lại hạ tầng có sẵn | Làm cho đúng thì số trạng thái phình lên | [[grab-2024-membership-temporal]] |
| Engine có cluster riêng | Retry, timer, quan sát có sẵn; nhiều ngôn ngữ | Thêm một phụ thuộc mà mọi workflow dựa vào | [[grab-2024-membership-temporal]] [[coinbase-2026-temporal-cloud]] |
| Engine nhúng trong service | Không thêm thứ có thể chết | Một ngôn ngữ, khó đi xuyên service | [[airbnb-2026-skipper-workflow-engine]] |

**Worker chết thì job đi đâu?**

| Cách | Hệ quả | Nguồn |
|---|---|---|
| Chạy lại trước tiên | Job độc giết hết worker | [[gusto-2019-sidekiq-poison-pill]] |
| Về cuối queue thường | Queue chậm nhưng còn chạy | [[gusto-2019-sidekiq-poison-pill]] |
| Quá số lần thử thì sang dead letter | Queue thông; cần người xem | [[monzo-2024-queue-tren-kafka]] |

**Chia queue cho nhiều khách:** mỗi khách một queue [[inngest-2024-queue-cong-bang]] [[airbnb-2019-dynein-delayed-job-queue]], hoặc chung queue rồi chỉ tách khách quá ồn [[uber-2021-cadence-multi-tenant]].

## Quy tắc rút ra
1. **Coi như mọi job sẽ chạy hai lần.** Workflow engine cũng vậy: action chạy lại nếu chết trước khi checkpoint. [[shopify-2021-background-jobs]] [[airbnb-2026-skipper-workflow-engine]]
2. **Sinh idempotency key trước và lưu lại.** Sinh lại lúc retry thì coi như không có key. [[grab-2024-membership-temporal]]
3. **Không cho job vừa hỏng chen lên đầu.** [[gusto-2019-sidekiq-poison-pill]]
4. **Đừng dựa vào queue để thoát khỏi lúc queue đầy.** Lấy job ra cũng cần tài nguyên. [[slack-2017-scale-job-queue]]
5. **Giới hạn ở chỗ chạy, không chỉ ở chỗ nhận.** Timer hẹn cùng giờ không hiện ra ở API. [[uber-2021-cadence-multi-tenant]]
6. **Job dài phải dừng được.** [[shopify-2021-background-jobs]]
7. **Workflow kiểu replay phải deterministic, và phải có cách đổi phiên bản từ đầu.** [[airbnb-2026-skipper-workflow-engine]] [[jet-2018-order-management-workflow]]

## Câu hỏi mở
- Airbnb tránh cluster engine riêng vì sợ nó chết; Grab và Coinbase chấp nhận nó. Chưa có nguồn nào đo tần suất incident của hai cách.
- Bao nhiêu bước, kéo dài bao lâu thì nên bỏ queue để dùng workflow engine? Grab chuyển sau khi hỏng; chưa ai nêu một ngưỡng.
- Liên hệ: [[event-driven-va-message-queue]], [[idempotency-va-dedup]], [[cron-va-scheduling]], [[giao-dich-phan-tan]], [[multi-tenancy-va-co-lap-tenant]].
