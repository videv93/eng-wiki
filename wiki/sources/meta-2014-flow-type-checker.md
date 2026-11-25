---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-11-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2014/11/18/web/flow-a-new-static-type-checker-for-javascript/"
tags: "Flow, JavaScript, Static typing, Type inference, Incremental type checking, Persistent server, OCaml, React"
concepts: ["doi-ngon-ngu-va-runtime", "kien-truc-frontend"]
fulltext: true
---
# Flow, a new static type checker for JavaScript (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2014/11/18/web/flow-a-new-static-type-checker-for-javascript/)

> Theo Facebook, 2014: bài ra mắt bản đầu của Flow, nhận định so sánh với TypeScript là của Facebook. Về sau Stripe và Yelp rời Flow sang TypeScript: [[stripe-2022-migrate-typescript]], [[yelp-2026-flow-sang-typescript]].

## Bối cảnh
- Codebase JavaScript của Facebook rất lớn. Không có static typing nên bug khó tìm (crash ở xa root cause) và refactor rủi ro vì không biết hết dependency.
- Type system đơn giản không mô tả đủ các idiom của JavaScript; codebase lớn thì type check phải nhanh để không phá vòng sửa–chạy.

## Thay đổi chính
- **Inference là mặc định.** Flow dùng data-flow và control-flow analysis kiểu compiler để suy kiểu, nên bắt được lỗi (ví dụ nhân số với chuỗi) mà không cần annotation. Check là opt-in theo file; code nhiều reflection (framework) thì đánh dấu tin cậy hoặc dùng `any`; có weak mode cho code cũ, coi chỗ không annotate là `any`.
- **null/undefined tách khỏi kiểu thường:** phải dùng *maybe* type và guard bằng check; Flow hiểu check động để thu hẹp kiểu. Union type cũng phải guard.
- **Scale:** check từng module riêng, dựa vào kiểu ở ranh giới module (có thể yêu cầu annotation ở đó). Một persistent server chạy nền giữ thông tin cả codebase, check lại incremental các file đổi và file bị ảnh hưởng khi save, đổi hay rebase branch, nên khi hỏi lỗi là có ngay. Kiến trúc này dùng chung công nghệ với Hack.
- Hỗ trợ một phần ES6, module CommonJS, JSX và `PropTypes` của React. Viết chủ yếu bằng OCaml, open source.

## Vì sao
- Giả định của Flow: phần lớn JavaScript ngầm có kiểu tĩnh (kiểu nằm trong đầu developer). Theo Facebook, type system giả định ngược lại (code là động, developer tự khai báo chỗ nào có kiểu) bắt được ít lỗi hơn với cùng công sức. Bài không nêu số lỗi bắt được hay độ phủ trên codebase Facebook.

## Bài học cho SWE
- Khi đưa type checking vào codebase dynamic lớn, chọn công cụ suy kiểu được và cho opt-in theo file, vì bắt annotation toàn bộ trước khi có lợi ích là rào cản lớn nhất.
- Khi tool phân tích phải chạy trên hàng triệu dòng code, giữ trạng thái trong một server chạy nền và check incremental theo ranh giới module, vì phân tích lại cả codebase mỗi lần sẽ phá vòng sửa–chạy.

## Liên quan
- [[doi-ngon-ngu-va-runtime]] · [[kien-truc-frontend]]
- [[stripe-2022-migrate-typescript]] · [[yelp-2026-flow-sang-typescript]] · [[meta-2013-watchman]]
