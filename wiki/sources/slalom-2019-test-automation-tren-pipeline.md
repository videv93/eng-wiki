---
type: "source"
company: "Slalom Build"
year: 2019
year_note: "Ngày đăng 15/3/2019 hiện trên trang (bản Wayback của Medium). Sheet không ghi năm."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/slalom-build/why-isnt-all-test-automation-run-on-the-pipeline-b2c57afbdf5a"
tags: "Test automation, CI/CD pipeline, module test, site integration test, test double, SpringRunner, in-memory database, refactor monolith desktop"
concepts: ["kiem-thu-do-tin-cay", "ci-va-build-quy-mo-lon"]
fulltext: false
read_via: webfetch
---
# Why isn't all test automation run on the pipeline?

**[[slalom]] · 2019 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://medium.com/slalom-build/why-isnt-all-test-automation-run-on-the-pipeline-b2c57afbdf5a)

> Bài quan điểm của một kỹ sư tư vấn, kèm bốn ca của khách (ẩn danh, trong khoảng 5 năm). Đọc qua bản Wayback bằng WebFetch; `raw/` chỉ là placeholder.

## Bối cảnh
- Unit test đã chạy trên pipeline ở hầu hết dự án, nhưng test API, UI, tích hợp thì thường vẫn chạy tay trên laptop. Tác giả quy về ba lý do: **giá trị** (tin là tốn kém), **kiến trúc** (hệ không chia module), **khả thi** (không gọi được contract của module trong tiến trình test, hoặc không double được dependency).

## Thay đổi chính
- **Phân hai loại test:** *module test* chạy trước merge, module chạy trong tiến trình test với dependency bị double; *site integration test* chạy sau deploy lên một môi trường, chỉ kiểm các module ghép với nhau và với giao diện ngoài. Gợi ý mỗi module một repo.
- **Bốn ca:**
  1. Test API Spring Boot chạy tay vì runner test xung đột: viết runner gộp `SpringRunner` với runner sẵn có, đưa vào pipeline; khoảng một ngày công, chi phí chạy thêm bằng 0 vì runner còn dư.
  2. Chỉ có test UI, runner CI không được cài trình duyệt theo chính sách: dựng một VM có Chrome chạy Jenkins, job theo trigger và lịch, làm test chịu được môi trường dao động.
  3. Test API phụ thuộc DB tưởng khó giả: dùng DB in-memory qua Hibernate (vài dòng cấu hình), đổi site test thành module test.
  4. Ứng dụng desktop nguyên khối đa luồng, sửa đâu vỡ đó: giữ test UI làm lưới an toàn, refactor thành các module storage, logic, nền, UI rồi thêm module test; khoảng hai tháng.

## Vì sao
- Theo tác giả, lỗi bắt ở nguồn là rẻ nhất, và test không chạy trên pipeline sẽ hỏng dần, kéo dev về việc cũ và đẩy tester vào sửa test thay vì thử nghiệm khám phá. Kiến trúc là phần khó sửa nhất; tốt nhất là có mọi test trên pipeline từ ngày đầu.

## Bài học cho SWE
- Khi test không vào được pipeline, hỏi lần lượt: có module tách được không, có gọi được contract trong tiến trình test không, dependency đã double chưa.
- Chặn trước merge bằng module test; dành test trên môi trường thật cho phần tích hợp, chạy sau deploy.

## Liên quan
- [[slalom-2016-lego-monolith]] · [[airbnb-2020-test-pipeline-soa]] · [[trendyol-2020-acceptance-test-tren-ci]]
- [[kiem-thu-do-tin-cay]] · [[ci-va-build-quy-mo-lon]]
