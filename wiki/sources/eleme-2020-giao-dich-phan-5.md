---
type: "source"
company: "Ele.me"
year: 2020
year_note: "Các phần của series đăng ngày 2020-11-02 trên blog Alibaba Cloud; nội dung kể giai đoạn 2015–2016."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki   # không có trong sheet; phần tiếp theo của series mà sheet "Roadmap đọc" trỏ phần 1
roadmap: "4. Hành trình tiến hoá"
url: "https://www.alibabacloud.com/blog/5-year-evolution-of-ele-mes-transaction-system-part-5_596829"
tags: "RabbitMQ, Shared cluster, Mô hình đơn hàng"
concepts: ["su-co-va-postmortem", "do-tin-cay-va-multi-region", "nen-tang-noi-bo-cho-service", "event-driven-va-message-queue"]
fulltext: true
---
# 5-year Evolution of Ele.me's Transaction System - Part 5

**[[eleme]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.alibabacloud.com/blog/5-year-evolution-of-ele-mes-transaction-system-part-5_596829)

> Phần 5/6. Trước: [[eleme-2020-giao-dich-phan-4]]; sau: [[eleme-2020-giao-dich-phan-6]].

## Thay đổi chính
- **Incident RabbitMQ:** test hiệu năng cho thấy throughput ổn, nhưng thực tế CPU cao tới mức kích hoạt cơ chế tự bảo vệ của RabbitMQ, chặn producer. Gốc nằm ở client RabbitMQ do một phòng khác tự đóng gói, dùng sai chế độ get/fetch và `prefetch_count`.
  - Liên quan tới đơn hàng vì **cluster dùng chung**: đơn hàng, vận đơn, merchant chỉ tách bằng virtual host.
  - Ngay hôm đó, trưởng phòng vận hành yêu cầu dựng **cluster broadcast riêng cho đơn hàng** (7 node).
  - Một năm sau, cluster này chạm trần không scale thêm được, vì consumer lọc message ở local thay vì dùng routing của RabbitMQ. Theo tác giả, thiếu quản trị và chuẩn dùng chung thì hiệu năng sẽ xuống.
- **Hệ "bữa sáng" mượn pipeline giao dịch:** một bộ phận đổi mới dựng nguyên mẫu e-commerce riêng nhưng mượn luồng thanh toán của mảng giao đồ ăn. Pre-production và production chưa tách hẳn; có lần task bất đồng bộ của production bị kéo sang PPE rồi không ai xử lý, làm đơn bị huỷ.
- **Hệ đơn hàng "ảo"** cho thẻ thành viên bán online (đầu 2016), dùng để thử kiến trúc mới trên nghiệp vụ ít traffic:
  - mô hình trạng thái tối giản;
  - **tách bảng giao dịch thành bảng cơ bản** (người mua, người bán, trạng thái, loại nghiệp vụ, số tiền) **và bảng mở rộng** (sản phẩm, khuyến mãi, liên hệ);
  - theo tác giả, "hệ càng quan trọng càng phải đơn giản".

  Kết quả: nghiệp vụ mới tích hợp trong 2–3 ngày, ra mắt trong khoảng một tuần, là nguyên mẫu của một PaaS giao dịch. Bài học sau đó: phải ràng buộc cấu trúc dữ liệu ở bảng mở rộng, nếu không quản trị rất khó.

## Bài học cho SWE
- **Cluster hạ tầng dùng chung giữa nhiều nghiệp vụ** là blast radius chung: client sai của một bên làm hỏng cả cluster ([[do-tin-cay-va-multi-region]], [[su-co-va-postmortem]]).
- Thư viện client tự đóng gói mà không hiểu tham số của hệ bên dưới là bộ khuếch đại lỗi điển hình ([[nen-tang-noi-bo-cho-service]]).
- Tách phần "lõi ổn định" khỏi phần "mở rộng tuỳ nghiệp vụ" giúp nền tảng giao dịch mở cho nhiều nghiệp vụ mà lõi vẫn gọn.

## Liên quan
- [[su-co-va-postmortem]]
- [[do-tin-cay-va-multi-region]]
- [[nen-tang-noi-bo-cho-service]]
- [[event-driven-va-message-queue]]
