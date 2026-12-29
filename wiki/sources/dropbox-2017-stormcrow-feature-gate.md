---
type: "source"
company: "Dropbox"
year: 2017
year_note: "Ngày đăng 2017-03-06 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://dropbox.tech/infrastructure/introducing-stormcrow"
tags: "Feature gate, Targeting, Hive, Config push, Static analysis"
concepts: ["feature-flag-va-dynamic-config", "deploy-va-release-an-toan"]
fulltext: true
---
# Stormcrow: feature gate cho mọi hệ thống ở Dropbox (Dropbox, 2017)

**[[dropbox]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://dropbox.tech/infrastructure/introducing-stormcrow)

> Theo Dropbox, 2017.

## Bối cảnh
Push code lên web server của Dropbox mất hàng giờ, ra bản desktop hay mobile còn lâu hơn. Họ cần chỉnh sản phẩm gần như tức thì, từ hạ tầng tới A/B test. Stormcrow đưa một thay đổi ra production trong 10 phút.

## Cách hoạt động
Mỗi feature là một danh sách nhóm người dùng, khớp nhóm nào trước thì lấy tỉ lệ variant của nhóm đó. Việc gán **không lưu state**: hash user ID với một seed, nên hai feature cùng seed chia user giống nhau.

Nhóm có thể định nghĩa bằng:
- Thuộc tính tính ngay trong code, ví dụ email.
- Query trên warehouse Hive, xuất ra production mỗi ngày. Diễn đạt được nhiều hơn nhưng dữ liệu chỉ mới theo ngày.
- Các nhóm khác, để không chép luật.

## Đưa config tới server
Database là lựa chọn hiển nhiên nhưng bị loại: mỗi trang kiểm rất nhiều gate, và database thành single point of failure dù có cache. Dropbox **đẩy một file JSON** tới mọi server; một thread nền nạp lại khi file đổi. App desktop và mobile hỏi backend theo lô.

## Điều học được
- **Đừng làm I/O trong hệ gate.** Ai đó viết một thuộc tính gọi database cho nhu cầu nhỏ, người khác dùng lại nó ở chỗ traffic lớn và đè sập hệ yếu. Nơi gọi nên truyền sẵn dữ liệu vào. Dropbox thừa nhận chưa bỏ được hết I/O.
- **Gate không nằm trong version control,** nên cần lịch sử sửa đổi, kể cả thay đổi gián tiếp qua nhóm cha.
- Tool phân tích code tìm mọi chỗ dùng một gate, nhắc owner về gate đã bỏ, và báo khi unit test chạy variant khác variant phổ biến ở production.

## Cái giá
Bài không nêu số gate, traffic hay một incident do gate gây ra.

## Bài học cho SWE
- Khi đọc flag trong request path thì đọc từ bản cục bộ (vì hệ flag sập không được kéo sản phẩm theo).
- Khi cho phép targeting tuỳ ý thì chặn I/O trong điều kiện (vì sửa flag sẽ âm thầm đổi tải).

## Liên quan
- [[feature-flag-va-dynamic-config]] · [[deploy-va-release-an-toan]]
- [[grab-2018-feature-toggle-sdk]] (cùng cách đọc cục bộ)
