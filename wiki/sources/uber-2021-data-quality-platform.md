---
type: "source"
company: "Uber"
year: 2021
year_note: "Ngày 5/8/2021 ghi trên trang."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/operational-excellence-data-quality/"
tags: "Data quality, Bloom filter, Celery, Lineage, Incident management"
concepts: ["data-quality-va-catalog", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Từ một test fail tới một incident được đóng (Uber, 2021)

**[[uber]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/operational-excellence-data-quality/)

> Số liệu là theo Uber, 2021.

## Bối cảnh
Giá surge của Uber được tính từ dữ liệu cung và cầu theo thời gian thực. Dữ liệu thiếu thì giá sai, và tài xế mất thu nhập.

Viết test bằng SQL thì dễ. Khó là làm việc đó cho hàng nghìn bảng: mỗi team đo một kiểu, tạo test bằng tay, alert nhầm nhiều, và báo xong không ai chắc lỗi đã được sửa.

## Chuẩn chung trước
Uber xem lại các incident dữ liệu lớn của mấy năm trước, rồi rút ra bốn loại test:

| Loại | Đo gì |
|---|---|
| Freshness | Bao lâu thì dữ liệu đủ 99,9% |
| Completeness | Số dòng so với bảng phía trước |
| Duplicates | Tỉ lệ dòng trùng primary key |
| Cross-datacenter | Hai bản ở hai datacenter có khớp không |

Loại cuối có hai cách. So số dòng thì mất vài giây. Dùng Bloom filter thì tốn hơn, nhưng chỉ ra được **dòng nào thiếu**.

## Luồng tự động
1. Bộ sinh test đọc metadata của bảng (hạng, SLA, partition) và lineage, rồi tạo test cho cả các bảng trước và sau nó. Người dùng chỉ phải khai primary key.
2. Engine chạy khoảng **100.000 lượt mỗi ngày** cho 18.000 test.
3. Test fail thì mới là cảnh báo nhẹ. Hết thời gian chịu đựng của bảng mà vẫn fail thì mới gửi alert.
4. Alert freshness chặn các alert khác, vì dữ liệu trễ thì đương nhiên cũng thiếu.
5. Hệ tự chạy lại test đã fail, mỗi lần chờ lâu hơn. Test pass thì incident **tự đóng**.

Người dùng cũng báo được lỗi mà hệ bỏ sót.

## Chặn dữ liệu xấu
Kết quả không chỉ nằm trên dashboard. ETL manager có thể dừng pipeline khi đầu vào không đạt; công cụ query báo nếu khoảng thời gian đang hỏi có incident.

## Kết quả
Hơn 2.000 bảng quan trọng, bắt được khoảng **90%** incident dữ liệu. Uber đo chính nền tảng bằng precision và recall, tính theo **thời gian** incident: bị người dùng ép đóng là báo nhầm, do người dùng báo là bỏ sót.

## Cái giá
Lineage và metadata đổi hằng ngày, nên phải có job dựng lại test mỗi ngày. Bảng thiếu primary key thì mất vài loại test. Chỉ dữ liệu từ lúc gắn test trở đi mới được kiểm.

## Bài học cho SWE
- Khi một lỗi làm nhiều test fail thì khai báo test nào phụ thuộc test nào (vì on-call engineer chỉ cần một alert cho một nguyên nhân).
- Khi đóng incident thì để test tự xác nhận (vì người quên bấm, và bấm rồi chưa chắc đã sửa).

## Liên quan
- [[data-quality-va-catalog]]
- [[tu-dong-hoa-van-hanh]]
- [[uber-2020-data-quality-monitor]] · [[grab-2026-data-mesh-dpi]] (cùng ý, thêm hợp đồng dữ liệu)
