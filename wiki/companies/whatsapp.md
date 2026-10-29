---
type: "company"
name: "WhatsApp"
years: "2012–2026"
sources: 21
---
# WhatsApp

## Mạch tiến hoá
WhatsApp là ca hiếm: blog kỹ thuật gần như chỉ kể hai giai đoạn, và hai giai đoạn ấy giải hai bài khác hẳn nhau. **Giai đoạn Erlang (2011–2014)** là câu chuyện tối ưu một hệ nhỏ người: năm 2012, một server FreeBSD + Erlang giữ 2,28 triệu kết nối TCP mà vẫn dư CPU [[whatsapp-2012-2-trieu-ket-noi]]. Bản tóm tắt của HighScalability đầu 2014 (nguồn thứ cấp) kể phần nền: server bắt đầu từ ejabberd rồi viết lại phần lớn, đổi XMPP sang giao thức riêng; tin nhắn chỉ xếp hàng trên server tới khi client lấy; đi từ 200K lên 2,8 triệu kết nối mỗi máy bằng cách gỡ tranh chấp lock trong BEAM và FreeBSD; đầu 2014 có 450 triệu user, 50 tỉ tin/ngày, 32 kỹ sư [[whatsapp-2014-kien-truc-erlang]]. Talk của Rick Reed tháng 3/2014 (cũng qua HighScalability) cho bức ảnh backend sau khi traffic tăng 10 lần: khoảng 550 server thuê bare metal ở SoftLayer, 147 triệu kết nối đồng thời, khoảng 10 người làm Erlang kiêm ops. Họ chủ động **hạ** xuống 1 triệu kết nối/máy để có chỗ hấp thụ đỉnh, cô lập theo node đích để chỗ chậm không lan, cho Mnesia chạy không transaction bằng cách dồn mọi truy cập một record về một process, thêm write-back cache cho kho tin offline. Incident 210 phút ngày 22/2/2014 đến từ một router bỏ VLAN khiến pg2 nhắn tin bậc n³ [[whatsapp-2014-rick-reed-11000-core]]. Nguyên tắc nối hai giai đoạn: server không giữ tin lâu dài.

**Giai đoạn mã hoá đầu cuối (từ 2014)** biến nguyên tắc đó thành lời hứa: server không được đọc. Theo Open Whisper Systems, cuối 2014 Signal Protocol vào client Android cho tin 1:1 [[whatsapp-2014-hop-tac-signal-protocol]], và tới 4/2016 phủ mọi loại liên lạc trên mọi client cho hơn 1 tỉ user, với chặn hạ cấp và security code toàn số [[whatsapp-2016-e2ee-hoan-tat]]. Từ đó gần như mọi bài trên engineering.fb.com là cách làm lại một việc "bình thường" khi server mù: thu metric vận hành bằng token ẩn danh (DIT, 2021) [[whatsapp-2021-de-identified-telemetry]] trên một dịch vụ multi-tenant chung của Meta [[meta-2022-anonymous-credential-service]]; bỏ mô hình "điện thoại là source of truth" để có multi-device, fan-out dời về client [[whatsapp-2021-multi-device]]; sao lưu bằng khoá trong HSM [[whatsapp-2021-e2ee-backup]], năm 2026 thành đội HSM replication theo đa số [[whatsapp-2026-e2ee-backup-hsm]]. Lớp kế tiếp là chống chính nhà vận hành: Code Verify cho web [[whatsapp-2022-code-verify]], key transparency với thư mục append-only gom batch theo epoch [[whatsapp-2023-key-transparency]], rồi IPLS ghép HSM với thư mục đó để lưu danh bạ [[whatsapp-2024-ipls-danh-ba]]. Tấn công dời về thiết bị, nên có Device Verification chống malware [[whatsapp-2023-device-verification]], giao thức tắt chuông do server thực thi chống zero-click [[whatsapp-2023-cuoc-goi-qua-relay]], và thư viện media viết lại bằng Rust (160K dòng C++ → 90K dòng Rust) [[whatsapp-2026-rust-wamedia]].

**Giai đoạn điều chỉnh (từ 2024)** đến từ bên ngoài: luật DMA buộc mở cho bên thứ ba, và theo Meta lời hứa E2EE không giữ nguyên được khi không kiểm soát client bên kia [[whatsapp-2024-interoperability-eu]]; AI buộc đưa tính toán phía server vào TEE với attestation và định tuyến ẩn danh [[whatsapp-2025-private-processing]], còn phân loại lừa đảo chạy trên máy và chỉ đo bằng số đếm gộp có differential privacy [[whatsapp-2026-canh-bao-lua-dao]]. Phía cuộc gọi, codec MLow (2024) tối ưu cho máy cũ và network kém, nơi có hàng chục triệu cuộc gọi WhatsApp mỗi ngày [[whatsapp-2024-mlow-codec]]. Về tải, World Cup 2026 lập kỷ lục hơn 30 triệu tin/giây; Meta không dời tải liên vùng (mọi vùng đỉnh cùng lúc) và không đóng băng deploy [[meta-2026-world-cup-ky-luc-traffic]]. **Khoảng trống:** chưa có bài blog nào kể server WhatsApp đổi ra sao sau khi về Facebook (SoftLayer/FreeBSD → hạ tầng Facebook, Linux, container); phần đó mới chỉ có trong các talk hội nghị.

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2011 | 2. Tăng trưởng | 1 triệu kết nối TCP trên một máy (được nhắc lại trong bài 2012). | [[whatsapp-2012-2-trieu-ket-noi]] |
| 2011 | 2. Tăng trưởng | (Qua HighScalability) 200K → 2,8 triệu kết nối/máy: gỡ tranh chấp lock trong BEAM, vá FreeBSD, đo mỗi giây, test bằng traffic thật (bài 2014). | [[whatsapp-2014-kien-truc-erlang]] |
| 2012 | 2. Tăng trưởng | 2,28 triệu kết nối/máy (FreeBSD 8.2, Erlang R14B03, 24 luồng, ~96GB RAM). | [[whatsapp-2012-2-trieu-ket-noi]] |
| 2014 | 3. Quy mô lớn | (Qua HighScalability) 450 triệu user, 50 tỉ tin/ngày, 32 kỹ sư, hơn 8.000 core; ejabberd → giao thức riêng, không lưu lịch sử chat. | [[whatsapp-2014-kien-truc-erlang]] |
| 2014 | 3. Quy mô lớn | (Qua HighScalability, talk Rick Reed 3/2014) 465 triệu user, ~550 server SoftLayer, 147 triệu kết nối đồng thời; hạ xuống 1 triệu kết nối/máy, cô lập theo node đích, Mnesia không transaction (một process mỗi record), write-back cache kho offline; incident 210 phút ngày 22/2 do pg2 nhắn bậc n³. | [[whatsapp-2014-rick-reed-11000-core]] |
| 2014 | 3. Quy mô lớn | (Theo Open Whisper Systems) Signal Protocol vào client Android, mã hoá mặc định tin 1:1; group, media, nền tảng khác làm sau. | [[whatsapp-2014-hop-tac-signal-protocol]] |
| 2015 | 3. Quy mô lớn | Stagefright: thư viện media wamedia (C++) được sửa để chặn file MP4 không chuẩn trước khi tới thư viện Android (kể lại trong bài 2026). | [[whatsapp-2026-rust-wamedia]] |
| 2016 | 3. Quy mô lớn | (Theo Open Whisper Systems) E2EE hoàn tất trên mọi loại liên lạc và mọi client, hơn 1 tỉ user; chặn hạ cấp, security code 12 nhóm 5 chữ số. | [[whatsapp-2016-e2ee-hoan-tat]] |
| 2020→2021 | 3. Quy mô lớn | DIT: metric vận hành không gắn danh tính bằng token VOPRF lấy trước, log qua kết nối không xác thực; dùng lại token 64 lần/ngày; rollout toàn cầu 2021 (100 tỉ tin, 1 tỉ cuộc gọi/ngày). | [[whatsapp-2021-de-identified-telemetry]] |
| 2021 | 4. Điều chỉnh | Multi-device: mỗi thiết bị một identity key, client fan-out mã hoá N lần, trạng thái app sync dạng mã hoá; bỏ mô hình điện thoại là source of truth. | [[whatsapp-2021-multi-device]] |
| 2021 | 3. Quy mô lớn | Sao lưu E2EE: khoá trong Backup Key Vault trên HSM giới hạn số lần thử mật khẩu, phân tán nhiều data center; hơn 2 tỉ user. | [[whatsapp-2021-e2ee-backup]] |
| 2022 | 3. Quy mô lớn | (Bài của Meta) ACS: dịch vụ xác thực ẩn danh multi-tenant, hàng trăm nghìn request/giây cho DIT; giới hạn dùng lại credential, dithering, rate limiter toàn cục, SDK tự phục vụ. | [[meta-2022-anonymous-credential-service]] |
| 2022 | 3. Quy mô lớn | Code Verify: extension so hash mã WhatsApp Web với hash do Cloudflare giữ. | [[whatsapp-2022-code-verify]] |
| 2023 | 3. Quy mô lớn | Key transparency: thư mục public key append-only (AKD, Rust), hàng chục nghìn lần đổi key/phút gom thành epoch, audit proof công khai. | [[whatsapp-2023-key-transparency]] |
| 2023 | 3. Quy mô lớn | Device Verification chống malware lấy authentication key: security-token làm mới khi lấy tin offline, challenge ẩn. | [[whatsapp-2023-device-verification]] |
| 2023 | 3. Quy mô lớn | Cuộc gọi: tắt chuông người lạ bằng giao thức server thực thi + privacy token; tuỳ chọn relay giấu IP. | [[whatsapp-2023-cuoc-goi-qua-relay]] |
| 2024 | 4. Điều chỉnh | Interop theo DMA: bên thứ ba nối vào server WhatsApp bằng giao thức của WhatsApp + Signal Protocol, xác thực OpenID/JWT trong Noise handshake. | [[whatsapp-2024-interoperability-eu]] |
| 2024 | 3. Quy mô lớn | (Bài của Meta) Codec MLow: gấp đôi chất lượng Opus ở 6 kbps, ít tính toán hơn 10%; đang rollout cho WhatsApp. | [[whatsapp-2024-mlow-codec]] |
| 2024 | 3. Quy mô lớn | IPLS lưu danh bạ mã hoá: khoá trong HSM, danh tính kiểm qua AKD, Cloudflare ký mỗi epoch. | [[whatsapp-2024-ipls-danh-ba]] |
| 2025 | 4. Điều chỉnh | Private Processing: AI trên chat trong TEE, RA-TLS đối chiếu ledger, OHTTP + credential ẩn danh, stateless. | [[whatsapp-2025-private-processing]] |
| 2026 | 4. Điều chỉnh | wamedia viết lại song song bằng Rust (160K dòng C++ → 90K dòng Rust), differential fuzzing; bộ kiểm Kaleidoscope. | [[whatsapp-2026-rust-wamedia]] |
| 2026 | 3. Quy mô lớn | Đội HSM sao lưu replication theo đa số; khoá đội HSM cho Messenger phân phối qua network, Cloudflare ký. | [[whatsapp-2026-e2ee-backup-hsm]] |
| 2026 | 3. Quy mô lớn | (Bài của Meta) World Cup: hơn 30 triệu tin/giây, 8,4 tỉ tin trong 5 phút; không dời tải liên vùng, không đóng băng deploy. | [[meta-2026-world-cup-ky-luc-traffic]] |
| 2026 | 4. Điều chỉnh | Scam Alert: model trên máy, model đưa lên ledger trước khi phục vụ, đo bằng confidential federated analytics, client tự chia nhóm A/B. | [[whatsapp-2026-canh-bao-lua-dao]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[failover-va-replica]]
- [[ha-tang-llm-inference]]
- [[hot-partition-va-thundering-herd]]
- [[kiem-thu-do-tin-cay]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[realtime-va-fan-out]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
- [[thu-nghiem-ab-va-experimentation]]
- [[xac-thuc-va-phan-quyen]]
