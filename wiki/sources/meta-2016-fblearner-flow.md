---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-05-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://engineering.fb.com/2016/05/09/core-infra/introducing-fblearner-flow-facebook-s-ai-backbone/"
tags: "FBLearner Flow, ML platform, Workflow, Operator, Futures, DAG, Type system, Experiment management"
concepts: ["nen-tang-ml"]
fulltext: true
---
# Introducing FBLearner Flow: Facebook's AI backbone (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/05/09/core-infra/introducing-fblearner-flow-facebook-s-ai-backbone/)

> Số liệu là "theo Facebook", năm 2016.

## Bối cảnh
- Từ cuối 2014 Facebook làm lại nền tảng ML. Họ thấy độ chính xác tăng chủ yếu nhờ thử nhanh (feature, hyperparameter), có khi hàng trăm lần, chứ không nhờ đổi thuật toán. Các hệ pipeline đã đánh giá không cho chạy lại với input khác, không ghi lại output và side effect, không có bước có điều kiện cho parameter sweep.

## Thay đổi chính
- **Workflow là hàm Python** gắn decorator, ghép từ operator (đơn vị chạy nhỏ nhất, trên một máy) nối bằng channel có kiểu. Input và output khai báo kiểu, kiểm lúc chạy.
- **Hai pha:** pha biên dịch chỉ trả futures và dựng DAG theo phụ thuộc dữ liệu; pha chạy cho operator chạy khi cha xong, nên bước độc lập tự song song. Mỗi operator khai báo CPU, GPU, RAM; nền tảng cấp một phần máy, deploy code và chuyển dữ liệu.
- **UI sinh từ hệ kiểu:** form input, hiển thị và so sánh output, deploy model; mọi lần chạy được index trong Elasticsearch để tìm lại. Plugin cho từng team.
- Thư viện workflow dùng chung cho thuật toán phổ biến; thuật toán không bị gắn chết vào nền tảng.

## Vì sao
- Viết mỗi thuật toán một lần, dùng lại ở nhiều sản phẩm, để kỹ sư ít kinh nghiệm ML cũng chạy được thí nghiệm. Theo Facebook: hơn 25% kỹ sư dùng, dưới 150 người viết workflow, hơn một triệu model đã train, 6 triệu prediction/giây.

## Bài học cho SWE
- Hệ kiểu chung cho input/output thì UI, kiểm tra và tìm kiếm đi kèm miễn phí.

## Liên quan
- [[nen-tang-ml]]
- [[meta-2014-data-warehouse-300-pb]] · [[meta-2019-twine]]
