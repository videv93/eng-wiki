---
type: "source"
company: "LinkedIn"
year: 2023
year_note: "URL /blog/2023/; dự án kéo dài hơn 1,5 năm. Bài ngoài sheet, lấy ở đợt 55."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.linkedin.com/blog/2023/upscaling-profile-datastore-while-reducing-costs"
tags: "Profile, Espresso, Couchbase, Cache without fallback, SCN, Last-writer-wins, Tombstone, CAS, Brooklin CDC, Samza, Periodic bootstrap, Staleness bound header, Avro schema upconversion"
concepts: ["cache-va-invalidation", "scale-doc-truoc", "chi-phi-ha-tang"]
fulltext: true
---
# Upscaling LinkedIn's Profile Datastore While Reducing Costs

**[[linkedin]] · 2023 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.linkedin.com/blog/2023/upscaling-profile-datastore-while-reducing-costs)

## Bối cảnh
- Đỉnh **4,8 triệu profile/giây**, request tới storage gấp đôi mỗi năm (2023). Profile hơn 99% là đọc.
- Lịch sử: memcached làm cache đọc trước DB, khó vận hành (suy giảm khi mở rộng, thay node, cold cache). Chuyển từ Oracle sang **Espresso năm 2014** thì bỏ cache; Espresso profile được mở rộng tới hơn 1,4 triệu QPS bằng cách thêm node, rồi chạm trần của các thành phần dùng chung trong Espresso.
- Luồng: Profile frontend → Profile backend → Espresso router (có off-heap cache OHC Window Tiny-LFU) → storage node (MySQL). Profile lưu dạng Avro binary; schema tiến hoá. OHC có hit rate thấp vì cục bộ từng router và vì request dùng projection.

## Thay đổi chính
- **Couchbase làm cache layer trong storage, không fallback về source of truth:** đây là cache để scale nên không được phép dội tải về Espresso khi lỗi. Ba nguyên tắc: chịu được mọi lỗi Couchbase, dữ liệu cache luôn có, SLO rõ cho độ lệch.
- **Chịu lỗi:** router theo dõi sức khoẻ từng bucket theo tỉ lệ lỗi, bucket xấu thì ngừng gửi (tránh dồn request trong heap); 3 replica, đọc leader rồi follower; retry lỗi do router hay network trên router khác.
- **Luôn có dữ liệu:** cache **toàn bộ profile ở mọi DC** (p95 dưới 24 KB) để chịu được failover DC. TTL hữu hạn để dọn bản ghi lệch (ví dụ lệnh xoá bị mất khi Kafka incident), cộng **bootstrap định kỳ** trong chu kỳ ngắn hơn TTL.
- **Chống lệch:** ba bên cùng ghi cache (router, cache updater, bootstrapper). Thứ tự bằng **SCN** (số commit logic trong binlog của Espresso): last-writer-wins theo SCN lớn nhất; xoá = upsert tombstone chỉ chứa SCN; ghi đồng thời bắt bằng Couchbase CAS và retry.
- **Write path:** cache updater và bootstrapper là job Samza đọc stream CDC và stream bootstrap của **Brooklin**. Eventual consistency.
- **Hợp đồng cache theo request:** header "staleness bound" để ứng dụng bật/tắt cache và chọn độ cũ chấp nhận được; router quyết định phục vụ từ OHC, Couchbase hay storage node.
- **Cache nguyên document:** projection quá đa dạng để cache theo từng kiểu, nên cache full profile; **projection và nâng cấp schema chuyển về Profile backend** (đọc với accept-type phiên bản 0 = như lúc ghi, backend lấy schema mới từ registry lúc chạy để chịu được canary ghi schema mới). Datum reader mới đọc thẳng Avro sang DataMap của Pegasus, nhanh hơn 28–40%.

## Kết quả (2023)
- Hit rate khoảng 99%; multi-get p99 từ 31,6 ms xuống 12,41 ms (−60,7%), p99.9 −63,7%.
- Số storage node Espresso giảm 90%; trừ chi phí hạ tầng mới và CPU backend (+tối đa 30%), tiết kiệm khoảng 10% chi phí phục vụ profile mỗi năm.

## Bài học cho SWE
- Cache dùng để scale khác cache dùng để tăng tốc: nếu source of truth không chịu nổi tải khi cache sập thì cache phải có HA, đầy đủ dữ liệu và không được fallback.
- Nhiều bên cùng ghi cache cần một đồng hồ logic từ nguồn (SCN, LSN) để so thứ tự, và tombstone thay cho xoá cứng.
- TTL hữu hạn + bootstrap định kỳ là lưới an toàn cho mọi sự kiện CDC bị mất.

## Liên quan
- [[linkedin-2015-espresso]] · [[linkedin-2017-couchbase-ecosystem]] · [[linkedin-2019-brooklin]] · [[linkedin-2013-databus]]
- [[cache-va-invalidation]] · [[scale-doc-truoc]] · [[chi-phi-ha-tang]]
