---
type: "source"
company: "Basecamp"
year: 2019
year_note: "Incident 6–7/3; năm 2019 theo timestamp trong link everytimezone của bài (0x5c805f00 = 2019-03-07). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://m.signalvnoise.com/basecamp-2-and-basecamp-3-search-outage-report/"
tags: "Postmortem, network incident nhà cung cấp cloud, đường network chính và dự phòng, kết nối tạm, timeline công khai"
concepts: ["su-co-va-postmortem", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Basecamp 2 and Basecamp 3 search outage report

**[[basecamp]] · 2019 · 3. Quy mô lớn · Độ khó: Cơ bản** — [bài gốc](https://m.signalvnoise.com/basecamp-2-and-basecamp-3-search-outage-report/)

> Báo cáo gửi khách kèm timeline cập nhật theo giờ; không nêu tên nhà cung cấp hay nguyên nhân gốc.

## Bối cảnh
- Basecamp 2 và tính năng search của Basecamp 3 phụ thuộc vào các kết nối network tới một nhà cung cấp cloud.

## Thay đổi chính (diễn biến)
- Từ 4:30 GMT ngày 7/3 tới 13:02 GMT, network incident phía nhà cung cấp làm mất cả đường chính, đường dự phòng và vài đường tạm dựng thêm giữa các service; Basecamp 2 và search của Basecamp 3 gần như offline khoảng 8,5 giờ, đúng giờ làm việc châu Âu.
- Đội dựng đường dự phòng thứ hai (sống vài phút), thứ ba (chạy chập chờn), rồi liên tục mất lại khi nhà cung cấp tự rút các thành phần để xử lý; nhiều giờ chỉ chờ.
- Ngày hôm sau, thay đổi để phòng lặp lại gây lỗi đăng ảnh khoảng một giờ.

## Vì sao
- Theo Basecamp (DHH), dù nguyên nhân ở nhà cung cấp, cách họ kiến trúc và chuẩn bị là lỗi của họ; họ học được giới hạn của đường dự phòng, kể cả dự phòng kép, và sẽ đổi cách làm việc với nhà cung cấp cloud.

## Bài học cho SWE
- Dự phòng cùng đi qua một nhà cung cấp không chống được incident của chính nhà cung cấp đó.
- Trang lỗi thân thiện trỏ về status page và kênh cập nhật là một phần của xử lý incident.

## Liên quan
- [[su-co-va-postmortem]] · [[do-tin-cay-va-multi-region]]
- Chuỗi network incident + load balancer năm sau: [[basecamp-2020-ba-su-co-mot-tuan]]
