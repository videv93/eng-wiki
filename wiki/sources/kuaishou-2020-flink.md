---
type: "source"
company: "Kuaishou"
year: 2020
year_note: "Ngày trên trang: 2020-09-27. Bản tiếng Anh trên blog Alibaba Cloud, tác giả là người của Kuaishou."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.alibabacloud.com/blog/trillions-of-bytes-of-data-per-day-application-and-evolution-of-apache-flink-in-kuaishou_596675"
tags: "Flink, Interval join, RocksDB, Watermark, Source speed control"
concepts: ["stream-processing"]
fulltext: true
---
# Flink ở Kuaishou: hai chỗ RocksDB nghẽn và job không hồi phục nổi vì đọc quá nhanh (Kuaishou, 2020)

**[[kuaishou]] · 2020 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.alibabacloud.com/blog/trillions-of-bytes-of-data-per-day-application-and-evolution-of-apache-flink-in-kuaishou_596675)

> Số liệu là theo Kuaishou, 2020, qua bản tiếng Anh do Alibaba Cloud đăng.

## Bối cảnh
Kuaishou, app video ngắn, xử lý 1,7 nghìn tỉ bản ghi mỗi ngày bằng Flink, 80% cho giám sát. Bài kể các chỗ hỏng khi đưa Flink vào hai việc: ghép quảng cáo với click, và theo dõi chất lượng video.

## Ghép quảng cáo với click
Click trong vòng 20 phút sau khi quảng cáo hiện mới được tính. Trước đây service giữ log trong Redis và đọc click trễ lại, vừa chậm vừa tốn máy. Họ chuyển sang interval join của Flink. Dữ liệu 20 phút hơn 1 TB nên state nằm trong RocksDB.

**Nghẽn CPU.** Flink tìm theo tiền tố của key, nên quét cả những bản ghi ngoài khoảng 20 phút rồi mới bỏ. Key có chứa thời gian, nên họ ghép luôn cận trên và cận dưới vào key và chỉ quét đúng khoảng đó. Latency P99 của một lần đọc giảm từ 1.000 ms còn 100 ms, hết backpressure.

**Nghẽn đĩa.** Giờ cao điểm đĩa bận 90%, vì mỗi máy chỉ có một HDD mà compaction và checkpoint cùng ghi. Chỉnh RocksDB giảm khoảng 50% I/O.

## Job đọc nhiều topic không hồi phục được
1. Job lỗi, phải đọc lại từ một thời điểm cũ.
2. Các nguồn đọc với tốc độ khác nhau, nguồn nhanh chạy xa nguồn chậm.
3. Cửa sổ chỉ đóng khi nguồn chậm nhất tới, nên dữ liệu của nguồn nhanh dồn trong state.
4. State phình tới khi job chết lần nữa.

Cách chữa tạm trước đó là bỏ dữ liệu cũ, đọc từ message mới nhất.

## Điều tốc theo watermark
Mỗi nguồn báo watermark và tốc độ cho JobManager, mặc định 10 giây một lần. Khi nguồn nhanh hơn nguồn chậm quá 5 phút, một coordinator dự đoán nguồn chậm nhất sẽ tới đâu, cộng thêm một nửa ngưỡng làm đích chung. Nguồn nào vượt đích thì chờ.

Đọc lại từ hai ngày trước: không điều tốc thì job chết; có điều tốc thì state giữ quanh 40 GB và job đuổi kịp.

## Lỗi ở node
Đĩa hỏng làm job chết liên tục, vì TaskManager không biết và vẫn nhận việc. Họ cho TaskManager tự kiểm đĩa rồi thoát, và cho phép chặn các node hay lỗi.

## Cái giá
Bài không nêu điều tốc làm việc đuổi kịp chậm đi bao nhiêu. Nó chỉ dùng được với event time, và phải tránh chặn checkpoint.

## Bài học cho SWE
- Khi job ghép nhiều nguồn thì thử cho nó hồi phục từ một mốc cũ (vì lúc chạy bình thường các nguồn đi gần nhau, khi đọc lại mới lệch).
- Khi biết chính xác khoảng cần đọc thì đưa cả hai cận vào key (vì quét theo tiền tố tốn CPU cho dữ liệu sẽ bỏ).

## Liên quan
- [[stream-processing]]
- [[zalando-2026-chuyen-sang-flink]] (interval join cũng tốn CPU vì seek RocksDB) · [[uber-2026-feature-consistency-ml]] (state của stream join)
