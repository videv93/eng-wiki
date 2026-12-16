---
type: concept
name: Mã hoá đầu cuối và hệ thống mà server không được đọc
sources: [mozilla-2018-firefox-sync-private-by-design, whatsapp-2014-hop-tac-signal-protocol, whatsapp-2016-e2ee-hoan-tat, whatsapp-2021-de-identified-telemetry, whatsapp-2021-multi-device, whatsapp-2021-e2ee-backup, meta-2022-anonymous-credential-service, whatsapp-2022-code-verify, whatsapp-2023-device-verification, whatsapp-2023-key-transparency, whatsapp-2023-cuoc-goi-qua-relay, whatsapp-2024-interoperability-eu, whatsapp-2024-ipls-danh-ba, whatsapp-2025-private-processing, whatsapp-2026-rust-wamedia, whatsapp-2026-e2ee-backup-hsm, whatsapp-2026-canh-bao-lua-dao, meta-2024-privacy-aware-infrastructure, meta-2018-dns-over-tls, meta-2019-off-facebook-activity, meta-2019-partially-blind-signatures, meta-2022-federated-learning-differential-privacy, meta-2023-end-to-end-security-messenger, meta-2023-how-meta-is-improving-password-security, meta-2024-post-quantum-readiness-tls-pqr-meta]
---
# Mã hoá đầu cuối và hệ thống mà server không được đọc

## Bài toán
Một hệ thống bình thường giả định server thấy hết dữ liệu: server fan-out tin nhắn, lưu bản sao lưu, sync thiết bị, thu log để vận hành, chạy model, chống lạm dụng. Khi sản phẩm hứa **chính nhà vận hành cũng không đọc được** (mã hoá đầu cuối, E2EE), mỗi việc đó phải làm lại:
- fan-out, sync, sao lưu phải chạy trên dữ liệu server không giải mã được;
- người dùng cần cách tin rằng public key, mã web, model, phần cứng mà server đưa cho họ là thật, tức phải phòng cả chính server;
- vận hành vẫn cần metric, chống spam và AI, nhưng không được gắn với danh tính hay nội dung.

Trang này theo dõi cách các hệ (gần như toàn bộ là WhatsApp, cộng Firefox Sync) trả lời từng câu đó theo thời gian. Phần secret và quyền ở hạ tầng nội bộ nằm ở [[bao-mat-ha-tang-va-secret]]; danh tính và token ở [[xac-thuc-va-phan-quyen]].

## Diễn tiến theo thời gian
- **2014 · WhatsApp (theo Open Whisper Systems):** đưa giao thức TextSecure (sau là Signal Protocol) vào client Android, mã hoá **mặc định** tin 1:1; group, media và các nền tảng khác làm sau. Theo đối tác, đây là triển khai E2EE lớn nhất tới lúc đó. [[whatsapp-2014-hop-tac-signal-protocol]]
- **2014 · Mozilla:** Firefox Sync (Firefox 29) đổi từ ghép thiết bị thủ công sang dẫn xuất khoá từ mật khẩu: một bí mật sinh ra cả token xác thực (lên server) và khoá giải mã (ở lại máy). Bản ghép thủ công an toàn hơn trên giấy nhưng ít người dùng hơn. [[mozilla-2018-firefox-sync-private-by-design]]
- **2015→2026 · WhatsApp:** E2EE không chặn được file độc. Từ Stagefright (2015), thư viện media wamedia kiểm file trước khi tới thư viện hệ điều hành; năm 2026 viết lại bằng Rust (160K dòng C++ → 90K dòng Rust) và mở rộng thành bộ kiểm Kaleidoscope. [[whatsapp-2026-rust-wamedia]]
- **2016 · WhatsApp (theo Open Whisper Systems):** E2EE hoàn tất trên mọi loại liên lạc và mọi client, hơn 1 tỉ user/tháng. Ba pha migration giao thức: chạy song song có thông báo, **chặn hạ cấp** khi đã thấy liên hệ hỗ trợ E2EE, rồi cho client cũ hết hạn. Security code toàn số (12 nhóm 5 chữ số) để bản địa hoá được. [[whatsapp-2016-e2ee-hoan-tat]]
- **2018 · Facebook:** pilot DNS over TLS với Cloudflare mã hoá đoạn resolver tới authoritative name server của Facebook (DoT trước đó chỉ bảo vệ đoạn thiết bị tới resolver). [[meta-2018-dns-over-tls]]
- **2019 · Facebook:** Off-Facebook Activity dùng encrypted ID (huỷ key khi user xoá lịch sử), Measurement ID (bucketed MID cho nhiều user đã ngắt để vẫn đo lường tổng hợp) và ASID kèm hàng trăm ASID giả để Facebook Login không lộ danh sách app; UI cần mật khẩu. [[meta-2019-off-facebook-activity]]
- **2019 · Facebook:** Facebook đề xuất thay tín hiệu thiết bị (accelerometer, mức pin) bằng chữ ký blind để chống fraud mà thu ít dữ liệu nhất; browser hoặc OS sinh nonce và blinding factor, gọi endpoint ký ngoài tầm với code app, và mỗi touchpoint phải rate limit. [[meta-2019-partially-blind-signatures]]
- **2020 · WhatsApp:** bắt đầu xây DIT (de-identified telemetry): lấy token ẩn danh qua kết nối đã xác thực, gửi log qua kết nối không xác thực kèm token (VOPRF); token dùng lại tối đa 64 lần/ngày, key rotation thay cho rate limit theo user, bỏ IP ở edge. Rollout toàn cầu 2021. [[whatsapp-2021-de-identified-telemetry]]
- **2021 · WhatsApp:** multi-device. Bỏ mô hình "điện thoại là source of truth": mỗi thiết bị một identity key, **client fan-out** mã hoá N lần cho N thiết bị, server chỉ lưu trạng thái app đã mã hoá (cả metadata). Security code phủ mọi thiết bị để chống server thêm thiết bị lén. [[whatsapp-2021-multi-device]]
- **2021 · WhatsApp:** sao lưu E2EE. Khoá sao lưu do user giữ hoặc cất trong Backup Key Vault trên **HSM**, HSM giới hạn số lần thử mật khẩu; vault phân tán nhiều data center. [[whatsapp-2021-e2ee-backup]]
- **2022 · Meta:** ACS thành dịch vụ multi-tenant dùng chung cho xác thực ẩn danh (hàng trăm nghìn request/giây cho DIT). Bài học: cho dùng lại credential để chi phí không tăng 1:1 theo traffic, chống đỉnh nhân tạo từ client gửi theo lịch, SDK để đội khác khỏi tự làm mật mã. [[meta-2022-anonymous-credential-service]]
- **2022 · WhatsApp:** Code Verify. Web app được phục vụ lại mỗi lần tải nên server có thể đưa mã khác; extension so hash mã WhatsApp Web đang chạy với hash do **Cloudflare** giữ. [[whatsapp-2022-code-verify]]
- **2022 · Meta:** federated learning kèm differential privacy cho mobile: thiết bị học cục bộ, noise thêm trước khi cập nhật global model, kiến trúc gồm thiết bị, trusted execution environment và back-end; developer speed còn chậm hơn ML tập trung vài bậc. [[meta-2022-federated-learning-differential-privacy]]
- **2023 · WhatsApp:** key transparency. Thư mục public key **append-only** (AKD, Rust), audit proof công khai, để client tự kiểm key thay cho so QR theo từng cặp (group 100 người là 4.950 cặp). Hàng chục nghìn lần đổi key mỗi phút được gom batch thành epoch. [[whatsapp-2023-key-transparency]]
- **2023 · WhatsApp:** Device Verification chống malware lấy cắp authentication key: security-token làm mới mỗi lần lấy tin offline, challenge ẩn chỉ cho kết nối đáng ngờ. [[whatsapp-2023-device-verification]]
- **2023 · WhatsApp:** cuộc gọi. Tắt chuông người lạ bằng giao thức do server thực thi để máy nhận không xử lý dữ liệu lạ; server quyết bằng **privacy token** do client phát, vì WhatsApp không lưu ai gọi ai. Tuỳ chọn đi qua relay để giấu IP. [[whatsapp-2023-cuoc-goi-qua-relay]]
- **2023 · Meta:** Messenger bắt đầu bật E2EE mặc định; giải multi-device, tính năng, web và lịch sử tin nhắn bằng Labyrinth (kho lưu trữ mã hoá trên server của Meta, chỉ đọc được bằng khoá của user). [[meta-2023-end-to-end-security-messenger]]
- **2023 · Meta:** Private Data Lookup (Private Set Intersection) kiểm password với danh sách breach mà server không thấy password; client blind hash, server blind lại, so khớp ở client; pre-process, shard theo vài byte đầu của hash và cắt ngắn hash để giảm latency và bandwidth. [[meta-2023-how-meta-is-improving-password-security]]
- **2024 · WhatsApp:** DMA của EU buộc mở cho bên thứ ba. Bên thứ ba nối vào server WhatsApp bằng giao thức của WhatsApp và Signal Protocol; theo Meta, không kiểm soát được client bên kia thì không hứa E2EE như cũ được, và proxy trung gian làm mất tín hiệu chống spam, lộ metadata. [[whatsapp-2024-interoperability-eu]]
- **2024 · WhatsApp:** IPLS lưu danh bạ mã hoá, ghép hai primitive đã có: HSM vault giữ khoá, AKD chứng minh danh tính thiết bị chính; **Cloudflare ký mỗi epoch** và AKD không cập nhật được nếu thiếu chữ ký. [[whatsapp-2024-ipls-danh-ba]]
- **2024 · Meta:** purpose limitation bằng Policy Zones (information flow control): dữ liệu được gắn annotation, runtime của HHVM, Presto, Spark kiểm từng luồng source→sink theo flow rule, chạy logging mode để sửa vi phạm rồi mới enforcement; thay cho point checking và audit thủ công. [[meta-2024-privacy-aware-infrastructure]]
- **2024 · Meta:** Hybrid key exchange X25519 cộng Kyber (mặc định Kyber768, Kyber512 khi ClientHello vượt một packet) trong Fizz cho traffic nội bộ để chống store-now-decrypt-later; gặp race condition liboqs và handshake thrash khi resume, tăng khoảng 40% CPU. [[meta-2024-post-quantum-readiness-tls-pqr-meta]]
- **2025 · WhatsApp:** Private Processing cho AI trên chat: TEE (CVM, GPU confidential), RA-TLS với số đo đối chiếu ledger bên thứ ba, OHTTP qua relay ngoài và credential ẩn danh để **không nhắm được một user**, stateless, log chỉ theo allowlist. [[whatsapp-2025-private-processing]]
- **2026 · WhatsApp/Meta:** đội HSM sao lưu chạy replication theo đa số; Messenger nhận khoá đội HSM qua network trong gói **Cloudflare ký, Meta ký kèm**, và mỗi lần dựng đội mới sẽ công bố bằng chứng. [[whatsapp-2026-e2ee-backup-hsm]]
- **2026 · WhatsApp:** Scam Alert chạy model trên máy, không tự báo cáo. Đo chất lượng bằng confidential federated analytics (số đếm gộp trong TEE, differential privacy, client từ chối nếu tham số riêng tư yếu); mỗi bản model đưa lên ledger trước khi phục vụ, client tự chia nhóm A/B để server không nhắm được ai. [[whatsapp-2026-canh-bao-lua-dao]]

## Các lựa chọn và đánh đổi
| Việc cần làm | Cách khi server đọc được | Cách trong hệ E2EE (nguồn) | Cái giá |
|---|---|---|---|
| Fan-out tới nhiều thiết bị | Server nhân bản tin | Client mã hoá N lần ([[whatsapp-2021-multi-device]]) | Bandwidth và CPU client tăng theo số thiết bị |
| Sao lưu, khôi phục | Server giữ bản rõ | Khoá trong HSM giới hạn số lần thử ([[whatsapp-2021-e2ee-backup]]) | Vận hành đội HSM; dựng đội mới hiếm và phải công bố ([[whatsapp-2026-e2ee-backup-hsm]]) |
| Tin rằng key/mã là thật | Tin server | Log append-only + bên thứ ba ký ([[whatsapp-2023-key-transparency]], [[whatsapp-2022-code-verify]], [[whatsapp-2024-ipls-danh-ba]]) | Latency công bố theo epoch; phụ thuộc độ sẵn sàng của nhân chứng |
| Metric vận hành | Log gắn user | Token ẩn danh ([[whatsapp-2021-de-identified-telemetry]]), TEE + DP ([[whatsapp-2026-canh-bao-lua-dao]]) | Thêm round-trip; dùng lại token làm yếu tính không nối được |
| Quyết định dựa trên quan hệ | Server tra đồ thị liên lạc | Client phát privacy token ([[whatsapp-2023-cuoc-goi-qua-relay]]) | Giao thức phức tạp hơn |
| AI, phân loại | Chạy trên server | Trên máy ([[whatsapp-2026-canh-bao-lua-dao]]) hoặc TEE ([[whatsapp-2025-private-processing]]) | Model nhỏ; hoặc TEE, attestation, mất observability thông thường |
| Thêm client lạ | Không vấn đề | Chỉ hứa phần mình kiểm soát ([[whatsapp-2024-interoperability-eu]]) | Lời hứa yếu đi theo đầu yếu nhất |

- **Mặc định hay tuỳ chọn:** WhatsApp bật E2EE mặc định cho tin nhắn từ 2016 ([[whatsapp-2016-e2ee-hoan-tat]]), nhưng sao lưu E2EE, giấu IP, Scam Alert, Private Processing là tuỳ chọn. Mozilla cho rằng tuỳ chọn thì hiếm ai bật, và chấp nhận dẫn xuất từ mật khẩu để có mặc định ([[mozilla-2018-firefox-sync-private-by-design]]).
- **Gắn cứng hay phân phối qua network:** khoá tin cậy gắn trong app đơn giản nhưng buộc thay hạ tầng theo chu kỳ phát hành app; phân phối qua network cần chữ ký bên thứ ba ([[whatsapp-2026-e2ee-backup-hsm]]). Model Scam Alert tải qua CDN với cùng lý do ([[whatsapp-2026-canh-bao-lua-dao]]).

## Quy tắc rút ra
1. **Thiết kế đường đi của khoá trước:** khoá sinh ở đâu, nằm ở đâu, ai giữ khi user mất máy. Mọi tính năng sau (sync, sao lưu, danh bạ) đều quay về câu này. [[mozilla-2018-firefox-sync-private-by-design]] [[whatsapp-2021-e2ee-backup]] [[whatsapp-2024-ipls-danh-ba]]
2. **Migration giao thức trên client có pha chặn quay lui:** chạy song song, khoá hạ cấp theo từng cặp khi cả hai sẵn sàng, rồi cho client cũ hết hạn. [[whatsapp-2016-e2ee-hoan-tat]]
3. **Coi nhà vận hành là một mối đe doạ trong mô hình:** thứ server đưa cho client (public key, mã web, model, binary TEE, khoá HSM) phải có bằng chứng trên log append-only hoặc chữ ký bên thứ ba. [[whatsapp-2023-key-transparency]] [[whatsapp-2022-code-verify]] [[whatsapp-2025-private-processing]] [[whatsapp-2026-canh-bao-lua-dao]]
4. **Tách "hợp lệ" khỏi "là ai":** token ẩn danh lấy trước qua kênh đã xác thực, dùng sau qua kênh ẩn danh; rate limit theo khoá và theo credential. Đóng gói thành dịch vụ multi-tenant cùng SDK để không đội nào phải tự làm mật mã. [[whatsapp-2021-de-identified-telemetry]] [[meta-2022-anonymous-credential-service]]
5. **Chống nhắm một người là yêu cầu riêng:** định tuyến qua relay ngoài, client tự chọn nhóm thí nghiệm, nhóm có kích thước tối thiểu, để muốn tấn công một người thì phải tấn công cả hệ. [[whatsapp-2025-private-processing]] [[whatsapp-2026-canh-bao-lua-dao]]
6. **Mã hoá không thay được việc giảm attack surface ở client:** đổi giao thức để client khỏi xử lý dữ liệu lạ, và viết parser bằng ngôn ngữ an toàn bộ nhớ. [[whatsapp-2023-cuoc-goi-qua-relay]] [[whatsapp-2026-rust-wamedia]]
7. **Mỗi nhân chứng ngoài là một phụ thuộc cứng:** AKD dừng nếu Cloudflare không ký được; tính đến điều này trong thiết kế độ sẵn sàng. [[whatsapp-2024-ipls-danh-ba]]

## Câu hỏi mở
- Chi phí vận hành: chưa nguồn nào cho số liệu về chi phí của client fan-out khi số thiết bị tăng, của đội HSM, hay của các phiên TEE so với suy luận thông thường.
- Observability trong TEE: Private Processing chỉ cho xuất log theo allowlist ([[whatsapp-2025-private-processing]]); chưa có nguồn kể cách debug incident production trong điều kiện đó.
- Kết quả thực tế của interop DMA ([[whatsapp-2024-interoperability-eu]]): bài viết trước khi có bên thứ ba nào kết nối; chưa có nguồn sau về lưu lượng, incident, hay phương án proxy có được chọn không.
- Server WhatsApp đổi ra sao sau 2014: các nguồn hiện có gần như chỉ kể phía mật mã và client; việc chuyển từ SoftLayer/FreeBSD sang hạ tầng Facebook (Linux, container) chỉ có qua talk hội nghị, chưa có bài blog trong wiki.
- Firefox Sync và WhatsApp chọn khác nhau về việc server biết danh sách thiết bị: Mozilla chọn biết để user thu hồi thiết bị lạ ([[mozilla-2018-firefox-sync-private-by-design]]); WhatsApp cũng giữ ánh xạ account → thiết bị nhưng thêm security code phủ mọi thiết bị ([[whatsapp-2021-multi-device]]). Chưa nguồn nào so trực tiếp.
- Liên hệ: [[xac-thuc-va-phan-quyen]] (token, danh tính thiết bị), [[bao-mat-ha-tang-va-secret]] (HSM, chuỗi cung ứng build), [[realtime-va-fan-out]] (client fan-out), [[ha-tang-llm-inference]] (suy luận trong TEE), [[migration-khong-downtime]] (rollout giao thức trên client).
