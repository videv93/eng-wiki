---
type: "source"
company: "Slack"
year: 2024
year_note: "Ngày đăng 2024-12-16 theo sheet 'Thu thập thủ công'; dự án làm trong mùa hè 2024 (dự án thực tập 7 tuần)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://slack.engineering/migration-automation-easing-the-jenkins-%e2%86%92-gha-shift-with-help-from-ai/"
tags: "CI migration, Jenkins, GitHub Actions, GitHub Actions Importer, regex correction, LLM correction, rate limit, internal action mirror, prompt engineering"
concepts: ["coding-agent-trong-engineering", "ci-va-build-quy-mo-lon", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Migration Automation: Easing the Jenkins to GHA shift with help from AI

**[[slack]] · 2024 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://slack.engineering/migration-automation-easing-the-jenkins-%e2%86%92-gha-shift-with-help-from-ai/)

> Số liệu là theo Slack (2024); số giờ tiết kiệm là ước tính trong bài.

## Bối cảnh
- Sau nhiều năm developer bực Jenkins (security, downtime, UX), Slack chuyển phần lớn CI job sang GitHub Actions (GHA): 242 pipeline trên 3 instance Jenkins.
- Một dự án thực tập 7 tuần dựng công cụ chuyển đổi tự động.

## Thay đổi chính
- **Chạy công cụ có sẵn trước, đo xem nó hỏng ở đâu:** GitHub Actions Importer (`gh actions-importer audit jenkins`) chuyển khoảng 50% pipeline không lỗi, 5% thất bại hẳn, còn lại chuyển dở. Audit summary cho thấy chỉ 8 build step hoặc environment không hỗ trợ gây hơn 90% thất bại.
- **Xem cả pipeline Importer báo "chuyển xong":** đọc vài chục file YAML, tìm ra bốn loại sửa, xếp theo RoI:
  1. Thay action gọi API github.com (bị rate limit) bằng mirror nội bộ trên GitHub Enterprise: RoI rất cao.
  2. Thay action bằng action khác (ví dụ action gửi tin Slack của bên thứ ba sang action nội bộ): RoI cao; cú pháp hai action khác nhau nên giao cho LLM.
  3. Thêm comment hướng dẫn việc chỉ người làm được (secret không lưu trên GitHub nên user phải tự sửa chỗ đọc secret): RoI trung bình.
  4. Xoá comment "X unsupported" thừa, vì phần lớn chức năng đó GHA đã có hoặc không cần: RoI thấp–trung bình.
- **Corrections tool chủ yếu không dùng AI:** với mỗi file YAML, áp mọi sửa bằng `str.replace` rồi mới áp sửa bằng LLM, ghi đè tại chỗ. Prompt LLM có ba phần (đặt bối cảnh kèm cú pháp action đích, các bước cụ thể, yêu cầu output chỉ là YAML) và danh sách điều cấm (không xoá comment, không đụng action khác).

## Vì sao
- Chỉ một trong bốn loại sửa cần AI; phần còn lại là thay chuỗi, rẻ và chắc. LLM lấp đúng khoảng trống thay chuỗi không làm được. Trên khoảng hai chục output được kiểm, LLM làm đúng 100% việc "thay A bằng B".
- Ước tính của Slack: làm tay khoảng 1.700 giờ (2–10 giờ mỗi pipeline tuỳ kinh nghiệm), có công cụ khoảng 360 giờ, tiết kiệm hơn 1.300 giờ (80%).
- Hai tuần sau khi phát hành, user báo vài lỗi trong workflow sinh ra; tác giả gom lỗi và cách sửa vào một tài liệu chung.
- Bài không nêu số liệu thật sau migration, chỉ có ước tính.

## Bài học cho SWE
- Khi migrate bằng công cụ có sẵn thì chạy nó trên toàn bộ trước và đọc báo cáo lỗi, vì một vài nguyên nhân thường gây phần lớn thất bại (ở Slack: 8 bước gây hơn 90%).
- Khi đã có pipeline sửa tự động thì để LLM chỉ làm phần thay chuỗi không làm được và giữ phần còn lại deterministic, vì theo Slack chỉ một trong bốn loại sửa cần AI.

## Liên quan
- [[coding-agent-trong-engineering]] · [[ci-va-build-quy-mo-lon]] · [[quan-ly-fleet-va-migrate-code]]
- [[zalando-2025-llm-migrate-thu-vien-ui]] (migration bằng LLM có ánh xạ viết tay)
