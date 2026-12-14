---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-07-23 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/07/23/security/policy-zones-meta-purpose-limitation-batch-processing-systems/"
tags: "Policy Zones, Information flow control, Purpose limitation, Governable data annotation, Data warehouse, Label creep, PAI"
concepts: ["bao-mat-ha-tang-va-secret", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Policy Zones: purpose limitation trong batch processing (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/07/23/security/policy-zones-meta-purpose-limitation-batch-processing-systems/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Meta cần bảo đảm dữ liệu chỉ dùng đúng mục đích (purpose limitation) trong data warehouse exabyte phục vụ AI training và analytics. Trước Policy Zones, Meta dùng ACL và tách dữ liệu vật lý thô thành các nhóm dataset mỗi nhóm một mục đích.
- Cách đó chạy được ở quy mô nhỏ nhưng tốn công audit từng asset thường xuyên khi có hàng triệu dataset phụ thuộc lẫn nhau.

## Thay đổi chính
Policy Zones là kiểm soát **information flow** (IFC) theo dõi và áp chính sách khi dữ liệu được xử lý và chuyển đi, không chỉ lúc truy cập:
1. Logger gắn một **governable data annotation** (GDA), ví dụ `MESSAGING_DATA`, mô tả hạn chế của dữ liệu.
2. Hạ tầng yêu cầu asset downstream (ví dụ category Scribe rồi table trong warehouse) mang cùng annotation; processor chỉ được đọc dataset có GDA nếu hạ tầng đã kiểm tra.
3. Flow được theo dõi ở mức chi tiết: hạn chế của output ít nhất bằng nguồn dùng để tạo ra nó.
4. Có cơ chế chống "label creep" và mỗi policy hoạt động độc lập vì các team rollout ở giai đoạn khác nhau.
Quy mô theo Meta: hàng triệu dataset, hàng chục triệu data flow mỗi ngày trên hàng trăm nghìn query khác nhau, hàng nghìn tỉ lần kiểm tra consent mỗi giờ, hàng trăm yêu cầu chính sách cho một flow.

## Vì sao
- Bài nêu thách thức và cách xử lý: tách dữ liệu vật lý thô khó làm vì dependency chằng chịt, nên dùng theo dõi flow chi tiết; gán nhãn quá thận trọng (label creep), vì mỗi lần truy cập tình cờ dữ liệu bị giới hạn khiến mọi dataset dẫn xuất bị giới hạn theo, nên cần cách ngăn lan nhãn khi truy cập không thật sự dùng.
- Mỗi policy cần chủ sở hữu và kiểm soát độc lập.
- Cái giá: bài không nêu chi phí hiệu năng của việc kiểm tra mỗi flow; compartmentalize vật lý vẫn tốn nhiều tài nguyên.

## Bài học cho SWE
- Khi dữ liệu bị giới hạn mục đích lan qua nhiều job dẫn xuất, theo dõi flow ở mức column hoặc dataset thay cho tách vật lý (vì tách vật lý cần audit liên tục và không scale với dependency dày).
- Khi áp nhiều policy khác nhau, cho từng policy chạy và rollout độc lập (vì các team ở giai đoạn khác nhau).

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2025-data-lineage-privacy-flows]] · [[meta-2025-data-understanding-pai]] · [[meta-2019-scribe]]
