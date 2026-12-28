---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-09-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2021/09/13/core-infra/superpack/"
tags: "Superpack, Compression, App size, Dex bytecode, ARM machine code, Hermes bytecode, LZ parsing, Entropy coding, ANS, SMT solver, OCaml, Asymmetric compression"
concepts: ["chi-phi-ha-tang", "kien-truc-frontend", "compression"]
fulltext: true
---
# Superpack: Pushing the limits of compression in Facebook's mobile apps (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2021/09/13/core-infra/superpack/)

> Theo Facebook, 2021. Số liệu là theo bài.

## Bối cảnh
- Mỗi ngày developer check in lượng code lớn, mỗi dòng thêm vào app người dùng tải về; nếu không kiểm soát, app phình tới mức thời gian tải không chấp nhận được. Nén là một cách giữ app nhỏ, nên cũng giảm bandwidth cho hàng tỉ user.
- Deflate của Zip và LZMA của Xz làm tốt với dữ liệu nguyên khối nhưng, theo bài, không theo kịp tốc độ tăng trưởng của app.

## Thay đổi chính
Superpack là compressor kết hợp kỹ thuật compiler và nén dữ liệu, nhắm vào code (Dex bytecode của Android, mã máy ARM, Hermes bytecode) và dữ liệu có cấu trúc (2021):
1. Coi dữ liệu như đầu ra của một chương trình nhỏ (ý từ độ phức tạp Kolmogorov) và dùng parsing, code generation và SMT solver (Z3) để tìm cách biểu diễn ngắn.
2. LZ parsing tốt hơn: nhóm dữ liệu theo kiểu AST (opcode, thanh ghi tách khỏi immediate), nên chuỗi lặp dài hơn (ví dụ từ 2 lên 4 instruction) và khoảng cách tới lần xuất hiện trước ngắn hơn (từ 2 xuống 0), nên pointer nhỏ hơn. Hierarchical compression quyết định lúc nào nên tách luồng, lúc nào để nguyên.
3. Entropy coding tốt hơn: có ANS coder và kiến trúc cắm module; dùng context rút từ cấu trúc code, ví dụ opcode (BL hay B) làm context cho trường địa chỉ giảm số bit mỗi địa chỉ từ khoảng 3 xuống khoảng 2 trong ví dụ minh hoạ.
4. Dữ liệu không có cấu trúc (như Dex reference) được biến thành chương trình nhỏ (lưu giá trị gần nhất trong một thanh ghi logic, phát phần còn lại dưới dạng delta); khi giải nén thì interpret chương trình đó. Việc nén chuyển thành bài toán register allocation.
5. Kiến trúc kiểu hệ điều hành: kernel (cấp phát memory theo trang, file, archive, thao tác instruction), lớp compiler với mỗi format là một driver cắm vào, và lớp nén cắm module (compressor riêng hoặc Xz, Zstd, Brotli). Nén viết bằng OCaml (thao tác cấu trúc compiler, giao tiếp SMT solver), giải nén viết bằng C vì nhạy với tham số CPU như L1 cache.

Kết quả: trong hai năm gần bài, Superpack giữ mức tăng kích thước app do developer ở mức thấp; tiết kiệm trung bình hơn 20% so với Zip mặc định của Android; dùng trong Facebook, Instagram, WhatsApp và Messenger.

## Vì sao
- Biết cấu trúc ngữ nghĩa của code cho phép gom dữ liệu tương quan, cho LZ parsing tìm chuỗi lặp dài hơn và entropy coder dự đoán tốt hơn, điều một compressor chung không có.
- Superpack là compressor bất đối xứng: giải nén nhanh còn nén có thể chậm, phù hợp với việc đóng gói app một lần và giải nén trên mọi thiết bị.

## Cái giá
Tốc độ nén chưa đuổi kịp tốc độ truyền nên không làm streaming compression. Chưa nhắm tới ảnh, video, âm thanh. Trên Android, nén mạnh có thể tăng chỗ chiếm disk và kích thước bản cập nhật: Android phân phối update dưới dạng delta, nhưng tool diff hiện tại không đọc được archive Superpack nên delta lớn hơn. Superpack chỉ dành cho engineer nội bộ và mới triển khai trên Android.

## Bài học cho SWE
- Khi dữ liệu cần nén là code hoặc dữ liệu có cấu trúc thì tách theo cấu trúc (AST, opcode) trước khi nén (vì chuỗi lặp dài hơn và entropy thấp hơn so với nén cả khối).
- Khi tối ưu kích thước phát hành thì kiểm tra tác động lên update delta (vì nén mạnh có thể phá khả năng tạo delta nhỏ).

## Liên quan
- [[compression]]
- [[chi-phi-ha-tang]] · [[kien-truc-frontend]]
- [[meta-2016-zstandard]] · [[meta-2016-keyframes-animations]]
