---
type: "source"
company: "Vercel"
year: 2026
year_note: "datePublished 2026-08-12 (JSON-LD trang vercel.com). Ngoài Roadmap đọc (sheet 'Tất cả bài'). Bài chỉ nêu tháng (migration bắt đầu tháng 2, xong tháng 4); năm 2026 là suy ra từ ngày đăng."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://vercel.com/blog/how-we-migrated-the-database-behind-every-vercel-build"
tags: "Vercel, build warm pool, Redis, DynamoDB, migration trực tiếp, dual write, shadow read, feature flag, schema theo access pattern, N+1, supply loop, P95"
concepts: ["migration-khong-downtime", "chon-database-theo-workload", "batching-va-round-trip"]
fulltext: true
---
# How we migrated the database behind every Vercel build

**[[vercel]] · 2026 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://vercel.com/blog/how-we-migrated-the-database-behind-every-vercel-build)

## Bối cảnh
- Mỗi build của Vercel khởi đầu từ **build warm pool** (container chờ sẵn). Pool giữ trạng thái: container nào sẵn sàng, token xác thực của từng container, và ánh xạ build đang chạy → deployment bị tính tiền. Ban đầu tất cả nằm trong Redis (chạy như cache tạm).
- Theo bài, token và trạng thái dựng lại được (mất token thì pool dựng lại trong khoảng 10 phút), nhưng **mất ánh xạ thì build không bao giờ được tính tiền**. Họ quyết định chuyển sang DynamoDB (scale theo yêu cầu, TTL native, không cần quản lý kết nối), chấp nhận độ trễ cao hơn Redis. Pool không bao giờ dừng nên phải chuyển trực tiếp, từng pha sau flag, có sẵn đường lùi.

## Thay đổi chính
- **Schema từ access pattern, không sao chép cấu trúc Redis:** liệt kê mọi việc mã đã hỏi trạng thái (kiểm token khi container poll, thêm token, hết hạn, đếm, đổi trạng thái, tìm deployment...). Container ở giữa mô hình: ID container là sort key, token chỉ là một trường lưu dạng hash (đọc bảng không lộ credential). Ba sorted set theo trạng thái thành một trường status; đếm theo trạng thái qua một index nhận biết thời gian (bỏ container hết hạn); ánh xạ billing có bảng riêng và đọc nhất quán.
- **Các pha sau flag:** Redis-only → dual write (Redis vẫn là nguồn sự thật, lỗi DynamoDB chỉ log) → shadow read (đọc cả hai, so khớp) → DynamoDB là primary → DynamoDB-only. Bước bỏ ghi Redis là bước duy nhất khó lùi, nhưng token tồn đọng hết hạn trong 10 phút. Dashboard theo dõi tỉ lệ khớp, lỗi ghi, latency từng truy vấn, số hết hạn; mỗi lệch được truy tới lỗi thật hay race hay khác biệt chấp nhận được trước khi sang pha sau.
- **Hai sự cố trên đường:** tháng 3, builds ở một region chết vì chính tải so sánh hai kho (đã throttle nhưng chưa đủ; thiếu index đếm khiến mỗi lần đếm O(n)); sau đó thêm index. Cuối tháng 3, hạ tầng Redis sập thật: warm pool và token vẫn sống vì đã đọc DynamoDB làm nguồn sự thật, build chịu ảnh hưởng qua các service chưa chuyển.
- **Supply loop đình trệ (tháng 4):** vòng lặp nạp lại từng pool kiểm trạng thái trước **mỗi** container được tạo; ở P95, `getWarmPoolTokenCount` là 1,29 ms trên Redis và 5,13 ms trên DynamoDB, và khoảng cách rộng nhất ở P90 là khoảng 17 lần. Hàng trăm lần kiểm mỗi vòng kéo vòng tới hàng phút: một N+1 mà Redis đã che giấu (thực tế vòng đã chậm cả khi dùng Redis, có khi hơn một phút, mà không ai thấy vì pool đứng trước nhu cầu chứ không nằm trên đường request).
- **Sửa:** thử gom lô (kiểm một lần cho 17 container) nhưng bỏ vì hằng số 17 mã hoá tỉ lệ độ trễ sẽ trôi theo tải. Bản chạy: các lời gọi cung cấp cho từng pool chạy đồng thời, mỗi lời gọi dùng trạng thái đã thấy gần nhất; chấp nhận tạo thừa vài container khi ảnh chụp trạng thái cũ.

## Vì sao
- Bài kết luận: sao chép dữ liệu là phần dễ; phần việc là tìm các giả định đã dựa trên kho cũ. Theo biên bản tháng 4, độ trễ truy vấn tăng từ 1 ms lên 15 ms ở P90 cũng đủ làm sập logic quản lý pool, và không ai ghi giả định "cần đọc cỡ mili giây".

## Bài học cho SWE
- Thiết kế schema từ access pattern; đừng chuyển nguyên cấu trúc dữ liệu của kho cũ sang kho mới.
- Dual write rồi shadow read bắt được khác biệt về giá trị; nhưng phải theo dõi thêm hành vi (độ dài vòng lặp), không chỉ độ khớp và latency từng truy vấn.
- Loại bỏ yêu cầu độ trễ khỏi thiết kế (đồng thời, chịu số liệu hơi cũ) bền hơn tìm hằng số gom lô gắn với số đo hôm nay. Tải của chính cơ chế so sánh cũng phải tính vào.

## Liên quan
- [[shopify-2026-redis-sang-mysql]] · [[triggerdev-2026-su-co-vercel-env]] · [[railway-2026-su-co-cache-du-lieu-user]]
- [[migration-khong-downtime]] · [[chon-database-theo-workload]] · [[batching-va-round-trip]]
