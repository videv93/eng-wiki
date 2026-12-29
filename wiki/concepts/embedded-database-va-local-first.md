---
type: concept
name: Embedded database và local-first
sources: [meta-2020-messenger-lightspeed, dropbox-2020-viet-lai-sync-engine, dropbox-2020-test-sync-engine, notion-2021-data-model-block, notion-2024-wasm-sqlite, flyio-2025-litestream-revamped, notion-2025-offline-mode, dropbox-2022-clock-skew-passwords]
---
# Embedded database và local-first

## Bài toán
Đặt dữ liệu ngay trên máy của người dùng, hay trong cùng process với ứng dụng, thì đọc không cần network. Đổi lại, có nhiều bản dữ liệu ở những máy mình không điều khiển được: chúng offline lâu, đĩa chậm, nhiều tab cùng ghi, phiên bản cũ. Phần khó không phải là lưu mà là sync.

## Diễn tiến theo thời gian
- **2020 · Facebook:** Messenger viết lại quanh SQLite làm hệ thống chung cho cache, transaction và concurrency. [[meta-2020-messenger-lightspeed]]
- **2020 · Dropbox:** viết lại sync engine vì data model dùng đường dẫn làm danh tính. [[dropbox-2020-viet-lai-sync-engine]]
- **2020 · Dropbox:** test ngẫu nhiên tái hiện được từ một seed, nhờ gần như mọi logic chạy trên một thread. [[dropbox-2020-test-sync-engine]]
- **2021 · Notion:** thay đổi áp ngay ở client, giữ trong IndexedDB hoặc SQLite tới khi server trả lời. [[notion-2021-data-model-block]]
- **2022 · Dropbox:** giữ thêm bản base ở client để three-way merge, vì timestamp của thiết bị không tin được. [[dropbox-2022-clock-skew-passwords]]
- **2024 · Notion:** SQLite trong trình duyệt; nhiều tab cùng ghi làm hỏng file nên chỉ một tab được mở. [[notion-2024-wasm-sqlite]]
- **2025 · Fly.io (nhà cung cấp):** Litestream đẩy thay đổi của SQLite lên object storage, gộp trang để khôi phục nhanh. [[flyio-2025-litestream-revamped]]
- **2025 · Notion:** từ cache thành kho offline, phải ghi vì sao từng trang được giữ. [[notion-2025-offline-mode]]

## Các lựa chọn và đánh đổi
| Vai trò của bản cục bộ | Cam kết | Cái giá | Nguồn |
|---|---|---|---|
| Cache | Được phép thiếu | Lần mở đầu và đĩa chậm có thể không lợi | [[notion-2024-wasm-sqlite]] |
| Kho offline | Đủ mọi thứ một trang cần | Theo dõi lý do giữ, luật giải xung đột | [[notion-2025-offline-mode]] |
| Bản sao đầy đủ hai chiều | Hội tụ, không mất dữ liệu | Không gian trạng thái rất lớn phải test | [[dropbox-2020-test-sync-engine]] |
| Database chính trong process | Không có network giữa app và dữ liệu | Mất máy là mất dữ liệu nếu không replicate | [[flyio-2025-litestream-revamped]] |

## Quy tắc rút ra
1. **Một nơi ghi cho mỗi file.** Lock từng phần chỉ làm lỗi hiếm đi. [[notion-2024-wasm-sqlite]]
2. **ID cố định cho mọi đối tượng.** Dời không phải là xoá rồi thêm. [[dropbox-2020-viet-lai-sync-engine]]
3. **Giữ trạng thái chung cuối cùng của hai bên,** nếu không thì không phân biệt được file mới với file vừa xoá. [[dropbox-2020-test-sync-engine]]
4. **Cache và kho offline là hai cam kết khác nhau.** [[notion-2025-offline-mode]]
5. **Đo ở máy yếu nhất.** Đĩa của người dùng có thể chậm hơn API. [[notion-2024-wasm-sqlite]]

## Câu hỏi mở
- Đổi schema khi hàng triệu bản cục bộ còn ở phiên bản cũ: chưa có nguồn kể.
- Chưa có nguồn nào nêu tỉ lệ xung đột thật khi người dùng online trở lại.
- Liên hệ: [[collaborative-editing]], [[kien-truc-frontend]], [[failover-va-replica]].
