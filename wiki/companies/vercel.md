---
type: "company"
name: "Vercel"
years: "2019–2026"
sources: 17
---
# Vercel

## Mạch tiến hoá
Công ty làm framework Next.js (mã nguồn mở) và nền tảng chạy nó; nhận định về sản phẩm của chính họ trong các nguồn đều là "theo Vercel". Câu chuyện chia hai nửa. Về framework: Next.js bắt đầu bằng router theo file và render ở client; năm 2019 bản build phải sửa webpack để khỏi hết bộ nhớ khi có hàng trăm trang [[vercel-2019-webpack-memory]], và năm 2020 họ khuyên chuyển dần từng route qua proxy thay vì viết lại [[vercel-2020-incremental-adoption]]. Từ 2022 Vercel đề xuất (RFC) App Router đổi mô hình sang layout lồng nhau, Server Components và routing hướng server [[vercel-2022-layouts-rfc]], kéo theo hướng dẫn bảo mật cho ranh giới server/client [[vercel-2023-bao-mat-server-components-actions]] và lỗ hổng RCE ở giao thức RSC cuối 2025 [[vercel-2025-cve-2025-66478]]. Cache ngầm của `fetch()` bị thay bằng `use cache` với khoá suy từ phụ thuộc [[vercel-2024-hanh-trinh-caching]] [[vercel-2025-composable-caching]]; điều hướng tức thì với shell dùng chung theo route [[vercel-2026-next-16-3-instant-navigations]], được áp dụng cho v0 bằng vòng lặp agent [[vercel-2026-v0-navigations-instant]]. Bundler đổi từ webpack sang Turbopack: một compiler đa môi trường và tính toán gia tăng [[vercel-2024-turbopack-dev-stable]] [[vercel-2026-turbopack-incremental]], rồi tối ưu chunking theo đánh đổi request và byte [[vercel-2026-turbopack-chunking]]; Adapter API mở build output cho nền tảng khác [[vercel-2026-nextjs-across-platforms]]. Về nền tảng (2026): một lớp compute chung cho build, function và sandbox [[vercel-2026-fluid-compute-moi-hinh-dang]], firewall ngoài microVM [[vercel-2026-sandbox-network-boundary]], migrate trạng thái warm pool của build từ Redis sang DynamoDB [[vercel-2026-migrate-database-moi-build]], và một software factory cho repo AI SDK [[vercel-2026-software-factory-ai-sdk]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 2. Tăng trưởng | Next.js 8: build hàng trăm trang vượt heap 1,4 GB; semaphore 15 file đồng thời và bỏ CachedSource giữ RAM; sửa ở thượng nguồn webpack (lần cấp phát 548 MB → 182 KB). | [[vercel-2019-webpack-memory]] |
| 2020 | 2. Tăng trưởng | Hướng dẫn chuyển dần sang Next.js: subpath bằng basePath, rewrites về app cũ, micro-frontend monorepo + subdomain (bài 11/2020). | [[vercel-2020-incremental-adoption]] |
| 2022 | 4. Điều chỉnh | Đề xuất (RFC) App Router, chưa phát hành: thư mục app/ cạnh pages/, layout lồng nhau, Server Components mặc định, routing hướng server + cache theo segment, trạng thái loading qua Suspense. | [[vercel-2022-layouts-rfc]] |
| 2023 | 3. Quy mô lớn | Hướng dẫn bảo mật cho Server Components/Actions: gom truy cập dữ liệu vào Data Access Layer trả DTO, Server Action là endpoint công khai, taint/server-only chỉ là lưới an toàn. | [[vercel-2023-bao-mat-server-components-actions]] |
| 2024 | 4. Điều chỉnh | Turbopack cho next dev stable: một compiler đa môi trường, song song bằng Rust, Fast Refresh theo kích thước thay đổi, trace chẩn đoán; chưa có cache đĩa và production build. | [[vercel-2024-turbopack-dev-stable]] |
| 2024 | 4. Điều chỉnh | Cache: bỏ mặc định cache fetch, ép chọn động (Suspense) hay tĩnh (use cache) bằng lỗi lúc build; cacheTag/cacheLife (bài 10/2024, thử nghiệm). | [[vercel-2024-hanh-trinh-caching]] |
| 2025 | 4. Điều chỉnh | use cache là directive để compiler suy khoá từ tham số và closure; tham chiếu cho đầu vào không serialize (mẫu donut) (bài 1/2025). | [[vercel-2025-composable-caching]] |
| 2025 | 3. Quy mô lớn | CVE-2025-66478: RCE CVSS 10.0 ở giao thức RSC (gốc ở React) trên App Router 15.x/16.x; vá theo nhánh, không có workaround, xoay secret. | [[vercel-2025-cve-2025-66478]] |
| 2026 | 3. Quy mô lớn | Turbopack tính toán gia tăng: value cells, đồ thị bẩn lan truyền theo yêu cầu, aggregation graph, cache đĩa cho next dev (16.1). | [[vercel-2026-turbopack-incremental]] |
| 2026 | 3. Quy mô lớn | Chunking: chunk group, ước lượng lợi hại khi gộp, giả định 2/3 phiên một trang; 16.3 thêm chunk chưa gộp cho runtime chọn, cấu hình theo số liệu thật, runtime dùng chung. | [[vercel-2026-turbopack-chunking]] |
| 2026 | 3. Quy mô lớn | Adapter API ổn định (16.2): mô tả build có kiểu và phiên bản, bộ test dùng chung, adapter verified, working group với OpenNext và nhà cung cấp (bài 3/2026). | [[vercel-2026-nextjs-across-platforms]] |
| 2026 | 4. Điều chỉnh | 16.3 Instant Navigations: Stream/Cache/Block, một shell prefetch cho mỗi route, Instant Insights, instant() test helper (bài 6/2026). | [[vercel-2026-next-16-3-instant-navigations]] |
| 2026 | 4. Điều chỉnh | v0: agent chạy vòng lặp test fail → sửa → pass với Skill, 16 test hồi quy giữ điều hướng tức thì (bài 8/2026). | [[vercel-2026-v0-navigations-instant]] |
| 2026 | 4. Điều chỉnh | Trạng thái warm pool của build chuyển từ Redis sang DynamoDB (tháng 2–4): schema theo access pattern, dual write → shadow read, supply loop thành N+1 bị Redis che, sửa bằng gọi đồng thời (bài 8/2026). | [[vercel-2026-migrate-database-moi-build]] |
| 2026 | 3. Quy mô lớn | Fluid: một lớp compute cho build, function, sandbox; Hive, Fluid images (VHS), Drives; quy mô theo Vercel hơn 15 triệu build/ngày (bài 9/2026). | [[vercel-2026-fluid-compute-moi-hinh-dang]] |
| 2026 | 3. Quy mô lớn | Sandbox: firewall ngoài microVM (SNI, DNS), credential tiêm ở biên mạng bằng CA riêng, request forwarding qua proxy của khách (bài 8/2026). | [[vercel-2026-sandbox-network-boundary]] |
| 2026 | 4. Điều chỉnh | Software factory cho AI SDK: mỗi agent một việc, sandbox + chặn mạng, người merge mọi thay đổi; 25–35% PR merge do factory viết sau bốn tuần (bài 8/2026). | [[vercel-2026-software-factory-ai-sdk]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[coding-agent-trong-engineering]]
- [[kiem-thu-do-tin-cay]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[su-co-va-postmortem]]
- [[tach-compute-va-storage]]
- [[xac-thuc-va-phan-quyen]]
