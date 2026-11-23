---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-06-15 (trong URL), ngày ra mắt Moments ở Mỹ. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/06/15/android/under-the-hood-building-moments/"
tags: "Moments, Client-driven data model, Optimistic update, Untyped blob, Delta sync, GraphQL, Flux, Shared C++, Djinni"
concepts: ["kien-truc-frontend", "doi-ngon-ngu-va-runtime"]
fulltext: true
---
# Under the hood: Building Moments (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/06/15/android/under-the-hood-building-moments/)

> Theo Facebook, 2015. Phần chọn công nghệ gợi ý ảnh (Bluetooth, location, nhận diện khuôn mặt) chỉ tóm một dòng; trang tập trung vào data model và cách chia sẻ code.

## Bối cảnh
- Moments giúp bạn bè trao nhau ảnh chụp chung. Bluetooth và location không đủ chính xác hay tiện, nên gợi ý dựa trên nhận diện khuôn mặt có sẵn của Facebook; ảnh riêng tư không được backup lên server cho tới khi user chọn sync.
- Team muốn đưa bản mới cho người dùng thật thử gần như mỗi tuần, UI luôn phản hồi ngay (không spinner chờ network), và ra iOS lẫn Android cùng lúc.

## Thay đổi chính
- **Business logic dời từ server về client.** Client mô tả data model; server chỉ lưu blob không có kiểu. Luồng một lần sync ảnh:
  1. Client tạo object có kiểu (photo, notification), lưu optimistic vào cache cục bộ; view model dựng từ cache theo kiểu Flux, giống hệt cho object optimistic và object đã lưu.
  2. Code sinh từ định nghĩa model chuyển object thành blob (type + payload) gửi lên server.
  3. Server reconcile, lưu, trả về bản "server truth"; client chuyển lại thành object có kiểu và thay bản optimistic.
  4. Người nhận đăng ký *queue* (mỗi moment là một queue, gán lúc tạo object, không đổi được); client delta sync bằng một GraphQL query, chỉ tải object mới hoặc đổi từ lần trước.
- **Chia sẻ code:** UI viết riêng từng platform, business logic chung bằng C++11 (`shared_ptr`, lambda). API một chiều: mutation fire-and-forget và hàm tính view model immutable; thêm cache khi profiling thấy chỗ tính lại. Android dùng Djinni (code generator viết lại để sinh model Java immutable, cache weak reference giảm GC); iOS bọc mỏng C++ từ Objective-C. Khoảng một phần ba code mỗi platform là C++ dùng chung.

## Vì sao
- Quản một hệ thay đổi nhanh dễ hơn hai hệ (client và server) cùng thay đổi nhanh; optimistic update làm sau thì tốn công và dễ lỗi, nên đặt vào thiết kế từ đầu. Kết quả theo bài: phần lớn tính năng mới không cần sửa server, mỗi tuần một milestone cho người dùng thử, app chạy được khi network kém và ở airplane mode. Bài không nêu cái giá của việc server không hiểu dữ liệu nó lưu.

## Bài học cho SWE
- Khi sản phẩm còn đổi hằng tuần, cân nhắc để client sở hữu data model và server lưu blob chung, vì mỗi tính năng khi đó chỉ sửa một nơi.
- Khi muốn UI không bao giờ chờ network, cho object optimistic và object từ server đi chung một đường dựng view, vì ghép optimistic update vào sau rất dễ sai.

## Liên quan
- [[kien-truc-frontend]] · [[doi-ngon-ngu-va-runtime]]
- [[meta-2015-react-native]] · [[meta-2020-messenger-lightspeed]]
