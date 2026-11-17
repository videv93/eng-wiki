---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-05-30 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Tổ chức & quy trình"
url: "https://engineering.fb.com/2013/05/30/core-infra/watchman-faster-builds-with-large-source-trees/"
tags: "Watchman, Incremental build, File watching, Filesystem cache, Build time"
concepts: ["ci-va-build-quy-mo-lon"]
fulltext: true
---
# Watchman: Faster builds with large source trees (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2013/05/30/core-infra/watchman-faster-builds-with-large-source-trees/)

> Số liệu là theo Facebook, 2013. Watchman sau đó được Mercurial dùng: [[meta-2014-scaling-mercurial]].

## Bối cảnh
- Code PHP và asset qua nhiều bước build (tìm class, sprite ảnh, đóng gói CSS/JavaScript), nhiều bước cần cho môi trường dev.
- Duyệt cả cây source đã tốn kém; cold filesystem cache thì phải chờ lâu.

## Thay đổi chính
- Chuyển các bước build sang **incremental**: chỉ xử lý phần thay đổi từ lần chạy trước.
- **Watchman**, một service giữ view riêng của filesystem, trả ngay danh sách file đổi hoặc xoá từ lần query trước và chạy script khi thấy thay đổi; open source. Build chạy ngay khi engineer sửa file.

## Vì sao
- Làm thành service để nhiều dự án dùng chung thay vì mỗi dự án tự làm. Kết quả: build time p50 của user tương tác giảm 60%; p95 chưa đạt mục tiêu.

## Bài học cho SWE
- Khi nhiều tool cùng cần biết file nào đổi trong một cây lớn, làm một service theo dõi filesystem dùng chung, vì mỗi tool tự duyệt cây sẽ lặp chi phí.

## Liên quan
- [[ci-va-build-quy-mo-lon]]
- [[meta-2014-scaling-mercurial]] · [[meta-2013-buck-android-build]]
