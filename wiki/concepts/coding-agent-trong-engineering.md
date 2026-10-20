---
type: concept
name: Coding agent trong engineering (migrate, viết lại, chạy song song, quyền hạn)
sources: [cloudflare-2026-vinext-nextjs-bang-ai, anthropic-2026-claude-code-auto-mode, spotify-2026-honk-migrate-dataset, coinbase-2026-mux-concurrency, allegro-2026-agent-migrate-koin-hilt, doordash-2026-don-feature-flag-bang-agent, shopify-2026-helix-native-migration, anthropic-2026-nhieu-ha-tang-trong-eval-agent, meta-2026-kernelevolve, meta-2026-agent-capacity-efficiency, spotify-2026-coding-khong-con-la-rang-buoc, salesforce-2026-multi-agent-build-test, openai-2026-symphony]
---
# Coding agent trong engineering

## Bài toán
Từ 2026 các công ty bắt đầu giao cho coding agent những việc trước đây là dự án nhiều tuần: migrate hàng trăm module hay dataset, dọn feature flag, viết lại cả framework hay app. Agent viết nhanh, nhưng ba thứ không tự có: **kết quả đúng** (agent tự tin làm sai, hoặc làm đúng mà bỏ sót), **thông lượng** (người vẫn làm tuần tự quanh agent), và **phạm vi an toàn** (agent "quá hăng hái" làm vượt điều người dùng cho phép). Bài toán là dựng quanh agent đủ cấu trúc để kết quả hội tụ được và kiểm được.

Trang này giữ phần **agent làm việc engineering trên code và hạ tầng nội bộ**. Thay đổi trên nhiều repo nói chung (BOM, OpenRewrite, automerge) ở [[quan-ly-fleet-va-migrate-code]]; hạ tầng phục vụ LLM ở [[ha-tang-llm-inference]]; agent như loại client mới của hệ phân quyền ở [[xac-thuc-va-phan-quyen]]; tải Git do đội agent sinh ra ở [[github-2026-git-cho-agent]].

## Diễn tiến theo thời gian
- **2025 · Spotify (bài 4/2026):** khai tử dataset bằng agent: lineage trong Backstage tìm consumer, Fleetshift điều phối, agent sửa code theo bảng ánh xạ trường cũ → mới viết sẵn (hướng dẫn viết cho người là không đủ), chỗ cần phán đoán thì để comment; 240 PR; repo không có unit test thì agent không tự kiểm được. [[spotify-2026-honk-migrate-dataset]]
- **2025→2026 · Allegro (bài 7/2026):** migrate Koin → Hilt trên hơn 460 module bằng một skill gồm ví dụ trước/sau cho từng cấu trúc DSL, kết thúc bằng build toàn project; đo bằng thí nghiệm chéo giữa developer: thời gian chủ động giảm khoảng 76%, tổng giảm khoảng 53%. [[allegro-2026-agent-migrate-koin-hilt]]
- **2026 · Cloudflare, 2/2026:** một người điều khiển AI viết lại bề mặt API của Next.js trên Vite trong chưa tới một tuần (hơn 800 phiên, khoảng 1.100 USD token); test suite của Next.js chuyển sang làm đặc tả (hơn 1.700 test Vitest, 380 E2E), agent review và agent khác sửa; người giữ quyết định kiến trúc và nhận ra khi AI đi vào ngõ cụt. [[cloudflare-2026-vinext-nextjs-bang-ai]]
- **2026 · Anthropic (nhà cung cấp), 3/2026:** auto mode cho Claude Code: thay người duyệt từng lệnh (người dùng chấp nhận 93% lời hỏi) bằng classifier hai giai đoạn chỉ thấy tin nhắn người dùng và lệnh gọi công cụ; bỏ rule cho phép chạy code tuỳ ý khi vào chế độ này; chặn nhầm 0,4% trên traffic thật, bỏ lọt 17% trên 52 hành động "quá hăng hái" thật. [[anthropic-2026-claude-code-auto-mode]]
- **2026 · Coinbase, 4/2026:** Mux: mỗi agent một git worktree, branch, terminal để một engineer chạy nhiều agent song song; lan tự phát tới hơn 600 người dùng, 5.068 PR merge trong một tháng; người dùng merge 3,5 lần số PR (Coinbase tự lưu ý chệch chọn mẫu). [[coinbase-2026-mux-concurrency]]
- **2026 · DoorDash:** dọn feature flag: pha 1 đọc **trạng thái rollout thật** qua MCP, một chốt người xác nhận giá trị đích, pha 2 mỗi flag một agent trong worktree riêng, chỉ mở PR khi build, test, coverage ≥95% dòng đổi và lint qua; 45/50 flag ra PR dùng được, không PR nào gây hồi quy, chỗ hỏng là bỏ sót. [[doordash-2026-don-feature-flag-bang-agent]]
- **2026 · Shopify, 9/2026:** Helix viết lại app hơn 300 màn hình từ React Native sang native: checkpoint nhỏ (code cũ là đặc tả), bốn cổng không được tự miễn (test hành vi qua CLI, so ảnh bằng một model khác làm reviewer thiết kế, hai reviewer đối kháng theo tài liệu kiến trúc, engineer duyệt), phản hồi được ghi nhớ nên tự chủ tăng dần. [[shopify-2026-helix-native-migration]]
- **2026 · Anthropic (nhà cung cấp), 2/2026:** eval coding kiểu agent đo cả hạ tầng: request = limit trên Kubernetes làm 5,8% task chết vì OOM; trần 3x đưa lỗi hạ tầng xuống 2,1% mà điểm không đổi đáng kể, không giới hạn thì điểm tăng 6 điểm vì agent dùng được chiến lược nặng tài nguyên; chênh dưới 3 điểm trên bảng xếp hạng nên nghi ngờ khi chưa khớp cấu hình. [[anthropic-2026-nhieu-ha-tang-trong-eval-agent]]
- **2026 · Meta, 4/2026:** KernelEvolve: viết kernel cho GPU NVIDIA/AMD, chip MTIA như bài toán tìm kiếm (tree search hàng nghìn ứng viên), mỗi ứng viên qua harness kiểm đúng bitwise, đo trên shape production và chẩn đoán lý do chậm; kho tri thức theo chip (cả chip không model nào từng thấy); inference model quảng cáo tăng hơn 60%. [[meta-2026-kernelevolve]]
- **2026 · Meta, 4/2026:** Capacity Efficiency: một nền tảng MCP tools (profiling, lịch sử cấu hình, tìm code) + skills mã hoá kinh nghiệm cho cả tìm cơ hội tối ưu lẫn xử lý hồi quy; AI Regression Solver tạo PR sửa tiến gửi tác giả PR gây hồi quy thay vì revert; chẩn đoán từ khoảng 10 giờ xuống khoảng 30 phút. [[meta-2026-agent-capacity-efficiency]]
- **2026 · Spotify, 6/2026:** sau hơn 2,5 triệu PR bảo trì tự động của Fleet Management, Honk (Claude qua Agent SDK, mỗi phiên một pod) làm phần sửa code khó; theo Spotify, agent làm kém đi đo được ở codebase phân mảnh, nên chuẩn hoá stack, golden state và lint là hạ tầng cho agent; PR tăng 76% và review thành nút thắt mới. [[spotify-2026-coding-khong-con-la-rang-buoc]]
- **2026 · Salesforce, 9/2026:** Agent Designer dựng đội agent: orchestrator không được viết file agent, chờ người duyệt thiết kế, ngân sách tính theo topology, verifier trả PASS/WARN/FAIL và được kiểm chéo, tự sửa tối đa 2 lần và 3 USD rồi chuyển người; dựng một đội từ 2–4 giờ xuống 15–30 phút. [[salesforce-2026-multi-agent-build-test]]
- **2026 · OpenAI:** Symphony biến board Linear thành control plane cho Codex: mỗi issue mở luôn có một agent chạy trong workspace riêng, agent sập thì khởi động lại; agent viết kế hoạch, sinh cây task có phụ thuộc, chỉ làm task không bị chặn, tự tạo issue cho việc ngoài phạm vi; Symphony theo PR qua CI (rebase, chạy lại check flaky). Nút thắt trước đó là sự chú ý của người (quá 3–5 phiên tương tác là năng suất tụt). Theo OpenAI: PR được merge ở vài team +500% trong ba tuần; giao theo ticket thì mất khả năng chỉnh giữa chừng, nên sửa bằng guardrail và skill chứ không sửa tay kết quả. [[openai-2026-symphony]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Đặc tả bằng test suite hay bản cũ đang chạy | Kiểm được máy móc, không phải viết đặc tả | Chỉ có khi đã có test hoặc bản tham chiếu; repo thiếu test thì phải test tay | [[cloudflare-2026-vinext-nextjs-bang-ai]] [[shopify-2026-helix-native-migration]] [[spotify-2026-honk-migrate-dataset]] |
| Ví dụ trước/sau, bảng ánh xạ tường minh | Kết quả dự đoán được với bất kỳ model nào | Phải viết trước; phần cần phán đoán vẫn để người | [[allegro-2026-agent-migrate-koin-hilt]] [[spotify-2026-honk-migrate-dataset]] |
| Đọc trạng thái thật qua MCP | Giá trị đúng nằm ngoài repo (rollout đang chạy) | Thêm tích hợp và quyền cho agent | [[doordash-2026-don-feature-flag-bang-agent]] |
| Cổng tất định (build, test, coverage, lint) | Không PR hỏng nào lọt; agent tự sửa tới khi qua | Không bắt được bỏ sót ngoài phạm vi test | [[doordash-2026-don-feature-flag-bang-agent]] |
| Cổng bằng model khác (so ảnh, review đối kháng) | Bắt được thứ khó đặc tả (UI, kiến trúc) | Tốn token, cần tài liệu chuẩn để đối chiếu | [[shopify-2026-helix-native-migration]] |
| Lát nhỏ + người duyệt sớm | Phản hồi sớm, diff nhỏ dễ review | Chậm hơn chạy một phát | [[shopify-2026-helix-native-migration]] |
| Worktree riêng mỗi agent | Chạy song song không sửa chồng | Tốn đĩa/bộ nhớ, công cụ build phải không chia sẻ trạng thái | [[coinbase-2026-mux-concurrency]] [[doordash-2026-don-feature-flag-bang-agent]] |
| Tìm kiếm nhiều ứng viên + harness đánh giá tự động | Vượt được chuyên gia khi có thước đo khách quan (đúng bitwise, hiệu năng đo được) | Chỉ dùng được khi bài toán có bộ đánh giá giàu; tốn hạ tầng chạy song song | [[meta-2026-kernelevolve]] |
| Tách MCP tools (truy cập dữ liệu) khỏi skills (kinh nghiệm) | Một nền tảng cho nhiều loại việc, việc mới chỉ cần skill | Skill phải được chuyên gia viết và giữ đúng | [[meta-2026-agent-capacity-efficiency]] |
| Trần lượt/chi phí cho vòng tự sửa | Dừng trước khi chẩn đoán sai làm hệ tệ thêm | Bỏ dở một phần việc, cần người nhận lại | [[salesforce-2026-multi-agent-build-test]] |
| Classifier thay người duyệt | Bỏ mỏi duyệt, agent chạy dài | Bỏ lọt một phần hành động vượt phạm vi; không thay review trên hạ tầng rủi ro cao | [[anthropic-2026-claude-code-auto-mode]] |

## Quy tắc rút ra
1. **Đặc tả phải kiểm được bằng máy:** test suite có sẵn, bản cũ đang chạy, hay ví dụ trước/sau; tài liệu viết cho người không đủ. [[cloudflare-2026-vinext-nextjs-bang-ai]] [[spotify-2026-honk-migrate-dataset]] [[allegro-2026-agent-migrate-koin-hilt]]
2. **Review là cổng, không là lời khuyên:** điều kiện qua cụ thể, agent không được tự miễn, thất bại thì tự sửa và chạy lại. [[shopify-2026-helix-native-migration]] [[doordash-2026-don-feature-flag-bang-agent]]
3. **Nguồn sự thật ngoài code phải được đọc, không đoán:** trạng thái rollout, consumer thật của dataset. [[doordash-2026-don-feature-flag-bang-agent]] [[spotify-2026-honk-migrate-dataset]]
4. **Giới hạn tin cậy thường là độ đầy đủ chứ không là độ đúng:** agent qua cổng hiếm khi làm sai, nhưng bỏ sót chuỗi gọi dài; thiết kế review cho chỗ đó. [[doordash-2026-don-feature-flag-bang-agent]]
5. **Cô lập trạng thái làm việc của mỗi agent** (worktree, build không chia sẻ daemon) là điều kiện để chạy song song. [[coinbase-2026-mux-concurrency]] [[doordash-2026-don-feature-flag-bang-agent]]
6. **Mặc định mọi hành động agent tự chọn là chưa được phép;** kiểm "người dùng có cho phép đúng hành động này không", không chỉ "có liên quan tới mục tiêu không". [[anthropic-2026-claude-code-auto-mode]]
7. **Codebase nhất quán là hạ tầng cho agent:** chuẩn hoá stack, golden state, lint cho phản hồi tức thì phục vụ người lẫn agent; theo Spotify, agent kém đi đo được ở codebase phân mảnh. [[spotify-2026-coding-khong-con-la-rang-buoc]]
8. **Mọi vòng tự động cần trần và đường chuyển cho người:** trần lượt, trần tiền, số lần sửa; bên điều phối không tự làm, bên làm không tự duyệt. [[salesforce-2026-multi-agent-build-test]]
9. **Đo agent là đo cả hạ tầng chạy nó:** tài nguyên container, giới hạn thời gian, giờ chạy đều đổi kết quả; ghi cấu hình như biến thí nghiệm. [[anthropic-2026-nhieu-ha-tang-trong-eval-agent]]
10. **Đo bằng thiết kế chống chệch:** so chéo trên cùng người (Allegro) đáng tin hơn so người dùng tự nguyện với phần còn lại (Coinbase). [[allegro-2026-agent-migrate-koin-hilt]] [[coinbase-2026-mux-concurrency]]
11. **Khi agent đã nhanh, nút thắt là sự chú ý của người:** điều phối theo đầu việc (issue) thay vì theo phiên, với vòng điều khiển "mỗi việc mở luôn có một agent đang chạy"; kết quả lệch thì sửa harness (guardrail, skill, tài liệu) chứ không sửa tay. [[openai-2026-symphony]]

## Câu hỏi mở
- Mọi nguồn đều từ 2026 và đều do chính công ty kể về công cụ của mình; chưa có bài về bảo trì code do agent viết sau một năm, hay sự cố production do thay đổi của agent.
- Chi phí: Cloudflare (khoảng 1.100 USD cho cả dự án), DoorDash (khoảng 4,79 USD mỗi flag), Salesforce (trần 3 USD cho vòng tự sửa) có số; Meta 2026 chỉ nêu lợi ích (hàng trăm MW, chẩn đoán 10 giờ → 30 phút) mà không nêu chi phí chạy agent.
- Review thành nút thắt: Spotify 2026 báo PR tăng 76% ([[spotify-2026-coding-khong-con-la-rang-buoc]]) nhưng chưa nguồn nào đo thời gian chờ review hay chất lượng review khi lượng PR tăng.
- Tỉ lệ PR của agent được chấp nhận và hồi quy do chính bản sửa của agent: Meta 2026 (sửa tiến hồi quy hiệu năng) không nêu.
- Khi nào bỏ người duyệt: Helix cho bỏ sau khi phản hồi tích luỹ, DoorDash dự định tự duyệt flag rủi ro thấp theo điểm tin cậy, Anthropic nói classifier không thay người trên hạ tầng rủi ro cao; chưa nguồn nào đo hệ quả.
- Tải lên hạ tầng chung (Git, CI) khi mỗi engineer chạy nhiều agent: GitHub 2026 nêu là lý do kiến trúc lại ([[github-2026-git-cho-agent]]) nhưng chưa có số từ phía công ty dùng.
- Liên hệ: [[quan-ly-fleet-va-migrate-code]], [[ci-va-build-quy-mo-lon]], [[kien-truc-frontend]], [[xac-thuc-va-phan-quyen]], [[migration-khong-downtime]].
