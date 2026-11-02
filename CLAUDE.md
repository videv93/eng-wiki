# Engineering Blog Wiki — schema

Wiki tri thức về cách hệ thống của các công ty tiến hoá từ đơn giản đến phức tạp, xây từ engineering blog.
LLM viết và bảo trì toàn bộ `wiki/`. Người chỉ thêm nguồn vào `raw/` và đặt câu hỏi.

**Bắt đầu session mới: đọc `HANDOFF.md`** (hiện trạng, cách chạy tools, quy ước bổ sung, việc tiếp theo).

## Cấu trúc thư mục

```
raw/                 # nguồn gốc, KHÔNG BAO GIỜ sửa. Mỗi bài 1 file <slug>.md
wiki/
  index.md           # mục lục — đọc file này ĐẦU TIÊN khi query
  log.md             # nhật ký append-only: ingest / query / lint
  overview.md        # lộ trình tổng: từ đơn giản → phức tạp
  sources/<slug>.md  # 1 trang / 1 bài nguồn
  companies/<co>.md  # timeline kiến trúc của 1 công ty
  concepts/<c>.md    # 1 pattern / bài toán, xuyên nhiều công ty, theo thời gian
  deep-dives/<slug>.md  # bài tổng hợp trả phí (mỗi thứ Tư), xuyên nhiều nguồn
tools/               # script crawl, build
```

## Quy ước

- Slug: `<cong-ty>-<nam>-<mo-ta-ngan>`, chữ thường, không dấu, gạch nối.
- Link nội bộ dùng wikilink Obsidian: `[[slug]]`. Mọi wikilink phải trỏ tới file có thật.
- Ngôn ngữ: tiếng Việt; **giữ nguyên thuật ngữ kỹ thuật tiếng Anh**, không dịch (quy tắc đầy đủ ở mục "Thuật ngữ kỹ thuật" bên dưới).
- Mỗi trang có frontmatter YAML. Trục thời gian là xương sống: luôn ghi `year`.
- Mỗi nhận định trong trang concept/company phải dẫn về ít nhất một `[[source]]`.
- Ý kiến riêng của một công ty (ví dụ lý do bỏ Postgres của Uber) ghi rõ "theo X", không trình bày như sự thật chung.
- Số liệu (QPS, số node, số user) ghi kèm năm.

## Thuật ngữ kỹ thuật: giữ tiếng Anh, không dịch

**Nguyên tắc.** Văn xuôi là tiếng Việt, nhưng thuật ngữ kỹ thuật giữ nguyên dạng tiếng Anh chuẩn, viết chữ thường (trừ đầu câu). Kỹ sư Việt gọi "loose coupling", không gọi "liên kết lỏng"; gọi "queue", không gọi "hàng đợi". Không dịch, không phiên âm, không "Việt hoá" bằng cách ghép từ.

**Vì sao.**
1. Người đọc là kỹ sư, họ tìm và gõ bằng từ tiếng Anh (Google, tài liệu, Stack Overflow, log, code). Bản dịch làm họ không khớp được trang wiki với thứ họ đang tra.
2. Bản dịch tự chế không thống nhất ("liên kết lỏng", "kết nối lỏng", "ghép nối lỏng" cùng chỉ một thứ) và làm người đọc phải đoán nghĩa.
3. Bài gốc, code và công cụ đều dùng từ tiếng Anh; giữ nguyên thì đối chiếu với nguồn dễ hơn và ít sai nghĩa hơn.
4. Dịch từng từ hay làm lệch nghĩa ("độ trễ" có khi là delay, có khi là latency; "hàng đợi" có khi là hàng người chờ).

**Giữ tiếng Anh.** Mọi thuật ngữ trong `tools/glossary.yml` có `status: keep_english` (hơn 300 mục): các khái niệm kiến trúc và phân tán (queue, latency, throughput, bandwidth, cache, load balancer, loose coupling, tight coupling, sharding, replication, consistency model, idempotent, backpressure, rate limiting, circuit breaker, microservices, failover, retry, timeout, deadlock, race condition, consensus, leader election...), pattern vận hành (canary, rollback, feature flag, postmortem, on-call, runbook), bảo mật (least privilege, key rotation, prompt injection, sandbox), hạ tầng, ML/agent và frontend. Cùng quy tắc cho tên sản phẩm, giao thức, viết tắt (Kafka, gRPC, p99, SLO, CDC) và tên pattern (saga, outbox, two-phase commit). Khi gặp thuật ngữ chưa có trong glossary, mặc định giữ tiếng Anh và thêm vào glossary.

**Chia động từ/ngữ pháp quanh từ tiếng Anh.** Thuật ngữ đứng như một danh từ hoặc động từ tiếng Việt, không biến dạng, không thêm "-s/-ing" thừa. Dùng từ chỉ loại, tính từ và giới từ tiếng Việt xung quanh: "latency cao", "giảm latency", "xếp vào queue", "một queue riêng", "retry 3 lần", "bị timeout", "cache bị miss", "shard theo user_id", "rate limit theo từng tenant", "failover sang replica". Thứ tự từ theo tiếng Việt (danh từ chính trước, bổ nghĩa sau): "queue ưu tiên" nhưng tên riêng tính năng giữ nguyên "merge queue", "job queue", "priority queue".

**Ví dụ trước/sau.**

| Sai (dịch) | Đúng (giữ tiếng Anh) |
|---|---|
| Hệ thống dùng liên kết lỏng giữa các service | Hệ thống dùng loose coupling giữa các service |
| Liên kết chặt khiến mỗi lần đổi phải deploy cả hai | Tight coupling khiến mỗi lần đổi phải deploy cả hai |
| Xếp tác vụ vào hàng đợi rồi xử lý nền | Xếp tác vụ vào queue rồi xử lý nền |
| Hàng đợi dài làm tăng độ trễ | Queue dài làm tăng latency |
| Độ trễ p99 giảm từ 800 ms xuống 120 ms | Latency p99 giảm từ 800 ms xuống 120 ms |
| Băng thông giữa hai region bị nghẽn | Bandwidth giữa hai region bị nghẽn |
| Thông lượng ghi tăng gấp ba | Throughput ghi tăng gấp ba |
| Dùng bộ cân bằng tải ở tầng 7 | Dùng load balancer ở tầng 7 |
| Kết quả được lưu trong bộ nhớ đệm | Kết quả được lưu trong cache |
| Thử lại ba lần rồi bỏ | Retry ba lần rồi bỏ |
| Thao tác luỹ đẳng nên thử lại an toàn | Thao tác idempotent nên retry an toàn |
| Bộ ngắt mạch mở khi lỗi vượt ngưỡng | Circuit breaker mở khi lỗi vượt ngưỡng |
| Giới hạn tốc độ theo từng khách hàng | Rate limiting theo từng khách hàng |
| Chuyển đổi dự phòng sang replica mất 30 giây | Failover sang replica mất 30 giây |
| Đồ thị phụ thuộc quá lớn để build nhanh | Dependency graph quá lớn để build nhanh |
| Độ trễ thấp (low latency) là yêu cầu cứng | Low latency là yêu cầu cứng |
| Đo độ trễ nhân bản giữa leader và follower | Đo replication lag giữa leader và follower |
| Cụm Kafka có 20 broker, đổi cụm máy chủ | Cluster Kafka có 20 broker, đổi server cluster |
| Sự cố 12/12 làm cả cụm sập | Incident 12/12 làm cả cluster sập |
| Máy chủ web đọc từ cơ sở dữ liệu quan hệ | Web server đọc từ relational database |
| Mất mạng 1.435 giây, độ trễ mạng tăng | Mất network 1.435 giây, network latency tăng |
| Migration chờ khoá sau một query dài | Migration chờ lock sau một query dài |
| Replication đồng bộ làm ghi chậm; đồng bộ metadata hai chiều | Synchronous replication làm ghi chậm; sync metadata hai chiều |
| Tách lớp bền khỏi lớp phục vụ đọc | Tách durable layer khỏi read serving layer |
| Shard ở tầng ứng dụng, thêm tầng cache | Shard ở application layer, thêm cache layer |
| Không cấp phát trên đường nóng, thu nhỏ đường găng | Không cấp phát trên hot path, thu nhỏ critical path |
| Tách đường ghi khỏi đường đọc | Tách write path khỏi read path |
| Nút thắt dời sang review; nguồn sự thật là S3 | Bottleneck dời sang review; source of truth là S3 |

Không để cả hai: viết "latency" thay thế hẳn bản dịch, đừng viết "độ trễ (latency)" hay "latency (độ trễ)".

**Từ thông dụng giữ tiếng Anh, có ngữ cảnh (Vị chốt 28/10).** Bảy từ sau cũng phải giữ tiếng Anh dù là tiếng Việt thường ngày: **server** (không "máy chủ"), **database** (không "cơ sở dữ liệu"), **network** (không "mạng"), **cluster** (không "cụm"), **incident** (không "sự cố"), **lock** (không "khoá" khi nghĩa là lock/mutex) và **sync / synchronous** (không "đồng bộ"). Vì các từ này còn nghĩa khác, `check_terms.py` chỉ sửa khi ngữ cảnh rõ (xem `ok_before`, `ok_after`, `no_*` trong glossary) và để nguyên các trường hợp mơ hồ: "mạng sống", "mạng xã hội", "mạng lưới", "nhà mạng"; "cụm từ", "cụm danh từ"; "bất đồng bộ"/"không đồng bộ" (async, vẫn là review); "khoá" nghĩa key (khoá chính, khoá shard, khoá cache, khoá mã hoá/ký/công khai), "từ khoá", "khoá học", "mở khoá" thì **giữ tiếng Việt** (chỉ lock/mutex mới đổi). Khi viết mới: lock/mutex/lease → viết "lock"; còn "khoá" nghĩa key thì giữ như hiện tại (không đổi hàng loạt). Danh sách các trường hợp mơ hồ còn lại: `python3 tools/check_terms.py --review-report` (mục có "(mơ hồ)").

**Lớp/tầng, đường (path) và các calque khác (Vị chốt 28/10, vòng 2).** "Lớp/tầng X" là một layer của hệ thống: viết **X layer** ("lớp bền" thành **durable layer**, tức là tầng giữ dữ liệu bền như object storage, block storage, durable log, đối lập với compute/serving; "lớp phục vụ" là serving layer, "lớp phục vụ đọc" là read serving layer; cache layer, storage layer, data layer, application layer, network layer, DB layer, proxy layer, API layer, metadata layer, index layer, abstraction layer, orchestration layer, indirection layer). **"hạ tầng X" là infrastructure, không phải layer** ("hạ tầng phục vụ LLM", "hạ tầng ứng dụng"), và "phân tầng" là tiering: các ca này được để nguyên. Tương tự giữ tiếng Anh: đường nóng (**hot path**), đường găng (**critical path**), đường đọc/ghi (**read path**, **write path**), đường chậm/request (**slow path**, **request path**), nút thắt/nút cổ chai/điểm nghẽn (**bottleneck**), nguồn sự thật (**source of truth**), điểm hỏng đơn/chung (**single/shared point of failure**), lỗi dây chuyền (**cascading failure**), dữ liệu nóng/lạnh (**hot/cold data**), chế độ bóng, đọc kép, cắt chuyển, cửa sổ trượt (**shadow mode**, **dual read**, **cutover**, **sliding window**). Chưa chốt, **không tự đổi**: lớp bọc, lớp đệm, tầng giữa/trung gian, lớp bảo vệ, đường lùi/lui/dự phòng, đường gọi/nạp/vào, "điểm hỏng" đứng riêng, "mặt phẳng", "mẫu hình", "chịu lỗi", "lỗi lan"; xem mục "(mơ hồ)" và `status: review` trong `python3 tools/check_terms.py --review-report`.

**Từ thông dụng còn lại (`status: review`).** Một số từ vẫn vừa là thuật ngữ vừa là tiếng Việt thường ("bộ nhớ", "tệp", "nhất quán", "luồng", "giao dịch", "truy vấn", "giám sát", "cảnh báo", "nút", "vùng", "môi trường"...). Chúng nằm trong glossary với `status: review`: `check_terms.py` chỉ thống kê, không báo vi phạm, không tự sửa. Cho đến khi Vị chốt từng từ, **không tự đổi** các từ này và cũng không cố ý thêm vào các từ tương tự; viết theo văn cảnh quen thuộc của trang đang sửa. Mục `?x` trong `bad_vi` là cụm cần người đọc quyết định (ví dụ "hàng đợi" đôi khi là hàng người chờ thật, "độ trễ cố ý" là delay).

**Công cụ.**
- `tools/glossary.yml`: danh sách thuật ngữ (term, status, bad_vi, note). Thêm thuật ngữ mới ở đó.
- `tools/check_terms.py`: quét `wiki/` (không bao giờ quét `raw/`; bỏ qua code, inline code, URL, đích link). Dùng `--files`, `--json`, `--summary`, `--strict`, `--review-report`, `--fix [--dry-run]`.
- `tools/check_sync.py` chạy `check_terms` ở cuối và **thất bại (exit 1, "CÓ LỖI") nếu còn vi phạm** (`TERMS_STRICT = True`). Branch có vi phạm thuật ngữ sẽ không qua check_sync: chạy `check_terms.py --fix --files ...` rồi đọc lại diff trước khi merge.
- **Trước mỗi commit:** `python3 tools/check_terms.py --files <các file đã sửa>` phải ra 0 vi phạm. Tự sửa được thì chạy `--fix --files ...` rồi đọc lại diff (đặc biệt chỗ "hàng đợi", "độ trễ", "cân bằng tải": kiểm tra nghĩa và ngữ pháp, không thay máy móc).
- Khi viết tóm tắt/concept mới: viết thẳng bằng thuật ngữ tiếng Anh, đừng dịch rồi sửa.

## Template

### sources/<slug>.md
```yaml
---
type: source
company: Discord
year: 2017
stage: "2. Tăng trưởng"     # 1. Khởi đầu | 2. Tăng trưởng | 3. Quy mô lớn | 4. Điều chỉnh
difficulty: Trung bình
url: https://...
concepts: [chon-database-theo-workload]
fulltext: false             # true khi raw/ đã có toàn văn
read_via: browser           # (tuỳ chọn) site chặn crawler: đã đọc toàn văn qua trình duyệt,
                            # raw/ vẫn chỉ là tóm tắt; không chép nguyên văn bài vào raw/
---
```
Các mục: Bối cảnh · Thay đổi chính · Vì sao · Bài học cho SWE · Liên quan.

#### Giọng văn kỹ sư (từ đợt 63)
Áp dụng cho source page của các đợt ingest và deep-dive **từ đợt 63 trở đi**; trang đã có **không viết lại** (chỉ sửa khi tình cờ phải đụng vì lý do khác). Bản đầy đủ (lý do, ví dụ trước/sau cho từng quy tắc, điều không học theo): `docs/style/engineer-writing.md`. Mọi quy tắc cũ vẫn giữ: tỉ lệ từ ≤0,30 so với bài gốc, không dịch sát, thuật ngữ kỹ thuật giữ tiếng Anh, tên công ty theo thời điểm bài (Facebook trước 28/10/2021, Meta từ đó). Văn phong kỹ sư **không làm trang dài hơn**: đổi tính từ, câu lặp, chuyện lịch sử lấy bước, số và dòng "Bài không nêu…" trong cùng ngân sách từ.

1. **Bối cảnh = constraint + số + năm:** nói cái gì giới hạn hệ thống cũ, không chỉ "không đủ".
2. **Cách hiển nhiên vì sao không đủ:** một câu, đặt trước thiết kế mới.
3. **Chuỗi bước là list đánh số, mỗi bước mở đầu bằng component hành động** (request path, alert path, failover, migration); không nhồi vào một bullet nối bằng dấu chấm phẩy.
4. **Chữ in đậm nêu quyết định, không chỉ tên component:** đọc lướt phần in đậm là thấy thiết kế.
5. **Câu nào cũng có chủ ngữ và động từ:** không viết cụt để tiết kiệm từ.
6. **Động từ cụ thể:** "an toàn / hiệu quả / cải thiện / tối ưu / đáng kể / một cách" chỉ dùng khi có ngay *bằng cách nào*.
7. **Số nào cũng có đơn vị, mốc so sánh, năm, ai đo và đo thế nào** (percentile, số lần đo, cold/warm cache); số tự báo ghi "theo <công ty>".
8. **"Vì sao" nêu nguyên nhân (cơ chế → hệ quả) trước, kết quả sau;** chỉ có kết quả thì chuyển sang Thay đổi chính.
9. **Nêu cái giá hoặc trade-off;** bài không nêu thì viết một dòng "Bài không nêu …".
10. **Nêu failure mode và cách thiết kế khoanh vùng nó.**
11. **"Bài học cho SWE" là quy tắc có điều kiện:** "Khi X thì làm Y (vì Z)", không phải khẩu hiệu.
12. **Kịch bản cụ thể chỉ khi bài gốc có;** kịch bản tự dựng chỉ ở concept/deep-dive, ghi nhãn "Minh hoạ của wiki".
13. **Nói rõ ai sở hữu gì:** component nào quyết định, component nào thực thi, team nào viết phần nào.
14. **Bỏ từ đệm và giọng newsletter** ("khá là", "Như các bạn đã biết", "Nghe có vẻ đơn giản nhưng"); không kết bằng lời mời đọc bài gốc.

Ví dụ ngắn (trước → sau):
- R3: "**Luồng:** monitoring phát alert; vòng Alert Fetch lấy alert, đưa vào job queue; Job Engine chạy plugin…" → "1. Alert Fetch Loop lấy alert từ monitoring, đẩy job vào job queue. 2. Job Engine chạy plugin theo thứ tự ưu tiên. 3. …"
- R9: (không có gì) → "Bài không nêu MTTR hay rate limit của FBAR."
- R11: "Tự động hoá việc lặp lại trước." → "Chọn việc để tự động hoá theo tần suất, không theo độ khó."

Editor kiểm năm điểm khi review: chuỗi bước có đánh số? "Vì sao" có nguyên nhân? số có ngữ cảnh? có dòng cái giá hoặc "Bài không nêu"? bài học có điều kiện?

### companies/<co>.md
Frontmatter `type: company`. Mục: Mạch tiến hoá (đoạn văn) · Timeline (bảng năm/giai đoạn/thay đổi/nguồn) · Concept liên quan.

### concepts/<c>.md
Frontmatter `type: concept`. Mục: Bài toán · Diễn tiến theo thời gian (sắp theo năm, xuyên công ty) · Các lựa chọn và đánh đổi · Quy tắc rút ra · Câu hỏi mở.

### deep-dives/<slug>.md
```yaml
---
type: deep-dive
is_premium: true
format: "Bài học xuyên sự cố + lộ trình đọc"   # (tuỳ chọn) dạng bài
written: 2026-10-28
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"      # MỘT giá trị hợp lệ: Cơ bản | Dễ | Trung bình | Khó | Nâng cao
concepts: [slug-concept, ...]
sources: [slug-source, ...]
---
```
Tổng hợp riêng của wiki, không dịch hay tóm một bài; mọi chi tiết dẫn `[[source]]`, phần của wiki ghi rõ nhãn "tổng hợp/nhận định/minh hoạ của wiki", cuối trang có bảng ghi công kèm link bài gốc. Phải có ít nhất một link vào từ overview hoặc concept. Index chỉ liệt kê **tiêu đề** (không mô tả, không kết luận) vì index có thể nằm ở phía miễn phí. Site builder: `is_premium: true` không vào sitemap/RSS/feed công khai.

## Quy trình

### Ingest (thêm 1 nguồn)
1. Đọc `raw/<slug>.md`.
2. Tạo/cập nhật `wiki/sources/<slug>.md` theo template.
3. Cập nhật `companies/<co>.md` (thêm dòng vào `ADD`/`STORY` trong `tools/build_companies.py` rồi chạy nó): chèn dòng timeline đúng thứ tự năm, sửa đoạn "Mạch tiến hoá" nếu nguồn mới đổi câu chuyện.
4. Với mỗi concept liên quan: chèn vào "Diễn tiến theo thời gian" đúng vị trí năm (sắp theo **năm bắt đầu** của mốc, ví dụ `2008→2016` xếp theo 2008); tạo concept mới nếu ≥2 nguồn cùng nói về một pattern chưa có trang.
5. Cập nhật `index.md`; append 1 dòng vào `log.md`: `- YYYY-MM-DD ingest <slug> — <đã sửa những trang nào>`.
6. Trước khi commit: `python3 tools/check_terms.py --files <các file đã sửa>` phải 0 vi phạm (thuật ngữ giữ tiếng Anh, xem mục "Thuật ngữ kỹ thuật").

### Query
1. Đọc `index.md` → mở concept/company liên quan → mở source khi cần chi tiết.
2. Nếu wiki không đủ, tìm trong `raw/` (grep hoặc qmd).
3. Trả lời có dẫn `[[slug]]`. Câu trả lời có giá trị lâu dài → lưu thành trang concept mới, ghi log.

### Lint
- Wikilink hỏng, orphan page (không ai link tới).
- Thuật ngữ bị dịch sang tiếng Việt: `python3 tools/check_terms.py` (chạy cả trong `check_sync.py`).
- Source chưa gắn concept; concept chỉ còn 1 nguồn.
- Mâu thuẫn giữa các nguồn → ghi vào "Câu hỏi mở", không tự chọn bên.
- Source có `fulltext: false` → ưu tiên crawl toàn văn rồi ingest lại (thử `--only <slug> --force`; site chặn bot thì đọc qua trình duyệt, ghi `read_via: browser`).
- Raw có xử lý đặc biệt (bỏ phần trafilatura trích lặp, thiếu khối mã nguồn, chọn một trong hai bản trích…) thì ghi `fulltext_note: "..."` (tuỳ chọn) vào frontmatter của raw; `tools/fetch_urls.py` tự bỏ phần lặp (`undouble`) nhưng không tự ghi note.
- `stage`, `difficulty`, `tags` lấy theo sheet "Bài chọn lọc", không tự đặt. Nguồn từ "Roadmap đọc" (sheet không có hai cột này) thì wiki tự đánh giá và ghi `assessed_by: wiki` + `roadmap: <giai đoạn đọc>`. Bài không ghi ngày thì ghi `year_note` nói rõ năm lấy từ đâu. Năm trong timeline company phải có trong bài; không rõ thì ghi "(năm không nêu)".
- Tên công ty dùng tên tại thời điểm bài viết hoặc sự kiện (ví dụ "Facebook" trước khi đổi tên 10/2021, "Meta" từ đó trở đi); trang company và slug dùng tên hiện tại (`wiki/companies/meta.md`, "Meta"); tên sản phẩm giữ nguyên.
