---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-01-07 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Tổ chức & quy trình"
url: "https://engineering.fb.com/2014/01/07/core-infra/scaling-mercurial-at-facebook/"
tags: "Mercurial, Monorepo, Source control, Watchman, remotefilelog, memcache, Git, Subversion"
concepts: ["ci-va-build-quy-mo-lon"]
fulltext: true
---
# Scaling Mercurial at Facebook (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2014/01/07/core-infra/scaling-mercurial-at-facebook/)

> Số liệu là theo Facebook, 2014.

## Bối cảnh
- Repo chính có hàng nghìn commit mỗi tuần trên hàng trăm nghìn file, lớn gấp nhiều lần Linux kernel, ship code hai lần mỗi ngày.
- Hai năm trước, ngoại suy tăng trưởng cho thấy Subversion kèm Git mirror sắp thành bottleneck; không tool nào vừa nhanh vừa dễ dùng ở quy mô này.

## Thay đổi chính
- **Giữ một repo**, không chia nhỏ cho hợp tool: repo đơn giúp refactor lớn, atomic trên toàn codebase.
- **Chọn Mercurial thay vì Git:** nội bộ Git khó sửa cho dự án scale lớn; Mercurial chủ yếu là Python module hoá, dễ mở rộng, cộng đồng chịu review patch. Hơn 500 patch trong 1,5 năm (thuật toán graph, viết lại vòng lặp nóng bằng native).
- **Status qua Watchman:** hỏi file monitor của build system xem file nào đổi thay vì duyệt mọi file như Git hay bắt khai báo trước như Perforce. Beta trên máy mọi engineer so câu trả lời của Watchman với filesystem thật, log khác biệt và sửa vài tháng rồi mới bật mặc định.
- **remotefilelog:** clone/pull chỉ tải metadata commit; nội dung file tải khi cần (checkout) qua memcache, theo batch lớn. Extension thay class `filelog` bằng bản cùng interface, lấy theo hash từ cache cục bộ hoặc server.

## Vì sao
- Kết quả: status nhanh hơn Git hơn 5 lần; clone/pull nhanh gấp 10 (từ phút xuống giây); rebase lớn nhanh gấp 2; network load của server Mercurial giảm hơn 10 lần vì traffic chuyển sang memcache.
- Vẫn làm việc offline được: cache bản file cho commit cục bộ, log chạy cục bộ, memcache phục vụ tiếp khi server trung tâm sập.
- Cái giá theo bài: chỉ hợp môi trường có server tin cậy và network nhanh; network kém thì lệnh chậm và lỗi bất ngờ.

## Bài học cho SWE
- Khi dùng file watcher thay cho quét đĩa, chạy song song hai cách trên máy thật và log khác biệt trước khi bật mặc định, vì file monitoring hay có race condition.
- Khi lịch sử quá lớn để chép về client, tải metadata trước và nội dung theo yêu cầu qua cache dùng chung, vì phần lớn lệnh không cần nội dung file.

## Liên quan
- [[ci-va-build-quy-mo-lon]]
- [[meta-2013-watchman]] · [[meta-2023-buck2]] · [[meta-2008-scaling-memcached]]
