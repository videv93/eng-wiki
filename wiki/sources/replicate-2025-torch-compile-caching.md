---
type: "source"
company: "Replicate"
year: 2025
year_note: "Năm theo sheet 'Tất cả bài'; ngày đăng 2025-09-08 theo danh sách bài của site (company-posts.json). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://replicate.com/blog/torch-compile-caching"
tags: "torch.compile, cache artifact, cold boot, container, GPU node, khoá theo version model, inference"
concepts: ["ha-tang-llm-inference", "cache-va-invalidation"]
fulltext: true
---
# Torch compile caching for inference speed

**[[replicate]] · 2025 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://replicate.com/blog/torch-compile-caching)

> Replicate là nền tảng chạy model qua API; số đo và nhận định về sản phẩm là "theo Replicate" (họ tự đo).

## Thay đổi chính
- `torch.compile` phải biên dịch lại mỗi lần container khởi động. Replicate **cache artifact biên dịch** theo version model, lưu gần node GPU.
- Theo Replicate, cold boot giảm 2–3 lần (flux-kontext-dev khoảng 120 giây còn 60).

## Bài học cho SWE
- Chi phí khởi động lặp lại ở mọi container thì cache theo version đầu vào.

## Liên quan
- [[nvidia-2026-dynamo-snapshot-khoi-dong-nhanh]] · [[replicate-2024-flux-nhanh-va-mo-nguon]]
- [[ha-tang-llm-inference]] · [[cache-va-invalidation]]
