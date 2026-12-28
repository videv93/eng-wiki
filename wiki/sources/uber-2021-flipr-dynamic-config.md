---
type: "source"
company: "Uber"
year: 2021
year_note: "Trang không ghi ngày; năm theo bản Wayback sớm nhất ở eng.uber.com (2021-04-12)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/flipr/"
tags: "Dynamic config, Feature flag, Host agent, Fan-out cache, Rollout"
concepts: ["feature-flag-va-dynamic-config", "deploy-va-release-an-toan"]
fulltext: true
---
# Flipr: config động cho 700 service của Uber (Uber, 2021)

**[[uber]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.uber.com/us/en/blog/flipr/)

> Theo Uber, 2021.

## Bối cảnh
Flipr giữ hơn 350.000 property, đổi khoảng 150.000 lần mỗi tuần, cho hơn 700 service trên hơn 50.000 host.

Một key trong Flipr có thể có **nhiều giá trị tuỳ ngữ cảnh** lúc gọi: thành phố, user, phiên bản app, giờ trong ngày. Nhờ vậy một luật như "bật cho admin ở New York" không cần sửa code.

## Đường đi của một thay đổi
1. Người sửa đổi property trên UI; schema kiểm kiểu dữ liệu và người khác review.
2. Backend lưu thay đổi.
3. Lớp gateway giữ bản sao, để hàng chục nghìn host không hỏi thẳng backend.
4. Host agent trên mỗi máy kéo từ gateway và **ghi xuống đĩa**, dùng chung cho mọi container.
5. Client library đọc file, giữ trong RAM và tính luật ngay tại chỗ.

## Vì sao
- Gateway, backend hay network hỏng thì service vẫn đọc bản trên đĩa.
- Host agent tách phần kéo dữ liệu khỏi library, nên nâng cấp nó không cần đụng vào từng service.
- Đổi giá trị mất vài giây, còn deploy code thì lâu.

## Giữ an toàn
Config được rollout dần theo phạm vi vật lý thay vì bật toàn cầu, để giảm blast radius. Hệ nối với monitoring và tự rollback khi phát hiện vấn đề. Một job kiểm file trên đĩa có khớp với backend không.

## Cái giá
Dữ liệu là eventual consistency: vừa ghi xong đọc lại có thể thấy giá trị cũ. Bài không nêu thời gian lan truyền hay incident nào do Flipr.

## Bài học cho SWE
- Khi config phải tới mọi host thì để một agent trên máy ghi ra đĩa (vì service vẫn khởi động và chạy được khi hệ config sập).
- Khi config đổi hành vi production thì rollout theo bậc và nối với rollback tự động (vì nó nhanh như thế với cả thay đổi sai).

## Liên quan
- [[feature-flag-va-dynamic-config]] · [[deploy-va-release-an-toan]]
- [[airbnb-2026-dynamic-config-an-toan]] (cùng bài toán, năm năm sau)
