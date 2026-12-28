---
type: "source"
company: "Atlassian"
year: 2021
year_note: "Ngày đăng 2021-08-26 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.atlassian.com/engineering/how-we-build-data-residency-for-atlassian-cloud"
tags: "Data residency, Multi-region, Tenant migration, DynamoDB, Rollback"
concepts: ["data-placement-va-locality", "do-tin-cay-va-multi-region", "multi-tenancy-va-co-lap-tenant"]
fulltext: true
---
# Atlassian dời tenant giữa các region: copy hết rồi mới xoá (Atlassian, 2021)

**[[atlassian]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.atlassian.com/engineering/how-we-build-data-residency-for-atlassian-cloud)

> Theo Atlassian, 2021.

## Bối cảnh
Atlassian thử chuyển các khách có traffic chủ yếu từ châu Âu sang region Ireland. Trang tải nhanh hơn khoảng **500 ms ở p90**, nhiều hơn hẳn latency giữa hai lục địa, vì một trang gọi backend nhiều lần, có cả lần phải nối tiếp nhau. Sau đó họ mở sáu region.

Rồi khách đòi dữ liệu chỉ được nằm trong một vùng địa lý. Việc đặt dữ liệu từ tối ưu trở thành cam kết.

## Thay đổi chính
- Mỗi tenant có một **realm**: tập region được phép chứa dữ liệu.
- Mỗi service giữ nội dung của người dùng chia thành shard; shard khai báo mình nằm ở region nào.
- Shard của từng tenant trên từng service được ghi ở một hệ trung tâm; service khác đọc qua một service tối ưu cho đọc.

## Dời một tenant
1. Cloud Provisioner cho từng service **thêm** dữ liệu vào region mới.
2. Mọi service thêm xong, tenant hoạt động lại ngay.
3. Dữ liệu ở region cũ được **xoá** sau, chạy nền.

Bước thêm hỏng thì chỉ cần bật lại tenant ở chỗ cũ; bước xoá hỏng thì chạy lại lúc nào cũng được.

## Vì sao tách hai bước
Rollback phải dễ thành công hơn chính việc dời. Nếu nó cũng phức tạp như vậy thì lúc cần đến nó cũng sẽ hỏng. Định nghĩa là "thêm region" và "bớt region" cũng đúng cho service nằm ở nhiều region chồng nhau.

## Hai chỗ khó
- **Tenant lớn:** đọc và ghi hàng triệu bản ghi theo một tenant ID làm index của DynamoDB bị throttle. Issue Service chia mỗi tenant ID thành 10 phần, tenant lớn nhất dời xong dưới 60 phút.
- **Tin nằm trong queue:** một tin có thể chờ hàng giờ, tới lúc xử lý thì tenant đã dời. Consumer phải kiểm lại vị trí khi đọc, rồi bỏ hoặc chuyển tiếp.

## Cái giá
Tenant phải ngừng hoạt động trong lúc copy. Bài không nêu tỉ lệ dời hỏng hay tổng số tenant đã dời.

## Bài học cho SWE
- Khi điều phối một thay đổi qua nhiều service thì hoãn mọi bước xoá tới cuối (vì trước đó lúc nào cũng quay lại được).
- Khi dữ liệu có thể đổi chỗ thì kiểm vị trí cả lúc gửi lẫn lúc nhận (vì queue giữ quyết định cũ).

## Liên quan
- [[data-placement-va-locality]] · [[do-tin-cay-va-multi-region]] · [[multi-tenancy-va-co-lap-tenant]]
- [[asana-2020-data-center-eu]] · [[notion-2026-multi-region-data]] · [[github-2024-data-residency]] (cùng yêu cầu, ba cách làm)
