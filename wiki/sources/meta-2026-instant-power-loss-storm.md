---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-06-03 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2026/06/03/data-center-engineering/lights-out-systems-on-validating-instant-power-loss-readiness/"
tags: "Disaster readiness, Storm, Instant power loss, Region bootstrap, Circular dependency, Twine, Belljar, Unavailability event, Blast radius"
concepts: ["kiem-thu-do-tin-cay", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Lights Out, Systems On: Validating Instant Power Loss Readiness (2026)

**[[meta]] · 2026 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/06/03/data-center-engineering/lights-out-systems-on-validating-instant-power-loss-readiness/)

> Theo Meta, năm 2026. Bài không công bố số liệu kết quả.

## Bối cảnh
- Chương trình Disaster Readiness "Storm" đã xử lý tốt thảm hoạ có cảnh báo trước vài giờ. Mục tiêu mới: mất điện tức thì, không cảnh báo, ở mức cả region (nhiều toà data center chung network và điện), lớn khoảng 50–60 lần một fault domain thường.
- Các khối nền đã có: pin và [[meta-2021-power-loss-siren]] để giữ dữ liệu trong RAM khi rack mất điện; unavailability event (UE) là tín hiệu async toàn region cho các service trên Twine. Chúng mới được thử ở một fault domain.

## Thay đổi chính
- **Bootstrap cả region:** hàng triệu service khởi động cùng lúc và tự tìm nhau. Control plane của Twine (Scheduler, Allocator, Broker, Zelos) phải chạy trước mọi thứ, nên circular dependency là rủi ro lớn nhất. Cách xử lý hai lớp: test Belljar trong CI/CD phát hiện dependency lúc khởi động trước khi lên production, và một bộ recovery kit riêng để "jumpstart" chính các service của Twine khi vẫn lọt vòng lặp.
- **Vấn đề "boomerang":** UE dùng để tắt service lại tắt luôn control plane, để lại service mồ côi không được dọn. Cách đơn giản được chọn: cho control plane bỏ qua tín hiệu shutdown của UE liên quan tới điện.
- **Vạch ranh giới chịu đựng:** không chấp nhận mất dữ liệu storage/database, hỏng cơ điện vĩnh viễn, hay ảnh hưởng kéo dài (sustained) lan ra ngoài một region; chấp nhận lỗi tạm thời, rack hỏng trong ngưỡng, routing table hoặc phát hiện region chết bị trễ có giới hạn.
- **Kiểm chứng tăng dần:** thử dependency khi bật region mới, thử ở region "shadow" mô phỏng production, rồi region production nhỏ nhất, cuối cùng tắt điện cả region lớn chứa storage, AI và data warehouse. Không làm gì chuẩn bị trước; sau một MTTR giống incident thật thì drain region khỏi các controller toàn cục.

## Vì sao
- Chống lỗi tuyệt đối thì tốn và dễ over-engineer; nên chỉ chặn những gì không sửa được sau incident trong MTTR hợp lý. Theo Meta, reliability và tốc độ phát triển là hai mặt của một đồng xu.

## Bài học cho SWE
- Kiểm tra dependency lúc khởi động trong CI, và vẫn giữ cách phá vòng lặp khi lọt.
- Tín hiệu điều phối không được tắt chính bộ điều phối.
- Tăng blast radius của bài test từng bước.

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[do-tin-cay-va-multi-region]]
- [[meta-2021-power-loss-siren]] · [[meta-2019-twine]] · [[meta-2022-delta]]
