---
type: "source"
company: "monday.com"
year: 2019
year_note: "Ba phần, đăng 2019-12-04 và 2019-12-05 (`datePublished`)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://medium.com/monday-engineering/how-and-why-we-migrated-our-dns-from-cloudflare-to-a-multi-dns-architecture-part-3-584a470f4062"
tags: "DNS, Cloudflare, OctoDNS, NS1, BIND"
concepts: ["dns-va-network", "do-tin-cay-va-multi-region", "migration-khong-downtime"]
fulltext: true
---
# Hai nhà cung cấp DNS, sau 30 phút không làm gì được (monday.com, 2019)

**[[monday]] · 2019 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://medium.com/monday-engineering/how-and-why-we-migrated-our-dns-from-cloudflare-to-a-multi-dns-architecture-part-3-584a470f4062)

> Theo monday.com, 2019. Trang này gộp cả ba phần; lý do nằm ở [phần 1](https://engineering.monday.com/how-and-why-we-scaled-up-to-a-multi-dns-architecture-part-1/).

## Bối cảnh
monday.com dùng Cloudflare cho cả reverse proxy lẫn DNS. Khi proxy trục trặc, họ vào Cloudflare tắt proxy để domain trỏ thẳng về load balancer của mình.

Ngày 2/7/2019, proxy lỗi và trả HTTP 502. Lần này **dashboard và API của Cloudflare cũng hỏng theo**, nên không còn cách nào tắt proxy. Họ ngồi chờ 30 phút, đúng giờ cao điểm.

## Thay đổi chính
Kết luận của họ: DNS và reverse proxy phải do **hai nhà cung cấp khác nhau** lo. DNS là cần gạt để tránh proxy, nên không được hỏng cùng proxy. Sau đó họ thêm một nhà cung cấp DNS thứ hai.

| Cách ghép hai nhà cung cấp | Sửa record ở đâu | Yếu ở đâu |
|---|---|---|
| Primary / secondary | Ở primary, secondary kéo về | Primary hỏng thì thường không sửa được record |
| Hidden primary | Ở server nội bộ | Bên ngoài vẫn chỉ thấy một nhà cung cấp |
| **Primary / primary** (được chọn) | Ở cả hai | Không còn source of truth, hai bên có thể lệch |

Để hai bên không lệch, record nằm trong một file YAML trong git, và OctoDNS đẩy file đó tới cả hai.

## Chuyển sang mà không đứt
1. Cấm sửa DNS bằng tay.
2. Chép zone ra file rồi nạp vào nhà cung cấp mới.
3. Dựng một DNS server riêng để môi trường test thấy domain như thể đã chuyển xong.
4. Kiểm tra bên cũ và bên mới trả lời **giống hệt nhau** cho mọi record.
5. Hạ TTL của NS record nếu được, đổi nameserver, rồi chờ đủ 48 giờ mà không sửa gì.

**Cái giá:** rời DNS của Cloudflare phải tắt proxy trong lúc chuyển, nên mất tạm HTTP/2 và HSTS nếu server phía sau không tự hỗ trợ. Bài không kể kết quả sau khi chuyển.

## Bài học cho SWE
- Khi có một cần gạt dùng lúc hỏng thì đặt nó ngoài hệ thống mà nó cứu (vì hai thứ chung nhà cung cấp có thể hỏng cùng lúc).
- Khi hai nhà cung cấp cùng trả lời thì sinh cả hai từ một file (vì lệch nhau sẽ thành lỗi chập chờn, rất khó tìm).
- Khi đổi nameserver thì tính theo TTL cũ (vì cache trên internet giữ tới 48 giờ).

## Liên quan
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]] · [[migration-khong-downtime]]
- [[algolia-2015-dns-fallback]] (dự phòng ở client, không trộn nhà cung cấp) · [[shopify-2020-dns-traffic-management]]
