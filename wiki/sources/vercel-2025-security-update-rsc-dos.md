---
type: "source"
company: "Vercel"
year: 2025
year_note: "published_time 2025-12-11 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://nextjs.org/blog/security-update-2025-12-11"
tags: "Next.js, React Server Components, CVE-2025-55184, CVE-2025-55183, denial of service, source code exposure, Server Functions, React2Shell, patch"
concepts: ["bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Next.js Security Update: December 11, 2025

**[[vercel]] · 2025 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://nextjs.org/blog/security-update-2025-12-11)

> Advisory của Vercel, cố ý giấu chi tiết kỹ thuật; ra tám ngày sau [[vercel-2025-cve-2025-66478]]. Nhận định là theo Vercel.

## Thay đổi chính
- Soi bản vá React2Shell, nhà nghiên cứu tìm thêm hai lỗi ở giao thức RSC (gốc ở React), chỉ ở App Router, không lỗi nào cho thực thi mã.
- **DoS (cao):** request tạo sẵn gây vòng lặp vô hạn, treo tiến trình.
- **Lộ mã (trung bình):** một Server Function trả về mã đã biên dịch của hàm khác; secret viết thẳng trong code có thể bị inline vào đó.
- Không có workaround, phải nâng bản vá.

## Bài học cho SWE
- Bản vá lớn kéo người soi cùng bề mặt; secret nên đọc lúc chạy thay vì để trong code.

## Liên quan
- [[vercel-2025-cve-2025-66478]] · [[vercel-2023-bao-mat-server-components-actions]]
- [[bao-mat-ha-tang-va-secret]]
