---
type: "source"
company: "Basecamp"
year: 2020
year_note: "Incident ngày 28/8, 1/9 và 2/9; năm 2020 theo timestamp trong link everytimezone của bài (0x5f484900 = 2020-08-28). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://m.signalvnoise.com/three-basecamp-outages-one-week-what-happened/"
tags: "Postmortem, hai data center, đường network dự phòng, phụ thuộc ẩn giữa nhà mạng, Redis replication buffer, resync loop, hardware load balancer, failover, router không đồng bộ"
concepts: ["su-co-va-postmortem", "do-tin-cay-va-multi-region", "failover-va-replica"]
fulltext: true
---
# Three Basecamp outages. One week. What happened?

**[[basecamp]] · 2020 · 3. Quy mô lớn · Độ khó: Cơ bản** — [bài gốc](https://m.signalvnoise.com/three-basecamp-outages-one-week-what-happened/)

> Bài gửi khách hàng, giọng xin lỗi; chi tiết kỹ thuật ngắn.

## Bối cảnh
- Basecamp 3 và vài dịch vụ hỗ trợ (login, billing) chạy ở hai data center on-prem dư thừa, nối bằng hai đường network độc lập; nhiều ứng dụng khác của họ chạy trên cloud.

## Thay đổi chính (diễn biến)
- **28/8 (40 phút chat hỏng):** cáp quang của một đường bị đứt do thi công; đường dự phòng cũng mất vì **phụ thuộc ẩn giữa hai nhà mạng**. Mất kết nối giữa hai DC làm replication Redis liên DC vượt kích thước replication buffer, rơi vào **vòng resync** làm quá tải Redis primary; Campfire và Pings ngừng.
- **1/9 (17 phút sập hẳn):** network giữa DC lại mất; trong lúc khôi phục một hardware load balancer crash, bản standby nhận ngay nhưng router không tự sync với LB mới, phải can thiệp tay.
- **2/9 (15 phút):** LB primary ở Virginia crash lần nữa, failover sang secondary, rồi secondary cũng crash và lùi về primary, lặp lại lỗi sync router; chat chậm hàng giờ sau đó.

## Vì sao
- Ba lỗi hiếm chồng lên nhau trong 5 ngày; theo Basecamp, thứ làm họ bất ngờ là chuỗi cascading failure lộ ra độ mong manh và đường phục hồi khó, chứ không phải từng lỗi riêng.
- Kế hoạch: sửa bug LB với vendor, **thay hardware LB** (đang chạy gần quá tải), đi lại đường network để có đa dạng tuyến thật, xem xét **chuyển sang software LB** (thay mới trong vài phút thay vì chờ phần cứng vài ngày) và phi tập trung kiến trúc LB.

## Bài học cho SWE
- Hai đường "độc lập" có thể chung một điểm vật lý ở phía nhà cung cấp; cần kiểm đa dạng tuyến.
- Replication bất đồng bộ có buffer hữu hạn: mất kết nối đủ lâu chuyển thành full resync có thể đánh sập primary.
- Failover chỉ tốt khi các thành phần xung quanh (router) cũng theo kịp.

## Liên quan
- [[su-co-va-postmortem]] · [[do-tin-cay-va-multi-region]] · [[failover-va-replica]]
- Network incident của nhà cung cấp cloud năm trước: [[basecamp-2019-search-outage]]
