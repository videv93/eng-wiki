---
type: concept
name: Order, inventory và giữ chỗ
sources: [yelp-2018-fast-order-search, jet-2018-order-management-workflow, alibaba-2018-flash-sale-advisory-lock, instacart-2018-du-doan-availability, walmart-2018-item-availability-analytics, mercari-2019-giao-dich-thanh-toan, alibaba-2020-taobao-nghin-ty-order, salesforce-2021-inventory-event-sourcing, grab-2022-orders-oltp-olap, shopify-2026-redis-sang-mysql]
---
# Order, inventory và giữ chỗ

## Bài toán
Bán hàng online có ba bài toán dữ liệu khác nhau, hay bị gộp làm một:
1. **Giữ chỗ:** nhiều người tranh ít món. Bán quá số lượng và báo hết hàng nhầm đều là lỗi.
2. **Vòng đời order:** một order đi qua thanh toán, giao hàng, hoàn trả, có thể lỗi ở bất kỳ bước nào.
3. **Lịch sử order:** ghi một lần, giữ rất lâu, thỉnh thoảng đọc lại.

Dòng tiền của order nằm ở [[ledger-va-doi-soat-tien]]; nhất quán giữa nhiều service ở [[giao-dich-phan-tan]].

## Diễn tiến theo thời gian
- **2003→2018 · Alibaba:** order của Taobao đi từ một Oracle, tách phần quá ba tháng, sang HBase, rồi X-Engine; bỏ HBase vì danh sách order sai thứ tự ở ranh giới 90 ngày. [[alibaba-2020-taobao-nghin-ty-order]]
- **2017 · Jet:** luồng order rải trên hàng chục microservice được gom vào workflow engine tự xây: journal là source of truth, workflow đang chạy giữ nguyên version. [[jet-2018-order-management-workflow]]
- **2018 · Alibaba (benchmark):** advisory lock từ chối request thua trước khi chạm row lock: 391.000 request/giây so với 86.000 của `NOWAIT`, nhưng chỉ khoảng 6.100 lần trừ hàng thật mỗi giây. [[alibaba-2018-flash-sale-advisory-lock]]
- **2018 · Instacart:** không sở hữu tồn kho, dữ liệu từ đối tác khoảng một lần mỗi ngày, nên dùng model đoán món còn hàng. [[instacart-2018-du-doan-availability]]
- **2018 · Walmart:** dashboard mức còn hàng dựng từ stream cập nhật tồn kho, upsert vào Cassandra. [[walmart-2018-item-availability-analytics]]
- **2018 · Yelp:** đọc order tách khỏi MySQL sang document trên Elasticsearch. [[yelp-2018-fast-order-search]]
- **2019 · Mercari:** mỗi giao dịch thanh toán là một state machine, mỗi bước chia thành giữ chỗ rồi thực hiện. [[mercari-2019-giao-dich-thanh-toan]]
- **2021 · Salesforce:** tồn kho là chuỗi event theo SKU và địa điểm; unique constraint trên sequence number thay cho row lock; số hiển thị được phép cũ 60 giây. [[salesforce-2021-inventory-event-sourcing]]
- **2022 · Grab:** order đang chạy ở DynamoDB giữ ba tháng, lịch sử ở MySQL. [[grab-2022-orders-oltp-olap]]
- **2026 · Shopify:** reservation rời Redis về MySQL, mỗi đơn vị hàng một hàng và `SKIP LOCKED`, để giữ chỗ và trừ sổ tồn kho nằm trong một transaction. [[shopify-2026-redis-sang-mysql]]

## Các lựa chọn và đánh đổi
| Cách giữ chỗ | Được | Mất | Nguồn |
|---|---|---|---|
| Bộ đếm trên Redis | Concurrency tốt | Không atomic với sổ tồn kho ở database khác | [[shopify-2026-redis-sang-mysql]] |
| Một dòng số lượng, từ chối sớm bằng advisory lock | Không dồn hàng chờ lock | Có thể từ chối người mua khi vẫn còn hàng | [[alibaba-2018-flash-sale-advisory-lock]] |
| Mỗi đơn vị một hàng, `SKIP LOCKED` | Người mua không chờ nhau, có ACID | Phải bổ sung pool và chỉnh lock cẩn thận | [[shopify-2026-redis-sang-mysql]] |
| Event log, optimistic concurrency | Không row lock, có sẵn audit log | Người thua phải làm lại; phải có snapshot | [[salesforce-2021-inventory-event-sourcing]] |

Bốn cách khác nhau ở chỗ **người thua làm gì** (nhận định của wiki): bị báo lỗi, làm lại, hay lấy món khác. Chỉ `SKIP LOCKED` cho họ lấy món khác.

## Quy tắc rút ra
1. **Tách yêu cầu của hiển thị và của giữ chỗ.** Trang sản phẩm được phép cũ, bước giữ chỗ thì không. [[salesforce-2021-inventory-event-sourcing]]
2. **Để giữ chỗ và sổ tồn kho trong cùng một transaction nếu được,** vì hai hệ rời nhau luôn có lúc lệch. [[shopify-2026-redis-sang-mysql]]
3. **Từ chối request chắc chắn thua càng sớm càng tốt,** và đo số lần giữ chỗ thành công chứ không chỉ số request. [[alibaba-2018-flash-sale-advisory-lock]]
4. **Đặt luồng order vào một định nghĩa đọc được,** có version cho từng lần chạy. [[jet-2018-order-management-workflow]]
5. **Tách order cũ theo tuổi thì kiểm danh sách đi qua ranh giới.** [[alibaba-2020-taobao-nghin-ty-order]]

## Câu hỏi mở
- Chưa có nguồn nào nêu tỉ lệ bán quá số lượng thật ở production, trước và sau khi đổi thiết kế.
- Salesforce tránh row lock bằng optimistic concurrency nhưng không nêu tỉ lệ làm lại lúc flash sale; Shopify chọn lock theo từng đơn vị. Chưa có so sánh trực tiếp.
- Chưa có nguồn về giữ chỗ có số ghế cố định (vé, khách sạn), nơi các món không thay thế được cho nhau.
- Liên hệ: [[hot-partition-va-thundering-herd]] (tranh chấp một dòng), [[event-sourcing-va-cqrs]], [[connection-pooling-va-database-proxy]] (bottleneck cuối của Shopify là connection).
