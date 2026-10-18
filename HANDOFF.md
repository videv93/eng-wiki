# Handoff — Engineering Blog Wiki

Cập nhật: 2026-10-18 (sau đợt 16). Đọc file này + `CLAUDE.md` (schema, quy trình) trước khi làm tiếp. Lịch sử chi tiết ở `wiki/log.md`.

## 1. Hiện trạng

| | Số lượng |
|---|---|
| Sources (`wiki/sources/`) | 286, đều đã đọc toàn văn |
| Companies (`wiki/companies/`) | 88 |
| Concepts (`wiki/concepts/`) | 24 |
| Tổng trang (gồm index/overview) | 399; lint sạch: 0 link hỏng, 0 mồ côi; `check_sync.py` OK |

**Nguồn bài:** `engineering_blog_timeline.xlsx`.
- Sheet "Bài chọn lọc" (29 bài): đã ingest hết.
- Sheet "Roadmap đọc" (930 bài): đã ingest 240 bài (đợt 7: 15, đợt 8: 14, đợt 9: 11, đợt 10: 14, đợt 11: 15, đợt 12: 13, đợt 13: 14, đợt 14: 12, đợt 15: 13, tính cả bài gốc Apollo thay cho bản ZDNet trong sheet; đợt 16: 10, tính cả Vitess 10/2015 thay bài 3/2015), đã bỏ 22 (lý do trong `tools/mapping.json` → `skipped`; `skipped` còn có Riot phần 1, vốn ngoài sheet). Bỏ qua mà chưa ghi vào `skipped` vì không tải được: DoorDash caching, Instacart item availability, Booking.com parallel replication (xem mục 4). Thêm 17 bài ngoài sheet (GitLab Elasticsearch 3/2019, phần trước của bài trong sheet; phần tiếp của series: SoundCloud, Tinder, Ele.me, Alibaba, Inngest, Riot Games, Yelp, Wix 2020 phần 2, Uber Arm phần 1; bài đi kèm: Mercari "Embedded SRE at Mercari" 2022-02-21).

**Concepts (24)** (mới nhất: `ha-tang-tim-kiem` ở đợt 16 (index dẫn xuất, gom backend search, dựng lại/đổi hình index, cụm search nóng); `mo-hinh-to-chuc-sre` ở đợt 15 (đội reliability đứng ở đâu: trung tâm, nhúng, theo mức; nhân rộng bằng mặc định), tách từ xu-ly-su-co-va-on-call; `observability-va-monitoring` ở đợt 14 (hạ tầng metric/log/alert, giám sát hệ giám sát); `xu-ly-su-co-va-on-call`, tách phần quy trình/on-call khỏi su-co-va-postmortem ở đợt 12; trước đó `failover-va-replica`, `tu-dong-hoa-van-hanh`):
sharding-va-tach-database, chon-database-theo-workload, migration-khong-downtime, monolith-va-microservices, nen-tang-noi-bo-cho-service, hot-partition-va-thundering-herd, do-tin-cay-va-multi-region, deploy-va-release-an-toan, chi-phi-ha-tang, scale-doc-truoc, doi-ngon-ngu-va-runtime, realtime-va-fan-out, sinh-id-phan-tan, cache-va-invalidation, su-co-va-postmortem, giao-dich-phan-tan, load-shedding-va-backpressure, event-driven-va-message-queue, tu-dong-hoa-van-hanh, failover-va-replica, xu-ly-su-co-va-on-call, observability-va-monitoring, mo-hinh-to-chuc-sre, ha-tang-tim-kiem.

## 2. Cách chạy

```bash
cd ~/Downloads/eng-wiki
# venv nằm trong project (.venv) nên còn dùng được. Nếu mất thì tạo lại (macOS chặn pip toàn hệ thống):
#   python3 -m venv .venv && .venv/bin/pip install -q trafilatura openpyxl

# Sau khi viết/sửa trang:
python3 tools/build_companies.py   # sinh lại 86 trang company
python3 tools/build_index.py       # sinh index.md + lint wikilink/mồ côi
python3 tools/check_sync.py --fix-mapping   # đồng bộ source↔concept, raw, company; ghi concepts vào mapping.json
```

### Các script trong `tools/`
| Script | Dùng khi | Ghi chú |
|---|---|---|
| `crawl.py` | Tải bài **có trong sheet** đã có `url_slug` | `--sheet "Roadmap đọc" --mapped`; tuỳ chọn `--only slug1,slug2 --force --min-len`. **Chạy rất lâu (>10 phút)** vì thử lại mọi bài lỗi cũ (Medium...), nên chạy nền hoặc dùng `fetch_urls.py`. Bài lỗi ghi vào `crawl_errors.tsv`. |
| `fetch_urls.py` | Tải nhanh một danh sách URL bất kỳ (kể cả phần tiếp của series không có trong sheet) | Input JSON `[[url, slug, công_ty, năm, tiêu_đề], ...]`; thử URL gốc rồi Wayback 2026/2023; tự thêm `url_slug`. Chạy bằng `.venv/bin/python`. Bài chưa rõ năm: đặt slug tạm `<cty>-xxxx-…`, `năm` = null, tìm được năm thì đổi tên `raw/`, sửa `year:` và `url_slug` trong `mapping.json` (đợt 6 làm bằng một đoạn Python nhỏ). Medium bị chặn nhưng Wayback 2026 thường có bản (Walmart). |
| `insert_concept_entries.py` | Chèn mốc vào timeline concept đúng thứ tự năm, kèm thêm vào `sources:` | Input JSON `[[concept, năm_bắt_đầu, "- **YYYY · Cty:** … [[src]]", [srcs]], ...]`. **Dấu `"` trong chuỗi phải escape `\"`.** Năm ghi trong nhãn `**YYYY · …**` phải khớp năm sắp xếp; đừng tự bịa năm bắt đầu kiểu `~2012→` khi bài không nêu. |
| `tag_concept.py` | Gắn một concept (thường là concept mới) vào nhiều source (frontmatter + mục Liên quan) | `python3 tools/tag_concept.py <concept> [src ...]`; không truyền src thì lấy từ `sources:` của concept. |
| `check_sync.py` | Sau mỗi đợt | In MISMATCH, NO RAW, source thiếu trong company. |
| `build_companies.py` | **Nguồn sự thật cho trang company.** Không sửa tay `wiki/companies/*.md`. | Xem cấu trúc ngay bên dưới. |
| `build_index.py` | Sinh `wiki/index.md` + lint | |
| `filter_candidates.py` | Lọc ứng viên mới từ "Roadmap đọc" | `.venv/bin/python`; in công ty, năm, giai đoạn, tiêu đề, link; đã bỏ bài có trong mapping và source. |
| `build_sources.py` | **Đừng chạy**: chỉ dùng khởi tạo lần đầu, sẽ ghi đè `raw/` và `wiki/`. | |

### Cấu trúc `build_companies.py` (đã thành nhiều lớp qua các đợt)
- `C` (dict gốc), `ADD`, `STORY`, `NEWCO`, `MORE`, rồi các block `# Đợt 3/4/5/6/7/8/9 …` gồm `C.update({...})` (công ty mới) và vòng `for k, add, story in [...]` (thêm mốc + nối thêm câu vào story của công ty cũ).
- Các block đợt hiện có: 3 → 16 (đợt 16 chỉ có vòng `for k, add, story`; đợt 13 chỉ có vòng `for k, add, story`, không có công ty mới; đợt 14 có 4 công ty mới; đợt 15 có 2: amazon, anthropic).
- **Thêm đợt mới:** chèn một block tương tự **ngay trước dòng `for slug, (name, story, rows) in C.items():`**.
- Mỗi row: `(năm_sắp_xếp, "giai đoạn", "mô tả", "source-slug")`; rows tự sắp theo năm. Nhãn hiển thị đặc biệt cho năm (không rõ năm, ước lượng) thì ghi vào `LABEL`.
- **Assert hay gặp:** story có `[[source]]` mà rows không có source đó (đã gặp với Vitess) → thêm một row cho source đó.

## 3. Quy ước đã thống nhất (bổ sung cho CLAUDE.md)

- **Site chặn crawler** (Medium, Quora, blog.x.com, Coinbase): đọc qua Claude in Chrome rồi viết ghi chú bằng lời của wiki.
  - Source page ghi `fulltext: false` + `read_via: browser`; `raw/<slug>.md` chỉ là placeholder. **Không chép nguyên văn bài vào raw/.** Hiện có 27 source như vậy (đợt 15: Expedia 2016; đợt 16: Dream11 2019, 2021) (đợt 8: Instacart 2020, Quora 2013 cron; đợt 9: Medium 2015, Achievers 2022; đợt 11: Coinbase 2026 Temporal; đợt 13: Medium 2018 microservice, Booking 2019, Quora 2018 RI — cả ba Wayback CDX trả rỗng hoặc "Temporarily Offline"). Đợt 12 nâng 3 phần Tinder Geosharded lên `fulltext: true` nhờ Wayback; các source `read_via` khác cũng nên thử Wayback (`cdx?url=<url>*&filter=statuscode:200`, tải bằng snapshot cụ thể `web/<timestamp>id_/<url>`).
  - Nếu trình duyệt không dùng được (hoặc để nâng source `read_via` lên toàn văn): thử Wayback bằng trafilatura (`web.archive.org/web/<năm>id_/<url>`, hoặc `fetch_urls.py`). Lấy được thì ghi `fulltext: true` như bài crawl thường, kèm `year_note` nói là lấy từ Wayback (đã làm với Reddit, Zomato, OpenAI K8s, Twilio 2017).
  - Claude in Chrome: lần đầu gọi `get_page_text` ngay sau `navigate` có thể báo "unparseable URL"; gọi `tabs_context_mcp` rồi thử lại là được. Nhớ đóng tab khi xong.
  - Mẹo: `instagram-engineering.com/...` thì mở `medium.com/instagram-engineering/...`; `blog.twitter.com` thì mở `blog.x.com`; openai.com/research/... đã đổi đường dẫn nên dùng Wayback 2023.
- **Bài từ "Roadmap đọc"** hoặc phần tiếp của series: wiki tự đánh giá stage/difficulty, ghi `assessed_by: wiki` + `roadmap: <giai đoạn đọc>`. Series nhiều phần: mỗi phần một source page, liên kết chéo trong dòng `>` đầu trang.
- **Năm bài viết:** tìm ngày thật trước (metadata `datePublished`/`firstPublishedAt`, `creationTime` của Quora, ngày hiện trên trang, bản Wayback sớm nhất qua `web.archive.org/cdx/search/cdx?url=...`). Năm trong sheet có thể sai (Alibaba: sheet 2018, thật 2019) hoặc trống (đợt 6: Walmart, Riot, Wix, Google). Wayback CDX đôi khi trả trang "Temporarily Offline": chờ rồi gọi lại, thêm `-m 30` cho curl.
  - Cẩn thận: `datePublished` có thể là ngày chuyển CMS. GoCardless: mọi bài đều 2019-07-08. Wix: blog mới ghi 2016, bài gốc 2015 ở `engineering.wix.com/...`, tìm bằng `cdx?url=<domain cũ>&matchType=domain&filter=original:.*<slug>.*`.
  - Ghi `year_note` nói rõ ngày lấy từ đâu. Chỉ khi không tìm được mới ước lượng, slug vẫn chứa năm. Hiện còn 3 bài ước lượng: segment-2017-ksuid, instagram-2013-…, goldmansachs-2021-multi-region-rds-aurora. (Walmart 2017 lấy theo bản Wayback sớm nhất, Riot 2015 theo nội dung bài + Wayback; đều ghi trong `year_note`.)
- **Timeline concept** sắp theo **năm bắt đầu** của mốc (`2008→2016` xếp theo 2008). Mốc dạng `- **YYYY · Công ty:** … [[source]]`.
- **Đồng bộ hai chiều:** `concepts:` trong frontmatter của source phải khớp `sources:` của concept (kiểm bằng `check_sync.py`). Một mốc trong concept có thể dẫn thêm source khác, nhưng chỉ đưa vào `sources:` những source có tag concept đó.
- **Nguồn thứ cấp và nguồn nhà cung cấp:** HighScalability tóm tắt talk thì ghi "theo X qua lời kể của Y". Bài quảng bá sản phẩm (PlanetScale Neki, WarpStream) hay bài khái niệm (CapitalOne) thì ghi chú ở đầu trang, và mọi nhận định ghi "theo X".
- **Bài lệch chủ đề** (AI/ML, security, client/mobile, sản phẩm/tổ chức) thì bỏ qua, ghi vào `skipped`. Link trong sheet không phải bài blog (sách, video talk, trang mục lục) cũng ghi vào `skipped`. Bài có phần security nhưng lõi là migration/vận hành (LINE E2EE Kafka 2026) thì giữ, chỉ tóm tắt ngắn phần mật mã. Bài có cả phần AI lẫn phần hạ tầng (Meta 2025, Cloudflare 500 Tbps) thì giữ và chỉ tóm tắt ngắn phần AI. Chủ đề của wiki: *hệ thống tiến hoá từ đơn giản đến phức tạp*.
- **Tạo concept mới** khi có ≥2 nguồn rõ ràng cho một pattern chưa có trang. Cách làm đã dùng: viết trang concept (các mục Bài toán · Diễn tiến · Lựa chọn và đánh đổi · Quy tắc · Câu hỏi mở) → `tag_concept.py` → thêm "Liên hệ" từ concept gần nó → thêm vào overview (mục giai đoạn + thứ tự đọc).

## 4. Việc tiếp theo (ưu tiên giảm dần)


1. **Bài còn treo:**
   - Phần tiếp chưa đăng lúc kiểm tra (2026-10-17): Inngest FoundationDB phần 3 (URL 404); Canva "Worker Backpressure" phần 2 (bài hẹn "coming soon"). Đăng rồi thì ingest và cập nhật Câu hỏi mở của concept liên quan.
   - Không tải được, có thể thử lại hoặc bỏ: DoorDash 2023 "Standardize and Improve Microservices Caching" (doordash.engineering đã chuyển; careersatdoordash.com và Wayback đều lỗi), Instacart "Item Availability Architecture" (Medium).
2. **Mở rộng Roadmap** (còn khoảng 800 bài chưa xét). Đợt 7 đã lọc lại sheet theo từ khoá (còn khoảng 255 ứng viên sau khi bỏ bài đã có; nhiều bài lệch chủ đề hoặc là bài quảng bá). Lưu ý khi lọc: bài "Bài chọn lọc" không có `url_slug` trong mapping.json, phải loại theo `url:` trong frontmatter của `wiki/sources/*.md`. Cách chọn: lọc tiêu đề theo từ khoá kiến trúc (shard, migrat, monolith, microservice, postgres, mysql, cassandra, kafka, cache, outage, incident, scaling, architecture, multi-region…), loại AI/ML/frontend/test; ưu tiên công ty mới, bài ghép cặp được với bài sẵn có, bài lấp câu hỏi mở; mỗi đợt khoảng 10–20 bài.
   - **Đợt 10 đã lọc lại bằng từ khoá rộng** (`tools/filter_candidates.py`: lọc `Tiêu đề bài` theo regex từ khoá kiến trúc + reliab/resilien/capacity/autoscal/replica/backup/disaster/consensus…, loại AI/ML/frontend/mobile/test; bỏ URL đã có trong `mapping.json` và `url:` của source). Ra 315 ứng viên, còn khoảng 255 sau đợt 13, phần lớn là bài nhà cung cấp hoặc lệch chủ đề (CNCF release note, vector search, AI).
   - Đợt 12 đã lấy: Airbnb/Shopify/PayPal/Monzo/LinkedIn (cụm incident + on-call → concept mới), Monzo deploy 100 lần/ngày, Dream11 OneClick, Google (InfoQ) microservice dependency, Tinder API gateway, Walmart MTH, trivago monitoring monolith, Canva session revocations, WarpStream Orbit. **Bẫy:** sheet đôi khi dùng domain khác cho bài đã có (Tinder `medium.com/tinder-engineering` vs `medium.com/tinder`), nên trước khi tải hãy grep tiêu đề/slug trong `wiki/sources/`.
   - Đợt 11 đã lấy: Uber hybrid core, GitLab tyranny of the clock, Dropbox incident management, SoundCloud Roshi + counts, Zig first outage, Hotstar EC2 Spot, Walmart BCDR, Booking incidents, LINE Flava, ClickHouse WAL-RUS, Alibaba PolarDB switchover, Coinbase Temporal, Twitter constraint management, Upstash uptime.
   - Đợt 13 đã lấy: Stack Overflow 2009 (HighScalability), Medium 2018 microservice + 2020 email digest, cụm SRE/tổ chức (Netflix CORE 2020, Mercari embedded SRE 2022, Booking RCM 2019, Zalando playbooks 2023), Redpanda 2026 shadow link + stretch cluster, Quora 2018 RI, Uber Arm 2 phần (2025), Twitter DCO 2023, Gojek GKE upgrade 2020, Railway horizontal scaling 2023.
   - Đợt 14 đã lấy: cụm observability (Salesforce 2017 log pipeline, Miro 2020 Prometheus HA, Airbnb 2026 monitoring, Meta 2025 DrP → concept mới), Alibaba 2026 RocketMQ HA, Cockroach 2026 Pebble, WarpStream 2026 Lightning/Ripcord, Zig 2025 Codeberg, Spotify 2021 Backstage K8s, Fastly 2026 Gini, Expedia 2020 HPA, Grammarly 2023 billing. Bỏ 2 bài Discord (64-bit client, Go Live: lệch sang client).
   - Đợt 15 đã lấy: Anthropic 2025 postmortem, ClickHouse 2025 LogHouse 100 PB, eBay 2026 Minerva, Expedia 2016 AWS pipeline (trình duyệt), LinkedIn 2019 data pipeline monitoring, Meta 2021 PCIe, Notion 2026 Spark/spot, PlanetScale 2026 backups, trivago 2021 postmortem GitHub, Achievers 2022 phần 2 (Wayback), Amazon 2014 Apollo (bài gốc Vogels; sheet trỏ ZDNet), Mercari 2022 bài giới thiệu SRE nhúng (ngoài sheet), Grab 2026 Iceberg, Slack 2023 IMDSv2 → concept `mo-hinh-to-chuc-sre`. Bỏ: ZDNet Amazon, ClickHouse Rotel (benchmark nhà cung cấp khách), PayPal service mesh observability (demo), HighScalability 2018 microservices (lời khuyên chung).
   - Đợt 16 đã lấy: Google Chubby (qua acolyer), Vitess 10/2015 resharding, Dream11 2019 realtime alerting + 2021 GraphQL (trình duyệt), GitHub 2026 Git cho agent, GitLab 2019 Elasticsearch 2 phần, Grab 2022 search revamp, LinkedIn 2014 Galene, Meta 2013 Unicorn/Graph Search, Shopify 2022 Airflow → concept `ha-tang-tim-kiem`. Bỏ: Vitess 3/2015, Vitess Operator 2020, GitHub Issues navigation (client), PlanetScale 2023 ×2, Grammarly analytics (trang video), Loveholidays, Instacart availability phần 1.
   - Ứng viên còn lại cho đợt 17: Instacart item availability **phần 3** (kiến trúc; Medium, đọc bằng trình duyệt), GitHub 2026 "Git cho agent" phần tiếp (hẹn đăng), Redis 2026 smooth scaling (nhà cung cấp), Netflix 2020 hexagonal (cân nhắc: kiến trúc code), Meta 2021 hoặc các bài search/data khác của Pinterest, Instagram search architecture (Medium), Walmart analytics item availability (Medium), Allegro 2024 DB → DWH, Render 2026 workflows pipeline, Notion Spark đã có. Chạy lại `filter_candidates.py`: còn khoảng 220 ứng viên, phần lớn lệch chủ đề hoặc nhà cung cấp.
   - Mẹo đợt 16: URL trong sheet có thể chứa ngày sai (GitLab /2020/04/28/ redirect về bài 7/2019): luôn xem ngày trên trang và trong nội dung. Blog Medium custom domain (Dream11) không có bản Wayback dùng được; đọc bằng trình duyệt, sau `navigate` luôn gọi `tabs_context_mcp` rồi mới `get_page_text` (không thì đọc nhầm trang cũ). Bài có cùng tác giả ở hai công ty (Sriram Sankar: Unicorn 2013, Galene 2014) nên ghi chú liên kết.
   - Mẹo đợt 15: `fetch_urls.py` báo FAIL nhưng vẫn ghi `url_slug` vào mapping, nên khi bỏ bài phải xoá `url_slug` rồi thêm vào `skipped`. Wayback CDX cho Medium: tìm bằng `cdx?url=<url-không-hash>*&filter=statuscode:200`, URL bản lưu có `?gi=…`/`source=…`; tải bằng `web/<timestamp>id_/<url-đầy-đủ>`. Bài trong sheet là bản tóm tắt thứ cấp (ZDNet) thì ingest bài gốc, ghi bản thứ cấp vào `skipped`.
   - Mẹo đợt 14: `fetch_urls.py` tự rơi sang Wayback 2026 cho Medium (Miro, Expedia) nên không cần trình duyệt. Ngày bài: `curl -sL -A "Mozilla/5.0" <url> | grep -oE '"datePublished"…|published_time" content=…'` (với Medium thì curl bản `web.archive.org/web/<năm>id_/<url>`); WarpStream: `datePublished` là ngày cập nhật, ngày thật nằm cạnh icon lịch (regex tên tháng); Airbnb (airbnb.tech) không có ngày, dùng bản Wayback sớm nhất (`web/timemap/json?url=…&limit=2&fl=timestamp`).
   - Mẹo đợt 13: Wayback CDX hay trả "Temporarily Offline" hoặc rỗng cho bài Medium (`medium.engineering`, `medium.com/booking-com-infrastructure`) và Quora; khi đó đọc thẳng bằng Claude in Chrome (Medium mở được, ngày hiện trên trang). Quora: ngày thật lấy bằng `javascript_tool` tìm `creationTime` (micro giây) trong HTML. Uber: ngày chỉ hiện khi render JS, lấy bằng regex tên tháng trên `document.body.innerText` (giá trị đầu tiên). Sau `navigate`, gọi `tabs_context_mcp` trước `get_page_text` để tránh lỗi "navigated to a different domain". Tải snapshot Wayback cụ thể bằng một script nhỏ: `trafilatura.fetch_url("https://web.archive.org/web/<ts>id_/<url>")` rồi ghi raw/ theo format của `fetch_urls.py`. Đừng in thẳng kết quả CDX ra terminal (trang lỗi chứa ảnh base64 rất dài), nên dùng `head -c`.
   - Mẹo đợt 11: `blog.hotstar.com` bị chặn cả trong trình duyệt ("Permission denied") nhưng có bản Wayback (URL có `?gi=…`, tìm bằng `cdx?url=<url>*&filter=statuscode:200`). Ngày bài Uber chỉ hiện khi render JS (đọc bằng trình duyệt). developers.soundcloud.com có ngày dạng "May 9th, 2014" trong HTML.
   - Muốn xem lại toàn bộ danh sách: lọc sheet "Roadmap đọc" bằng openpyxl (cột: Công ty, Bước, Giai đoạn đọc, Năm, Tiêu đề bài, Link), bỏ các URL đã có trong `mapping.json` (`url_slug` + `skipped`).
3. **Concept có thể tách tiếp** (làm cái đầu tiên trước; kiểm tra trùng với concept đang có trước khi tạo):
   - Ranh giới đã chốt (đợt 14): `observability-va-monitoring` = hạ tầng quan sát (pipeline log/metric, HA của monitoring, giám sát từ bên ngoài, chẩn đoán tự động); `xu-ly-su-co-va-on-call` = ai được gọi và quy trình sau khi alert bắn. Bài về alert routing/lịch trực vẫn tag vào on-call.
   - Ranh giới đã chốt (đợt 15): `mo-hinh-to-chuc-sre` = đội reliability đứng ở đâu trong tổ chức và cách nhân rộng thực hành (SRE nhúng, nhóm trung tâm, mức hỗ trợ, mặc định do nền tảng sinh); `xu-ly-su-co-va-on-call` = lịch trực, vai trò khi có sự cố, công cụ quy trình. Bảng "Vai trò của SRE" và quy tắc 19 trong on-call vẫn giữ (đã trỏ sang trang mới).
   - *đổi mặc định ở nền tảng + danh sách ngoại lệ co dần* (Slack 2023, Achievers 2022, Notion 2026, Amazon 2014): mới là mẫu 22 trong overview, rải ở nen-tang và migration.
   - Ranh giới đã chốt: `failover-va-replica` = cơ chế bên trong một cụm/kho (promote, RPO, replication vs backup, active-active vs passive); `do-tin-cay-va-multi-region` = kiến trúc nhiều vùng/AZ, cell, dependency ngoài. Nguồn mới về failover thì tag vào trang mới, không vào do-tin-cay.
   - Ranh giới đã chốt (đợt 16): `ha-tang-tim-kiem` = hạ tầng index, cập nhật, phân phối, HA và vận hành cụm search; relevance/ranking bằng ML nằm ngoài phạm vi. Sự cố của cụm search vẫn tag thêm `su-co-va-postmortem`.
   - *một cơ chế làm hai việc* (GitHub 2026 replica cho cả bền lẫn đọc, LinkedIn 2014 index tăng dần, Chubby 2006 khoá thành name service): mới là mẫu 23 trong overview.
   - *trạng thái kẹt sau sự cố* (Railway 2026, Inngest 2026, Neon 2025): mới là mẫu 14 trong overview, chưa đủ để thành concept riêng.
   - Ranh giới đã chốt (đợt 12): `xu-ly-su-co-va-on-call` = quy trình, vai trò (IMOC/Incident Leader), lịch trực, ChatOps, tổ chức; `su-co-va-postmortem` = nội dung và bài học từng sự cố. Nguồn mới về on-call/quy trình tag vào trang mới.
   - *tải do chính hệ thống tạo ra* (Canva 2026 deploy nạp cache, GitLab 2019 cron đầu phút, retry storm): hiện rải ở hot-partition; mới là thứ tự đọc 26.
4. **Câu hỏi mở còn treo** (xem mục "Câu hỏi mở" trong từng concept): chi phí observability (ClickHouse 2025 và Achievers 2022 trả lời một phần, còn thiếu tỉ lệ so với hạ tầng sản phẩm; hai nguồn ngược hướng về cardinality); tracing phân tán chưa có nguồn; kết quả so sánh giữa các mô hình SRE (mo-hinh-to-chuc-sre); phản hồi của cộng đồng Postgres cho bài Uber 2016; UUIDv7/ULID; Netflix active-active multi-region (2013); Twitter timeline fan-out; resharding một tenant khổng lồ; ngưỡng build vs buy; 2PC/XA trong production; postmortem mất dữ liệu thật (GitLab 2017); cách chọn set point/tốc độ lùi cho backpressure (chờ Canva phần 2); phối hợp load shedding giữa nhiều hệ khác team (Atlassian/Salesforce 2026 trả lời phần trong một hệ); outbox pattern (Wix 2020 chỉ có Kafka transaction; Grammarly 2023 chỉ nhắc tên); MTTA/MTTR trước-sau khi đổi quy trình on-call và ngưỡng chuyển sang team tự trực (xu-ly-su-co: Monzo ~100–150 engineer; Booking 2019 trả lời theo hướng chọn theo độ quan trọng từng hệ, Netflix 2020 kết hợp; vẫn thiếu số liệu MTTA/MTTR cho thay đổi quy trình; Meta 2025 DrP có MTTR giảm 20–80% nhưng cho công cụ chẩn đoán, tự đo); cơ chế "đóng băng automation" khi tín hiệu bất thường diện rộng (tu-dong-hoa; Twitter 2023 trả lời phần "chặn khi đã tuyên bố sự cố", còn thiếu phần tự phát hiện).
5. **WhatsApp vẫn chỉ có 1 nguồn:** cả sheet chỉ có đúng bài đã ingest; cần nguồn ngoài sheet (hỏi user trước). Các công ty khác có 1 nguồn: xem `grep -l "^sources: 1$" wiki/companies/*.md`.

## 5. Checklist mỗi đợt ingest

1. Chọn bài → tải: bài trong sheet thì thêm `url_slug` + `crawl.py --mapped` (chạy nền), hoặc dùng `fetch_urls.py` cho nhanh; bài bị chặn thì đọc bằng trình duyệt.
2. Kiểm tra chất lượng `raw/`: kích thước, đoạn mở đầu (trang mục lục, bài bị cắt, paywall). Tìm năm thật (mục 3), đổi slug nếu năm sai (đổi tên `raw/`, sửa `mapping.json`).
3. Viết `wiki/sources/<slug>.md` theo template; số liệu kèm năm; ý kiến riêng ghi "theo X"; dòng `>` đầu trang cho series hoặc nguồn đặc biệt.
4. Chèn mốc vào concept bằng `insert_concept_entries.py`; tạo concept mới nếu đủ nguồn (rồi `tag_concept.py`); cập nhật Quy tắc và Câu hỏi mở nếu nguồn mới trả lời được.
5. Thêm block công ty/mốc vào `build_companies.py` (trước vòng `for slug, ...`), chạy nó.
6. `build_index.py` → `check_sync.py --fix-mapping` → cập nhật `wiki/overview.md` (số nguồn/công ty, mẫu mới, thứ tự đọc) → append `wiki/log.md` → cập nhật mục 1 và 4 của file này.
