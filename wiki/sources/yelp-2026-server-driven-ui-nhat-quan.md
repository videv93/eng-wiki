---
type: "source"
company: "Yelp"
year: 2026
year_note: "Ngày \"Apr 22, 2026\" trên trang."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://engineeringblog.yelp.com/2026/04/keeping-server-driven-ui-consistent-across-platforms.html"
tags: "Server-driven UI, Design system, Code generation, Versioning, Backward compatibility, Python, Kotlin, Swift, TypeScript"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# How Yelp Keeps Server-Driven UI Consistent Across Four Platforms

**[[yelp]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineeringblog.yelp.com/2026/04/keeping-server-driven-ui-consistent-across-platforms.html)

## Bối cảnh
- Yelp có hai app (Yelp, Yelp for Business) trên Web, iOS, Android: sáu biến thể. Design system Cookbook giữ component (nút, màu…) nhất quán giữa ba nền tảng, do đội Design Systems bảo trì.
- CHAOS là framework server-driven UI (SDUI) của Yelp (bài 2024): backend Python trả về mô tả giao diện, client vẽ. Trước CHAOS, mỗi team tự làm SDUI riêng; cùng một cái nút mà hai giải pháp đặt tên thuộc tính, cách xử lý action, giá trị kích thước khác nhau. Backend thành nền tảng thứ tư cần Cookbook.

## Thay đổi chính
- **Konbini:** mỗi component có một định nghĩa interface bằng JSON (tên, version, tham số và kiểu, chủ sở hữu). Push vào repo `component_interfaces` thì Jenkins sinh và phát hành bốn thư viện: Kotlin (Android), Swift (iOS), Python (backend, để serialize), TypeScript (Web). Vì sinh từ một nguồn, tên tham số giữa backend và client không thể lệch.
- **Token** (màu, icon, gradient, shadow) serialize thành tên kèm `raw_value`, nằm ở repo riêng do designer quản lý.
- **Tương thích ngược theo spec:** mỗi client có một spec file liệt kê mọi component nó hỗ trợ kèm version; spec có số version, đổi gì cũng phải tăng. Client gửi ngữ cảnh như `android@23.0`; backend tra spec đó để biết được gửi version nào của từng component.
- **Breaking change** (ví dụ `text` từ String sang FormattedText) thì tăng major (`0.8` → `1.0`) và Konbini sinh sẵn hàm `migrate` rỗng để backport bản mới về bản cũ; mặc định hàm này báo lỗi "không hỗ trợ backport", Yelp khuyên viết logic thật để giữ view chạy được trên nhiều app cũ hơn. Backend gọi `migrate` khi spec của client thấp hơn.

## Vì sao
- App mobile phiên bản cũ sống rất lâu; SDUI đẩy giao diện từ server nên mọi thay đổi component phải còn đọc được bởi app đã phát hành. Gom định nghĩa về một nguồn sinh code thay cho quy ước giữa các team.

## Bài học cho SWE
- Hợp đồng giữa server và nhiều client nên là định nghĩa máy đọc được, sinh ra code cho mọi bên, không phải tài liệu.
- Server biết client hỗ trợ gì (spec + version gửi kèm request) thì server chịu trách nhiệm hạ cấp dữ liệu, thay vì bắt client cũ hiểu cái mới.
- Breaking change cần một đường chuyển đổi được viết ra (backport), không chỉ một số version.

## Liên quan
- [[kien-truc-frontend]]
- [[yelp-2026-graphql-codegen]] · [[wix-2015-petri-ab-testing]] (client cũ gặp loại dữ liệu mới) · [[tinder-2019-phoenix-experimentation-phan-2]] (manifest kiểu cho remote config)
