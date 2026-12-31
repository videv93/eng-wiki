---
type: "source"
company: "LinkedIn"
year: 2026
year_note: "Ngày đăng trong metadata: 11/6/2026."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.linkedin.com/blog/engineering/ai/semantic-search-for-ai-agents-at-scale-retrieval-and-ranking-for-linkedins-hiring-assistant"
tags: "Semantic search, Matryoshka embedding, IVFPQ, LLM judge, Lambda architecture"
concepts: ["vector-search-va-index-ann", "ha-tang-tim-kiem"]
fulltext: true
---
# MUSE: một embedding cho cả retrieval lẫn ranking trên hơn 1 tỉ hồ sơ (LinkedIn, 2026)

**[[linkedin]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.linkedin.com/blog/engineering/ai/semantic-search-for-ai-agents-at-scale-retrieval-and-ranking-for-linkedins-hiring-assistant)

> Số liệu là theo LinkedIn, 2026.

## Bối cảnh
Người tuyển dụng mô tả ứng viên bằng cả đoạn văn. Search theo thuộc tính gần như luôn có kết quả nhưng nhiều người không đạt. Search boolean chính xác hơn nhưng trả về rỗng cho gần nửa số query.

## Dạy model thế nào là "đạt"
1. Team sản phẩm viết định nghĩa "đủ điều kiện" thành policy.
2. Một LLM proprietary đóng vai giám khảo theo policy đó. Nhãn tốt, nhưng chỉ kịp làm hàng trăm nghìn.
3. Một model mở có reasoning bắt chước giám khảo để tạo hàng triệu nhãn.
4. Embedding model học từ các nhãn này, không học từ tín hiệu tương tác.

## Phục vụ
- **Một vector, hai cỡ:** bản cắt 2.048 chiều để tìm trên index IVFPQ, bản đủ 4.096 chiều làm feature cho ranker. Query chỉ embed một lần, p95 dưới 100 ms.
- **Giữ tươi:** mỗi ngày một job đọc CDC và embed lại hồ sơ đã đổi. Mỗi tuần dựng lại toàn bộ index và kho key-value, để vá những lần chạy hỏng hay event bị sót.
- **Lọc ngay khi quét:** hồ sơ không khớp thuộc tính được bỏ trước khi tính khoảng cách, nên latency phụ thuộc số kết quả trả về thay vì số cluster phải quét.

## Đánh giá
Trước khi A/B test, họ chạy lại query production với model mới và để giám khảo chấm. Xu hướng ở bước này đoán đúng chiều kết quả online.

## Kết quả
- Semantic search phủ 96% query, và số ứng viên lấy được gấp 2,1 lần boolean với chất lượng tương đương.
- A/B hai tuần: InMail gửi đi mỗi seat tăng 4,1%, trong khi số ứng viên đưa ra giảm khoảng 4%.

## Cái giá
Tìm xấp xỉ rồi mới lọc làm **hai lần mất mát nhân lên**: slot retrieval bị tốn cho người sẽ bị loại. LinkedIn ước tính lọc trước rồi quét chính xác sẽ cho thêm khoảng 30% ứng viên cùng chất lượng, và coi đó là việc tiếp theo.

## Bài học cho SWE
- Khi có filter sau ANN thì đo số kết quả còn lại sau filter, đừng chỉ đo recall của ANN (vì hai mức mất nhân với nhau).
- Khi cập nhật index bằng CDC thì vẫn dựng lại toàn bộ theo chu kỳ (vì event sót và job hỏng tích lại dần).

## Liên quan
- [[vector-search-va-index-ann]] · [[ha-tang-tim-kiem]]
- [[uber-2026-delivery-search-platform]] (cũng cắt chiều Matryoshka) · [[linkedin-2025-vllm-serving]] (nơi chạy model cho query)
