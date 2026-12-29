---
type: "source"
company: "Slack"
year: 2022
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://slack.engineering/circuit-breakers/"
tags: "Circuit breaker, CI/CD, Cascading failure, Prometheus"
concepts: ["load-shedding-va-backpressure", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Circuit breaker ở orchestration layer cho CI/CD (Slack, 2022)

**[[slack]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://slack.engineering/circuit-breakers/)

> Theo Slack, 2022.

## Bối cảnh
Năm 2020, request CI/CD của Slack tăng khoảng 10% mỗi tháng. Git, Checkpoint (hệ điều phối), Jenkins và search cluster của CI thay nhau quá tải; scale một chỗ lại đẩy hỏng sang chỗ khác. Queue dài khiến kỹ sư bấm chạy lại cùng job, thành positive feedback loop.

## Thay đổi chính
Breaker đặt trong job system của Checkpoint, nơi mọi request tới các hệ khác đều đi qua:
1. Trước khi gửi việc, consumer hỏi breaker.
2. Breaker truy vấn health metric của dependency trên Prometheus qua Trickster, cache theo TTL.
3. Breaker mở thì job bị hoãn hoặc bỏ, và gửi cảnh báo vào Slack.
4. Dependency hồi thì breaker đóng, job hoãn chạy tiếp.

Đợt đầu bảo vệ orchestration: hoãn test khi queue hoặc môi trường test đầy, bỏ test của commit cũ trên branch và retry của suite hỏng liên tục. Đợt hai thêm breaker theo Flannel, Vitess và search.

## Vì sao
- Một điểm điều phối điều tiết được nhiều hệ, thay vì sửa từng client và service.
- Không cần half-open vì job system đã tự retry và kết quả truy vấn hết hạn theo TTL.
- Truy vấn metric lỗi thì giữ breaker đóng, để công cụ giám sát hỏng không chặn CI.

Breaker ban đầu chỉ báo vào Slack, chưa hoãn hay bỏ gì, để đội kiểm hiểu biết về vấn đề trước.

## Kết quả và cái giá
Theo Slack (2022), không còn incident dây chuyền trong công cụ nội bộ suốt hai năm. Người dùng phải chịu test bị hoãn hoặc bỏ; metric thời gian tới khi có kết quả test vẫn đi ngang vì nhiều test đó trước đây sẽ flaky.

## Bài học cho SWE
- Khi nhiều hệ nội bộ quá tải dây chuyền thì đặt điều tiết ở nơi điều phối việc (vì đó là chỗ còn hoãn được).
- Khi thêm breaker dựa trên metric thì cho chạy ở chế độ chỉ báo trước (vì ngưỡng sai sẽ chặn oan).

## Liên quan
- [[load-shedding-va-backpressure]] · [[ci-va-build-quy-mo-lon]]
