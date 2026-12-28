---
type: "source"
company: "Airbnb"
year: 2026
year_note: "Năm theo sheet 'Tất cả bài'. Ngoài Roadmap đọc."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://airbnb.tech/infrastructure/safeguarding-dynamic-configuration-changes-at-scale/"
tags: "dynamic configuration, Sitar, config as code, Git workflow, schema validation, staged rollout, fast rollback, control plane tách data plane, agent sidecar, local cache, last known good, emergency flow, multi-tenant"
concepts: ["deploy-va-release-an-toan", "feature-flag-va-dynamic-config"]
fulltext: true
---
# Safeguarding Dynamic Configuration Changes at Scale

**[[airbnb]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://airbnb.tech/infrastructure/safeguarding-dynamic-configuration-changes-at-scale/)

> Bài tổng quan kiến trúc, ít số liệu. Phần tiếp về sidecar giao config: [[airbnb-2026-sitar-agent-sidecar-config]].

## Bối cảnh
- Dynamic config cho đổi hành vi lúc chạy mà không deploy lại: mở form địa chỉ cho một vùng mới, siết luật phân quyền, chỉnh timeout khi dependency chậm. Nhanh cho iterate và xử lý incident, nhưng một thay đổi xấu gây hồi quy hoặc incident.

## Thay đổi chính
- **Kỳ vọng với nền tảng config** (theo Airbnb): trải nghiệm liền mạch định nghĩa → review → test → rollout; mọi thay đổi được kiểm, review, rollout dần, có chủ và phân quyền; **config là code** (version, review, audit) nhưng vẫn động lúc chạy; nền tảng high availability; test được trong môi trường cô lập (local, canary); mỗi tenant tự chọn trigger, guardrail, chiến lược rollout (theo AWS zone, theo phần trăm pod Kubernetes); xử lý incident nhanh có audit và cho biết cái gì đổi, ai bị ảnh hưởng, khi nào, ai đổi.
- **Sitar có bốn phần:** lớp cho developer (mặc định **Git**: PR, review, merge; portal web cho admin và cập nhật khẩn), **control plane** (schema, quyền sở hữu, ACL, quyết định rollout: môi trường nào, zone nào, bao nhiêu phần trăm pod, tiến thế nào, rollback thế nào; định tuyến config đang thử tới một lát subscriber), **data plane** (lưu, là source of truth của giá trị và version, phân phối nhanh và nhất quán), **agent sidecar + client library** trong service.
- **Chọn GitHub** vì đã có team vận hành GitHub Enterprise, dùng lại CI/CD, reviewer bắt buộc và lịch sử sẵn có. Config cùng chủ đề gom thành tenant với chủ, test riêng và pipeline CD riêng.
- **Staged rollout:** merge xong thì đẩy tới phạm vi nhỏ, đánh giá ở mỗi bậc, báo tác giả khi thấy hồi quy, rollback nhanh.
- **Tách "quyết định" khỏi "giao hàng":** đổi chính sách rollout không đụng storage/phân phối và ngược lại.
- **Cache local ở phía service:** sidecar định kỳ kéo config đã đăng ký về đĩa, client đọc từ cache; backend sập thì service chạy tiếp bằng **giá trị tốt cuối cùng**.
- **Đường khẩn cấp** qua portal bỏ qua CI/CD thường nhưng vẫn audit đầy đủ; công cụ observability gắn sự kiện config để tìm thay đổi thủ phạm.

## Vì sao
- Config thay đổi hành vi production nhanh như code nhưng thường thiếu quy trình của code; nền tảng chung áp guardrail mà vẫn để team giữ cách làm của mình.

## Bài học cho SWE
- Thay đổi config là deploy: cần review, rollout theo bậc và rollback như code.
- Có đường khẩn cấp có chủ đích (nhanh, audit) thì người ta không phải đi đường tắt không ai thấy.
- Đọc config từ cache local với giá trị tốt cuối cùng biến incident của hệ config thành "không đổi được config" thay vì "service chết".

## Liên quan
- [[deploy-va-release-an-toan]]
- [[feature-flag-va-dynamic-config]]
- Phần tiếp: [[airbnb-2026-sitar-agent-sidecar-config]]
