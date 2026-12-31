---
type: "source"
company: "LinkedIn"
year: 2025
year_note: "Ngày đăng trong metadata: 17/11/2025."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.linkedin.com/blog/engineering/infrastructure/fishdb-a-generic-retrieval-engine-for-scaling-linkedins-feed"
tags: "Rust, Retrieval engine, Inverted index, Feed, JNI"
concepts: ["realtime-va-fan-out", "doi-ngon-ngu-va-runtime"]
fulltext: true
---
# FishDB: thay engine feed viết bằng Java bằng một retrieval engine Rust (LinkedIn, 2025)

**[[linkedin]] · 2025 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://www.linkedin.com/blog/engineering/infrastructure/fishdb-a-generic-retrieval-engine-for-scaling-linkedins-feed)

> Số liệu là theo LinkedIn, 2025.

## Bối cảnh
FollowFeed phục vụ feed của LinkedIn gần mười năm và chạm trần ở ba chỗ:
- Khoảng 18% heap Java là phần thừa của object.
- Mỗi bản ghi chép cả nội dung được nhắc tới, trung bình trùng khoảng 1,7 lần.
- Mỗi request đi qua 48 partition, nên gần như chắc chắn dính một partition đang ở p999 vì GC.

Ngoài ra, mỗi luật lọc mới là một class Java phải deploy cùng hệ có state.

## Vì sao Rust
Lưu 60 triệu key trong Java tốn gần gấp 5 lần memory so với Rust. Giữ dữ liệu dạng serialize trong Java thì bớt memory nhưng lại sinh rác lúc đọc. So với C++, Rust an toàn hơn cho một team quen Java.

## Cấu trúc
1. **Broker** gửi query tới 48 partition rồi gộp top K. Mỗi partition có 16 replica.
2. **Index** dựng hàng loạt từ HDFS, sau đó cập nhật bằng stream Kafka. Nhờ vậy đổi schema chỉ cần dựng lại.
3. **Inverted index** coi mỗi người đăng là một term, nên danh sách của họ chính là timeline.
4. **Forward index** giữ document bất biến theo hàng; một luồng ghi, nhiều luồng đọc, không cần lock.
5. **Reference** trỏ tới phiên bản mới nhất của document khác, bỏ được việc chép nội dung.
6. **RocksDB** giữ thuộc tính thưa, có thêm bloom filter và cache phía trước vì chỉnh RocksDB thôi chưa đủ nhanh.

Product team viết luật lọc bằng ngôn ngữ query thay vì class Java.

## Migrate
Rust được nhúng vào FollowFeed qua **JNI**, thay từng phần lấy ứng viên, lọc, chấm điểm, mỗi phần đều A/B test. API không đổi và không phải nuôi hai hệ song song.

## Kết quả và cái giá
Mỗi host gánh gấp đôi QPS với p99 giữ ở 40 ms, phần cứng giảm 50%. Thử nghiệm từ vài tuần còn vài ngày. Đổi lại, người viết query phải tự lo thứ tự các bước, vì chưa có query planner; vector search cũng còn ở phía trước.

## Bài học cho SWE
- Khi fan-out rộng thì tối ưu p999 của từng node (vì request chậm bằng node chậm nhất).
- Khi viết lại engine thì nhúng nó vào service cũ và thay từng phần (vì đo được từng bước mà không phải chạy hai hệ).

## Liên quan
- [[realtime-va-fan-out]] · [[doi-ngon-ngu-va-runtime]]
- [[linkedin-2016-followfeed]] (hệ bị thay) · [[linkedin-2026-muse-semantic-search]]
