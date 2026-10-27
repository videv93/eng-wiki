---
type: "source"
company: "Replicate"
year: 2023
year_note: "Năm theo sheet 'Tất cả bài'; ngày đăng 2023-04-19 theo danh sách bài của site (company-posts.json). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "1. Khởi đầu"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://replicate.com/blog/autocog"
tags: "AutoCog, GPT-4, vòng lặp tự sửa, context window, cog.yaml, predict.py, agent, prompt"
concepts: ["coding-agent-trong-engineering"]
fulltext: true
---
# AutoCog — Generate Cog configuration with GPT-4

**[[replicate]] · 2023 · 1. Khởi đầu · Độ khó: Dễ** — [bài gốc](https://replicate.com/blog/autocog)

> Replicate là nền tảng chạy model qua API; số đo và nhận định về sản phẩm là "theo Replicate" (họ tự đo).

## Bối cảnh
- Andreas Jansson (Replicate) làm AutoCog: dùng GPT-4 viết `cog.yaml` và `predict.py` để đóng gói repo ML, theo kiểu Auto-GPT.

## Thay đổi chính
- **Vòng lặp:** xếp file của repo theo độ liên quan; đưa vào GPT-4 bao nhiêu file vừa cửa sổ ngữ cảnh; sinh hai file cấu hình; chạy `cog predict`; lỗi thì chẩn đoán và sửa, tối đa năm lần.
- **Cắt việc nhỏ:** mỗi việc con là một prompt cộng đoạn mã đọc kết quả; cửa sổ ngữ cảnh (bài ghi 8096 token) buộc phải xếp hạng rồi cắt file.
- **Hay hỏng khi** sai version package hoặc lạc hướng. Cờ `--continue` cho người sửa tay rồi chạy tiếp; theo bài thường chỉ cần một cú huých.

## Bài học cho SWE
- Với agent thời đó, hiệu quả nằm ở chia nhỏ tác vụ và quản ngân sách ngữ cảnh; chừa chỗ cho người chen vào giữa vòng lặp.

## Liên quan
- [[vercel-2026-software-factory-ai-sdk]] · [[coding-agent-trong-engineering]]
