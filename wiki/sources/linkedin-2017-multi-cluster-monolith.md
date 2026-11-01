---
type: "source"
company: "LinkedIn"
year: 2017
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki   # sheet "Roadmap đọc" không có stage/difficulty
roadmap: "1. Bức tranh tổng thể"
url: "https://engineering.linkedin.com/blog/2017/11/improving-resiliency-and-stability-of-a-large-scale-api"
tags: "Monolith, Fault isolation, Deploy"
concepts: ["monolith-va-microservices", "do-tin-cay-va-multi-region", "hot-partition-va-thundering-herd"]
fulltext: true
---
# Improving Resiliency and Stability of a Large-scale Monolithic API Service

**[[linkedin]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.linkedin.com/blog/2017/11/improving-resiliency-and-stability-of-a-large-scale-api)

## Bối cảnh
- **Voyager-API**: API layer cho web và mobile của LinkedIn, ra đời từ chiến lược "mobile-first". Hai nguyên tắc thiết kế:
  - *cross-platform*: mọi nền tảng dùng chung endpoint;
  - *all-encompassing*: **một service cho mọi product vertical** (mỗi vertical là một nhóm tính năng do một team sở hữu).
- Lợi ích: tái dùng code và schema, không phải phối hợp phiên bản; hơn 400 kỹ sư lặp nhanh.
- 2017: 500+ triệu thành viên, deploy 3 lần/ngày, gọi gần **300 service phía dưới**. Trong một năm có thêm hàng trăm endpoint, user tăng hơn 25%.
- **Vấn đề:** mọi instance phục vụ mọi endpoint, nên **một endpoint hỏng** (bug, hoặc service phía dưới chậm) tăng tải trên mọi instance và làm chậm, thậm chí tắc cả API. Kết quả là incident một phần thường xuyên, deploy bị hoãn.
- **Các cách đã thử, chưa đủ:**
  - scale ngang tới mức chưa từng có (tốn phần cứng, không bền);
  - timeout (service phía dưới không có SLA nên phải đặt timeout cao, mất tác dụng);
  - tối ưu bộ nhớ và GC của JVM.

## Thay đổi chính
- **Chẩn đoán (theo LinkedIn):** nguyên tắc "một monolith" được áp dụng quá đà, **lan cả sang kiến trúc deploy**. Họ không tách thành microservice (dự án lớn, tốn công, có thể giảm năng suất, cần công cụ mới).
- **Multi-clustering:** chia tập endpoint theo vertical **mà không đổi code**; mỗi phần được route tới một cluster server riêng, **mỗi server chạy nguyên bản monolith**.
- **Quy trình cho từng vertical:**
  - runbook và lịch mẫu cho team infra, SRE, team vertical;
  - build sinh thêm một deployable mang tên vertical, với config kế thừa config chung;
  - ước lượng cỡ cluster = QPS tối đa khi failover colo × 1,2 / QPS tối đa mỗi host. Thực tế sai từ 30–300%, nên phải đo lại;
  - chuyển traffic nội bộ (Rest.li D2) trước, rồi tăng dần HTTP. Khi đủ tải để làm quá tải ít nhất 3 server thì **rút dần server để đo QPS thật mỗi host**; không lên 100% trước khi chỉnh lại tài nguyên theo số đo.

## Kết quả
- **Fault isolation:** có lúc một cluster sập vì incident backend mà linkedin.com vẫn chạy.
- Capacity planning theo từng vertical (năng lực mỗi host giữa các vertical chênh nhau đáng kể).
- Log tách theo vertical; hệ thống so sánh hiệu năng giữa hai bản deploy (EKG) chạy theo từng vertical, nên endpoint ít traffic không bị endpoint nhiều traffic che mất.
- **Fan-out trung bình tới service phía dưới giảm còn 35%** so với một cluster chung. Chỉnh được quota truy vấn tới backend và cấu hình bảo mật theo vertical.

## Bài học cho SWE
- **Monolith về code ≠ monolith về deploy.** Có thể giữ một codebase nhưng chạy nhiều cluster riêng theo vùng tính năng, đây là bulkhead ở mức deploy. Đường giữa, giống tinh thần modular monolith của Shopify ([[shopify-2019-modular-monolith]]).
- Chia theo **ranh giới sở hữu đã có** (vertical) thì việc tách dễ và khớp với tổ chức.
- Ước lượng dung lượng chỉ là điểm bắt đầu; đo bằng traffic thật trước khi lên 100%.

## Liên quan
- [[monolith-va-microservices]]
- [[do-tin-cay-va-multi-region]]
- [[hot-partition-va-thundering-herd]]
