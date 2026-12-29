---
type: "source"
company: "Shopify"
year: 2021
year_note: "Ngày đăng 2021-06-10 (datePublished); trang được bổ sung link sự kiện 29/9/2021."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://shopify.engineering/managing-pii-shopify-scale"
tags: "PII, Tokenization, Pseudonymisation, Schema registry, Kafka, Data warehouse"
concepts: ["data-retention-va-xoa-du-lieu", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Xoá PII ở Shopify: xoá một mapping thay vì xoá trong warehouse (Shopify, 2021)

**[[shopify]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/managing-pii-shopify-scale)

> Theo Shopify, 2021.

## Bối cảnh
Data warehouse của Shopify nhận hàng chục tỉ event mỗi ngày. Khi một khách mua yêu cầu xoá dữ liệu, PII của họ có thể nằm rải trong nhiều dataset. Gốc khó khăn là event **không có schema bảo đảm**, nên không biết cột nào chứa PII và của ai.

## Thay đổi chính
Mỗi event có schema ghi kèm version, owner và **privacy context**: trường nào nhạy cảm, chủ thể là ai, xử lý thế nào. Trên đường vào warehouse:
1. Scrubber chặn event trên Kafka và lấy schema tương ứng.
2. Trường chỉ cần giá trị thống kê thì bị che: IP mất nửa sau nhưng thêm quốc gia, user agent chỉ còn họ thiết bị và version chính.
3. Trường cần tra ngược thì Scrubber gửi sang **vault** để đổi lấy token ngẫu nhiên.
4. Event chỉ còn token quay lại Kafka rồi vào warehouse.

Vault giữ mapping (chủ thể, merchant, token, PII). Cùng một người ở cùng một shop luôn ra cùng token, nên vẫn đếm và join được; khác shop thì khác token, nên xoá ở shop này không đụng shop kia.

**Xoá một người là xoá các dòng mapping của họ.** Token trong warehouse thành chuỗi vô nghĩa, không phải sửa gì ở đó.

## Vì sao
Xoá trong vault mất chưa tới một giây, còn sửa một warehouse cỡ petabyte rất chậm và tốn. Vault giữ hơn 500 tỉ mapping (khoảng 200 TB), mỗi ngày xoá hàng chục tới hàng trăm triệu.

## Cái giá
Dữ liệu cũ là phần đắt nhất: dựng lại khoảng 100 dataset, hàng chục petabyte, mất chừng ba năm với 94 người tham gia. Để team khác theo, Shopify làm event có schema thành đường dễ nhất, còn event tự do phải qua nhiều lớp duyệt. Bài không nêu cách bảo vệ vault hay điều gì xảy ra khi vault ngừng.

## Bài học cho SWE
- Khi PII sẽ được chép đi nhiều nơi thì đổi nó thành token trước lần chép đầu tiên (vì sau đó chỉ còn một chỗ phải xoá).
- Khi thiết kế token thì chọn phạm vi trùng với phạm vi của yêu cầu xoá (vì token chung cho mọi shop sẽ không xoá riêng được).

## Liên quan
- [[data-retention-va-xoa-du-lieu]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2019-off-facebook-activity]] (cùng ý tưởng, ngắt mapping thay cho xoá dòng)
