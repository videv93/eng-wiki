---
type: "source"
company: "Google"
year: 2021
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://www.infoq.com/articles/pitfalls-patterns-microservice-dependency-management/"
tags: "Microservices, Dependency, Failure isolation, SLO, Capacity planning, Graceful degradation"
concepts: ["do-tin-cay-va-multi-region", "monolith-va-microservices", "cache-va-invalidation"]
fulltext: true
year_note: "Bài InfoQ ngày 2021-08-31 (bản Wayback sớm nhất cùng ngày), viết lại talk QCon Plus 2020"
---
# Pitfalls and Patterns in Microservice Dependency Management

**[[google]] · 2021 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://www.infoq.com/articles/pitfalls-patterns-microservice-dependency-management/)

> Bài trên InfoQ của Silvia Esparrachiari (Google, 11 năm; Google Cloud SRE) và Betsy Beyer, viết lại từ talk QCon Plus. Theo tác giả, đây là kinh nghiệm cá nhân, **không mô tả một sản phẩm cụ thể của Google**; các tình huống dùng sản phẩm hư cấu "PetPic". Mọi nhận định dưới đây là theo tác giả.

## Bối cảnh
- Lộ trình chung: một binary → nhân bản ở nhiều vùng → tách thành microservice (API, Auth, Control, Data, Ops) giao tiếp qua network → một phần chạy trên cloud. Network trở thành một phần của sản phẩm.
- PetPic phục vụ hai vùng (Happytails, Furland), mỗi vùng 100 khách; frontend API riêng từng vùng, **database dùng chung một vùng toàn cục**.

## Ba tình huống
**1. Tăng trưởng không đồng đều**
- Ra tính năng ảnh mèo ở Happytails trước: khách tăng 10%, tải DB tăng 10%. Chuẩn bị y hệt cho Furland (thêm 10% DB).
- Ở Furland, **tải DB tăng 60% mà không có thêm khách nào**: khách Furland vốn thích mèo, giờ dùng nhiều hơn hẳn. DB lên 80%, lỗi 500, phải rollback; thêm CPU cho DB không xong trong ngày.
- Bài học: **tăng số khách khác với tăng mức tương tác**; hành vi khác nhau theo vùng. Thử nghiệm ở mọi vùng, và cho backend đủ thời gian cấp tài nguyên (mua máy, lắp đặt).

**2. Fault isolation**
- DB toàn cục là shared point of failure: thay đổi ở vùng này làm hỏng vùng kia.
- **Cache cục bộ có giới hạn** ở từng vùng: giảm latency và tải DB, kích thước theo traffic vùng, và **trả dữ liệu cũ khi backend hỏng** (xuống cấp nhẹ nhàng). Đổi lại: freshness, nhất quán giữa các cache; service không được phụ thuộc vào cache mới phục vụ được.
- Thành phần Control (kiểm duyệt ảnh bằng ML) giới hạn 500/1.000 thread cho việc kiểm duyệt, nhưng một khách tải ảnh hàng loạt làm 500 thread đó **ăn hết CPU và RAM**, cả hai vùng chậm. Cách sửa: mỗi vùng một instance Control riêng.
- Theo tác giả: **chạy trên cloud nhiều vùng không tự động là cô lập**; một service nhiều vùng vẫn có thể hành xử như service toàn cục. Service stateless dễ cô lập; DB khó hơn, có thể đọc cục bộ qua cache và chấp nhận nhất quán chậm giữa vùng.

**3. Lập SLO**
- SLO bên ngoài phải tính từ SLO của mọi backend và **mọi hành trình người dùng**. Ops ghi bất đồng bộ nên bỏ khỏi phép tính.
- Đọc: API 50 ms; nếu ít nhất nửa request cache hit thì p50 = 100 ms là hợp lý; xấu nhất 50 + 10 (miss) + 100 (network) + 240 (DB) = **400 ms**.
- Ghi: Control 150–800 ms, Data tới 1.000 ms → xấu nhất gần **2.000 ms**, vượt xa SLO đã đề ra, vì người lập SLO **quên tính trường hợp xấu**. Chặn p99 bằng deadline thì lại sinh lỗi kiểu DB ghi xong sau khi API đã báo hết hạn.

## Bài học cho SWE
- Đặt các thành phần của một stack **cùng chỗ và cùng miền lỗi**; phụ thuộc chéo vùng thì cần xuống cấp nhẹ nhàng ([[do-tin-cay-va-multi-region]]).
- Microservices cho phép fault isolation, nhưng chỉ khi kiến trúc chủ động cắt miền lỗi ([[monolith-va-microservices]]).
- Cache cục bộ vừa là công cụ hiệu năng vừa là lớp đệm khi backend hỏng ([[cache-va-invalidation]]).

## Liên quan
- [[google-2020-meet-30x]]
- [[walmart-2019-bcdr-microservices]] · [[allegro-2024-circuit-breaker]]
- [[do-tin-cay-va-multi-region]] · [[monolith-va-microservices]] · [[cache-va-invalidation]]
