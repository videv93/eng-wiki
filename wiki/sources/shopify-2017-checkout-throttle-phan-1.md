---
type: "source"
company: "Shopify"
year: 2017
year_note: "Năm lấy từ danh sách nguồn; bài nhắc trận Super Bowl giữa Falcons và Patriots."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://shopify.engineering/surviving-flashes-of-high-write-traffic-using-scriptable-load-balancers-part-i"
tags: "Nginx, Lua, Leaky bucket, Backpressure, Flash sale"
concepts: ["load-shedding-va-backpressure", "service-mesh-va-load-balancing"]
fulltext: true
---
# Chặn bớt checkout ngay ở load balancer, và cái queue không phải queue (Shopify, 2017)

**[[shopify]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/surviving-flashes-of-high-write-traffic-using-scriptable-load-balancers-part-i)

> Theo Shopify, phần 1 của hai bài.

## Bối cảnh
Tháng 2/2016, một đợt mở bán của Kylie Cosmetics làm sập cửa hàng đó, và **mọi cửa hàng khác trên cùng database shard**. Những đợt như vậy lặp lại gần như mỗi tuần.

Cache giúp phần đọc. Phần hỏng là ghi: mỗi checkout tạo một dòng trong MySQL, và mỗi bước lại sửa dòng đó. Cách đúng là gộp các lần ghi, nhưng đợt bán kế tiếp là tuần sau.

## Thay đổi chính
Shopify đã có Nginx chạy Lua ở edge, nên một team nhỏ sửa được hành vi cho cả hệ mà không đụng vào ứng dụng Rails. Họ đặt một **leaky bucket** ở đó:

1. Nginx đếm request vào checkout, tính lại sau mỗi 5 giây.
2. Còn chỗ thì cho qua, kèm cookie đã ký để các bước sau khỏi bị chặn.
3. Hết chỗ thì trả trang "bạn đang xếp hàng", trang này nằm trong cache của Nginx.
4. JavaScript trên trang tự hỏi lại `/checkout` cho tới khi vào được.

Trả mã 429 như với API thì đơn giản hơn, nhưng người mua sẽ tưởng trang web hỏng.

## Chỗ sai
Đợt bán sau, hệ thống đứng vững. Nhưng trên Twitter có người than đợi **tới 40 phút**, trong khi cả đợt bán chỉ dài 40 phút.

Trang nói là xếp hàng, còn thật ra là bốc thăm. Mỗi trình duyệt hỏi lại sau một khoảng ngẫu nhiên, ai hỏi đúng lúc có chỗ thì vào. Người tới đầu tiên không được ưu tiên gì. Team đã nghĩ sự bất công này chỉ đáng vài giây.

Họ sửa bằng một queue không giữ state, kể ở phần 2 [[shopify-2017-checkout-throttle-phan-2]]. Bài không nêu ngưỡng của bucket hay số request bị chặn.

## Bài học cho SWE
- Khi chưa kịp sửa chỗ ghi nặng thì chặn bớt ở edge (vì nó mua được thời gian mà không phải mổ ứng dụng).
- Khi bắt người dùng chờ thì giữ thứ tự ai tới trước (vì retry ngẫu nhiên biến queue thành xổ số).

## Liên quan
- [[load-shedding-va-backpressure]] · [[service-mesh-va-load-balancing]]
- [[alibaba-2018-flash-sale-advisory-lock]] · [[zalando-2024-load-shedding-aimd]]
