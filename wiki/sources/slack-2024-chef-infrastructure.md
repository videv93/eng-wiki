---
type: "source"
company: "Slack"
year: 2024
year_note: "Năm 2024 theo sheet và định dạng phiên bản cookbook ví dụ trong bài (20240809...)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://slack.engineering/advancing-our-chef-infrastructure/"
tags: "Chef, Cookbook versioning, Sharded Chef stacks, Route53 weighted CNAME, Consul service discovery, Nebula, Chef search, Chef Librarian, Promotion, Blast radius"
concepts: ["deploy-va-release-an-toan", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Advancing Our Chef Infrastructure

**[[slack]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://slack.engineering/advancing-our-chef-infrastructure/)

> Phần 1 của chuỗi ba bài về hạ tầng EC2 của Slack: phần 2 [[slack-2025-chef-an-toan]] · phần 3 [[slack-2026-shipyard-ec2]].

## Bối cảnh
- Slack quản lý **hàng chục nghìn instance EC2** (Vitess, worker Kubernetes, nhiều thành phần ứng dụng), đa số Ubuntu, một phần Amazon Linux, cấu hình bằng Chef.
- Thời đầu: **một stack Chef** (EC2 + ALB + RDS + OpenSearch), scale lên và ra theo nhu cầu; ba môi trường Sandbox, Dev, Prod trên cùng stack. Cookbook nội bộ upload đè cùng phiên bản, nên **mọi môi trường nhận thay đổi cùng lúc** mỗi giờ: một thay đổi hỏng có thể làm hỏng mọi lần chạy Chef và mọi lần dựng máy mới; stack Chef là shared point of failure.

## Thay đổi chính
- **Nhiều stack Chef (shard):** instance mới hỏi một bản ghi CNAME có trọng số của Route53 để được gán vào một stack; tách hẳn stack dev và prod. Stack nào hỏng thì dồn máy mới sang stack còn lại.
- **Hệ quả của việc shard:**
  - *Tìm hàng xóm:* cookbook dùng Chef search (ví dụ node có role X ở region Y), nay chỉ thấy node trong một stack. Chuyển sang đăng ký service vào **Consul**; nhưng gọi Consul phải qua network overlay Nebula, mà Nebula lại do Chef cấu hình (vòng phụ thuộc), nên logic tra cứu phải chạy trong `ruby_block` ở pha converge (kèm `lazy`), không ở pha compile.
  - *Chef làm inventory:* nhiều công cụ dùng Chef làm kho thông tin node; viết **Shearch** (chạy query trên mọi shard rồi gộp) và **Gnife** (thay `knife`), sửa nhiều công cụ nội bộ.
  - *Upload cookbook:* chạy nhiều bản DishPig (mỗi stack một), fan-out qua SNS → nhiều SQS; message tới lệch giờ làm các stack có phiên bản cookbook khác nhau.
- **Chef Librarian:** mỗi lần merge, GitHub Actions đóng tarball cả repo, đặt phiên bản `YYYYMMDD.TIMESTAMP.0`, đẩy S3; Librarian upload phiên bản mới lên mọi stack nhưng chưa môi trường nào dùng. API cập nhật một môi trường lên một phiên bản, hoặc theo môi trường khác; trạng thái lưu DynamoDB; giao diện xem commit nào ở đâu; app Slack báo người viết khi thay đổi của họ được promote.
- **Promote theo lịch có chặn:** một CronJob Kubernetes promote sandbox → dev → prod, nhưng trước đó kiểm một key trong S3; khi thấy lỗi ở sandbox/dev, on-call engineer đặt key để chặn (hiện làm tay, mục tiêu là tự động theo metric). Role không có phiên bản nên rút gần hết logic khỏi role.

## Vì sao
- Một stack và một phiên bản cho mọi môi trường nghĩa là mọi thay đổi có vùng ảnh hưởng toàn hạ tầng; phiên bản hoá artifact là điều kiện để promote từng bước ([[deploy-va-release-an-toan]]).

## Bài học cho SWE
- Hệ quản lý cấu hình cũng là hệ production cần shard và cần đường promote, không chỉ ứng dụng.
- Shard một hệ thường làm vỡ các công dụng phụ của nó (ở đây là inventory và service discovery); kiểm kê ai đang dựa vào nó.
- Upload phiên bản bất biến lên mọi nơi trước, rồi chỉ đổi con trỏ môi trường; có công tắc chặn promote ([[tu-dong-hoa-van-hanh]]).

## Liên quan
- [[slack-2025-chef-an-toan]] · [[slack-2026-shipyard-ec2]] · [[slack-2023-migrate-imdsv2]] · [[slack-2020-vitess]]
- [[deploy-va-release-an-toan]] · [[tu-dong-hoa-van-hanh]]
