---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-11-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2015/11/19/data-center-engineering/open-networking-advances-with-wedge-and-fboss/"
tags: "Wedge, FBOSS, fbossdeploy, Canary, Warm Boot, Nonstop forwarding, Circular dependency, Control plane, CoPP, BGP, Routing loop, Open Compute"
concepts: ["deploy-va-release-an-toan", "su-co-va-postmortem", "load-shedding-va-backpressure"]
fulltext: true
---
# Open networking advances with Wedge and FBOSS (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2015/11/19/data-center-engineering/open-networking-advances-with-wedge-and-fboss/)

> Theo Facebook, 2015: một năm sau khi giới thiệu Wedge/FBOSS (2014; bài open source 3/2015: [[meta-2015-fboss-wedge]]), từ vài switch lên vài nghìn switch trong production. Fabric phía trên: [[meta-2014-data-center-fabric]]. Phần đóng góp thiết kế cho OCP wiki không tóm.

## Bối cảnh
- FBOSS phải nhận feature và bug fix mỗi tuần như service thường, trên hàng nghìn rack switch, mà không mất traffic.

## Thay đổi chính
- **fbossdeploy** (dựa trên tool deploy của Proxygen): push chậm tới nhóm canary rồi mới rộng. Theo dõi trước/sau push là chưa đủ: lỗi restart FBOSS agent chỉ lộ khi agent sync state xuống phần cứng, và routing daemon không announce lại VIP (qua BGP giữa server và rack switch) thì kiểm reachability của server không bắt được, nên cần monitoring ở mức service trong lúc upgrade.
- **Nonstop forwarding:** Warm Boot của ASIC Broadcom giữ forwarding khi agent restart. Monitoring chi tiết ban đầu vẫn thấy error spike ngắn mỗi lần update tuần; sau khi điều tra kỹ thì lossless trong mọi cấu hình.
- **Incident do coi switch như server:**
  1. Process management service dùng chung rollout dần trên fleet, nhưng nhiều team không đưa Wedge vào nhóm rollout sớm; một bug riêng của Wedge làm service đó crash trên Wedge.
  2. Incident lộ ra circular dependency: service mà FBOSS cần lúc khởi động phải gọi master node trong region, nếu mọi switch của region cùng down thì deadlock. Nay Wedge nằm trong rollout sớm của mọi hạ tầng chung mà FBOSS dùng, và không còn circular dependency.
- **Bảo vệ CPU:** giới hạn cứng traffic từ ASIC lên CPU và ưu tiên traffic control plane. Ca debug: fabric switch announce route aggregate cho các rack bên dưới; backup group của rack switch announce subnet của nhau để có đường dự phòng khi đứt link. Khi cả một rack switch down, trong lúc các peer rút backup route có một routing loop rất ngắn tới khi hết TTL, packet bị đẩy lên CPU; ở data rate của Facebook, burst đó đủ làm CPU không giữ nổi BGP session, làm tình hình tệ hơn.

## Vì sao
- CPU switch quá tải thì tụt lại việc control plane (gửi routing message, lập trình ASIC) và lúc đó traffic outage xuất hiện; chặn traffic lên CPU giữ control plane sống trong mọi kịch bản như vậy.
- Bài không nêu cái giá của giới hạn CPU hay của monitoring mức service.

## Bài học cho SWE
- Khi thiết bị network dùng chung hạ tầng service với server thì đưa nó vào nhóm rollout sớm của mọi thành phần chung (vì rollout dần chỉ bảo vệ những gì có mặt trong nhóm đầu).
- Khi một thành phần nằm dưới cả network thì kiểm rằng nó khởi động được khi mọi thứ trong region cùng down (vì circular dependency chỉ lộ ra đúng lúc phục hồi).

## Liên quan
- [[deploy-va-release-an-toan]] · [[su-co-va-postmortem]] · [[load-shedding-va-backpressure]]
- [[meta-2015-fboss-wedge]] · [[meta-2014-data-center-fabric]] · [[meta-2014-proxygen]]
