---
type: "source"
company: "ByteDance"
year: 2022
year_note: "Đăng trên blog CloudWeGo 2022-03-25 (trong URL); là bản tiếng Anh của bài phỏng vấn trên InfoQ (Trung Quốc), số liệu tính tới 9–10/2021."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://www.cloudwego.io/blog/2022/03/25/an-article-to-learn-about-bytedance-microservices-middleware-cloudwego/"
tags: "Golang, RPC framework, Kite, Kitex, Netpoll, Thrift, Service mesh, ShmIPC, Open source, Microservice governance"
concepts: ["nen-tang-noi-bo-cho-service", "doi-ngon-ngu-va-runtime", "monolith-va-microservices"]
fulltext: true
---
# An Article to Learn About ByteDance Microservices Middleware CloudWeGo

**[[bytedance]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.cloudwego.io/blog/2022/03/25/an-article-to-learn-about-bytedance-microservices-middleware-cloudwego/)

> Nguồn thứ cấp: bài phỏng vấn các chuyên gia CloudWeGo của ByteDance trên InfoQ, đăng lại trên blog dự án; phần lớn là giới thiệu dự án mã nguồn mở. Bài tiếp về hiệu năng: [[bytedance-2024-kitex-performance]].

## Mốc tiến hoá
- **2014:** ByteDance đưa **Go** vào để giải bài toán đồng thời cao của push service giữ kết nối lâu.
- **2016:** framework RPC **Kite** viết bằng Go, và **Ginex** (bọc mỏng Gin) cho HTTP. Theo lời trưởng nhóm framework tại QCon 2021, hai framework này thúc đẩy Go lan rộng trong công ty.
- **Nửa sau 2019:** Kite gắn chặt với Thrift nên khó đổi mô hình network hay codec; thêm tính năng liên tục làm code phình và tắc. Bắt đầu thiết kế lại framework RPC, đồng thời tự viết thư viện network **Netpoll** (đa hợp kết nối, biết trạng thái kết nối).
- **10/2020:** **Kitex** (viết lại Kite, xoay quanh hiệu năng và khả năng mở rộng) ra dùng nội bộ. Tới **9/2021** có hơn **30.000 microservice** chạy Kitex, đa số giảm CPU và latency sau khi chuyển.
- **8/9/2021:** mở mã nguồn CloudWeGo (Kitex, Netpoll, Thriftgo, netpoll-http2); về sau thêm Hertz (HTTP) và ShmIPC.

## Cách tổ chức code nội bộ và mã nguồn mở
- Nguyên tắc **một bộ code** cho cả trong và ngoài: dự án không dính hệ sinh thái nội bộ thì chuyển thẳng ra ngoài; Kitex thì tách lõi ra thư viện mở, bên trong bọc một lớp vỏ để cập nhật trong suốt với user, các module nối vào hệ governance nội bộ (registry, config center, monitoring) để lại làm extension (**Byted Suite**).
- Service mesh nội bộ đã triển khai rộng: Kitex nhận biết chế độ mesh thì **gỡ các thành phần governance** của mình và để mesh làm; nói chuyện với sidecar qua **ShmIPC** (bộ nhớ chia sẻ) thay vì network.
- Tự nhận giới hạn: governance chưa phong phú bằng vài framework mở khác; phía client chưa nhanh bằng phía server; một số benchmark bên ngoài thấy Kitex "bình thường" vì kịch bản không khớp. Cộng đồng đòi Protobuf nên sẽ tối ưu cho Protobuf.

## Vì sao
- Theo ByteDance, phần lớn framework Go phổ biến không hỗ trợ Thrift (giao thức nội bộ chính), và quy mô cần tối ưu sâu cả chuỗi gọi; framework cũ thì không đổi nổi network layer và codec.

## Bài học cho SWE
- Framework RPC là nền tảng nội bộ: khi nó gắn chặt với một giao thức và một mô hình network thì mọi cải tiến bị chặn; tách lớp (network, codec, governance) để thay từng phần ([[nen-tang-noi-bo-cho-service]]).
- Một ngôn ngữ vào công ty vì một bài toán cụ thể (push nhiều kết nối) rồi lan nhờ có framework chung tốt ([[doi-ngon-ngu-va-runtime]]).
- Khi có service mesh, framework trong tiến trình nên nhường governance cho mesh để không làm hai lần ([[monolith-va-microservices]]).

## Liên quan
- [[bytedance-2024-kitex-performance]]
- [[nen-tang-noi-bo-cho-service]] · [[doi-ngon-ngu-va-runtime]] · [[monolith-va-microservices]]
