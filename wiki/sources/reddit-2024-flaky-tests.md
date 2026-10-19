---
type: "source"
company: "Reddit"
year: 2024
year_note: "Post r/RedditEng `1ap4axo` (2/2024); bản Wayback sớm nhất 2024-02-23. Reddit chặn crawler nên tải từ Wayback."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://www.reddit.com/r/RedditEng/comments/1ap4axo/from_fragile_to_agile_automating_the_fight/?utm_source=share&utm_medium=web2x&context=3"
tags: "Flaky test, Quarantine, CI, Bazel, iOS, Test metrics, Retry, Jira automation, Ownership"
concepts: ["ci-va-build-quy-mo-lon"]
fulltext: true
---
# From Fragile to Agile: Automating the fight against Flaky Tests

**[[reddit]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.reddit.com/r/RedditEng/comments/1ap4axo/from_fragile_to_agile_automating_the_fight/)

## Bối cảnh
- Project iOS của Reddit có **hơn 20.000 test unit/snapshot** và **2.500 UI test** (2024), tăng nhanh trong hai năm; flaky test tăng theo.
- Tác hại theo bài: không biết lỗi là thật hay báo giả, mỏi cảnh báo nên bỏ qua cả lỗi thật, mất niềm tin vào test, chẩn đoán CI tốn công, build lại tốn tiền hạ tầng.

## Thay đổi chính
- **Bước đầu: retry tới 3 lần.** CI trông ổn hơn ngay, nhưng không biết test nào flaky và flaky đến đâu. Rồi tắt tay theo báo cáo của người dùng; không scale với số test.
- **Flaky Test Quarantine Service (FTQS)**, theo vòng Quan sát → Nhận diện → Sửa → Đánh giá:
  - *Quan sát:* **Test Metrics Database** ghi mỗi lần chạy của mỗi test (class, case, giờ bắt đầu, trạng thái, branch, commit SHA), parse từ `.xcresult` và API BrowserStack.
  - *Nhận diện* bằng SQL theo cửa sổ thời gian (ví dụ 3 ngày gần nhất): test hỏng lặp lại trên develop/main (vốn đã phải qua trước khi merge), test vừa qua vừa trượt trên **cùng commit**, tỉ lệ lần chạy flaky trên tổng.
  - *Ngắn hạn:* đưa test flaky vào danh sách skip trong cấu hình build **Bazel**; FTQS tự mở PR và thêm team sở hữu làm reviewer. Đánh đổi được nói rõ: mất coverage tạm thời.
  - *Dài hạn:* tự tạo ticket Jira giao chủ test (test do team tính năng sở hữu theo shift-left), kèm lịch sử chạy và hướng dẫn sửa. Nguyên nhân hay gặp: phụ thuộc thứ tự không xác định, thiếu mock, phụ thuộc thời gian chờ UI.
  - *Đánh giá:* số lần hỏng trên main, tỉ lệ kết quả khác nhau trên cùng commit, tỉ lệ workflow hỏng vì test, thời gian PR từ tạo tới merge, số ticket mở/đóng và số test đang cách ly.

## Vì sao
- So sánh 6 tháng trước/sau (theo Reddit): workflow hỏng do test giảm **8,92%**, số lần chạy flaky giảm **65,7%**; mở rộng sang UI test thì độ ổn định tăng 9,75% theo tuần.
- Theo bài, FTQS vẫn là phản ứng sau; đang thử chạy test mới nhiều lần ngay ở PR và một Test Orchestration Service tự quyết test nào bị loại trước khi chạy.

## Bài học cho SWE
- Retry che triệu chứng nhưng xoá luôn tín hiệu; phải ghi lịch sử từng lần chạy thì mới biết test nào flaky.
- "Khác kết quả trên cùng commit" là định nghĩa flaky đo được bằng máy; cách ly tự động cần đi kèm chủ sở hữu và hạn sửa, không thì coverage mất vĩnh viễn.

## Liên quan
- [[reddit-2020-chuyen-sang-kubernetes]] · [[meta-2018-predictive-test-selection]] · [[github-2024-merge-queue]] · [[grab-2023-ios-ci-observability]]
- [[ci-va-build-quy-mo-lon]]
