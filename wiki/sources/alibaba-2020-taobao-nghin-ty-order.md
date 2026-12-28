---
type: "source"
company: "Alibaba"
year: 2020
year_note: "Ngày đăng 2020-10-20 (hiện trên trang)."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.alibabacloud.com/blog/storing-and-managing-taobaos-trillions-of-orders_596766"
tags: "Order history, Hot/cold data, HBase, X-Engine, PolarDB-X, Secondary index"
concepts: ["order-inventory-va-reservation", "chon-database-theo-workload", "chi-phi-ha-tang"]
fulltext: true
---
# Lưu hàng nghìn tỉ order của Taobao: bốn thế hệ database lịch sử (Alibaba, 2020)

**[[alibaba]] · 2020 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://www.alibabacloud.com/blog/storing-and-managing-taobaos-trillions-of-orders_596766)

> Theo Alibaba Cloud, 2020 (nhà cung cấp, giới thiệu X-Engine và PolarDB-X của chính họ).

## Bối cảnh
Order phải giữ vĩnh viễn vì có thể tranh chấp. Sau 17 năm, Taobao có hàng nghìn tỉ bản ghi liên quan tới order, chiếm hàng petabyte, trong khi user vẫn muốn mở lại order cũ.

## Thay đổi chính
1. Từ 2003: mọi order nằm trong một database Oracle.
2. Order quá ba tháng chuyển sang một Oracle riêng. Dữ liệu quá lớn nên phần này **không cho user truy vấn**.
3. Database lịch sử chuyển sang HBase: rẻ hơn, truy vấn được qua bảng index tự dựng.
4. Từ 2018: thay HBase bằng cluster PolarDB-X chạy **X-Engine**, có secondary index và nén cold data.

Bản cuối vẫn giữ hai database: InnoDB cho 90 ngày gần nhất, X-Engine giữ toàn bộ order. Order quá 90 ngày được sync sang rồi xoá khỏi database online.

## Vì sao
- **Bỏ HBase vì một lỗi user nhìn thấy:** nhiều loại order không chuyển sang đúng mốc 90 ngày, nên cuộn danh sách tới ranh giới thì order gần đây như biến mất. Năm 2018 khiếu nại tăng. HBase không có secondary index nhất quán để sắp lại theo thời gian.
- **Không dùng InnoDB cho phần lịch sử** vì chi phí lưu trữ quá cao.
- **Không gộp về một database** dù X-Engine tự tách hot/cold data: code của nhiều hệ nghiệp vụ đã dựa vào kiến trúc tách đôi suốt mười năm, sửa lại quá rủi ro.

## Cái giá
Ranh giới giữa hai database vẫn còn, cùng luồng chuyển dữ liệu phải chạy đúng. Alibaba khuyên hệ mới dùng một database có tách hot/cold data ngay từ đầu. Bài không nêu latency hay chi phí cụ thể, chỉ nói chi phí tương đương HBase.

## Bài học cho SWE
- Khi tách dữ liệu cũ theo tuổi thì kiểm truy vấn đi qua ranh giới, nhất là danh sách sắp theo thời gian (vì bản ghi chuyển chậm sẽ hiện như bị mất).
- Khi chọn kho cho cold data thì liệt kê cả query user cần, không chỉ giá mỗi GB (vì thiếu secondary index đẩy việc sắp xếp lên ứng dụng).

## Liên quan
- [[order-inventory-va-reservation]] · [[chon-database-theo-workload]] · [[chi-phi-ha-tang]]
- [[grab-2022-orders-oltp-olap]] (cũng tách order mới khỏi order cũ)
