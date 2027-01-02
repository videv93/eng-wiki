---
type: "source"
company: "Shopify"
year: 2020
year_note: "Ngày đăng 2020-08-05 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://shopify.engineering/using-dns-traffic-management-add-resiliency-shopify-services"
tags: "DNS, Terraform, Chatops, Failover, Weighted routing"
concepts: ["dns-va-network", "do-tin-cay-va-multi-region", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Một cách dời traffic bằng DNS cho mọi team (Shopify, 2020)

**[[shopify]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/using-dns-traffic-management-add-resiliency-shopify-services)

> Theo Shopify, 2020. Đây là phần 2; phần 1 chỉ giới thiệu khái niệm.

## Bối cảnh
Năm 2016, nhà cung cấp DNS duy nhất của Shopify bị DDoS và làm rơi rất nhiều request thật. Từ đó DNS tĩnh chạy trên hai nhà cung cấp.

Dời traffic bằng DNS thì mỗi team làm một kiểu. Team Kafka phải mở pull request, chờ duyệt và chờ deploy mới failover được. Team CDN gọi API có trọng số, nhưng cấu hình không nằm trong git. Vài team tạo record bằng tay ở một nhà cung cấp.

## Thay đổi chính
Giữa 2019, họ gộp lại thành một hệ: team khai domain trong một Terraform module, hệ thống đẩy tới hai nhà cung cấp. Mỗi câu trả lời DNS qua bốn bước lọc:

1. **Vùng:** chọn endpoint khớp vị trí nhất; luôn có một nhóm mặc định cho toàn cầu.
2. **Tình trạng:** bỏ endpoint không khoẻ. Nếu **tất cả** đều không khoẻ thì trả về tất cả.
3. **Ưu tiên:** chỉ giữ nhóm cao nhất còn sống.
4. **Trọng số:** chia tỉ lệ trong nhóm đó.

Lúc cần gấp, một lệnh chat đổi trọng số ở mọi nhà cung cấp, làm được cả trên điện thoại.

## Vì sao không trả lời rỗng
Câu trả lời "không có gì" cũng bị client cache, thường lâu hơn TTL của record thật. Trả về một địa chỉ đang hỏng thì client còn vào lại được ngay khi nó sống lại.

## Kết quả
- Hơn 40 domain của hơn 12 team, 100 triệu request mỗi ngày.
- Flash sale làm một cluster Kafka quá tải. Team dời nửa traffic sang vùng khác, queue bắt đầu hồi trong chưa tới 5 phút.
- Elasticsearch lên bản 7 bằng cách dời từng phần traffic.
- Một nhà cung cấp DNS đóng dịch vụ. Shopify chạy **ba nhà cung cấp cùng lúc** rồi đổi nameserver của từng zone, và các team không phải làm gì.

Bài không nêu client mất bao lâu để theo trọng số mới, kể cả số client bỏ qua TTL.

## Bài học cho SWE
- Khi mọi endpoint đều báo hỏng thì vẫn trả về chúng (vì câu trả lời rỗng bị cache lâu hơn, làm client quay lại chậm).
- Khi nhiều team tự làm cùng một việc thì gom về một interface (vì đổi nhà cung cấp sau đó chỉ cần làm một lần).

## Liên quan
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]] · [[nen-tang-noi-bo-cho-service]]
- [[shopify-2022-mobius-unified-edge]] (sau đó giảm phụ thuộc DNS khi dời traffic) · [[monday-2019-multi-dns]] · [[dropbox-2018-traffic-infrastructure]]
