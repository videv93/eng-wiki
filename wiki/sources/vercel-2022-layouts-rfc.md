---
type: "source"
company: "Vercel"
year: 2022
year_note: "published_time 2022-05-23 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài'). Đây là RFC đề xuất, chưa phải thiết kế đã phát hành."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://nextjs.org/blog/layouts-rfc"
tags: "Next.js, App Router, thư mục app, nested layouts, React Server Components, Suspense, streaming, server-centric routing, loading.js, error.js, template.js, route groups, intercepting routes, parallel routes"
concepts: ["kien-truc-frontend", "cache-va-invalidation"]
fulltext: true
---
# Layouts RFC

**[[vercel]] · 2022 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://nextjs.org/blog/layouts-rfc)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Bài là RFC (đề xuất lấy ý kiến); API và tên file trong đó về sau còn đổi.

## Bối cảnh
- Router `pages/` của Next.js (từ 2016) ánh xạ file thành route: layout chỉ là component bọc tay, lấy dữ liệu chỉ ở cấp trang, mỗi lần chuyển trang tải lại JS của component và JSON props rồi render ở client.
- Theo Vercel, đây là thay đổi lớn nhất của Next.js từ lúc ra đời, dựa trên React 18 (streaming, Suspense, transition) và mở đường cho React Server Components. Ràng buộc: không breaking change, nên thêm thư mục `app/` chạy song song với `pages/`.

## Thay đổi chính (đề xuất)
- **Cây thư mục = cây layout:** `layout.js` bọc một subtree và không render lại khi đi giữa các trang anh em (giữ state); `page.js` là phần riêng của một segment. Root layout bọc toàn app; route group `(tên)` để tách layout hoặc tạo nhiều root layout mà không đổi URL.
- **Server Component là mặc định** trong `app/`; client component đánh dấu riêng. Server Component truyền được làm `children` cho client component (đã render xong ở server, không kèm code server-only).
- **Lấy dữ liệu ở nhiều segment trong một route:** layout và page cùng fetch; các fetch bắt đầu song song để tránh waterfall. Khi chuyển giữa segment anh em chỉ fetch và render từ segment đó trở xuống. Nếu hai segment có `revalidate` khác nhau thì chu kỳ ngắn hơn thắng; có một segment dynamic thì cả route render theo request (dùng props đã sinh lúc build cho phần tĩnh).
- **Server-centric routing:** khi điều hướng, server render component và trả "chỉ thị" cho React cập nhật DOM (không phải HTML hay JSON), nên không phải tải JS của component đã render ở server. Kết quả lưu trong cache phía client, tách theo segment để vô hiệu hoá được ở mọi cấp.
- **Trạng thái tức thì và lỗi cục bộ:** `loading.js` bọc segment bằng Suspense để hiện skeleton ngay; `error.js` là error boundary theo subtree (layout phía trên vẫn tương tác); `template.js` giống layout nhưng tạo instance mới mỗi lần điều hướng (cho animation, effect, state theo trang).
- **Mẫu nâng cao (mới nghĩ tới):** intercepting routes `(..)` để mở một route trong layout hiện tại (ví dụ modal ảnh, mở trực tiếp URL thì ra trang đầy đủ); parallel routes bằng "slot" `@tên` cho các vùng điều hướng độc lập.

## Vì sao
- Theo Vercel, router cũ khó làm layout lồng nhau, mỗi navigation render lại cả trang, và dữ liệu bị gom ở cấp trang nên sinh waterfall. Chuyển việc render sang server cho phép gửi ít JS hơn; đổi lại điều hướng phải chờ server, nên RFC bắt buộc có trạng thái loading tức thì.

## Bài học cho SWE
- Muốn đổi mô hình mà không phá người dùng cũ: thêm cấu trúc mới chạy song song (`app/` cạnh `pages/`) và để từng phần chuyển sang.
- Đẩy render về server làm điều hướng phải chờ mạng; phải thiết kế sẵn phần "hiện ngay" (shell, skeleton) và cache theo đơn vị nhỏ (segment) để không render lại cả trang.
- Chia UI theo cây thư mục giúp xác định ranh giới cache, lỗi và loading theo đúng cấu trúc, thay vì cấu hình rời.

## Liên quan
- [[vercel-2024-hanh-trinh-caching]] · [[vercel-2026-next-16-3-instant-navigations]] · [[vercel-2020-incremental-adoption]]
- [[mercari-2025-global-web-app]] · [[meta-2020-facebook-com-tech-stack]]
- [[kien-truc-frontend]] · [[cache-va-invalidation]]
