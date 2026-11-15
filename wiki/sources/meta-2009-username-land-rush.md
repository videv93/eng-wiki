---
type: "source"
company: "Meta"
year: 2009
year_note: "Ngày đăng 2009-08-12 (trong URL); launch username 12/6/2009. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2009/08/12/web/designing-the-facebook-username-land-rush/"
tags: "memcache as system of record, Replicated cache, Optimistic concurrency control, Bloom filter, Scribe log replay, Load test, Username"
concepts: ["cache-va-invalidation", "scale-doc-truoc", "load-test-va-capacity"]
fulltext: true
---
# Designing the Facebook username land rush (2009)

**[[meta]] · 2009 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2009/08/12/web/designing-the-facebook-username-land-rush/)

> Góc thiết kế, theo Facebook 2009. Góc SRE: [[meta-2009-hammering-usernames]].

## Bối cảnh
- Hơn 200 triệu user chọn username cùng lúc. Hai phần phải scale: availability checker (thêm tải vì mọi gợi ý tên sinh sẵn cũng phải kiểm) và username assigner.

## Thay đổi chính
- **Tier memcache riêng chứa mọi tên đã gán**, replicate trên nhiều máy mỗi data center, khoảng 1 TB. Không thấy tên thì coi như còn trống; database ra khỏi đường kiểm.
- **Write path:**
  1. Assigner ghi database, source of truth cuối; tranh chấp phát hiện bằng optimistic concurrency control, không lock.
  2. Assigner thêm tên vào mọi node memcache.
- **Fault tolerance:**
  - Gán tên cũng ghi log Scribe; script dựng lại node hỏng từ log.
  - Ghi memcache không transactional nên có thể báo nhầm "còn trống": miss thì hỏi thêm node thứ hai; database từ chối thì ghi lại tên vào mọi node.
- **Load test** hơn 10 lần tải thật, lộ ra network cấu hình sai, nghẽn sinh id trong database, nghẽn ghi từ data center bờ Đông.

## Vì sao
- Database không chịu nổi tải kiểm, mà cache kết quả cũng ít hit vì phần lớn tên là tên mới. Đọc nhiều hơn ghi rất nhiều nên chấp nhận ghi vào mọi node.
- Bỏ Bloom filter: vài trăm triệu tên vừa memory một máy, lại có false positive và khó xoá.
- Kết quả: hơn 1 triệu tên giờ đầu, hơn 50 triệu sau hơn một tháng. Cái giá: memcache thành dữ liệu phải giữ; vài tuần sau hai node chết, dựng lại bằng replay log.

## Bài học cho SWE
- Khi cache là nguồn đọc chính, giữ log đầy đủ để dựng lại node và để database quyết định cuối, vì ghi cache có thể mất và node có thể chết.

## Liên quan
- [[cache-va-invalidation]] · [[scale-doc-truoc]] · [[load-test-va-capacity]]
- [[meta-2009-hammering-usernames]] · [[meta-2008-scribe-open-source]]
