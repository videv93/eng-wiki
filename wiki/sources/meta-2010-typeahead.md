---
type: "source"
company: "Meta"
year: 2010
year_note: "Ngày đăng 2010-05-17 (trong URL); typeahead mới được thiết kế từ mùa thu 2009. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2010/05/17/web/the-life-of-a-typeahead-query/"
tags: "Typeahead, Search, Aggregator, Leaf service, Thrift, Browser cache, Memcached query cache, Dark testing, A/B testing"
concepts: ["ha-tang-tim-kiem", "load-test-va-capacity"]
fulltext: true
---
# The Life of a Typeahead Query (2010)

**[[meta]] · 2010 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2010/05/17/web/the-life-of-a-typeahead-query/)

> Số liệu là "theo Facebook", năm 2010.

## Bối cảnh
- Cuối 2009 Facebook muốn ô search hiện kết quả tốt ngay khi gõ, cho 400 triệu user. Ràng buộc: không chậm hơn typeahead cũ (chỉ tìm bạn bè), và vì Enter tự chọn kết quả đầu nên kết quả đầu phải gần như luôn đúng.

## Thay đổi chính
- **Bootstrap ở browser:** vừa focus ô search là tải sẵn bạn bè, page, group, app, event sắp tới vào cache của browser; nhiều query được trả lời không cần gọi server. Typeahead cũ cũng làm bước này nhưng dừng ở đó.
- **Aggregator:** request AJAX (kèm danh sách kết quả đã hiện) tới một service Thrift không state, không index; nó gửi song song tới nhiều leaf service rồi merge và rank theo model.
- **Leaf service chuyên biệt:** mỗi leaf chỉ tìm và rank theo vài feature. Service *global* (page, app, không cá nhân hoá) nên cache kết quả gần đây trong memcached; service *graph* tìm trong vùng lân cận của user trên đồ thị bạn bè. Thêm nguồn kết quả mới bằng cách thêm leaf.
- **Web tier:** aggregator chỉ trả id; web tier lấy dữ liệu từ memcache/MySQL để hiển thị và kiểm tra privacy từng kết quả. Kết quả trả về cũng được thêm vào cache của browser.
- **Dark test:** cho typeahead cũ gửi query tới hệ mới ở mỗi phím gõ; nhờ vậy thấy giới hạn network và phải đổi topology trước khi launch. UI (số kết quả theo chiều cao cửa sổ, link sang trang search, chuột hay bàn phím) chọn bằng A/B test và usability study định tính.

## Vì sao
- Search là bài toán chọn giữa performance, recall và relevance; ở đây performance đứng đầu: quá 100 ms là typeahead bị giật, chất lượng không bù được. Theo Facebook, đây là "real-time" theo nghĩa cũ: trả lời muộn là trả lời sai. Query nặng vẫn để cho trang kết quả.

## Bài học cho SWE
- Đẩy phần dữ liệu cá nhân hay dùng xuống client trước; server chỉ lo phần còn thiếu.
- Aggregator không state cộng leaf chuyên biệt giúp thêm nguồn kết quả mà không đụng phần còn lại.
- Dark traffic từ hệ cũ là cách rẻ để tìm giới hạn capacity trước launch.

## Liên quan
- [[ha-tang-tim-kiem]] · [[load-test-va-capacity]]
- [[meta-2013-graph-search]] · [[meta-2010-bigpipe]]
