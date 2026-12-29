---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-02-03 (trong URL); quyết định tự viết TSDB in-memory từ đầu năm 2013 (Gorilla, VLDB 2015). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2017/02/03/core-infra/beringei-a-high-performance-time-series-storage-engine/"
tags: "Beringei, Gorilla, Time series database, TSDB, In-memory, HBase, Delta-of-delta, XOR compression, Monitoring, Grafana"
concepts: ["observability-va-monitoring", "chon-database-theo-workload", "time-series-storage"]
fulltext: true
---
# Beringei: A high-performance time series storage engine (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2017/02/03/core-infra/beringei-a-high-performance-time-series-storage-engine/)

> Số liệu là "theo Facebook", năm 2017. Beringei là bản open source của Gorilla (VLDB 2015).

## Bối cảnh
- Mỗi service của Facebook ghi hàng trăm tới hàng nghìn counter vào một TSDB trên HBase. Đầu năm 2013, p90 query lên vài giây, query vài nghìn series mất hàng chục giây, query lớn trên dữ liệu thưa bị timeout, vì HBase được tune ưu tiên ghi. Tool tự động cần hàng nghìn query mỗi lần phân tích nên không dùng được.
- Sau khi loại vài giải pháp trên đĩa và in-memory cache có sẵn, Facebook tự viết TSDB in-memory.

## Thay đổi chính
- **Giữ 24 giờ gần nhất trong RAM**, query luôn phục vụ từ bộ nhớ; dữ liệu cũng ghi xuống đĩa để restart hay migrate process không mất dữ liệu.
- **Nén streaming lossless trong từng series**, timestamp và value nén riêng:
  1. Timestamp dùng delta-of-delta, series đều đặn tốn rất ít bit.
  2. Value được XOR với giá trị trước, chỉ lưu các bit đổi.
- Dùng như sharded service (có HTTP cho Grafana) hoặc library nhúng giống RocksDB.

## Vì sao
- Value của đa số series ít đổi so với điểm kề và nhiều nguồn chỉ ghi số nguyên, nên XOR sinh ra ít bit khác: dữ liệu nén ít nhất 90%, một máy nén hơn 1,5 triệu điểm/giây.
- Kết quả: đọc được khoảng 300 micro giây sau khi ghi, p95 đọc khoảng 65 micro giây; tới 10 tỉ series, 18 triệu query/phút.

## Bài học cho SWE
- Khi tool tự động cần query nhanh trên dữ liệu gần đây, giữ cửa sổ nóng trong RAM với nén theo đặc tính dữ liệu, vì database tune cho ghi sẽ làm query lớn bị timeout.
- Cái giá: chỉ 24 giờ nằm trong bộ nhớ; bài không nói dữ liệu cũ hơn nằm ở đâu.

## Liên quan
- [[time-series-storage]]
- [[observability-va-monitoring]] · [[chon-database-theo-workload]]
- [[meta-2014-hydrabase]] · [[meta-2013-rocksdb]]
