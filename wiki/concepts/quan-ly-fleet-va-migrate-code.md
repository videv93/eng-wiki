---
type: concept
name: Quản lý fleet và migrate code hàng loạt
sources: [spotify-2022-doi-data-orchestration, ebay-2022-library-releases, spotify-2023-fleet-management-phan-1, spotify-2023-fleet-management-phan-2, spotify-2023-fleet-management-phan-3, allegro-2024-tu-dong-migrate-code, spotify-2026-honk-migrate-dataset, notion-2025-ratcheting-eslint, stripe-2022-migrate-typescript, yelp-2026-flow-sang-typescript, yelp-2026-graphql-codegen, etsy-2021-hanh-trinh-typescript]
---
# Quản lý fleet và migrate code hàng loạt

## Bài toán
Khi số component (repo, service, pipeline, thư viện) tăng nhanh hơn số kỹ sư, chi phí của mỗi thay đổi xuyên suốt (nâng thư viện, vá bảo mật, đổi API nội bộ, khai tử dataset) tỉ lệ với số component chứ không với độ khó của thay đổi. Mỗi team tự làm thì một migration kéo dài nhiều tháng (Spotify: nâng Java mất 8 tháng, khoảng 2.000 PR) và luôn có đuôi dài không ai làm. Bài toán ở đây là **đổi đơn vị thay đổi từ "một repo" sang "cả fleet"**: ai viết thay đổi, máy áp nó thế nào, và vì sao chủ của mỗi repo tin được thay đổi mà họ không viết.

Trang này nói về thay đổi code và cấu hình trên nhiều repo. Migration dữ liệu/hệ thống đang chạy nằm ở [[migration-khong-downtime]]; nền tảng nói chung nằm ở [[nen-tang-noi-bo-cho-service]].

## Diễn tiến theo thời gian
- **2019→2022 · Spotify:** điều phối 20.000 pipeline batch phát hành dưới dạng thư viện (Luigi, Flo) đóng trong image; user không nâng phiên bản nên nền tảng không đẩy được bản sửa tới hơn 1.000 repo. Chuyển sang dịch vụ Flyte với SDK mỏng: logic ở backend, nâng cấp tập trung. [[spotify-2022-doi-data-orchestration]]
- **2020→2021 · Etsy:** monorepo hơn 17.000 file JS chuyển sang TypeScript strict **từng file, từng team**: công cụ và kiểu cho thư viện dùng chung trước; kiểu API sinh từ OpenAPI; lint cấm `!` và `as`; commit hook chặn người ngoài safelist viết TypeScript trước khi team học xong. Cố ý không dùng công cụ tự chuyển. Cuối 2021: mọi team onboard, khoảng 25% file có kiểu. [[etsy-2021-hanh-trinh-typescript]]
- **2021→2023 · Spotify (Fleet Management):** fleet-first: hơn 80% component production được quản lý; BOM Java tự onboard mọi backend và tự merge (96% dùng BOM, 80% bản dưới 7 ngày tuổi); Fleetshift chạy biến đổi code đóng trong image Docker trên Kubernetes, automerger mặc định bật (opt-out), Fleetsweep thử trước khi gửi PR, rollout theo cohort cho pipeline batch. 2022: hơn 270.000 PR, 77% tự merge; framework mới tới 70% service từ khoảng 200 ngày còn dưới 7 ngày; Log4j tới 80% backend trong 9 giờ. Hạ tầng phải khai báo dạng dữ liệu (Kubernetes CRD, khoảng 20 operator) mới thay đổi hàng loạt được. [[spotify-2023-fleet-management-phan-1]] [[spotify-2023-fleet-management-phan-2]] [[spotify-2023-fleet-management-phan-3]]
- **2022 · eBay:** release lại hơn 3.000 thư viện cũ sau khi chuyển sang Maven: dựng DAG phụ thuộc, ưu tiên nút chặn nhiều cha; đổi từ push (service trung tâm kích job Jenkins) sang pull (job tự hỏi việc tiếp theo): từ 2–3 ngày còn khoảng 2 giờ. [[ebay-2022-library-releases]]
- **2022 · Stripe:** Flow → TypeScript cho Dashboard (hơn 3,7 triệu dòng) bằng **một PR**: codebase gắn chặt nên chuyển dần là phải sống với hai hệ kiểu; codemod (gốc của Airtable) sửa nhiều tháng, lỗi còn lại chèn `@ts-expect-error` (97.000 → 37.000), khoá monorepo ngày Chủ nhật, chạy lại script và QA ngay trước khi land. [[stripe-2022-migrate-typescript]]
- **2022→2026 · Yelp:** cùng bài toán Flow → TypeScript nhưng đi **từng package** (570 package, 1,4 triệu dòng, 3 năm 7 tháng) để không lúc nào mất type checking: `flowgen` sinh header Flow từ `.d.ts` làm cầu nối; dogfood 90 package nền trước khi mở; tiến độ tự nguyện chững lại thì chấm điểm package theo đồ thị phụ thuộc và đặt hạn EoL theo quý; phần đuôi đội nền tảng tự chuyển. [[yelp-2026-flow-sang-typescript]]
- **2023→2026 · Yelp:** đội Client Data **tự nhận toàn bộ migration** codegen GraphQL cho monorepo hơn 500 package: fork hai plugin (yarn patch), rồi đẩy ngược lên upstream thành tuỳ chọn chính thức ở GraphQL Codegen v6 để khỏi giữ bản vá riêng; sửa vài trăm lỗi còn lại từng lô (có trợ giúp của AI). Theo Yelp, bắt từng team tự sửa sẽ thành nhiều tháng điều phối; phần khó nhất là tìm chủ sở hữu code qua các lần tái cơ cấu. [[yelp-2026-graphql-codegen]]
- **2024 · Allegro:** hơn 2.000 service; breaking change của thư viện nội bộ được migrate bằng recipe OpenRewrite chạy vào chính PR của Dependabot; tự động 90% là đủ; migration có hạn chót thì force-merge PR đã build xanh. Theo Allegro, ai gây breaking change thì viết cách sửa; niềm tin mất nhanh khi PR khó hiểu hoặc chồng chất. [[allegro-2024-tu-dong-migrate-code]]
- **2025 · Spotify (Honk):** dùng lineage trong Backstage, Fleetshift và coding agent chuyển khoảng 1.800 pipeline khỏi hai dataset bị khai tử: 240 PR; bảng ánh xạ trường tường minh; bỏ Scio vì mỗi team viết một kiểu; repo không có test thì phải kiểm tay. [[spotify-2026-honk-migrate-dataset]]
- **2025 · Notion:** migrate code bằng ratchet: rule ESLint + baseline số lỗi theo file, CI cấm thêm, hạn mức chỉ đi xuống; lỗi đơn giản có autofixer chạy một lần trên toàn codebase, lỗi khó để người hiểu code sửa dần. Đã dùng cho class → function component, bỏ `any`, bỏ module cũ. [[notion-2025-ratcheting-eslint]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Mỗi team tự migrate theo hướng dẫn | Không cần công cụ | Nhiều tháng, đuôi dài, công lặp lại N lần | [[spotify-2023-fleet-management-phan-1]] |
| Team gây thay đổi viết bản sửa tự động (recipe/image) | Tổng chi phí giảm khi N lớn | Thêm việc cho người giữ thư viện; phải học công cụ | [[allegro-2024-tu-dong-migrate-code]], [[spotify-2023-fleet-management-phan-3]] |
| Tự merge khi qua test | Thay đổi phủ fleet trong ngày | Phụ thuộc chất lượng test từng repo; cần theo dõi sau merge | [[spotify-2023-fleet-management-phan-3]] |
| Rollout theo cohort dựa trên kết quả chạy thật | Bắt lỗi mà test trước merge không thấy | Chậm hơn; cần hệ đo sức khoẻ (deploy/chạy thành công) | [[spotify-2023-fleet-management-phan-3]] |
| Thư viện dày vs dịch vụ + SDK mỏng | Dịch vụ: nâng cấp tập trung, nhìn được workload | Phải vận hành dịch vụ; migrate người dùng sang | [[spotify-2022-doi-data-orchestration]] |
| Pull thay push khi phân việc cho worker | Ít node, không chờ lập lịch, dùng lại cache | Cần service trung tâm giữ hàng đợi | [[ebay-2022-library-releases]] |
| Chuyển từng file, từng team, không công cụ tự chuyển | Engineer học qua việc chuyển code quen; ranh giới rõ `.ts` = đáng tin | Chậm (khoảng 25% file sau một năm); phải chuẩn bị kiểu cho thư viện chung, đào tạo, chặn người chưa sẵn sàng | [[etsy-2021-hanh-trinh-typescript]] |

## Quy tắc rút ra
1. **Chuẩn hoá trước, tự động hoá sau:** component càng giống nhau (framework, BOM, chuẩn công nghệ) thì thay đổi hàng loạt càng rẻ; phần không chuẩn hoá luôn là đuôi tự động hoá không với tới (Spotify 2023, Honk 2025). [[spotify-2023-fleet-management-phan-1]] [[spotify-2026-honk-migrate-dataset]]
2. **Ai gây breaking change thì viết bản sửa**, chạy vào luồng có sẵn (PR của Dependabot, shift hằng ngày) thay vì bắt người dùng học công cụ mới. [[allegro-2024-tu-dong-migrate-code]] [[spotify-2023-fleet-management-phan-3]]
3. **Thay đổi không ai review cần test, canary, theo dõi sau merge, và khả năng deploy từ main bất kỳ lúc nào** (repave hằng tuần). [[spotify-2023-fleet-management-phan-1]]
4. **Mặc định bật (opt-out) cộng chỉ số sẵn sàng theo component** tạo động lực bổ sung test, thay vì chờ team tự chọn tham gia. [[spotify-2023-fleet-management-phan-3]]
5. **Cấu hình phải là dữ liệu và nằm trong version control** thì máy mới sửa hàng loạt được; nhập được hạ tầng sẵn có mà không đổi nó. [[spotify-2023-fleet-management-phan-2]]
6. **Thử trên toàn fleet trước khi gửi PR** (chạy biến đổi + build trên nhánh tạm) để không làm phiền người khác bằng PR hỏng. [[spotify-2023-fleet-management-phan-3]]
7. **Hạn chót + force-merge** là đuôi của danh sách ngoại lệ co dần khi migration có lý do bảo mật. [[allegro-2024-tu-dong-migrate-code]]
8. **Đo thời gian để một thay đổi phủ X% fleet** làm chỉ số tốc độ của nền tảng. [[spotify-2023-fleet-management-phan-1]]
9. **Trong một repo, ratchet thay cho đợt migrate lớn:** baseline số vi phạm, CI cấm thêm, hạn mức chỉ đi xuống, autofixer cho ca dễ, ca khó để người hiểu code sửa dần (Notion 2025). [[notion-2025-ratcheting-eslint]]
10. **Một lần hay từng phần tuỳ vào cấu trúc phụ thuộc:** codebase gắn chặt, không chia module (Stripe Dashboard) thì một PR được chuẩn bị kỹ rẻ hơn thời kỳ hai hệ cùng sống; codebase chia package (Yelp) thì chuyển dần với cầu nối hai chiều giữ được an toàn suốt quá trình nhưng mất nhiều năm. [[stripe-2022-migrate-typescript]] [[yelp-2026-flow-sang-typescript]]
11. **Tách "bỏ công cụ cũ" khỏi "sửa hết lỗi":** suppression có đếm (Stripe 37.000) hoặc chỉ cho phần đuôi (Yelp khoảng 2.000) để migration kết thúc trong thời hạn. [[stripe-2022-migrate-typescript]] [[yelp-2026-flow-sang-typescript]]
12. **Khi tiến độ tự nguyện chững lại, dùng đồ thị phụ thuộc để chọn thứ tự và hạn chót theo quý**; phần đuôi thường do đội nền tảng tự làm. [[yelp-2026-flow-sang-typescript]]
13. **Migration trong suốt: đổi engine, giữ interface** (cùng đường dẫn file sinh, cùng tên kiểu) để đội làm migration gánh hết độ phức tạp; bản vá cho công cụ bên ngoài thì đẩy ngược lên upstream thay vì giữ fork (Yelp 2026 GraphQL Codegen). [[yelp-2026-graphql-codegen]]
14. **Khi migration đổi ngôn ngữ của con người chứ không chỉ của code, rollout theo team với đào tạo là đường găng:** chuẩn bị công cụ và kiểu cho thư viện chung trước, mở cho từng team đã học xong (commit hook theo safelist), review mọi PR giai đoạn đầu (Etsy 2021). [[etsy-2021-hanh-trinh-typescript]]

## Câu hỏi mở
- Mọi nguồn là tự kể; chưa có nguồn nêu tỉ lệ sự cố do thay đổi tự merge gây ra.
- Monorepo (Google, Shopify monolith) và polyrepo (Spotify, Allegro) đối xử bài toán này khác nhau; chưa có nguồn so sánh trực tiếp trong wiki. Spotify cho rằng cách làm của họ vẫn áp được nếu chuyển sang monorepo. Yelp 2026 trả lời một phần từ phía monorepo: việc đã gom JavaScript vào một monorepo trước đó cho phép đổi công cụ cho cả hệ sinh thái bằng một PR (thay vì hàng trăm) và chỉ phải lo interop ở mức package [[yelp-2026-flow-sang-typescript]]; Yelp cũng cho rằng rollout dần của Rspack dễ hơn nhiều so với nhiều repo [[yelp-2026-webpack-sang-rspack]]. Vẫn là nhận định một phía, chưa có số liệu so sánh. Ba cách chuyển sang TypeScript (Stripe một PR, Yelp từng package, Etsy từng file theo team) chưa nguồn nào so chi phí hay tỉ lệ lỗi sau chuyển.
- Coding agent (Honk) mở rộng được tới loại thay đổi nào khi repo thiếu test: Spotify 2025 dừng ở việc để team chủ kiểm tay.
- Liên hệ: [[nen-tang-noi-bo-cho-service]] (nền tảng đẩy mặc định), [[migration-khong-downtime]] (migration hệ đang chạy, danh sách ngoại lệ co dần), [[deploy-va-release-an-toan]] (canary, rollout theo cohort), [[tu-dong-hoa-van-hanh]] (operator, reconcile), [[pipeline-du-lieu-va-analytics]] (khai tử dataset, lineage), [[ci-va-build-quy-mo-lon]] (thay đổi do máy tạo vẫn phải qua CI).
