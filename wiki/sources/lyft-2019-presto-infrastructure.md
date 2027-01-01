---
type: "source"
company: "Lyft"
year: 2019
year_note: "Ngày đăng 2019-08-22 (`datePublished`); toàn văn lấy từ bản Wayback 11/2019."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://eng.lyft.com/presto-infrastructure-at-lyft-b10adb9db01"
tags: "Presto, Presto Gateway, JVM GC, S3, Scheduled scaling"
concepts: ["olap-va-query-engine", "chi-phi-ha-tang"]
fulltext: true
---
# Một gateway trước nhiều cluster Presto (Lyft, 2019)

**[[lyft]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://eng.lyft.com/presto-infrastructure-at-lyft-b10adb9db01)

> Số liệu là theo Lyft, 2019.

## Bối cảnh
Dashboard của Lyft từng chạy trên Redshift, nơi dữ liệu và compute dính nhau: mỗi lần thêm node là dữ liệu dời chỗ và query rất chậm. Từ 2017 họ chuyển sang Presto đọc Parquet trên S3.

Tới 2019: 60 PB query được, khoảng 10 PB quét mỗi ngày, 1.500 người dùng mỗi tuần.

## Vì sao có gateway
Một cluster không gánh nổi, nên họ chia mỗi công cụ BI một cluster. Incident bớt đi, nhưng có cluster nghẽn trong khi cluster khác rảnh, và nâng cấp vẫn phải dừng.

Presto Gateway là một proxy đứng trước mọi cluster:

1. Client gửi query tới gateway, không biết phía sau có bao nhiêu cluster.
2. Gateway chọn cluster theo luật định tuyến.
3. Nó nhớ query nào chạy ở đâu, để các request hỏi tiếp về đúng chỗ.
4. Cần bảo trì thì gateway ngừng gửi query mới vào cluster đó.

Nó phải là proxy thật chứ không chuyển hướng HTTP, vì agent của các công cụ BI bên ngoài không đi theo chuyển hướng.

## Giới hạn làm cho bảo trì dễ
Mỗi query chạy **tối đa 30 phút** và quét tối đa 1 TB. Nhờ vậy chỉ cần ngừng gửi query trước 30 phút là tắt được cluster mà không giết query nào. Query nặng ghi một comment trong SQL để gateway đưa sang cluster có trần cao hơn.

Ba việc dựa vào điều đó:

- **Nâng cấp không downtime.**
- **Thay toàn bộ node mỗi 24 giờ,** vì chạy càng lâu GC càng dài. Lên Java 11, lần GC tệ nhất từ khoảng 400 giây còn vài giây.
- **Tắt một nửa số cluster ngoài giờ làm,** tiết kiệm khoảng **30%** chi phí.

## Trước khi lên phiên bản mới
Họ chạy lại query của cả một ngày cũ trên bản mới và so với số đã ghi, bên cạnh test tích hợp.

## Cái giá
Vẫn cấp dư máy để đón lúc query dồn. Restart mỗi ngày là tránh triệu chứng; bài không tìm root cause của việc chậm dần.

## Bài học cho SWE
- Khi muốn bảo trì không downtime thì đặt trần thời gian cho request trước (vì có trần mới biết chờ bao lâu là đủ).
- Khi tải theo giờ làm việc thì tắt nguyên cluster theo lịch (vì dễ hơn bớt từng node đang có query chạy).

## Liên quan
- [[olap-va-query-engine]]
- [[chi-phi-ha-tang]]
- [[pinterest-2019-presto]] · [[netflix-2014-presto-tren-aws]]
