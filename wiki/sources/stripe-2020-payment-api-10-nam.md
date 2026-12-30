---
type: "source"
company: "Stripe"
year: 2020
year_note: "Năm lấy từ danh sách nguồn; bài kể các mốc 2011–2020."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://stripe.dev/blog/payment-api-design"
tags: "API design, State machine, PaymentIntents, Webhook, Migration"
concepts: ["api-design-va-graphql", "deprecation-va-technical-debt"]
fulltext: true
---
# Mười năm API thanh toán: thẻ mới là ngoại lệ (Stripe, 2020)

**[[stripe]] · 2020 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://stripe.dev/blog/payment-api-design)

> Theo Stripe, 2020.

## Bối cảnh
Năm 2011 Stripe nổi tiếng vì "bảy dòng code": tạo một `Charge` là thu được tiền thẻ. `Charge` và `Token` thành nền của cả API, vì chúng có trước, không phải vì chúng đúng cho mọi kiểu thanh toán.

## API lệch dần
| Năm | Thêm gì | API phải đổi ra sao |
|---|---|---|
| 2015 | ACH, vài ngày mới chắc có tiền | `Charge` có thêm trạng thái chờ |
| 2015 | Bitcoin, khách phải tự chuyển | Thêm hẳn resource `BitcoinReceiver` |
| 2015–2017 | iDEAL, Alipay và nhiều loại khác | Gộp thành `Source`, vẫn đi kèm `Charge` |

Giờ mỗi lần thanh toán có **hai state machine**, một ở client, một ở server. Với iDEAL, khách trả tiền ở trang ngân hàng rồi đóng tab, thì server không bao giờ tạo `Charge`. Khách tưởng đã trả, còn Stripe phải hoàn tiền. Cách chữa là nghe webhook, nên việc thu được tiền lại phụ thuộc vào webhook đó.

Từ 2011 tới 2018, `Charge` phình từ 11 lên 36 thuộc tính.

## Thiết kế lại
Năm người ngồi ba tháng, bỏ qua mọi khái niệm cũ, và viết thử hướng dẫn tích hợp cho từng cách thanh toán, kể cả cách bịa ra. Kết quả là hai khái niệm:
- `PaymentMethod`: trả **bằng gì**, không có trạng thái.
- `PaymentIntent`: trả **cái gì**, giữ một state machine duy nhất. Thử lần này hỏng thì quay về bước chọn cách trả, không tạo lại từ đầu.

Webhook duy nhất còn cần không nằm trên đường thu tiền nữa.

## Đưa ra ngoài mất gần hai năm
1. Mỗi lần trả qua API mới vẫn sinh một `Charge`, để phần báo cáo của khách chạy tiếp.
2. Tài liệu từng hiện hai hướng dẫn theo quốc gia. Người đọc nhầm phải làm lại từ đầu, nên Stripe bỏ cách này.
3. Thay vào đó là một tham số: gặp thanh toán cần thêm bước thì báo lỗi. Người chỉ nhận thẻ vẫn có đường ngắn, và sau này chỉ việc bỏ tham số.

## Cái giá
Với người chỉ nhận thẻ ở Mỹ và Canada, API mới khó hơn thật. `Charge` cũ vẫn phải nuôi.

## Bài học cho SWE
- Khi ca mới không khớp thì tự hỏi ca đầu tiên có phải ngoại lệ không (vì thêm trạng thái vào khái niệm cũ chỉ dồn phức tạp sang người dùng).
- Khi thay API công khai thì giữ object cũ cho người đọc dữ liệu (vì bên tạo và bên đọc thường là hai team).

## Liên quan
- [[api-design-va-graphql]] · [[deprecation-va-technical-debt]]
- [[stripe-2017-api-versioning]] · [[mercari-2019-giao-dich-thanh-toan]]
