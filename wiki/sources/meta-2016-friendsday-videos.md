---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-02-08 (trong URL); Friends Day là 4/2/2016. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2016/02/08/video-engineering/under-the-hood-shipping-friendsday-videos/"
tags: "Friends Day, Video generation, Load testing, Capacity planning, Shared infrastructure, Blocklist, Throttling, Staggered rollout, CDN, React Native"
concepts: ["load-test-va-capacity", "deploy-va-release-an-toan"]
fulltext: true
---
# Under the hood: Shipping #friendsday videos (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/02/08/video-engineering/under-the-hood-shipping-friendsday-videos/)

> Theo Facebook, 2016. Số liệu là theo Facebook. Phần chọn ảnh bằng tín hiệu và image understanding chỉ tóm ngắn.

## Bối cảnh
- Sinh nhật 12 năm (4/2/2016), Facebook gửi hàng trăm triệu video cá nhân hoá (hơn 2 tỉ lượt xem khi viết bài). Ba bước: chọn ảnh cho từng người, render video, hiện đúng ngày, không được làm ảnh hưởng traffic thường.

## Thay đổi chính
- **Load test pipeline sinh video** trên profile của chính team: tải lên database khi lấy và xếp hạng dữ liệu, CPU/RAM mỗi video, thời gian, số process mỗi máy, để ra kích thước cluster và tổng thời gian. Tối ưu thời gian hiện ảnh trong renderer nhanh khoảng 2,8 lần; multithread giảm 69% thời gian xử lý. Capacity tính cả IOPS storage, bandwidth ở mức cluster và backbone, điện của từng region; kết quả load test khớp sát dự đoán.
- **Chạy trên hạ tầng dùng chung, không cấp capacity cố định:** hệ thống tự động chọn máy không làm phiền service khác theo yêu cầu capacity từ load test; theo dõi bất thường về điện, CPU, bandwidth, tự blocklist máy vi phạm và chuyển job sang máy khác. Có throttle cho cả sinh lẫn phát video để rút sản phẩm lại khi có vấn đề.
- **Chọn nội dung:** loại người yêu cũ, người bị block; image understanding chọn ảnh có người nhìn rõ.
- **Rollout so le** vì phải có đúng ngày 4/2, không sớm hơn: né giờ cao điểm từng châu lục để không quá tải CDN. Châu Á nhiều múi giờ nên dễ; Mỹ Latin dồn vào một múi giờ nên phải mở mạnh hơn vào giờ thấp điểm. Trong 36 giờ luôn có người theo dõi traffic và health metric; chỉ vài lỗi đêm đầu.
- UI Android/iOS viết dưới một tháng bằng React Native (một trong những tính năng React Native đầu tiên trong app Facebook Android), xong trước Giáng sinh để có sẵn trong app trên điện thoại mới.

## Vì sao
- Không trải rollout ra nhiều ngày được, nên phải trải theo giờ và vùng; bài học từ video Look Back các năm trước là loại video này viral ngay và kéo traffic toàn cầu đổ về. Bài không nêu cái giá của việc chạy trên hạ tầng dùng chung.

## Bài học cho SWE
- Khi một sự kiện một lần cần capacity lớn thì load test từng tài nguyên (CPU, IOPS, bandwidth, điện) rồi mượn máy dùng chung có tự động blocklist và throttle (vì vừa không phải giữ capacity riêng vừa rút lại được khi lỗi).
- Khi ngày ra mắt cố định thì trải rollout theo múi giờ và giờ thấp điểm của từng vùng (vì không còn trục thời gian nhiều ngày để mở dần).

## Liên quan
- [[load-test-va-capacity]] · [[deploy-va-release-an-toan]]
- [[meta-2015-react-native-android]] · [[meta-2015-360-video-cube-map]]
