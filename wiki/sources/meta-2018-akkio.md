---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-10-08 (trong URL), trình bày ở OSDI 2018. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2018/10/08/core-infra/akkio/"
tags: "Akkio, Data placement, Microshard, Locality, ZippyDB, Geo-distributed, Cross-region traffic"
concepts: ["do-tin-cay-va-multi-region", "sharding-va-tach-database", "data-placement-va-locality"]
fulltext: true
---
# Managing data store locality at scale with Akkio (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2018/10/08/core-infra/akkio/)

> Số liệu là "theo Facebook", năm 2018; lúc viết Akkio mới chạy production giới hạn.

## Bối cảnh
- Ban đầu mỗi region giữ bản sao toàn bộ dữ liệu để latency thấp. Với 15 data center và 2,2 tỉ user/tháng, cách đó không còn scale: tốn storage và tốn traffic replication giữa các region.

## Thay đổi chính
- **Microshard:** chia dữ liệu thành đơn vị nhỏ có locality (ví dụ mỗi user một microshard), hàng nghìn tỉ đơn vị. Mỗi microshard thường có khoảng ba bản ở ba region gần nhau, gần nơi user hay truy cập, đủ cho traffic shift và disaster recovery.
- **Vì sao không dùng cache:** theo Facebook, tỉ lệ đọc/ghi thấp làm cache liên tục bị invalidate qua WAN, nhiều dữ liệu cần strong consistency, và hit rate không cực cao thì latency trung bình vẫn cao.
- **Kiến trúc:** metadata tier ánh xạ microshard → placement (chuỗi byte mà chỉ backend hiểu), tra trên mỗi lần truy cập. Access DB giữ counter theo cửa sổ thời gian trong ZippyDB, mỗi microshard một counter mỗi data center (giữ 10 ngày, thường xem 3 ngày).
- **Data placement service:** client thấy truy cập đi khác region thì gửi gợi ý bất đồng bộ; service kiểm hạn mức migration, chấm điểm region theo lượng truy cập và capacity còn lại (đĩa, network, IOPS), rồi migrate nếu cần. Một lock trên metadata tier ngăn hai migration cùng lúc cho một microshard; backend strong consistency có chiến lược riêng để không đọc dữ liệu cũ khi đang dời.

## Vì sao
- Theo Facebook: footprint giảm 40%, traffic WAN tương ứng giảm 50% và latency người dùng cảm nhận giảm khoảng 50%. Họ cho rằng lợi ích này khó có ở công ty nhỏ.

## Bài học cho SWE
- Đơn vị dữ liệu nhỏ có locality cho phép dời dữ liệu theo người dùng thay vì nhân bản khắp nơi.

## Liên quan
- [[data-placement-va-locality]]
- [[do-tin-cay-va-multi-region]] · [[sharding-va-tach-database]]
- [[meta-2021-zippydb]] · [[meta-2020-shard-manager]]
