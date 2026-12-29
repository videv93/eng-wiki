---
type: "source"
company: "Airbnb"
year: 2026
year_note: "Ngày 29/4/2026 theo metadata của trang."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://airbnb.tech/infrastructure/skipper-building-airbnbs-embedded-workflow-engine/"
tags: "Durable execution, Workflow engine, Checkpoint, Replay, Compensation"
concepts: ["job-queue-va-workflow", "giao-dich-phan-tan", "idempotency-va-dedup", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Skipper: workflow engine là một thư viện, không phải một cluster (Airbnb, 2026)

**[[airbnb]] · 2026 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://airbnb.tech/infrastructure/skipper-building-airbnbs-embedded-workflow-engine/)

> Số liệu là theo Airbnb, 2026.

## Bối cảnh
Một yêu cầu bồi thường ở Airbnb đi qua nhiều bước, có thể kéo dài nhiều ngày. Server chết giữa chừng thì sao? Mỗi team tự giải bằng queue, cron và script đối soát. Kết quả là không có chỗ nào trong code đọc được trọn quy trình, và mỗi team lại gặp đúng những lỗi cũ về idempotency.

Engine có cluster riêng thì chín, nhưng với service Tier 0, thêm một phụ thuộc như vậy là không chấp nhận được: cluster chết thì mọi workflow đứng. Dịch vụ của cloud cũng vướng điểm đó.

## Thay đổi chính
Skipper là **thư viện** Java/Kotlin, chạy trong service và lưu vào database service đang dùng. **Workflow** mô tả thứ tự các bước, **action** làm việc có side effect.

1. Workflow bắt đầu: ghi một dòng, và hẹn sẵn một task kiểm tra về sau.
2. Các action chạy như lời gọi hàm bình thường ngay trong process. Kết quả được checkpoint theo lô.
3. Chạy trọn vẹn thì task kiểm tra tới giờ, thấy xong rồi, và bị bỏ.
4. Process chết thì khi hết lease, scheduler nhặt workflow lên và **chạy lại từ đầu**. Action đã xong trả ngay kết quả cũ.

Nhờ vậy lúc bình thường chỉ tốn vài lần ghi database. Engine có cluster riêng thì mỗi bước phải đi về qua network.

Khi cần chờ, như chờ người duyệt, workflow lưu state rồi ngủ, không giữ tài nguyên. Khi một bước hỏng hẳn, Skipper gọi các hàm bù trừ theo thứ tự ngược.

Skipper lưu thẳng state hiện tại, không lưu lịch sử event. Chạy nhẹ hơn, nhưng khó truy vết hơn.

## Kết quả
Hơn một năm trên production, hơn 15 use case, đỉnh 10.000 workflow mỗi giây trên DynamoDB.

## Cái giá
- Workflow phải deterministic: giờ, random, gọi API đều phải nằm trong action.
- Action có thể chạy hai lần nếu chết trước khi checkpoint, nên vẫn phải idempotent.
- **Sửa một workflow đang có lượt chạy dở** là chỗ đau nhất. Phải tạo phiên bản mới, chuyển dần sang, rồi bỏ bản cũ.
- Log lúc chạy lại trông như chạy lần đầu, debug dễ nhầm.
- Nhiều ngôn ngữ hoặc nhiều service trong một workflow thì Airbnb khuyên dùng engine riêng.

## Bài học cho SWE
- Khi service quan trọng nhất cần durable execution thì xét loại nhúng (vì nó không thêm thứ gì có thể chết).
- Khi chọn engine kiểu replay thì tính trước cách đổi phiên bản (vì code mới phải chạy được với lượt cũ).

## Liên quan
- [[job-queue-va-workflow]] · [[giao-dich-phan-tan]] · [[idempotency-va-dedup]] · [[nen-tang-noi-bo-cho-service]]
- [[grab-2024-membership-temporal]] · [[airbnb-2019-dynein-delayed-job-queue]] · [[inngest-2023-durable-workflow-khong-can-queue]]
