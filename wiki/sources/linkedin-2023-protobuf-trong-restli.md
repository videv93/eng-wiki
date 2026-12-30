---
type: "source"
company: "LinkedIn"
year: 2023
year_note: "Trang không ghi ngày trong thân bài; kết quả tìm kiếm ghi 11/4/2023."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.linkedin.com/blog/engineering/infrastructure/linkedin-integrates-protocol-buffers-with-rest-li-for-improved-m"
tags: "Rest.li, Protobuf, JSON, Schema, Migration"
concepts: ["rpc-va-schema-evolution", "migration-khong-downtime"]
fulltext: true
---
# Thay JSON bằng Protobuf cho 50.000 endpoint mà không ai phải sửa schema (LinkedIn, 2023)

**[[linkedin]] · 2023 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://www.linkedin.com/blog/engineering/infrastructure/linkedin-integrates-protocol-buffers-with-rest-li-for-improved-m)

> Số liệu là theo LinkedIn.

## Bối cảnh
Rest.li là framework REST của LinkedIn, hơn 50.000 endpoint chạy production. Từ đầu nó dùng JSON. JSON dễ đọc nhưng dài, và serialize chậm trong các ngôn ngữ có garbage collection; nén bằng gzip thì tốn thêm CPU.

Yêu cầu cho bản thay thế: gọn, nhanh, có thư viện cho tám ngôn ngữ, và cắm được vào chỗ serialize sẵn có. Protobuf được chọn trong bảy định dạng.

## Chỗ không khớp
Protobuf nhận ra field bằng **số**. Schema của Rest.li chỉ có **tên**. LinkedIn muốn giữ nguyên cách khai báo schema, nên không thể bắt mọi team đánh số.

## Thay đổi chính: bảng ký hiệu
Bảng này ánh xạ tên field sang số, máy tự sinh.

**Giữa các service:**
1. Server khởi động, đọc mọi schema theo một thứ tự cố định rồi sinh bảng. Mọi instance cùng phiên bản ra cùng một bảng.
2. Client chưa có bảng thì hỏi server qua một endpoint riêng, rồi cache lại.

**Với app web và mobile** thì không hỏi lúc chạy, vì làm chậm lúc mở app và gây dồn request khi server vừa deploy. Bảng được sinh lúc build và **chỉ thêm, không xoá**, để app cũ vẫn hiểu.

## Rollout
Nâng thư viện ở mọi service trước, chưa đổi gì. Sau đó bật dần bằng cấu hình phía client: header nói client gửi gì và muốn nhận gì.

## Kết quả
Throughput mỗi host tăng trung bình 6,25% cho response và 1,77% cho request. Service có payload lớn giảm latency tới 60%. Không service nào chậm đi rõ rệt.

## Cái giá
Mất dạng text dễ debug của JSON. LinkedIn cũng coi đây chỉ là một chặng: họ đã tính chuyển tiếp sang gRPC.

## Bài học cho SWE
- Khi định dạng mới cần thông tin mà schema cũ không có thì sinh nó bằng máy (vì rollout sẽ không phải chờ từng team).
- Khi client là app đã cài thì chỉ thêm vào hợp đồng (vì bản cũ còn chạy rất lâu).

## Liên quan
- [[rpc-va-schema-evolution]] · [[migration-khong-downtime]]
- [[linkedin-2015-restli-2x-nang-cap-giao-thuc]] (đổi giao thức lần trước)
