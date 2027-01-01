---
type: "source"
company: "LinkedIn"
year: 2015
year_note: "Ngày đăng 2015-09-09 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://www.linkedin.com/blog/engineering/optimization/tcp-over-ip-anycast-pipe-dream-or-reality"
tags: "Anycast, BGP, TCP, PoP, DNS, RUM"
concepts: ["transport-protocol", "cdn-va-edge", "dns-va-network"]
fulltext: true
---
# TCP trên anycast có chạy được không, đo bằng user thật (LinkedIn, 2015)

**[[linkedin]] · 2015 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/optimization/tcp-over-ip-anycast-pipe-dream-or-reality)

> Theo LinkedIn, 2015.

## Bối cảnh
LinkedIn dùng DNS để đưa user tới PoP gần nhất, nhưng khoảng 30% user ở Mỹ bị đưa nhầm. DNS chỉ thấy IP của **resolver**, không thấy IP của user; bảng đổi IP ra vị trí cũng không luôn đúng.

Với anycast, mọi PoP dùng chung một IP và BGP tự chọn đường. Lo ngại cũ là TCP có state: nếu giữa chừng packet rẽ sang PoP khác, PoP đó không biết kết nối này và trả RST.

## Kiểm chứng từng nghi ngờ
1. **Kết nối có bị đứt không?** Agent của Catchpoint tải một file mà server cố ý trả chậm hơn một phút, chạy suốt một tuần. Không thấy bất ổn đáng kể.
2. **PoP được chọn có gần thật không?** BGP đếm số chặng, không đếm latency. Test giả lập không kết luận được, nên họ đo bằng RUM: trang tải xong thì trình duyệt tải thêm một file nhỏ qua IP anycast, và PoP tự ghi tên mình vào header.

## Kết quả: toàn cầu thì hỏng, theo châu lục thì được

| Nơi | DNS chọn đúng | Anycast toàn cầu chọn đúng |
|---|---|---|
| Illinois | 70% | 90% |
| Florida | 73% | 95% |
| Arizona | 60% | 39% |
| Brazil | 88% | 33% |

Có nhà mạng thấy Singapore "gần" Brazil hơn. Nhờ từng ISP sửa route thì lâu mà không chắc được.

LinkedIn ghép hai cách: DNS chọn **châu lục** (việc nó làm khá đúng), anycast chọn PoP trong châu lục đó. Có ba IP: châu Mỹ, châu Âu và châu Phi, châu Á. Ở Mỹ, tỉ lệ chọn sai giảm từ 31% xuống 10%.

## Cái giá
Anycast làm việc dời bớt tải khỏi một PoP phức tạp hơn. 10% còn sai lúc viết bài vẫn chưa rõ vì sao.

## Bài học cho SWE
- Khi một kỹ thuật bị cho là "không chạy được trên internet" thì tự kiểm bằng test rẻ trước (vì lý do cũ có thể không còn đúng: phần lớn router nay giữ cả kết nối trên một đường).
- Khi chọn PoP thì đo latency từ user thật (vì ít chặng hơn không có nghĩa là nhanh hơn).

## Liên quan
- [[transport-protocol]]
- [[cdn-va-edge]] · [[dns-va-network]]
- [[hulu-2021-anycast-dns]] (anycast cho DNS, không có state) · [[dropbox-2018-traffic-infrastructure]]
