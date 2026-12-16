---
type: "source"
company: "Meta"
year: 2021
year_note: "Bài đăng 2021-07-29 (trong URL), trước 28/10/2021 nên bài là của Facebook. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2021/07/29/data-infrastructure/linear-programming/"
tags: "Linear programming, ML features, Capacity planning, Feature selection, CVXPY, Feature compression, Ads ranking"
concepts: ["nen-tang-ml", "load-test-va-capacity", "chi-phi-ha-tang"]
fulltext: true
---
# A linear programming approach for optimizing features in ML models (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2021/07/29/data-infrastructure/linear-programming/)

> Số liệu là theo Facebook, năm 2021. Bài là ví dụ mô hình hoá, không nêu số liệu capacity thật.

## Bối cảnh
- Feature mới là nguồn chính của cải thiện model (ví dụ model dự đoán xác suất user hành động trên một ad). Feature phức tạp hơn đòi nhiều hơn từ infrastructure: có feature tốn memory, có feature tốn CPU hay storage ở service khác.
- Capacity không vô hạn; nhận mọi feature sẽ làm capacity cạn và chậm tốc độ iterate. Trước đây feature approval làm thủ công: các team tự tính số feature hỗ trợ được và ROI của việc tăng capacity. Với nhiều model iterate liên tục, cách này không scale.

## Thay đổi chính
Facebook mô hình hoá bài toán chọn feature thành **linear programming** (do data scientist nhúng trong team engineering làm).
1. Mỗi feature có gain (đóng góp cho model) và cost ở một hay nhiều service (Service A, Service B).
2. Biến quyết định là vector 0/1 `x`: chọn bản đầy đủ, chọn bản nén, hoặc bỏ; không được chọn cả hai bản của một feature.
3. Mục tiêu là tối đa tổng gain; ràng buộc là tổng cost không vượt capacity từng service; feature nén chịu giảm gain và tốn thêm capacity Service B, một vài feature bắt buộc có mặt để bật nén.
4. Giải bằng NumPy và CVXPY với biến boolean.
5. Chạy lại bài toán với capacity khác nhau để vẽ đường gain theo capacity. Cho thấy đầu tư thêm memory, compute hay storage cho service nào có lợi nhất, và khi Service B tăng thì cần ít Service A hơn cho cùng gain.

## Vì sao
- Chọn theo gain lớn nhất làm một feature to chiếm chỗ của hai feature nhỏ có tổng gain cao hơn; chọn theo gain trên đơn vị cost thì bỏ sót feature kém hiệu quả mà vẫn còn chỗ chứa. Bài nêu hai heuristic này để cho thấy vì sao cần giải bài toán tối ưu.
- Capacity thực ra di chuyển được và nhiều dự án cạnh tranh cùng tài nguyên, nên cần trả lời được cả các câu "nén feature có đáng thời gian kỹ sư không" và "tăng Service A thì gain đổi thế nào".
- Bài không nêu kết quả đo trên production (số feature chọn thêm, capacity tiết kiệm).

## Bài học cho SWE
- Khi nhiều team tranh một pool capacity chung, hãy khai báo gain và cost của từng lựa chọn rồi giải tối ưu thay vì duyệt tay (vì duyệt tay không scale theo số model và dịch vụ).
- Khi cần quyết định đầu tư capacity, chạy lại bài toán với capacity thay đổi để lấy đường gain (vì nó định lượng được ROI của từng service).

## Liên quan
- [[nen-tang-ml]] · [[load-test-va-capacity]] · [[chi-phi-ha-tang]]
- [[meta-2022-ml-data-ingestion]] · [[meta-2024-maintaining-ai-capacity]]
