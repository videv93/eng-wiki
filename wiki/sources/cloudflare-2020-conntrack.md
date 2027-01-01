---
type: "source"
company: "Cloudflare"
year: 2020
year_note: "Ngày đăng 2020-04-06 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://blog.cloudflare.com/conntrack-tales-one-thousand-and-one-flows/"
tags: "Linux, conntrack, iptables, SYN flood"
concepts: ["dns-va-network", "load-shedding-va-backpressure"]
fulltext: true
---
# Bảng conntrack đầy thì packet hợp lệ bị bỏ (Cloudflare, 2020)

**[[cloudflare]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://blog.cloudflare.com/conntrack-tales-one-thousand-and-one-flows/)

> Theo Cloudflare, 2020. Phần lớn là thí nghiệm trên kernel; bài của vendor.

## Bối cảnh
Conntrack là bảng trong kernel Linux, ghi mọi kết nối đang mở để firewall biết packet nào thuộc kết nối nào. Cloudflare tránh nó nhiều năm cho đơn giản. Rồi một sản phẩm mới cần tới, và họ muốn biết trước nó hỏng ra sao.

Bảng có giới hạn: máy trong bài là 262.144 dòng cho mỗi container.

## Khi bảng đầy
Họ dựng một network riêng bằng `unshare`, hạ bảng xuống 7 dòng rồi gửi 10 SYN. Bảy cái qua, **ba cái bị bỏ**. Không có rule DROP nào, và cũng không có tuỳ chọn nào để tắt hành vi này. Dấu vết duy nhất là một dòng trong `dmesg`.

| Tình huống | Điều xảy ra |
|---|---|
| Packet mở kết nối mới, bảng đầy | Bị bỏ |
| ACK lạ, ở chế độ mặc định | Cũng tạo dòng mới, nên cũng bị bỏ khi đầy |
| Ứng dụng gửi UDP, bảng đầy | `sendto()` báo **EPERM**, dễ tưởng là lỗi quyền |
| Packet bị rule DROP phía sau chặn | Không tốn dòng nào |

## SYN flood
SYN giả cũng chiếm chỗ trong bảng. SYN Cookies không giúp được, vì nó chạy **sau** conntrack. Kẻ tấn công chỉ cần làm đầy bảng là khách thật không vào được.

Theo Cloudflare, có ba cách:
- Không theo dõi kết nối vào từ internet (`NOTRACK`).
- Rate limiting bằng rule DROP.
- Tốt nhất là chặn trước conntrack, như ở XDP.

Bài không kể kết quả khi sản phẩm mới chạy thật.

## Bài học cho SWE
- Khi server hoặc container dùng NAT hay stateful firewall thì theo dõi mức đầy của conntrack (vì lúc đầy, kết nối mới mất mà không có lỗi rõ).
- Khi `sendto()` trả EPERM thì nghi bảng conntrack trước khi sửa quyền (vì hai lỗi trông giống nhau).
- Khi sắp bật một tính năng của kernel thì hạ giới hạn thật thấp rồi thử (vì cách hỏng hiện ra ngay mà không cần tải lớn).

## Liên quan
- [[dns-va-network]]
- [[load-shedding-va-backpressure]]
- [[asos-2021-aks-hieu-nang-phan-2]] (race của conntrack làm rơi DNS) · [[meta-2018-katran-l4-load-balancer]] (xử lý packet ở XDP)
