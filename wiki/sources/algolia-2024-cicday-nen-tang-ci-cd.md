---
type: "source"
company: "Algolia"
year: 2024
year_note: "Ngày đăng 1/7/2024 hiện trên trang (Published: July 01, 2024)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.algolia.com/blog/engineering/cicday-2024-what-makes-a-good-ci-cd-platform/"
tags: "CI/CD platform, CI/CDay 2024, Failure vs Error, trạng thái build, flaky test, CI fatigue, merge queue, $/PR, ephemeral environment, platform team"
concepts: ["ci-va-build-quy-mo-lon"]
fulltext: false
read_via: webfetch
---
# CI/CDay 2024: What makes a good CI/CD platform?

**[[algolia]] · 2024 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://www.algolia.com/blog/engineering/cicday-2024-what-makes-a-good-ci-cd-platform/)

> **Nguồn thứ cấp:** Algolia tóm tắt các chủ đề ở CI/CDay 2024 (hội thảo châu Âu đầu tiên riêng về CI/CD, khoảng 80 người, không có bản ghi). Không mô tả hệ của Algolia; mọi nhận định ghi "theo bài recap của Algolia". URL gốc giờ trả 404, đọc qua bản Wayback bằng WebFetch; `raw/` chỉ là placeholder.

## Bối cảnh
- Với dev, CI/CD là dấu xanh/đỏ trên PR; với người dựng nó, là nền tảng chạy đủ loại kiểm lẫn build và deploy.

## Thay đổi chính (các điểm rút ra)
- **Hai trạng thái là không đủ:** job bị huỷ có chủ ý (chạy hằng ngày nhưng không có file liên quan đổi) không phải Success (làm đẹp tỉ lệ thành công) cũng không phải Failure.
- **Failure khác Error:** Failure là build bắt được lỗi, việc của dev; Error là chính hạ tầng CI hỏng, việc của ops.
- **Giao diện DevOps:** dev cần nó "cứ chạy", ops cần monitor và chi phí; nền tảng trưởng thành cần platform team, và nên là hộp công cụ cho từng team tự lắp.
- **Niềm tin:** `main` phải xanh mặc định; đỏ thành chuyện thường thì sinh **CI fatigue**: người ta chạy lại tới khi xanh, tăng tải, đỏ thêm. Flaky còn tệ hơn đỏ thật.
- **Nhanh hơn là tốt hơn:** job nhanh nhất là job không phải chạy: chọn test theo phần code đổi, cache artifact, chia song song, merge queue gom lô và bisect khi đỏ.
- **Chi phí:** môi trường cô lập cho từng nhánh là DX tốt nhất nhưng đắt nhất; hạ tầng CI có thể tốn hơn production. Đề xuất đo **$/PR**, tắt môi trường khi merge hoặc để lâu, mặc định tối giản và cho dev chọn thêm.

## Vì sao
- Theo bài recap, giá trị của CI/CD là niềm tin rằng trạng thái nó báo là sự thật; mọi thứ làm mòn niềm tin đó (flaky, đỏ kéo dài, chậm) đều tự khuếch đại.

## Bài học cho SWE
- Tách Error (hạ tầng CI) khỏi Failure (code) trong số liệu và trong việc ai trực.
- Đưa chi phí mỗi PR thành con số mà cả dev lẫn ops cùng thấy.

## Liên quan
- [[algolia-2015-dns-fallback]] · [[github-2024-merge-queue]] · [[reddit-2024-flaky-tests]] · [[stripe-2026-selective-test-execution]]
- [[ci-va-build-quy-mo-lon]]
