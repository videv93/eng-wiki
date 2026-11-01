---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-07-14 (trong URL); Owl đã chạy production khoảng hai năm. Bài kèm paper OSDI '22, lấy cho dòng thời gian của Meta (đợt 61)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2022/07/14/data-infrastructure/owl-distributing-content-at-meta-scale/"
tags: "Owl, Content distribution, Hot content, Peer-to-peer, Tracker, Control plane, Data plane, BitTorrent, Mechanism-policy split"
concepts: ["cache-va-invalidation", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Owl: Distributing content at Meta scale (2022)

**[[meta]] · 2022 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2022/07/14/data-infrastructure/owl-distributing-content-at-meta-scale/)

> Số liệu là "theo Meta", năm 2022.

## Bối cảnh
- Cần phân phối "hot content" (executable, artifact code, AI model, search index) từ vài MB tới vài TB, tới từ vài client cho tới hàng triệu process, có lúc đọc cùng vài giây có lúc rải nhiều giờ. Yêu cầu: nhanh (tới giới hạn bandwidth network hoặc đĩa của host), tiết kiệm (ít server, ưu tiên locality, ví dụ trong rack hơn là cross-region, ít tài nguyên client) và tin cậy theo SLA, dễ vận hành.
- Trước Owl có ít nhất ba hệ riêng cho executable, model, index, không hệ nào đạt hết:
  - **cache phân cấp tập trung:** cần nhiều host riêng, phải đặt quota chặt nên client đọc hot content theo đợt bị throttle;
  - **phi tập trung** (BitTorrent biết vị trí, cây P2P cố định theo consistent hashing): scale tốt nhưng mỗi peer quyết theo thông tin local nên tail latency và số bản sao không tối ưu, và gần như không thể nhìn được sức khoẻ toàn hệ.

## Thay đổi chính
- **Data plane phi tập trung, control plane tập trung:** peer là thư viện link vào binary, chỉ làm cơ chế: tải chunk từ nguồn được chỉ định, cache/evict, phục vụ peer khác. Tracker (3–4 mỗi region, multi-tenant; nhóm riêng cho phân phối binary để cô lập hiệu năng) biết chunk nào ở peer nào, peer đang tải từ đâu, vị trí peer, và quyết định nguồn, cache, retry.
- Cây phân phối tạm thời theo từng chunk: mỗi cạnh chỉ tồn tại khi chunk đang được chuyển.
- **Tuỳ biến là ưu tiên thiết kế:** policy cache và fetch là module cấu hình được, mỗi loại client một bucket; dùng emulation theo trace để chọn policy cho từng workload, không làm xấu metric chính của client nào khi gộp.
- Đổi config tracker trong vài giây, rollout policy mới không cần cập nhật peer.

## Vì sao
- Tập trung hoàn toàn thì scale kém, phi tập trung hoàn toàn thì kém hiệu quả và khó vận hành. Theo Meta: hơn 700 PB/ngày (có lúc tới 800 PB), hơn 10 triệu client, traffic tăng gần 200 lần trong 2021, tốc độ tải và cache hit gấp 2–3 lần BitTorrent và các hệ cũ.

## Bài học cho SWE
- Tách mechanism (ở client, đơn giản) khỏi policy (ở control plane), để đổi hành vi mà không deploy lại client.
- Gộp nhiều hệ cũ thì đưa tuỳ biến theo loại client vào thiết kế từ đầu.

## Liên quan
- [[cache-va-invalidation]] · [[nen-tang-noi-bo-cho-service]]
- [[meta-2022-delta]] · [[meta-2021-kangaroo]]
