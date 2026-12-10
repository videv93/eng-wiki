---
type: "source"
company: "Meta"
year: 2023
year_note: "Bài đăng 2023-08-29 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2023/08/29/security/scheduling-jupyter-notebooks-meta/"
tags: "Bento, Jupyter, Dataswarm, BentoOperator, Data lineage, Privacy, Sandbox, ETL, Papermill"
concepts: ["pipeline-du-lieu-va-analytics", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Scheduling Jupyter Notebooks at Meta (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2023/08/29/security/scheduling-jupyter-notebooks-meta/)

> Số liệu là theo Meta, năm 2023. Bài không nêu số notebook hay số pipeline.

## Bối cảnh
- Bento là platform Jupyter notebook nội bộ; Dataswarm là framework batch ETL (bài ví với Apache Airflow). Meta muốn schedule notebook trong pipeline mà vẫn trả lời được dữ liệu chảy qua đâu, phục vụ privacy và tuân thủ quy định.
- Bài nêu ba trở ngại: code động (ví dụ tên table tạo bằng f-string) làm static analysis không dùng được nên khó biết data lineage; notebook chạy code tuỳ ý nên thực thi production là "opaque"; scheduled notebook nằm bên production của rào production–development nên phải review, mà review code notebook không đơn giản.

## Thay đổi chính
Theo ba trở ngại, Meta giới hạn notebook được schedule ở loại chủ yếu làm ETL hoặc biến đổi dữ liệu và vẽ biểu đồ; notebook có side effect khác chưa đủ điều kiện. Ba thành phần: UI tạo schedule và diff để review, giao diện debug, và **BentoOperator** (custom operator nối vào scheduler nội bộ).
1. **BentoOperator** chạy notebook trong container không có network.
2. **Đọc dữ liệu:** notebook đọc qua các custom cell có cấu trúc (ví dụ SQL cell). Lúc chạy, BentoOperator parse metadata, lấy data bằng Dataswarm Operator trong suốt, ghi ra file csv cục bộ trên host tạm, rồi thay cell bằng `pandas.read_csv()`.
3. **Ghi dữ liệu:** custom cell ghi được thay bằng `DataFrame.to_csv()`; sau khi notebook chạy xong, hệ thống upload csv lên warehouse bằng Dataswarm Operator trong suốt, xoá csv, upload notebook kèm output và giải phóng host.
4. **Privacy:** người schedule khai "purpose policy zone" để nối với data purpose framework, bảo đảm dữ liệu chỉ dùng đúng mục đích khi chảy qua stack.
5. **Quy trình:** nút schedule ngay trên header notebook, hệ thống sinh pipeline và xem trước, tạo diff trên Phabricator kèm cả notebook và kết quả chạy thử trong test plan; sau khi land, lịch chạy từ hôm sau; lỗi thì tự báo owner.

## Vì sao
- Vì notebook không có network, mọi vào ra dữ liệu bắt buộc đi qua operator trong suốt có annotation, nên lineage xác định được dù code bên trong tuỳ ý. Một số cách làm lấy cảm hứng từ Papermill.
- Cái giá: phạm vi hẹp (chỉ ETL và analysis không side effect, chỉ SQL cell là nguồn dữ liệu trong suốt), chỉ lên lịch theo thời gian. Hướng tiếp theo là thêm nguồn dữ liệu, notebook có tham số và lịch theo event.

## Bài học cho SWE
- Khi phải chạy code tuỳ ý trong production mà vẫn cần lineage, cắt network của sandbox và bắt dữ liệu vào ra đi qua các bước có khai báo (vì chỉ như vậy mới biết dữ liệu đi đâu).
- Khi review notebook khó, đưa cả notebook và kết quả chạy thử vào cùng diff (vì reviewer thấy được cái sẽ chạy thật).

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2022-static-analysis-sql-queries]] · [[meta-2024-privacy-aware-infrastructure]]
