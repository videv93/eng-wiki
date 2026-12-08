---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-08-17 (trong URL); bài đi kèm talk Systems @Scale 2020. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2020/08/17/production-engineering/async/"
tags: "Async, Asynchronous job, Job queue, Dispatcher, Worker, Delay tolerance, Multi-tenancy, Quota, Rate limiting, Time shifting, Batching, MySQL"
concepts: ["event-driven-va-message-queue", "multi-tenancy-va-co-lap-tenant", "batching-va-round-trip"]
fulltext: true
---
# Asynchronous computing @Facebook: Driving efficiency and developer productivity at Facebook scale (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2020/08/17/production-engineering/async/)

> Số liệu là "theo Facebook", năm 2020. Bài giải thích thiết kế, gần như không có số đo trước và sau.

## Bối cảnh
- Async là service chạy các request không cần user chờ: notification tin nhắn mới, bài đăng của bạn bè, Live bắt đầu, danh sách "people you may know". Tới 2020 nó xử lý hàng trăm tỉ request mỗi ngày.
- Bản đầu lưu mọi job trong một database trung tâm; dispatcher query, sort theo thời điểm muốn chạy rồi đẩy cho worker. Chỉ có ba mức priority, trong mỗi mức là first come, first served.
- Cách này gãy khi tăng use case: use case lớn chiếm service, use case nhỏ chờ mãi; một use case kẹt vì bug làm mọi job xếp sau kẹt theo; giờ cao điểm máy quá tải, giờ thấp điểm máy ngồi không. Thêm worker không sửa được, và các team bắt đầu tự viết hệ thống riêng.

## Thay đổi chính
Async được làm lại thành một pool server multi-tenant dùng chung:
1. **Mỗi job khai báo delay tolerance**, tức được phép trễ bao lâu (like ảnh hôm qua trễ vài giây không sao, Live trên Instagram phải gửi ngay). Hệ thống cố chạy mỗi job sát hạn đó.
2. **Mỗi use case một queue riêng**, sắp theo deadline. **Dispatcher** so phần tử đầu của mọi queue và chọn job gấp nhất theo priority và deadline; **một background thread** chỉ nạp thêm job từ storage cho queue vừa được chọn.
3. **Time shifting** dời compute khỏi giờ cao điểm: predictive compute tính trước dữ liệu người dùng có thể cần và để trong cache; deferred compute nhận job lúc có request nhưng chạy vào giờ thấp điểm.
4. **Batching** gộp nhiều job thành một "mega job": vẫn một slot trong queue và một round-trip giữa dispatcher và worker.
5. **Capacity policy**: quota CPU instruction và memory theo use case (vượt thì bị throttle và có alert), rate limit ở submitter, và cho use case incident response vượt quota trong thời gian ngắn.

## Vì sao
- Bản dùng một bảng MySQL làm queue phải "push back": dispatcher kéo job lên, giữ số job vừa tải, đẩy phần còn lại về MySQL. Giờ cao điểm dispatcher tốn thời gian cho việc này hơn là gửi job cho worker; queue riêng theo use case bỏ vòng đó.
- Mỗi job, dù chạy vài trăm ms hay vài phút, đều tốn một slot và một round-trip như nhau, nên khi sự kiện lớn đẩy traffic của vài use case lên 10 lần thì các component của Async chịu áp lực trước cả worker. Batching giảm tải đó; Facebook còn thấy worker chạy nhanh hơn ở vài trường hợp nhờ cache reuse và code đã warm.
- Pool dùng chung giữ server bận đều, nhưng bug hay misconfiguration của một use case có thể làm quá tải submitter và ảnh hưởng mọi use case khác; quota và rate limit chặn điều đó.
- Cái giá theo bài: hệ thống phức tạp hơn nhiều, người mới học lâu, troubleshoot khó hơn, và cần tool tốt hơn cùng cách hạch toán tài nguyên theo use case.

## Bài học cho SWE
- Khi một job queue phục vụ nhiều team, cho mỗi job khai báo được phép trễ bao lâu và tách queue theo use case, vì priority vài mức với FIFO để use case lớn hoặc kẹt chặn mọi use case xếp sau.
- Khi chi phí cố định mỗi job (slot, round-trip) lớn so với lúc chạy thật, gộp job thành batch ở phía service, vì traffic tăng đột biến làm quá tải dispatcher và storage trước worker.

## Liên quan
- [[event-driven-va-message-queue]] · [[multi-tenancy-va-co-lap-tenant]] · [[batching-va-round-trip]]
- [[meta-2021-foqs]] · [[meta-2022-foqs-disaster-ready]]
