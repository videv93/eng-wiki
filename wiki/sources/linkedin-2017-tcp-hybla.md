---
type: "source"
company: "LinkedIn"
year: 2017
year_note: "Ngày đăng 2017-08-11 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://www.linkedin.com/blog/engineering/optimization/the-tcp-tortoise-optimizations-for-emerging-markets"
tags: "TCP, Congestion control, Hybla, HTTP/2, PoP, RUM"
concepts: ["transport-protocol", "thu-nghiem-ab-va-experimentation"]
fulltext: true
---
# Đổi congestion control theo từng thị trường (LinkedIn, 2017)

**[[linkedin]] · 2017 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/optimization/the-tcp-tortoise-optimizations-for-emerging-markets)

> Theo LinkedIn, 2017.

## Bối cảnh
Năm 2017 LinkedIn chuyển trang sang HTTP/2, dồn mọi thứ của một origin vào **một** kết nối TCP. Từ đó, mỗi lần TCP đoán sai là cả trang chậm theo.

TCP coi packet mất là dấu hiệu nghẽn và thu nhỏ congestion window. Ở nơi đường dài hoặc hay rớt packet lẻ, nó tự chậm lại dù không có gì nghẽn.

## Thử nghiệm
Từ 11 thuật toán, LinkedIn giữ lại ba để so với H-TCP đang chạy:

| Thuật toán | Nhắm tới |
|---|---|
| H-TCP (đang dùng) | Đường dài, tốc độ cao |
| Hybla | Đường có RTT lớn |
| Scalable | Đường tốc độ cao, diện rộng |
| YeaH | Công bằng, không phạt nặng khi mất packet lẻ |

Trong mỗi PoP, số máy chia đều cho bốn nhóm, kết nối rải ngẫu nhiên. Số đo lấy từ user thật rồi kiểm định thống kê.

## Kết quả
Cả ba đều hơn H-TCP ở Ấn Độ và Trung Quốc, **Hybla** tốt nhất:

- **Desktop, Ấn Độ:** thời gian tải nội dung bớt 5–7%, nhưng thời gian tải cả trang chỉ bớt 2% (p90).
- **Mobile:** thời gian tải trang bớt tới 6% ở Trung Quốc và 8% ở Ấn Độ.
- **Nơi khác:** Singapore và Nam Mỹ có lợi, còn lại chỉ nhích nhẹ.

## Vì sao
Hybla chỉnh cửa sổ theo tỉ lệ giữa RTT hiện tại và một RTT chuẩn. Nó thắng, nên theo LinkedIn các network này chủ yếu là **xa**, không hẳn là nghẽn.

Bài không nêu Hybla có lấn traffic khác hay không, cũng không nói đã bật rộng chưa.

## Bài học cho SWE
- Khi user ở nhiều vùng thì đo từng vùng riêng (vì lợi ích dồn vào vài thị trường, nơi khác gần như không đổi).
- Khi chuyển sang HTTP/2 thì xem lại congestion control (vì mọi request của một origin nay đi chung một kết nối).

## Liên quan
- [[transport-protocol]]
- [[thu-nghiem-ab-va-experimentation]]
- [[meta-2019-copa]] · [[dropbox-2019-bbrv2-edge]]
