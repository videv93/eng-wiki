---
type: concept
name: Xác thực và phân quyền (authn/authz)
sources: [soundcloud-2021-value-added-services, soundcloud-2021-domain-gateway, linkedin-2019-authorization-quy-mo, airbnb-2021-himeji-authorization, netflix-2021-edge-authentication-passport, figma-2024-permissions-dsl, flyio-2024-macaroons, clickhouse-2023-internal-data-warehouse, uber-2023-abac-charter, kubernetes-2024-cozystack-api-server, cloudflare-2025-outage-dashboard-api, canva-2026-session-revocations, coinbase-2026-temporal-cloud, twitter-2021-security-keys]
---
# Xác thực và phân quyền (authn/authz)

## Bài toán
Ở monolith, mỗi dữ liệu thường chỉ có một đường vào, nên kiểm tra quyền nằm ngay đó: một hàm `has_access?`, một API mỗi resource. Khi hệ thống tách thành nhiều service, nhiều client, nhiều loại token, cả hai nửa đều vỡ:
- **Xác thực (authn), tức "ai đang gọi":** mỗi service phải tự hiểu cookie, token thiết bị, token đối tác; identity bị truyền dạng chuỗi trần và không ai kiểm toàn vẹn.
- **Phân quyền (authz), tức "được làm gì":** logic bị chép sang nhiều service rồi lệch nhau. Một lần check phải gọi nhiều service khác (fan-out), và chính service phân quyền trở thành phụ thuộc cứng của mọi request.

Trang này nói về **thiết kế và vận hành** hệ xác thực, phân quyền ở production: đặt quyết định ở đâu, mô hình dữ liệu quyền (ACL, RBAC, ReBAC kiểu Zanzibar, ABAC, policy), làm sao giữ nhanh và đúng. Quản lý secret, credential hạ tầng và sự cố bảo mật nằm ở [[bao-mat-ha-tang-va-secret]].

## Diễn tiến theo thời gian
- **2019 · LinkedIn:** ACL giữa các service (hơn 700 microservice, hàng chục triệu call/giây, hàng trăm nghìn resource). Client phân quyền nằm sẵn trong khung service, **giữ ACL trong bộ nhớ** và làm mới định kỳ từ ACL server (Espresso + Couchbase, CDC Brooklin để xoá cache). Log mọi lần check qua Kafka để audit. Quyền khẩn cấp lúc sự cố phải qua duyệt và tự hết hạn. [[linkedin-2019-authorization-quy-mo]]
- **2019→2021 · SoundCloud:** sau nhiều năm BFF, logic phân quyền bị nhân bản ở từng BFF và trôi mỗi bản một kiểu; lộ track riêng tư là kịch bản tệ nhất. Gom về **Value-Added Services** theo aggregate (Tracks VAS 2019, Playlists VAS 2020), rồi mỗi domain (Consumer, Creator) một **Domain Gateway** với luật phân quyền riêng. [[soundcloud-2021-value-added-services]] [[soundcloud-2021-domain-gateway]]
- **2020→2021 · Airbnb:** tách Rails sang SOA khiến kiểm tra quyền dời lên presentation service, bị nhân bản và fan-out. Dời check xuống data service, gọi **Himeji** (dựa trên Zanzibar): tuple `entity # relation @ principal`, cấu hình theo đại số tập hợp, **fan-out lúc ghi** vì workload đọc nhiều. Cache shard theo consistent hashing, invalidate bằng CDC. Từ 0 (3/2020) lên 850k entity/giây (3/2021), p99 12 ms. [[airbnb-2021-himeji-authorization]]
- **2021 · Netflix:** hơn 2.000 loại thiết bị, nhiều giao thức và token; cookie được tạo sâu trong stack. **Đẩy xác thực ra edge** (Zuul + Edge Authentication Services), token không đi qua ranh giới edge; bên trong truyền **Passport** (protobuf có HMAC, kèm mức tin cậy của lần xác thực). CPU mỗi request của API giảm 30%, p99 giảm 20%. [[netflix-2021-edge-authentication-passport]]
- **2021→2024 · Figma:** hàm `has_access?` trong monolith Ruby phình to, khoảng 20% tải DB là do kiểm tra quyền, logic phải viết hai lần (HTTP và LiveGraph). Đã xét OPA, Zanzibar, Oso nhưng quyết định tự làm **DSL policy dạng JSON** (allow/deny, deny thắng). Engine nhỏ viết lại cho TypeScript/Ruby/Go, tách hẳn logic khỏi nạp dữ liệu, nạp từng đợt và dừng sớm (nhanh hơn 2 lần), có linter tĩnh và debugger. [[figma-2024-permissions-dsl]]
- **2021 · Twitter:** sau sự cố 2020, security key (WebAuthn) thành kiểu 2FA duy nhất trên hệ nội bộ cho hơn 5.500 người trong dưới ba tháng: SSO đã hỗ trợ WebAuthn, cho phép trước bắt buộc sau, dashboard trạng thái đăng ký theo người và team, báo trước một tháng; 90% tới hạn, 100% một tháng sau. Hai khoá mỗi người; chỗ còn vướng là app desktop dùng trình duyệt nhúng. [[twitter-2021-security-keys]]
- **2022→2023 · ClickHouse:** phân quyền data warehouse nội bộ **ở tầng DB, không ở BI**: Google Groups ánh xạ sang role qua bảng quyền (DB, bảng, cột, filter dòng); mỗi lần chạy cấp lại bằng `WITH REPLACE OPTION`, xoá mọi quyền cấp tay. [[clickhouse-2023-internal-data-warehouse]]
- **2022→2024 · Fly.io:** token OAuth2 quá nhiều quyền được thay bằng **Macaroon**: user tự thu hẹp token bằng caveat; caveat bên thứ ba tách xác thực (SSO) khỏi quyền; dịch vụ xác minh cách ly vật lý. [[flyio-2024-macaroons]]
- **2023 · Uber:** **Charter** quản lý policy tập trung, phân phối xuống thư viện **authfx** thực thi tại chỗ; actor dạng SPIFFE ID, resource dạng URI (UON). Thêm **ABAC**: condition viết bằng CEL, attribute store dạng plugin lấy thuộc tính lúc chạy; 70 service dùng (2023). Kafka: một policy chung dựa trên dữ liệu sở hữu tài sản (uOwn) thay cho policy riêng cho từng topic. [[uber-2023-abac-charter]]
- **2024 · Cozystack:** Kubernetes RBAC không lọc được `list` theo label hay field, nên không thể cho user chỉ thấy HelmRelease loại Postgres. Dựng extension API server biến mỗi loại dịch vụ thành một kind riêng để phân quyền bằng RBAC chuẩn. [[kubernetes-2024-cozystack-api-server]]
- **2025 · Cloudflare:** Tenant Service nằm trên đường phân quyền của mọi API request; bug vòng lặp ở dashboard cộng với một bản deploy làm nó quá tải, khiến API trả 5xx hai đợt. **Service phân quyền là phụ thuộc cứng của mọi API.** [[cloudflare-2025-outage-dashboard-api]]
- **2026 · Canva:** session (user ID, quyền, vai trò) nằm trong cookie mã hoá nên gateway không tra kho cho mỗi request. Bài toán còn lại là **thu hồi gần như tức thời**: danh sách thu hồi 12 giờ trong bộ nhớ mỗi gateway, chia khối 30 phút trên S3, khoảng 16 byte mỗi bản ghi. [[canva-2026-session-revocations]]
- **2026 · Coinbase:** khi chuyển sang Temporal Cloud, mTLS chỉ chứng minh cert hợp lệ, chưa phân quyền service; thêm **danh sách SAN/SPIFFE ID được phép theo namespace**, không cho ghi qua UI/CLI ở production. [[coinbase-2026-temporal-cloud]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Logic quyền ở tầng trình bày (BFF, presentation service) | Nhanh lúc đầu, gần sản phẩm | Nhân bản, lệch nhau; fan-out mỗi lần check | [[soundcloud-2021-value-added-services]] [[airbnb-2021-himeji-authorization]] |
| Logic quyền theo dữ liệu (VAS, data service, tầng DB) | Một chỗ cho mỗi dữ liệu | Cần tầng mới; dễ thành điểm nghẽn nếu một tầng ôm mọi domain | [[soundcloud-2021-domain-gateway]] [[clickhouse-2023-internal-data-warehouse]] |
| Dịch vụ check tập trung kiểu Zanzibar (ReBAC) | Một nguồn sự thật, biểu diễn quan hệ và kế thừa | Phải backfill tuple, đồng bộ khi ghi, cache; là phụ thuộc cứng | [[airbnb-2021-himeji-authorization]] [[cloudflare-2025-outage-dashboard-api]] |
| Chính sách tập trung, thực thi tại chỗ (ACL/policy đẩy xuống client) | Không thêm network call trên đường nóng | Thay đổi có độ trễ lan truyền; tải làm mới định kỳ | [[linkedin-2019-authorization-quy-mo]] [[uber-2023-abac-charter]] |
| Policy + điều kiện (ABAC, DSL) | Luật theo thuộc tính, quan hệ, AND group | Cần nguồn thuộc tính lúc chạy; phải tối ưu nạp dữ liệu | [[uber-2023-abac-charter]] [[figma-2024-permissions-dsl]] |
| Tự viết engine (Figma) hay dùng sẵn (CEL ở Uber; RBAC chuẩn ở Cozystack) | Khớp đúng bài toán / ít code phải giữ | Phải duy trì nhiều bản engine / bị giới hạn bởi mô hình có sẵn | [[figma-2024-permissions-dsl]] [[uber-2023-abac-charter]] [[kubernetes-2024-cozystack-api-server]] |
| Xác thực ở edge + identity có ký truyền vào trong | Service không phải hiểu token ngoài; audit được | Edge thành điểm phức tạp; cần chiến lược chịu lỗi khi gia hạn | [[netflix-2021-edge-authentication-passport]] |
| Session tự chứa (cookie mã hoá, token thu hẹp được) | Không tra kho mỗi request | Thu hồi khó, cần danh sách thu hồi phân phối | [[canva-2026-session-revocations]] [[flyio-2024-macaroons]] |

## Quy tắc rút ra
1. **Kiểm tra quyền đi theo dữ liệu, không theo API trình bày.** Tách monolith làm vỡ "một đường vào dữ liệu"; nếu để mỗi BFF hay presentation service tự check thì logic sẽ bị nhân bản và lệch nhau. [[airbnb-2021-himeji-authorization]] [[soundcloud-2021-value-added-services]] [[clickhouse-2023-internal-data-warehouse]]
2. **Xác thực một lần ở biên, bên trong chỉ truyền identity có kiểm toàn vẹn** (Passport, SPIFFE ID), không truyền token ngoài hay chuỗi trần. [[netflix-2021-edge-authentication-passport]] [[uber-2023-abac-charter]] [[coinbase-2026-temporal-cloud]]
3. **Trên đường nóng, quyết định phải tính bằng dữ liệu đã có sẵn gần đó:** ACL trong bộ nhớ, cache hit rate cao, session tự chứa. Nguồn sự thật tập trung, điểm thực thi phân tán. [[linkedin-2019-authorization-quy-mo]] [[airbnb-2021-himeji-authorization]] [[canva-2026-session-revocations]]
4. **Service phân quyền tập trung là phụ thuộc cứng của mọi request:** cần cấp dư, rate limit, rollback tự động và chiến lược khi nó chậm (Netflix nới lỏng có kiểm soát khi gia hạn lỗi). [[cloudflare-2025-outage-dashboard-api]] [[netflix-2021-edge-authentication-passport]]
5. **Policy nên là dữ liệu, không phải code:** policy dạng dữ liệu thì phân tích tĩnh được, chạy đa nền tảng, đổi không cần deploy, debug trực quan. [[figma-2024-permissions-dsl]] [[uber-2023-abac-charter]]
6. **Trước khi đổi mô hình quyền, dịch toàn bộ luật cũ sang mô hình mới và chạy qua bộ test cũ; hoặc backfill dữ liệu quyền từ bản export.** [[figma-2024-permissions-dsl]] [[airbnb-2021-himeji-authorization]]
7. **Xoá quyền cấp tay và quyền khẩn cấp phải tự hết hạn:** cấp lại từ nguồn sự thật mỗi lần chạy, quyền tạm thời qua duyệt có thời hạn. [[clickhouse-2023-internal-data-warehouse]] [[linkedin-2019-authorization-quy-mo]]
8. **Uỷ quyền quản trị dựa trên dữ liệu sở hữu** (ai sở hữu topic, ai có role trên tài sản) thay vì để một đội nhỏ viết policy cho hàng nghìn tài sản. [[uber-2023-abac-charter]]
9. **Xác thực người dùng nội bộ: gom về SSO rồi đổi yếu tố thứ hai ở một chỗ;** WebAuthn gắn tên miền chống được phishing, OTP thì không. Rollout bắt buộc cần đo trạng thái đăng ký theo từng người. [[twitter-2021-security-keys]] Xem [[bao-mat-ha-tang-va-secret]].

## Câu hỏi mở
- **Zanzibar hay policy engine?** Airbnb chọn ReBAC tập trung kiểu Zanzibar; Figma xét Zanzibar, OPA, Oso rồi tự viết DSL policy; Uber chọn policy + CEL. Chưa có nguồn so sánh trực tiếp hai hướng trên cùng một workload, cũng chưa có nguồn kể chi phí vận hành nhiều năm sau khi chọn.
- **Độ trễ lan truyền thay đổi quyền:** LinkedIn kéo định kỳ và muốn chuyển sang đẩy, Airbnb invalidate cache bằng CDC, Canva phân phối danh sách thu hồi qua S3. Chưa nguồn nào nêu con số "thu hồi quyền có hiệu lực sau bao lâu" ở production.
- **Nhất quán giữa ghi quyền và check:** Himeji ghi tuple khi resource thay đổi và invalidate cache theo CDC, nhưng bài không nói một lần check ngay sau khi thu hồi quyền có thể đọc phải cache cũ trong bao lâu.
- **Sự cố do chính hệ phân quyền:** mới có Cloudflare 2025 (quá tải). Chưa có nguồn về lỗi logic phân quyền làm lộ dữ liệu ở production và cách phát hiện.
- Liên hệ: [[bao-mat-ha-tang-va-secret]] (secret, credential hạ tầng), [[monolith-va-microservices]] (tách service làm vỡ chỗ đặt logic quyền), [[nen-tang-noi-bo-cho-service]] (client phân quyền mặc định trong khung service), [[cache-va-invalidation]] (cache dữ liệu quyền, thu hồi session).
