---
type: concept
name: Cron và scheduling định kỳ
sources: [quora-2013-distributed-cron, google-2016-distributed-cron, slack-2023-cron-tin-cay, monzo-2024-cron-service, inngest-2026-cron-bang-queue, stripe-2024-test-clock, grab-2024-membership-temporal]
---
# Cron và scheduling định kỳ

## Bài toán
Cron trên một máy đơn giản tới khi máy đó hỏng. Chạy trên nhiều máy thì phải trả lời hai câu trái nhau: làm sao để **không bỏ lỡ** một lần chạy, và làm sao để **không chạy hai lần**. Ngoài ra ai cũng đặt lịch vào đầu giờ, nên cron tự tạo ra đỉnh tải.

## Diễn tiến theo thời gian
- **2013 · Quora:** từ script tuần tự trên một máy sang worker giữ chỗ job trong một bảng database. [[quora-2013-distributed-cron]]
- **2016 · Google:** ba replica với Paxos, chỉ leader khởi chạy; thà bỏ một lần còn hơn chạy lặp. [[google-2016-distributed-cron]]
- **2023 · Slack:** một pod lập lịch nhờ leader election của Kubernetes, việc chạy đẩy sang job queue có sẵn, Vitess chống chạy chồng. [[slack-2023-cron-tin-cay]]
- **2024 · Monzo:** bỏ Kubernetes CronJob vì dựng cả pod để gửi một request; cron khai báo trong service và đăng ký lúc deploy. [[monzo-2024-cron-service]]
- **2024 · Stripe:** scheduler bỏ qua object có test clock; đồng hồ đó tự tính việc kế tiếp sau mỗi event. [[stripe-2024-test-clock]]
- **2024 · Grab:** cron quét database tìm gói cần gia hạn được thay bằng timer riêng trong workflow của từng hội viên. [[grab-2024-membership-temporal]]
- **2026 · Inngest:** bỏ polling; mỗi cron giữ một job chờ trong queue bền và tự đặt lần kế tiếp. [[inngest-2026-cron-bang-queue]]

## Các lựa chọn và đánh đổi
| Ai quyết "đến giờ" | Được | Mất | Nguồn |
|---|---|---|---|
| Worker giữ chỗ trong database | Không cần leader, thêm máy là scale | Phụ thuộc database trung tâm | [[quora-2013-distributed-cron]] |
| Leader có đồng thuận | Kiểm soát chặt chạy lặp, ít dependency | Phải tự vận hành Paxos | [[google-2016-distributed-cron]] |
| Leader lập lịch, queue chạy | Dùng lại hệ có sẵn | Hai chặng để theo dõi | [[slack-2023-cron-tin-cay]] |
| Service trung tâm poll mỗi phút | Đơn giản, dễ quan sát | Nhịp chính xác bằng nhịp poll | [[monzo-2024-cron-service]] |
| Job tự đặt lần sau trong queue | Không quét toàn bộ, state bền | Chuỗi có thể đứt trong im lặng | [[inngest-2026-cron-bang-queue]] |

## Quy tắc rút ra
1. **Tách lập lịch khỏi thực thi.** Lập lịch nhẹ và cần đúng; thực thi nặng và cần scale. [[slack-2023-cron-tin-cay]] [[inngest-2026-cron-bang-queue]]
2. **Đặt ID của lần chạy từ tên và giờ dự kiến,** để tra được đã chạy chưa sau failover hay lúc chuyển hệ. [[google-2016-distributed-cron]] [[inngest-2026-cron-bang-queue]]
3. **Chọn trước: bỏ lỡ hay chạy lặp.** Không có đáp án chung; job idempotent thì chạy lặp được. [[google-2016-distributed-cron]]
4. **Cho người dùng nói "lúc nào cũng được",** rồi tự rải giờ. [[google-2016-distributed-cron]] [[monzo-2024-cron-service]]
5. **Cảnh báo khi một việc không xảy ra.** Cron lỡ giờ không tự sinh lỗi. [[inngest-2026-cron-bang-queue]]

## Câu hỏi mở
- Chưa có nguồn kể một incident do cron chạy lặp hay lỡ giờ, với thiệt hại cụ thể.
- Giờ mùa hè: Monzo hỗ trợ timezone nhưng không nói cron rơi vào giờ bị bỏ qua hay lặp lại thì sao.
- Liên hệ: [[event-driven-va-message-queue]], [[failover-va-replica]], [[hot-partition-va-thundering-herd]].
- Liên hệ: [[dong-ho-va-thoi-gian]] (giờ lệch, giờ nhảy và giờ giả).
- Liên hệ: [[job-queue-va-workflow]] (timer trong workflow thay cho cron quét database).
