---
type: "source"
company: "Shopify"
year: 2026
year_note: "Trang không ghi ngày; năm theo bài InfoQ 6/2026 và buổi nói tại GraphQLConf 5/2026."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://shopify.engineering/faster-breadth-first-graphql-execution"
tags: "GraphQL, Execution engine, Breadth-first, Data loader, Garbage collection, Ruby"
concepts: ["api-design-va-graphql", "batching-va-round-trip", "migration-khong-downtime"]
fulltext: true
---
# Chạy mỗi field một lần cho cả danh sách, thay vì một lần cho mỗi object (Shopify, 2026)

**[[shopify]] · 2026 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://shopify.engineering/faster-breadth-first-graphql-execution)

> Số liệu là theo Shopify; con số 15 lần đo trên JSON phẳng 5.000 field.

## Bối cảnh
Shopify cho phép query lồng sâu, như 250 sản phẩm, mỗi sản phẩm 250 biến thể. Trace cho thấy điều bất ngờ: phần lớn thời gian thường **không phải chờ I/O**, mà là chạy resolver để dựng response.

## Vì sao engine thường thấy lại chậm
Gần như mọi engine GraphQL đi theo chiều sâu: xong một sản phẩm và mọi biến thể của nó rồi mới sang sản phẩm kế. Với N object, mỗi field chạy N lần. Mỗi lần có chút phí cho phân quyền, đo đạc và bản thân engine. Nhân lên hàng chục nghìn thì thành nhiều giây CPU.

Data loader gom được I/O, nhưng tạo một promise cho mỗi field của mỗi object, nên tốn bộ nhớ và làm garbage collector bận hơn.

## Thay đổi chính
Engine mới tên Cardinal đi theo chiều rộng. Resolver nhận **cả danh sách object** và trả về danh sách kết quả.
1. Engine dựng cây từ query.
2. Engine đi từ dưới lên để lập kế hoạch nạp trước dữ liệu.
3. Engine đi từ trên xuống, mỗi field gọi resolver đúng một lần.
4. Mọi object tìm được dồn thành một tập phẳng cho mức kế tiếp.

Năm field trên 1.000 object: 5.000 lần gọi còn 5.

## Kết quả
CPU nhanh hơn khoảng 15 lần, bộ nhớ giảm 90% trong benchmark. Query lớn nhất họ thử ở production bớt hơn 4 giây ở P50. Danh sách chỉ một phần tử thì cách cũ nhỉnh hơn chút.

## Migration
Hàng chục nghìn resolver đang viết theo kiểu "nhận một, trả một". Họ làm một interpreter để engine mới chạy được resolver cũ, đưa lên production trước, rồi đổi dần từng resolver. Một bộ so sánh ngầm kiểm kết quả mới khớp cũ.

## Cái giá
Không còn khái niệm nhánh con, nên lỗi không dừng sớm được: engine chạy hết rồi mới dò lại chỗ hỏng. Shopify chấp nhận vì dưới 1% traffic gặp loại lỗi này. Việc đổi resolver vẫn đang làm; mọi lỗi tới nay là do dịch sai.

## Bài học cho SWE
- Khi API chậm thì profile CPU trước khi thêm batching cho I/O (vì phí nhỏ của framework nhân với số object có thể lớn hơn I/O).
- Khi thay engine thì cho nó chạy được code cũ (vì đổi engine và đổi từng resolver thành hai việc tách rời).

## Liên quan
- [[api-design-va-graphql]] · [[batching-va-round-trip]] · [[migration-khong-downtime]]
- [[shopify-2019-idempotency-graphql]] · [[allegro-2022-graphql-performance]]
