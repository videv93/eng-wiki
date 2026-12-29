---
type: concept
name: Đồng hồ và thời gian trong hệ phân tán
sources: [cockroach-2016-khong-can-atomic-clock, cloudflare-2017-leap-second-dns, gitlab-2019-tyranny-of-the-clock, meta-2020-ntp-time-service, dropbox-2022-clock-skew-passwords, meta-2022-ptp-deployment, meta-2024-simple-precision-time-protocol-sptp-meta, stripe-2024-test-clock, go-2025-testing-synctest, meta-2026-nts-authenticated-time]
---
# Đồng hồ và thời gian trong hệ phân tán

## Bài toán
Mỗi máy có một đồng hồ riêng, và chúng luôn lệch nhau. Đồng hồ còn có thể đứng, nhảy hoặc lùi. Code thì hay ngầm tin điều ngược lại: hiệu hai lần đọc giờ luôn dương, timestamp lớn hơn là xảy ra sau. Có ba hướng: làm đồng hồ tốt hơn, thiết kế để không cần tin nó, hoặc biến giờ thành thứ điều khiển được khi test.

## Diễn tiến theo thời gian
- **2016 · Cockroach Labs:** không có atomic clock nên coi độ lệch là một khoảng không chắc chắn, gặp thì đọc lại. [[cockroach-2016-khong-can-atomic-clock]]
- **2017 · Cloudflare:** giây nhuận làm một khoảng thời gian thành số âm, DNS server panic. [[cloudflare-2017-leap-second-dns]]
- **2019 · GitLab:** job của người dùng dồn vào các mốc giờ tròn, làm nghẽn SSH. [[gitlab-2019-tyranny-of-the-clock]]
- **2020 · Facebook:** dịch vụ NTP riêng với atomic clock, smear giây nhuận và đo sai số bằng thiết bị độc lập. [[meta-2020-ntp-time-service]]
- **2020→2022 · Dropbox:** timestamp của client làm mật khẩu cũ đè bản mới; thêm bản base để ít phải so giờ. [[dropbox-2022-clock-skew-passwords]]
- **2022 · Meta:** triển khai PTP, chính xác hơn NTP, với Time Appliance và server tự viết. [[meta-2022-ptp-deployment]]
- **2024 · Meta:** SPTP bỏ state phía server của PTP, còn ba packet mỗi lần hỏi. [[meta-2024-simple-precision-time-protocol-sptp-meta]]
- **2024 · Stripe:** test clock cho khách tua thời gian của subscription theo từng event. [[stripe-2024-test-clock]]
- **2025 · Go:** `synctest` cho test chạy trên đồng hồ giả, chỉ tiến khi mọi goroutine đứng chờ. [[go-2025-testing-synctest]]
- **2026 · Meta:** NTS xác thực giờ nhận qua NTP công cộng. [[meta-2026-nts-authenticated-time]]

## Các lựa chọn và đánh đổi
| Cách | Được | Cái giá | Nguồn |
|---|---|---|---|
| Đồng hồ chính xác hơn | Độ lệch có cận hẹp | Phần cứng và vận hành riêng | [[meta-2022-ptp-deployment]] [[meta-2020-ntp-time-service]] |
| Chấp nhận khoảng không chắc chắn | Chạy trên máy thường | Đôi khi phải đọc lại; bảo đảm yếu hơn | [[cockroach-2016-khong-can-atomic-clock]] |
| So với trạng thái chung gần nhất | Không cần biết giờ khi chỉ một bên đổi | Lưu thêm một bản; xung đột thật vẫn dùng giờ | [[dropbox-2022-clock-skew-passwords]] |
| Đưa giờ vào qua interface | Test được chuyện của nhiều tháng | Mọi chỗ đọc giờ và mọi scheduler phải theo | [[stripe-2024-test-clock]] |

## Quy tắc rút ra
1. **Đo khoảng thời gian bằng monotonic clock,** và chặn số âm. [[cloudflare-2017-leap-second-dns]]
2. **Timestamp của client chỉ nói giờ của client.** Đừng để nó quyết định bản nào mới. [[dropbox-2022-clock-skew-passwords]]
3. **Dựa vào giới hạn lệch giờ thì phải canh giới hạn đó,** node vượt quá phải tự rút. [[cockroach-2016-khong-can-atomic-clock]]
4. **Đo đồng hồ bằng thứ khác,** không tin số daemon tự báo. [[meta-2020-ntp-time-service]]
5. **Mốc giờ tròn là lúc tải dồn.** Rải job ra. [[gitlab-2019-tyranny-of-the-clock]]

## Câu hỏi mở
- Chưa có nguồn nào kể một incident mất dữ liệu ở database phân tán do lệch giờ.
- Độ chính xác của PTP có đổi được thiết kế database hay chưa: các bài của Meta nêu khả năng, chưa có nguồn đo kết quả.
- Liên hệ: [[dong-ho-la-mot-dependency]] (deep-dive), [[cron-va-scheduling]], [[giao-dich-phan-tan]], [[sinh-id-phan-tan]].
