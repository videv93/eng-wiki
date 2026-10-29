---
type: "source"
company: "Zillow"
year: 2023
year_note: "datePublished 2023-12-28 trên zillow.com/news/. Blog zillow.com/tech/ đã chuyển sang zillow.com/news/, site chặn crawler (PerimeterX) và Wayback không có bản đọc được; đọc toàn văn qua trình duyệt 2026-10-21."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.zillow.com/news/sharing-mobile-application-code-across-platforms-with-kotlin-multiplatform-mobile-for-graphql-queries/"
tags: "Kotlin Multiplatform Mobile, shared GraphQL queries, Apollo, separate KMM repo, commit-hash snapshot versions, auto semantic version on merge, iOS umbrella framework, Premier Agent app"
concepts: ["kien-truc-frontend"]
fulltext: false
read_via: browser
---
# Sharing Mobile Application Code Across Platforms with Kotlin Multiplatform Mobile for GraphQL Queries

**[[zillow]] · 2023 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://www.zillow.com/news/sharing-mobile-application-code-across-platforms-with-kotlin-multiplatform-mobile-for-graphql-queries/)

## Bối cảnh
- App Premier Agent (cho môi giới) có bản iOS và Android viết riêng: code gần giống nhau viết hai lần, bug do hai bên khác nhau. Query GraphQL được viết lại ở cả hai nền tảng và đã gây bug (lộ ra khi viết UI test với mock server).

## Thay đổi chính
- Chọn **Kotlin Multiplatform Mobile** cho phần dùng chung, bắt đầu bằng **query GraphQL** và Apollo client; tách query thành module theo tính năng, schema ở module core; plugin Gradle riêng cấu hình Apollo cho từng module.
- KMM nằm ở **repo riêng**, app tham chiếu như dependency bên ngoài. Dev publish bản tạm theo **commit hash** để thử trên nhánh app.
- Vấp phải:
  - Sửa song song trên nhánh release và nhánh chính làm schema trong repo KMM lỗi thời khi merge; quy ước tránh làm song song trên cùng nội dung GraphQL.
  - Version theo commit hash không có thứ tự, hai dev ghi đè nhau không biết bản nào mới hơn; đổi sang **tự tăng semantic version mỗi lần merge vào main**.
  - iOS không gọi được code dùng chung nằm rải ở nhiều artifact; tạo một artifact "umbrella" gộp mọi module cho iOS, Android vẫn dùng từng artifact.
- Kết quả: không còn bug do query lệch giữa hai nền tảng; bớt được hàng chục merge request đôi. Hướng tới chia sẻ thêm tầng domain, thận trọng với UI dùng chung (Compose Multiplatform còn thử nghiệm, rủi ro phụ thuộc Apple).

## Vì sao
- Chia sẻ phần ít phụ thuộc nền tảng nhất (network layer/dữ liệu) trước, nơi lệch hai bên gây bug thật ([[kien-truc-frontend]]).

## Bài học cho SWE
- Code dùng chung ở repo riêng cần quy tắc version có thứ tự, không thì không ai biết đang dùng bản nào.
- Đi từng bước nhỏ khi chia sẻ code đa nền tảng; giữ lối lui.

## Liên quan
- [[zillow-2019-federated-graphql]] · [[zillow-2024-koios-server-driven-ui]]
- [[kien-truc-frontend]]
