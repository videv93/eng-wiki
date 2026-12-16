---
type: "source"
company: "Meta"
year: 2024
year_note: "Bài đăng 2024-12-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2024/12/18/ios/how-we-think-about-threads-ios-performance/"
tags: "Threads, iOS, %FIRE, TTNC, cPSR, SLATE, Boundary test, Drafts, GraphQL, Swift concurrency"
concepts: ["thu-nghiem-ab-va-experimentation", "observability-va-monitoring"]
fulltext: true
---
# How we think about Threads' iOS performance (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/12/18/ios/how-we-think-about-threads-ios-performance/)

> Số liệu là theo Meta, năm 2024.

## Bối cảnh
- Threads ra mắt 2023 và đạt 100 triệu user trong năm ngày; đến thời điểm bài có hơn 300 triệu user mỗi tháng và hơn một trăm contributor. Team iOS phải giữ app nhanh, ít crash trên mọi loại máy và network trong lúc user và đội ngũ tăng nhanh.

## Thay đổi chính
Team Performance định nghĩa ba metric chính rồi dùng chúng để chọn việc:
1. **%FIRE**: phần trăm user có trải nghiệm render ảnh gây khó chịu, cảnh báo khi image loading regress (client lẫn backend).
2. **TTNC** (time-to-network content): thời gian hiện feed mới, cá nhân hoá, không tính post cache. Binary size có ngưỡng; commit vượt ngưỡng bị chặn merge. Binary nhỏ bằng một phần tư Instagram, build non-incremental nhanh gấp hai.
3. **cPSR** (creation-publish success rate): tỉ lệ publish thành công, đo riêng text, ảnh, video.
Đầu 2024, team chạy **boundary test**: cố ý chèn latency vào profile, conversation view và activity cho một phần nhỏ user để đo tác động. Bản đo navigation latency là công cụ **SLATE**, tự đặt marker khi dùng component UI chung. Từ đó có hai quyết định: dùng SLATE so REST với GraphQL trên màn hình danh sách follower rồi chuyển endpoint mới sang GraphQL, và làm Drafts để tăng độ bền khi publish.

## Vì sao
- Boundary test cho thấy user iOS ít chịu latency: chèn càng nhiều thì họ mở app ít hơn và ở lại ngắn hơn, đọc ít post và đăng ít hơn; ví dụ chèn 0,19/0,54/0,53 giây (activity/conversation/profile) khi in-app navigation làm daily active user giảm 0,54%. Vì vậy cải thiện navigation latency đáng đầu tư.
- GraphQL: Threads thừa hưởng network stack REST của Instagram. Team bọc API thành protocol Swift với hai provider (REST, GraphQL), chạy song song rồi so p95 bằng SLATE; kết quả gần như bằng nhau nên họ tự tin dùng GraphQL cho mọi endpoint mới.
- Drafts đo bằng bug report: nhóm có Drafts có ít hơn 26% số người báo lỗi liên quan đến đăng bài. Một lần Threads ngừng hoạt động ngắn do bug nghiêm trọng, usage của Drafts tăng vọt, xác nhận giá trị.
- Drafts lại làm storage tăng vì ảnh chọn từ PHPickerViewController chỉ có quyền đọc tạm, phải copy vào thư mục riêng của Drafts, và media copy chưa được dọn hết.
- Cái giá: Drafts không tăng trực tiếp cPSR (đo trong một session), nên hiệu quả phải suy từ bug report; hạ tầng đo thêm công sức (logging phân biệt cold launch và in-app).

## Bài học cho SWE
- Khi chưa biết nên tối ưu chỗ nào, chạy boundary test (cố ý làm chậm) để đo độ nhạy của user trước khi đầu tư (vì cải thiện và làm chậm gần đối xứng nên suy ra được giá trị của cải thiện).
- Khi đổi network stack, bọc API sau một protocol và chạy hai implementation song song với cùng marker đo (vì so latency end-to-end trên traffic thật thay cho đoán).

## Liên quan
- [[thu-nghiem-ab-va-experimentation]] · [[observability-va-monitoring]]
- [[meta-2023-ha-tang-threads]] · [[meta-2015-graphql]] · [[meta-2018-mobilelab]]
