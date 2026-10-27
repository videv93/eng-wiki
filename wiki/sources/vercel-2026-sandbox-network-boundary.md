---
type: "source"
company: "Vercel"
year: 2026
year_note: "datePublished 2026-08-10 (JSON-LD trang vercel.com). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://vercel.com/blog/a-sandbox-without-a-network-boundary-is-only-half-a-sandbox"
tags: "Vercel Sandbox, microVM, egress control, firewall, SNI, DNS, credential injection, TLS termination, OIDC, prompt injection, exfiltration, CIDR"
concepts: ["bao-mat-ha-tang-va-secret", "multi-tenancy-va-co-lap-tenant", "xac-thuc-va-phan-quyen"]
fulltext: true
---
# A sandbox without a network boundary is only half a sandbox

**[[vercel]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://vercel.com/blog/a-sandbox-without-a-network-boundary-is-only-half-a-sandbox)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Bài giới thiệu tính năng của Vercel Sandbox, nhưng phần mô hình đe doạ và cơ chế áp dụng chung được.

## Bối cảnh
- Chạy code không tin cậy (nhất là do agent sinh hoặc đọc từ repo) cần cô lập khỏi host **và** kiểm soát nó chạm tới đâu qua mạng. Theo Vercel, microVM chặn code chạm host hay workload khác nhưng không chặn lấy cắp dữ liệu, dò dịch vụ nội bộ, tấn công ra ngoài hay dùng credential có trong môi trường. Một prompt injection trong issue hay dependency chỉ cần ra được ngoài mạng để gửi dữ liệu đi, không cần thoát khỏi VM.
- Theo bài, các nghiên cứu gần đây cho thấy một đường mạng bị bỏ sót (DNS còn mở, allowlist rỗng mà "fail open", hostname hiểu khác nhau giữa policy và proxy, dịch vụ package bị dùng làm relay) cũng là lối thoát khỏi cô lập.

## Thay đổi chính
- **Chính sách mạng:** mở hoàn toàn, cô lập hoàn toàn, hoặc chi tiết (mặc định từ chối phần không khớp), kết hợp luật theo domain (chính xác với dịch vụ đổi IP) và theo CIDR (mọi giao thức, mạng riêng). Quyền kết nối thay đổi được theo vòng đời mà không restart (ví dụ cài dependency lúc đầu, thu hẹp trước khi chạy code không tin cậy, mở một đích để đẩy kết quả).
- **Firewall chạy trên host, ngoài microVM:** Linux chuyển hướng trong suốt TCP và DNS qua firewall, giữ đích gốc; với luật theo domain thì đọc **SNI** ở đầu bắt tay TLS, kiểm domain và CIDR, rồi kết nối thẳng không giải mã.
- **Tiêm credential ở biên mạng:** credential để trong biến môi trường hay file là bearer token ai trong sandbox cũng đọc và mang đi được. Thay vào đó, firewall tạo CA riêng cho sandbox (huỷ khi sandbox dừng), chỉ với các domain được cấu hình mới chấm dứt TLS để thêm hay thay header xác thực rồi nối TLS mới tới upstream. Credential không vào VM, chỉ gửi tới đích cấu hình, có thể giới hạn thêm theo path, method, query, header.
- **Request forwarding:** chuyển các HTTPS được chọn qua proxy của khách, kèm token OIDC định danh team, project, sandbox. Proxy thành lớp policy lập trình được (che trường nhạy cảm, quyền theo user, quét supply chain, audit, đổi danh tính lấy credential hẹp).
- Theo bài, mọi Vercel Sandbox đều có sẵn cả cô lập compute lẫn firewall; Vercel cho rằng sandbox không nên đòi gắn phương thức thanh toán mới xử lý an toàn code không tin cậy.

## Bài học cho SWE
- Cô lập tiến trình chưa đủ: biên mạng và quyền nằm trong ranh giới bảo mật; hãy liệt kê mọi đường (DNS, proxy, dịch vụ danh tính, mạng nội bộ).
- Đặt policy và secret ngoài môi trường chạy code không tin cậy, ngay cả khi code có root bên trong.
- Quyền nên rõ ràng và tạm thời: tới đích nào, request nào dùng credential, khi nào dừng hết.

## Liên quan
- [[vercel-2026-fluid-compute-moi-hinh-dang]] · [[vercel-2026-software-factory-ai-sdk]] · [[flyio-2024-macaroons]]
- [[bao-mat-ha-tang-va-secret]] · [[multi-tenancy-va-co-lap-tenant]] · [[xac-thuc-va-phan-quyen]]
