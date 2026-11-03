---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-08-14 (trong URL); đánh giá nền tảng từ hè 2012. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2013/08/14/core-infra/scaling-apache-giraph-to-a-trillion-edges/"
tags: "Apache Giraph, Graph processing, Pregel, Bulk synchronous parallel, HiveIO, Multithreading, Serialization, Sharded aggregator, Page rank, K-means"
concepts: ["pipeline-du-lieu-va-analytics", "chon-database-theo-workload"]
fulltext: true
---
# Scaling Apache Giraph to a trillion edges (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2013/08/14/core-infra/scaling-apache-giraph-to-a-trillion-edges/)

> Số liệu là "theo Facebook", năm 2013. Bài tiếp theo trong series: [[meta-2014-giraph-graph-partitioning]].

## Bối cảnh
- Facebook cần chạy thuật toán graph lặp (label propagation, biến thể page rank, k-means) trên friendship graph hơn 1 tỉ user và hàng trăm tỉ cạnh. Theo bài, năm 2012 chưa phần mềm nào phân tích được graph cỡ hàng trăm tỉ tới 1.000 tỉ cạnh.
- Yêu cầu: mô hình tính lặp, API dạng graph, đọc nhanh dữ liệu warehouse. Facebook so Hive 0.9, GraphLab 2 và Giraph bằng label propagation trên 25 triệu cạnh.

## Thay đổi chính
- **Chọn Giraph vì nó khớp hạ tầng sẵn có:** viết bằng Java nên nói chuyện trực tiếp với HDFS nội bộ và Hive; chạy như một job MapReduce trên [[meta-2012-corona-mapreduce]] nên thêm ít việc vận hành; lúc thử nhanh hơn hai nền tảng kia, nhanh hơn Hive nhiều; API theo Pregel và bulk synchronous parallel.
- **Input tách vertex và edge:** Giraph cũ đòi mọi dữ liệu của một vertex, kể cả cạnh ra, nằm trong một record, trong khi warehouse lưu một cạnh mỗi row; gom lại phải thêm một job MapReduce. Bản sửa cho mỗi worker đọc một tập cạnh bất kỳ rồi phân phối lại, và gộp nhiều nguồn (nhiều table Hive khác schema) vào một job.
- **HiveIO:** HCatalog không hỗ trợ Hadoop nội bộ, nên Facebook viết HiveIO; đọc graph nhanh tới bốn lần so với Hive.
- **Multithreading, chiếm trọn máy:** chia slot với task Hadoop khác dễ gặp worker chậm nhất kéo cả job, nên Giraph chiếm cả máy và dùng thread cho load, compute, store; k-means tăng tốc gần tuyến tính.
- **Bỏ Java object cho từng vertex:** bản 0.1 lưu mỗi dữ liệu là một object, OOM thường xuyên và GC ăn phần lớn thời gian compute. Vertex, edge và message được serialize vào byte array, edge store dùng primitive của FastUtil. Overhead object trước đó có thể tới 10 lần; giờ memory ước bằng byte mỗi cạnh nhân số cạnh nhân khoảng 1,5.
- **Sharded aggregator:** aggregator ban đầu đi qua znode của ZooKeeper (tối đa 1 MB, ghi bị giới hạn). Chuyển sang Netty giữa master và worker thì master thành bottleneck vì dữ liệu tăng theo số worker. Mỗi aggregator được gán ngẫu nhiên cho một worker, worker đó gom, tính và phát kết quả.

## Vì sao
- Mỗi điểm sửa gỡ một bottleneck cụ thể: pre-processing (input), đọc Hive (HiveIO), worker chậm (chiếm trọn máy), memory và GC (serialize), master (shard aggregator).
- Kết quả: một vòng page rank trên graph 1.000 tỉ cạnh dưới bốn phút trên 200 máy thường; k-means 1 tỉ vector 100 feature thành 10.000 centroid dưới 10 phút mỗi vòng. Theo Facebook, lớn hơn hai bậc so với benchmark công bố lớn nhất lúc đó (6,6 tỉ cạnh).
- Bài không nêu cái giá của việc chiếm trọn máy khỏi các job khác.

## Bài học cho SWE
- Khi chọn nền tảng xử lý cho dữ liệu đã có sẵn trong warehouse thì đặt việc đọc thẳng storage và chạy trên scheduler hiện có ngang với tốc độ, vì mỗi khâu chuyển đổi thêm là một job và một hệ phải vận hành.
- Khi JVM giữ hàng tỉ phần tử nhỏ thì lưu dạng byte array thay object, vì overhead object và GC mới là giới hạn quy mô.

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[chon-database-theo-workload]]
- [[meta-2009-hive]] · [[meta-2013-tao]]
