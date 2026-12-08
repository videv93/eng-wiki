---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-05-14 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Tổ chức & quy trình"
url: "https://engineering.fb.com/2013/05/14/android/buck-how-we-build-android-apps-at-facebook/"
tags: "Buck, Android build, Ant, Library project, Fine-grained module, Declarative build rule"
concepts: ["ci-va-build-quy-mo-lon"]
fulltext: true
---
# Buck: How we build Android apps at Facebook (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2013/05/14/android/buck-how-we-build-android-apps-at-facebook/)

> Số liệu là theo Facebook, 2013. Thế hệ sau: [[meta-2023-buck2]].

## Bối cảnh
- Sau khi Android chuyển sang native (2012), code Java tăng vọt. Ant chậm; mỗi library project kéo theo `AndroidManifest.xml`, `build.xml`, `res/` lặp lại, nên engineer nhồi code vào module có sẵn.

## Thay đổi chính
- **Buck** (hackathon 7/2012, dùng chính thức 8/2012): module khai báo bằng build rule ngắn, khuyến khích module nhỏ; xoá hết `build.xml`.
- Mọi app Android build từ một codebase chung; dựng được app mẫu nhỏ cho từng tính năng.

## Vì sao
- Theo tác giả, có dependency chi tiết thì mới xử lý được build chậm. Ngay từ đầu Buck nhanh gấp đôi Ant: build từ 3 phút 40 giây xuống 1 phút 30 giây. Hiện có tương đương hơn 400 library project nhưng chỉ 51 manifest và 141 thư mục `res/`.

## Bài học cho SWE
- Khi engineer tránh tạo module mới, giảm chi phí khai báo module xuống gần bằng 0, vì boilerplate đẩy code vào module phình to.

## Liên quan
- [[ci-va-build-quy-mo-lon]]
- [[meta-2023-buck2]] · [[meta-2012-rebuilding-android-app]] · [[meta-2013-watchman]]
