---
type: "source"
company: "LinkedIn"
year: 2016
year_note: "Ngày đăng 2016-10-06 (hiện trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.linkedin.com/blog/2016/10/building-the-linkedin-knowledge-graph"
tags: "Knowledge graph, Taxonomy, Entity resolution, Classifier, Embedding"
concepts: ["mo-hinh-hoa-du-lieu", "nen-tang-ml"]
fulltext: true
---
# Knowledge graph của LinkedIn: chuẩn hoá dữ liệu do người dùng gõ (LinkedIn, 2016)

**[[linkedin]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.linkedin.com/blog/2016/10/building-the-linkedin-knowledge-graph)

> Theo LinkedIn, 2016. Bài nói về cách dựng dữ liệu; phần hạ tầng backend được để lại cho bài khác.

## Bối cảnh
Chức danh, kỹ năng, công ty trên LinkedIn do 450 triệu thành viên tự gõ (2016), nên nhiễu, trùng và mơ hồ. Search, quảng cáo và gợi ý việc làm cần một cách gọi chung.

## Thay đổi chính
- **Node là entity trong taxonomy:** có ID, tên chuẩn, từ đồng nghĩa theo ngôn ngữ. Một phần do người dùng tạo (công ty, việc làm), một phần LinkedIn tự tạo (35.000 kỹ năng, 24.000 chức danh, 19 ngôn ngữ).
- **Hai loại edge được giữ riêng:** *explicit* do thành viên chọn, *inferred* do classifier đoán. Mỗi thuộc tính mang một điểm tin cậy đã hiệu chỉnh để nơi dùng tự chọn giữa độ chính xác và độ phủ.

Dựng một entity tự tạo:
1. Rule lấy cụm từ phổ biến trong hồ sơ và tin tuyển dụng làm ứng viên.
2. Clustering tách một cụm từ có nhiều nghĩa thành nhiều entity.
3. Clustering trên word vector gộp các cụm từ đồng nghĩa, người làm taxonomy duyệt lại.
4. Người dịch các entity phổ biến, máy dịch phần long tail.

Kết quả được phát qua API, stream Kafka và file HDFS, có version.

## Vì sao
Dữ liệu người dùng chọn cũng sai: một công ty thiết kế nhỏ tên "uber" có 96 thành viên gắn vào, phần lớn thật ra làm ở hãng gọi xe Uber. Vì vậy explicit không mặc nhiên là đúng. LinkedIn gán nhãn thêm bằng crowdsourcing và lấy phản hồi (nhận, từ chối, bỏ qua) làm dữ liệu train cho vòng sau.

## Cái giá
Taxonomy vẫn cần người duyệt và người dịch cho phần quan trọng nhất. Bài không nêu độ chính xác của classifier hay kho lưu đồ thị.

## Bài học cho SWE
- Khi một field do người dùng gõ tự do được nhiều hệ dùng chung thì ánh xạ nó về entity có ID (vì mỗi hệ tự chuẩn hoá sẽ lệch nhau).
- Khi trộn dữ liệu khai báo với dữ liệu suy ra thì ghi nguồn và độ tin cậy cho từng cạnh (vì cả hai đều có thể sai theo cách khác nhau).

## Liên quan
- [[mo-hinh-hoa-du-lieu]] · [[nen-tang-ml]]
- [[walmart-2020-retail-graph]] (cùng cách: model, luật và người duyệt)
