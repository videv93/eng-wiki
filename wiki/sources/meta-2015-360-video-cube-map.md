---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-10-15 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2015/10/15/video-engineering/under-the-hood-building-360-video/"
tags: "360 video, Equirectangular, Cube map, Video encoding, Distributed encoding, Bit rate, Dedicated tier"
concepts: ["chi-phi-ha-tang"]
fulltext: true
---
# Under the hood: Building 360 video (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/10/15/video-engineering/under-the-hood-building-360-video/)

> Theo Facebook, 2015. Số liệu là theo Facebook. Hạ tầng video về sau: [[meta-2022-instagram-video-compute]].

## Bối cảnh
- 360 video ra mắt trên News Feed (2015). Layout truyền thống là equirectangular: hai cực bị kéo giãn, chứa nhiều pixel thừa (giống Nam Cực trên bản đồ phẳng). File gốc từ 4K trở lên, bit rate có thể trên 50 Mb/s (22 GB mỗi giờ; 3D stereo gấp đôi, 44 GB).

## Thay đổi chính
- **Đổi sang cube map:** filter video riêng chiếu từng pixel equirectangular sang sáu mặt cube: 25% trên → một mặt, 25% dưới → một mặt, 50% giữa → bốn mặt, rồi xếp thành hai hàng. Cùng lượng thông tin nhưng ít hơn 25% pixel mỗi frame; video 10 phút có khoảng 300 tỉ pixel phải chiếu.
- **Distributed encoding:** cắt video, encode trên nhiều máy rồi ghép lại không lỗi hình và không lệch tiếng. Chạy trên một tier máy riêng, task loading và phần cứng tối ưu cho job dài, nặng CPU và memory nhưng ít I/O.

## Vì sao
- Mỗi mặt cube không méo hình học, nên motion vector là đường thẳng như codec giả định và encode tốt hơn; pixel phân bố đều, không có cực thừa; chiếu lên cube khi xem cũng đơn giản.
- Workload 360 khác job video thường nên được tách tier và tune riêng.
- Bài không nêu cái giá của cube map hay của tier riêng; giới hạn còn treo là chưa tự phát hiện được video 360 lúc upload, vì ở quy mô Facebook chỉ 0,1% false positive đã là hàng nghìn video thường bị đánh nhầm.

## Bài học cho SWE
- Khi dữ liệu lớn có biểu diễn dư thừa thì đổi biểu diễn theo đúng giả định của tầng xử lý sau, ở đây là codec (vì vừa giảm kích thước vừa giúp tầng đó làm tốt hơn).
- Khi một loại job có profile tài nguyên khác hẳn phần còn lại (dài, nặng CPU, ít I/O) thì cho nó tier máy riêng (vì theo Facebook job video thường khác hẳn workload này).

## Liên quan
- [[chi-phi-ha-tang]]
- [[meta-2022-instagram-video-compute]] · [[meta-2015-live-video-broadcasting]]
