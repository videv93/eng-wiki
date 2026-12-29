---
type: "source"
company: "Snap"
year: 2020
year_note: "Ngày 4/3/2020 theo metadata của trang."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://eng.snap.com/monolith-to-multicloud-microservices-snap-service-mesh"
tags: "Service mesh, Envoy, Multicloud, Control plane, API gateway"
concepts: ["service-mesh-va-load-balancing", "monolith-va-microservices", "api-gateway-va-bff", "deploy-va-release-an-toan"]
fulltext: true
---
# Từ monolith trên App Engine sang mesh trải hai cloud (Snap, 2020)

**[[snap]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://eng.snap.com/monolith-to-multicloud-microservices-snap-service-mesh)

> Số liệu là theo Snap, 2020.

## Bối cảnh
Backend của Snap nhiều năm là một monolith trên Google App Engine. Team muốn tự giữ kiến trúc của mình, giới hạn blast radius, thôi dùng chung datastore. Công ty muốn chạy được cả trên AWS. Nhưng nếu team nào cũng tự lo xác thực, routing, log và deploy cho từng service mới thì quá tốn.

## Thay đổi chính
Mỗi service có một Envoy sidecar, và service không chạm trực tiếp vào network. Envoy mặc định bật TLS và xuất số liệu. Họ chọn Envoy vì control plane tách khỏi data plane, mở rộng được bằng filter, và cùng một image chạy được cả ở edge lẫn bên trong.

**Switchboard** là chỗ duy nhất để cấu hình, cho cả hai cloud:

1. Chủ service sửa trong Switchboard: phụ thuộc, timeout, retry, chuyển traffic, rút một region.
2. Switchboard lưu vào DynamoDB, rồi sinh lại config Envoy đầy đủ cho mọi service bị ảnh hưởng.
3. Control plane đẩy config tới **một nhóm nhỏ Envoy**, đo sức khoẻ trong vài phút.
4. Ổn thì mới đẩy ra toàn mesh.

Switchboard cố ý không cho thấy toàn bộ API của Envoy. Nếu mở hết, team platform phải hỗ trợ vô số tổ hợp cấu hình.

Trong mỗi region, chỉ API gateway lộ ra internet. Nó chạy cùng image Envoy, thêm filter cho xác thực của app, rate limiting và load shedding.

## Kết quả
Sau khoảng hai năm: hơn 300 service, 7 region, 10 triệu request mỗi giây giữa các service. Chi phí compute giảm 65% so với thời App Engine, latency cũng giảm. Con số 65% là của cả lần chuyển kiến trúc, không riêng mesh.

## Cái giá
Snap phải tự sở hữu control plane và Switchboard, vì ghép open source thôi không đủ cho yêu cầu của họ. Bài không nêu incident nào hay chi phí của sidecar.

## Bài học cho SWE
- Khi đưa công cụ mạnh cho nhiều team thì chỉ mở vài lựa chọn (vì mỗi tổ hợp cấu hình là một thứ phải hỗ trợ).
- Khi đẩy config của mesh thì canary như đẩy code (vì một config sai tới được mọi service).

## Liên quan
- [[service-mesh-va-load-balancing]] · [[monolith-va-microservices]] · [[api-gateway-va-bff]] · [[deploy-va-release-an-toan]]
- [[monzo-2019-linkerd-sang-envoy]] · [[tinder-2022-api-gateway]]
