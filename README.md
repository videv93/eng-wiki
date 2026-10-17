# Engineering Blog Wiki

Hệ thống của các công ty công nghệ **tiến hoá từ đơn giản đến phức tạp** như thế nào, kể lại theo trục thời gian từ engineering blog của chính họ.

**206 bài nguồn · 80 công ty · 20 concept · 1999–2026.** Tất cả bằng tiếng Việt, giữ nguyên thuật ngữ kỹ thuật tiếng Anh. Mỗi nhận định đều dẫn về bài gốc.

## Bắt đầu trong 5 phút

1. Đọc [**Lộ trình tổng**](wiki/overview.md): 4 giai đoạn (Khởi đầu → Tăng trưởng → Quy mô lớn → Điều chỉnh), mỗi giai đoạn trỏ tới concept tương ứng.
2. Chọn **một concept** bạn đang gặp ở công việc (bảng bên dưới) và đọc mục "Diễn tiến theo thời gian": cùng một bài toán, các công ty giải ra sao qua từng năm.
3. Chọn **một công ty** và đọc mục "Mạch tiến hoá" + Timeline. Nên bắt đầu với [Discord](wiki/companies/discord.md) (MongoDB → Cassandra → ScyllaDB, cùng một bài toán qua 6 năm).
4. Cần chi tiết thì mở trang source: mỗi trang tóm tắt một bài theo Bối cảnh · Thay đổi chính · Vì sao · Bài học cho SWE, kèm link bài gốc.

Mục lục đầy đủ: [wiki/index.md](wiki/index.md).

## Ba cách đọc

| Bạn muốn… | Đọc theo | Bắt đầu từ |
|---|---|---|
| Hiểu bức tranh lớn: hệ thống lớn lên theo thứ tự nào | Giai đoạn | [overview.md](wiki/overview.md) |
| Giải một bài toán cụ thể (cache, shard, failover…) | Concept | Bảng concept bên dưới |
| Học từ câu chuyện của một công ty | Công ty | [index.md → Companies](wiki/index.md#companies) |

## 20 concept, xếp theo giai đoạn

Số trong ngoặc là số bài nguồn được dẫn trong trang.

**Giai đoạn 1–2: một database không còn đủ**
- [Sinh ID phân tán](wiki/concepts/sinh-id-phan-tan.md) (7)
- [Scale dọc trước khi scale ngang](wiki/concepts/scale-doc-truoc.md) (17)
- [Cache và invalidation](wiki/concepts/cache-va-invalidation.md) (23)
- [Sharding và tách database](wiki/concepts/sharding-va-tach-database.md) (31)
- [Chọn database theo workload](wiki/concepts/chon-database-theo-workload.md) (37)
- [Hot partition và thundering herd](wiki/concepts/hot-partition-va-thundering-herd.md) (43)

**Giai đoạn 3: nhiều service, nhiều team, nhiều vùng**
- Kiến trúc và tổ chức: [Monolith và microservices](wiki/concepts/monolith-va-microservices.md) (25) · [Nền tảng nội bộ cho service](wiki/concepts/nen-tang-noi-bo-cho-service.md) (44) · [Đổi ngôn ngữ và runtime](wiki/concepts/doi-ngon-ngu-va-runtime.md) (13) · [Chi phí hạ tầng, build vs buy](wiki/concepts/chi-phi-ha-tang.md) (31)
- Dữ liệu giữa các service: [Event-driven và message queue](wiki/concepts/event-driven-va-message-queue.md) (34) · [Giao dịch phân tán](wiki/concepts/giao-dich-phan-tan.md) (11) · [Realtime và fan-out](wiki/concepts/realtime-va-fan-out.md) (17) · [Migration không downtime](wiki/concepts/migration-khong-downtime.md) (48)
- Độ tin cậy và vận hành: [Failover và replica](wiki/concepts/failover-va-replica.md) (21) · [Độ tin cậy và multi-region](wiki/concepts/do-tin-cay-va-multi-region.md) (40) · [Load shedding và backpressure](wiki/concepts/load-shedding-va-backpressure.md) (22) · [Deploy và release an toàn](wiki/concepts/deploy-va-release-an-toan.md) (27) · [Tự động hoá vận hành](wiki/concepts/tu-dong-hoa-van-hanh.md) (27) · [Sự cố và postmortem](wiki/concepts/su-co-va-postmortem.md) (39)

**Giai đoạn 4: điều chỉnh.** Không có concept riêng; xem cuối [overview.md](wiki/overview.md): Segment gom microservice về một, Uber gom 2.200 service thành 70 domain, Discord bỏ Cassandra, Twitter và Etsy thay sharding tự xây bằng Vitess.

### Lộ trình gợi ý theo mục đích
- **Chuẩn bị system design:** sinh ID → cache → sharding → hot partition → realtime/fan-out → event-driven → giao dịch phân tán.
- **Làm SRE / vận hành:** failover → multi-region → load shedding → deploy an toàn → tự động hoá → postmortem.
- **Tech lead quyết định kiến trúc:** monolith vs microservices → nền tảng nội bộ → đổi ngôn ngữ → chi phí hạ tầng → migration không downtime.

## Công ty có câu chuyện dài

[Discord](wiki/companies/discord.md) · [Twitter](wiki/companies/twitter.md) · [Uber](wiki/companies/uber.md) · [Instagram](wiki/companies/instagram.md) · [Shopify](wiki/companies/shopify.md) · [Grab](wiki/companies/grab.md) · [Figma](wiki/companies/figma.md) · [Slack](wiki/companies/slack.md) · [GitHub](wiki/companies/github.md)

## Đọc bằng gì

- **Obsidian (khuyên dùng):** mở thư mục repo làm vault. Wikilink `[[slug]]` bấm được, có graph view và backlink.
- **Trên GitHub:** link trong README này bấm được, nhưng wikilink `[[slug]]` bên trong các trang **không** thành link. Slug chính là tên file: nhấn `t` trong repo rồi gõ slug để mở (ví dụ `discord-2017-billions-messages`).
- **Hỏi đáp với Claude Code:** `cd` vào repo rồi đặt câu hỏi; `CLAUDE.md` mô tả cách tra wiki và dẫn nguồn.

Quy ước khi đọc: slug nguồn có dạng `<công-ty>-<năm>-<mô-tả>`; số liệu luôn kèm năm; ý kiến riêng của một công ty được ghi "theo X"; chỗ các nguồn mâu thuẫn nằm ở mục "Câu hỏi mở" cuối mỗi concept.

## Bảo trì wiki

Schema và quy trình (ingest · query · lint) ở [CLAUDE.md](CLAUDE.md); hiện trạng và việc tiếp theo ở [HANDOFF.md](HANDOFF.md).

- Lấy toàn văn: `python3 -m venv .venv && .venv/bin/pip install trafilatura openpyxl && .venv/bin/python tools/crawl.py <file.xlsx> --sheet "Bài chọn lọc"` (macOS chặn `pip install` toàn hệ thống). Tải lại vài bài: `--only slug1,slug2 --force`.
- `tools/build_sources.py` chỉ dùng khởi tạo lần đầu (ghi đè raw/ và wiki/); đã có khoá `--force`.
- Bài mới từ "Roadmap đọc": thêm `url → slug` vào `tools/mapping.json` (`url_slug`) rồi `crawl.py --sheet "Roadmap đọc" --mapped`.
- Sau mỗi lần ingest: trang company sinh bằng `python3 tools/build_companies.py`; index + lint link bằng `python3 tools/build_index.py`.

## License

Mã nguồn (`tools/`), nội dung wiki (`wiki/`) và tài liệu của repo: [MIT](LICENSE).

**Ngoại lệ:** `raw/` chứa nội dung trích/crawl từ engineering blog của các công ty; bản quyền thuộc tác giả gốc, **không** nằm trong phạm vi MIT. Link bài gốc ghi trong frontmatter `url` của từng trang `wiki/sources/`.
