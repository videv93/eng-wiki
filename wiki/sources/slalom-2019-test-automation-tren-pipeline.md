---
type: "source"
company: "Slalom Build"
year: 2019
year_note: "Ngày 2019-03-15 theo datePublished trong bản Wayback sớm nhất (Medium slalom-build; toàn văn lấy từ Wayback 2026). Sheet để trống năm. Các ca là dự án khách hàng trong 5 năm trước đó, không nêu năm từng ca."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/slalom-build/why-isnt-all-test-automation-run-on-the-pipeline-b2c57afbdf5a"
tags: "Test automation, CI/CD pipeline, module test, site integration test, test double, SpringBootTest, in-memory database, Jenkins, refactor monolith"
concepts: ["kiem-thu-do-tin-cay", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Why isn't all test automation run on the pipeline?

**[[slalom]] · 2019 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://medium.com/slalom-build/why-isnt-all-test-automation-run-on-the-pipeline-b2c57afbdf5a)

> Bài quan điểm của một kỹ sư tư vấn, minh hoạ bằng bốn ca khách hàng ẩn danh. Nhận định là theo tác giả (Slalom).

## Bối cảnh
- Unit test đã chạy trong mọi pipeline, nhưng test API, UI, tích hợp, module thường vẫn chạy tay trên laptop. Theo tác giả, lý do quy về ba thứ: **giá trị** (chưa ai tin đáng làm), **kiến trúc** (hệ không chia module) và **khả thi** (không gọi được contract của module hay giả được dependency trong test runner).

## Thay đổi chính
- **Phân tầng:** *module test* chạy trong process với dependency được giả (test double), chặn merge ở nhánh feature; *site integration test* chạy sau khi deploy lên một môi trường có dependency thật, chỉ chứng minh các module ghép với nhau được, và quyết định có đẩy lên môi trường cao hơn hay không. Khuyên mỗi module một repo.
- **Bốn ca:**
  1. Test API chạy tay vì không có cách chạy service trong test runner. Gộp `SpringRunner` với runner `DataProviderRunner` đang dùng thành một runner, dùng `@SpringBootTest`, rồi đưa vào pipeline. Khoảng một ngày công, chi phí chạy thêm 0 USD vì runner còn dư capacity.
  2. Chỉ có UI site test, chạy tay; runner không được cài browser theo chính sách. Dựng Jenkins trên một VM có Chrome, chạy theo trigger và lịch, gia cố test cho trạng thái site thay đổi. Chi phí một VM cộng khoảng một ngày dựng.
  3. Test API site chạy tay vì database "khó giả". Dùng database in-memory của Hibernate (ba dòng cấu hình), biến site test thành module test chạy trong pipeline; khác database thật nhưng vẫn đáng.
  4. Ứng dụng desktop nguyên khối multi-threaded, có UI test trên pipeline nhưng sửa đâu vỡ đó. Refactor thành module storage, business logic, background, UI, giữ UI test làm lưới an toàn và thêm module test; mất khoảng hai tháng.

## Vì sao
- Lỗi bắt ở nguồn rẻ nhất, developer ít bị kéo về việc cũ. Khi test không chạy trong pipeline, tester liên tục vá test vỡ và thành "ném qua tường"; theo tác giả, bắt đầu dự án với mọi test trong pipeline dễ hơn đưa vào sau.

## Bài học cho SWE
- Rào cản thường là khả thi kỹ thuật nhỏ (runner, browser, DB giả) chứ không phải chi phí; mỗi ca chỉ tốn khoảng một ngày.
- Kiến trúc không có module thì không có module test; refactor có lưới UI test là đường ra, nhưng là phần đắt nhất.
- Giả dependency đánh đổi độ giống production lấy khả năng chạy mỗi lần merge; phần còn lại để cho test sau deploy.

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[ci-va-build-quy-mo-lon]]
- Cùng công ty: [[slalom-2017-kien-truc-quan-ly-secret]] · [[slalom-2016-lego-monolith]]
- Cùng bài toán: [[trendyol-2020-acceptance-test-tren-ci]] · [[doordash-2022-e2e-test-trong-production]] · [[miro-2023-contract-testing-tu-openapi]]
