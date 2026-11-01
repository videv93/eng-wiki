---
type: "source"
company: "Grab"
year: 2019
year_note: "Năm 2019 theo sheet; bài kể lại dự án khoảng một năm trước đó."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.grab.com/how-built-logging-stack"
tags: "ELK, Elasticsearch, Kibana, Ingest node, Field data cache, Circuit breaker, Segment memory, Analyzer, Translog compression, Cross-AZ traffic, Hot-warm-cold"
concepts: ["observability-va-monitoring", "chi-phi-ha-tang", "ha-tang-tim-kiem"]
fulltext: true
---
# How We Built a Logging Stack at Grab

**[[grab]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/how-built-logging-stack)

## Bối cảnh
- Một năm trước đó, Grab không có trực quan hoá hay metric cho log service; tìm một chuỗi trong log ba ngày qua là "chạy query rồi đi pha nước". Cách cũ là một mớ: log trên storage cloud (mất hàng giờ mới lấy được), một nhà cung cấp SaaS hay timeout, hoặc nhờ SRE vào từng máy lấy log.
- Khi bắt đầu: **25 TB log mỗi ngày**. Theo bài, câu hỏi "có thật cần ngần ấy log không" có lẽ là "không", nhưng không thể quyết thay cho dev khác. Yêu cầu được hỏi nhiều nhất: tìm theo user ID trên giao diện web, có kết quả dưới 5 giây.

## Thay đổi chính
- **ELK tự vận hành**, bắt đầu POC 5 node, ước khoảng 80 node; sau hơn 400 node. Cài bằng Ansible. Ban đầu mỗi node làm cả bốn vai (ingest, coordinator, master, data) và dùng ingest node thay Logstash cho đơn giản; nhìn lại thì vai trò trộn lẫn làm khó điều tra (mất master vì ai đó làm đầy field data cache khi search) và ingest node lỗi kiểu lạ gây ảnh hưởng cả cluster.
- **Giám sát heap theo node** bằng Datadog là cứu cánh: Kibana không đủ cho 400 node.
- **Các vấn đề ở quy mô này:**
  - *Field data cache:* mặc định có thể chiếm tới 70% heap cho một lần search. Một user sort theo trường `id` (Kibana mặc định cho phép) nạp mọi ID của 14 ngày index vào heap: hơn 20 GB trước khi circuit breaker ngắt; hai query đồng thời là một node chết. Tắt sort `id` trong Kibana và hạ mạnh giới hạn field data.
  - *Nén khi chuyển shard giữa node:* segment Lucene vốn đã nén; tắt nén thì chuyển một shard 50 GB từ 1 giờ còn 20 phút.
  - *Segment memory:* OOM vì quá nhiều shard trên một node; tính ra khoảng 8 TB shard cho node heap 32 GB nếu giữ segment memory khoảng 50%. Node data 16 TB là cấu hình sai.
  - *Mapping:* đo bộ nhớ theo từng trường, sửa trường lẽ ra là integer mà để keyword, bỏ index trường không ai tìm.
  - *Analyzer:* Standard Analyzer tách chuỗi chữ-số (ví dụ ID) thành nhiều token, trong khi không ai tìm một phần ID; chuyển sang khớp nguyên chuỗi bớt 1 GB index memory, tương đương bỏ 8 node. Đổi analyzer trên production làm user bối rối vì kết quả đổi.
  - **Phí traffic giữa AZ:** chuyển shard hot → warm → cold liên tục giữa các AZ chiếm khoảng **30% tổng chi phí cluster**. Tạo index riêng cho mỗi zone và ghim log ở zone sinh ra nó: giảm mạnh chi phí, và khoanh vùng incident theo zone.

## Vì sao
- Log là một hệ dữ liệu cỡ PB với kiểu truy vấn ad-hoc; mặc định của công cụ (field data, analyzer, nén) dành cho quy mô nhỏ hơn ([[observability-va-monitoring]], [[ha-tang-tim-kiem]]).
- Chi phí ẩn lớn nhất không phải phần cứng mà là traffic giữa AZ do cách sắp dữ liệu ([[chi-phi-ha-tang]]).

## Bài học cho SWE
- Hỏi user cần gì nhất (tốc độ tìm theo ID) và đo thông số (dung lượng/ngày, thời gian giữ, latency chấp nhận) trước khi spec cluster.
- Tách vai trò node từ đầu; đặt giới hạn circuit breaker chặt hơn mặc định khi user có thể chạy query tuỳ ý.
- Kiểm phí giữa AZ trong mọi thiết kế di chuyển dữ liệu theo tầng.

## Liên quan
- [[ebay-2019-cal-logging-tap-trung]] · [[flyio-2020-logging]] · [[grab-2022-search-revamp]] · [[warpstream-2025-robinhood-logging]]
- [[observability-va-monitoring]] · [[chi-phi-ha-tang]] · [[ha-tang-tim-kiem]]
