---
type: "source"
company: "Pinterest"
year: 2018
year_note: "Năm theo bản Wayback sớm nhất (2018-09-21)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/@Pinterest_Engineering/building-a-real-time-user-action-counting-system-for-ads-88a60d9c9a"
tags: "Aperture, RocksDB, Frequency capping, Deduplication, Time bucket"
concepts: ["counter-va-aggregation-gan-dung"]
fulltext: true
---
# Pinterest đếm lúc đọc, không đếm lúc ghi (Pinterest, 2018)

**[[pinterest]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://medium.com/@Pinterest_Engineering/building-a-real-time-user-action-counting-system-for-ads-88a60d9c9a)

> Theo Pinterest, 2018. Con số 8 ms là yêu cầu đặt ra, không phải kết quả đo.

## Bối cảnh
Hệ quảng cáo cần biết một người đã thấy một quảng cáo bao nhiêu lần trong 1, 7 hay 30 ngày, để chặn hiện quá nhiều và để dự đoán khả năng click. Câu trả lời phải có **trong lúc trang đang tải**: p99 dưới 8 ms ở 200.000 QPS.

## Vì sao không cộng sẵn
- Hệ log có thể gửi trùng một event.
- Luật nghiệp vụ cũng đòi dedup: một lần chèn quảng cáo chỉ tính một lượt xem trong ngày.
- Tổ hợp quảng cáo, nhóm, chiến dịch, loại trang và khoảng thời gian quá nhiều để tính trước.

Vì vậy phải giữ event gốc và đếm lúc có câu hỏi.

## Thay đổi chính
Pinterest không để từng client tự lấy event về đếm, mà dựng service chung **Aperture** trên RocksDB. Key gồm người dùng, loại bucket (ngày, giờ, phút) và số bucket.
1. Tracking endpoint ghi event vào Kafka, consumer chuyển sang Aperture.
2. Aperture ghi event vào các bucket cần thiết bằng merge operator, tức chỉ nối thêm.
3. Khi có câu hỏi, Aperture chỉ đọc bucket nằm trong khoảng thời gian.
4. Nó dedup, lọc rồi đếm ngay cạnh dữ liệu.

Event chỉ là một dãy byte; client gửi bitmask để nói byte nào là trường cần gộp. Nhờ vậy thêm loại hành động mới không phải sửa Aperture.

Hệ quảng cáo chỉ hỏi **sau khi** đã có danh sách ứng viên, nên không phải lấy số của mọi quảng cáo người đó từng thấy.

## Vì sao chia bucket
Để mọi event của một người trong một record thì hỏi một ngày cũng phải đọc cả lịch sử.

## Cái giá
Mỗi event được ghi tới ba lần cho ba loại bucket. Mỗi câu hỏi chỉ nhận một khoảng thời gian. Client phải tự giữ định nghĩa event.

## Bài học cho SWE
- Khi luật dedup nằm trong định nghĩa của con số thì giữ event gốc (vì tổng đã cộng không sửa lại được).
- Khi đếm lúc đọc thì chia dữ liệu theo thời gian (vì lượng đọc phải theo câu hỏi, không theo lịch sử).

## Liên quan
- [[counter-va-aggregation-gan-dung]]
- [[netflix-2024-distributed-counter]] (chọn cộng dồn trước) · [[grab-2026-counter-storage]]
