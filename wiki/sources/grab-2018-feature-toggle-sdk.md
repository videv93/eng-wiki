---
type: "source"
company: "Grab"
year: 2018
year_note: "Ngày đăng 2018-11-02 (trên trang)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/feature-toggles-ab-testing"
tags: "Feature toggle, A/B testing, SDK, S3, Go"
concepts: ["feature-flag-va-dynamic-config", "thu-nghiem-ab-va-experimentation"]
fulltext: true
---
# SDK feature toggle của Grab: quyết định tại chỗ, không gọi network (Grab, 2018)

**[[grab]] · 2018 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/feature-toggles-ab-testing)

> Theo Grab, 2018. Bài không nêu số liệu latency đo được ngoài mục tiêu dưới một micro giây.

## Bối cảnh
Hệ toggle cũ của Grab là một library Go gọi vào **một Redis dùng chung**, có cache cục bộ. Số microservice tăng thì Redis thành single point of failure. A/B test còn tệ hơn: trước 2017 mỗi team tự viết code thí nghiệm riêng, có khi mất hàng tuần.

## Thay đổi chính
SDK chỉ có hai hàm chính: `GetVariable()` lấy giá trị, `Track()` ghi lại sự kiện.
1. Người dùng sửa toggle trên web; định nghĩa được lưu thành JSON trên S3.
2. SDK trong mỗi service định kỳ kéo config về và dựng model trong bộ nhớ.
3. Lúc gọi, SDK so điều kiện (thành phố, loại xe, phần trăm hành khách) **ngay trong process**.
4. SDK trả giá trị, hoặc giá trị mặc định do nơi gọi truyền vào nếu có lỗi.
5. Quyết định được ghi lại và gửi đi theo lô, về sau phân tích bằng Presto.

Rollout và thí nghiệm dùng chung một API, nên chuyển từ thử sang bật hết không phải sửa code.

## Vì sao
- Không gọi network lúc đọc thì hệ toggle hỏng cũng không làm service chậm hay lỗi. Lúc chạy chỉ còn phụ thuộc S3.
- Ghi quyết định tự động, nên người phân tích biết chắc ai nhận variant nào.
- Event mã hoá nhị phân, chuỗi lặp trong một lô chỉ ghi một lần, vì cùng thiết kế này chạy trên điện thoại ở nơi data đắt.

## Cái giá
Thay đổi tới service chậm hơn một nhịp poll. Mỗi service giữ bản sao config trong RAM.

## Bài học cho SWE
- Khi mọi service đọc flag thì tính kết quả ở client (vì một kho chung trên request path là single point of failure).
- Khi thiết kế API đọc flag thì bắt nơi gọi đưa giá trị mặc định (vì lúc hệ config lỗi vẫn phải có câu trả lời).

## Liên quan
- [[feature-flag-va-dynamic-config]] · [[thu-nghiem-ab-va-experimentation]]
- [[grab-2024-giam-ram-sdk-config]] (cái giá của việc giữ mọi config trong RAM)
