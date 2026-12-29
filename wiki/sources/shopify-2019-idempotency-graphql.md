---
type: "source"
company: "Shopify"
year: 2019
year_note: "Năm theo queue; bản trích không có ngày đăng."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://shopify.engineering/building-resilient-graphql-apis-using-idempotency"
tags: "Idempotency key, GraphQL, Payment, Recovery point, Lock"
concepts: ["giao-dich-phan-tan", "ledger-va-doi-soat-tien", "idempotency-va-dedup", "api-design-va-graphql"]
fulltext: true
---
# Payment Service: chia request thành từng bước để retry biết phải làm tiếp từ đâu (Shopify, 2019)

**[[shopify]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/building-resilient-graphql-apis-using-idempotency)

> Theo Shopify, 2019. Bài không nêu số liệu traffic hay số lần trừ tiền trùng.

## Bối cảnh
Payment Service của Shopify nhận mutation `ChargeCreate`. Nếu client bị timeout, nó không biết tiền đã trừ chưa. Không retry thì người bán có thể mất tiền; retry thì người mua có thể bị trừ hai lần.

## Các hướng đã cân nhắc
- **Sửa tay từng ca:** không scale.
- **Tự động đối soát:** mỗi nhà cung cấp thanh toán mới lại cần code đối soát mới, và client cũng phải xử lý kết quả sửa.
- **API idempotent:** được chọn.

## Cách một request chạy
1. Client gửi idempotency key trong **input của mutation**, không qua HTTP header, để thiếu key thì GraphQL tự báo lỗi.
2. Service lock theo cặp client và key. Request trùng đến khi lần đầu còn chạy sẽ nhận 409.
3. Service tạo hoặc nạp bản ghi `IncomingRequest`. Nạp được nghĩa là retry; đã xong thì trả lại response cũ.
4. Handler chạy từng bước có tên và ghi tên bước vừa xong vào bản ghi.
5. Khi retry, các bước đã xong chạy hàm `recover`, các bước còn lại chạy `run`.

## Ranh giới giữa các bước
Mỗi bước chỉ thuộc một loại: không có side effect, chỉ ghi database (bọc trong một transaction), hoặc gọi ra ngoài. Trộn hai loại trong một bước thì khi lỗi không biết việc nào đã xảy ra. Tách ra thì trạng thái dở dang luôn có tên.

## Cái giá
- Mỗi request thêm vài lần ghi database.
- Lập trình viên phải viết theo một khuôn, lúc đầu thấy gượng.
- Đổi handler là đổi các điểm phục hồi. Bản mới phải hiểu được bản ghi dở của bản cũ, nên mỗi handler có test cho từng bước và từng kiểu phục hồi.
- Nếu API của nhà cung cấp bên ngoài không idempotent thì rất khó làm.

## Bài học cho SWE
- Khi viết handler có gọi ra ngoài thì tách bước theo loại side effect (vì chỉ khi đó retry mới biết phải tiếp tục từ đâu).
- Khi sửa handler đang chạy thì kiểm cả request dở dang từ phiên bản trước (vì chúng sẽ được retry trên code mới).

## Liên quan
- [[idempotency-va-dedup]]
- [[api-design-va-graphql]]
- [[giao-dich-phan-tan]] · [[ledger-va-doi-soat-tien]]
- [[airbnb-2019-tranh-thanh-toan-kep]] (cùng năm, chia request theo pha trước, trong và sau RPC)
