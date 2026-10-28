---
type: "source"
company: "Vercel"
year: 2023
year_note: "published_time 2023-06-22 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "4. Điều chỉnh"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://nextjs.org/blog/june-2023-update"
tags: "Next.js, App Router, Pages Router, streaming, incremental adoption, Turbopack, SWC, Fast Refresh, modularizeImports, cold start, serverless"
concepts: ["kien-truc-frontend", "migration-khong-downtime"]
fulltext: true
---
# Next.js App Router Update

**[[vercel]] · 2023 · 4. Điều chỉnh · Độ khó: Dễ** — [bài gốc](https://nextjs.org/blog/june-2023-update)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Bài kế hoạch/ưu tiên của đội Next.js, không có số đo.

## Bối cảnh
- Theo Vercel, Pages Router không được thiết kế cho streaming, nên muốn dùng Server Components, Suspense thì phải đổi lõi kiến trúc. Bài viết ngày 22/6/2023, khoảng bảy tuần sau khi App Router "stable" (13.4, 4/5/2023); họ thừa nhận chưa hài lòng với trải nghiệm và adoption tăng làm lộ nhiều bug.

## Thay đổi chính
- **Chuyển dần là không thể thương lượng:** chuyển từng route sang App Router và quay lại Pages Router cho route đó nếu không hài lòng.
- **Hiệu năng dev:** thay dần từng phần (Babel, Terser → SWC; webpack → Turbopack với engine tính toán gia tăng cache tới mức hàm), đồng thời vẫn vá kiến trúc webpack hiện tại: thêm `modularizeImports` mặc định cho thư viện icon lớn vốn buộc nạp lại hàng nghìn module mỗi request.
- **Production:** tối ưu bộ nhớ và cold start của function trên Vercel, thêm tracing (thử nghiệm).
- **Ổn định:** từ 13.4 đã vá nhiều lỗi lớn (bản 13.4.7); ưu tiên sửa lỗi trước tính năng mới.

## Bài học cho SWE
- Khi thay lõi, đầu tư song song cho kiến trúc cũ đang chạy, vì người dùng còn ở đó lâu hơn dự kiến.

## Liên quan
- [[vercel-2023-next-13-4-app-router-stable]] · [[vercel-2024-turbopack-dev-stable]]
- [[kien-truc-frontend]] · [[migration-khong-downtime]]
