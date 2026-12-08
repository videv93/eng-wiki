---
type: "source"
company: "Meta"
year: 2009
year_note: "Ngày đăng 2009-07-01 (trong URL); launch username tối thứ Sáu 12/6/2009. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2009/07/01/web/hammering-usernames/"
tags: "SRE, Dark launch, Load shedding, Degradation levers, Nuclear option, War room, memcached, Launch planning"
concepts: ["load-test-va-capacity", "load-shedding-va-backpressure"]
fulltext: true
---
# Hammering Usernames (2009)

**[[meta]] · 2009 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2009/07/01/web/hammering-usernames/)

> Góc SRE, theo Facebook 2009. Góc thiết kế: [[meta-2009-username-land-rush]].

## Bối cảnh
- Product chọn một cửa sổ đăng ký chung, ai đến trước được trước, cho 200 triệu user cùng lúc. Không đoán được bao nhiêu người sẽ vào.

## Thay đổi chính
- **Tách tài nguyên:** memcached chia partition riêng cho kiểm tên và danh sách tên bị chặn, 1 TB cache. Trang đăng ký lột gần hết AJAX/JS/CSS, user được dẫn thẳng tới đó.
- **Giờ thấp điểm** (thứ Sáu 21:00 Pacific), war room gồm dev, network, system, security, SRE, product.
- **Dark launch hai tuần trước:** một phần query của user gọi "im lặng" vào code backend sẽ gánh traffic đêm launch, lộ ra chỗ yếu như log quá nhiều làm nghẽn khâu phân tích hay nghẽn network.
- **Lever giảm tải**, đa số đổi dưới một phút: Chat bỏ typing notification, giảm số story mặc định, tắt chat bar, People You May Know, comment/like. Phương án cuối ("nuclear option"): tắt Chat, tắt Home, cắt gần hết Profile.

## Vì sao
- Site là hàng trăm hệ thống; tắt vài phần phụ cho chức năng lõi thêm dư địa. Kết quả: hơn 200.000 tên trong 3 phút đầu, hơn 1 triệu trong giờ đầu, không dùng nuclear option nào. Bài không nêu tải thực so với dự báo.

## Bài học cho SWE
- Khi đỉnh tải không đoán được, chuẩn bị sẵn danh sách tính năng phụ tắt được trong vài phút, xếp theo mức hy sinh.

## Liên quan
- [[load-test-va-capacity]] · [[load-shedding-va-backpressure]]
- [[meta-2009-username-land-rush]] · [[meta-2009-live-feed-inauguration]]
