---
type: "source"
company: "Global Payments"
year: 2025
year_note: "Ngày đăng 2025-08-26 (`datePublished`), trên AWS Database Blog."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://aws.amazon.com/blogs/database/how-global-payments-inc-improved-their-tail-latency-using-request-hedging-with-amazon-dynamodb/"
tags: "Request hedging, DynamoDB, Tail latency, AWS SDK for Java"
concepts: ["timeout-va-tail-latency", "key-value-store"]
fulltext: true
---
# Request hedging trên DynamoDB: bớt 29% p99, thêm 8% request (Global Payments, 2025)

**[[globalpayments]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://aws.amazon.com/blogs/database/how-global-payments-inc-improved-their-tail-latency-using-request-hedging-with-amazon-dynamodb/)

> Theo Global Payments và AWS, 2025. Số đo lấy từ môi trường giả lập, không phải production.

## Bối cảnh
Hệ duyệt giao dịch thẻ của Global Payments chạy trên DynamoDB, thiết kế cho 5.000 giao dịch mỗi giây lúc cao điểm. Khi test, latency đạt SLA tới p95 nhưng không đạt ở p99 và p99,9. Ở tải đó, 1% là 50 giao dịch mỗi giây.

## Cách làm
1. Gửi request như bình thường.
2. Quá một khoảng chờ mà chưa có trả lời thì gửi thêm một request y hệt, **không huỷ** cái đầu.
3. Lấy cái nào về trước.

Khác với retry: retry bỏ request cũ rồi mới gửi lại. Hạ timeout để retry sớm hơn thì dễ sinh lỗi thừa khi DynamoDB chậm chung.

Họ chỉ dùng cho bước **đọc** số dư và lịch sử. Bước ghi thì không, để giữ đúng giao dịch.

## Chờ bao lâu rồi gửi thêm
Không hedging, p99 là 9,5 ms.

| Chờ tới | p99 bớt | Request gửi trùng |
|---|---|---|
| p90 | 23% | 7% |
| **p80** | **29%** | **8%** |
| p70 | 29% | 12% |
| p60 | 26% | 19% |
| p50 | 26% | 27% |

p80 là điểm dừng hợp lý: chờ ngắn hơn nữa chỉ tốn thêm mà không nhanh hơn. Median gần như không đổi.

## Vì sao
Request chậm thường do một trục trặc nhất thời, ví dụ ở network, nên request thứ hai gửi gần như cùng lúc nhiều khả năng không gặp lại nó.

## Cái giá
Nhiều request hơn, tốn tiền hơn, code phức tạp hơn. Gửi trùng từ hai container ở hai AZ thì chịu được nhiều kiểu hỏng hơn, nhưng đắt hơn hẳn. Theo bài, với phần lớn trường hợp, retry sẵn có của SDK là đủ.

## Bài học cho SWE
- Khi dùng hedging thì tự đo vài mức chờ (vì sau một điểm, gửi sớm hơn chỉ thêm tải).
- Khi đo latency làm ngưỡng thì tách theo từng loại thao tác (vì `GetItem` và `Query` có latency khác nhau).
- Khi request có ghi dữ liệu thì chỉ hedging nếu ghi trùng vẫn an toàn (vì cả hai request đều có thể chạy xong).

## Liên quan
- [[timeout-va-tail-latency]]
- [[key-value-store]]
- [[linkedin-2015-p99-microburst]] (nơi hedging làm tệ hơn) · [[linkedin-2016-followfeed]]
