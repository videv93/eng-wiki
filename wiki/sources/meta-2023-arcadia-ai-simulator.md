---
type: "source"
company: "Meta"
year: 2023
year_note: "Bài đăng 2023-09-07 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2023/09/07/data-infrastructure/arcadia-end-to-end-ai-system-performance-simulator/"
tags: "Arcadia, AI cluster, Simulation, Training cluster, Network simulation, Workload synthesizer, Chakra, Source of truth"
concepts: ["nen-tang-ml", "load-test-va-capacity"]
fulltext: true
---
# Arcadia: An end-to-end AI system performance simulator (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/09/07/data-infrastructure/arcadia-end-to-end-ai-system-performance-simulator/)

> Số liệu là theo Meta, năm 2023. Bài không nêu số liệu đo độ chính xác hay quy mô cluster.

## Bối cảnh
- Hiệu năng AI cluster phụ thuộc compute, memory, network và nhiều yếu tố khác (tham số model, phân bổ workload, job scheduler, topology, phần cứng). Tối ưu từng trụ cột riêng chỉ ra tối ưu cục bộ.
- Bài nêu năm khó khăn: hệ thống phân tán lớn; nhiều tầng tham số (từ physical network tới application, Meta kiểm soát cả stack) nên tìm tham số tốt là lặp lâu; vận hành (một component hỏng làm job rollback về checkpoint và mất tiến độ); workload đa dạng và khó dự báo; và không có common source of truth khiến các team network, compute, storage dựa trên giả định lỗi thời của nhau và làm việc trùng.

## Thay đổi chính
**Arcadia** là framework mô phỏng thống nhất hiệu năng compute, memory, network của AI training cluster.
1. **Input:** kế hoạch dài hạn của hệ thống AI và model, network topology và routing, floor plan data center, phân bố workload, thông số phần cứng, failure domain.
2. **Core:** một orchestrator điều phối mô phỏng job scheduling, compute, memory và network ở nhiều mức; **AI workload synthesizer** học từ phân bố production để sinh workload đại diện.
3. **Output:** metric hiệu năng training và inference, mức dùng tài nguyên, độ tin cậy và availability.
4. **Feedback loop** giữa network và compute được mô hình hoá (khác roofline analytic) nên ước lượng sát đo đạc production, theo bài.
5. **Độ chi tiết chọn được:** user chỉ quan tâm application bỏ qua chi tiết thấp để chạy nhanh; ai cần xem hành vi phần cứng network dùng mô phỏng mức packet.

## Vì sao
- Mục tiêu là một source of truth thống nhất mà mọi stakeholder đồng ý, làm khung chung cho co-design phần cứng, network, job scheduling và hệ thống AI, thay vì mỗi team tự tối ưu.
- Dùng cho: cluster utilization và fragmentation, tác động của network và phần cứng lên job, phân tích job profile, đánh giá reliability và availability, tối ưu lịch maintenance và job scheduling. Mô phỏng cho phép audit maintenance network và lập lịch ít ảnh hưởng job nhất.
- Bài không nêu độ lệch giữa mô phỏng và production, cũng không nêu chi phí chạy mô phỏng. Hướng tiếp theo: framework cho vận hành production, framework gợi ý topology/routing, và nhận input từ Chakra (MLCommons).

## Bài học cho SWE
- Khi nhiều team cùng tối ưu một hệ thống đa tầng, dựng một simulator dùng chung làm source of truth (vì mỗi team tự đo sẽ dựa trên giả định cũ về tầng khác).
- Khi cần dự đoán tác động của thay đổi lên cluster lớn, mô hình hoá feedback loop giữa network và compute (vì ước lượng analytic thuần không phản ánh tương tác giữa hai thứ).

## Liên quan
- [[nen-tang-ml]] · [[load-test-va-capacity]]
- [[meta-2024-roce-ai-training]] · [[meta-2024-llm-training-at-scale]] · [[meta-2024-genai-infrastructure]]
