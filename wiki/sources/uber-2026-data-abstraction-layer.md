---
type: "source"
company: "Uber"
year: 2026
year_note: "Ngày đăng 2026-06-11 theo sheet 'Thu thập thủ công'."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://www.uber.com/us/en/blog/data-abstraction-layer/"
tags: "Data abstraction layer, logical table, physical table, table resolution, availability window, realtime vs daily tables, query generation, OLAP, Docstore, Hive, result assembly, advertiser reporting"
concepts: ["pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Simplifying Data and Product Integrations with a Data Abstraction Layer

**[[uber]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.uber.com/us/en/blog/data-abstraction-layer/)

## Bối cảnh
- Query dữ liệu thường gắn chặt với cấu trúc và vị trí của dataset ("dùng bảng v2, trước 2025 thì dùng v1, metric đổi tên giữa hai bản"), nên đổi mô hình dữ liệu chậm và khó. Báo cáo cho nhà quảng cáo của Uber Ads là ca điển hình: dữ liệu gần thời gian thực lẫn lịch sử, nhiều kho khác nhau, người dùng tự chọn khoảng thời gian, chiều phân tách, metric; trước đó dựng một báo cáo mới mất **vài tuần tới vài tháng**.

## Thay đổi chính
- **DAL (Data Abstraction Layer)** là một service RPC đứng giữa consumer (frontend báo cáo) và producer dữ liệu. Endpoint `FetchData` nhận tên bảng, schema mong muốn, khoảng thời gian, filter: consumer nói **cái gì**, DAL lo **lấy thế nào**.
- **Bảng logic** khai báo hình dạng dữ liệu (dimension, metric) mà không nói ở đâu; mỗi metric có danh sách **bảng vật lý** ứng viên; cấu hình khai báo vị trí và quan hệ.
- **Table resolution** qua các pha: loại ứng viên không có đủ mọi dimension hoặc không có metric nào được yêu cầu; loại ứng viên mà **cửa sổ sẵn có** (freshness, thời gian giữ) không giao với khoảng yêu cầu; với mỗi metric dựng ánh xạ khoảng thời gian → bảng, chỗ chồng lấn thì chọn bảng có cardinality gần yêu cầu nhất. Ví dụ: 3 ngày gần nhất từ bảng realtime, 4 ngày trước đó từ bảng daily. Dependency graph giữa bảng vật lý có thể nhiều tầng, qua nhiều công nghệ DB.
- **Sinh và chạy query** theo từng loại DB (OLAP nội bộ, Docstore, Hive...), trộn được nhiều loại trong một request.
- **Ghép kết quả:** nối các dataset liền nhau theo thời gian, join dataset bổ sung nhau theo dimension, rollup khi cần, biến đổi vô hướng (cột ảo, chuẩn hoá, join tham chiếu).
- **Kết quả, theo Uber:** báo cáo mới từ nhiều tuần còn **dưới hai ngày**; làm được report builder dạng pivot và API cho bên thứ ba; DAL đã mở rộng ra ngoài Ads. Hướng tiếp: thêm connector DB, request bất đồng bộ cho dữ liệu lớn, decorator làm điểm mở rộng có kiểm soát.

## Vì sao
- Mượn cách lập trình: một abstraction layer giấu chi tiết hiện thực sau interface đơn giản thì consumer và producer giảm phụ thuộc, producer đổi mô hình dữ liệu mà không làm vỡ consumer.

## Bài học cho SWE
- Tách interface của dữ liệu (bảng logic) khỏi nơi lưu (bảng vật lý) để producer tiến hoá được mô hình.
- Ghi metadata về freshness và thời gian giữ của từng bảng thì máy tự chọn được bảng nào cho khoảng nào.
- Abstraction layer gom logic "lấy ở đâu" vào một chỗ, thay vì rải trong mỗi báo cáo.

## Liên quan
- [[pipeline-du-lieu-va-analytics]]
- Cùng công ty: [[uber-2026-count-distinct-chinh-xac]] · [[uber-2026-database-federation-hive]]
- Cùng bài toán: [[airbnb-2026-tu-vendor-den-tu-van-hanh-observability]] (metadata engine cho loại metric)
