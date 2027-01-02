---
type: "source"
company: "Dropbox"
year: 2019
year_note: "Ngày đăng 2019-12-17 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://dropbox.tech/infrastructure/evaluating-bbrv2-on-the-dropbox-edge-network"
tags: "BBR, CUBIC, Congestion control, Linux kernel, ECN, Pacing"
concepts: ["transport-protocol", "cdn-va-edge"]
fulltext: true
---
# BBRv2 so với BBRv1 và CUBIC trên một PoP thật (Dropbox, 2019)

**[[dropbox]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://dropbox.tech/infrastructure/evaluating-bbrv2-on-the-dropbox-edge-network)

> Theo Dropbox, 2019. Chỉ tính kết nối truyền từ 1 Mb trở lên, tại PoP Tokyo; BBRv2 lúc đó còn là bản alpha.

## Bối cảnh
Dropbox đưa BBRv1 ra edge sau khi thử thấy kết quả tốt năm 2017. Dùng lâu thì thấy mặt trái: BBRv1 gần như bỏ qua việc mất packet, và lấn các kết nối dùng CUBIC đi chung đường. BBRv2 ra đời để sửa các điểm đó, có thêm mục tiêu về tỉ lệ mất packet.

## Cách đo
Bốn nhóm máy trong cùng một PoP, mỗi máy mang hàng triệu kết nối: CUBIC, BBRv1, BBRv2 trên kernel 5.3, và BBRv1 trên kernel 4.15. Số lấy từ `ss`, `/proc` và log của web server.

## Kết quả của BBRv2
| | So với BBRv1 | So với CUBIC |
|---|---|---|
| Tốc độ, user network chậm | Thấp hơn | Ngang |
| Tốc độ, user network nhanh | Ngang | Cao hơn |
| Mất packet | Ít hơn 4 lần | Nhiều gấp 2 |
| Dữ liệu đang bay | Ít hơn 3 lần | Ít hơn chút |
| RTT | Thấp hơn | Cao hơn |

Vậy BBRv2 **chậm hơn** BBRv1 một phần, đổi lấy việc ít gây hại hơn cho đường truyền. Theo Dropbox, nó gần với một thứ thay thẳng được CUBIC.

## Vì sao
BBRv1 giữ khoảng hai lần lượng dữ liệu vừa đường truyền, nên phần dư nằm trong queue ở bottleneck. Kết nối RTT càng lớn thì chiếm queue càng nhiều và giành phần bandwidth lớn hơn. Ở BBRv2, lượng đang bay không còn phụ thuộc RTT như vậy.

## Những điều chưa rõ
- Một số rất nhỏ kết nối mất hơn 60% packet, chỉ có ở BBRv2, không tìm ra quy luật.
- CPU không khác BBRv1, có lẽ do code debug còn bật.

Riêng việc lên kernel 5.3 từ 4.15, vẫn BBRv1, đã cho throughput cao hơn khoảng **15%**.

## Bài học cho SWE
- Khi so congestion control thì xem cả mất packet, RTT và dữ liệu đang bay, không chỉ tốc độ (vì thuật toán nhanh hơn có thể nhanh nhờ lấn kết nối khác).
- Khi muốn tăng tốc edge thì thử lên kernel mới trước (vì riêng việc đó đã cho 15%).
- Khi đọc kết quả thì tách theo tốc độ của user (vì user chậm và user nhanh cho hai câu trả lời khác nhau).

## Liên quan
- [[transport-protocol]]
- [[cdn-va-edge]]
- [[dropbox-2018-traffic-infrastructure]] · [[meta-2019-copa]] · [[cloudflare-2020-quiche-cubic]]
