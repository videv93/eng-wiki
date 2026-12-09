---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-08-15 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2019/08/15/security/zoncolan/"
tags: "Zoncolan, Static analysis, Abstract interpretation, Taint analysis, Source and sink, Hack, CSRF, Bug bounty, Code review, Security engineering"
concepts: ["bao-mat-ha-tang-va-secret", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Zoncolan: How Facebook uses static analysis to detect and prevent security issues (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2019/08/15/security/zoncolan/)

> Theo Facebook, 2019. Số liệu là theo bài (năm 2018).

## Bối cảnh
- Codebase web của Facebook có hơn 100 triệu dòng Hack và đổi hàng nghìn lần mỗi ngày (2019); security engineer không đọc kịp bằng tay.
- Dự án bắt đầu vài năm trước bài, từ việc xem lại hàng trăm báo cáo lỗ hổng cũ (gồm bug bounty) để chọn lớp issue hợp với static analysis.

## Thay đổi chính
Zoncolan là tool static analysis do security engineer và nhóm chuyên gia static analysis cùng xây:
1. Zoncolan dựng control-flow graph và call graph, rồi tính summary hành vi từng hàm bằng abstract interpretation: không chạy code mà chỉ ghi thuộc tính liên quan tới luồng thông tin nguy hiểm, và xét cả hai nhánh của mỗi `if`.
2. Rule gồm source (nơi dữ liệu user-controlled vào) và sink (nơi dữ liệu không được tới). Khi thấy luồng khớp rule, Zoncolan cảnh báo kèm trace đầy đủ từ source tới sink.
3. Security engineer kiểm kết quả ban đầu của rule mới; rule đủ chính xác thì vào danh sách chính và chạy trên mọi thay đổi code.
4. Ví dụ từ chương trình Whitehat: `action` của form có CSRF token bị đổi sang endpoint facebook.com khác bằng path traversal, vì URL nối bằng string thay vì URI builder. Zoncolan truy vết từ `getRequest('username')` tới `fb-form::action` mà không cần người đọc.

Kết quả: phân tích toàn codebase dưới 30 phút từ cold start; năm 2018 Zoncolan giúp tìm và triage hơn 1.100 issue mức "significant" trở lên. 46% được báo thẳng cho tác giả code (thường trước khi land), 33% do security on-call triage trước khi land, 21% báo cho security engineer ngoài on-call, thường sau khi land.

## Vì sao
- Rule đóng gói kiến thức của một lớp lỗi: chạy trên mọi diff để chặn tái phát, và là tài liệu giúp engineer sau, có thể dẫn tới sửa library, framework để loại cả lớp lỗi.
- Static analysis xét mọi path cùng lúc, còn một test chỉ đi một path; thay cho việc grep hay đọc tay (bài ước lượng hàng tuần ở mức tốt nhất).
- Theo Facebook, thành công đến từ signal-to-noise cao, nhanh, mở rộng được và ít false negative nhờ chỉ chọn lớp issue hợp với phân tích tĩnh.

## Cái giá
Bài nói Zoncolan không bắt được mọi issue, chỉ những lớp phù hợp, và không nêu tỉ lệ false positive.

## Bài học cho SWE
- Khi lỗ hổng từ bounty hay postmortem thuộc một lớp lặp lại thì mã hoá thành rule source→sink chạy trên mọi diff (vì rule chặn tái phát và dạy engineer sau).
- Khi thêm rule mới thì cho security engineer duyệt kết quả đầu rồi mới đưa vào danh sách chạy mọi change (vì rule chưa chính xác làm noise).

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2017-finding-inter-procedural-bugs-at-scale-w]] · [[meta-2020-pysa]]
