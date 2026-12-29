---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-03-09 (trong URL); kể quá trình từ Places 2010, composer mới 8/2011 tới timeline map. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2012/03/09/core-infra/under-the-hood-building-the-location-api/"
tags: "Places, Geo index, Polygon, Prefix index, Ranking, Fan-out fetch, Privacy check, Map pin clustering"
concepts: ["ha-tang-tim-kiem", "geospatial"]
fulltext: true
---
# Under the Hood: Building the Location API (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/03/09/core-infra/under-the-hood-building-the-location-api/)

> Theo Facebook, 2012. Tám engineer từ các team Timeline, Places, mobile, search, tagging.

## Bối cảnh
- Places (2010) chỉ cho check-in tại chỗ: xin GPS, lấy place quanh vị trí hiện tại. Mọi place nằm trong memory, mỗi place index vào một polygon nhỏ của địa cầu.
- Từ 8/2011, location thành metadata gắn được vào mọi nội dung (ảnh đi du lịch, check-in quá khứ), nên search phải tìm place ở bất kỳ đâu, không phụ thuộc vị trí hiện tại.

## Thay đổi chính
- **Index place toàn cầu:** mỗi place gắn vào bốn polygon kích thước tăng dần và vào ba chữ cái đầu của mỗi từ trong tên. Query lấy place khớp ba chữ đầu, giao với place trong bốn polygon chứa vị trí user; tuỳ use case thì ưu tiên gần hoặc search toàn cầu. Mỗi place lưu nhiều feature để ranking (check-in, like, giờ mở cửa ước tính).
- **Fetch cho timeline map:** trang thường chỉ cần 20–30 mục gần nhất, còn map cần mọi nội dung có location. Một server lấy ID mọi nội dung hiển thị được, chia thành chunk, gửi mỗi chunk tới server khác để fetch dữ liệu và kiểm privacy, rồi gộp kết quả.
- **Gộp pin trên map:** hai pin chỉ gộp khi mỗi pin là láng giềng gần nhất của pin kia; lặp tới khi hết pin chồng nhau.
- **Gợi ý location** cho album cũ: quét tiêu đề và trường location tìm tên thành phố, quốc gia, rồi hỏi user xác nhận.
- **API** cho app (có quyền của user) ghi nội dung có location lên map, đọc place của user và bạn bè, và dùng place search chung.

## Vì sao
- Search không còn bị khoanh theo GPS nên tập ứng viên tăng mạnh; index theo prefix tên cộng nhiều cấp polygon giữ lookup nhanh, và ranking trở nên quan trọng. Hệ quả phụ: điện thoại không có GPS cũng check-in được.
- Gộp pin chồng nhau bất kỳ làm lệch thứ tự pin; luôn gộp cặp gần nhất thì deterministic nhưng quá chậm, nên chọn quy tắc láng giềng gần nhất của nhau.

## Bài học cho SWE
- Khi một trang cần toàn bộ dữ liệu thay vì một trang phân trang, tách bước lấy ID khỏi bước fetch và chia chunk cho nhiều server, vì một request không còn bị chặn trên lượng dữ liệu cố định.
- Khi bỏ ràng buộc vị trí khỏi geo search, thêm index theo tên và nhiều cấp vùng, vì tập ứng viên toàn cầu quá lớn để lọc chỉ bằng một polygon.

## Liên quan
- [[ha-tang-tim-kiem]]
- [[geospatial]]
- [[meta-2012-timeline]] · [[meta-2010-typeahead]]
