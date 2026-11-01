---
type: "source"
company: "SoundCloud"
year: 2021
year_note: "Ngày trên trang: Mar 11th, 2021 (sheet không ghi năm)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://developers.soundcloud.com/blog/building-a-healthy-on-call-culture"
tags: "on-call, rotation, tự nguyện, trả phí trực, hỗ trợ cấp 1 cấp 2, bàn giao, blameless, kích thước rotation"
concepts: ["xu-ly-su-co-va-on-call"]
fulltext: true
---
# Building a Healthy On-Call Culture

**[[soundcloud]] · 2021 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://developers.soundcloud.com/blog/building-a-healthy-on-call-culture)

## Bối cảnh
- Ở SoundCloud, không chỉ DevOps/SRE mà nhiều engineer sản phẩm trực on-call. Bài mô tả cách tổ chức đã đúc kết qua thử sai.

## Thay đổi chính
- **Tự nguyện và có trả phí:** trực ngoài giờ được trả theo giờ, cộng thêm theo giờ khi phải xử lý page.
- **Hai cấp:** mỗi rotation gồm engineer của một hoặc (thường) vài team; luôn có một on-call engineer cấp 1 cho mọi hệ của các team đó. Ai trong rotation cũng là cấp 2 cho hệ của team mình, theo kiểu cố gắng: được page bất cứ lúc nào nhưng không bắt buộc trả lời.
- **Nhịp:** ca thường dài một đến hai ngày. Theo SoundCloud, trực khoảng ba ngày mỗi tháng là tối ưu: nhiều hơn thì kiệt sức, ít hơn thì "rỉ sét". Từ đó rotation nên có 8–12 người, 10 là đẹp nhất (có rotation từng phải có danh sách chờ vì không muốn quá 10).
- Mỗi rotation có người quản trị (chính thức hoặc không) lo lịch, thay đổi nhân sự, lịch lễ; nhịp ca, giờ bàn giao, cách đổi ca do cả rotation quyết, nên mỗi rotation một khác.
- **Rotation không chạy theo sơ đồ tổ chức:** team nhập/tách/đổi bộ phận nhưng rotation ít đổi theo; các lần sắp lại cho khớp tổ chức thường dừng vì on-call engineer phản đối, do họ đã có hiểu biết sâu về các hệ trong rotation sau nhiều năm. Theo bài, điều này không thành vấn đề.
- **Văn hoá:** luôn được page người khác để hỏi (nhấn mạnh từ lúc onboarding); incident dài thì bàn giao sau khoảng 4 giờ hoặc sớm hơn khi mệt; dùng giờ làm việc để xử lý vấn đề nhỏ trước khi nó thành page ngoài giờ; học từ lỗi thay vì đổ lỗi.

## Vì sao
- Theo SoundCloud, người tự nhận trực (và được trả) có động lực hơn khi xử lý incident; trực trên hệ thật dạy engineer sản phẩm về hạ tầng và khiến họ viết hệ đáng tin, tài liệu tốt hơn. Incident nhỏ là buổi tập cho incident lớn.

## Bài học cho SWE
- Kích thước rotation có thể suy ngược từ tần suất trực mong muốn (khoảng 3 ngày/tháng → khoảng 10 người).
- Quyền được gọi người khác và giới hạn thời gian một người gánh incident cần được nói rõ thành quy tắc.
- Kiến thức tích luỹ của rotation là tài sản; sắp lại cho khớp sơ đồ tổ chức có giá.

## Liên quan
- [[xu-ly-su-co-va-on-call]]
- [[monzo-2019-tien-hoa-on-call]] · [[nubank-2019-on-call-dung-chung]] · [[soundcloud-2019-alert-theo-slo]] · [[monzo-2022-scaling-on-call]]
