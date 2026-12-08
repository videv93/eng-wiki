---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-10-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2016/10/19/core-infra/a-comparison-of-state-of-the-art-graph-processing-systems/"
tags: "Apache Giraph, GraphX, Spark, Graph processing, PageRank, Connected Components, Triangle Counting, Benchmark, Darwini, Machine hours, Fault tolerance, Checkpoint, Lineage, Hive"
concepts: ["pipeline-du-lieu-va-analytics", "chi-phi-ha-tang"]
fulltext: true
---
# A comparison of state-of-the-art graph processing systems (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2016/10/19/core-infra/a-comparison-of-state-of-the-art-graph-processing-systems/)

> Theo Facebook, 2016. Nền tảng Giraph được so sánh ở đây: [[meta-2013-giraph-trillion-edges]]; các ứng dụng trên nó: [[meta-2014-giraph-graph-partitioning]], [[meta-2015-collaborative-filtering-giraph]].

## Bối cảnh
- Graph processing phục vụ recommendation trang và nhóm, đặt dữ liệu thông minh cho infrastructure, nén graph. Riêng social graph có 1,71 tỷ vertex và hàng trăm tỷ edge; thêm entity như trang được like thì có thể vượt 1.000 tỷ edge.
- Facebook đã có nền tảng graph analytics trên Apache Giraph. Trong khi đó Spark, vốn đã có cluster production ở Facebook, cung cấp GraphX. Team so sánh định lượng và định tính hai hệ: chủ yếu về hiệu năng và khả năng chạy graph lớn, phụ là độ dễ viết ứng dụng.

## Thay đổi chính
**Cách đo, để so công bằng:**
1. **Ba thuật toán có pattern khác nhau:** PageRank (tính toán và giao tiếp không đổi qua các vòng), Connected Components (giảm dần qua các vòng), Triangle Counting (nặng về message). Hai thuật toán đầu cũng có trong paper GraphX.
2. **Cùng kiểu dữ liệu cho metadata graph** (vertex ID kiểu long, giá trị double), vì kiểu dữ liệu ảnh hưởng memory.
3. **Hai loại graph:** Twitter (1,5 tỷ edge, có supernode) và UK web (3,7 tỷ edge) công khai, cộng graph tổng hợp sinh bằng Darwini, tool open source của Facebook, mô phỏng social graph giới hạn số bạn nên không có supernode.
4. **Tune riêng từng hệ:** một worker mỗi máy với 80 GB RAM, Parallel GC cho cả hai; GraphX dùng 8 partition mỗi worker và EdgePartition2D (nhanh hơn 2,5 lần so với mặc định), tắt external shuffle service. Thời gian đo không gồm load dữ liệu; với GraphX, số báo là lần chạy nhanh nhất vì kết quả dao động nhiều.

**Kết quả chính (Spark 1.6.1, Giraph 1.2.0):**
- Với config mặc định, GraphX trên graph Twitter chậm hơn số trong paper GraphX quá 10 lần; tune xong mới gần số của paper.
- PageRank trên Twitter: Giraph nhanh hơn 4,5 lần với 16 worker, 4 lần với 8 worker. Khi thiếu memory, GraphX từ 6 phút lên 41 phút khi giảm từ 8 xuống 4 worker; Giraph chỉ từ 1,5 lên 3 phút. Connected Components trên Twitter: GraphX cần 34 machine minute, Giraph 6 (ít hơn 5,6 lần); trên UK web ít hơn 9 lần.
- Graph tổng hợp 2 tỷ edge: Giraph cần ít machine hour hơn GraphX 3 tới 10 lần tuỳ thuật toán. Cố định 16 máy và tăng graph: GraphX chỉ chạy tới 10 tỷ edge, còn thời gian chạy của Giraph tăng tuyến tính tới 50 tỷ. Theo bài, hiện Giraph xử lý được graph lớn hơn ít nhất 50 lần.
- Giữ tổng memory cố định mà giảm memory mỗi máy: GraphX hỏng ở 16 worker x 20 GB dù tổng vẫn 320 GB; Giraph vẫn chạy ở 16 worker x 5 GB (tổng 80 GB), chỉ chậm đi chút ít.

## Vì sao
- Cơ chế bài nêu là memory: khi máy bắt đầu thiếu memory thì hiệu năng rơi mạnh, ở số máy khác nhau cho mỗi hệ. Giraph cần tổng memory thấp hơn GraphX vài lần cho cùng graph; theo bài, hệ quả là Giraph cần ít machine hour hơn. Chịu được memory nhỏ mỗi worker cũng cho scheduling và resource allocation linh hoạt hơn. Kết luận của Facebook: GraphX chưa đủ scalable cho workload graph production; ước tính theo kết quả hiện có, cần nhiều hơn vài bậc số máy.
- Fault tolerance: Giraph có checkpoint, nhưng ở production Facebook overhead của checkpoint lớn hơn lợi ích vì máy hiếm khi hỏng, nên team chỉ chạy lại job hỏng. Thử lineage của Spark (kill một executor sau khoảng 20 trong 30 vòng PageRank) thì các vòng sau chậm theo hàm mũ, dữ liệu input và shuffle gấp đôi mỗi vòng; team không điều tra nguyên nhân và kill job sau vài giờ, trong khi job gốc chỉ mất vài phút.
- Cái giá: giữ Giraph thì mất phần usability của GraphX. GraphX đọc graph từ Hive bằng query kiểu SQL với biến đổi cột tuỳ ý, còn Giraph cần input đúng schema nên phải viết task tiền xử lý riêng ngoài Giraph, tốn công lập trình và có thể tốn thêm resource. REPL của Spark tiện để xem output và thử graph nhỏ, nhưng ứng dụng phức tạp vẫn cần IDE.

## Bài học cho SWE
- Khi benchmark hai hệ thì tune từng hệ riêng, cố định kiểu dữ liệu và thử nhiều pattern thuật toán, loại graph, cách chia memory (vì GraphX để mặc định chậm hơn paper quá 10 lần, và số worker ảnh hưởng hiệu năng dù tổng memory như nhau).
- Khi so hiệu năng job batch thì đo cả machine hour và giới hạn memory mỗi máy, không chỉ thời gian chạy (vì chênh lệch machine time lớn hơn chênh lệch thời gian chạy, và memory mỗi máy quyết định job có chạy được không).
- Khi lỗi máy hiếm và job ngắn thì cân nhắc restart job thay vì checkpoint (vì ở Facebook overhead của checkpoint lớn hơn lợi ích).

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[chi-phi-ha-tang]]
- [[meta-2013-giraph-trillion-edges]] · [[meta-2014-giraph-graph-partitioning]] · [[meta-2015-collaborative-filtering-giraph]] · [[meta-2009-hive]]
