---
type: "source"
company: "Dropbox"
year: 2020
year_note: "Ngày đăng 2020-04-20 (trên trang)."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://dropbox.tech/infrastructure/-testing-our-new-sync-engine"
tags: "Deterministic simulation, Property testing, Fuzzing, Rust futures"
concepts: ["kiem-thu-do-tin-cay", "embedded-database-va-local-first"]
fulltext: true
---
# Test ngẫu nhiên mà tái hiện được: cách Dropbox kiểm sync engine (Dropbox, 2020)

**[[dropbox]] · 2020 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://dropbox.tech/infrastructure/-testing-our-new-sync-engine)

> Theo Dropbox, 2020.

## Bối cảnh
Nucleus chạy trên hàng trăm triệu máy khác nhau, ca hiếm nào rồi cũng xảy ra. Test viết tay không liệt kê hết được. Hệ cũ có test ngẫu nhiên, nhưng lỗi không lặp lại được thì cũng không sửa được.

## Thiết kế để test được
Hệ cũ lưu **việc còn phải làm**. Nucleus lưu **điều đã quan sát**, bằng ba cây:
- cây trên server,
- cây trên đĩa,
- cây lần cuối hai bên giống nhau.

Cây thứ ba đóng vai điểm gốc khi merge: file có ở server mà không có ở hai cây kia là file mới, không phải file vừa bị xoá trên máy. Mục tiêu cũng dễ kiểm: ba cây phải giống nhau.

## Luật chung
Mọi quyết định ngẫu nhiên lấy từ một seed. Test hỏng thì in seed; chạy lại đúng seed và commit đó thì hỏng y như cũ. Mỗi đêm chạy hàng chục triệu lượt.

## Hai bộ test
- **CanopyCheck** chỉ kiểm phần lập kế hoạch. Nó sinh một cây rồi biến đổi để có hai cây kia, vì ba cây độc lập sẽ không chạm nhau. Khi hỏng, nó bỏ bớt node để tìm ca nhỏ nhất.
- **Trinity** kiểm cả engine: thay đĩa, network và đồng hồ bằng bản giả, đảo thứ tự trả lời, gây lỗi và giả lập crash.

## Vì sao điều kiện "ba cây bằng nhau" chưa đủ
Một engine xoá sạch mọi thứ cũng qua được test đó. Phải thêm luật như: file chỉ có trên server thì cuối cùng phải có ở cả ba nơi.

## Cái giá
- Đĩa giả bỏ qua hành vi thật của từng hệ điều hành; chạy trên đĩa thật chậm hơn khoảng 10 lần.
- Server giả có thể lệch với server thật; bộ test riêng nói chuyện với server thật chậm hơn khoảng 100 lần.
- Trinity khó thu nhỏ ca lỗi, vì đổi một chút là cả lịch chạy khác đi.

## Bài học cho SWE
- Khi muốn test ngẫu nhiên có ích thì làm hệ deterministic trước (vì lỗi không tái hiện được chỉ tốn thời gian).
- Khi viết điều kiện đúng cho test thì thử hỏi một hệ sai trắng trợn có qua được không (vì hội tụ không có nghĩa là không mất dữ liệu).

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[embedded-database-va-local-first]]
- [[dropbox-2020-viet-lai-sync-engine]] (vì sao có hệ mới)
