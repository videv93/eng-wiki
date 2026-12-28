---
type: "source"
company: "Monzo"
year: 2024
year_note: "Ngày đăng 2024-09-18 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://monzo.com/blog/we-built-a-better-system-for-scheduling-cron-jobs"
tags: "Cron, Kubernetes CronJob, Developer experience, Code generation"
concepts: ["cron-va-scheduling", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Monzo thay Kubernetes CronJob bằng một cron service (Monzo, 2024)

**[[monzo]] · 2024 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://monzo.com/blog/we-built-a-better-system-for-scheduling-cron-jobs)

> Theo Monzo, 2024.

## Bối cảnh
Cron ở Monzo chỉ làm một việc: gọi một endpoint của service theo giờ. Ban đầu mỗi cron là một container chạy suốt, rồi là Kubernetes CronJob, tức dựng cả một pod chỉ để gửi **một request**.

Khó chịu hơn là cách dùng:
- CronJob chạy theo UTC. Muốn 15:30 giờ Anh quanh năm thì phải chạy mỗi giờ rồi tự kiểm.
- Cron tạo hay chạy lỗi thì không ai biết; mỗi team tự viết cảnh báo.

## Thay đổi chính
1. Kỹ sư khai báo cron bằng Go, ngay trong service mà nó gọi, có timezone, timeout và có gọi on-call khi lỗi hay không.
2. Mỗi lần deploy, service gửi toàn bộ khai báo cho **cron service**, nơi thêm, sửa hoặc xoá cho khớp.
3. Mỗi 60 giây cron service tìm cron đến hạn và gọi endpoint.
4. Lỗi thì báo chủ cron, và vẫn đặt lịch lần sau.

## Vì sao
- **Tránh dồn đầu giờ:** crontab `*/10` làm mọi cron cùng chạy ở phút 10, 20. Lựa chọn `OncePerDuration` tính từ lúc tạo cron, nên các cron tự rải ra.
- **Đăng ký lại ở mọi lần deploy:** thêm một mặc định mới thì mọi cron nhận nó dần theo deploy, không phải nhờ từng team.
- Cron gọi endpoint bình thường, nên việc do cron khởi động chạy giống mọi request khác.

## Cái giá
Độ chính xác bị giới hạn ở nhịp 60 giây. Bài không nêu số cron, chi phí tiết kiệm, hay cách cron service tránh chạy trùng khi có nhiều bản.

## Bài học cho SWE
- Khi cron chỉ gọi một endpoint thì đừng dựng container cho nó (vì phần khởi động tốn hơn phần việc).
- Khi cho đặt lịch theo chu kỳ thì tính từ lúc tạo (vì lịch theo đồng hồ dồn mọi việc vào cùng một phút).

## Liên quan
- [[cron-va-scheduling]] · [[nen-tang-noi-bo-cho-service]]
- [[quora-2013-distributed-cron]] (cũng đưa lịch vào một nơi trung tâm)
