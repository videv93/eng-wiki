---
type: "source"
company: "LinkedIn"
year: 2014
year_note: "Ngày đăng 2014-09-29 (ghi trong bài); Who's Viewed Your Profile bản mới chạy trên Pinot từ đầu 2014. Bài ngoài sheet, lấy ở đợt 55."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.linkedin.com/analytics/real-time-analytics-massive-scale-pinot"
tags: "Pinot, OLAP, Columnar, Who's Viewed Your Profile, Kafka ingestion, Hadoop bootstrap, Helix, Time-based segments, Member-facing analytics"
concepts: ["chon-database-theo-workload", "pipeline-du-lieu-va-analytics", "stream-processing", "olap-va-query-engine"]
fulltext: true
---
# Real-time Analytics at Massive Scale with Pinot

**[[linkedin]] · 2014 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.linkedin.com/analytics/real-time-analytics-massive-scale-pinot)

## Bối cảnh
- Khoảng 2012, các sản phẩm phân tích chạy trên Oracle và Voldemort, không hợp với OLAP; dữ liệu tăng theo cả chiều rộng lẫn chiều sâu. Ví dụ Jobs Analytics: xử lý và nén trên Hadoop rồi đẩy lại vào Oracle, nên không gần realtime; phải cắt bớt dimension; cron hằng ngày xoá bản ghi cũ.

## Thay đổi chính
- **Pinot:** kho phân tán dạng cột, thêm được loại index mới, nén riêng cho từng dimension khó (hàng trăm kỹ năng mỗi member, nhóm, công ty đang theo dõi).
- Quản lý cluster bằng **Helix**; ingest gần realtime từ **Kafka**, Hadoop cho bootstrap và đối soát.
- Dữ liệu chia **segment theo thời gian** nên hết hạn dữ liệu chỉ là bỏ segment.
- Làm lặp khoảng tám tháng trước khi có sản phẩm đầu tiên.

## Kết quả (2014)
- **Who's Viewed Your Profile** (bản mới đầu 2014): hàng nghìn request với SLA vài chục ms. Pinot phục vụ 18 sản phẩm phân tích cho member và hơn 15 sản phẩm nội bộ (gồm phân tích A/B test).

## Bài học cho SWE
- Phân tích cho người dùng cuối (QPS cao, low latency, nhiều dimension) là workload riêng, không nên đặt lên OLTP hay KV.
- Ingest stream + batch đối soát cho phép vừa tươi vừa sửa được.

## Liên quan
- [[olap-va-query-engine]]
- [[linkedin-2009-voldemort-phan-1]] (Who's Viewed My Profile từng là bài toán ghi của Voldemort) · [[linkedin-2022-near-realtime-features]] · [[linkedin-2023-liquid-ket-noi]] · [[linkedin-2017-venice-helix]]
- [[chon-database-theo-workload]] · [[pipeline-du-lieu-va-analytics]] · [[stream-processing]]
