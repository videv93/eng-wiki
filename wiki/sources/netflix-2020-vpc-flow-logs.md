---
type: "source"
company: "Netflix"
year: 2020
year_note: "Ngày đăng 2020-05-26 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://netflixtechblog.com/hyper-scale-vpc-flow-logs-enrichment-to-provide-network-insight-e5f1db02910d"
tags: "VPC Flow Logs, S3, SQS, Spark"
concepts: ["dns-va-network", "observability-va-monitoring", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Biết app nào nói chuyện với app nào, từ log network (Netflix, 2020)

**[[netflix]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://netflixtechblog.com/hyper-scale-vpc-flow-logs-enrichment-to-provide-network-insight-e5f1db02910d)

> Theo Netflix, 2020. Đọc từ bản lưu trên web archive.

## Bối cảnh
Netflix có nhiều tài khoản AWS, nhiều kiểu nối network. Không ai thấy rõ app nào phụ thuộc app nào, đường nào bị chặn, giới hạn nào sắp chạm.

AWS ghi mỗi kết nối thành một dòng flow log trên S3, nhưng chỉ có IP. IP trên cloud đổi chủ liên tục, nên phải ghép với **Sonar**, hệ theo dõi IP nào thuộc app nào. Khối lượng: hàng trăm nghìn file mỗi giờ.

## Thay đổi chính
Bản đầu, thư viện Sqooby, để Spark đọc message "có file mới" từ SQS. Message có sẵn kích thước file, nên job lấy vừa đủ việc, gọi là một "Mouthful".

Cách đó chạm trần: SQS chỉ cho **120.000 message** đang xử lý cùng lúc, mà flow log cần nhiều hơn. Họ thêm một bước ở giữa:

1. Đọc nhanh message từ queue đầu.
2. Gom thành Mouthful và ghi danh sách file vào một bảng.
3. Mỗi Mouthful thành **một** message ở queue thứ hai.
4. Mỗi Spark job lấy một Mouthful, ghép với Sonar rồi ghi vào bảng chung.

## Vì sao
Message ở queue đầu được trả ngay khi danh sách file đã lưu, không phải chờ xử lý xong. Queue thứ hai ít message hơn nhiều, và nhiều job ghi song song được.

Họ chọn cách này vì nó dùng lại thứ Netflix đã có. Bài không nêu latency hay chi phí.

## Bài học cho SWE
- Khi queue có trần message đang xử lý thì lưu danh sách việc ra ngoài rồi trả message sớm (vì chỉ message đang giữ mới tính vào trần).
- Khi log chỉ có IP thì gắn tên app ngay lúc nạp (vì sau đó IP đã thuộc app khác).

## Liên quan
- [[dns-va-network]]
- [[observability-va-monitoring]] · [[pipeline-du-lieu-va-analytics]]
- [[clickhouse-2025-kubenetmon]] (đo bằng conntrack, không dùng flow log)
