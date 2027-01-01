---
type: "source"
company: "Spotify"
year: 2020
year_note: "Ngày 27/2/2020 ghi trên trang."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.atspotify.com/2020/02/27/how-we-improved-data-discovery-for-data-scientists-at-spotify/"
tags: "Data discovery, BigQuery, Search ranking, Slack bot"
concepts: ["data-quality-va-catalog", "ha-tang-tim-kiem"]
fulltext: true
---
# Có catalog rồi mà vẫn khó tìm dữ liệu (Spotify, 2020)

**[[spotify]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.atspotify.com/2020/02/27/how-we-improved-data-discovery-for-data-scientists-at-spotify/)

> Số liệu là theo Spotify, 2020.

## Bối cảnh
Từ 2016, khi Spotify lên Google Cloud, số bảng BigQuery tăng rất nhanh, nhiều bảng không rõ chủ và không có mô tả. Đầu 2017 họ ra Lexikon, một catalog để tìm bảng và các nghiên cứu cũ.

Khoảng 75% data scientist dùng nó. Vậy mà vài tháng sau, khảo sát vẫn cho thấy tìm dữ liệu là điểm đau lớn. Mỗi người dùng 25–30 bảng một tháng.

## Thay đổi chính
Spotify đi hỏi người dùng rồi sửa ba chỗ.

**Người ta tìm theo hai kiểu.**
- *Chưa biết mình cần gì* (người mới, dự án mới): trang chủ gợi ý bảng phổ biến, bảng team đang dùng. Họ có thử NLP và topic modeling, nhưng cách đơn giản dựa trên **số lượt dùng** đã đủ tốt. 20% người dùng hằng tháng mở bảng từ các gợi ý này.
- *Biết rõ mình cần gì:* có hàng chục nghìn bảng nhưng phần lớn lượt đọc dồn vào một số ít, nên kết quả tìm kiếm được xếp theo độ phổ biến. Họ thêm trang riêng cho cột, người, team; 44% người dùng ghé các trang này.

**Mô tả tốt không thay được người.** Họ từng nghĩ viết mô tả kỹ là đủ. Thực tế người ta vẫn đi hỏi nhau. Nên Lexikon chỉ luôn **ai rành chủ đề này**, dựa vào bảng, dashboard và query của từng người. Một bot Slack tóm tắt bảng mỗi khi ai dán link.

**Tìm thấy rồi vẫn chưa biết dùng.** Trang bảng có thêm số lượt dùng từng cột, các query gần đây và những bảng hay được join cùng.

## Một thứ đã bỏ
Bản đầu nhờ chủ bảng viết query mẫu. Ít người viết, và query nhanh cũ. Họ thay bằng query thật vừa chạy; 25% người xem trang bảng dùng tới.

## Kết quả
Tỉ lệ data scientist dùng tăng từ 75% lên **95%**, người dùng hằng tháng từ 550 lên 870, số lần mở mỗi người từ khoảng 3 lên 9. Khảo sát sau đó không còn coi tìm dữ liệu là điểm đau chính.

Bài không nêu chi phí xây và nuôi công cụ, hay rủi ro của việc xếp theo độ phổ biến.

## Bài học cho SWE
- Khi cần metadata luôn mới thì lấy từ hành vi dùng thật, đừng nhờ người viết (vì họ ít viết và hiếm khi sửa lại).
- Khi công cụ nhiều người dùng mà điểm đau còn nguyên thì đi hỏi họ (vì số người dùng không đo được việc có xong hay không).

## Liên quan
- [[data-quality-va-catalog]]
- [[ha-tang-tim-kiem]]
- [[lyft-2019-amundsen]] · [[meta-2020-nemo]] · [[shopify-2020-data-discovery]]
