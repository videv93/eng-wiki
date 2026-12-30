---
type: "source"
company: "GitHub"
year: 2020
year_note: "Bốn incident từ 19/2 tới 27/2/2020; bài đăng 26/3/2020."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://github.blog/2020-03-26-february-service-disruptions-post-incident-analysis/"
tags: "MySQL, ProxySQL, File descriptor, Vitess, Partitioning"
concepts: ["su-co-va-postmortem", "sharding-va-tach-database", "connection-pooling-va-database-proxy"]
fulltext: true
---
# Bốn incident trong tám ngày quanh một cluster MySQL (GitHub, 2020)

**[[github]] · 2020 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://github.blog/2020-03-26-february-service-disruptions-post-incident-analysis/)

> Số liệu là theo GitHub, 2020.

## Bối cảnh
`mysql1` là cluster gốc của GitHub, vẫn giữ phần lớn dữ liệu lõi dù nhiều bảng đã được tách đi. Tháng 2/2020, bốn incident quanh nó cộng lại 8 giờ 14 phút dịch vụ kém.

## Bốn incident
1. **19/2:** một query nặng, định chạy ở replica, bị gửi nhầm lên master. ProxySQL quá tải.
2. **20/2:** chuyển master theo kế hoạch tạo đỉnh tải, ProxySQL hỏng tương tự.
3. **25/2:** số kết nối vượt ngưỡng và không tụt xuống, nên sửa xong lại hỏng.
4. **27/2:** code mới đổi kiểu query, làm master chậm suốt hơn 4 giờ.

## Giới hạn ẩn
ProxySQL được cấu hình hơn một tỉ file descriptor. Hệ điều hành chỉ cho 1.048.576, và process manager **lặng lẽ hạ xuống 65.536** thay vì báo lỗi. Lúc sửa còn gặp race condition giữa process manager và cấu hình service.

## Thay đổi
- Dừng deploy production ba ngày để hệ ổn định.
- Tách bảng `abilities`, thứ mọi request xác thực đều dùng, sang cluster riêng bằng Vitess. Bỏ JOIN và dựng cluster mất nhiều tháng; copy rồi chuyển đọc, chuyển ghi chỉ mất bốn giờ. Tải master giảm 20%.
- Chuyển bớt lượt đọc từ master sang replica, bắt buộc feature flag cho thay đổi code, làm gọn dashboard deploy.

GitHub nói tách theo chức năng chỉ mua thêm thời gian; hướng tiếp là shard theo tenant.

Bài không nêu tỉ lệ request lỗi ở từng incident.

## Bài học cho SWE
- Khi đặt giới hạn tài nguyên thì đọc lại giá trị thực tế của process đang chạy (vì layer dưới có thể hạ nó mà không báo).
- Khi mọi request đều chạm một bảng thì tách bảng đó sớm (vì bước gỡ JOIN tốn hàng tháng, không làm kịp trong incident).

## Liên quan
- [[su-co-va-postmortem]] · [[sharding-va-tach-database]] · [[connection-pooling-va-database-proxy]]
- [[github-2021-partitioning-mysql]] (việc tách tiếp theo) · [[shopify-2021-proxysql-query-rules]]
