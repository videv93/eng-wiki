---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-03-05 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2020/03/05/developer-tools/incident-tracker/"
tags: "Health Compass, Incident Tracker, Performance regression, Regression detection, Performance scenario, MobileLab, Profilo, Confidence interval, Week-over-week, Release-over-release, Alert fatigue"
concepts: ["observability-va-monitoring", "deploy-va-release-an-toan"]
fulltext: true
---
# Preventing performance regressions with Health Compass and Incident Tracker (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2020/03/05/developer-tools/incident-tracker/)

> Số liệu là "theo Facebook", năm 2020.

## Bối cảnh
- Mỗi ngày code của app Facebook đổi rất nhiều lần, và mỗi thay đổi có thể làm chậm app. Facebook bắt performance regression ở năm chặng: static analysis lúc viết code, test MobileLab trên CI, bản beta, A/B experiment và đo trong production bằng Profilo.
- Chặng nào cũng có điểm mù: static analysis thấy O(1) thành O(N) nhưng list nhỏ thì vô hại; test lab phụ thuộc input tác giả chọn; người dùng beta không phải mẫu ngẫu nhiên; experiment có false positive; còn tới production thì phải chờ release sau mới sửa được.
- Bản đầu mỗi chặng có tool và config riêng. Config trùng lặp hoặc mâu thuẫn, và khi đo tới hàng nghìn interaction thì số alert và task tăng theo cấp số nhân.

## Thay đổi chính
Facebook làm hai hệ thống dùng chung một định nghĩa:
1. **Health Compass** là nơi duy nhất mô tả một *performance scenario* (ví dụ cold start của app Android), viết bằng Thrift struct trong hệ thống config trung tâm: nguồn dữ liệu analytics, đơn vị, mục tiêu theo nhóm thiết bị, test MobileLab liên quan, chiều experiment, detector cho beta và production, tỉ lệ lấy mẫu profiler.
2. **Mọi tool** đọc cùng định nghĩa đó, nên sửa một chỗ (ví dụ loại một khoảng thời gian có dữ liệu hỏng) là áp cho tất cả, và regression nào cũng được gắn metadata chung (scenario, version app).
3. **Incident Tracker** tự chạy phân tích time series cho mọi scenario khi code tới beta hoặc production, theo hai cách: so tuần này với tuần trước (bù được dao động theo ngày trong tuần) và so release với release, mỗi version một time series căn theo thời gian kể từ ngày phát hành.
4. **Incident Tracker** tính confidence interval cho mỗi thay đổi, rồi bỏ những regression có độ tin cậy hoặc độ lớn dưới ngưỡng chịu false positive/negative đã chọn.
5. **Incident Tracker** gộp mọi phát hiện của cùng một vấn đề (từ nhiều tool, nhiều thiết bị, nhiều môi trường) thành một task duy nhất suốt vòng đời của nó, và tự chạy hành động ngay khi phát hiện, ví dụ thu trace, để dữ liệu có sẵn khi engineer mở task.

## Vì sao
- Nhiều tool cùng đo một metric mà mỗi tool một config thì chúng sẽ lệch nhau và cãi nhau về giá trị; một định nghĩa duy nhất loại bỏ nguyên nhân đó.
- Người nâng cấp app trong vài ngày đầu nghiêng về máy mạnh, network nhanh. Độ lệch này khá ổn định, nên căn các version theo "số ngày kể từ release" bù được sự dịch phân phối mà so theo lịch thì không.
- Mỗi scenario được theo dõi theo nhiều nhóm (thiết bị, tốc độ network, quốc gia) và nhiều thống kê (trung bình, percentile), số tổ hợp rất lớn; không lọc theo độ tin cậy thì alert nhấn chìm engineer.
- Kết quả: Facebook nói bắt được hàng trăm regression trước khi release và giảm đáng kể alert gây nhiễu. Bài không nêu tỉ lệ false positive hay số alert trước và sau.

## Bài học cho SWE
- Khi nhiều tool cùng đo một metric ở các chặng khác nhau, đặt định nghĩa metric ở một chỗ để mọi tool đọc, vì config riêng lẻ sẽ lệch nhau và sinh alert mâu thuẫn.
- Khi người dùng lên version mới theo nhóm lệch (máy mạnh lên trước), so version với version theo thời gian kể từ release thay vì theo ngày lịch, vì độ lệch đó ổn định còn so theo lịch thì trộn nó vào kết quả.

## Liên quan
- [[observability-va-monitoring]] · [[deploy-va-release-an-toan]]
- [[meta-2021-minesweeper]] · [[meta-2020-messenger-lightspeed]]
