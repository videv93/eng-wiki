---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-09-07 (trong URL); paper trình bày ở SIGCOMM 2022. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2022/09/07/developer-tools/network-entitlement/"
tags: "Network Entitlement, Backbone, WAN, Bandwidth quota, Class of service, QoS, SLO, Hose model, Conforming traffic, Packet marking, Production drill, Work-conserving"
concepts: ["multi-tenancy-va-co-lap-tenant", "load-shedding-va-backpressure"]
fulltext: true
---
# Network Entitlement: A contract-based network sharing solution (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2022/09/07/developer-tools/network-entitlement/)

> Theo Meta, năm 2022. Bài blog tóm paper SIGCOMM 2022 và không có số đo kết quả.

## Bối cảnh
- Backbone của Meta nối PoP và hàng trăm data center; mỗi service (Ads, Storage, News Feed) là một khách hàng riêng với nhu cầu bandwidth, availability, latency khác nhau. Fiber khan hiếm.
- QoS ưu tiên traffic quan trọng nhưng không cô lập: một service đột ngột tăng traffic làm hại mọi service cùng class và các class thấp hơn.
- Khi có gián đoạn, khó biết lỗi do service dùng network sai hay do network quản lý kém, nên mất nhiều công phân tích. Service phải ước traffic theo từng cặp data center, việc đòi hiểu cả độ phức tạp của network.
- Trước đây Meta cố bảo vệ backbone tuyệt đối, dẫn tới khó khăn về nguồn cung và hiệu quả; nay coi network là tài nguyên hữu hạn.

## Thay đổi chính
Mỗi service ký một hợp đồng: quota bandwidth theo region và class of service, kèm SLO.
1. **Service** dự báo nhu cầu theo hose model (tổng traffic ra hoặc vào một data center), không cần traffic matrix.
2. **Hệ thống cấp quyền** tổng hợp nhu cầu, các kiểu hỏng có thể xảy ra (đứt fiber) và capacity để quyết định quota đáp ứng được SLO. Phép tính này quá nặng cho mọi service, nên nó chỉ tính riêng cho nhóm nhỏ service "high-touch" chiếm phần lớn traffic.
3. **End host** đánh dấu packet vào class QoS theo hợp đồng và đánh dấu lại phần vượt quota thành nonconforming, đi vào queue ưu tiên thấp riêng trên thiết bị network.
4. **Thiết bị network** chỉ drop khi có congestion; còn capacity thì traffic vượt quota vẫn đi (work-conserving).
5. **Team network** chạy drill vài tháng một lần, tạo congestion thật có kiểm soát để kiểm chính sách cô lập.

## Vì sao
- Hợp đồng chia rõ trách nhiệm: traffic trong quota mà bị hỏng là lỗi network; vượt quota là lỗi service. Phân tích incident nhanh hơn.
- Hạ class phần vượt thay vì cắt thì service có burst vẫn dùng được capacity rảnh, còn service tuân thủ cùng class được bảo vệ.
- Hose model cho service dự báo bandwidth như dự báo compute và storage.
- Bài không nêu cái giá cho service, ví dụ công dự báo hay phần traffic bị hạ class khi congestion.

## Bài học cho SWE
- Khi nhiều team dùng chung một tài nguyên network khan hiếm, cấp quota có SLO cho từng team và chỉ hạ ưu tiên phần vượt khi có congestion, vì cắt cứng làm phí capacity rảnh còn không có quota thì không ai chịu trách nhiệm.

## Liên quan
- [[multi-tenancy-va-co-lap-tenant]] · [[load-shedding-va-backpressure]]
- [[meta-2021-network-hose]] · [[meta-2022-global-capacity-management]]
