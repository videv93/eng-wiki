---
type: "source"
company: "Shopify"
year: 2017
year_note: "Ngày 5/2/2017 theo metadata của trang."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://shopify.engineering/surviving-flashes-of-high-write-traffic-using-scriptable-load-balancers-part-ii"
tags: "Fair queueing, PID controller, Nginx, Lua, Flash sale"
concepts: ["load-shedding-va-backpressure", "service-mesh-va-load-balancing"]
fulltext: true
---
# Xếp hàng công bằng mà không cần lưu hàng ở đâu (Shopify, 2017)

**[[shopify]] · 2017 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://shopify.engineering/surviving-flashes-of-high-write-traffic-using-scriptable-load-balancers-part-ii)

> Theo Shopify, phần 2 của hai bài.

## Bối cảnh
Ở phần 1, trang chờ checkout cho mọi người hỏi lại ngẫu nhiên, nên có người tới đầu mà đợi hết cả đợt bán. Giờ cần ưu tiên ai tới trước.

Lưu giờ tới của mọi người vào một datastore thì thêm một chỗ có thể hỏng đúng lúc tải cao, và load balancer ở nhiều data center phải hỏi xa.

## Thay đổi chính
Giống bảng số ở quầy: chỉ cần biết **đang tới số nào**.

1. Lần đầu bấm checkout, người mua nhận giờ tới trong một cookie đã ký, nên không sửa được.
2. Mỗi lần trình duyệt hỏi lại, load balancer so giờ đó với một **ngưỡng thời gian**.
3. Tới trước ngưỡng thì đi tiếp vào leaky bucket của phần 1. Tới sau thì chờ tiếp.
4. Sau mỗi chu kỳ, load balancer dời ngưỡng: bucket còn chỗ thì nới cho người tới muộn hơn, quá nhiều người qua thì siết lại.

Mỗi load balancer tự tính ngưỡng, không hỏi máy khác.

## Dời ngưỡng bao nhiêu
Họ mượn PID controller, như trong máy điều hoà. Sai số là giới hạn của bucket trừ số request vừa cho qua. Sau khi mô phỏng, họ chỉ giữ phần tỉ lệ (P), bỏ hai phần còn lại.

Ngưỡng chỉ nhìn chu kỳ vừa rồi, nên người bỏ cuộc không kéo lệch nó.

## Kết quả
Thời gian chờ trung vị và p95 trước cách rất xa, giờ gần nhau. Đợt bán kế tiếp không còn ai than.

Bài không nêu con số, chỉ có biểu đồ.

## Bài học cho SWE
- Khi cần thứ tự mà không muốn thêm datastore thì để client tự mang vị trí, có chữ ký (vì server chỉ cần giữ một ngưỡng).
- Khi một giới hạn phải tự chỉnh theo tải thì thử feedback loop đơn giản nhất trước (vì ở đây riêng phần tỉ lệ đã đủ).

## Liên quan
- [[load-shedding-va-backpressure]] · [[service-mesh-va-load-balancing]]
- [[shopify-2017-checkout-throttle-phan-1]] (phần 1: vì sao queue cũ là xổ số) · [[zalando-2024-load-shedding-aimd]]
