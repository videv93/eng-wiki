---
type: "source"
company: "Allegro"
year: 2018
year_note: "Incident ngày 18/7/2018; bài đăng 8/2018."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.allegro.tech/2018/08/postmortem-why-allegro-went-down.html"
tags: "Autoscaling, Resource reservation, Circuit breaker, Retry, Flash sale"
concepts: ["su-co-va-postmortem", "load-test-va-capacity", "load-shedding-va-backpressure"]
fulltext: true
---
# Điện thoại giá 1 złoty và 20 phút sập dù CPU còn thừa (Allegro, 2018)

**[[allegro]] · 2018 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://blog.allegro.tech/2018/08/postmortem-why-allegro-went-down.html)

> Số liệu là theo Allegro, 2018.

## Bối cảnh
Allegro bán 100 điện thoại với giá 1 złoty đúng 12 giờ trưa, và link được đăng từ trước. Team đã scale tay service Listing lúc 11:15. Traffic đỉnh bằng 200–300% hôm trước, một phần lớn là bot.

## Điều gì xảy ra
1. Service chậm dần, autoscaler và người cùng xin thêm instance.
2. Tới 11:58, tài nguyên của phần cluster đó đã được **đặt trước** gần hết, trong khi thực dùng chỉ một phần nhỏ. Một số service khai cần nhiều hơn hẳn mức thật.
3. Không tạo thêm được instance. Service frontend Opbox chậm tới mức không trả lời health check.
4. Cluster giết các instance đó. Instance mới khởi động giữa lúc tải cao cũng nhanh chóng bị coi là chết.
5. Team thêm máy và tắt service phụ. Khoảng 12:20 thì ổn.

## Bộ khuếch đại
- **Retry:** hữu ích khi lỗi lẻ, nhưng khi cả cluster đầy thì chỉ thêm tải. Circuit breaker có ngưỡng đặt quá cao nên không mở.
- **Trang trắng của rate limiter** tự gọi lại, còn người dùng thì bấm tải lại.
- **Connection pool và file descriptor** cạn ở vài backend, dù CPU và RAM còn.

## Sửa lâu dài
Đổi cách cluster đặt trước tài nguyên, chỉnh pool, retry và ngưỡng breaker, thêm một circuit breaker layer sau frontend, và cho backend trả bản đơn giản cache được khi tải cao.

Bài không nêu số request hay kích thước cluster.

## Bài học cho SWE
- Khi theo dõi capacity thì nhìn cả phần đã đặt trước, không chỉ phần đang dùng (vì scheduler từ chối theo con số đặt trước).
- Khi đặt ngưỡng circuit breaker thì kiểm tra nó có mở ở mức tải tệ nhất từng gặp không (vì ngưỡng quá cao thì coi như không có).

## Liên quan
- [[su-co-va-postmortem]] · [[load-test-va-capacity]] · [[load-shedding-va-backpressure]]
- [[allegro-2024-circuit-breaker]] · [[netflix-2013-scryer-predictive-autoscaling]]
