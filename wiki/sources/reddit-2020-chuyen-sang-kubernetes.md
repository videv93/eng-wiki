---
type: "source"
company: "Reddit"
year: 2020
year_note: "Ngày đăng 2020-10-12 (theo URL). Toàn văn lấy từ bản Wayback vì site chặn crawler."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki   # sheet "Roadmap đọc" không có stage/difficulty
roadmap: "4. Hành trình tiến hoá"
url: "https://redditblog.com/2020/10/12/the-great-k8s-migration/"
tags: "Kubernetes, Sidecar, Migration, Nền tảng nội bộ"
concepts: ["nen-tang-noi-bo-cho-service", "migration-khong-downtime"]
fulltext: true
---
# The Great K8S Migration

**[[reddit]] · 2020 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://redditblog.com/2020/10/12/the-great-k8s-migration/)

## Bối cảnh
- Reddit 15 tuổi (2020): nhiều kỹ sư hơn thì nhiều deploy hơn và codebase phức tạp hơn. Họ gom hạ tầng về một chuẩn trên Kubernetes để service owner chỉ lo service của mình.
- **Mô hình trước Kubernetes:**
  - service chạy trên VM trong EC2 Auto Scaling Group; mỗi VM chạy nhiều bản ứng dụng, quản lý bằng Einhorn để tận dụng CPU;
  - các **sidecar process** lo telemetry, cấu hình động (thí nghiệm, secret), service discovery;
  - hạ tầng khai báo bằng Terraform, bootstrap máy bằng Puppet từ một AMI chung.

## Thay đổi chính
- **Giữ nguyên các trừu tượng dev đã quen:**
  - mỗi service một namespace (dễ phân quyền theo team);
  - Deployment/ReplicaSet tương ứng Auto Scaling Group;
  - mỗi pod chạy một bản ứng dụng cộng các sidecar cần chia sẻ tài nguyên.

  Bỏ được Terraform và Puppet cho từng service, nên dễ deploy thêm thành phần theo service (ví dụ bộ gom metric riêng).
- **Case study: Campaign Management (CM)** của mảng Ads. Ads vốn tách biệt khỏi phần consumer nên tụt lại khi reddit.com chuyển sang Kubernetes.
  - Chuẩn bị: Docker image lên ECR; CI bằng Drone; pipeline deploy viết bằng **Starlark** cho Spinnaker; tài nguyên Kubernetes sinh từ manifest Starlark thay cho helm chart dài dòng.
  - **Chuyển kết nối lần lượt** từng service phụ thuộc (Ads API → Billing → Ads Serving, Reporting) sang CM mới, trong khi CM vẫn đang chạy production.
  - Incident nhỏ: service discovery sai vì Ads API ở cluster khác, revert và sửa trong vài phút. Bài học: trước khi chuyển, **gọi thử một endpoint của CM từ phía service nhận** để chắc là nó tìm thấy được.
  - Với job của team khác (ngôn ngữ khác), họ lưu cấu hình trước và sau thay đổi để quay lại được.
- Theo Reddit: "phải có cả một ngôi làng": cần nhiều team hạ tầng và team nghiệp vụ cùng tham gia.

## Bài học cho SWE
- Chuyển nền tảng thành công khi **giữ các trừu tượng dev đã quen** (sidecar, nhóm autoscale) và chỉ đổi phần bên dưới ([[nen-tang-noi-bo-cho-service]]).
- Chuyển một service đang chạy: dời **từng phụ thuộc một**, kiểm tra khả năng tìm thấy trước khi chuyển, và luôn giữ cấu hình cũ để revert ([[migration-khong-downtime]]).
- Phần tách biệt về tổ chức (Ads) thường tụt lại trong cuộc chuyển hạ tầng chung.

## Liên quan
- [[nen-tang-noi-bo-cho-service]]
- [[migration-khong-downtime]]
