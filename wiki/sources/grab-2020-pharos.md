---
type: "source"
company: "Grab"
year: 2020
year_note: "Ngày đăng 2020-12-22 (trên trang)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/pharos-searching-nearby-drivers-on-road-network-at-scale"
tags: "KNN, Road network, Adaptive radix tree, In-memory, Eventual consistency"
concepts: ["geospatial", "he-thong-do-tre-thap"]
fulltext: true
---
# Pharos: tìm tài xế gần nhất theo đường đi, không theo đường chim bay (Grab, 2020)

**[[grab]] · 2020 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.grab.com/pharos-searching-nearby-drivers-on-road-network-at-scale)

> Theo Grab, 2020.

## Bối cảnh
Hệ trước của Grab, Sextant, chia vùng thành lưới và tìm tài xế theo **đường chim bay**. Nó chịu tải tốt nhưng có thể chọn người gần trên bản đồ mà xa trên đường. Vị trí lại đổi từng giây, vì xe có thể chạy hơn 20 m/s.

## Dữ liệu nằm thế nào
Pharos nạp đồ thị đường từ OpenStreetMap vào RAM, chia theo thành phố và loại phương tiện, mỗi phần hai replica ở hai AZ. GPS thường lệch khỏi đường, nên mỗi vị trí được **chiếu lên đoạn đường gần nhất**.

Hai adaptive radix tree giữ hai chiều: từ tài xế ra đoạn đường, và từ đoạn đường ra các tài xế trên đó. Cấu trúc này hợp với key là số và ít tốn RAM.

## Một lần tìm
1. Pharos chụp lại gốc của hai cây, nên cập nhật đến sau không ảnh hưởng.
2. Chiếu điểm đón lên đường và bắt đầu từ đoạn đường đó.
3. Lấy tài xế trên đoạn gần nhất, lọc theo điều kiện.
4. Mở rộng sang đoạn kề, luôn lấy đoạn gần nhất trước.
5. Dừng khi đủ người hoặc hết bán kính, ví dụ 3 km.

## Vì sao
Mở rộng dần trên đồ thị cho ra đúng thứ tự theo đường đi, và chỉ chạm vào phần đường quanh khách.

## Đổi consistency lấy throughput
Proxy gửi cập nhật cho các replica khác; bị mất thì **không gửi lại**. Vị trí mới sẽ tới ngay sau đó, và lệch một chút không ảnh hưởng đáng kể việc phân tài xế.

## Kết quả và giới hạn
P99 10 ms cho cập nhật, 50 ms cho tìm kiếm (2020).
- Việc ghi vào cây phải giữ lock, chưa chạy song song được.
- Chia theo thành phố nên không ghép được tài xế ở thành phố bên cạnh.

## Bài học cho SWE
- Khi "gần" có nghĩa nghiệp vụ là thời gian tới nơi thì index trên đồ thị đường (vì đường chim bay chọn sai người).
- Khi dữ liệu tự làm mới liên tục thì chấp nhận mất một lần cập nhật (vì cơ chế gửi lại đắt hơn giá trị của một vị trí sắp cũ).

## Liên quan
- [[geospatial]] · [[he-thong-do-tre-thap]]
- [[gojek-2022-geo-search-10x]] (cùng câu hỏi, trên Redis)
