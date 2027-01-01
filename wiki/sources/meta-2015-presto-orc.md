---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-03-17 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2015/03/17/core-infra/even-faster-data-at-the-speed-of-presto-orc/"
tags: "Presto, ORC, DWRF, Columnar read, Predicate pushdown, Lazy read, Benchmark, TPC-H"
concepts: ["query-planner-va-hieu-nang-truy-van", "pipeline-du-lieu-va-analytics", "olap-va-query-engine"]
fulltext: true
---
# Even faster: Data at the speed of Presto ORC (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2015/03/17/core-infra/even-faster-data-at-the-speed-of-presto-orc/)

> Số liệu là theo Facebook, 2015, trên benchmark TPC-H do chính team dựng. Presto: [[meta-2013-presto]]; warehouse dùng DWRF: [[meta-2014-data-warehouse-300-pb]].

## Bối cảnh
- Rất nhiều người dùng nội bộ query liên tục bằng Presto; query nhanh hơn là họ làm việc nhanh hơn.
- Presto là engine columnar, nhưng reader ORC của Hive trả dữ liệu theo dòng, Presto phải tự xếp lại thành cột dù ORC vốn lưu theo cột.

## Thay đổi chính
- Ba tính năng cần cho reader:
  1. **Columnar read:** đưa thẳng cột cho engine.
  2. **Predicate pushdown:** ORC ghi min/max mỗi cột theo file, theo stripe (khoảng 1 triệu dòng) và mỗi 10.000 dòng; bỏ qua đoạn không thể khớp filter.
  3. **Lazy read:** đọc trước các cột của filter, chỉ đọc cột còn lại ở đoạn có dòng khớp.
- Không reader sẵn có nào đủ cả ba: vectorized reader của Hive 13 chưa hỗ trợ struct/map/list, không lazy read; reader DWRF (fork ORC của Facebook) chỉ có lazy read. Team **viết reader mới** cho cả ORC và DWRF, interface columnar, có đủ ba tính năng. Chạy ở quy mô lớn còn phải sửa seek thừa và GC pressure.
- Kết quả trên bảng terabyte nén ZLIB: wall time và CPU time nhanh 2–4x so với reader ORC cũ và reader RCFile-binary; wall time 1,3–5,8x so với Parquet của Impala 2.0.1 (CPU time tương đương); hơn 4x khi dùng được lazy read, hơn 30x khi predicate pushdown có tác dụng.

## Vì sao
- Predicate pushdown vô dụng với cột nhiều giá trị khác nhau và xáo trộn đều (UUID, PAGE_ID, IP): min/max phủ gần cả miền giá trị. Đó lại là các cột hay bị query khớp chính xác, nên với phần lớn workload lazy read tiết kiệm CPU hơn predicate pushdown.
- Cái giá: query bị giới hạn bởi bandwidth của client hoặc bởi tính toán (regex, JSON) gần như không nhanh hơn; lợi ích là CPU headroom cho phần tính toán chính hoặc thêm concurrency.

## Bài học cho SWE
- Khi dữ liệu lưu theo cột mà engine cũng xử lý theo cột, đừng chấp nhận một interface đọc theo dòng ở giữa, vì chi phí xếp lại dữ liệu ăn mất lợi thế của cả hai đầu.
- Khi dựa vào min/max để bỏ qua dữ liệu, kiểm phân phối của cột hay bị filter, vì cột ID xáo trộn làm thống kê vô dụng và cần lazy read thay thế.

## Liên quan
- [[olap-va-query-engine]]
- [[query-planner-va-hieu-nang-truy-van]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2013-presto]] · [[meta-2014-data-warehouse-300-pb]] · [[meta-2019-aria-presto]]
