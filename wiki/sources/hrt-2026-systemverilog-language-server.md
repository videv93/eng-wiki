---
type: "source"
company: "Hudson River Trading"
year: 2026
year_note: "Ngày đăng 2026-03-03 (published_time trong bản Wayback 2026); slang-server làm trong chương trình Surge năm trước đó. Ngoài sheet; lấy toàn văn qua Wayback 2026 vì Cloudflare chặn."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://www.hudsonrivertrading.com/hrtbeat/designing-a-systemverilog-language-server/"
tags: "SystemVerilog, FPGA, ASIC, language server protocol, Slang, slang-server, elaboration, indexer, lock contention, SourceManager, string interning, Verilator, cocotb, proprietary simulator, open source hardware tooling, Surge"
concepts: ["ci-va-build-quy-mo-lon", "he-thong-do-tre-thap"]
fulltext: true
---
# Designing a SystemVerilog Language Server

**[[hudson-river-trading]] · 2026 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://www.hudsonrivertrading.com/hrtbeat/designing-a-systemverilog-language-server/)

## Bối cảnh
- HRT dùng FPGA và **ASIC** để đạt latency và throughput CPU không với tới, logic viết bằng SystemVerilog.
- Công cụ phần cứng phần lớn đắt và đóng: license simulator ít nên CI gần như bất khả; không có linter, formatter, language server miễn phí phổ biến; mỗi công cụ thương mại chấp nhận cấu trúc ngôn ngữ khác nhau, phải dùng macro theo công cụ.
- Hướng của HRT (tiếp từ [[hrt-2021-verify-custom-hardware]]): sửa lỗi và cải tiến Verilator, bảo trì cocotb, tăng độ tương đương giữa Verilator và simulator thương mại để **cùng một test chạy trên cả hai**, chuyển bằng một cờ dòng lệnh. Verilator chạy hàng nghìn test song song trong CI; simulator thương mại (incremental build nhanh hơn) để debug nhanh.

## Thay đổi chính
- Kỹ sư phải tìm khai báo bằng tay khi đọc code phần cứng. Tác giả bắt đầu bằng đóng góp vào extension VS Code phổ biến nhất: thêm lint bằng **Slang** (frontend SystemVerilog do Mike Popoloski của HRT viết; theo bộ test ChipsAlliance là nhanh và tuân chuẩn nhất), goto-definition xuyên file, completion. Parser của extension thành giới hạn.
- Viết **slang-server**, language server dựa trên Slang, dùng được với mọi editor, trong chương trình **Surge** (nhóm kỹ sư tự lập để làm dự án mới; đội FPGA và Slang cũng ra đời từ Surge), rồi open source.
- Slang chạy hai pha: parsing (lexing, preprocessing, parsing ra cây cú pháp) và **elaboration** (tính tham số, nối instance thành thiết kế, kiểm mỗi lần tham số hoá, ra symbol).
- **Tối ưu indexer** (chạy lúc mở editor, quét workspace để map tên module → file):
  1. Mỗi thread một `SourceManager` trên stack thay cho source manager toàn cục có lock (vốn để tránh đọc file hai lần trong linter, vô ích khi mỗi file chỉ index một lần).
  2. `unordered_map` với giá trị `SmallVector` thay cho `multimap` (lookup log n).
  3. **Intern** đường dẫn file thành id, chỉ hash và lưu một lần.
  4. Duyệt thư mục kèm danh sách bỏ qua thay cho glob.
- Kết quả: nhanh khoảng 10 lần, còn khoảng 4 lần sau khi thêm tham chiếu cho goto-references. Repo SystemVerilog open source lớn nhất (OpenTitan, 45 MB, 3.955 file) index trong 0,41 s trên M1 (0,13 s duyệt, 0,28 s parse).

## Vì sao
- Theo HRT, đầu tư cho năng suất developer là lý do họ giao dịch trên hơn 200 thị trường với khoảng 1.150 người (2026). Open source để dự án có thêm người kiểm và đóng góp.

## Bài học cho SWE
- Tối ưu dành cho workload này (cache dùng chung, lock) có thể là gánh nặng cho workload khác (index độc lập từng file).
- Muốn đưa phát triển phần cứng vào chung quy trình phần mềm thì phải có công cụ mở ở mọi tầng: simulator, test, editor.

## Liên quan
- [[hrt-2021-verify-custom-hardware]] · [[hrt-2023-dependency-graph-python]] (cùng hướng công cụ năng suất)
- [[ci-va-build-quy-mo-lon]] · [[he-thong-do-tre-thap]]
