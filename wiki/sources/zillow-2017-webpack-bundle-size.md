---
type: "source"
company: "Zillow"
year: 2017
year_note: "datePublished 2017-02-22 trong bản Wayback (2018); incident bundle tháng 12/2016. Ngoài sheet; tìm qua Wayback CDX của zillow.com/engineering/ và zillow.com/tech/."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.zillow.com/engineering/webpack-optimize-dependencies/"
tags: "Bundle size tracking, Splunk, build-breaking size limit, duplicate dependency versions, webpack-stats-duplicates, dependency policy, left-pad"
concepts: ["ci-va-build-quy-mo-lon", "kien-truc-frontend"]
fulltext: true
---
# Avoid webpack bloat: Optimize your dependencies

**[[zillow]] · 2017 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://www.zillow.com/engineering/webpack-optimize-dependencies/)

## Bối cảnh
- Mỗi dependency npm là một nguồn lỗi và bảo trì; thư viện phổ biến cũng phình dần (Moment.js 2,2 KB lúc 1.0 → hơn 20 KB gzip).

## Thay đổi chính
- **Mỗi lần push**, build tính kích thước bundle webpack và đẩy vào **Splunk** để xem xu hướng; mỗi app có **ngưỡng kích thước làm vỡ build**.
- Tháng 12/2016 ngưỡng bắt được một lần nhảy lớn: một module mới tách ra dùng lệch major version React, nên **hai bản React** cùng nằm trong bundle.
- Viết công cụ mã nguồn mở **webpack-stats-duplicates** (đọc `stats.json`, tìm package có nhiều version) cùng plugin gulp để **fail build khi có version trùng**; trường hợp ngoài tầm kiểm soát thì whitelist.
- Định kỳ soát dependency bằng webpack-visualizer: moment-timezone chiếm 10% một app nhưng chỉ dùng một chỗ, thay bằng hàm nhỏ.
- Team Mortgages đặt hai điều kiện cho mọi dependency: cho thứ không tầm thường và thư viện chuẩn không có; được bảo trì có trách nhiệm.

## Vì sao
- Kích thước bundle như entropy, không can thiệp thì chỉ tăng; ngưỡng trong CI biến nó thành lỗi build thay vì phát hiện muộn ở production ([[ci-va-build-quy-mo-lon]], [[kien-truc-frontend]]).

## Bài học cho SWE
- Theo dõi kích thước artifact theo từng commit và đặt ngưỡng làm vỡ build.
- Version trùng của cùng thư viện là nguồn phình phổ biến trong monorepo/multi-package; tự động phát hiện.

## Liên quan
- [[zillow-2017-tach-repo-static-all]] · [[zillow-2015-performance-budget]]
- [[ci-va-build-quy-mo-lon]] · [[kien-truc-frontend]]
