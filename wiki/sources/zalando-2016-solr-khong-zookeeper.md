---
type: "source"
company: "Zalando"
year: 2016
year_note: "Bài đăng 5/2016, theo đường dẫn."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.zalando.com/posts/2016/05/zookeeper-less-solr-architecture-aws.html"
tags: "Solr, ZooKeeper, Load balancer, Health check, Replication"
concepts: ["consensus-va-consistency", "ha-tang-tim-kiem", "failover-va-replica"]
fulltext: true
---
# Bỏ ZooKeeper: để health check quyết định ai được phục vụ (Zalando, 2016)

**[[zalando]] · 2016 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.zalando.com/posts/2016/05/zookeeper-less-solr-architecture-aws.html)

> Theo Zalando, 2016. Dữ liệu vừa một máy nên không cần shard.

## Bối cảnh
Team Recommendations chạy Solr kiểu một master nhận ghi, nhiều slave phục vụ đọc. Lên AWS thì máy có thể mất bất cứ lúc nào, và máy mới có IP mới. Team không có on-call, nên hệ phải tự chạy tiếp nhiều giờ, có khi nhiều ngày.

SolrCloud lo được chuyện IP nhưng cần thêm ZooKeeper. Họ tìm cách khỏi phải nuôi nó.

## Thay đổi chính
Ba load balancer đóng vai địa chỉ cố định:
- **Indexing:** trỏ tới master duy nhất, để ứng dụng ghi luôn biết gửi vào đâu.
- **Replication:** cũng trỏ tới master, nhưng chỉ khi master đã đủ dữ liệu. Slave kéo dữ liệu qua đây.
- **Query:** trỏ tới các slave đã chép xong.

Điều kiện "đủ dữ liệu" là một endpoint viết thêm vào Solr: mọi core phải có ít nhất 1.000 document, thiếu thì trả 412 và load balancer coi là chưa khoẻ.

## Khi master chết
1. Nó bị rút khỏi load balancer replication. Slave giữ dữ liệu cũ và vẫn trả lời.
2. Auto scaling dựng master mới, **rỗng**.
3. Master rỗng chưa qua health check, nên slave không chép cái rỗng đó về.
4. Ứng dụng ghi index lại từ đầu; đủ dữ liệu thì slave kéo tiếp.

Bước 3 là chỗ nguy hiểm nhất. Không có nó, một lần thay máy bình thường sẽ xoá sạch dữ liệu trên mọi slave.

## Cái giá
Trong lúc master vắng, dữ liệu gợi ý bị cũ. Slave mới cần grace period đủ dài: health check chạy trước khi chép xong thì máy bị coi là hỏng, bị thay, rồi lặp lại mãi.

## Bài học cho SWE
- Khi chỉ cần biết ai đang sẵn sàng thì thử health check trước khi thêm hệ consensus (vì ở đây dữ liệu dựng lại được và chấp nhận cũ).
- Khi replica tự chép từ nguồn thì chặn nguồn rỗng (vì máy vừa thay trông vẫn khoẻ).

## Liên quan
- [[consensus-va-consistency]] · [[ha-tang-tim-kiem]] · [[failover-va-replica]]
- [[zalando-2016-newsletter-redis-lock]] · [[yelp-2019-zookeeper-migration]]
