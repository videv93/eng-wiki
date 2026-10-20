---
type: "source"
company: "Medium"
year: 2016
year_note: "Ước lượng: bài không còn ngày gốc (đăng lại từ StackShare); bản Wayback sớm nhất 2016-07-30. Mô tả stack lúc đó so với stack lúc ra mắt (2012)."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://medium.engineering/the-stack-that-helped-medium-drive-2-6-millennia-of-reading-time-e56801f7c492"
tags: "tech stack, Node.js, Go, DynamoDB, Redis, Aurora, Neo4j, Redshift, Conduit, Protocol Buffers schema, groupcache, CDN multi-vendor, service-oriented architecture, feature flags"
concepts: ["chon-database-theo-workload", "monolith-va-microservices", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# The Stack That Helped Medium Drive 2.6 Millennia of Reading Time

**[[medium]] · 2016 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://medium.engineering/the-stack-that-helped-medium-drive-2-6-millennia-of-reading-time-e56801f7c492)

> Bài tổng quan stack của trưởng nhóm kỹ thuật Medium, đăng lại từ StackShare. Toàn văn lấy từ Wayback. Số liệu ở thời điểm đăng (khoảng 2016).

## Bối cảnh
- Khoảng 25 triệu người đọc mỗi tháng, hàng chục nghìn bài mỗi tuần, tổng 1,4 tỉ phút đọc.
- **Stack ban đầu:** EC2, app server Node.js, chuyển sang DynamoDB trước khi ra mắt công khai; một server Node xử lý ảnh (gọi GraphicsMagick), một server xử lý hàng đợi SQS cho việc nền; SES, S3, CloudFront, nginx, Datadog, PagerDuty.

## Thay đổi chính
- **Khoảng một chục service** (kiến trúc hướng service). Tiêu chí tách một service: công việc đủ riêng, ít khi phải đổi đồng thời qua ranh giới, và đặc điểm dùng tài nguyên khác.
- App chính vẫn Node (chia sẻ code giữa server và client cho editor). Khi việc nặng chặn event loop, chạy nhiều instance mỗi máy và **định tuyến endpoint đắt sang instance riêng** để cô lập. Dịch vụ phụ viết bằng Go (dễ build, đóng gói, deploy).
- **CDN nhiều nhà cung cấp:** CloudFlare cho tài nguyên tĩnh, nhưng gửi 5% sang Fastly và 5% sang CloudFront để **giữ cache của họ nóng** phòng khi phải chuyển gấp; CloudFlare cho cả traffic ứng dụng để chống DDoS.
- **Dữ liệu:** DynamoDB vẫn là kho chính, với vấn đề **khoá nóng** khi bài viral hay fan-out cho người có triệu follower, nên có cụm Redis đứng trước; Aurora cho dữ liệu mới cần truy vấn/lọc linh hoạt; Neo4j (1 master, 2 replica) cho quan hệ người–bài–tag–collection, đi đồ thị để gợi ý.
- **Dữ liệu phân tích:** Redshift; nạp liên tục dữ liệu lõi từ Dynamo và event log từ S3. Bộ lập lịch nội bộ **Conduit** chạy job theo điều kiện phụ thuộc đã thoả (ví dụ đủ log một ngày), tách người sản xuất dữ liệu khỏi người dùng. Spark dần thay cho ETL.
- **Schema bằng Protocol Buffers** cho mọi tầng (app mobile, web, warehouse), có option tuỳ biến cho tên bảng, index, ràng buộc; sinh tài liệu từ `.proto`.
- Ảnh: server Go, **groupcache** giảm việc trùng giữa các máy, sau đó là cache S3 bền, cuối cùng mới xử lý theo yêu cầu.
- Mọi client dùng feature flag do server cấp (variants) cho A/B test và che tính năng dở.

## Vì sao
- Stack tiến hoá theo vấn đề cụ thể (event loop bị chặn, khoá nóng, cần truy vấn linh hoạt, cần đồ thị) chứ không thay toàn bộ.

## Bài học cho SWE
- Tiêu chí tách service nên nói về tần suất thay đổi chung và đặc điểm tài nguyên, không phải về kích thước.
- Dự phòng nhà cung cấp phải được "tập" liên tục: một phần nhỏ traffic giữ cache của nhà cung cấp phụ nóng.
- Thêm kho dữ liệu theo kiểu truy vấn (Aurora, Neo4j) cạnh kho chính thay vì ép mọi thứ vào một DB.

## Liên quan
- [[pipeline-du-lieu-va-analytics]]
- [[chon-database-theo-workload]] · [[monolith-va-microservices]]
- Cùng công ty: [[medium-2015-hotspot-dynamodb]] (khoá nóng của DynamoDB) · [[medium-2016-dynamodb-spark]] · [[medium-2018-microservice-architecture]]
