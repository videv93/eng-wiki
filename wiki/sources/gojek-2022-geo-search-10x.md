---
type: "source"
company: "Gojek"
year: 2022
year_note: "datePublished 2022-07-15 theo bản Wayback của blog.gojek.io; bản Wayback sớm nhất là 2022-08. Có thể là ngày chuyển blog; đề xuất EVAL_RO lên Redis trong bài là đầu năm 2021, nên công việc có thể sớm hơn."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.gojek.io/blog/scaling-our-geo-search-service-for-10x-load/"
tags: "Geo-search, Redis Cluster, Read replica, Scatter-gather, Best effort, Thundering herd"
concepts: ["scale-doc-truoc", "hot-partition-va-thundering-herd", "chon-database-theo-workload", "geospatial"]
fulltext: true
---
# Scaling Our Geo-Search Service For 10x Load

**[[gojek]] · 2022 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://www.gojek.io/blog/scaling-our-geo-search-service-for-10x-load/)

## Bối cảnh
- **Available Driver Service (ADS)** trả lời: "quanh vị trí này, tài xế nào thoả điều kiện?" (ví dụ xe có nước rửa tay). ADS sập thì không phân được tài xế cho đơn.
- Ban đầu trên **Postgres**: tài xế gửi vị trí vài giây một lần, mỗi lần cập nhật lại phải re-index, không chịu nổi tải ghi. Chuyển sang **Redis**, nhưng trần chỉ khoảng 10.000 request/phút. GoRide dùng một hệ khác; khi GoFood và Logistics lớn lên thì ngày nào cũng có cảnh báo vi phạm SLA.
- **Thundering herd:** hệ gọi ADS retry mỗi 15 giây, lúc cao điểm kéo sập toàn bộ hệ khoảng một giờ.

## Đánh đổi
- Vị trí cũ vài giây không sao; có một vài tài xế còn hơn không có ai. Theo PACELC, ADS chọn **PA/EL**: khi phân mảnh network thì ưu tiên availability, bình thường thì ưu tiên latency hơn consistency. Tức là **đổi tính đầy đủ và độ chính xác lấy availability và latency thấp**.

## Thay đổi chính
- **Tách đọc/ghi trên Redis Cluster** (multi-master, mỗi master một shard, nhiều replica). Lọc geo chạy bằng Lua `EVAL`, nhưng `EVAL` không được coi là lệnh chỉ đọc nên bị đẩy hết về master, và client go-redis mặc định cũng vậy. Gojek **đề xuất `EVAL_RO`/`EVALSHA_RO` cho Redis và được chấp nhận** (script có lệnh ghi thì lỗi an toàn), đồng thời đóng góp vào go-redis để tạm gọi replica bằng `EVAL`.
- **Mỗi query đi tới nhiều node:** chia một query láng giềng gần nhất thành nhiều query vùng nhỏ, chạy song song trên các replica khác nhau. Một node chậm hay chết vẫn có node khác trả về. Chia vùng nhỏ còn giúp **trộn vùng cao điểm với vùng ít tải** khi chia shard, tránh hot shard.
- **Best effort search:** đặt timeout cho query; hết giờ thì trả **những tài xế đã lấy được**, không chờ node chậm. Phần lớn node đạt SLA p99.99.

## Kết quả (theo Gojek)
- Cao điểm **600.000 lượt ghi/phút và 200.000 lượt tìm/phút**; tăng capacity chỉ cần thêm node (trước chỉ scale dọc được). ADS trở thành thứ "mọi người mặc định là chạy".
- Việc tiếp theo: autoscale replica Redis (đang chỉnh tay) vì cao điểm chỉ vài giờ mỗi ngày.

## Bài học cho SWE
- Dữ liệu ghi liên tục, đọc chấp nhận cũ (vị trí) không hợp với index của RDBMS ([[chon-database-theo-workload]]).
- Đẩy đọc sang replica cần cả server lẫn client hiểu lệnh nào là chỉ đọc ([[scale-doc-truoc]]).
- Scatter-gather kèm timeout và trả kết quả một phần: hợp với API "luôn có dữ liệu, không cần đủ".
- Retry cố định mỗi 15 giây của client là nguồn thundering herd ([[hot-partition-va-thundering-herd]]).

## Liên quan
- [[geospatial]]
- [[tinder-2019-geosharding]] (cũng chia shard theo vùng địa lý, cân bằng theo tải thay vì theo diện tích)
- [[scale-doc-truoc]] · [[hot-partition-va-thundering-herd]] · [[chon-database-theo-workload]]
