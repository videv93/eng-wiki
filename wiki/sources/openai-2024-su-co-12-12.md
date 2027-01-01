---
type: "source"
company: "OpenAI"
year: 2024
year_note: "Incident ngày 11/12/2024 (PST); write-up trên status.openai.com."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://status.openai.com/incidents/ctrsv3lwd797/write-up"
tags: "Postmortem, Kubernetes control plane, Telemetry service, API server quá tải, DNS service discovery, DNS cache, Phased rollout, Lock-out, Break-glass, Data plane/control plane coupling"
concepts: ["su-co-va-postmortem", "deploy-va-release-an-toan", "hot-partition-va-thundering-herd", "kiem-thu-do-tin-cay", "dns-va-network"]
fulltext: true
---
# API, ChatGPT & Sora Facing Issues (incident write-up)

**[[openai]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://status.openai.com/incidents/ctrsv3lwd797/write-up)

## Chuyện gì đã xảy ra
- 11/12/2024, từ 15:16 tới 19:38 (PST), **mọi dịch vụ** của OpenAI (API, ChatGPT, Sora) suy giảm nặng hoặc ngừng hẳn.
- OpenAI chạy hàng trăm cluster Kubernetes. Lúc 15:12 họ deploy một **service telemetry mới** để thu metric chi tiết của control plane, như một phần nỗ lực tăng độ tin cậy. Cấu hình của nó khiến **mọi node** trong cluster chạy các thao tác API Kubernetes nặng, có chi phí **tăng theo kích thước cluster**; hàng nghìn node cùng làm thì API server sập, control plane của phần lớn cluster lớn ngừng.
- Data plane chạy được khá độc lập với control plane, **nhưng DNS thì cần control plane**: service không tìm được nhau.

## Vì sao lọt qua
- Đã thử trên một cluster staging, không thấy vấn đề: lỗi chỉ xuất hiện ở cluster vượt một kích thước nhất định.
- Trước deploy họ chỉ đánh giá CPU/bộ nhớ của chính service telemetry ở mọi cluster, **không đánh giá tải lên API server**; quy trình rollout theo dõi sức khoẻ service nhưng không theo dõi đủ sức khoẻ cluster.
- **DNS cache** trên từng node trả bản ghi cũ nhưng còn dùng được trong khoảng 20 phút, nên lỗi hiện ra chậm và rollout kịp phủ mọi cluster (14:51–15:20). Khi cache hết hạn, tải dồn vào DNS làm tệ thêm.

## Khôi phục
- Phát hiện vài phút trước khi khách bị ảnh hưởng, nhưng muốn gỡ service phải vào control plane, mà control plane đang quá tải (**bị lock ngoài**). Ba hướng song song: thu nhỏ cluster (giảm tổng tải API), chặn network tới API quản trị (ngăn request đắt mới), tăng tài nguyên API server. Cluster đầu hồi lúc 16:36; dời traffic sang cluster khoẻ; vài cluster vẫn kẹt vì nhiều service cùng tải tài nguyên lúc khởi động và phải can thiệp tay.

## Thay đổi sau incident
- Rollout theo pha cho **mọi thay đổi cấu hình hạ tầng**, theo dõi cả sức khoẻ cluster (kể cả control plane).
- Fault injection: kiểm data plane sống được lâu hơn khi không có control plane; cố ý rollout thay đổi xấu để kiểm việc phát hiện và rollback.
- Cơ chế **break-glass** để luôn vào được API server.
- Tách data plane khỏi control plane (service discovery không phụ thuộc DNS của Kubernetes).
- Khôi phục nhanh hơn: cache và rate limit động cho tài nguyên cần lúc khởi động cluster, diễn tập thay nguyên một cluster.

## Bài học cho SWE
- Công cụ quan sát cũng là một thay đổi có thể làm sập hệ thống; tác dụng phụ của nó tỉ lệ với quy mô cluster, nên staging nhỏ không bắt được.
- Cache che lỗi thì cũng che tín hiệu dừng rollout.
- Đường sửa lỗi không được phụ thuộc vào chính thành phần đang hỏng.

## Liên quan
- [[kiem-thu-do-tin-cay]]
- [[dns-va-network]]
- [[openai-2021-kubernetes-7500-node]] (API server và etcd là bottleneck ở cluster lớn) · [[openai-2023-su-co-chatgpt-20-3]]
- [[su-co-va-postmortem]] · [[deploy-va-release-an-toan]] · [[hot-partition-va-thundering-herd]]
