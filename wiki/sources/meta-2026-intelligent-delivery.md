---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-11-11 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/"
tags: "Resource allocation, Marginal utility, Tail latency SLO, Traffic shifting, Heterogeneous fleet, AI agents"
concepts: ["nen-tang-ml", "he-thong-do-tre-thap", "chi-phi-ha-tang"]
fulltext: true
---
# Intelligent Delivery: phân bổ compute theo lợi ích biên (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/)

> Theo Meta, 2026. Mức tăng ~10% là cộng dồn 2017 đến nửa đầu 2026.

## Bối cảnh
Model ads lớn nhanh hơn hardware. Một đơn vị compute thêm cho lợi ích rất khác nhau theo request, model, chip; tối ưu cục bộ không cho tối ưu toàn cục, và điểm tối ưu liên tục dịch chuyển.

## Thay đổi chính
1. Resource Core Model chạy một lần trước retrieval, dự đoán request nào đáng thêm compute; model chuyên biệt ước lượng outcome, compute, latency.
2. Infrastructure dịch traffic giữa region theo chu kỳ phút tới khi hiệu quả biên cân bằng.
3. Workload được gán cho hardware theo benchmark từng cặp workload–SKU.
4. Trên host, bài toán tối ưu có ràng buộc trong tail-latency SLO cắt việc nặng mà ít tác dụng trước.
5. Agent đọc code, design doc và log thí nghiệm, đề xuất vài thay đổi; kỹ sư duyệt.

## Vì sao
Segment và luật tay không theo kịp số signal. Cách mới xác định request lợi nhất tốt hơn khoảng 20% offline. Các quyết định gắn chặt (dịch traffic đổi load host) nên kiểm trong môi trường hardware closed-loop.

## Cái giá
Constrained optimization tự động thử trước đó cứng và chậm, chỉ phủ vài knob. Lever làm cho CPU phải nghĩ lại trên GPU, vốn chia theo khối nguyên.

## Bài học cho SWE
- Khi capacity cố định thì cho request theo lợi ích biên chứ không chia đều (vì cùng một compute cho kết quả khác nhau).
- Khi nhiều tầng phân bổ phụ thuộc nhau thì kiểm end-to-end (vì sửa một tầng làm đổi load của tầng khác).

## Liên quan
- [[nen-tang-ml]] · [[he-thong-do-tre-thap]] · [[chi-phi-ha-tang]]
- [[meta-2026-adaptive-ranking-model]] · [[meta-2026-ads-inference-fleet-agents]]
