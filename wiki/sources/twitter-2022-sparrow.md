---
type: "source"
company: "Twitter"
year: 2022
year_note: "Ngày trên trang: 28 June 2022 (lấy qua Wayback 2026; blog.x.com chặn crawler). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://blog.x.com/engineering/en_us/topics/infrastructure/2022/twitter-sparrow-tackles-data-storage-challenges-of-scale"
tags: "log pipeline, batch sang streaming, Kafka, Google Pub/Sub, Apache Beam, Dataflow, BigQuery, GCS, freshness dữ liệu"
concepts: ["pipeline-du-lieu-va-analytics", "stream-processing"]
fulltext: true
---
# Twitter Sparrow tackles data storage challenges of scale

> Bài nửa kỹ thuật nửa văn hoá/tuyển dụng; chi tiết kiến trúc ít. Chi tiết đầy đủ nằm trong bài báo IEEE BigData 2021 mà bài trỏ tới.

**[[twitter]] · 2022 · 3. Quy mô lớn · Độ khó: Cơ bản** — [bài gốc](https://blog.x.com/engineering/en_us/topics/infrastructure/2022/twitter-sparrow-tackles-data-storage-challenges-of-scale)

## Bối cảnh
- Mọi tương tác (bấm, vuốt, cuộn) được log thành event từ hàng chục nghìn microservice ở nhiều data center; quy mô hàng chục nghìn node, hàng trăm petabyte, hàng nghìn tỉ event/ngày (2022).
- Pipeline nạp log cũ là **batch**, tối ưu throughput (hàng tỉ event/phút) nên dữ liệu mới tới tay kỹ sư dữ liệu sau tới vài giờ.

## Thay đổi chính
- Sparrow bắt đầu từ Hack Week 2020: làm lại pipeline theo hướng **streaming-first**.
- **Streaming Event Aggregator** gom event từ service đẩy vào message queue (Kafka hoặc Google Pub/Sub); **Streaming Event Processor** chạy Apache Beam trên Google Dataflow đọc queue, biến đổi/đổi định dạng rồi ghi liên tục vào BigQuery và Cloud Storage.
- Pipeline phải phục vụ cả stream (dữ liệu tươi) lẫn dữ liệu lịch sử (báo cáo dài kỳ, vốn batch đơn giản và rẻ hơn).
- Latency từ hàng giờ xuống vài phút, thậm chí vài giây. Theo Twitter, quy mô của họ đẩy dịch vụ Google Cloud tới giới hạn, công sức scale pipeline và hạ tầng đi kèm rất lớn.

## Vì sao
- Muốn phân tích hành vi người dùng gần thời gian thực để làm sản phẩm và thử nghiệm nhanh hơn.

## Bài học cho SWE
- Batch để tối ưu throughput đổi lấy latency; khi nhu cầu đổi, thiết kế phải giữ được cả hai đường tiêu thụ (stream và lịch sử).
- Dịch vụ cloud managed cũng có giới hạn ở quy mô rất lớn; cần thời gian scale cùng nhà cung cấp.

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[stream-processing]]
- Bối cảnh chuyển dữ liệu lên GCP: [[twitter-2022-exabyte-len-gcp]]
