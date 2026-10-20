---
type: "source"
company: "Nubank"
year: 2024
year_note: "datePublished 2024-03-05 trong HTML."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://building.nubank.com.br/building-and-maintaining-internal-tools-for-ds-ml-teams-lessons-learned"
tags: "Internal tools, inner-source, library vs platform, internal product, evangelization, usage telemetry, examples as tests, consistency, semver, public API, Hyrum's law, sensible defaults, 80/20"
concepts: ["nen-tang-noi-bo-cho-service", "nen-tang-ml"]
fulltext: true
---
# Building and Maintaining Internal Tools for DS/ML teams: Lessons Learned

**[[nubank]] · 2024 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://building.nubank.com.br/building-and-maintaining-internal-tools-for-ds-ml-teams-lessons-learned)

> Bài kinh nghiệm, không mô tả một hệ cụ thể hay số liệu. `raw/` có đoạn mục lục lặp lại do trích xuất (bài thật khoảng 3.300 từ).

## Bối cảnh
- Nubank có nhiều công cụ nội bộ (inner-source) cho data scientist và ML engineer: thư viện, ứng dụng UI, CLI, nền tảng. Theo bài, công cụ chung giúp chuẩn hoá (đổi một bản thư viện là đổi khắp nơi, như logging và bảo mật), nhân rộng cải tiến của một team, giữ tri thức ngầm, giảm rủi ro.
- **Thư viện khác nền tảng:** thư viện cho chọn từng phần và kết hợp; nền tảng có chủ kiến, dùng thì dùng trọn, nên hợp để ép chuẩn chung.

## Thay đổi chính (các bài học)
- **Công cụ nội bộ là sản phẩm:** cần người có kỹ năng product, roadmap công khai, khảo sát định kỳ (ẩn danh, thang điểm để so theo thời gian, thêm 1–2 câu mở), kênh hỗ trợ (Slack lúc đầu, ticket khi đông). Theo tác giả khoảng 30% thành công đến từ hỗ trợ tốt.
- **Thuyết phục bằng giá trị, không bằng mệnh lệnh:** dự án thử do chính team làm, quy lợi ích ra giờ công và tiền.
- **Đo cách công cụ được dùng:** log số người dùng theo thời gian, tính năng nào được dùng, lỗi, người bỏ dùng, thời gian phản hồi, cộng khảo sát cho phần log không thấy.
- **Ví dụ là tài liệu tốt nhất:** tài liệu viết luôn tụt sau code; bộ ví dụ chính thức chạy như integration test trong CI thì không cũ được, và chặn thói chép code sai của nhau.
- **Nhất quán:** cùng tên cho cùng khái niệm, cùng thứ tự tham số, cùng cấu trúc thư mục, convention over configuration (nguyên tắc ít bất ngờ nhất).
- **Cẩn thận với phụ thuộc:** integration test giữ API công khai ổn định, semver từ đầu, ít thành phần public, tách API công khai khỏi phần cài đặt; theo Hyrum's law mọi hành vi quan sát được rồi sẽ bị phụ thuộc.
- **80/20:** việc phổ biến phải dễ, việc nâng cao phải làm được (cho kế thừa class để ghi đè, mặc định hợp lý); khi phải chọn, ưu tiên dễ dùng hơn code đẹp.

## Vì sao
- Theo Nubank, người dùng luôn tìm cách xong việc; công cụ không chỉnh được cho ca của họ thì họ bỏ, và mất người dùng khó lấy lại hơn trả nợ kỹ thuật.

## Bài học cho SWE
- Coi đội dùng nội bộ là khách hàng và đo hành vi của họ như đo sản phẩm.
- Biến ví dụ trong tài liệu thành test để tài liệu và API cùng được kiểm mỗi bản build.

## Liên quan
- [[nubank-2019-on-call-dung-chung]] · [[nubank-2022-alert-ml-realtime]] · [[nubank-2023-operational-excellence]]
- [[nen-tang-noi-bo-cho-service]] · [[nen-tang-ml]]
