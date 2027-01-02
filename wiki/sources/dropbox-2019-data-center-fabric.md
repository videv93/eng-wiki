---
type: "source"
company: "Dropbox"
year: 2019
year_note: "Ngày trên trang: 2019-01-23."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://dropbox.tech/infrastructure/the-scalable-fabric-behind-our-growing-data-center-network"
tags: "Data center, Clos, BGP, ECMP, Failure domain"
concepts: ["dns-va-network", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Từ bốn switch lớn sang fabric bốn plane (Dropbox, 2019)

**[[dropbox]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://dropbox.tech/infrastructure/the-scalable-fabric-behind-our-growing-data-center-network)

> Theo Dropbox, 2019.

## Bối cảnh
Mỗi cluster của Dropbox nối các rack vào bốn router chassis. Số rack tối đa bị chặn bởi số cổng của chassis. Muốn thêm cluster thì phải để dành sẵn cổng trống ở tầng trên. Chassis có nhiều card bên trong nên tìm lỗi cũng lâu.

## Thay đổi chính
Fabric ba tầng, mọi thiết bị dùng cùng một loại chip (32 cổng 100G):

| Khối | Số lượng |
|---|---|
| Rack mỗi pod | 16 |
| Pod | 16, mở được tới 31 (gần 500 rack) |
| Pod switch mỗi pod | 4 |
| Spine switch | 64, chia đều cho 4 plane |

**Plane là đơn vị để hỏng.** Mỗi rack nối một đường 100G vào từng plane. Packet vào plane nào thì ở lại plane đó. Mất trọn một plane thì network còn 75% và vẫn khoẻ. Các plane còn được đặt ở hai dãy tủ có nguồn điện riêng.

**BGP ở mọi chỗ** (eBGP), thay cho tổ hợp iBGP, route reflector và IS-IS cũ. Traffic chia đều bằng ECMP.

## Hỏng một thiết bị thì mất gì
| Hỏng | Trước | Sau |
|---|---|---|
| Một switch trên rack | **Mọi rack** trong cluster mất 25% uplink | Chỉ 16 rack của pod đó mất 25% |
| Một spine switch | như trên | 1/16 capacity của một plane |
| Một switch nối ra ngoài | — | 25% traffic ra vào fabric; traffic nội bộ không sao |

## Cái giá
Vài nghìn sợi cáp giữa các switch, và khoảng cách bị giới hạn bởi loại module quang đã chọn. Muốn trải qua nhiều phòng thì phải đổi module. Bài không nêu chi phí so với chassis.

## Bài học cho SWE
- Khi chọn giữa ít khối lớn và nhiều khối nhỏ thì tính phần mất đi khi một khối hỏng (vì cùng 25% nhưng cho 16 rack khác hẳn cho cả cluster).
- Khi chia dự phòng thành nhóm thì tách cả nguồn điện và chỗ đặt (vì nhóm độc lập trên sơ đồ vẫn có thể chung một tủ điện).

## Liên quan
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]]
- [[linkedin-2016-project-altair]] · [[meta-2014-data-center-fabric]] · [[dropbox-2017-backbone-network]]
