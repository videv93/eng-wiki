---
type: "source"
company: "Wix"
year: 2021
year_note: "Ngày đăng 2021-05-30 (`article:published_time`; trang ghi \"Updated: Jul 4, 2021\")."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://www.wix.engineering/post/moving-velo-to-multiple-container-sites-the-why-the-how-and-the-lessons-learned"
tags: "Velo, Kore, Kubernetes, Warm pod pool, Cold start, Multi-tenant, Scheduler, Pod cache, Long tail, Async provisioning"
concepts: ["nen-tang-noi-bo-cho-service", "hot-partition-va-thundering-herd", "multi-tenancy-va-co-lap-tenant"]
fulltext: true
---
# Moving Velo to Multiple Container Sites: The Why, The How and The Lessons Learned

**[[wix]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.wix.engineering/post/moving-velo-to-multiple-container-sites-the-why-the-how-and-the-lessons-learned)

## Bối cảnh
- **Velo** (trước gọi là Corvid) cho người dùng Wix viết code backend và frontend cho site. Nó được thiết kế rất rẻ để phục vụ **hàng chục triệu khách nhỏ**: mỗi site chạy trên một container. Khách lớn xuất hiện thì cần chạy backend của một site trên nhiều container.
- Lưới tính toán cũ chạy Docker container không có orchestrator cấp cao, nên Wix phải tự viết cơ chế điều phối, phức tạp và khó scale. Họ dựng lại thành **Kore** (Kubernetes Orchestrated Runtime Engine).

## Thay đổi chính
- **Hai cách ngây thơ không dùng được** vì Wix có ràng buộc thời gian phản hồi chặt: tạo pod khi có request thì request đầu chậm (cold start); giữ một pod cho mỗi site thì lãng phí vì phân bố long tail (ít site nhiều traffic, rất nhiều site ít traffic).
- **Pool warm pod:** pod ở trạng thái "pooled" đã sẵn mọi thứ để phục vụ nhưng chưa gắn với site nào. Request tới: Dispatcher hỏi Scheduler theo `site_id`; chưa có pod thì Scheduler chọn ngẫu nhiên một pod pooled, khoá nó cho site, ghi vào **Pod Cache**; pod cài code của người dùng rồi phục vụ. Pod chỉ phục vụ site đó tới khi bị **thu hồi sau vài phút**; còn traffic thì lấy pod pooled khác.
- **"Scale miễn phí":** nhiều Scheduler không biết nhau; hai request đồng thời cho một site chưa có pod có thể tạo ra hai pod. Wix coi đó là hành vi bình thường: Pod Cache có nhiều pod cho một site thì chọn ngẫu nhiên.
- **Site nhiều pod:** một service cấu hình số pod tối đa cho mỗi site. Việc thêm pod chạy **bất đồng bộ** ngoài đường tìm dịch vụ chính: so số pod đang chạy (Pod Cache) với số tối đa; thiếu thì chỉ thêm **đúng một pod** mỗi lần, để tăng dần và tránh nhiều Scheduler cùng cấp thừa. Chấp nhận thừa vài pod vì lợi cho ổn định.

## Vì sao
- Theo Wix, giải pháp này là bước tiến tự nhiên của hệ đang chạy, không bẻ kiến trúc, nên làm nhanh; và "chạm tường" sớm bằng cách đưa lên production với người dùng thật là cách tìm ra chỗ thiếu ([[nen-tang-noi-bo-cho-service]]).
- Phân bố long tail khiến chi phí của "một đơn vị cho mỗi tenant" lớn; pool dùng chung rồi gắn tạm theo nhu cầu giữ được latency mà không trả cho tenant nhàn rỗi ([[hot-partition-va-thundering-herd]]).

## Bài học cho SWE
- Pool tài nguyên ấm + gắn tạm theo tenant là điểm giữa giữa cold start và giữ máy cho từng tenant.
- Với nhiều scheduler không phối hợp, tăng từng bước một và chấp nhận thừa nhỏ dễ hơn phối hợp chặt.
- Tách việc scale khỏi request path chính để không làm chậm request.

## Liên quan
- [[multi-tenancy-va-co-lap-tenant]]
- [[deno-2024-nen-tang-multi-tenant]] (isolate cho multi-tenant, giảm cold start lúc deploy) · [[wix-2021-hieu-nang-website-ha-tang]] · [[wix-2020-sap-xep-ci-cd]]
- [[nen-tang-noi-bo-cho-service]] · [[hot-partition-va-thundering-herd]]
