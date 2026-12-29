---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-07-31 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/07/31/android/improving-facebook-s-performance-on-android-with-flatbuffers/"
tags: "FlatBuffers, JSON, Jackson, Android, Serialization, mmap, Mutation buffer, Flat Models, Disk cache"
concepts: ["kien-truc-frontend", "cache-va-invalidation", "rpc-va-schema-evolution"]
fulltext: true
---
# Improving Facebook's performance on Android with FlatBuffers (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/07/31/android/improving-facebook-s-performance-on-android-with-flatbuffers/)

> Theo Facebook, 2015. Số liệu là theo Facebook. Cùng giai đoạn tối ưu client: [[meta-2015-ios-scroll-performance]], [[meta-2015-moments-client-data-model]].

## Bối cảnh
- App Android không tải cả social graph mà tải một node kèm các kết nối thành một cây (story → actor, feedback, attachment) và lưu thẳng cây đó; chuẩn hoá vào bảng SQLite không thực tế vì có quá nhiều kiểu query cây từ backend.
- Lưu bằng JSON và parse bằng Jackson gặp ba vấn đề (2015): parse 20 KB mất 35 ms, quá một frame 16,6 ms nên scroll từ disk cache bị giật; khởi tạo parser 100–200 ms làm chậm app start; parse 20 KB cấp phát khoảng 100 KB object tạm, đè lên garbage collector.

## Thay đổi chính
- **FlatBuffers làm format lưu trữ:** mỗi object có vtable chứa offset tới dữ liệu từng field, nên đọc một field con mà không deserialize cả cây và không tạo object trung gian. File được mmap, chỉ phần cần đọc mới nạp vào memory.
- **Mutation buffer:** FlatBuffers immutable, nên Facebook ghi thay đổi riêng theo vị trí tuyệt đối trong buffer gốc (mutation index + mutation data). Khi đọc, kiểm mutation buffer trước rồi mới tới buffer gốc; nhờ vậy sửa nhỏ (đổi friendship status) không phải tải lại cả story.
- **Flat Models:** dùng cùng format cho network, storage và in-memory, bỏ memory cache và lớp chuyển đổi giữa UI và storage:
  1. UI đọc thẳng từ storage qua Android cursor (đường storage → UI là hot path).
  2. Application logic và networking nằm dưới storage, chạy ở background thread, ghi kết quả vào storage trước.
  3. Content provider notification báo UI vẽ lại; UI và logic không gọi nhau trực tiếp.
- Kết quả sau sáu tháng chuyển phần lớn app: load một story từ disk cache 35 ms → 4 ms, cấp phát tạm giảm 75%, cold start nhanh hơn 10–15%, dung lượng lưu trữ giảm 15%.

## Vì sao
- Chi phí nằm ở bước biến đổi: JSON phải parse thành Java object trước khi UI dùng được, sinh nhiều object nhỏ và tốn thời gian; format truy cập trực tiếp bỏ hẳn bước đó.
- Memory cache dựng để che chi phí deserialize lại giữ nhiều hơn mức UI cần, trong khi nhiều máy Android giới hạn 48 MB mỗi app; UI nhận dữ liệu từ nhiều nguồn trên nhiều thread thì dễ overdraw và khó giữ threading model đơn giản.
- Bài không nêu cái giá của Flat Models hay của việc tự dựng mutation buffer.

## Bài học cho SWE
- Khi parse là bottleneck trên client thì chọn format đọc trực tiếp (offset + mmap) thay vì parser nhanh hơn (vì cái tốn là tạo object và GC chứ không chỉ tốc độ parse).
- Khi UI phải hợp dữ liệu từ cache, network và thay đổi cục bộ thì cho mọi logic ghi vào một storage rồi để UI chỉ phản ánh storage (vì hai tầng không nói chuyện trực tiếp thì không phải xử lý từng kịch bản thay đổi).

## Liên quan
- [[rpc-va-schema-evolution]]
- [[kien-truc-frontend]] · [[cache-va-invalidation]]
- [[meta-2015-moments-client-data-model]] · [[meta-2015-ios-scroll-performance]] · [[meta-2014-news-feed-ios-faster]]
