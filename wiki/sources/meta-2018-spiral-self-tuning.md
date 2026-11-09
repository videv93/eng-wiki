---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-06-28 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://engineering.fb.com/2018/06/28/data-infrastructure/spiral-self-tuning-services-via-real-time-machine-learning/"
tags: "Spiral, Self-tuning, Online learning, Classifier, Reactive cache, Cache invalidation, Subscription, Heuristic, Feedback loop, C++ library"
concepts: ["cache-va-invalidation", "nen-tang-ml"]
fulltext: true
---
# Spiral: Self-tuning services via real-time machine learning (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/06/28/data-infrastructure/spiral-self-tuning-services-via-real-time-machine-learning/)

> Số liệu là "theo Facebook", năm 2018.

## Bối cảnh
- Codebase của Facebook lên production vài giờ một lần, nên heuristic viết tay (chính sách admission, eviction của cache, tham số tune) nhanh chóng lỗi thời và viết lại liên tục là không thực tế.
- Ca đầu tiên: **reactive cache** cho phép hệ nội bộ subscribe vào kết quả query. Cache chạy query qua web front-end, nhận danh sách object và association query đã chạm, rồi theo dõi stream database update; update nào có thể ảnh hưởng thì chạy lại query, kết quả đổi thì đẩy cho client.
- Phần lớn update không đổi kết quả (query "bạn nào like post này" không cần biết lần xem gần nhất). Cách đầu tiên là blocklist viết tay cho nhóm nhỏ query chiếm hơn 99% tải; mỗi blocklist tốn vài tuần của một engineer và lỗi thời khi query đổi.

## Thay đổi chính
**Spiral** là library C++ nhúng, ít dependency, thay heuristic viết tay bằng classifier học liên tục. Service chỉ thêm hai call site:
1. **Prediction:** tính cục bộ, nhanh, gọi ở mọi quyết định (ví dụ "có cho item này vào cache không").
2. **Feedback:** gọi thỉnh thoảng (ví dụ "item hết hạn mà chưa từng được hit").
3. **Back-end Spiral** (tuỳ chọn) nhận feedback đã sample, train model nặng hơn từ nhiều server rồi đẩy lại.

Với reactive cache:
1. **Cache** giữ một tập nhỏ subscription không lọc, chạy lại query ở mọi update liên quan.
2. **Cache** so kết quả mới với bản cũ để biết update đó là "spam" hay "ham", rồi gửi feedback.
3. **Spiral** train một classifier cho mỗi loại query và định kỳ đẩy xuống các cache server.

## Vì sao
- Nhãn có sẵn miễn phí: chạy lại query và so kết quả là biết ngay update có quan trọng không, nên không cần người gán nhãn.
- Feedback đến trong vài giây tới vài phút nên vòng học ngắn. Dữ liệu gửi lên được sample bù lệch: 1.000 lần nhiều mẫu âm hơn thì log 1/1.000 mẫu âm với trọng số 1.000, để model trên server thấy phân phối thật.
- Kết quả: hỗ trợ một query mới từ vài tuần xuống vài phút (model cục bộ); model trên server train trong 10–20 phút.
- Cái giá theo bài: định nghĩa đúng và đủ "thế nào là chạy tốt" là phần khó nhất khi onboard; feedback sai thì hệ học sai rất nhanh, nhưng engineer thường hội tụ sau vài vòng.

## Bài học cho SWE
- Khi một heuristic phải tune lại mỗi lần workload đổi, và kết quả đúng có thể kiểm sau mỗi quyết định, thay nó bằng classifier học từ feedback đó, vì vòng sửa tay tính bằng tuần còn vòng học tính bằng phút.
- Khi tự sinh nhãn từ hệ đang lọc, giữ một mẫu nhỏ không lọc để lấy feedback, vì chỉ thấy những gì đã qua bộ lọc thì model sẽ tự củng cố lỗi của nó.

## Liên quan
- [[cache-va-invalidation]] · [[nen-tang-ml]]
- [[meta-2013-tao]] · [[meta-2013-wormhole-pubsub]] · [[meta-2016-fblearner-flow]]
