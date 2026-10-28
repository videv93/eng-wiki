---
type: "source"
company: "LinkedIn"
year: 2017
year_note: "Năm theo URL (/blog/2017/02/); bài có ghi 'đã cập nhật'. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.linkedin.com/blog/2017/02/building-venice-with-apache-helix"
tags: "Venice, Voldemort Read-Only, derived data serving, Apache Helix, state model, controller/participant/spectator, Kafka ingestion, store-version, BOOTSTRAP/ONLINE, delayed rebalance, lambda, kappa, PYMK"
concepts: ["chon-database-theo-workload", "stream-processing", "failover-va-replica"]
fulltext: true
---
# Building Venice with Apache Helix

**[[linkedin]] · 2017 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.linkedin.com/blog/2017/02/building-venice-with-apache-helix)

## Bối cảnh
- LinkedIn có nhiều kho chuyên biệt với đánh đổi khác nhau (kho chỉ cần put/get nhanh, kho cần strong consistency và index). Theo bài, họ không viết mỗi kho từ đầu mà dùng thư viện chung; **Helix** (ra đời cho Espresso) lo quản lý cluster và được dùng cho storage, stream processing, search, analytics.
- **Voldemort Read-Only** là nơi phục vụ dữ liệu dẫn xuất: Hadoop tính dataset (ví dụ xếp hạng kết nối cấp hai cho People You May Know) rồi đẩy nguyên batch bất biến lên để web server đọc.
- Nhu cầu mới là dữ liệu dẫn xuất từ **stream** (Samza), ví dụ "impression discounting": gợi ý đã xem mà không bấm bị hạ hạng gần realtime.

## Thay đổi chính
- **Venice**, kế nhiệm Voldemort Read-Only, phục vụ cả batch lẫn stream trong một hệ: hỗ trợ kiểu lambda, chỉ batch, hoặc chỉ stream (kappa).
- **Write path đi qua Kafka:** dữ liệu từ Hadoop hoặc Samza được đẩy vào Kafka; storage node không nhận ghi online mà tự **ingest bất đồng bộ từ Kafka**. Read path: router stateless chuyển request tới đúng node nhờ theo dõi bảng partition (vai *spectator* của Helix).
- Mỗi **store-version** ứng 1:1 với một topic Kafka và một resource Helix; mỗi partition Venice ứng với một partition Kafka. Controller tính số partition theo kích thước dataset.
- **State model năm trạng thái:** OFFLINE → BOOTSTRAP (đang đọc Kafka, chưa phục vụ) → ONLINE; lỗi thì ERROR; DROPPED khi dọn. Helix bảo đảm replica cùng partition không chung máy và rải đều.
- **Chịu lỗi:** controller leader/standby, dựng lại context từ ZooKeeper; node chết thì Helix dời partition, nhưng dùng **delayed rebalance** để incident ngắn không gây dời dữ liệu lớn; vì node luôn bootstrap từ Kafka nên phục hồi được **kể cả khi mất mọi replica**.
- Quy mô 2017: hơn **100 TB đẩy vào mỗi ngày**, vài trăm nghìn QPS.

## Vì sao
- Batch push bất biến không phục vụ được tín hiệu gần realtime; ghép batch và stream vào cùng một kho tránh phải ghép kết quả hai hệ ở phía ứng dụng.

## Bài học cho SWE
- Coi Kafka là nguồn dữ liệu của kho phục vụ: replica là bản dựng lại được từ log, nên replication factor của kho và của Kafka độc lập.
- Thư viện quản lý cluster dùng chung (state machine + controller) làm các kho mới chỉ phải định nghĩa trạng thái và transition.
- Chờ một chút trước khi rebalance rẻ hơn dời partition lớn cho mỗi lần node chập chờn.

## Liên quan
- [[linkedin-2015-espresso]] (Helix ra đời ở đây) · [[linkedin-2014-questioning-lambda]] (kappa) · [[linkedin-2022-near-realtime-features]] (Venice chứa thuộc tính để join) · [[linkedin-2019-nuage]]
- [[chon-database-theo-workload]] · [[stream-processing]] · [[failover-va-replica]]
