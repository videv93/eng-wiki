---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-03-02 (trong URL), lúc bắt đầu rollout bản iOS mới; dự án công bố ở F8 2019. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://engineering.fb.com/2020/03/02/data-infrastructure/messenger/"
tags: "Project LightSpeed, Messenger, iOS, Rewrite, SQLite, MSYS, Stored procedure, Sync, Server broker, Binary size, Size budget, Native UI"
concepts: ["kien-truc-frontend", "embedded-database-va-local-first"]
fulltext: true
---
# Project LightSpeed: Rewriting the Messenger codebase for a faster, smaller, and simpler messaging app (2020)

**[[meta]] · 2020 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2020/03/02/data-infrastructure/messenger/)

> Số liệu là "theo Facebook", năm 2020; tốc độ khởi động là theo test nội bộ trên dữ liệu production.

## Bối cảnh
- Messenger thành app riêng năm 2011 với mục tiêu nhiều feature nhất có thể (payments, camera effects, Stories, video chat). Lúc đỉnh, binary iOS hơn 130 MB, core code hơn 1,7 triệu dòng, cold start chậm nhất là trên máy cũ.
- Cách dễ nhất để app nhỏ lại là cắt feature, nhưng Facebook muốn giữ các feature dùng nhiều (gọi video nhóm). Sửa vài phần code cũng không đủ. Theo bài, viết lại toàn bộ thường tốn công mà lợi rất ít; ở đây prototype sớm cho thấy lợi lớn, nên Facebook làm.

## Thay đổi chính
Viết lại client core và server framework theo bốn nguyên tắc:
1. **Dùng OS:** rendering, transcoding, threading, logging, JSON và UI framework lấy từ OS thay vì tự dựng abstraction; logic cross-platform (kể cả networking riêng của Facebook) nằm trong một extension viết bằng C.
2. **Dùng lại UI:** trước có hơn 40 màn hình contact list khác nhau chút ít; giờ là một template động, database chứa chỉ dẫn hiển thị cho từng sub-feature.
3. **SQLite là hệ thống chung:** thay các cache in-memory và subsystem transaction riêng của từng feature, SQLite lo concurrency, cache, transaction; một schema chung cho mọi feature, SQLite được mở rộng thêm stored procedure. **MSYS** (library C) điều phối mọi truy cập database: queue thay đổi, task hoãn hoặc retry, sync, và ưu tiên task (tải danh sách tin trước cập nhật trạng thái đã đọc cũ).
4. **Đẩy lên server:** thay protocol và wire format riêng cho từng feature bằng một sync system chung do server định nghĩa logic; một **server broker** là gateway duy nhất giữa app và mọi feature phía server.

## Vì sao
- Mỗi feature tự lo dữ liệu thì cùng một bài toán bị giải lại nhiều lần. Ví dụ nhận một tin nhắn chạm vào bảng tin, snippet của thread, thời điểm sửa, xoá bản optimistic và task liên quan, giải mã; logic này nằm ở client cho từng feature làm runtime non-deterministic. Kiến trúc thống nhất cho phép tối ưu toàn cục thay vì từng feature.
- Facebook chọn tối ưu chỉ số toàn cục: kể cả khi giải pháp riêng nhanh hơn ở chỉ số cục bộ, vẫn dùng OS.
- Kết quả: core code giảm 84% (từ hơn 1,7 triệu xuống 360.000 dòng), binary còn một phần tư, khởi động nhanh gấp đôi. MSYS có 100% line coverage.
- Cái giá: dự án cần hơn 100 engineer. Để code không phình lại, mỗi feature có budget binary size đo bằng một hệ thống riêng, và đạt budget là tiêu chí nghiệm thu feature.

## Bài học cho SWE
- Khi nhiều feature trên client mỗi cái tự giữ cache và sync riêng, gom về một database và một lớp sync chung, vì logic phối hợp bị nhân bản theo feature là nguồn phức tạp và lỗi.
- Khi đã làm app nhỏ lại, đặt budget kích thước theo feature và đưa vào tiêu chí nghiệm thu, vì không có ràng buộc thì code sẽ phình lại.

## Liên quan
- [[kien-truc-frontend]]
- [[embedded-database-va-local-first]]
- [[meta-2014-messenger-mobile-first]] · [[meta-2018-messenger-storage]] · [[meta-2020-facebook-com-tech-stack]]
