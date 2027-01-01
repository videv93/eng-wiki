---
type: "source"
company: "Meta"
year: 2009
year_note: "Ngày đăng 2009-04-07 (trong URL); sự kiện là lễ nhậm chức Tổng thống Mỹ 20/1/2009. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2009/04/07/video-engineering/scaling-facebook-live-feed-for-the-inauguration/"
tags: "Live feed, CDN for dynamic content, memcache, Replicated key, Dark launch, Load test, Degradation levers, Polling"
concepts: ["load-test-va-capacity", "realtime-va-fan-out", "cache-va-invalidation", "cdn-va-edge"]
fulltext: true
---
# Scaling Facebook Live Feed for the Inauguration (2009)

**[[meta]] · 2009 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2009/04/07/video-engineering/scaling-facebook-live-feed-for-the-inauguration/)

> Theo Facebook, 2009. Cách chuẩn bị tương tự: [[meta-2009-hammering-usernames]].

## Bối cảnh
- Live feed cạnh chương trình CNN về lễ nhậm chức: 2 triệu status, đỉnh hơn 1 triệu user đồng thời, feed tự refresh liên tục. Peak vài giờ, không rollout dần được.

## Thay đổi chính
- **Tab "Friends"** (riêng từng user) đi qua feed backend. Đa số lần poll trả rỗng, nên request rỗng chỉ load phần PHP tối thiểu; backend cũng nhẹ vì response nhỏ.
- **Tab "Everyone"** (nội dung chung, rate cao hơn nhiều):
  1. Script nền mỗi vài giây nạp status vào memcache.
  2. Request đọc một key memcache được replicate.
  3. Client lấy update qua CDN với invalidation interval ngắn, vì dữ liệu public.
- **CDN gây lỗi mới:** client hỏi theo timestamp lớn nhất đã nhận, nên khi không có story mới thì kết quả rỗng bị cache mãi và client lặp vô hạn; browser chậm có thể tụt sau realtime. Không tin được đồng hồ client.
- **Chuẩn bị:** ba mươi lever (số story, tần suất refresh...). Dark launch JavaScript trên home.php vài tuần trước, tăng giảm được rate; client gửi stat về vì server không thấy phần đi từ CDN.

## Vì sao
- Dữ liệu Everyone giống nhau cho mọi người nên cache một bản chung và đẩy qua CDN để giảm tải data center. Theo bài, qua peak không phải giảm tính năng nào. Cái giá không lường trước: user chuyển tab liên tục làm tải lại đủ 30 status mỗi lần.

## Bài học cho SWE
- Khi đưa dữ liệu động qua CDN mà client hỏi theo con trỏ, kiểm trường hợp response rỗng bị cache, vì client sẽ lặp mãi.
- Khi không rollout dần được, dark launch đúng code client trên traffic thật và chuẩn bị lever giảm tải.

## Liên quan
- [[cdn-va-edge]]
- [[load-test-va-capacity]] · [[realtime-va-fan-out]] · [[cache-va-invalidation]]
- [[meta-2009-hammering-usernames]] · [[meta-2008-election-counter]]
