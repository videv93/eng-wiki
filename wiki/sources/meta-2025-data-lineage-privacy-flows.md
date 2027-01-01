---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-01-22 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/01/22/security/how-meta-discovers-data-flows-via-lineage-at-scale/"
tags: "Data lineage, PAI, Privacy Probes, Static analysis, Runtime instrumentation, Policy Zones, Policy Zone Manager"
concepts: ["pipeline-du-lieu-va-analytics", "bao-mat-ha-tang-va-secret", "data-quality-va-catalog"]
fulltext: true
---
# How Meta discovers data flows via lineage at scale (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/01/22/security/how-meta-discovers-data-flows-via-lineage-at-scale/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Data lineage là bước discovery của Privacy Aware Infrastructure (PAI) và là điều kiện trước của Policy Zones (kiểm soát information flow): nó trả lời "dữ liệu từ đâu đến, đi đâu" để biết đặt privacy control ở đâu.
- Lineage chỉ làm được sau khi inventory, schematization và annotation đưa hàng triệu data asset vào một catalog chung, việc mà theo bài mất nhiều năm.
- Cách truyền thống (data flow diagram và spreadsheet vẽ tay) không scale với hàng tỉ dòng code liên tục đổi.

## Thay đổi chính
Meta thu tín hiệu data flow bằng nhiều kỹ thuật cho từng loại hệ thống, minh hoạ với dữ liệu "religion" của Facebook Dating:
1. **Web (function-based systems)**: static analysis mô phỏng thực thi để vẽ flow và phát tín hiệu chất lượng (độ tin cậy là true positive), cộng **Privacy Probes** là instrumentation ở framework và library tại điểm source và sink (logging framework).
2. Probes lấy mẫu payload ở source và sink trong cùng request, kèm timestamp, asset ID và stack trace, rồi so khớp thành hai tập: **match-set** (khớp chính xác hoặc chứa nhau, độ tin cậy cao) và **full-set** (mọi cặp source/sink trong request, có noise nhưng giữ được flow đã bị biến đổi, gửi cho người duyệt).
3. **Batch (data warehouse, AI)**: lineage lấy từ phân tích SQL và hệ thống xử lý batch.
4. Lineage graph được lọc thành subgraph theo loại dữ liệu cần bảo vệ; công cụ **Policy Zone Manager** dùng nó để tìm các asset downstream cần áp control, và sau đó lineage tiếp tục giám sát flow liên tục.

## Vì sao
- Static analysis thiếu dữ liệu runtime nên sinh false positive từ code không chạy; Privacy Probes bù bằng tín hiệu runtime, còn static analysis phủ cả các nhánh chưa được chạy trong mẫu.
- Dùng cả hai kỹ thuật cùng lúc để tăng độ chính xác khi lần theo data flow, thay vì tin một nguồn.
- Lineage giúp rollout privacy control hiệu quả vì chỉ ra điểm tích hợp tối ưu và cho phép xác minh liên tục sau khi rollout.
- Cái giá: Probes chỉ lấy mẫu payload trong memory và full-set còn noise nên cần người duyệt; bài nói rõ mỗi bước nền (inventory, schematize, annotate) tốn nhiều năm.

## Bài học cho SWE
- Khi cần biết dữ liệu nhạy cảm đi đâu trong hệ thống lớn, kết hợp static analysis với instrumentation runtime ở source và sink (vì mỗi cách tự nó có false positive hoặc bỏ sót nhánh chưa chạy).
- Khi muốn áp privacy control, làm lineage trước để chọn điểm áp (vì áp mù vào mọi asset tốn công và dễ sót).

## Liên quan
- [[data-quality-va-catalog]]
- [[pipeline-du-lieu-va-analytics]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2024-privacy-aware-infrastructure]] · [[meta-2023-automating-data-removal]] · [[meta-2019-zoncolan]]
