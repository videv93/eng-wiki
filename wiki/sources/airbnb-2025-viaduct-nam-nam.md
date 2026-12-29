---
type: "source"
company: "Airbnb"
year: 2025
year_note: "Năm lấy từ danh sách nguồn; bài nói năm năm kể từ 11/2020."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://airbnb.tech/infrastructure/viaduct-five-years-on-modernizing-the-data-oriented-service-mesh/"
tags: "GraphQL, Viaduct, Modularity, Kotlin, Shuffle sharding"
concepts: ["api-design-va-graphql", "monolith-va-microservices", "migration-khong-downtime"]
fulltext: true
---
# Viaduct: để business logic ngay trong server GraphQL, và cái giá sau năm năm (Airbnb, 2025)

**[[airbnb]] · 2025 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://airbnb.tech/infrastructure/viaduct-five-years-on-modernizing-the-data-oriented-service-mesh/)

> Số liệu là theo Airbnb, 2025.

## Bối cảnh
Viaduct là một server GraphQL chung cho cả công ty. Từ 2020 tới 2025, traffic tăng tám lần, hơn 130 team có code trong đó, tổng cộng hơn 1,5 triệu dòng. Hơn 75% request là nội bộ.

Khác với lời khuyên thường gặp rằng server GraphQL nên mỏng, Viaduct **mời các team đặt business logic vào**. Team khỏi vận hành service riêng. Để không thành monolith rối, module không gọi thẳng code của nhau mà **query nhau qua GraphQL**.

Ví dụ: team Messaging muốn thêm `displayName` vào `User`. Họ khai cần `firstName` và `lastName`, không cần biết team nào cung cấp.

## Vấn đề
Trong nhiều năm, tính năng được thêm theo từng yêu cầu. Kết quả:
- Có quá nhiều cách làm cùng một việc, team mới không biết chọn cách nào.
- Ranh giới giữa framework và code chạy trên nó rất yếu, nên sửa framework là làm phiền mọi team.

## Thay đổi chính
- **Chỉ còn hai kiểu resolver**, cho node và cho field. Chọn kiểu nào do schema quyết định.
- **Tách engine khỏi API cho developer.** Engine chỉ thấy dữ liệu dạng map không kiểu; class Kotlin có kiểu chỉ là vỏ mỏng ở ngoài. Từ đó hai phía sửa độc lập.

## Migration
Không thể đổi hơn một triệu dòng một lần. Họ chạy **API cũ và mới song song trên cùng engine mới**. Team được hưởng engine nhanh hơn ngay, còn đổi API thì từ từ. Phải nuôi hai API cũng buộc engine giữ được giao diện chung.

## Kết quả và cái giá
Số phút incident giảm một nửa, chi phí tăng tuyến tính theo QPS. Một dispatcher chia tải theo shuffle sharding để giới hạn blast radius. Thời gian build là cuộc chiến thường trực, tới mức phải sinh thẳng bytecode. Lúc viết bài, API mới vẫn ở mức alpha.

## Bài học cho SWE
- Khi nhiều team chung một process thì cho họ gọi nhau qua schema (vì phụ thuộc thẳng vào code sẽ khoá các team lại).
- Khi thay platform thì đổi phần dưới trước, giữ API cũ ở trên (vì lợi ích tới ngay mà không chờ ai sửa code).

## Liên quan
- [[api-design-va-graphql]] · [[monolith-va-microservices]] · [[migration-khong-downtime]]
- [[zalando-2021-graphql-ubff]] (chọn ngược lại: cấm business logic) · [[netflix-2020-graphql-federation]]
