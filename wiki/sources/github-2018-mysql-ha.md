---
type: "source"
company: "GitHub"
year: 2018
year_note: "Năm theo queue; bản trích không có ngày đăng."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://github.blog/engineering/infrastructure/mysql-high-availability-at-github/"
tags: "MySQL, orchestrator, Raft, Consul, HAProxy, Anycast, Semi-sync"
concepts: ["failover-va-replica", "do-tin-cay-va-multi-region", "connection-pooling-va-database-proxy"]
fulltext: true
---
# Failover MySQL không cần sự hợp tác của primary đã chết (GitHub, 2018)

**[[github]] · 2018 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://github.blog/engineering/infrastructure/mysql-high-availability-at-github/)

> Số liệu là theo GitHub, 2018.

## Bối cảnh
Mỗi cluster MySQL có một primary nhận ghi. Thời gian gián đoạn gồm ba phần: phát hiện primary chết, promote replica, và **báo cho client biết primary mới là ai**. Phần thứ ba là chỗ thiết kế cũ yếu nhất.

## Vì sao bỏ VIP và DNS
Trước đây primary giữ một virtual IP. Muốn chuyển thì máy cũ phải nhả ra trước. Nhưng máy cũ đang hỏng, nên có thể không trả lời, và hai máy cùng giữ một IP là split-brain. Kể cả khi nó hợp tác thì cũng tốn thời gian chờ. VIP còn gắn với vị trí vật lý, nên sang data center khác phải đổi DNS, mà client thì cache DNS.

## Luồng mới
1. Các node **orchestrator** ở nhiều data center cùng phát hiện primary chết.
2. Leader Raft của orchestrator promote một replica.
3. Tin này đi qua Raft tới mọi node; mỗi node ghi vào Consul **của data center mình**.
4. consul-template trên từng máy HAProxy thấy thay đổi, ghi lại cấu hình và reload.
5. HAProxy cắt connection tới primary cũ sau một khoảng rất ngắn.

Ứng dụng luôn nối tới một địa chỉ anycast dẫn vào proxy gần nhất, nên không biết gì về cuộc đổi này.

## Vì sao chịu được mất một data center
Không data center nào tự có đa số node orchestrator. Data center bị cô lập sẽ mất quyền leader, nên quyết định luôn thuộc về phía còn lại.

Mỗi thành phần còn tự vệ: Consul chết thì proxy giữ giá trị cuối; Consul ghi nhầm máy không phải primary thì proxy từ chối.

## Giảm mất dữ liệu
Semi-sync bật cho replica cùng data center, timeout **500 ms**. Quá hạn thì primary quay về async để tiếp tục nhận ghi. Mất cả data center thì không hứa giữ đủ dữ liệu. Replica bật semi-sync cũng thường là ứng viên tốt nhất, nên được báo là primary ngay, trong khi cây replication còn đang sửa.

## Kết quả
Gián đoạn thường 10–13 giây, có khi 20, tệ nhất 25.

## Cái giá
- Primary chỉ thấy connection từ proxy, không còn biết ứng dụng nào gọi.
- Data center bị cô lập mà đang giữ primary thì ứng dụng trong đó **vẫn ghi được** một lúc. GitHub đang làm cơ chế tự tắt primary, và cho rằng loại bỏ hẳn split-brain thì quá đắt.

## Bài học cho SWE
- Khi thiết kế failover thì không để bước nào cần máy hỏng trả lời (vì đó là lúc nó ít trả lời nhất).
- Khi đo failover thì tính cả thời gian client biết địa chỉ mới (vì promote xong mà client còn ghi nơi cũ thì chưa xong).

## Liên quan
- [[failover-va-replica]] · [[do-tin-cay-va-multi-region]] · [[connection-pooling-va-database-proxy]]
- [[yelp-2020-mysql-failover]] (cùng orchestrator, khác cách báo primary mới)
