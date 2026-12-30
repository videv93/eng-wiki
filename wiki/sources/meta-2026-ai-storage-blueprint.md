---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-07-01 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 68)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2026/07/01/data-infrastructure/metas-ai-storage-blueprint-at-scale/"
tags: "BLOB storage, Tectonic, ZippyDB, Metadata, Fat client, Owl, Tiered cache, Prefetch, Hedged read, GPU utilization"
concepts: ["tach-compute-va-storage", "cache-va-invalidation", "nen-tang-ml", "object-storage-va-file-system"]
fulltext: true
---
# Meta's AI Storage Blueprint at Scale (2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/07/01/data-infrastructure/metas-ai-storage-blueprint-at-scale/)

> Số liệu là theo Meta, năm 2026.

## Bối cảnh
- Meta chạy hàng trăm storage cluster cỡ exabyte. Tectonic là block layer theo region (erasure coding, tiering HDD/flash); BLOB storage nằm trên Tectonic và mặc định replicate global.
- Training sync state giữa các GPU sau mỗi số bước nhất định, nên một GPU chờ I/O làm chậm cả job. Vì vậy AI cần latency có giới hạn tới tận pMax, không chỉ p50.
- Stack cũ lớn lên theo kiểu service chồng service: một `getObject` phải tra metadata qua namelayer, volumeslayer, containerlayer (có khi cross-region), cộng lại hàng trăm ms, rồi API server proxy dữ liệu từ Tectonic. Với workload web trên HDD toàn cầu thì ổn; với AI đọc flash theo mili giây thì không.
- Giả định cũ cũng đổi: AI cần flash vì IOPS, và data center bị giới hạn bởi điện, nên mỗi kW cho storage là bớt cho GPU.

## Thay đổi chính
- **Read path mới**:
  1. **SDK phía client** gọi `getReadPlan(path)` tới API server.
  2. **API server** tra metadata store mới (schema phẳng trên [[meta-2021-zippydb]]) với O(1) lookup mỗi chunk, trả các bộ (blockId, offset, size).
  3. **Tectonic BlockClient nhúng trong SDK** stream byte thẳng từ storage server, không còn proxy ở giữa.
- **Deploy theo region**: một bản BLOB storage đặt cạnh GPU ở mỗi AI region.
- **Chống spike và hot spot**: memory thừa trên GPU host làm distributed data cache (dùng lại peer của [[meta-2022-owl]] trong SDK); read plan của BLOB hay đọc được cache trong store kiểu memcache.
- **Phần đuôi**: hedged read phía client cho node chậm; dynamic concurrency control trong SDK tự giảm song song khi có tín hiệu congestion lúc ghi checkpoint.
- **Cho researcher**: thay vì copy snapshot dataset sang region có GPU (vài giờ), memory và flash trên host làm cache L1/L2, BLOB storage flash theo region làm L3, HDD toàn cầu là source of truth. Dataloader prefetch batch kế, và API `prefetch()` kéo trước dữ liệu của vài phút tới vào L3 kèm làm ấm metadata cache; L3 xoá theo TTL hoặc LRU có tính quota.

## Vì sao
- Mỗi lớp stateful có metadata riêng thêm một lần tra, và chỉ một lần tra chậm là đủ kéo dài cả request; gộp về một schema phẳng bỏ cả chuỗi tra đó.
- Proxy dữ liệu tốn CPU và điện ở giữa đường; fat client đọc thẳng nên tăng throughput, giảm latency và nằm trong budget điện. Theo bài, stack mới gần như không thêm overhead trên Tectonic.
- Dataset huấn luyện ghi một lần đọc nhiều lần, giống file trên đĩa, nên mượn ý tưởng page cache của hệ điều hành: hydrate theo nhu cầu thay vì copy trước.
- Kết quả: data cache hit rate trung bình 80%, read plan cache trả metadata trong 1–2 ms. Bài nói phần kiến trúc mang lại 80% cải thiện, 20% còn lại từ sửa bottleneck giao thức.
- Cái giá: đọc từ xa qua cache tầng có thể chậm hơn snapshot đặt cạnh GPU; bài nói đa số job nhỏ chấp nhận điều đó, còn job lớn kéo dài nhiều tuần vẫn copy snapshot, nên hai cách cùng chạy. Bài không đưa số thời gian ingest trước và sau (chỉ có hình).

## Bài học cho SWE
- Khi một request phải qua nhiều lớp mỗi lớp có metadata riêng, đo tổng số lần tra trên read path, vì tail latency do lần tra chậm nhất quyết định, và gộp metadata thường thắng tối ưu từng lớp.
- Khi client đáng tin và cần throughput cao, trả cho nó read plan rồi để nó đọc thẳng storage, vì proxy ở giữa tốn tài nguyên mà không thêm giá trị.
- Khi dữ liệu ghi một lần đọc nhiều lần nhưng người dùng ở nhiều region, dùng cache tầng với prefetch tường minh thay cho copy toàn bộ, vì thời gian chờ copy làm chậm vòng lặp làm việc.

## Liên quan
- [[object-storage-va-file-system]]
- [[tach-compute-va-storage]] · [[cache-va-invalidation]] · [[nen-tang-ml]]
- [[meta-2021-zippydb]] · [[meta-2022-owl]] · [[meta-2024-llm-training-at-scale]]
