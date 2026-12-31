---
type: "source"
company: "Uber"
year: 2021
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://eng.uber.com/architecture-api-gateway/"
tags: "API gateway, Code generation, Thrift, Go, Zanzibar"
concepts: ["api-gateway-va-bff"]
fulltext: true
---
# Bên trong Edge Gateway: cấu hình trên UI, sinh thành code Go (Uber, 2021)

**[[uber]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://eng.uber.com/architecture-api-gateway/)

> Mô tả là theo Uber, 2021. Đây là phần trước của [[uber-2021-scale-api-gateway]].

## Bối cảnh
Mọi app của Uber đi qua một gateway chung. Kỹ sư khai báo endpoint trên UI, không viết code. Gateway đời trước viết bằng Node.js; theo phần giới thiệu tác giả, đời này nhận hơn 1.500 API chuyển sang và lên tới 500.000 QPS.

## Một request đi qua đâu
1. **Protocol manager** giải mã JSON, Thrift hoặc Protobuf.
2. **Middleware** lo xác thực, rate limit, đổi trường. Một middleware lỗi thì cắt ngang và trả luôn. Có một nhóm bắt buộc cho mọi endpoint.
3. **Endpoint handler** kiểm tra và ghép request sang dạng của backend.
4. **Client** gọi backend, có circuit breaker, retry và timeout.
5. Response đi ngược lại đúng các layer đó.

## Chọn sinh code thay vì đọc config lúc chạy
Kong hay Envoy đọc config rồi phục vụ động. Uber đi hướng kia: YAML và Thrift được sinh thành code Go lúc build, theo một dependency graph client → middleware → endpoint. Nhờ đó endpoint HTTP có thể gọi backend gRPC, và cùng file Thrift còn sinh ra tài liệu lẫn code cho app mobile. CI chặn thay đổi schema không tương thích ngược.

## Điều họ thấy khó
- **Go chưa có generics** nên code sinh ra nhiều tới mức chạm giới hạn của linker; phải tắt symbol table và debug info.
- **JSON và Thrift lệch kiểu** ở Union, Set, Map; phải tự đặt quy ước.
- **Rate limit nằm trong Git** thì mỗi lần đổi phải build và deploy lại. Phần thay đổi thường xuyên được chuyển sang config store.
- **Đổi giao thức buộc phải giải mã payload,** tốn cả lúc build lẫn lúc chạy.

## Bài học cho SWE
- Khi sinh code từ config thì tách phần cần đổi nhanh ra config động (vì đổi một con số không nên chờ một lượt deploy).
- Khi hai đầu cùng giao thức thì chỉ đọc header, để nguyên payload (vì giải mã làm cả build và runtime phức tạp hơn).

## Liên quan
- [[api-gateway-va-bff]]
- [[uber-2021-scale-api-gateway]] (cái giá của việc sinh code khi số endpoint tăng) · [[canva-2024-su-co-api-gateway]]
