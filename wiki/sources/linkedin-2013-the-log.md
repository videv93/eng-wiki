---
type: "source"
company: "LinkedIn"
year: 2013
year_note: "Ngày đăng 2013-12-16 (ngày trên trang; Wayback sớm nhất 2013-12-17). Toàn văn từ bản Wayback 2023. Mốc 'khoảng 2008' lấy từ lời tác giả. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "http://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying"
tags: "Log, commit log, data integration, O(N^2) pipelines, Kafka, Databus, Oracle, Hadoop, Voldemort, table/stream duality, stream processing, Samza, log compaction, partition, unbundled database"
concepts: ["event-driven-va-message-queue", "pipeline-du-lieu-va-analytics", "stream-processing"]
fulltext: true
---
# The Log: What every software engineer should know about real-time data's unifying abstraction

**[[linkedin]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](http://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying)

> Bài luận dài của Jay Kreps (khi đó ở LinkedIn). Phần lớn là lý thuyết về log; trang này tóm phần kể chuyện LinkedIn và các luận điểm chính. Bài sau của cùng tác giả: [[linkedin-2014-questioning-lambda]].

## Bối cảnh
- Khoảng 2007 LinkedIn bắt đầu chạm giới hạn của **một database tập trung**, chuyển sang một danh mục hệ phân tán chuyên biệt: search, social graph, Voldemort (key-value), Espresso (document), recommendation, OLAP, Hadoop, Teradata, inGraphs.
- Hạ tầng log sớm nhất là **Databus**: cache layer log trên các bảng Oracle cũ, để nhiều hệ (graph, search index) subscribe thay đổi DB.
- Khoảng 2008, sau khi ra Voldemort, tác giả dựng Hadoop để chạy recommendation. Dự tính vài tuần cho việc đưa dữ liệu vào/ra, thực tế việc chép dữ liệu chiếm phần lớn công sức: lấy dữ liệu nhanh từ Oracle là "nghệ thuật đen", data warehouse đã xử lý không đảo ngược được nên phải đi thẳng vào DB nguồn và file log; mỗi nguồn mới cần cấu hình riêng và hay hỏng; pipeline hỏng thì Hadoop "chạy thuật toán hay trên dữ liệu xấu".

## Thay đổi chính
- **Bài toán O(N²):** hàng chục hệ, mỗi hệ vừa là nguồn vừa là đích; nối từng cặp nghĩa là hai pipeline mỗi hệ và tiến tới O(N²). Cần một kho trung tâm: thêm một hệ chỉ phải nối vào một pipeline.
- **Kafka** được dựng để ghép ý tưởng messaging với khái niệm log trong DB: đầu tiên làm pipeline trung tâm cho **activity data**, sau mở rộng sang đẩy dữ liệu từ Hadoop ra, monitoring... Hàng trăm loại event (page view, impression, search, gọi service, exception). Năm 2013: **hơn 60 tỷ message ghi/ngày**.
- Lợi ích kiến trúc: trang job chỉ cần phát event "đã xem job"; Hadoop, chống scrape, analytics cho người đăng, impression cap của recommendation đều tự đọc log, nên code hiển thị không phải biết tới chúng. Log cũng làm buffer để consumer chậm không kéo producer.
- **Cách scale log:** chia partition (mỗi partition có thứ tự, không có thứ tự toàn cục), batch đọc/ghi, một định dạng nhị phân dùng chung cho bộ nhớ, đĩa và network (zero-copy).
- **Stream processing:** job batch chạy hằng ngày thường chỉ là tính toán liên tục với cửa sổ một ngày; khi dữ liệu có sẵn dạng log realtime nhiều subscriber, xử lý stream (Samza, Storm) trở nên tự nhiên. State của stream processor là bảng dẫn xuất từ changelog; **log compaction** giữ bản ghi mới nhất mỗi key thay vì xoá theo thời gian.
- **Luận điểm "unbundled database":** nhìn cả tổ chức như một database phân tán, các hệ truy vấn (Redis, Solr, Hive) là index, còn log là trục dữ liệu, nhất quán và phục hồi.

## Vì sao
- Theo Kreps, giá trị lớn nhất của Hadoop đến từ việc *có dữ liệu* ở một chỗ mới; phủ được dữ liệu đòi pipeline tự động (schema đi kèm, bảng Hive tự sinh), điều không làm nổi nếu mỗi nguồn là một dự án riêng.

## Bài học cho SWE
- Khi số hệ dữ liệu tăng, chi phí nằm ở **tích hợp**, không ở từng hệ; đặt một log trung tâm biến N² thành N.
- Phát event mô tả sự việc thay vì gọi từng hệ quan tâm giữ code đường chính gọn và để consumer tự thêm vào.
- Bảng và stream là hai mặt: changelog dựng lại được bảng, nên log là nguồn để bootstrap và sửa các index dẫn xuất.

## Liên quan
- [[linkedin-2014-questioning-lambda]] (bước tiếp: kappa) · [[linkedin-2015-kafka-at-scale]] (Kafka vận hành năm 2015) · [[linkedin-2019-brooklin]] (thay Databus) · [[linkedin-2015-brief-history-scaling]]
- [[event-driven-va-message-queue]] · [[pipeline-du-lieu-va-analytics]] · [[stream-processing]]
