---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-02-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2026/02/09/data-center-engineering/building-prometheus-how-backend-aggregation-enables-gigawatt-scale-ai-clusters/"
tags: "Prometheus, Backend aggregation, BAG, Super spine, DSF, NSF, Jericho3, eBGP, UCMP, MACsec, Deep buffer, PFC, Oversubscription"
concepts: ["nen-tang-ml", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Building Prometheus: How Backend Aggregation Enables Gigawatt-Scale AI Clusters (2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/02/09/data-center-engineering/building-prometheus-how-backend-aggregation-enables-gigawatt-scale-ai-clusters/)

> Số liệu là theo Meta, năm 2026.

## Bối cảnh
- Prometheus là AI cluster 1 GW trải trên nhiều toà data center trong một region, nối hàng chục nghìn GPU. L2 fabric bên dưới là DSF hoặc Non-Scheduled Fabric (NSF).

## Thay đổi chính
- **Backend aggregation (BAG)** là tầng super spine Ethernet nối các L2 fabric với nhau và với backbone; capacity giữa hai region tới 16–48 Pbps.
- BAG được đặt phân tán theo vùng, mỗi BAG phục vụ các L2 fabric trong giới hạn khoảng cách, buffer và latency. Giữa các BAG dùng topology planar (một-một theo plane) hoặc spread (rải link qua nhiều switch) tuỳ quy mô site và lượng fiber.
- Oversubscription từ L2 lên BAG khoảng 4,5:1 (NSF là 4,98:1). Routing bằng eBGP có thuộc tính link bandwidth để chạy UCMP; link giữa các BAG dùng MACsec. Chống blackhole bằng drain cả plane BAG và route aggregation có điều kiện.

## Vì sao
- BAG phân tán giữ khoảng cách từ mép L2 ngắn, điều cần cho switch NSF buffer nông; đoạn BAG–BAG dài nên dùng switch deep buffer để có headroom cho PFC lossless.
- Cái giá theo bài: planar dễ quản lý nhưng dồn failure domain; spread tăng path diversity.

## Bài học cho SWE
- Khi kéo một network lossless qua khoảng cách xa, đặt deep buffer ở đoạn dài và giữ đoạn ngắn cho switch buffer nông, vì headroom cho PFC tăng theo độ dài cáp.

## Liên quan
- [[nen-tang-ml]] · [[do-tin-cay-va-multi-region]]
- [[meta-2025-disaggregated-scheduled-fabric]] · [[meta-2025-10x-backbone]]
