---
type: "source"
company: "Netflix"
year: 2024
year_note: "Bản Wayback sớm nhất 2024-11-13."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://netflixtechblog.com/netflixs-distributed-counter-abstraction-8d0c45eb66b2"
tags: "Distributed counter, EVCache, Cassandra, Idempotency, Rollup"
concepts: ["counter-va-aggregation-gan-dung", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Counter của Netflix: ghi từng event, cộng dồn chậm lại vài giây (Netflix, 2024)

**[[netflix]] · 2024 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://netflixtechblog.com/netflixs-distributed-counter-abstraction-8d0c45eb66b2)

> Theo Netflix, 2024.

## Bối cảnh
Nhiều team của Netflix cần đếm, nhưng cần những thứ khác nhau. A/B test ngắn hạn chỉ cần số gần đúng, thật rẻ. Nơi khác cần số đúng, bền, dùng được từ mọi region và chấp nhận chậm vài giây. Netflix làm một service với **hai loại counter**.

## Loại rẻ
Chỉ là lệnh tăng trên cache EVCache. Không replicate giữa các region và không retry an toàn được, vì retry có thể cộng hai lần.

## Vì sao loại đúng khó
- **Một dòng cho mỗi counter:** mọi writer tranh nhau một dòng.
- **Cộng trong RAM rồi ghi:** máy chết là mất.
- **Cộng qua Kafka:** bền, nhưng partition có thể nghẽn, và đã cộng rồi thì không kiểm lại được.
- **Lưu từng event:** đúng và kiểm được, nhưng đọc thì phải cộng lại từ đầu.

## Thay đổi chính
Netflix lưu từng event, rồi cộng dồn ở nền.
1. Client gửi thay đổi kèm token; service ghi vào kho event trên Cassandra. Token trùng thì không tính lại.
2. Service báo cho rollup server **tên** counter, không kèm số.
3. Rollup server gom các tên trùng, đọc event kể từ mốc lần trước và cộng tiếp.
4. Kết quả kèm mốc thời gian được ghi vào Cassandra và cache.
5. Lệnh đọc trả số trong cache, đồng thời kích một lần cộng mới.

## Vì sao cố ý chậm
Rollup chỉ cộng tới một mốc hơi lùi về trước, nơi kho event đã **từ chối nhận thêm**. Trong khoảng không đổi đó, hai server cùng cộng một counter vẫn ra cùng kết quả, nên không cần distributed lock.

## Kết quả
Khoảng 75.000 request mỗi giây toàn cầu, latency dưới 10 ms.

## Cái giá
- Số trễ vài giây.
- Queue nằm trong RAM: server chết thì mất lời nhắc, và counter ít ai đọc sẽ cũ lâu.
- Event từ region khác tới muộn quá mốc có thể bị sót.

## Bài học cho SWE
- Khi cần retry an toàn thì lưu event có ID thay vì con số (vì phép cộng không biết mình đã chạy chưa).
- Khi nhiều worker cùng tổng hợp thì chỉ xử lý khoảng thời gian đã đóng (vì đầu vào không đổi thì chạy trùng cũng vô hại).

## Liên quan
- [[counter-va-aggregation-gan-dung]] · [[nen-tang-noi-bo-cho-service]]
- [[netflix-2024-timeseries-abstraction]] (kho event bên dưới) · [[pinterest-2018-dem-hanh-dong-quang-cao]] (đếm lúc đọc)
