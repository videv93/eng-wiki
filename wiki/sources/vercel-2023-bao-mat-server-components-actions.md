---
type: "source"
company: "Vercel"
year: 2023
year_note: "published_time 2023-10-23 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài'). Nội dung theo Next.js 13/14 App Router; một số cờ (taint) lúc đó còn experimental."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://nextjs.org/blog/security-nextjs-server-components-actions"
tags: "Next.js, React Server Components, Server Actions, Data Access Layer, DTO, CSRF, taint, server-only, closure encryption, middleware, audit"
concepts: ["bao-mat-ha-tang-va-secret", "xac-thuc-va-phan-quyen", "kien-truc-frontend"]
fulltext: true
---
# How to Think About Security in Next.js

**[[vercel]] · 2023 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://nextjs.org/blog/security-nextjs-server-components-actions)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel".

## Bối cảnh
- Server Components làm mờ ranh giới server/client: một props truyền xuống client component có thể mang theo dữ liệu nhạy cảm mà không ai để ý. Bài hướng dẫn nhóm bảo mật cách nghĩ về mô hình này, tập trung vào rủi ro lộ dữ liệu vô tình.

## Thay đổi chính (các nguyên tắc theo Vercel)
- **Chọn một mô hình xử lý dữ liệu và bám theo:** (1) *HTTP API*: Server Component gọi REST/GraphQL như client, coi runtime là không tin cậy, không giả định mạng nội bộ an toàn; hợp khi đã có đội backend chuyên bảo mật. (2) *Data Access Layer* (khuyến nghị cho dự án mới): một thư viện nội bộ gom mọi truy cập dữ liệu, mỗi hàm nhận user hiện tại, kiểm quyền rồi mới trả DTO an toàn để chuyển xuống client; chỉ lớp này được đọc `process.env`. (3) *Truy vấn ngay trong component*: chỉ hợp prototype, phải soi kỹ mọi file `"use client"` xem props có quá rộng (cả object `User`, `token`, `creditCard`).
- **Đọc:** `searchParams`, params và header là input client kiểm soát được, mỗi lần đọc dữ liệu phải kiểm lại quyền, không truyền cờ kiểu `?isAdmin=true`, không dựa vào việc "đang ở `/[team]/`". Render không được có tác dụng phụ; nhờ vậy mô hình không dùng GET cho thay đổi, giảm hẳn CSRF.
- **Ghi (Server Actions):** `"use server"` mở một endpoint cho mọi hàm export; ai có id thì gọi được với tham số tuỳ ý, nên hàm phải kiểm quyền và kiểm tham số (ví dụ bằng zod). Biến bị closure bắt được mã hoá bằng khoá sinh lúc build (mỗi build một khoá, nên một action chỉ gọi được cho đúng build; nên dùng Skew Protection khi redeploy; cấu hình khoá cố định được bằng `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY`). `.bind()` thì không mã hoá.
- **CSRF:** action chỉ nhận POST, cộng với SameSite cookie mặc định; Next.js 14 còn so header `Origin` với `Host`; không dùng CSRF token nên phải làm sạch HTML. Route handler (`route.tsx`) là lối thoát, phải tự lo CSRF.
- **Ngăn lộ dữ liệu:** `import 'server-only'` làm build lỗi nếu client component import; dùng `class` cho bản ghi dữ liệu vì class không truyền được sang client; API `taint` (experimental) chặn object hoặc chuỗi duy nhất, nhưng không chặn giá trị suy ra, nên chỉ là lớp bổ sung.
- **Lỗi, middleware:** production chỉ gửi hash lỗi chứ không gửi nội dung; không chạy dev mode cho production. Middleware nên dùng allow list vì cùng một dữ liệu đi qua nhiều đường (HTML, payload RSC khi điều hướng `?_rsc=`, Server Action POST); Server Action thừa hưởng quyền của trang chứa nó.
- Cuối bài là danh sách kiểm toán: Data Access Layer có tách biệt không, props của `"use client"`, mọi `"use server"`, các segment `[param]`, middleware, route handler.

## Vì sao
- Rủi ro mới nằm ở chỗ code chạy cả hai phía và hợp đồng giữa chúng ngầm định; gom truy cập dữ liệu và kiểm quyền vào một lớp nhỏ làm bề mặt kiểm toán gọn lại.

## Bài học cho SWE
- Chốt một chỗ duy nhất đọc secret và dữ liệu, trả về object đã lọc, thay vì rải kiểm quyền khắp UI.
- Mọi endpoint do framework sinh (Server Action) phải được coi là API công khai: kiểm quyền và kiểm đầu vào ở bên trong.
- Cơ chế "đánh dấu" (taint, server-only) là lưới an toàn cho sai sót, không thay thế việc không đưa dữ liệu nhạy cảm vào vùng đó.

## Liên quan
- [[vercel-2025-cve-2025-66478]] · [[figma-2024-permissions-dsl]]
- [[bao-mat-ha-tang-va-secret]] · [[xac-thuc-va-phan-quyen]] · [[kien-truc-frontend]]
