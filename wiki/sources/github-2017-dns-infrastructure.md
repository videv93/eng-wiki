---
type: "source"
company: "GitHub"
year: 2017
year_note: "Ngày đăng 2017-05-31 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://github.blog/engineering/infrastructure/dns-infrastructure-at-github/"
tags: "DNS, Unbound, NSD, PowerDNS, Anycast"
concepts: ["dns-va-network", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Tách DNS nội bộ thành ba lớp để không phụ thuộc gì bên ngoài (GitHub, 2017)

**[[github]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://github.blog/engineering/infrastructure/dns-infrastructure-at-github/)

> Theo GitHub, 2017.

## Bối cảnh
Mọi server của GitHub trông vào hai host DNS, vừa làm cache vừa làm authority. Khi một thay đổi code làm số query tăng vọt, hai host này nghẽn và ứng dụng chậm theo. Hệ cũ gần như không có metric, nên nhiều lần phải dùng `tcpdump` để tìm nguyên nhân. Hai host còn nằm trên internet, có thể lộ thông tin nội bộ.

## Thay đổi chính
Một query đi qua các lớp sau:

1. **Cache (Unbound)** có ở mỗi data center, sau một địa chỉ anycast. Một host chết thì query tự sang host gần kế tiếp.
2. **Edge (NSD)** ở mỗi vùng giữ bản sao của **mọi** zone trên đĩa.
3. **Authority (PowerDNS, MySQL)** là nơi sửa record, qua API hoặc OctoDNS. Nó chỉ gửi zone cho edge, không trả lời ứng dụng.

Zone công khai như `github.com` cũng phân giải được ngay trong network nội bộ. Nếu DNS nội bộ hỏng, cache thử hỏi ra bên ngoài.

## Vì sao
Quá nhiều thứ cần DNS, nên DNS không được phụ thuộc ngược lại vào thứ gì, kể cả đường nối sang data center khác. Chép đủ zone về từng vùng thì vùng đó vẫn trả lời được khi authority hoặc nhà cung cấp mất kết nối.

Cách này làm được vì zone của GitHub không lớn. Theo GitHub, nó đã giữ site chạy qua vài lần mất kết nối mà trước đây sẽ thành outage. Bài không nêu số query hay latency.

## Bài học cho SWE
- Khi dữ liệu nhỏ mà mọi service đều cần thì chép đủ về từng vùng (vì lúc đứt kết nối, bản sao tại chỗ vẫn trả lời).
- Khi một host vừa làm cache vừa làm authority thì tách ra (vì cache cần scale theo số query, còn authority thì không).

## Liên quan
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]]
- [[hulu-2021-anycast-dns]] (cũng chọn anycast) · [[linkedin-2025-dns-caching-layer]]
