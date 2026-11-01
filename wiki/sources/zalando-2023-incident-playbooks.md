---
type: "source"
company: "Zalando"
year: 2023
year_note: "Tháng 1/2023 trong URL."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.zalando.com/posts/2023/01/how-we-manage-our-1200-incident-playbooks.html"
tags: "Incident playbook, Graceful degradation, Cyber Week, On-call, Docs as code, CODEOWNERS"
concepts: ["xu-ly-su-co-va-on-call", "load-shedding-va-backpressure"]
fulltext: true
---
# How we manage our 1200 incident playbooks

**[[zalando]] · 2023 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.zalando.com/posts/2023/01/how-we-manage-our-1200-incident-playbooks.html)

## Bối cảnh
- Zalando gom playbook incident về một chỗ vào **9/2019**, khi chuẩn bị Cyber Week. Đến 2023: hơn **1.200 playbook**, cho **850+ application** thuộc diện trực, **100+ team on-call** (khoảng 1,41 playbook/app, 12/team). Số playbook tăng vọt mỗi quý 3 (chuẩn bị Cyber Week).

## Thay đổi chính
- **Playbook là thủ tục khẩn cấp được duyệt trước** bởi Business Owner của tính năng, dùng khi cơ chế resilience sẵn có (circuit breaker…) không đủ. Thường là **cố ý làm xấu trải nghiệm** để cứu hệ. Vì đã được duyệt, on-call engineer làm luôn, không phải xin quyết định giữa incident.
- Mỗi playbook ghi: **điều kiện kích hoạt**, **tác động kinh doanh**, **tác động vận hành**, **thời gian phục hồi**, các bước. Thường bao **cả một hệ vài microservice**, vì nhìn rộng thì có nhiều cách giảm thiểu hơn.
- Ví dụ:
  - **Trang danh mục:** tắt lần lượt nguồn dữ liệu (teaser, sản phẩm tài trợ, outfit) để giảm tải backend và Elasticsearch, **xếp theo tác động kinh doanh thấp nhất trước**. Một ca tối Cyber Week, một nửa team điều tra latency khó chẩn đoán, nửa kia chạy liền mấy playbook để giảm tác động.
  - **Monitoring ZMON:** pre-scale cho Cyber Week làm lượng metric tăng nhiều lần, Cassandra sau KairosDB quá tải. Chia metric thành **ba tầng quan trọng**; khi quá tải chỉ nhận tầng 1, giảm **40%** tải TSDB (thời gian phục hồi 2 phút sau khi đổi cấu hình).
- **Quản lý như code:** site mkdocs, thư mục sinh theo team trên OpsGenie; ban đầu 3 người review, sau chuyển sang **CODEOWNERS** theo phòng ban; template pull request có checklist. Sinh thêm file JSON metadata (application, **ngày hết hạn**) để nối vào quy trình review application; app từ một mức quan trọng trở lên **bắt buộc có playbook**.
- Playbook được review trong team trực, chia sẻ khi bàn giao ca, **diễn tập trong game day**.

## Vì sao
- Theo Zalando: quyết định khó (hy sinh tính năng nào) nên làm lúc bình tĩnh và có người chịu trách nhiệm kinh doanh; giữa incident chỉ thực thi.
- Giữ markdown trong repo dù dữ liệu có cấu trúc không lý tưởng, vì **review chéo team qua pull request** là lợi thế chính.
- Viết playbook buộc engineer nghĩ trước kịch bản quá tải và hỏng, dẫn tới sửa thiết kế để dễ can thiệp hơn. "Dùng đủ thường thì nên tự động hoá."

## Bài học cho SWE
- Chuẩn bị sẵn các nút "giảm cấp có kiểm soát", xếp theo chi phí kinh doanh ([[load-shedding-va-backpressure]]).
- Duyệt trước quyết định đánh đổi để on-call engineer không phải chờ ai ([[xu-ly-su-co-va-on-call]]).
- Playbook có ngày hết hạn và được nối vào quy trình review, nếu không nó sẽ cũ.

## Liên quan
- [[zalando-2021-parallel-run]] · [[zalando-2024-autoscale-elasticsearch]] (cùng công ty, Elasticsearch)
- [[booking-2017-incidents-day-after]] · [[dropbox-2021-incident-management]]
- [[xu-ly-su-co-va-on-call]] · [[load-shedding-va-backpressure]]
