---
type: "source"
company: "LinkedIn"
year: 2016
year_note: "Trang không ghi ngày trong bản đọc được; bài nhắc thông báo tháng 7/2015 và kỹ thuật mới triển khai \"trong năm nay\", wiki suy ra 2016."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://www.linkedin.com/blog/engineering/archive/less-is-more-optimizing-email-volume-part-1"
tags: "Email, Optimization, Linear programming, A/B test, Spark"
concepts: ["notification-platform", "nen-tang-ml", "thu-nghiem-ab-va-experimentation"]
fulltext: true
---
# LinkedIn giảm email: quyết định gửi hay bỏ cho từng email (LinkedIn, 2016)

**[[linkedin]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/archive/less-is-more-optimizing-email-volume-part-1)

> Theo LinkedIn, 2016. Phần 1 của series hai bài.

## Bối cảnh
Email kéo member quay lại, nhưng gửi nhiều thì họ unsubscribe hoặc báo spam. Báo spam nhiều có thể khiến nhà cung cấp email chặn cả LinkedIn.

## Đo trước khi cắt
LinkedIn bỏ ngẫu nhiên khoảng một nửa email của một nhóm trong một tuần, rồi so với nhóm nhận đủ:
- Nhóm bị bỏ có lượt xem trang giảm 2,6% (riêng Jobs và Search giảm 4%).
- Nhóm nhận đủ có nhiều phản hồi tiêu cực hơn 45%.

Cắt đều tay vì vậy mất tăng trưởng; phải chọn email nào đáng bỏ.

## Thay đổi chính
Bài toán được viết thành **linear programming**: gửi ít nhất có thể, giữ khoảng 99% số session đến từ email và chỉ còn khoảng 50% số phàn nàn, thêm ràng buộc riêng cho vài loại email quan trọng.

Hệ thống gồm hai nửa:
1. Offline, Spark train model đoán khả năng click và phàn nàn, rồi solver tính một bộ hệ số nhỏ từ email của **tuần trước**.
2. Online, message generator tạo email cho member.
3. Model chấm hai xác suất cho email đó.
4. Decision engine gửi nếu lợi ích kỳ vọng vượt thiệt hại kỳ vọng nhân hệ số, ngược lại thì bỏ.

## Vì sao
Không thể biết trước tập email của tuần tới để giải tối ưu trực tiếp. Phân bố email ít đổi giữa các tuần, nên hệ số giải từ tuần trước dùng được cho email mới. Nhờ vậy mỗi quyết định độc lập, chỉ cần điểm của model và vài hệ số.

## Cái giá
Cách này coi các email độc lập với nhau, trong khi cùng một member có thể nhận nhiều email. Bài không nêu kết quả sau khi triển khai; các con số trên là thí nghiệm ban đầu và mức mục tiêu.

## Bài học cho SWE
- Khi muốn giảm thông báo thì đo cả hai chiều bằng một nhóm bỏ ngẫu nhiên (vì chỉ nhìn click sẽ luôn kết luận nên gửi thêm).
- Khi một quyết định online cần tối ưu toàn cục thì giải offline ra vài hệ số rồi áp từng request (vì giải lại cho mỗi request không khả thi).

## Liên quan
- [[notification-platform]] · [[nen-tang-ml]] · [[thu-nghiem-ab-va-experimentation]]
- [[linkedin-2018-air-traffic-controller]] (cổng chung cho mọi kênh, hai năm sau)
