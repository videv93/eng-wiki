---
type: "source"
company: "Zalando"
year: 2023
year_note: "Ngày đăng 2023-04-13 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.zalando.com/posts/2023/04/how-sboms-change-the-dependency-game.html"
tags: "SBOM, Dependency, CVE, License, Data lake, Docker image"
concepts: ["supply-chain-va-lo-hong"]
fulltext: true
---
# Zalando đưa SBOM của mọi ứng dụng vào data lake (Zalando, 2023)

**[[zalando]] · 2023 · 3. Quy mô lớn · Độ khó: Cơ bản** — [bài gốc](https://engineering.zalando.com/posts/2023/04/how-sboms-change-the-dependency-game.html)

> Theo Zalando, 2023. Bài không nêu số phút hay số ứng dụng cho một lần vá cụ thể.

## Bối cảnh
Zalando có hàng nghìn microservice. Khi log4j hay spring có lỗ hổng nặng, câu đầu tiên là ứng dụng nào đang dùng, và phải trả lời trong vài phút. Bot mở pull request nâng version giúp từng repo, nhưng không cho ai thấy toàn cảnh.

## Cách làm
1. Mỗi ứng dụng được deploy có một SBOM lấy từ **container image**: package của OS, thư viện, version, license.
2. Dữ liệu đã làm sạch vào data lake, kỹ sư nào cũng query được.
3. Metadata của image cho biết team sở hữu, nên thông báo tới đúng người.
4. Với đợt vá lớn như log4j, họ soạn sẵn thay đổi cho từng loại file build, tự mở pull request ở mọi repo và theo dõi tiến độ tập trung.

## Dữ liệu cho thấy gì
- Ứng dụng JavaScript có số dependency gấp **5–10 lần** Java; Python ít nhất.
- Một số ứng dụng Java kéo cả AWS SDK hơn 200 MB trong khi chỉ cần vài module.
- Một version cũ của thư viện nội bộ lại **tăng** số người dùng dù đã có ba bản mới hơn. Zalando đoán do template tạo ứng dụng mới chưa được cập nhật.

## Vì sao
Lấy từ image đang deploy thì thấy cả package của OS, và biết đúng thứ đang chạy.

## Cái giá
SBOM có thể thiếu mà không báo. Vài team gộp mọi thư viện vào một uber-jar, làm mất metadata, nên SBOM không thấy thư viện Java nào.

## Bài học cho SWE
- Khi dùng SBOM để tìm ứng dụng bị ảnh hưởng thì kiểm trước ứng dụng nào có SBOM rỗng bất thường (vì "không thấy" dễ bị đọc thành "không dính").

## Liên quan
- [[supply-chain-va-lo-hong]]
- [[shopify-2022-dependency-confusion]] (đếm ứng dụng dính lỗi bằng cron job trong CI)
