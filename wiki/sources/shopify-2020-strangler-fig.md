---
type: "source"
company: "Shopify"
year: 2020
year_note: "Ngày đăng 2020-03-11 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://shopify.engineering/refactoring-legacy-code-strangler-fig-pattern"
tags: "Strangler fig, God object, Double write, Backfill, Rails"
concepts: ["deprecation-va-technical-debt", "migration-khong-downtime", "monolith-va-microservices"]
fulltext: true
---
# Shopify rút dần class Shop 3.000 dòng bằng strangler fig (Shopify, 2020)

**[[shopify]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/refactoring-legacy-code-strangler-fig-pattern)

> Theo Shopify, 2020. Ví dụ là một cột duy nhất; bài không nêu tổng thời gian.

## Bối cảnh
Class `Shop` trong monolith Rails của Shopify dài hơn **3.000 dòng**. Lúc công ty còn nhỏ, nó là một cửa hàng. Giờ nó chứa đủ thứ, và vì ranh giới mờ nên tính năng mới lại tiếp tục được nhét vào.

Team dùng một công cụ chấm độ phức tạp để chọn chỗ bắt đầu: phần cài đặt cửa hàng. Các cài đặt này được gọi ở khắp codebase, trong những phần team không rành.

## Vì sao không chuyển một lần
Họ biết mình sẽ đoán sai vài chỗ về nơi nên đặt từng cài đặt. Vì vậy mỗi bước phải **quay lại được**, và cửa hàng không được downtime.

## Các bước, với một cài đặt của Shopify Capital
1. Viết interface mới ở component đúng chủ, bên trong vẫn đọc ghi bảng cũ.
2. Đổi mọi nơi gọi sang interface mới.
3. Tạo bảng mới, rồi cho interface ghi **cả hai bảng** trong cùng một transaction.
4. Chạy job backfill dữ liệu cũ, lock từng cửa hàng trong lúc copy, rồi so hai bảng.
5. Chuyển đọc sang bảng mới.
6. Ngừng ghi bảng cũ, xoá code và cột cũ.

## Vì sao theo thứ tự này
Sau bước 2, chỉ còn một chỗ biết dữ liệu nằm ở đâu, nên các bước sau không đụng tới nơi gọi. Ghi hai bảng trước khi backfill thì không có dòng nào lọt giữa. Lock ngăn job ghi giá trị cũ đè lên một lệnh ghi vừa xảy ra.

## Cái giá
Bảy bước theo cách đếm của Shopify, cùng một job quét mọi cửa hàng, để dời **một** cột boolean. Trong lúc đó dữ liệu có ở hai nơi.

## Bài học cho SWE
- Khi tách một class lớn thì tạo interface trước, dời dữ liệu sau (vì gom nơi gọi về một chỗ mới đổi được kho bên dưới).
- Khi dual write trong lúc backfill thì lock từng dòng (vì hai bên ghi cùng lúc sẽ để lại giá trị cũ).

## Liên quan
- [[deprecation-va-technical-debt]] · [[migration-khong-downtime]] · [[monolith-va-microservices]]
- [[github-2015-scientist-merge]] (so hai bản trước khi chuyển)
