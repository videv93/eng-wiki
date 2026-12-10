---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-09-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2018/09/13/developer-tools/finding-and-fixing-software-bugs-automatically-with-sapfix-and-sapienz/"
tags: "SapFix, Sapienz, Automated program repair, Search-based testing, Infer, Patch template, Mutation, Phabricator, Human review"
concepts: ["kiem-thu-do-tin-cay", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# SapFix và Sapienz: tự tìm lỗi và đề xuất bản vá (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/09/13/developer-tools/finding-and-fixing-software-bugs-automatically-with-sapfix-and-sapienz/)

> Theo Facebook, 2018. Số liệu là theo bài. Sapienz chạy ở Facebook từ 9/2017.

## Bối cảnh
- SapFix là proof of concept: tự sinh bản vá cho bug mà Sapienz tìm ra trong app Android trước khi tới production, rồi đề xuất cho engineer duyệt.
- Theo bài, Sapienz kiểm app Facebook, Instagram, Workplace, Messenger trên Android, khoảng ba phần tư báo cáo dẫn tới fix của developer.

## Thay đổi chính
1. Sapienz cùng Infer (static analysis) khoanh vùng code gây crash.
2. SapFix chọn chiến lược: revert toàn bộ hoặc một phần commit gây bug; hoặc dùng template sửa lỗi thu thập từ các fix của người; nếu template không khớp thì sửa theo mutation trên AST của câu lệnh gây crash.
3. Với mỗi bản vá, SapFix kiểm: lỗi compile, crash còn không, crash mới. Dùng test của developer và test của Sapienz, tách khỏi codebase chính.
4. Bản qua kiểm tra gửi cho reviewer; hệ thống land bản được chấp nhận và dọn các bản còn lại.

## Vì sao
- SapFix không tự deploy: engineer luôn xác nhận fix có nên deploy không.
- Từ 8/2018, SapFix đã sinh bản vá được reviewer chấp nhận và đưa lên production, chưa ở quy mô của Sapienz. Bài không nêu số bản vá.

## Bài học cho SWE
- Khi tự động sửa lỗi thì giữ người duyệt trước deploy và tự kiểm compile, crash còn hay không, crash mới (vì bản vá do máy sinh vẫn có thể gây lỗi mới).

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2017-one-world-test-resources]]
