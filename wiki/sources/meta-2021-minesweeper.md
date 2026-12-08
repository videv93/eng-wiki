---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-02-09 (trong URL); chi tiết trong paper \"Scalable statistical root cause analysis on app telemetry\" (arXiv 2020). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2021/02/09/developer-tools/minesweeper/"
tags: "Minesweeper, Root cause analysis, Bug report, Trace, Sequential pattern mining, PrefixSpan, Precision, Recall, F1-score, Regression"
concepts: ["xu-ly-su-co-va-on-call", "observability-va-monitoring"]
fulltext: true
---
# Minesweeper automates root cause analysis as a first-line defense against bugs (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2021/02/09/developer-tools/minesweeper/)

> Số liệu là "theo Facebook", năm 2021, từ đánh giá nội bộ trên bug report thật.

## Bối cảnh
- Một bug trên app có thể sinh nhiều triệu chứng khác nhau, và nhiều bug có thể xảy ra cùng lúc, nhất là sau khi ra version mới. On-call từng mất hàng giờ tới hàng ngày đọc tay error report để tìm pattern.

## Thay đổi chính
1. **Hệ thống error reporting** lưu kèm mỗi bug report chuỗi event người dùng làm trước khi gặp lỗi (trace).
2. **Minesweeper** chia trace thành nhóm test (có bug) và nhóm control (không có bug), rồi dùng PrefixSpan để trích sequential pattern: chuỗi event theo thứ tự, không cần liền nhau.
3. **Minesweeper** tính cho mỗi pattern precision (tỉ lệ trace chứa pattern thuộc nhóm test) và recall (tỉ lệ trace nhóm test chứa pattern), xếp hạng theo F1-score, và bỏ các pattern thừa giải thích cùng một nguyên nhân.
4. **Engineer** nhận danh sách pattern xếp hạng, ví dụ "b rồi c" là đáng nghi nhất, và đọc kỹ đúng đoạn đó.

## Vì sao
- So với nhóm control thì loại được event mà ai cũng làm; chỉ đếm pattern trong nhóm test sẽ đẩy lên các thao tác phổ biến chứ không phải nguyên nhân.
- Không gian pattern tăng theo tổ hợp, nên cần thuật toán sequential pattern mining hiệu quả như PrefixSpan để tránh bùng nổ hàm mũ khi một bug có hàng chục nghìn trace.
- Kết quả theo Facebook: phân tích hàng chục nghìn report trong vài phút, tìm đúng root cause khoảng 85%. Bài không nêu 15% còn lại sai theo kiểu nào hay chi phí chạy hệ thống.

## Bài học cho SWE
- Khi tìm nguyên nhân bug từ telemetry, so trace có lỗi với trace không lỗi và xếp pattern theo cả precision lẫn recall, vì chỉ đếm tần suất trong nhóm lỗi sẽ chọn nhầm hành vi phổ biến.

## Liên quan
- [[xu-ly-su-co-va-on-call]] · [[observability-va-monitoring]]
- [[meta-2020-health-compass-incident-tracker]] · [[meta-2020-hardware-remediation]]
