---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-06-02 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2016/06/02/web/safety-check-streamlining-deployment-around-the-world/"
tags: "Safety Check, Push model, Social graph, Breadth-first search, Async tier, Rate limiting, QPS, Shadow launch, Messenger bot, Automation"
concepts: ["realtime-va-fan-out", "load-shedding-va-backpressure", "kiem-thu-do-tin-cay"]
fulltext: true
---
# Safety Check: Streamlining deployment around the world (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/06/02/web/safety-check-streamlining-deployment-around-the-world/)

> Theo Facebook, 2016. Số liệu là theo Facebook.

## Bối cảnh
- Safety Check ra mắt năm 2014 (lần đầu 12/2014, bão Ruby). 1–5/2016 đã kích hoạt 17 lần, so với 11 lần cộng cả 2014 và 2015.
- Safety Check là push: chủ động gửi notification cho người có thể đang ở vùng bị ảnh hưởng, từ thành phố 60.000 dân ở Canada tới hơn 20 triệu người ở Ecuador. Reverse index vị trí tốn storage và compute cho một sản phẩm hiếm khi chạy; async job quét mọi profile thì phí với vùng nhỏ.

## Thay đổi chính
1. **News Feed hook tìm người đầu tiên:** khi kích hoạt, hook chạy sau mỗi lần tải News Feed; ai trong vùng thì nhận prompt và notification.
2. **Async tier duyệt bạn bè kiểu BFS:** job duyệt bạn của người A; bạn B trong vùng nhận push notification và được schedule job đệ quy. Người đã mời không duyệt lại. Graph khoảng 100.000 người xong trong vài phút; hàng triệu người mất 10–15 phút khi chạy hết công suất.
3. **Rate-limiting service đặt "speed limit":** với giả định 500 bạn mỗi người, ba tầng đã hơn 125 triệu job. Throttling của async tier chặn được nhưng bắn alert cần kỹ sư xử lý tay; service counting mới từ chối request theo xác suất khi vượt QPS đã định, cho mọi data center.
4. **Vài giây đầu chỉ đếm:** counter cần vài giây để sync giữa region nên lúc đầu trông như 0; Facebook chỉ tăng counter, sau khoảng 5 giây mới schedule job.
5. **Shadow launch mỗi 12 giờ:** chạy thuật toán mời trên nhiều vùng, thiết bị, điều kiện network, ghi vào database thay vì gửi; so số người tìm được với ngưỡng lịch sử rồi báo team.
6. **Tool nội bộ và Crisis Bot:** thay việc kỹ sư nhập tay và chạy SQL, team đã đào tạo ở nhiều múi giờ tự kích hoạt; bot trên Messenger theo dõi launch và trả report.

## Vì sao
- Bạn bè thường gần nhau về địa lý, nên BFS từ một người trong vùng tìm ra người khác mà không cần index hay quét mọi profile.
- Sản phẩm khác chạy hết code path trong 48–72 giờ sau deploy; Safety Check chạy hiếm và dồn, nên phải tự tạo traffic thử. Kích hoạt tay thì phụ thuộc vài người ở một múi giờ.
- Bài không nêu cái giá của cách BFS cộng rate limit; phương án bị loại là reverse index, vì tốn nhiều storage và compute cho một sản phẩm hiếm khi launch.

## Bài học cho SWE
- Khi job đệ quy có thể nở theo cấp số thì đặt rate limit theo QPS chung mọi data center (vì throttling mặc định bắn alert buộc kỹ sư xử lý tay).
- Khi tính năng chạy hiếm nhưng phải sẵn sàng tức thì thì chạy shadow launch định kỳ, ghi log thay vì gửi (vì không có traffic thật để biết code path còn chạy khi hạ tầng đổi liên tục).

## Liên quan
- [[realtime-va-fan-out]] · [[load-shedding-va-backpressure]] · [[kiem-thu-do-tin-cay]]
- [[meta-2013-tao]] · [[meta-2015-multifeed-redesign]]
