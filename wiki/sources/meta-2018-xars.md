---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-07-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2018/07/13/data-infrastructure/xars-a-more-efficient-open-source-system-for-self-contained-executables/"
tags: "XAR, PAR, PEX, squashfs, FUSE, Self-contained executable, Python, Zstandard, Cold start, Hermetic binary"
concepts: ["quan-ly-fleet-va-migrate-code", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# XAR: executable tự chứa, mount thay vì giải nén (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/07/13/data-infrastructure/xars-a-more-efficient-open-source-system-for-self-contained-executables/)

> Theo Facebook, 2018. Số liệu là theo bài. Bài liên quan: [[meta-2016-zstandard]]; XAR ở công ty khác: [[janestreet-2023-python-xar]].

## Bối cảnh
- Phân phối phần mềm tới hàng nghìn máy cấu hình khác nhau cần chọn đúng thư viện và dữ liệu cho từng máy. Binary C++ link tĩnh giải quyết được; Python, JavaScript, Lua thì phải đặt source và data vào một executable, không phụ thuộc module cài trên hệ điều hành.
- Giải pháp đầu là PAR (Python archive): mỗi lần chạy giải nén vào thư mục tạm, chạy rồi thoát. Theo bài, cách này giải nén lặp lại và để lại hàng trăm MB file phải dọn. PAR sau đó được cải tiến giống PEX (giải nén một lần, tái dùng, chia sẻ file chung); sau nhiều năm tối ưu, Facebook chọn cách khác: XAR.

## Thay đổi chính
XAR là file squashfs hơi sửa, tự mount khi chạy và unmount sau khi idle:
1. File mở đầu bằng preamble 4 KB là shebang trỏ tới helper `xarexec_fuse`.
2. Helper mount file XAR nếu chưa mount, rồi chạy script bên trong.
3. `squashfuse_ll` (FUSE filesystem, không cần root, chạy được trên macOS) làm squashfs trông như thư mục thường, và tự unmount khi không ai truy cập.
4. squashfs hỗ trợ Zstandard nên nén tốt hơn và giải nén nhanh hơn zip dùng zlib.

Các lần chạy dùng chung một mount point, kernel cache dữ liệu. XAR không riêng cho Python: dùng được cho Node.js, Lua và gói nhiều executable C++.

## Vì sao
- Chỉ phần cần dùng được decompress theo yêu cầu, nên theo bài overhead ở production gần bằng không và start nhanh hơn vì không ghi nội dung ra đĩa.
- Nhiều module chạy được hơn vì thấy thư mục thường (với `zipimport` có module hỏng).
- Benchmark so PEX, XAR và cài native: XAR nhỏ hơn và start nhanh hơn, lợi nhất với script ngắn như thu thập dữ liệu trên web server. Bài không nêu số cụ thể.
- Cái giá: cần FUSE và mount point `/mnt/xarfuse`; trên Ubuntu 18.04 lúc đó phải tự build squashfuse vì bản có sẵn thiếu `squashfuse_ll`.

## Bài học cho SWE
- Khi tool Python/Node phân phối tới nhiều máy mà mỗi lần chạy phải giải nén thì đóng gói thành squashfs mount theo yêu cầu (vì chỉ đọc phần cần dùng và cache dùng chung giữa các lần chạy).

## Liên quan
- [[quan-ly-fleet-va-migrate-code]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2016-zstandard]] · [[janestreet-2023-python-xar]]
