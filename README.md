# Engineering Blog Wiki (pilot)

LLM Wiki theo kiểu Karpathy cho dataset engineering blog. Pilot: 29 bài chọn lọc.

- Mở thư mục này bằng Obsidian (vault) → bắt đầu từ `wiki/index.md` hoặc `wiki/overview.md`.
- Dùng với Claude Code: `cd` vào đây, `CLAUDE.md` là schema/quy trình (ingest · query · lint).
- Lấy toàn văn: `python3 -m venv .venv && .venv/bin/pip install trafilatura openpyxl && .venv/bin/python tools/crawl.py <file.xlsx> --sheet "Bài chọn lọc"` (macOS chặn `pip install` toàn hệ thống). Tải lại vài bài: `--only slug1,slug2 --force`.
- `tools/build_sources.py` chỉ dùng khởi tạo lần đầu (ghi đè raw/ và wiki/); đã có khoá `--force`.
- Sau mỗi lần ingest: `python tools/build_index.py` (sinh index + lint link).
- Bài mới từ "Roadmap đọc": thêm `url → slug` vào `tools/mapping.json` (`url_slug`) rồi `crawl.py --sheet "Roadmap đọc" --mapped`.
- Trang company sinh bằng `python3 tools/build_companies.py`; index + lint bằng `python3 tools/build_index.py`.
- Làm tiếp từ session trước: xem `HANDOFF.md`.

## License

Mã nguồn (`tools/`), nội dung wiki (`wiki/`) và tài liệu của repo: [MIT](LICENSE).

**Ngoại lệ:** `raw/` chứa nội dung trích/crawl từ engineering blog của các công ty; bản quyền thuộc tác giả gốc, **không** nằm trong phạm vi MIT. Link bài gốc ghi trong frontmatter `url` của từng trang `wiki/sources/`.
