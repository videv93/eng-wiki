---
type: "source"
company: "Uber"
year: 2017
year_note: "Đầu 2017: bài viết lúc bước sang năm mới và có cập nhật tháng 4/2017."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/us/en/blog/distributed-tracing/"
tags: "Jaeger, TChannel, Zipkin, Cassandra, Sampling"
concepts: ["tracing-phan-tan", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Từ Merckx tới Jaeger: tracing chỉ phủ được khi service không phải trả giá để dùng (Uber, 2017)

**[[uber]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.uber.com/us/en/blog/distributed-tracing/)

> Số liệu là theo Uber, 2017.

## Bối cảnh
Mùa thu 2015 Uber có khoảng 500 microservice, đầu 2017 đã hơn 2.000. Metric và log không cho thấy một request đi qua những service nào.

## Ba thế hệ
**Merckx** phục vụ monolith Python. Nó trả lời được những câu hỏi rất cụ thể, nhưng chỉ thấy sâu một tầng vì không truyền context giữa các process. Context nằm trong biến thread-local, nên khi Uber dùng Tornado, nơi một thread chạy nhiều request, nó không còn đúng.

**TChannel** là giao thức RPC có sẵn các trường tracing. Service nào dùng TChannel là có trace ngay. Vấn đề là phần lớn service lõi không dùng, và chúng viết bằng bốn ngôn ngữ với nhiều framework. Backend thử nghiệm trên Riak và Solr cũng khó scale.

**Jaeger** do một team khởi đầu với hai kỹ sư làm, bỏ Riak và Solr. Backend là collector Go ghi vào Cassandra.

## Những quyết định gỡ rào cản
- **Tự viết client** cho Go, Java, Python và Node.js. Thư viện có sẵn do nhiều người duy trì, API khác nhau và không chắc nói chuyện được với nhau. Mỗi pull request đều kiểm thử tương thích giữa các ngôn ngữ.
- **Backend quyết định sampling**, client hỏi định kỳ. Chủ service khó biết tỉ lệ nào hợp lý, vì một service traffic vừa phải vẫn có thể gọi xuống nơi fan-out lớn. Tỉ lệ cố định cũng không hợp với traffic lên xuống theo ngày.
- **Agent trên mỗi host.** Bản đầu bắt client kéo theo cả discovery layer, làm các team ngại dùng. Sau đó client chỉ gửi UDP tới agent cục bộ, agent lo phần còn lại.
- **Bỏ nốt giao diện Zipkin**, vì nó buộc dữ liệu theo format cũ, chỉ có cây span, không biểu diễn được đồ thị tổng quát.

## Kết quả
Trong 2016 Jaeger được gắn vào hàng trăm service và ghi hàng nghìn trace mỗi giây.

## Cái giá
Uber phải tự duy trì client, agent, backend và giao diện. Bài không nêu overhead, chi phí lưu trữ hay tỉ lệ service đã được phủ.

## Bài học cho SWE
- Khi muốn cả công ty dùng một thư viện quan sát thì giảm phụ thuộc của nó xuống mức tối thiểu (vì mỗi phụ thuộc là một lý do để team khác từ chối).
- Khi sampling thì đặt quyền quyết định ở backend (vì chỉ nơi đó thấy tổng lượng trace).

## Liên quan
- [[tracing-phan-tan]] · [[nen-tang-noi-bo-cho-service]]
- [[pinterest-2017-distributed-tracing]] (cùng năm) · [[uber-2026-phan-tich-phu-thuoc-service-mesh]] (vì sao sau này không dùng trace để tìm phụ thuộc)
