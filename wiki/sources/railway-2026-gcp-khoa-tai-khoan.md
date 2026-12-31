---
type: "source"
company: "Railway"
year: 2026
year_note: "Incident ngày 19–20/5/2026, theo nội dung bài."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.railway.com/p/incident-report-may-19-2026-gcp-account-outage"
tags: "GCP, Control plane, Route cache, Vendor dependency"
concepts: ["su-co-va-postmortem", "do-tin-cay-va-multi-region", "cache-va-invalidation"]
fulltext: true
---
# Google Cloud khoá tài khoản, và cache định tuyến hết hạn kéo sập cả phần không ở GCP (Railway, 2026)

**[[railway]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://blog.railway.com/p/incident-report-may-19-2026-gcp-account-outage)

> Mô tả là theo Railway, 2026, gồm cả nhận định rằng GCP khoá nhầm.

## Bối cảnh
Railway chạy workload trên máy riêng, AWS và GCP, nối thành vòng có dự phòng. Dashboard, API và database của họ ở GCP. Ngày 19/5/2026, một hành động tự động của Google khoá tài khoản production.

## Điều gì xảy ra
1. Mọi thứ trên GCP tắt. Dashboard và API trả 503.
2. Workload trên máy riêng và AWS vẫn chạy, vì edge proxy còn **cache bảng định tuyến**.
3. Bảng đó chỉ được nạp từ một API đặt ở GCP. Khoảng 22:35 cache bắt đầu hết hạn, và mọi region trả 404 dù workload còn sống.
4. Google mở lại tài khoản sớm, lúc 22:29. Nhưng đĩa, máy và network phải khôi phục riêng, tới 01:38 edge mới chạy lại.
5. Queue deploy bị dồn nên phải mở từ từ. GitHub lại rate limit Railway, vì cache đã mất và request retry dồn dập, nên đăng nhập và build bị chặn thêm.

Tổng cộng khoảng 8 giờ.

## Vì sao có dự phòng mà vẫn sập
Control plane của network chạy nhiều zone và đã được thử mất máy. Nhưng mọi zone nằm trong **một tài khoản của một nhà cung cấp**. Vòng network còn nguyên, chỉ là không ai cho nó biết workload ở đâu.

## Sửa lâu dài
Railway bỏ phụ thuộc này để edge tìm được workload khi mất bất kỳ cloud nào, trải database quorum sang AWS và máy riêng, và đưa GCP ra khỏi hot path, chỉ giữ làm dự phòng.

Bài không nêu tỉ lệ khách ở từng cloud hay chi phí của kiến trúc mới.

## Bài học cho SWE
- Khi cache che một control plane thì quyết định trước nó làm gì lúc không nạp lại được (vì để hết hạn đã biến lỗi của một cloud thành lỗi toàn hệ).
- Khi vẽ miền lỗi thì tính cả tài khoản và nhà cung cấp (vì nhiều zone không giúp gì khi tài khoản bị khoá).

## Liên quan
- [[su-co-va-postmortem]] · [[do-tin-cay-va-multi-region]] · [[cache-va-invalidation]]
- [[railway-2026-su-co-us-east]] · [[cloudflare-2023-su-co-control-plane]]
