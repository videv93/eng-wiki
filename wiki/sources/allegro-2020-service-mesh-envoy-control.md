---
type: "source"
company: "Allegro"
year: 2020
year_note: "Tháng 5/2020 theo URL bài gốc."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.allegro.tech/2020/05/migrating-to-service-mesh.html"
tags: "Service mesh, Envoy, Control plane, Consul, Mesos"
concepts: ["service-mesh-va-load-balancing", "migration-khong-downtime", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Service mesh khi chưa ở trên Kubernetes (Allegro, 2020)

**[[allegro]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://blog.allegro.tech/2020/05/migrating-to-service-mesh.html)

> Số liệu là theo Allegro, 5/2020.

## Bối cảnh
Allegro muốn đưa discovery, load balancing, tracing và mTLS ra khỏi thư viện. Nhưng service của họ chạy trên Mesos, VM, Hadoop, cộng một monolith PHP; Kubernetes chỉ mới bắt đầu. Họ thử Istio cuối 2018 và thấy nó cần network cô lập theo container, thứ mà chỉ Kubernetes có.

Vậy nên họ lấy Envoy làm proxy và tự viết control plane `envoy-control` bằng Kotlin, đọc dữ liệu từ Consul sẵn có.

## Đưa traffic vào mesh
**Chiều vào** dễ: đăng ký trong Consul cổng của Envoy thay cho cổng của service. Bên gọi không biết gì.

**Chiều ra** khó hơn. Dùng iptables để ép traffic mà không có network riêng cho container thì rất khó debug. Họ chọn proxy **tường minh**:

1. Mọi team nâng thư viện HTTP lên bản biết gọi qua Envoy.
2. Một interceptor trong thư viện quyết định từng request có đi qua Envoy không, theo flag.
3. Ca chưa hợp, như mTLS còn nằm trong code, thì để flag tắt.
4. Khi sẵn sàng thì bật flag và deploy lại.

Mỗi service khai mình gọi ai, nên Envoy chỉ nhận phần config cần dùng. Hadoop thì phải nhận hết.

## Kết quả
830 service nhận traffic qua Envoy, gần 500 gọi ra qua Envoy. Đỉnh hơn 620.000 request vào và 230.000 request ra mỗi giây. Control plane phục vụ hơn 5.000 Envoy.

## Cái giá
- Envoy chặt với HTTP: code phân biệt hoa thường ở tên header bị lỗi.
- 503 tăng vọt. Trước đây timeout lúc kết nối được client âm thầm retry; giờ nó hiện ra thành lỗi ứng dụng. Một phần khác do registry chập chờn.
- Khi cả một service biến mất, Envoy kẹt ở trạng thái "warming" và không dùng được nữa. Họ phải sửa thư viện control plane.
- Sau hot restart, số đo còn giữ giá trị của process cũ, làm team tưởng có chuyện.
- Hàng trăm developer phải nâng thư viện.

## Bài học cho SWE
- Khi đưa proxy vào giữa thì chuẩn bị thấy lỗi mới (vì những gì client từng tự nuốt giờ lộ ra).
- Khi không ép được traffic ở network thì cho thư viện một flag (vì bật từng service và quay lại được).

## Liên quan
- [[service-mesh-va-load-balancing]] · [[migration-khong-downtime]] · [[nen-tang-noi-bo-cho-service]]
- [[monzo-2019-linkerd-sang-envoy]] · [[achievers-2022-service-mesh-phan-1]]
