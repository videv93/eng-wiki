---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-05-21 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2025/05/21/production-engineering/journey-to-1000-models-scaling-instagrams-recommendation-system/"
tags: "Instagram, Recommendation, Model registry, Configerator, Criticality tier, Model launch, Virtual pool, Capacity estimation, Traffic replay, Model stability, Calibration, Normalized entropy, SLO"
concepts: ["nen-tang-ml", "load-test-va-capacity", "observability-va-monitoring"]
fulltext: true
---
# Journey to 1000 models: Scaling Instagram’s recommendation system (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2025/05/21/production-engineering/journey-to-1000-models-scaling-instagrams-recommendation-system/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Ngoài Feed, Stories, Reels, Instagram còn xếp hạng comment, notification, gợi ý tag. Mỗi surface có ba tầng funnel (retrieval, early-stage ranking, late-stage ranking), mỗi tầng có nhiều experiment chạy song song, nên production có hơn 1.000 model.
- Ba rủi ro lặp lại: không ai biết đủ những model nào đang chạy (mỗi team giữ source of truth riêng, hoặc không có); launch model mới chậm và không theo một quy trình an toàn chung; không có định nghĩa chung về chất lượng dự đoán, nên ranking xuống cấp âm thầm.
- Khi có incident, on-call phải hỏi model owner model này làm gì và quan trọng tới đâu. Experiment nhỏ thì tắt và đưa traffic về baseline được, còn baseline hỏng thì không thể "tắt luôn", nên on-call phải chờ owner.

## Thay đổi chính
- **Model registry trên Configerator**: ledger có schema ghi model type (chuỗi như `ig_stories_tray_mtml` cho biết app, surface, vị trí, loại model, gắn vào training flow, checkpoint, inference service) và criticality TIER0–TIER4 lấy từ Global Service Index, hệ tier có sẵn cho service và SEV. Muốn lên tier cao, team phải có on-call 24/7 và chứng minh model đóng góp vào metric kinh doanh quan trọng. Từ registry, monitoring, dashboard, alert và SLI qua SLICK được sinh tự động.
- **Virtual pool theo team**: quota capacity chia theo team chứ không theo từng engineer, vì không phải ai cũng experiment cùng lúc. Mỗi team tự đặt luật launch trong quota.
- **Launch tự động**:
  1. **Benchmarker** đọc traffic đã ghi sẵn trong data warehouse, replay ở nhiều mức vào một bản clone của experiment, dừng ở ngưỡng latency và error rate để ra max load.
  2. **Launch platform** lấy số đó cùng demand để tính cost theo công thức chung.
  3. **Launch platform** tự scale up bản mới, chuyển traffic, scale down bản cũ theo từng nấc.
  4. **Model registry** nhận thay đổi model bằng code, nên alert của baseline mới đi theo.
- **Model stability**: mỗi prediction (PLIKE, PCOMMENT...) được theo dõi bằng calibration (CTR dự đoán chia CTR thực, lý tưởng là 1) và normalized entropy; vượt ngưỡng là prediction không ổn định. Model ổn định (giá trị 1) chỉ khi mọi prediction ổn định. Ngưỡng nằm trong registry, từ đó có SLO và alert chung cho mọi model.

## Vì sao
- Response tuỳ theo mức quan trọng của model, nên phải có một nơi chính thức ghi mức đó để on-call không bị kẹt vì một người liên lạc duy nhất. Dùng lại tier của GSI vì đã được công ty chấp nhận, và chặn việc team tự nâng model lên TIER1 làm tăng tải cho mọi team hỗ trợ.
- Cách cũ là clone service, gửi shadow traffic, chạy overload test nhiều lần; lượng traffic khó canh và đổi theo giờ, mất khoảng hai ngày. Thiếu replica dư thì phải chuyển dần khoảng 20% mỗi lần.
- Không để autoscaling lo hết, vì cấu hình hoặc kiến trúc mới có thể đổi hiệu năng, supply có hạn, và revert mất hàng giờ mỗi chặng; ước tính trước còn cho phép so metric tăng thêm với cost.
- Model ranking có thể "available nhưng không liên quan", nên SLO theo request success rate không đủ.
- Kết quả: thời gian launch từ vài ngày xuống vài giờ, từ vài lên hơn 10 launch mỗi tuần, mỗi launch bớt hơn hai ngày công, ít SEV liên quan tới launch hơn; alert theo stability làm lộ ra lỗi model trước đó bị che.
- Bài không nêu cái giá của registry, quota và quy trình launch mới.

## Bài học cho SWE
- Khi số model hay service vượt quá khả năng theo dõi bằng trí nhớ, dựng một registry có schema ghi mục đích và criticality rồi sinh monitoring từ đó, vì on-call cần biết mức quan trọng mà không phải hỏi owner.
- Khi đánh giá capacity cho bản mới, replay traffic đã ghi tới khi chạm ngưỡng latency và lỗi, vì shadow traffic chỉnh tay vừa khó canh vừa đổi theo giờ.
- Khi output của system là dự đoán, định nghĩa SLO trên chất lượng dự đoán (calibration, NE) chứ không chỉ success rate, vì kết quả sai vẫn là request thành công.

## Liên quan
- [[nen-tang-ml]] · [[load-test-va-capacity]] · [[observability-va-monitoring]]
- [[meta-2023-instagram-explore]] · [[meta-2021-slick-slo]] · [[meta-2024-ml-prediction-robustness]]
