---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-05-24 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2017/05/24/developer-tools/jupiter-a-high-performance-job-matching-service/"
tags: "Jupiter, Job matching, Capability matching, Worker, Job queue, Sharding, Thrift, C++, Atomic acquisition, Lease, Sandcastle, One World, CI"
concepts: ["ci-va-build-quy-mo-lon", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Jupiter: A high-performance job-matching service (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2017/05/24/developer-tools/jupiter-a-high-performance-job-matching-service/)

> Theo Facebook, 2017. Khách hàng của Jupiter gồm One World ([[meta-2017-one-world-test-resources]]) và CI Sandcastle.

## Bối cảnh
- Build package, cài dependency, chạy test là job chạy trên worker cấu hình sẵn ở nhiều data center. Ở quy mô Facebook, job dồn lại thành bottleneck, kỹ sư phải chờ máy.
- Distributed queue hay scheduler/dispatcher theo dõi trạng thái toàn hệ đều có trade-off.

## Thay đổi chính
- **Match theo capability:** worker khai capability (RAM, data center, load, điện thoại đang nối, repo nạp sẵn), mỗi cái là một tập giá trị; job ghi capability nó cần.
- **Worker tự xin việc:** Jupiter tìm job khớp nhất trong vài chục microsecond (production). Worker ack hoặc reject; job bị reject nằm ở staging area một thời gian, không giao cho ai khác; lease cho phép chỉ ack khi chạy xong. Job giao atomic cho đúng một worker.
- **Shard không leader:** C++, Thrift; mỗi shard tự quyết phần job của mình, giữ thứ tự enqueue (FIFO hoặc priority), chịu hàng trăm nghìn request mỗi giây mỗi shard.
- **Không là persistence layer:** producer tự ghi job; Jupiter liên tục lấy delta qua data provider interface (relational database, distributed filesystem hoặc in-memory).

## Vì sao
- Worker chỉ xin loại job mình chuyên, job tự ghi yêu cầu, nên Jupiter không cần biết trạng thái toàn cục của worker hay quyết định tập trung.
- Tách lưu job khỏi match job nên Jupiter không là single point of failure: Jupiter down thì producer vẫn enqueue, lên lại thì job tới worker nguyên vẹn.
- Bài không nêu cái giá của Jupiter; phương án bị loại là scheduler theo dõi trạng thái toàn hệ, vì nó hay thành scalability bottleneck.

## Bài học cho SWE
- Khi worker không đồng nhất và job có yêu cầu nhiều chiều thì cho worker kéo job theo capability thay vì một scheduler theo dõi toàn hệ (vì scheduler hay thành scalability bottleneck).
- Khi tách matcher khỏi storage thì để producer ghi job vào persistence layer riêng (vì matcher down thì producer vẫn enqueue được).

## Liên quan
- [[ci-va-build-quy-mo-lon]] · [[nen-tang-noi-bo-cho-service]]
- [[meta-2017-one-world-test-resources]]
