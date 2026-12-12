---
type: "source"
company: "Grab"
year: 2026
year_note: "Ngày đăng 2026-03-12 theo sheet 'Thu thập thủ công'; dự án làm năm 2025 (bài viết \"This year (2025)\")."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://engineering.grab.com/r8-optimization-at-scale-with-ai-assisted-debugging"
tags: "Android, R8 optimization, ANR, obfuscation, MCP server, APK decompile, glab CLI, parallel MR, E2E test, Grab Early Access, Mainframer, keep rule"
concepts: ["coding-agent-trong-engineering", "deploy-va-release-an-toan", "kien-truc-frontend"]
fulltext: true
---
# Enabling R8 optimization at scale with AI-assisted debugging

**[[grab]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.grab.com/r8-optimization-at-scale-with-ai-assisted-debugging)

> Số liệu là theo Grab (2025–2026).

## Bối cảnh
- Từ 2024 tỉ lệ ANR của app Android tăng khắp nơi, không gắn với module nào, tương quan với memory pressure (lúc GC), luồng nhiều quảng cáo và layout lồng Compose với XML. R8 optimization (inline, merge class, devirtualize...) là cách được khuyến nghị cho app nhiều Compose.
- App hơn 9 triệu dòng code, hơn 100 engineer. Grab đã thử bật R8 optimization trong sáu năm; năm 2022 tới được bản early access thì dừng vì lỗi build không deterministic của R8.
- Ba trở ngại: debug chậm (code bị obfuscate và biến đổi, chỉ một engineer dẫn dự án), không test hết được (bật lên thì phần lớn tính năng hỏng; code 10 năm có reflection, SDK), feedback chậm (laptop không build nổi, mỗi build CI tới 2 giờ).

## Thay đổi chính
- **MCP tool bỏ phần reverse engineering làm tay:** tự decompile APK, deobfuscate stack trace, lấy đoạn code decompile của class/method liên quan.
- **AI mở nhiều MR song song thay vì thử từng cách một:**
  1. E2E test, QA hoặc crash report phát hiện lỗi runtime.
  2. MCP tool decompile và trả context; engineer cùng AI phân tích, ghi ra vài hướng sửa.
  3. AI dùng `glab` CLI mở một MR cho mỗi hướng, mỗi MR kích một build CI.
  4. Một file Markdown làm source of truth cho cuộc điều tra (root cause, test case, branch, trạng thái build).
  5. AI tải APK từ CI, cài qua ADB; engineer test tay, chưa xong thì quay lại bước 2.
- **Validate theo rủi ro, sửa theo pattern:** lỗi R8 thường cùng gốc (reflection, parser, nạp class động), nên sửa một chỗ rồi tìm cùng pattern khắp codebase và mở ticket cho đội sở hữu. Thứ tự: E2E (lúc đầu fail hết) → QA smoke test → bật trong build QA hằng ngày → regression vài tuần song song GEA (kênh nội bộ) kéo dài 2 tuần.
- **Rút feedback loop:** một EC2 mạnh chạy Mainframer cho build R8 từ máy local (2 giờ xuống khoảng 1 giờ); build QA đặt `debuggable = false` để R8 tối ưu giống production mà vẫn trỏ staging.

## Vì sao
- Debug: các việc decompile, deobfuscate, gom context từ nhiều giờ xuống vài phút; nhiều MR song song tránh chờ 2 giờ cho mỗi cách thử. Engineer giữ quyết định chọn hướng.
- Test: nhờ sửa theo pattern, các đội chỉ phải sửa chỗ được chỉ ra chứ không phải tự regression toàn bộ. GEA có một lỗi R8; production có một lỗi lọt, đã được phát hiện và mở ticket nhưng đội sửa sót một chỗ.
- Kết quả sau khoảng 10 tuần, một engineer dẫn: ANR giảm khoảng 25%, download size giảm 16%, startup nhanh gần 27% (khoảng 12% từ R8, phần còn lại nhờ sửa Baseline/Startup Profile vốn cài sai). Lỗi build không deterministic năm 2022 có vẻ đã được đội R8 sửa.
- Unit test (chạy trên JVM) và UI test với R8 (test chạy trên Bazel) không dùng được để kiểm R8.

## Bài học cho SWE
- Khi mỗi lần thử mất hàng giờ build thì để AI mở song song nhiều nhánh cho các hướng sửa và theo dõi trong một file ghi chép, vì Grab chỉ phải chờ một vòng build thay vì một vòng cho mỗi hướng.
- Khi một thay đổi toàn app không test hết được thì tìm root cause chung, quét cùng pattern rồi giao đội sở hữu sửa, vì nhờ đó các đội chỉ phải sửa chứ không phải tự test toàn bộ.

## Liên quan
- [[coding-agent-trong-engineering]] · [[deploy-va-release-an-toan]] · [[kien-truc-frontend]]
- [[grab-2026-agent-giam-firefighting]] (cùng năm, agent cho việc vận hành của đội)
