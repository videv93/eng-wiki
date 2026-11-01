---
type: "source"
company: "ByteDance"
year: 2022
year_note: "Ngày đăng 2022-09-30 (trong URL)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://www.cloudwego.io/blog/2022/09/30/kitex-unifying-open-source-practice-for-a-high-performance-rpc-framework/"
tags: "Kitex, Kite, Golang RPC, Thrift, gRPC, Open source nội bộ, Extension, Proxyless xDS, Generic call, Retry, Frugal JIT codec, Fastpb"
concepts: ["nen-tang-noi-bo-cho-service", "doi-ngon-ngu-va-runtime", "monolith-va-microservices"]
fulltext: true
---
# Kitex: Unifying Open Source Practice for a High-Performance RPC Framework

**[[bytedance]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.cloudwego.io/blog/2022/09/30/kitex-unifying-open-source-practice-for-a-high-performance-rpc-framework/)

> Bài tổng kết một năm open source Kitex. Đọc cùng [[bytedance-2022-cloudwego-middleware]] (bức tranh CloudWeGo) và [[bytedance-2024-kitex-performance]] (tối ưu hiệu năng về sau).

## Bối cảnh
- **Lịch sử:** ByteDance bắt đầu dùng Go năm 2014; năm 2015 dựng service nội bộ với **Thrift** cho RPC; 2016 ra framework RPC Go đầu tiên **Kite**, làm nhanh cho giai đoạn tăng trưởng, ít tính trước. Nhu cầu phức tạp dần và số service, số lời gọi tăng mỗi năm, Kite không theo kịp; năm 2019 bắt đầu viết **Kitex**, bản chính thức đầu 2020, tới cuối 2020 hơn **10.000 service** nội bộ đã dùng. Theo ByteDance, Go là ngôn ngữ chính cho nghiệp vụ từ 2014 đến 2020, với hàng chục nghìn microservice.

## Thay đổi chính
- **Một codebase cho nội bộ và bên ngoài:** chia Kitex thành *Kitex Core* (cấu trúc tầng, giao diện, cài đặt mặc định), *Kitex Tool* (sinh code từ IDL, tách các thư viện như Thriftgo, Fastpb), và *Kitex Byted* (extension nối với hạ tầng nội bộ: đăng ký dịch vụ, cấu hình, giám sát, tracing). Open source Core và Tool; extension nội bộ ở lại kho nội bộ, kèm một lớp vỏ để người dùng nội bộ nâng cấp không bị ảnh hưởng.
- **Trình tự open source:** 2/2021 bắt đầu chuẩn bị; các thư viện nền Kitex phụ thuộc phải mở trước (`bytedance/gopkg`); 7/2021 open source và **bản nội bộ chuyển sang dùng thư viện open source**, nhưng chưa thông báo cho tới khi xác nhận ổn định với lượng lớn service nội bộ.
- **Nhu cầu bên ngoài khác nhu cầu nội bộ:** người ngoài dùng Protobuf/gRPC nhiều hơn Thrift, nên họ viết lại code sinh cho Protobuf (Fastpb: ghi nhanh hơn khoảng 68%, ít cấp phát hơn khoảng 84% so với thư viện chính thức, theo họ) và tối ưu đường gRPC (trước đó ít dùng nội bộ, ở concurrency thấp còn thua gRPC chính thức). Thêm **proxyless xDS** để nối thẳng Istio, không cần Envoy sidecar; generic call JSON/Protobuf cho gateway (thực hiện ở phía gọi để không bắt mọi ngôn ngữ phía server phải hỗ trợ); retry theo kết quả và theo từng method; validator theo annotation trong IDL; **Frugal**, codec Thrift dùng JIT, không cần sinh code codec (IDL phức tạp sinh hàng chục nghìn dòng).

## Vì sao
- Framework nội bộ viết nhanh lúc đầu (Kite) sẽ thành bottleneck khi số service tăng; thay thế bằng một framework có điểm mở rộng rõ ràng thì về sau mới tách được phần dùng chung khỏi phần gắn với hạ tầng công ty ([[nen-tang-noi-bo-cho-service]], [[monolith-va-microservices]]).
- Theo ByteDance, giữ một codebase cho cả trong và ngoài là cách chứng minh đây không phải "dự án KPI"; giá phải trả là phần thư viện nền phải mở trước ([[doi-ngon-ngu-va-runtime]]).

## Bài học cho SWE
- Thiết kế framework nội bộ với lõi + extension từ đầu nếu có ý định dùng nó ở nơi khác.
- Khi open source, cho hệ nội bộ dùng bản open source trước, thông báo sau.
- Người dùng mới mang tới yêu cầu khác (Protobuf, Istio) làm lộ những đường ít được tối ưu.

## Liên quan
- [[bytedance-2022-cloudwego-middleware]] · [[bytedance-2022-hertz-http-framework]] · [[bytedance-2024-kitex-performance]]
- [[nen-tang-noi-bo-cho-service]] · [[doi-ngon-ngu-va-runtime]] · [[monolith-va-microservices]]
