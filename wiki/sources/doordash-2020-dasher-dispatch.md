---
type: "source"
company: "DoorDash"
year: 2020
year_note: "Ngày 2020-02-28 trong URL."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://doordash.engineering/2020/02/28/next-generation-optimization-for-dasher-dispatch-at-doordash/"
tags: "Dispatch, Mixed-integer programming, Solver, Shadow comparison"
concepts: ["geospatial", "migration-khong-downtime"]
fulltext: true
---
# DoorDash đổi thuật toán ghép tài xế mà không chạy thí nghiệm (DoorDash, 2020)

**[[doordash]] · 2020 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://doordash.engineering/2020/02/28/next-generation-optimization-for-dasher-dispatch-at-doordash/)

> Theo DoorDash, 2020. Các mức nhanh hơn là benchmark trên bài toán của họ.

## Bối cảnh
Hệ dispatch chọn tài xế cho từng đơn, nhiều lần mỗi phút. Bản cũ coi đây là bài toán ghép cặp và giải bằng **thuật toán Hungarian**, có hai giới hạn:
- quá chậm với bài lớn, nên phải chia nhỏ theo khu vực;
- mỗi lần chỉ gán được một đơn, không ghép nhiều đơn vào một chuyến.

## Thay đổi chính
DoorDash viết lại thành bài toán tối ưu có biến nguyên và mua một solver thương mại. Solver này nhanh hơn thuật toán cũ tới 10 lần, và nhanh hơn solver open source trung bình 34 lần. Nhiều đơn một chuyến chỉ còn là thêm ràng buộc.

## Chuyển đổi
Dispatch quá quan trọng để thử bằng A/B test, và A/B test không cho thấy khác nhau ở từng quyết định. Thay vào đó:
1. Đặt solver mới sau cùng một interface với bản cũ.
2. Viết một optimizer thứ ba chạy **cả hai**, luôn trả kết quả của bản cũ.
3. Ghi log mọi chỗ khác nhau và bên nào tốt hơn.

Hai bên khớp hơn 99%; phần lệch là những ca có nhiều đáp án tốt ngang nhau. Vậy là đủ để đổi.

## Vì sao giải nhanh hơn lại có ích
Chia theo khu vực làm mất các cặp nằm hai bên ranh giới. Solver nhanh cho phép giải vùng lớn hơn trong cùng thời gian, nên ít ranh giới hơn và quyết định tốt hơn.

## Cái giá
Phụ thuộc vào một sản phẩm trả phí. Chất lượng kết quả còn phụ thuộc vào các model dự đoán đưa hệ số vào. Bài không nêu tác động đo được lên thời gian giao hàng.

## Bài học cho SWE
- Khi thay một thành phần có đầu vào và đầu ra rõ thì chạy song song và so từng kết quả (vì A/B test chỉ cho biết trung bình).
- Khi phải chia bài toán theo vùng thì tính cả phần mất ở ranh giới (vì chia nhỏ để kịp giờ cũng làm lời giải kém đi).

## Liên quan
- [[geospatial]] · [[migration-khong-downtime]]
- [[grab-2020-pharos]] (bước trước đó: tìm ứng viên quanh điểm đón)
