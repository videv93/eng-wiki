---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-08-31 (trong URL), lúc phát hành Zstandard 1.0. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2016/08/31/core-infra/smaller-and-faster-data-compression-with-zstandard/"
tags: "Zstandard, zstd, Compression, zlib, Deflate, gzip, lz4, xz, Finite State Entropy, ANS, Huff0, Branchless, Dictionary compression"
concepts: ["chi-phi-ha-tang", "compression"]
fulltext: true
---
# Smaller and faster data compression with Zstandard (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2016/08/31/core-infra/smaller-and-faster-data-compression-with-zstandard/)

> Số liệu là "theo Facebook", năm 2016, đo trên Silesia corpus bằng lzbench (in-memory) và CLI trên ramdisk, một server Intel E5-2678 v3. Bài công bố Zstandard 1.0; phần giữ lại là các quyết định thiết kế format.

## Bối cảnh
- Deflate (lõi của zlib, gzip, Zip) cân bằng tốc độ và kích thước suốt hai chục năm. Các thuật toán sau nó thường chỉ hơn ở một mặt: lz4 nhanh nhưng nén kém, xz nén sâu nhưng chậm.
- Ràng buộc của Deflate đến từ phần cứng đầu thập niên 90: window chỉ 32 KB, entropy coder Huffman không thể dùng dưới 1 bit cho mỗi symbol, và format không tính đến pipeline CPU hiện đại.

## Thay đổi chính
Zstandard giữ vai "nén đa dụng" như zlib nhưng thiết kế lại format cho CPU và bộ nhớ hiện tại:
1. **Window không có giới hạn cứng** trong format; các level thấp dùng 1 MB trở xuống, khuyến nghị giới hạn 8 MB để bên nhận có bộ nhớ hạn chế vẫn giải được.
2. **Dữ liệu tách thành nhiều stream song song**, để decoder Huff0 giải nhiều symbol cùng lúc trên một core nhờ nhiều ALU; lợi ích này cộng dồn với multi-threading.
3. **Format thân thiện với code branchless** trong vòng lặp nóng: đọc bit-stream bằng phép dịch và mask thay cho vòng `while`, vì một lần branch misprediction gây pipeline flush tốn hơn cả phần việc làm thừa.
4. **Entropy stage dùng Finite State Entropy** (dựa trên ANS): chính xác gần như arithmetic coding nhưng chỉ cần cộng, tra bảng và dịch bit, nên nhanh ngang Huffman.
5. **Repcode modeling** cho dữ liệu có cấu trúc lặp gần giống nhau, thứ zlib không có.
6. **Dictionary compression**: `zstd --train` tạo dictionary dùng chung trước cho dữ liệu nhỏ như JSON vài trăm byte hay page database vài KB.

## Vì sao
- Nén dựa trên việc đoán phần sau từ phần trước. Dữ liệu nhỏ không có đủ "phần trước", nên dictionary chia sẻ trước đóng vai lịch sử mồi. Ví dụ trong bài: 1.000 bản ghi user GitHub (khoảng 850 KB) nén từng file còn hơn 300 KB; có dictionary còn 122 KB, ratio từ 2,8x lên 6,9x.
- Với database trên flash, IOPS cao nhưng dung lượng ít hơn thời ổ cứng, và mỗi vùng flash chỉ chịu được số lần ghi hữu hạn; ghi ít byte hơn nghĩa là nhiều dữ liệu hơn mỗi server và ổ mòn chậm hơn.
- Có 22 level (zlib có 9), nên một thuật toán phủ được từ gần lz4 tới gần xz. So với zlib: cùng ratio nén nhanh hơn khoảng 3–5 lần; cùng tốc độ nhỏ hơn 10–15%; giải nén gần gấp đôi (khoảng 550 so với 270 MB/s trên Silesia), CLI hơn 3 lần.
- Bài chia ca dùng theo số lần giải nén: nhiều lần (social graph đọc liên tục, warehouse), một lần (response gửi qua network, mobile), có thể không bao giờ (backup, log).

## Bài học cho SWE
- Khi chọn compression, đo trên chính dữ liệu và bottleneck của mình (network, đĩa hay dung lượng) rồi chọn level, vì không có level đúng cho mọi ca; Facebook dùng mặc định level 3, 6–9 khi muốn cân bằng, 20+ khi chỉ quan tâm kích thước.
- Khi nén nhiều message nhỏ giống nhau, train một dictionary dùng chung, vì nén riêng từng message không có đủ ngữ cảnh.
- Cái giá theo bài: level cao đổi tốc độ nén lấy kích thước, và dictionary trong database đang chạy cần sửa database đáng kể. Bài không nêu số liệu dùng Zstandard trong production của Facebook.

## Liên quan
- [[chi-phi-ha-tang]]
- [[compression]]
- [[meta-2016-myrocks]] · [[meta-2013-rocksdb]] · [[meta-2015-cold-storage]]
