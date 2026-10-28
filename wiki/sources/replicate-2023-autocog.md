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
- **Vòng lặp:** xếp file repo theo độ liên quan, nhét vừa cửa sổ ngữ cảnh (bài ghi 8096 token) vào GPT-4, sinh hai file, chạy `cog predict`, lỗi thì chẩn đoán và sửa, tối đa năm lần.
- **Hay hỏng** khi sai version package hoặc lạc hướng; cờ `--continue` cho người sửa tay rồi chạy tiếp.

## Bài học cho SWE
- Với agent thời đó, hiệu quả nằm ở chia nhỏ tác vụ, quản ngân sách ngữ cảnh và chừa chỗ cho người chen vào vòng lặp.

## Liên quan
- [[vercel-2026-software-factory-ai-sdk]] · [[coding-agent-trong-engineering]]
