---
type: "source"
company: "DoorDash"
year: 2024
year_note: "Ngày 2024-01-16 theo URL gốc và bản Wayback."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://careersatdoordash.com/blog/staying-in-the-zone-how-doordash-used-a-service-mesh-to-manage-data-transfer-reducing-hops-and-cloud-spend/"
tags: "Cell-based, Envoy, Zone-aware routing, eBPF, Data transfer cost"
concepts: ["cell-based-va-blast-radius", "chi-phi-ha-tang", "data-placement-va-locality", "service-mesh-va-load-balancing"]
fulltext: true
---
# DoorDash giữ traffic trong AZ và tìm ra chỗ tốn tiền nhất (DoorDash, 2024)

**[[doordash]] · 2024 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://careersatdoordash.com/blog/staying-in-the-zone-how-doordash-used-a-service-mesh-to-manage-data-transfer-reducing-hops-and-cloud-spend/)

> Theo DoorDash, 2024. Bài không nêu số tiền.

## Bối cảnh
DoorDash chạy microservice trong nhiều **cell** cô lập, không cho traffic đi giữa các cell. Mỗi cell trải trên nhiều AZ, và service chưa chuyển sang cell nằm ở một cell chung. Khi số service tăng, tiền truyền dữ liệu giữa các AZ tăng theo.

## Thay đổi chính
1. Control plane của service mesh gửi địa chỉ pod kèm AZ cho Envoy.
2. Envoy ưu tiên pod cùng AZ, vẫn đẩy một phần sang AZ khác để không pod nào quá tải.
3. Kubernetes rải pod đều theo AZ, nhưng không bắt buộc, để không phải để trống máy.

## Tiết kiệm ít hơn mong đợi
Zone-aware routing chạy đúng mà chi phí giảm chưa đủ. DoorDash ghép VPC flow log, metric eBPF và metric Envoy, rồi thấy 91% traffic đã vào mesh đi tới **một hệ duy nhất**: pipeline nhận event Iguazu.

## Vì sao Iguazu không được lợi
- Client gọi thẳng DNS của load balancer, nên Envoy không biết pod nào ở AZ nào.
- Sau load balancer, `iptables` lại chuyển request sang một node ngẫu nhiên.
- Iguazu nằm ở cell chung, khác cell với client.

DoorDash dời Iguazu vào cell của client và đổi luật ở Envoy để gọi thẳng pod. Team dùng nó không phải sửa code. Chi phí giảm mạnh tới mức nhà cung cấp cloud hỏi họ có đang gặp incident không.

## Cái giá
Khoảng 10% traffic vẫn qua AZ khác vì pod rải không đều tuyệt đối. Traffic tới database, Redis, Kafka chưa được xử lý.

## Bài học cho SWE
- Khi tối ưu chi phí network thì đo byte theo từng cặp gọi trước (vì một đích có thể chiếm gần hết).
- Khi bật zone-aware routing thì kiểm mọi chặng trên đường đi (vì một load balancer ở giữa làm mất thông tin AZ).

## Liên quan
- [[data-placement-va-locality]]
- [[service-mesh-va-load-balancing]]
- [[cell-based-va-blast-radius]] · [[chi-phi-ha-tang]]
- [[slack-2023-kien-truc-cell]] (cũng giữ traffic trong AZ, nhưng để rút được AZ)
