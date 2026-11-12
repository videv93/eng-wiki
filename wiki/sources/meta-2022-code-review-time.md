---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-11-16 (trong URL); dữ liệu gốc từ đầu 2021. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Tổ chức & quy trình"
url: "https://engineering.fb.com/2022/11/16/culture/meta-code-review-time-improving/"
tags: "Code review, Developer productivity, Time In Review, Guardrail metric, Eyeball Time, Reviewer recommendation, Nudgebot, Next Reviewable Diff, Experimentation"
concepts: ["thu-nghiem-ab-va-experimentation", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Move faster, wait less: Improving code review time at Meta (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2022/11/16/culture/meta-code-review-time-improving/)

> Số liệu là theo Meta, năm 2022, từ experiment nội bộ.

## Bối cảnh
- Metric "Time In Review" đo thời gian một diff chờ reviewer, cộng qua mọi vòng review. Đầu 2021 trung vị chỉ vài giờ, nhưng P75 dài thêm tới một ngày.
- So với khảo sát toàn công ty, P75 càng dài thì kỹ sư càng không hài lòng với code review. P75 Time In Review thành metric chính.

## Thay đổi chính
1. **Guardrail "Eyeball Time"**: tổng thời gian reviewer thực sự nhìn diff. Nếu review nhanh lên do duyệt cho qua, metric này sẽ giảm.
2. **Experiment** cho tool nội bộ, với data foundation cho network experiment và kỹ thuật giảm variance, vì sample nhỏ và người dùng ảnh hưởng lẫn nhau.
3. **Next Reviewable Diff**: model ML chọn diff mà reviewer có khả năng muốn review tiếp và hiện ngay khi họ xong diff hiện tại. Số hành động review mỗi ngày tăng 17%.
4. **Reviewer recommendation** viết lại, tính cả giờ làm việc và quyền sở hữu file, hỗ trợ backtest và tự retrain. Độ chính xác top 3 tăng từ dưới 60% lên gần 75%, model nhanh gấp 14 lần ở P90 latency.
5. **Nudgebot** chọn những reviewer dễ review nhất cho diff chờ quá lâu và gửi chat kèm nút thao tác nhanh. Time In Review trung bình giảm 7%, tỉ lệ diff chờ hơn ba ngày giảm 12%.

## Vì sao
- Recommender cũ dùng ít dữ liệu nên kém với file mới và lỗi thời khi kỹ sư đổi team.
- Bài không nêu cái giá của các tính năng này, ví dụ chi phí chạy model hay phản ứng với các ping của Nudgebot.

## Bài học cho SWE
- Khi tối ưu một metric tốc độ, chọn kèm một guardrail đo chất lượng, vì tối ưu riêng tốc độ sẽ khuyến khích duyệt cho qua.
- Khi trung vị trông ổn mà người dùng vẫn phàn nàn, nhìn P75 hoặc phần đuôi, vì trải nghiệm tệ nhất mới là thứ người ta nhớ.

## Liên quan
- [[thu-nghiem-ab-va-experimentation]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2018-predictive-test-selection]]
