---
type: "source"
company: "Netflix"
year: 2011
year_note: "Bài gốc đăng 2/11/2011, theo ghi chú cuối trang."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/netflix-techblog/benchmarking-cassandra-scalability-on-aws-over-a-million-writes-per-second-39f45f066c9e"
tags: "Cassandra, Benchmark, AWS, Priam, Availability zone"
concepts: ["key-value-store", "load-test-va-capacity"]
fulltext: true
---
# 288 node Cassandra trong một buổi: thử tuyến tính, và thử luôn automation (Netflix, 2011)

**[[netflix]] · 2011 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://medium.com/netflix-techblog/benchmarking-cassandra-scalability-on-aws-over-a-million-writes-per-second-39f45f066c9e)

> Số liệu là theo Netflix, 2011; mỗi cấu hình chỉ chạy một lần.

## Bối cảnh
Netflix mới đưa Cassandra vào production sáu tháng, cluster lớn nhất 48 instance. Họ muốn biết hai điều trước khi cần tới: Cassandra có scale tuyến tính không, và công cụ dựng cluster của họ có chịu nổi cỡ lớn không.

## Cách thử
- Dùng công cụ stress đi kèm Cassandra, **chỉ ghi**. Đọc có thể chỉ chạm cache trong RAM, còn ghi phải xuống tới đĩa.
- Bốn cỡ: 48, 96, 144 và 288 instance, số máy sinh tải tăng theo.
- Giữ đúng cấu hình production: ba bản ở ba availability zone.

## Kết quả
- 288 instance nhận 1,1 triệu lượt ghi mỗi giây từ client, tức 3,3 triệu tính cả bản sao. Tải trên mỗi máy gần như không đổi qua bốn cỡ.
- Từ con số không tới cluster 288 node mất 66 phút, riêng EC2 cấp máy 15 phút.
- Latency đo ở server chỉ một phần nhỏ của mili giây, đo ở client khoảng 11 ms. Phần chênh chủ yếu là thư viện Thrift và thread chờ lượt.
- Traffic giữa các zone tính theo giờ **đắt hơn cả tiền thuê máy**.

## Đọc con số cho đúng
Phép thử dùng consistency level ONE: một node xác nhận là xong. Netflix nói cluster vẫn làm từng ấy việc nếu đổi sang quorum, chỉ latency tăng chút ít.

Commit log mặc định 10 giây mới fsync một lần. Độ bền dựa vào việc ba bản ở ba tòa nhà không cùng mất trong 10 giây đó.

## Automation là nửa kia
Công cụ Priam lo token khi thay node, backup lên S3, nâng cấp cuốn chiếu và nhân đôi cluster đang chạy. Khi máy chết, auto scaling dựng máy mới và Priam cho nó nhận lại đúng token cũ, thứ mà Cassandra lúc đó chưa làm gọn được.

## Cái giá
Compaction của bản 0.8 cần chỗ trống, nên chỉ dùng được nửa đĩa.

## Bài học cho SWE
- Khi benchmark database thì đo cả việc dựng cluster (vì ở production, thay node và mở rộng cũng phải nhanh).
- Khi đọc một con số ghi mỗi giây thì hỏi consistency level và lịch fsync (vì chúng nói con số đó hứa điều gì).

## Liên quan
- [[key-value-store]] · [[load-test-va-capacity]]
- [[netflix-2011-bai-hoc-aws-outage]] · [[scylladb-2026-trie-index]]
