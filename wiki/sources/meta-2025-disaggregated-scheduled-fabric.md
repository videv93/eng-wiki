---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-10-20 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/10/20/data-center-engineering/disaggregated-scheduled-fabric-scaling-metas-ai-journey/"
tags: "Disaggregated Scheduled Fabric, DSF, VOQ, Packet spraying, Credit-based scheduling, FBOSS, RDMA, Elephant flow, ECMP, Input Balanced Mode, BGP, AI cluster"
concepts: ["nen-tang-ml", "load-shedding-va-backpressure"]
fulltext: true
---
# Disaggregated Scheduled Fabric: Scaling Meta’s AI Journey (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/10/20/data-center-engineering/disaggregated-scheduled-fabric-scaling-metas-ai-journey/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Training dùng RDMA trên UDP chạy trên IP fabric kiểu Clos gặp ba vấn đề: elephant flow làm nghẽn link nó được hash vào và gây head-of-line blocking; ít flow (entropy thấp) nên hash kém dù fabric còn capacity; bandwidth giữa các link lệch lớn, buộc phải cấp dư fabric.
- Ba cách đã thử đều thiếu: BGP policy ghim traffic vào uplink theo đích (không xử lý được lúc lỗi, khi đó quay về ECMP); ECMP có tính load (khó tinh chỉnh, gói tới sai thứ tự, hại RDMA); traffic engineering tính trước pattern theo model rồi cấu hình leaf (quá phức tạp khi network lớn, tập trung nên phản ứng chậm với lỗi).

## Thay đổi chính
- **Tách chassis switch thành thiết bị rời.** Interface node (RDSW, chip deep buffer Jericho3-AI) nối ra ngoài và lo routing; fabric node (FDSW, chip Ramon3) chỉ chuyển cell, không cần routing Layer 3. Bên ngoài nhìn tập này như một switch duy nhất. Control plane là FBOSS, sync state giữa node qua FBOSS State DataBase.
- **Đường đi của một gói qua DSF:**
  1. **RDSW ingress** đưa gói vào virtual output queue theo cổng đích và lớp dịch vụ, rồi xin credit từ RDSW egress.
  2. **RDSW egress** cấp credit theo tình trạng path, mức nghẽn và bandwidth.
  3. **RDSW ingress** cắt gói thành cell và rải (spray) trên mọi path qua các FDSW.
  4. **Phần cứng RDSW egress** ráp lại cell và giao cho host đúng thứ tự.
- **Topology**: hai plane giống nhau tạo L1 zone; bốn L1 zone nối qua tầng spine (SDSW) thành L2 zone non-blocking cho 18K GPU 800G; năm L2 zone nối qua super-spine L3 bằng edge PoD (iBGP với add-path bên trong, eBGP ra super-spine), oversubscribed 4,5:1.
- **Input Balanced Mode**: khi một link hỏng, thiết bị ngừng quảng bá reachability trên một số link đầu vào chọn ngẫu nhiên, sao cho input bandwidth không vượt output, và việc này lan dần qua các tầng.

## Vì sao
- Spray cell trên mọi path thay cho hash nên elephant flow và entropy thấp không còn gây va chạm; hardware ráp lại theo thứ tự nên RDMA không bị gói sai thứ tự. Credit từ phía nhận cùng VOQ giữ fabric lossless mà không cần cấu hình tay hay traffic engineering.
- Cách model được shard khiến ít traffic đi qua super-spine, nên oversubscription 4,5:1 là đủ.
- Input Balanced Mode báo cho các tầng trên gửi ít đi theo tỉ lệ, nên một link hỏng ở xa không gây nghẽn nặng ở fabric và spine.
- Cái giá theo bài: ở tầng super-spine L3, vấn đề entropy và fat flow quay lại, chỉ nhẹ hơn vì traffic ít.

## Bài học cho SWE
- Khi workload có ít flow nhưng rất lớn, cân nhắc rải ở mức nhỏ hơn flow (cell, chunk) rồi ráp lại ở đích, vì mọi cách chia theo hash của flow đều va chạm khi flow ít.
- Khi một phần capacity hỏng, lan thông tin capacity giảm lên phía gửi để họ tự giảm theo tỉ lệ, vì nghẽn sinh ra ở chỗ input vượt output chứ không ở chỗ hỏng.

## Liên quan
- [[nen-tang-ml]] · [[load-shedding-va-backpressure]]
- [[meta-2024-roce-ai-training]] · [[meta-2025-10x-backbone]] · [[meta-2021-bgp-data-center]]
