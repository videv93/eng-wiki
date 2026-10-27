---
type: "source"
company: "Replicate"
year: 2024
year_note: "Năm theo sheet 'Tất cả bài'; ngày đăng 2024-11-26 theo danh sách bài của site (company-posts.json). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://replicate.com/blog/fast-flux-fine-tunes"
tags: "FLUX, LoRA, fine-tune, fp8, gộp weight, lora_scale, định tuyến theo bản đã nạp, go_fast, Hugging Face, Civitai"
concepts: ["nen-tang-ml", "multi-tenancy-va-co-lap-tenant"]
fulltext: true
---
# FLUX fine-tunes are now fast

**[[replicate]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://replicate.com/blog/fast-flux-fine-tunes)

> Replicate là nền tảng chạy model qua API; số đo và nhận định về sản phẩm là "theo Replicate" (họ tự đo).

## Thay đổi chính
- Tiếp [[replicate-2024-flux-nhanh-va-mo-nguon]]: bản fine-tune do người dùng train chạy bằng tốc độ model gốc (P50: schnell 0,6 giây, dev 2,8 giây). Lần chạy đầu tốn thêm khoảng 2,5 giây nạp bản đó; sau đó request được **định tuyến tới instance đã nạp sẵn**.
- **Cách làm:** bản fine-tune là LoRA; họ lượng tử hoá sang fp8 rồi **gộp weight vào model gốc**, và nhân `lora_scale` 1,5 lần khi `go_fast=true` vì thấy ảnh đẹp hơn. Không bật `go_fast` vẫn nhanh gấp đôi.
- Có thêm bản FLUX nhận LoRA từ Hugging Face, Civitai hoặc URL qua `lora_weights`.

## Bài học cho SWE
- Với nhiều biến thể nhẹ trên một model nền, gộp biến thể vào nền và định tuyến theo bản đã nạp tránh nạp lại, đổi lại mỗi bản gộp chiếm một instance.

## Liên quan
- [[replicate-2023-lora-nhanh-hon-dreambooth]]
- [[nen-tang-ml]] · [[multi-tenancy-va-co-lap-tenant]]
