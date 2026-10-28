---
type: "source"
company: "CapitalOne"
year: 2017
year_note: "Ngày đăng 2017-11-21 (datePublished của Medium, bản Wayback)."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/capital-one-tech/serverless-transactions-serve-customers-e4a279940707"
tags: "Mainframe, Read offload, CQRS, Serverless, Lambda, DynamoDB, Batch + near real-time sync, Hot partition, Access pattern, Monitoring"
concepts: ["migration-khong-downtime", "hot-partition-va-thundering-herd"]
fulltext: true
---
# Serverless Transactions Serve Customers

**[[capitalone]] · 2017 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://medium.com/capital-one-tech/serverless-transactions-serve-customers-e4a279940707)

> Bài của một VP Engineering, ít số liệu; mô tả hướng đi và bài học, không nêu kết quả đo được.

## Bối cảnh
- Core banking chạy trên **mainframe nguyên khối**: chu kỳ release dài, giá mỗi GB và mỗi MIPS cao, scale phải nâng cấp đắt, capacity mua theo đỉnh, phụ thuộc chằng chịt nên khó thử cái mới.
- Mọi thay đổi trên mainframe phải phân tích một network phụ thuộc sâu, nên không thể chuyển hết một lần.

## Thay đổi chính
- **Chọn phần để chuyển trước:** khoảng **80% lưu lượng** của hệ cũ là **đọc giao dịch**. Đích đầu tiên: một hệ trên cloud chỉ phục vụ traffic đọc, được mainframe nạp dữ liệu theo **batch và gần real-time**.
- **CQRS:** mainframe vẫn giữ mô hình ghi; cloud giữ mô hình đọc riêng (DynamoDB). Cái giá là phải giữ hai mô hình khớp nhau, tức chấp nhận eventual consistency.
- **Thành phần serverless:** Lambda bắt file giao dịch từ mainframe, theo dõi trạng thái file, đọc và nạp vào DynamoDB, **chỉnh WCU/RCU động**; một hạ tầng messaging giữ hai bên sync gần real-time; API `getTransactions` mới trên cloud; rồi chuyển traffic của mọi kênh sang.
- **Monitoring nghiệp vụ** là công dân hạng nhất: CloudWatch cho log, SNS cho alert, Elastic/Kibana cho dashboard real-time.

## Vì sao
- Tách phần đọc chiếm đa số tải ra khỏi mainframe giảm tải và chi phí mà không phải đụng vào logic ghi phức tạp; traffic đọc chuyển dần được theo kênh.

## Bài học cho SWE (theo CapitalOne)
- **Biết dữ liệu của mình:** file từ mainframe **đã sắp theo khoá chính**, nạp tuần tự làm DynamoDB **bị throttle vì hot partition**. Sửa bằng cách **xáo trộn dữ liệu trong file trước khi nạp** để ghi rải đều nhiều partition song song.
- **Luôn test ở quy mô thật:** test nạp ban đầu không bị throttle; chỉ khi nạp ở quy mô lớn mới lộ hot partition, và họ phải xem lại thiết kế key.
- **Biết access pattern từ trước:** key của bảng và index trong DynamoDB không đổi được sau khi tạo; thiết kế sai thì phải tạo lại bảng và nạp lại toàn bộ.

## Liên quan
- [[capitalone-2021-dynamodb-resiliency]] (bốn năm sau, một team khác chuyển system of record sang DynamoDB Global Tables) · [[capitalone-2020-active-active-shared-nothing]]
- [[migration-khong-downtime]] · [[hot-partition-va-thundering-herd]]
