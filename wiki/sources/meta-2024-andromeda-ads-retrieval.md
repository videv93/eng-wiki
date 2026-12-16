---
type: "source"
company: "Meta"
year: 2024
year_note: "Bài đăng 2024-12-02 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/"
tags: "Andromeda, Ads retrieval, Hierarchical index, Grace Hopper, MTIA, Model elasticity, Kernel fusion"
concepts: ["nen-tang-ml", "vector-search-va-index-ann"]
fulltext: true
---
# Meta Andromeda: ads retrieval co-design với Grace Hopper (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/)

> Số liệu là theo Meta, năm 2024.

## Bối cảnh
- Retrieval là stage đầu của hệ thống recommend ads nhiều stage: chọn vài nghìn ad từ hàng chục triệu candidate, rồi các model ranking lớn hơn ở stage sau chọn ra tập cuối.
- Stage này xử lý nhiều hơn các stage sau ba bậc độ lớn số ad, lại bị ràng buộc latency chặt. Advantage+ (tự động hoá audience, budget, placement, creative) và GenAI tạo creative làm số ad còn tăng tiếp.
- Trước Andromeda, retrieval chỉ personalize được hạn chế: các stage model rời nhau cộng nhiều heuristic theo luật, nên không tối ưu end-to-end được và khó chia resource toàn cục.

## Thay đổi chính
Meta thay bằng một retrieval model thiết kế riêng cho NVIDIA Grace Hopper (sau này gắn thêm MTIA), gồm ba phần:
1. **Deep neural network có sublinear inference cost**, nâng model capacity lên 10.000 lần; GPU làm feature extraction, ad embedding precompute nằm trong local memory của Grace Hopper để tránh nghẽn bandwidth CPU–GPU.
2. **Hierarchical index nhiều tầng**, train chung với retrieval model nên index khớp với network; inference chỉ đi vào các node liên quan nhất.
3. **Model elasticity**: model tự đổi độ phức tạp và số bước inference theo resource đang có, dành model nặng cho segment ad giá trị cao.
Kết quả theo Meta: recall của retrieval +6%, ads quality +8% trên một số segment; feature extraction nhanh hơn trên 100 lần (latency và throughput so với component chạy CPU trước đó); QPS inference end-to-end tăng trên 3 lần; hierarchical structured network cộng model elasticity tăng hiệu quả inference 10 lần.

## Vì sao
- Theo bài, hierarchical index train chung với model cho precision và recall cao hơn two-tower network hoặc approximate nearest neighbor search thông thường, đồng thời giữ inference cost sublinear khi số creative tăng theo cấp số nhân.
- Retrieval model cũ có hardware-level parallelism thấp vì mỗi request phải xử lý quá nhiều ad, tốn memory bandwidth; thiết kế mới dùng kernel fusion và software pipelining để bớt kernel dispatch và truy cập HBM–SRAM lặp lại.
- Bỏ bớt component và rule-based logic để tối ưu được end-to-end và nhận innovation AI mới nhanh hơn.
- Cái giá: bài không nêu chi phí phần cứng hay độ phức tạp vận hành của kiến trúc co-design này; số liệu là kết quả sau triển khai, không có baseline chi tiết.

## Bài học cho SWE
- Khi số candidate tăng nhanh mà latency budget cố định, thiết kế index và model cùng nhau (train chung) thay vì ghép index ngoài với model (vì index khớp với representation của network thì giữ được recall khi cắt bớt số bước inference).
- Khi hạ tầng có nhiều mức hardware, cho model tự điều chỉnh độ phức tạp theo resource và giá trị của segment (vì dồn compute vào chỗ có ROI cao nhất).

## Liên quan
- [[nen-tang-ml]] · [[vector-search-va-index-ann]]
- [[meta-2025-gem-ads-model]] · [[meta-2024-tail-utilization-ads-inference]] · [[meta-2017-faiss-similarity-search]] · [[meta-2026-silvertorch-index-as-model]]
