---
type: "source"
company: "Amazon"
year: 2020
year_note: "Trang không ghi ngày; năm theo bản Wayback sớm nhất (2020-01-06)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://aws.amazon.com/builders-library/workload-isolation-using-shuffle-sharding"
tags: "Shuffle sharding, Route 53, DNS, DDoS, Blast radius"
concepts: ["cell-based-va-blast-radius", "multi-tenancy-va-co-lap-tenant"]
fulltext: true
---
# Shuffle sharding: mỗi khách của Route 53 một tổ hợp server riêng (Amazon, 2020)

**[[amazon]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://aws.amazon.com/builders-library/workload-isolation-using-shuffle-sharding)

> Theo Amazon, bài trong Builders' Library.

## Bối cảnh
Khi xây Route 53, Amazon phải chịu DDoS nhắm vào từng domain. Mua thiết bị lọc cho mọi domain tốn hàng chục triệu USD và thêm nhiều tháng; chỉ thêm server thì thua, vì kẻ tấn công thêm client giả rẻ hơn nhiều.

## Ba cách chia worker
Ví dụ của bài có tám worker:
1. **Không chia:** một request độc hại hạ lần lượt từng worker khi các worker còn lại gánh thay. Ảnh hưởng 100%.
2. **Chia bốn shard, mỗi shard hai worker:** ảnh hưởng 25%, nhưng mỗi shard phải chừa nhiều công suất hơn.
3. **Shuffle sharding:** mỗi khách nhận một cặp worker bất kỳ, các cặp được chồng nhau một phần. Có 28 cặp, nên chỉ khách trùng cả cặp mới mất hẳn dịch vụ, khoảng 1/28.

## Áp dụng ở Route 53
Công suất được chia thành 2.048 name server ảo, mỗi domain nhận bốn. Số tổ hợp đủ lớn để không domain nào chung quá hai name server với domain khác. Khi một domain bị tấn công, Amazon nhận ra nó và chuyển sang công suất dành riêng cho tấn công.

## Vì sao
Số tổ hợp tăng nhanh hơn nhiều so với số worker, nên hệ càng lớn càng cô lập tốt, trong khi số server không đổi.

## Cái giá
Cách này chỉ có tác dụng khi **client biết retry** sang worker khác trong phần của mình. Bài không nêu số liệu về một cuộc tấn công thật, hay cách giữ tải đều khi khách có kích thước khác nhau.

## Bài học cho SWE
- Khi nhiều khách dùng chung một fleet thì cho mỗi khách một tổ hợp nhỏ (vì request độc hại chỉ chạm được các worker của khách đó).
- Khi chọn shuffle sharding thì kiểm retry phía client trước (vì phần chồng nhau vẫn hỏng một nửa).

## Liên quan
- [[cell-based-va-blast-radius]] · [[multi-tenancy-va-co-lap-tenant]]
- [[grafana-2021-shuffle-sharding-cortex]] (áp dụng lại và đo đánh đổi)
