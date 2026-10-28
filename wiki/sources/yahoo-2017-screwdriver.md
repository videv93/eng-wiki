---
type: "source"
company: "Yahoo"
year: 2017
year_note: "Ngày đăng 2017-01-12 (`datePublished` trong bản Wayback 2017-01-13)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://yahooeng.tumblr.com/post/155765242061/open-sourcing-screwdriver-yahoos-continuous"
tags: "Continuous delivery, Screwdriver, Jenkins, Pipeline as code, Trunk-based, PR environment, Rollback, Kubernetes, Docker Swarm"
concepts: ["ci-va-build-quy-mo-lon", "deploy-va-release-an-toan", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Open Sourcing Screwdriver, Yahoo's Continuous Delivery Build System for Dynamic Infrastructure

**[[yahoo]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://yahooeng.tumblr.com/post/155765242061/open-sourcing-screwdriver-yahoos-continuous)

> Bài thông báo open source; phần mô tả hệ nội bộ ngắn nhưng có số liệu quy mô.

## Bối cảnh
- Theo Yahoo, mọi sản phẩm đang hoạt động của họ đã deploy từ commit tới production hoàn toàn tự động (2017). Screwdriver là hệ build và release nội bộ đã dùng khoảng **5 năm**, xử lý hơn **25.000 build/ngày** và hơn **12.000 commit/ngày**, là điểm vào chung cho toàn Yahoo, hỗ trợ nhiều ngôn ngữ, build trên VM lẫn container.

## Thay đổi chính
- **Pipeline dễ dựng, nằm trong repo:** cấu hình pipeline sống trong repo code, nên developer tự cấu hình và review thay đổi pipeline như review code. Lý do: trước đó pipeline cồng kềnh, khó dựng và duy trì.
- **Trunk luôn ship được:** dùng GitHub flow có sửa đổi; PR là điểm vào để chạy test. Pipeline tự cấp tài nguyên động cho mỗi PR, deploy code và chạy test chức năng (cả Selenium); môi trường đó còn giữ một thời gian sau build để engineer vào xem thay đổi giao diện.
- **Rollback dễ:** chạy lại một phase của pipeline tại trạng thái đã lưu (git SHA + metadata deploy), dựa vào PaaS để deploy. Rollback là chọn phiên bản trong dropdown và bấm deploy; ai có quyền ghi trên project cũng làm được. Theo Yahoo, điều này giúp chuyển team sang DevOps, developer chịu trách nhiệm trạng thái production.
- **Tiến hoá phần chạy:** ban đầu Screwdriver là abstraction layer trên **Jenkins**, dùng Docker để cô lập và dùng plugin Jenkins cho coverage, báo cáo test. Khi lượng dùng vượt **một cluster Jenkins**, họ thêm khả năng scale ngang và lập lịch pipeline qua nhiều cluster Jenkins, rồi dùng Jenkins ít dần, tự xây thêm dịch vụ trên cloud nội bộ. Bản open source gồm frontend, API stateless điều phối, execution engine (Kubernetes, Docker Swarm) và launcher chạy lệnh trong container.

## Vì sao
- Pipeline là code thì self-service và review được; rollback là chạy lại một trạng thái đã lưu thì không cần quy trình riêng ([[deploy-va-release-an-toan]]).
- Một công cụ CI có sẵn (Jenkins) đi được tới một ngưỡng; sau đó nó thành một backend trong nhiều, rồi bị thay dần ([[ci-va-build-quy-mo-lon]], [[nen-tang-noi-bo-cho-service]]).

## Bài học cho SWE
- Lưu đủ metadata của mỗi lần deploy (SHA + dữ liệu deploy) để rollback chỉ là "chạy lại phiên bản cũ".
- Ephemeral environment theo PR giúp giữ trunk ship được mà không cần nhánh dài.
- Khi một cluster CI không đủ, orchestration layer riêng phía trên cho phép thay engine bên dưới mà không đổi giao diện của developer.

## Liên quan
- [[wix-2020-sap-xep-ci-cd]] · [[hotstar-2020-gocd-tren-kubernetes]] · [[yahoo-2015-bookkeeper]]
- [[ci-va-build-quy-mo-lon]] · [[deploy-va-release-an-toan]] · [[nen-tang-noi-bo-cho-service]]
