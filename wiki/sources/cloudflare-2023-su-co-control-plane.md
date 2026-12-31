---
type: "source"
company: "Cloudflare"
year: 2023
year_note: "Incident từ 2/11 tới 4/11/2023, theo nội dung bài."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage/"
tags: "Data center, Disaster recovery, Hidden dependency, Kafka, ClickHouse"
concepts: ["su-co-va-postmortem", "do-tin-cay-va-multi-region", "hot-partition-va-thundering-herd"]
fulltext: true
---
# Một data center mất điện, và những dependency chưa ai thử tắt (Cloudflare, 2023)

**[[cloudflare]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage/)

> Mô tả là theo Cloudflare, 2023. Phần nguyên nhân mất điện được chính bài gọi là suy đoán có cơ sở, vì nhà vận hành data center chưa xác nhận.

## Bối cảnh
Control plane và analytics của Cloudflare chạy ở ba data center quanh Hillsboro. Nhóm dịch vụ quan trọng nằm trên một cluster high availability trải cả ba nơi. Traffic của khách đi qua network toàn cầu nên không bị ảnh hưởng.

## Điều gì xảy ra
1. Công ty điện bảo trì đột xuất một đường vào PDX-04. Bên vận hành bật máy phát mà không báo Cloudflare.
2. Một lỗi chạm đất làm ngắt cả đường điện còn lại lẫn 10 máy phát. Pin UPS yếu dần chỉ sau khoảng 4 phút.
3. Hai data center kia gánh cluster high availability đúng thiết kế. Nhưng một số service trong cluster lại gọi **Kafka và ClickHouse chỉ có ở PDX-04**, nên cũng hỏng.
4. Khi có điện lại, cầu dao của Cloudflare hỏng và phải thay. Họ quyết định failover phần còn thiếu sang site dự phòng ở châu Âu.
5. Request thất bại dồn lại thành thundering herd trên site mới; Cloudflare phải thêm rate limit.
6. Phần lớn control plane ổn định sau khoảng 6 giờ. Toàn bộ dịch vụ mất gần hai ngày, vì PDX-04 phải bootstrap lại từ đầu, mỗi server từ 10 phút tới 2 giờ.

## Vì sao diễn tập không bắt được
- Họ từng tắt hẳn hai data center kia, và tắt phần high availability của PDX-04. Chưa bao giờ tắt **toàn bộ** PDX-04.
- Sản phẩm mới được công bố GA mà không bắt buộc phải nằm trong cluster high availability. Mỗi sản phẩm vì thế được bảo vệ một mức.

## Cái giá
Khách dùng log push mất hẳn log của phần lớn thời gian đó. Tối hôm đầu, Cloudflare cho phần lớn team đi nghỉ thay vì khôi phục ngay: chậm hơn, nhưng họ tin là bớt sai thêm.

## Sửa lâu dài
Cloudflare tạm dừng việc không cấp thiết để dồn người cho độ tin cậy. GA giờ đòi hỏi cluster high availability và kế hoạch disaster recovery đã được thử; diễn tập gồm cả việc bỏ hẳn từng data center lõi.

## Bài học cho SWE
- Khi diễn tập mất một site thì tắt toàn bộ site, không chỉ phần được thiết kế để chịu lỗi (vì dependency ẩn nằm ở phần còn lại).
- Khi có chuẩn độ tin cậy thì gắn nó vào điều kiện GA (vì để sau thì mỗi sản phẩm được bảo vệ một kiểu).

## Liên quan
- [[su-co-va-postmortem]] · [[do-tin-cay-va-multi-region]] · [[hot-partition-va-thundering-herd]]
- [[netflix-2012-su-co-aws-thang-10]] (đã diễn tập mất cả zone) · [[railway-2026-gcp-khoa-tai-khoan]]
