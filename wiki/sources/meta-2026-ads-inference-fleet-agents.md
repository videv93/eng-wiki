---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-12-07 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2026/12/07/ml-applications/from-domain-expertise-to-ai-agents-scaling-ads-inference-fleet-optimization-at-meta/"
tags: "ASEA, Agent orchestration, Autoscaling, Load balancing, Canary, Capacity, Domain skills"
concepts: ["load-test-va-capacity", "chi-phi-ha-tang", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# ASEA: agent tối ưu capacity cho fleet ads inference (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/12/07/ml-applications/from-domain-expertise-to-ai-agents-scaling-ads-inference-fleet-optimization-at-meta/)

> Theo Meta, 2026. Kết quả là của bốn tháng đầu, trên dịch vụ ads inference.

## Bối cảnh
Fleet inference cần headroom, nhưng ranh giới giữa headroom cần và capacity thừa trôi theo model, hardware và traffic: policy bám sai bottleneck, scale-down window quá dài, routing lệch, deployment bỏ hoang. Default bảo thủ giữ model ổn định nhưng bỏ phí capacity.

## Thay đổi chính
ASEA là orchestrator trên ba lớp:
1. Shared data layer cho mọi subagent cùng một bằng chứng (capacity, latency, load test, config).
2. Domain skill ghi tín hiệu cần đọc và cả khi nào không được đề xuất.
3. Subagent soạn đề xuất; engineer duyệt, rollout qua canary có rollback.

Retire deployment chỉ khi utilization gần 0 nhiều tuần, hai nguồn telemetry cùng không thấy traffic, vẫn giữ replica và không mới tạo. Một agent còn rà config change đã lên production để bắt regression hiệu quả.

## Vì sao
Việc điều tra lặp lại, đọc nhiều, chạy song song được và kiểm được bằng số. Kết quả: khoảng hai phần ba mục tiêu capacity efficiency; một model cần gấp đôi compute mỗi request chạy trên footprint gần bằng model trước, nhờ gộp request thành batch lớn hơn và rút scale-down window từ sáu giờ xuống một giờ (giảm khoảng 50% capacity so với deploy ngây thơ).

## Cái giá
Gộp batch đổi một chút latency. Agent tìm cơ hội nhanh hơn tốc độ chứng minh an toàn: canary còn làm tay, hai người có thể test chồng nhau. Meta đang dựng hệ validation theo stage, tách khỏi agent đề xuất.

## Bài học cho SWE
- Khi agent đề xuất thay đổi production thì để hệ độc lập quyết định đạt hay không (vì agent không được tự đặt safeguard cho mình).
- Khi định xoá thứ "không có traffic" thì đòi nhiều tín hiệu (vì log có thể sampled hoặc không phủ hết path).

## Liên quan
- [[load-test-va-capacity]] · [[chi-phi-ha-tang]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2024-tail-utilization-ads-inference]] · [[meta-2026-agent-capacity-efficiency]]
