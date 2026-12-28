---
type: "source"
company: "Amazon"
year: 2020
year_note: "Trang không ghi ngày; năm theo bản Wayback sớm nhất (2020-03-24)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://aws.amazon.com/builders-library/static-stability-using-availability-zones"
tags: "Static stability, Availability Zone, Control plane, Data plane, EC2"
concepts: ["cell-based-va-blast-radius", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Static stability: chuẩn bị sẵn cho lúc mất một AZ (Amazon, 2020)

**[[amazon]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://aws.amazon.com/builders-library/static-stability-using-availability-zones)

> Theo Amazon, bài trong Builders' Library.

## Bối cảnh
Cách thường gặp là chạy ở nhiều Availability Zone rồi autoscale khi một AZ hỏng. Amazon coi cách đó kém: lúc hỏng là lúc phải **dựa vào control plane** để tạo máy mới, tải config, lấy credential.

## Ý chính
Hệ **statically stable** tiếp tục làm việc đang làm khi dependency hỏng, dù không nhận được cập nhật mới.

- **Tách control plane khỏi data plane.** Tạo một EC2 instance cần nhiều bước; giữ instance chạy thì ít. Mỗi máy vật lý giữ sẵn thông tin định tuyến, nên control plane hỏng thì traffic cũ vẫn đi.
- **Service không có state:** với ba AZ, cấp dư 50%, tức mỗi AZ chỉ chạy ở 66% mức đã load test. Mất một AZ thì không phải làm gì.
- **Service có primary:** standby đã chạy sẵn ở AZ khác, không tạo node thay lúc cần.

## Giữ lỗi trong một AZ
Amazon còn deploy EC2 theo từng AZ vào các ngày khác nhau, và cho service nền tảng như NAT gateway chạy **riêng từng AZ**, chỉ nhận traffic cùng AZ.

## Vì sao
Load balancer thấy được lỗi rõ ràng, không thấy **gray failure**. Khi mỗi service trên đường gọi tự chọn AZ, xác suất một request tránh được AZ hỏng là (2/3)^N với N service. Nếu các service giữ traffic trong cùng AZ, xác suất vẫn là 2/3.

## Cái giá
Trả tiền cho công suất dự phòng, và vận hành nhiều bản theo AZ thay cho một bản theo region. Amazon vẫn khuyên kiểu đơn giản, region gọi region, cho đa số service. Bài không nêu incident cụ thể.

## Bài học cho SWE
- Khi tính công suất cho nhiều AZ thì tính cho lúc đã mất một AZ (vì tạo máy mới giữa incident phụ thuộc vào hệ phức tạp nhất).
- Khi service nằm sâu trên đường gọi của nhiều hệ thì giữ traffic trong AZ (vì mỗi lần băng qua AZ là thêm một cơ hội chạm vào phần hỏng).

## Liên quan
- [[cell-based-va-blast-radius]] · [[do-tin-cay-va-multi-region]]
- [[slack-2023-kien-truc-cell]] (AZ là cell, có nút rút traffic)
