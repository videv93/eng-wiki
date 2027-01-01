---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-12-03 (trong URL); Live for Facebook Mentions ra mắt 8/2015. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2015/12/03/ios/under-the-hood-broadcasting-live-video-to-millions/"
tags: "Live video, HLS, RTMP, Edge cache, Origin cache, Request coalescing, Thundering herd, nginx-rtmp, Push model, Latency"
concepts: ["hot-partition-va-thundering-herd", "realtime-va-fan-out", "cdn-va-edge"]
fulltext: true
---
# Under the hood: Broadcasting live video to millions (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/12/03/ios/under-the-hood-broadcasting-live-video-to-millions/)

> Theo Facebook, 2015. Số liệu là theo Facebook. Hệ thống live về sau: [[meta-2020-live-streaming]].

## Bối cảnh
- Live for Facebook Mentions (8/2015) cho người nổi tiếng phát live tới hàng triệu follower cùng lúc (có lần hơn một triệu người xem). Live cho người thường (12/2015, thử trên một phần nhỏ iPhone ở Mỹ) cần latency thấp vì người xem là nhóm nhỏ, muốn trò chuyện gần realtime.

## Thay đổi chính
- **HLS qua hai cache layer:**
  1. Player xin lần lượt segment HLS dài 3 giây.
  2. HTTP proxy ở edge data center trả từ edge cache nếu có.
  3. Miss thì hỏi origin cache, miss nữa mới tới server giữ stream; response được cache ở mỗi layer.
  - Hơn 98% segment có sẵn ở edge, nhưng khoảng 1,8% vẫn lọt qua.
- **Request coalescing:** edge chỉ cho request đầu tiên đi tiếp, giữ các request sau trong queue và trả cache hit khi segment về; origin làm y vậy với request từ nhiều edge.
- **RTMP cho live của người thường:** TCP connection giữ suốt buổi phát, push model; video và audio cắt chunk 4 KB đan xen (ở 500 Kbps mỗi chunk khoảng 64 ms, so với segment HLS 3 giây). Broadcaster gửi ngay khi encode xong một chunk. Lag giảm 5 lần, latency 2–3 giây. Facebook tự sửa module nginx-rtmp và viết RTMP proxy.

## Vì sao
- Video thường được xem rải rác theo thời gian, viral thì thấy trước; live thì rất nhiều người xin cùng một segment cùng lúc khi nó chưa vào cache, nên mọi miss dồn về một server. Giữ request trùng lại ở mỗi tầng biến N miss thành một.
- Cái giá: phần lớn sản phẩm live dùng HLS vì dựa trên HTTP và tích hợp sẵn với mọi CDN; chọn RTMP nghĩa là tự dựng và vận hành đường đi riêng.

## Bài học cho SWE
- Khi nhiều client xin cùng một object mới cùng lúc thì coalesce request ở mỗi cache layer: một request đi tiếp, số còn lại chờ (vì hit rate cao vẫn để lọt đủ miss làm sập origin).
- Khi latency là yêu cầu chính thì cân nhắc push với chunk nhỏ thay vì pull theo segment (vì độ dài segment đặt sàn cho latency).

## Liên quan
- [[cdn-va-edge]]
- [[hot-partition-va-thundering-herd]] · [[realtime-va-fan-out]]
- [[meta-2020-live-streaming]] · [[meta-2015-360-video-cube-map]] · [[meta-2011-live-commenting]]
