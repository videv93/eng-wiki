---
type: concept
name: RPC và schema evolution
sources: [meta-2014-fbthrift, linkedin-2015-restli-2x-nang-cap-giao-thuc, meta-2015-flatbuffers-android, stripe-2017-api-versioning, deliveroo-2019-protobuf-schema-kafka, dropbox-2019-courier-grpc, bytedance-2021-kitex-netpoll-serialization, cloudflare-2021-rest-sang-grpc-kubernetes, vitess-2021-protobuf-generator-go, uber-2022-push-platform-grpc, linkedin-2022-versioning-marketing-api, meta-2022-tulip, linkedin-2023-protobuf-trong-restli, bytedance-2024-kitex-performance, warpstream-2025-schema-linking, uber-2026-grpc-opensearch, grab-2019-context-deadline, hostedgraphite-2020-grpc-deadline]
---
# RPC và schema evolution

## Bài toán
Hai service nói chuyện với nhau phải đồng ý về **hình dạng dữ liệu**. Nhưng chúng deploy vào lúc khác nhau, nên luôn có lúc bên gửi và bên nhận dùng hai phiên bản. Với app đã cài trên máy người dùng hay đối tác bên ngoài, khoảng lệch đó kéo dài nhiều năm.

Trang này gộp hai câu hỏi hay đi cùng nhau: chọn giao thức và định dạng nào cho RPC, và làm sao đổi hợp đồng mà không làm hỏng ai.

## Diễn tiến theo thời gian
- **2014 · Facebook:** fbthrift cho response về lệch thứ tự và thêm header cho từng request, để service bật nén hay đổi timeout mà không sửa thư viện lõi. [[meta-2014-fbthrift]]
- **2015 · LinkedIn:** Rest.li 2.0 không tương thích ngược; server công bố phiên bản qua service discovery, client chọn theo đó, rollout bằng cấu hình. [[linkedin-2015-restli-2x-nang-cap-giao-thuc]]
- **2015 · Facebook:** FlatBuffers trên Android đọc một field mà không giải mã cả cây; load story từ disk cache còn 4 ms, trước là 35 ms. [[meta-2015-flatbuffers-android]]
- **2017 · Stripe:** gần một trăm breaking change trong sáu năm, mỗi cái là một module đổi response từ bản mới về bản cũ. [[stripe-2017-api-versioning]]
- **2019 · Deliveroo:** CI chặn việc đổi số hoặc kiểu của field Protobuf; mỗi topic Kafka gắn với một schema. [[deliveroo-2019-protobuf-schema-kafka]]
- **2019 · Dropbox:** Courier bọc gRPC, buộc mọi service khai báo deadline; chọn gRPC chủ yếu vì đã có sẵn protobuf. [[dropbox-2019-courier-grpc]]
- **2019 · Grab:** `context` của Go mang deadline qua từng service; service dưới phải tự kiểm để dừng sớm. [[grab-2019-context-deadline]]
- **2020 · Hosted Graphite:** deadline của gRPC không gỡ được chỗ kẹt khi TCP send buffer đầy. [[hostedgraphite-2020-grpc-deadline]]
- **2021 · ByteDance:** Kitex giữ nguyên định dạng Thrift, tính trước kích thước message để cấp phát một lần. [[bytedance-2021-kitex-netpoll-serialization]]
- **2021 · Cloudflare:** đổi REST sang gRPC, ứng dụng gần như không nhanh hơn, nhưng latency bớt tăng vọt. [[cloudflare-2021-rest-sang-grpc-kubernetes]]
- **2021 · Vitess:** viết plugin sinh code chạy cạnh trình sinh chính thức, để khỏi kẹt ở một fork Protobuf không ai bảo trì. [[vitess-2021-protobuf-generator-go]]
- **2022 · Uber:** push chuyển từ SSE sang stream hai chiều gRPC để ack về ngay; message lớn chặn heartbeat trên kết nối chậm. [[uber-2022-push-platform-grpc]]
- **2022 · LinkedIn:** Marketing API có phiên bản; mid-tier đổi mọi request lên bản mới nhất rồi mới xử lý. [[linkedin-2022-versioning-marketing-api]]
- **2022 · Meta:** Tulip dùng luật field ID của Thrift cho log; ID do hệ thống gán và không bao giờ xoá. [[meta-2022-tulip]]
- **2023 · LinkedIn:** Protobuf thay JSON trong Rest.li; số của field do máy sinh, không ai phải sửa schema. [[linkedin-2023-protobuf-trong-restli]]
- **2024 · ByteDance:** sinh code rồi JIT đưa phần CPU cho codec từ 3,58% xuống 0,78%. [[bytedance-2024-kitex-performance]]
- **2025 · WarpStream:** chép schema giữa hai registry mà giữ nguyên ID và luật tương thích. [[warpstream-2025-schema-linking]]
- **2026 · Uber:** thêm gRPC vào OpenSearch; Protobuf sinh từ đặc tả OpenAPI, có bước kiểm tương thích với bản đã sinh trước. [[uber-2026-grpc-opensearch]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| JSON trên HTTP | Đọc được bằng mắt, ngôn ngữ nào cũng có | Dài, serialize chậm | [[linkedin-2023-protobuf-trong-restli]] |
| Protobuf hoặc Thrift | Gọn, có kiểu, sinh code | Số của field là hợp đồng vĩnh viễn | [[deliveroo-2019-protobuf-schema-kafka]] [[meta-2022-tulip]] |
| Đọc thẳng trên buffer (FlatBuffers, kiểu Cap'n Proto) | Không giải mã phần không dùng | Khó sửa tại chỗ; message nhỏ có thể chậm hơn | [[meta-2015-flatbuffers-android]] [[bytedance-2021-kitex-netpoll-serialization]] |
| Đổi response về bản cũ ở rìa | Code chính chỉ biết bản mới nhất | Không gói được thay đổi có tác dụng phụ | [[stripe-2017-api-versioning]] |
| Đổi request lên bản mới nhất ở rìa | Business logic chỉ thấy một model | Mỗi phiên bản thêm class và transformer | [[linkedin-2022-versioning-marketing-api]] |
| Hỏi bên kia hiểu bản nào rồi mới gửi | Hai phía nâng cấp lệch nhau được | Cần chỗ công bố phiên bản, và server phải nâng trước | [[linkedin-2015-restli-2x-nang-cap-giao-thuc]] |

## Quy tắc rút ra
1. **Chỉ thêm, đừng dùng lại.** Số hay tên đã xoá thì giữ chỗ mãi. [[deliveroo-2019-protobuf-schema-kafka]] [[meta-2022-tulip]]
2. **Để máy giữ luật tương thích,** ở CI hoặc lúc sinh code. [[deliveroo-2019-protobuf-schema-kafka]] [[uber-2026-grpc-opensearch]]
3. **Nâng bên đọc trước, bên ghi sau.** Bật định dạng mới bằng cấu hình, không bằng deploy. [[linkedin-2015-restli-2x-nang-cap-giao-thuc]] [[linkedin-2023-protobuf-trong-restli]]
4. **Dồn khác biệt phiên bản ra rìa.** [[stripe-2017-api-versioning]] [[linkedin-2022-versioning-marketing-api]]
5. **Đo trong ứng dụng thật.** Benchmark serialize không nói được request có nhanh hơn không. [[cloudflare-2021-rest-sang-grpc-kubernetes]]
6. **Giữ wire format, tối ưu cách ghi.** Cấp phát và copy thường tốn hơn phép mã hoá. [[bytedance-2021-kitex-netpoll-serialization]] [[vitess-2021-protobuf-generator-go]]
7. **Chừa chỗ cho metadata theo request:** deadline, danh tính, nén. [[meta-2014-fbthrift]] [[dropbox-2019-courier-grpc]]

## Câu hỏi mở
- LinkedIn báo payload lớn giảm latency tới 60%, Cloudflare gần như không thấy khác. Hai bài không cho kích thước payload, nên chưa biết ngưỡng nào thì đáng đổi.
- Stripe đổi response lùi về bản cũ, LinkedIn đổi request lên bản mới. Chưa có nguồn so chi phí của hai chiều sau nhiều năm.
- Liên hệ: [[api-gateway-va-bff]], [[event-driven-va-message-queue]], [[deprecation-va-technical-debt]], [[migration-khong-downtime]], [[he-thong-do-tre-thap]].
- Liên hệ: [[api-design-va-graphql]] (phía client của hợp đồng: phiên bản, phân trang, GraphQL).
- Liên hệ: [[service-mesh-va-load-balancing]] (lời gọi đi qua proxy nào, tới máy nào).
