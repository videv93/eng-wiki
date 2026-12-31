---
type: "source"
company: "Inngest"
year: 2024
year_note: "Ngày trong metadata: 2024-01-22."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.inngest.com/blog/building-the-inngest-queue-pt-i-fairness-multi-tenancy"
tags: "Multi-tenant queue, Fairness, Contention, Weighted shuffle"
concepts: ["multi-tenancy-va-co-lap-tenant", "event-driven-va-message-queue", "job-queue-va-workflow"]
fulltext: true
---
# Queue công bằng cho nhiều tenant: mỗi function một queue, worker tự đi tìm việc (Inngest, 2024)

**[[inngest]] · 2024 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://www.inngest.com/blog/building-the-inngest-queue-pt-i-fairness-multi-tenancy)

> Theo Inngest, nhà cung cấp nền tảng durable execution, 2024. Phần đầu của một loạt bài, không có số đo hiệu năng.

## Bối cảnh
Inngest chạy function cho hàng nghìn khách. Mỗi nhánh code của khách lại deploy một bộ function riêng, nên function sinh ra và mất đi liên tục.

Trong một queue chung, khách A đẩy 5.000 job thì job duy nhất của khách B phải chờ hết. Chia ngẫu nhiên ra vài queue chỉ làm chuyện đó hiếm hơn. Tự xếp lại job từ bên ngoài thì tăng latency mà vẫn không công bằng.

## Vì sao worker kiểu cũ không hợp
Worker thường phải khai báo trước nó nghe queue nào. Mỗi function một queue thì cứ có function mới là phải khởi động lại worker, có thể mỗi giây một lần. Gán cứng function cho worker cũng không được, vì worker có thể chết bất cứ lúc nào.

## Thiết kế hai layer
1. Mỗi function có queue riêng.
2. Một queue cấp cao hơn giữ, cho từng function, thời điểm của job sớm nhất.
3. Mọi worker đều đọc queue cấp cao để biết function nào đang có việc.
4. Worker **xáo trộn** danh sách đó theo trọng số: job chờ lâu, năng lực còn lại, gói trả phí.
5. Worker giành quyền trên queue của một function rồi mới chạy job.

## Vì sao phải xáo trộn
Danh sách ở bước 3 xếp theo thời gian, nên 100 worker sẽ thấy cùng một thứ tự và cùng lao vào function đầu tiên. Vừa tranh chấp, vừa bỏ quên các function sau. Xáo trộn làm mỗi worker đi một hướng, còn trọng số giữ cho việc cũ vẫn thường được làm trước.

Vì queue gần như không tốn gì để tạo, giới hạn concurrency cho từng function cũng làm được bằng queue ảo.

## Cái giá
Inngest phải tự xây queue từ đầu. Thứ tự giữa các function không còn chặt, và tranh chấp chỉ được giảm chứ không hết ("almost contention-free"). Bài không nêu số đo latency hay mức công bằng đạt được.

## Bài học cho SWE
- Khi một queue phục vụ nhiều khách thì chia queue theo khách và thêm một danh sách "ai đang có việc" (vì worker không thể đăng ký trước mọi queue).
- Khi nhiều worker cùng đọc một danh sách ưu tiên thì thêm ngẫu nhiên có trọng số (vì thứ tự giống nhau khiến chúng giành cùng một việc).

## Liên quan
- [[job-queue-va-workflow]]
- [[multi-tenancy-va-co-lap-tenant]] · [[event-driven-va-message-queue]]
- [[inngest-2024-queue-retrospective-thang-10]] (incident của chính queue này) · [[atlassian-2026-events-rail-webhook]] (công bằng giữa tenant ở nhiều lớp)
