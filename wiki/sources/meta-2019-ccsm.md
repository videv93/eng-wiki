---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-11-26 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2019/11/26/developer-tools/ccsm/"
tags: "CCSM, Contrast set mining, Crash analysis, Anomaly detection, Chi-squared test, ANOVA, TF-IDF, Root cause analysis, Mobile crash, Crash signature"
concepts: ["observability-va-monitoring", "xu-ly-su-co-va-on-call"]
fulltext: true
---
# CCSM: Scalable statistical anomaly detection to resolve app crashes faster (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2019/11/26/developer-tools/ccsm/)

> Theo Facebook, 2019. Số liệu là theo bài.

## Bối cảnh
- Hệ thống app di động của Facebook có hơn 2 tỉ user mỗi tháng (2019). Khi app crash, thiết bị ghi crash report; một categorizer nhóm các crash giống nhau và cấp mỗi nhóm một signature (SIG) gắn vào issue tracker.
- Dev muốn biết nhóm crash khác các nhóm khác ở điểm nào (model máy, build, quốc gia). Mỗi report có hàng trăm cặp feature-value và hàng trăm nghìn tổ hợp, gồm cả categorical, discrete và continuous, nên test thống kê thông thường không soi hết, nhất là các pattern cần nhiều feature cùng lúc.

## Thay đổi chính
Facebook xây continuous contrast set mining (CCSM), một framework phát hiện anomaly:
1. Contrast set mining (CSM): coi việc tìm tổ hợp feature là tree search bắt đầu từ node rỗng, mỗi cấp thêm một cặp key-value; mỗi node được quét dataset để đếm support theo nhóm.
2. Node được giữ nếu significant (qua chi-squared test hai chiều) và large (support lệch giữa ít nhất hai nhóm vượt ngưỡng định sẵn); node không đạt bị prune, các node còn lại sinh con bằng cách ghép thêm cặp, cộng thêm heuristic prune từ chuyên gia.
3. Với feature continuous, ví dụ crash OOM không có stack trace nên dev dùng navigation log: tách bi-gram nguồn→đích, embed bằng TF-IDF để mỗi bi-gram thành một feature số thực. CCSM xử lý trực tiếp, không discretize: significant theo one-way ANOVA F-test, large khi hiệu trung bình giữa hai nhóm vượt ngưỡng δ.
4. Kết quả xếp hạng bằng anomaly score dựa trên Cohen's d, kèm confidence interval.

CCSM xử lý 60.000 crash report trong khoảng 8 phút, nhanh hơn hơn 40 lần so với cách discretize đơn giản dù chỉ dùng rất ít bin.

## Vì sao
- Theo Facebook, discretize làm tăng số candidate (mỗi bin là một contrast set mới nên tốn tính toán khi nhiều feature continuous), cho kết quả khó hiểu vì dev thấy ngưỡng cắt hơn là pattern thật, và mất thông tin ở tail của phân phối lệch.
- Dùng ANOVA thay chi-squared giữ cùng khung tree search nên giữ được các bước prune và định nghĩa "significant và large" như CSM gốc.

## Kết quả dùng thực tế
- Mô tả nhóm: SIG không có nghĩa ngữ nghĩa; CSM chỉ ra network kém là feature bất thường của một SIG, xác nhận fix của mobile engineer vốn giả định network chậm.
- Root cause analysis: trong một lần regression, điều hướng tới và đi từ module comment luôn nằm trong năm feature bất thường nhất.
- Phát hiện issue mới: một build bị crash cao nhưng tín hiệu bị loãng qua nhiều SIG, người khó thấy.

## Cái giá
Bài không nêu tỉ lệ false positive hay độ chính xác của anomaly score, và không đo thời gian giảm của việc fix crash; chỉ có ba ví dụ.

## Bài học cho SWE
- Khi crash chia ra nhiều signature và cần biết nhóm nào khác nhóm khác ở feature nào thì chạy contrast set mining trên feature của report (vì test thống kê từng feature không thấy được tương tác nhiều feature).
- Khi feature có cả continuous thì mở rộng thuật toán thay vì chia bin (vì chia bin làm nổ số candidate, mất thông tin tail; CCSM nhanh hơn trên 40 lần).

## Liên quan
- [[observability-va-monitoring]] · [[xu-ly-su-co-va-on-call]]
- [[meta-2021-fix-fast]] · [[meta-2015-ios-fooms]]
