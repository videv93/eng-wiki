---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày trong URL: 2025/12/19."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/12/19/data-infrastructure/drp-metas-root-cause-analysis-platform-at-scale/"
tags: "Root cause analysis, MTTR, On-call, Playbook as code, Analyzer, Anomaly detection, Alerting, Automation"
concepts: ["xu-ly-su-co-va-on-call", "tu-dong-hoa-van-hanh", "observability-va-monitoring"]
fulltext: true
---
# DrP: Meta's Root Cause Analysis Platform at Scale

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2025/12/19/data-infrastructure/drp-metas-root-cause-analysis-platform-at-scale/)

> Bài tóm tắt một paper (arXiv 2512.04250). Chủ yếu mô tả nền tảng, ít chi tiết thiết kế; số liệu MTTR là của Meta, ghi "theo Meta". Phần định hướng "AI-native" chỉ nhắc ngắn.

## Bối cảnh
- Theo Meta, điều tra incident bằng tay ở hệ lớn dựa vào **playbook cũ và script tự viết**, kéo dài downtime và làm on-call engineer mệt.

## Thay đổi chính
- **DrP**: nền tảng để **viết playbook điều tra thành code** (gọi là *analyzer*) bằng một SDK có sẵn thư viện truy cập dữ liệu và thuật toán cô lập vấn đề: phát hiện bất thường, cô lập sự kiện, tương quan time-series, phân tích theo chiều (dimension analysis).
- Quy trình viết: liệt kê bước điều tra → sinh khung analyzer → code cây quyết định → **nối analyzer** để phân tích service phụ thuộc → xuất kết quả dạng chữ và dạng máy đọc. Analyzer qua code review, có **backtest tự động** gắn vào review.
- Chạy: tích hợp với alert và công cụ incident management, **tự chạy khi alert bắn** nên on-call engineer có kết quả ngay; backend có queue, worker pool, runtime chung hoặc cô lập.
- Hậu xử lý: gắn kết quả vào alert, tự tạo task hoặc pull request khắc phục; *DrP Insights* định kỳ xếp hạng nguyên nhân alert hay gặp nhất để chọn việc cải thiện reliability.
- Quy mô theo Meta (2025): hơn **300 team**, khoảng **2.000 analyzer**, **50.000 lần phân tích/ngày**, chạy production hơn năm năm; MTTR giảm **20–80%**.

## Bài học cho SWE
- Playbook viết bằng chữ cũ đi nhanh; viết thành code thì review, test (backtest trên incident cũ) và tái sử dụng được ([[tu-dong-hoa-van-hanh]]).
- Chạy chẩn đoán **ngay khi alert bắn** chuyển phần đầu của điều tra từ người sang máy, rút ngắn khoảng từ phát hiện tới chẩn đoán ([[xu-ly-su-co-va-on-call]]).
- Dữ liệu observability có giá trị khi có người hỏi nó đúng câu; analyzer là cách lưu lại câu hỏi đúng ([[observability-va-monitoring]]).

## Liên quan
- Cùng công ty: [[meta-2025-tien-hoa-ha-tang]] · [[meta-2026-migrate-data-ingestion]]
- [[xu-ly-su-co-va-on-call]] · [[tu-dong-hoa-van-hanh]] · [[observability-va-monitoring]] · [[zalando-2023-incident-playbooks]]
