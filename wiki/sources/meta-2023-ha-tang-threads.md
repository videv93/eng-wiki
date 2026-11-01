---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-12-19 (trong URL); Threads ra mắt 5/7/2023. Lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2023/12/19/core-infra/how-meta-built-the-infrastructure-for-threads/"
tags: "Threads, ZippyDB, Resharding, Logical shard, Multi-tenancy, Async, XFaaS, Rate limit, Launch"
concepts: ["sharding-va-tach-database", "multi-tenancy-va-co-lap-tenant", "load-shedding-va-backpressure"]
fulltext: true
---
# How Meta built the infrastructure for Threads (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2023/12/19/core-infra/how-meta-built-the-infrastructure-for-threads/)

> Số liệu và nhận định là "theo Meta", năm 2023.

## Bối cảnh
- Threads ra mắt 5/7/2023, hơn 100 triệu lượt đăng ký trong năm ngày. Team hạ tầng chỉ được báo trước hai ngày. Không có hạ tầng riêng cho Threads: post và reply nằm trên TAO/MySQL như mọi sản phẩm khác. Bài chọn hai thành phần: ZippyDB và Async.

## Thay đổi chính
- **ZippyDB hấp thụ tải tức thì:** chạy trên pool phần cứng chung nối với hệ capacity management; máy mới vào pool thì load balancer tự dời dữ liệu, nhận hàng nghìn máy trong vài giờ. Nhưng xin capacity mất vài ngày, nên ngắn hạn dựa vào multi-tenancy cách ly mạnh: chuyển phần allocation chưa dùng giữa các keyspace, dùng slack và buffer DR, cho host chạy utilization cao hơn trong vài ngày. Tất cả là thay đổi config thường ngày.
- **Resharding không downtime:** client hash key vào logical shard, logical shard map sang physical shard. Khi cần, tạo bộ physical shard mới, đẩy mapping mới qua live config, worker dời từng logical shard một cách atomic. Stack resharding theo mô hình coordinator-worker nên tăng tốc được. Use case thường bắt đầu nhỏ rồi reshard; với Threads, team reshard trước để chịu tăng 100 lần, xong vừa kịp lúc mở traffic (nửa đêm giờ Anh).
- **Async (XFaaS):** nền tảng serverless hoãn việc sang lúc rảnh, hàng nghìn tỉ lời gọi mỗi ngày trên hơn 100.000 server. Việc "follow lại những người đã follow trên Instagram" và notification khi người nổi tiếng tham gia đều chạy qua Async. Số job cao hơn dự kiến vài bậc, nhưng được xếp queue và chạy trong rate limit, tự chỉnh nhịp theo capacity của chính nó và của service phía sau (database social graph) mà không cần người can thiệp.

## Vì sao
- Hạ tầng chung đã được dựng cho scale qua hơn mười năm; theo Meta, ngoài việc xin capacity gấp, mọi thứ (phân bổ lại, load balancing, scale up) tự động.

## Bài học cho SWE
- Thêm một lớp logical shard từ đầu để reshard bằng config, không đổi code client.
- Đẩy việc nặng không chặn user (như follow hàng loạt) sang queue có rate limit để bảo vệ service phía sau.

## Liên quan
- [[sharding-va-tach-database]] · [[multi-tenancy-va-co-lap-tenant]] · [[load-shedding-va-backpressure]]
- [[meta-2021-zippydb]] · [[meta-2013-tao]] · [[meta-2021-foqs]]
