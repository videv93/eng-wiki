---
type: "source"
company: "Uber"
year: 2021
year_note: "Năm theo queue; bản Wayback sớm nhất 2021-06-08."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/us/en/blog/scaling-api-gateway/"
tags: "API gateway, Code generation, Build, Merge conflict, Thrift, Go"
concepts: ["api-gateway-va-bff", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Khi API gateway của Uber nghẽn ở build, không phải ở request (Uber, 2021)

**[[uber]] · 2021 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/scaling-api-gateway/)

> Theo Uber, 2021. Phần 3 của series; bài không nêu thời gian build sau khi sửa.

## Bối cảnh
Edge Gateway là cửa vào chung cho mọi app của Uber. Kỹ sư khai báo endpoint trên UI, hệ thống **sinh code Go** rồi build thành một binary. Hàng trăm kỹ sư cùng sửa một gateway, với hơn 1.500 endpoint và hơn 25 triệu dòng code sinh ra.

## Điều đã nghẽn
- Sinh code tăng tuyến tính theo số endpoint, từ một phút lên hơn **hai giờ** cho mỗi thay đổi.
- Build binary mất hơn 30 phút.
- Nhiều endpoint dùng chung một file Thrift. Sửa file đó phải sinh lại mọi endpoint liên quan, gây merge conflict: tỉ lệ land thành công rơi từ **90% xuống 40%**.
- Team platform gần như không land được, có lúc phải chặn người khác vài giờ mỗi ngày.

## Thay đổi chính
Đường đi mới của một thay đổi endpoint:
1. Hệ thống chỉ sinh code cho phần thay đổi, chạy song song.
2. Test build một gateway chỉ chứa endpoint đang sửa.
3. Submit Queue land **chỉ config**, không land code sinh ra.
4. Một job định kỳ sinh code cho cả master và đẩy lên.

Thay đổi của team platform đi pipeline riêng với đủ integration test. Cắt bỏ kiểu Thrift không dùng giảm code hơn 50%.

## Vì sao
Code sinh ra nằm trong diff nên hai thay đổi không liên quan vẫn đụng nhau. Bỏ nó khỏi diff thì chỉ còn conflict khi hai người sửa cùng endpoint.

Uber đã nghĩ tới chia endpoint ra nhiều deployment nhưng tránh, để platform dễ vận hành.

## Cái giá
Mọi endpoint vẫn chung một binary và một lịch deploy. Master có lúc chứa config mà code chưa sinh theo.

## Bài học cho SWE
- Khi một gateway chung cho nhiều team thì theo dõi thời gian từ lúc sửa tới lúc land (vì nó nghẽn ở build và merge trước khi nghẽn ở traffic).
- Khi code được sinh từ config thì chỉ review và merge config (vì code sinh ra tạo conflict giả).

## Liên quan
- [[api-gateway-va-bff]] · [[ci-va-build-quy-mo-lon]]
- [[soundcloud-2021-bff]] (chia nhỏ thay cho một gateway)
