---
type: "source"
company: "Capital One"
year: 2017
year_note: "Bản Wayback sớm nhất 2017-06-05; bài nói dự án xong \"mùa thu vừa rồi\"."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://medium.com/capital-one-tech/moving-one-of-capital-ones-largest-customer-facing-apps-to-aws-668d797af6fc"
tags: "AWS, Cloud migration, Route53, Auto scaling, Hystrix, Blue/green"
concepts: ["cloud-migration", "migration-khong-downtime"]
fulltext: true
---
# Capital One chuyển backend mobile lên AWS theo từng phần trăm traffic (Capital One, 2017)

**[[capitalone]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://medium.com/capital-one-tech/moving-one-of-capital-ones-largest-customer-facing-apps-to-aws-668d797af6fc)

> Theo Capital One, 2017. Bài không nêu chi phí hay latency trước và sau.

## Bối cảnh
Backend mobile của Capital One phục vụ hàng chục triệu khách. Trước khi dời, nó đã khá sẵn sàng: chia thành nhiều ứng dụng nhỏ sau edge layer Zuul, deploy tự động theo blue/green, có Hystrix để chịu lỗi phía sau. Nhưng tất cả vẫn nằm chung một hạ tầng.

## Thay đổi chính
Trên AWS, mỗi ứng dụng có auto scaling group riêng, deploy và scale riêng. Kho dữ liệu chuyển sang RDS.

## Thứ tự dời
1. **Đổi bộ điều hướng trước.** Route53 thay hệ thống của công ty từ rất sớm, để team tự điều khiển traffic.
2. Dựng ở một availability zone, cho nhân viên dùng thử trên diện rộng.
3. Đưa **1% traffic thật** sang một region. Team coi đây là mốc lớn nhất, vì nó lộ ra lỗi chỉ có khi có tải.
4. Tăng dần tới 50% ở data center và 50% ở AWS, mỗi nấc có mục tiêu kỹ thuật riêng.
5. Dựng region thứ hai và lặp lại bước 3 và 4.

Người dùng thật vào hệ mới **trong lúc** việc tối ưu còn dang dở, là có chủ ý.

## Phần khó nằm ở 10% cuối
- **Performance test mất vài tuần.** Phần cứng dư ở data center từng che các lỗi hiệu năng nhỏ. Máy vừa đủ thì lỗi lộ ra, và phải chỉnh lại ngưỡng Hystrix, Tomcat, luật scale.
- **Phần mềm mock của công ty không chịu nổi tải test**, phải thay bằng Mountebank.
- **Máy sinh ra và mất đi liên tục.** Ansible đẩy cấu hình từ ngoài vào, nên máy mới do auto scaling tạo không ai cấu hình. Họ thêm Ansible Tower, rồi Eureka để service tự tìm nhau.

## Vì sao
Nắm được bộ điều hướng thì mọi bước sau chỉ là đổi tỉ lệ. Chia nhỏ ứng dụng từ trước làm việc thiết kế lại trên cloud khá nhẹ.

## Bài học cho SWE
- Khi chuẩn bị dời lên cloud thì giành quyền điều khiển traffic trước tiên (vì mọi bước thử đều cần nó).
- Khi rời phần cứng dư công suất thì dành thời gian test lại hiệu năng (vì phần dư đã che lỗi).

## Liên quan
- [[cloud-migration]] · [[migration-khong-downtime]]
- [[capitalone-2020-active-active-shared-nothing]] (kiến trúc nhiều region về sau)
