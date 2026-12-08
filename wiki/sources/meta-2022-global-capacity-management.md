---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-09-06 (trong URL); bài đi kèm talk Systems @Scale. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2022/09/06/data-center-engineering/viewing-the-world-as-a-computer-global-capacity-management/"
tags: "Global capacity management, Global Reservations, Regional Fluidity, RAS, Twine, Disaster-readiness buffer, Mixed-integer linear programming, Solver, Orchestrator, Demand source, Distributed tracing, Region"
concepts: ["do-tin-cay-va-multi-region", "chi-phi-ha-tang", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Viewing the world as a computer: Global capacity management (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2022/09/06/data-center-engineering/viewing-the-world-as-a-computer-global-capacity-management/)

> Số liệu là "theo Meta", năm 2022. Ví dụ số máy trong bài là giả định minh hoạ; bài tự nhận hành trình mới xong "1%".

## Bối cảnh
- Meta có 14 data center region. Twine và RAS (cấp phát tài nguyên theo region) đã giúp service owner không cần biết máy nào trong một region, nhưng mọi đảm bảo capacity vẫn chỉ ở mức region.
- Service owner tự hard-code region và tự tính capacity dự phòng cho disaster readiness. Hạ tầng không biết vì sao họ chọn region đó, nên khó dời capacity khi mở region mới, decommission hay thay phần cứng.

## Thay đổi chính
Meta chia service thành hai loại và làm hai hệ thống:
1. **Global Reservations** (cho service chịu được latency, ví dụ upload file lớn): service owner tạo một reservation toàn cục, ví dụ 300 server ở Bắc Mỹ và chịu được mất một region. **Solver** chọn cách chia, ví dụ 150 server ở mỗi trong ba region (tổng 450), hoặc 30 server ở mỗi trong 11 region; rồi sinh regional reservation cho RAS. Twine được sửa để cấp container trên reservation toàn cục.
2. **Solver** mô tả bài toán thành mixed-integer linear programming: mỗi máy gán cho đúng một reservation, tổng máy trừ region lớn nhất vẫn phải đủ lượng yêu cầu, mục tiêu ví dụ là ít server nhất.
3. **Regional Fluidity** (cho service nhạy latency, ví dụ xem ảnh, video): distributed tracing gán mỗi request về một demand source (app Facebook, app Instagram); global load balancer dời từng demand source độc lập; request đã vào region thì xử lý xong trong region đó.
4. **Orchestrator** dời một demand source từ region A sang B theo thứ tự: thêm capacity ở B, thêm replica job Twine ở B, tăng traffic ở B và giảm ở A, giảm replica ở A, thu hồi capacity ở A. Với service shard toàn cục, nó yêu cầu dựng shard replica ở region mới trước khi dời traffic và bỏ replica cũ trước khi thu nhỏ job.

## Vì sao
- Rải reservation qua nhiều region làm buffer dự phòng nhỏ đi: tính từ ví dụ của bài, ba region cần thêm 50% máy, 11 region chỉ thêm 10%.
- Reservation khai báo theo ý định (vùng, chịu mất một region) chứ không theo region cụ thể, nên hạ tầng tự dời capacity khi region thay đổi mà vẫn giữ đúng ý định.
- Service nhạy latency không dời riêng được vì phải ở gần dependency upstream và downstream; dời theo demand source thì cả chuỗi service cùng đi. Capacity phải lên trước khi dời traffic, không thì service ở region đích bị quá tải.
- Region đồng nhất hơn (loại compute, loại storage) giúp phần cứng dễ thay thế nhau và giảm điện năng bị kẹt do lệch giữa nhu cầu service và phần cứng của region.
- Cái giá theo bài: mỗi lần dời phải tạm giữ capacity ở cả hai region (chi phí tăng tạm thời), vài bước vẫn cần người, và service stateful, multi-tenant như database, cache chưa dời tự động được vì copy dữ liệu mất thời gian.

## Bài học cho SWE
- Khi capacity dự phòng cho mất một region là bắt buộc, cho service owner khai báo yêu cầu theo vùng và mức chịu lỗi thay vì từng region, vì solver rải capacity qua nhiều region sẽ cần ít buffer hơn và dời được khi region thay đổi.
- Khi dời traffic của service nhạy latency giữa region, thêm capacity và replica ở đích trước rồi mới dời traffic, sau đó mới thu nhỏ nguồn, vì đảo thứ tự sẽ làm quá tải region đích.

## Liên quan
- [[do-tin-cay-va-multi-region]] · [[chi-phi-ha-tang]] · [[nen-tang-noi-bo-cho-service]]
- [[meta-2019-twine]] · [[meta-2020-workload-placement-fault-tolerance]] · [[meta-2020-shard-manager]]
