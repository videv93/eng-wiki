---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-08-24 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 68)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2026/08/24/networking-traffic/metaroce-rdma-transport-ai-ethernet/"
tags: "MetaRoCE, RDMA, RoCEv2, Packet spraying, Multipath, SACK, ECN, Congestion control, Incast, OCP"
concepts: ["he-thong-do-tre-thap", "load-shedding-va-backpressure", "transport-protocol"]
fulltext: true
---
# MetaRoCE: A New RDMA Transport Built for AI-Scale Ethernet (2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/08/24/networking-traffic/metaroce-rdma-transport-ai-ethernet/)

> Số liệu là theo Meta, năm 2026.

## Bối cảnh
- Trong collective như all-reduce, transfer chậm nhất quyết định tốc độ cả job. Meta đã chạy training trên RoCEv2 ([[meta-2024-roce-ai-training]]) và nay nhắm tới cluster triệu GPU nhiều plane.
- RoCE chuẩn cần frame tới đúng thứ tự và dựa vào PFC (lossless), nên cản packet spraying, thứ mang lại hiệu năng trên fabric nhiều plane.

## Thay đổi chính
MetaRoCE đặt logic ở NIC thay vì switch:
1. **NIC** chia connection thành nhiều path (mỗi path một UDP source port làm entropy ECMP) và rải packet qua chúng.
2. **Mỗi packet** mang địa chỉ đích trong memory, nên **NIC bên nhận** ghi thẳng, không cần reorder buffer.
3. **Bên nhận** trả SACK 256 bit theo path; vì mỗi path có thứ tự riêng, khoảng trống là packet loss và **bên gửi** gửi lại đúng packet đó ngay.
4. **Congestion control** chạy hai phía: AIMD theo ECN ở bên gửi với window theo path, và **bên nhận** báo trong mỗi ACK phần bandwidth chia cho sender đó.
5. **Một connection** mang nhiều ordered stream trên nhiều path dưới một congestion controller, thay cho hàng chục queue pair mỗi cặp node.

Fabric chỉ cần ECN và ECMP, không PFC; Verbs API giữ nguyên.

## Vì sao
- Mỗi path có RTT và window riêng nên NIC phân biệt congestion với hỏng link; một link hỏng chỉ làm chậm một path.
- Rate hint từ bên nhận cho bên gửi tốc độ đúng ngay thay vì dò dần; theo bài incast hết trong một hai round trip.
- Kết quả trên cluster 64 node GPU AMD so với RoCEv2: throughput cao hơn, flow completion time thấp hơn; giữ khoảng 86% throughput khi mất 1% gói; throughput tăng tuyến tính theo số plane (4 và 8 plane).
- Bài không đưa số tuyệt đối và mới thử ở 64 node; spec và bộ test compliance mở qua OCP.

## Bài học cho SWE
- Khi network có nhiều đường song song, để endpoint quản lý từng path thay vì đòi fabric giữ thứ tự, vì endpoint biết dữ liệu thuộc về đâu còn switch chỉ thấy packet.
- Khi nhiều sender cùng dồn vào một receiver, để receiver báo phần rate cho từng sender, vì chỉ dựa vào tín hiệu congestion phía gửi thì phải dò nhiều round trip.

## Liên quan
- [[transport-protocol]]
- [[he-thong-do-tre-thap]] · [[load-shedding-va-backpressure]]
- [[meta-2024-roce-ai-training]] · [[meta-2025-disaggregated-scheduled-fabric]] · [[meta-2026-prometheus-gigawatt-supercluster]]
