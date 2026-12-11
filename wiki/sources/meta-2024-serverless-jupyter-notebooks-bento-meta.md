---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-06-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hạ tầng phát triển"
url: "https://engineering.fb.com/2024/06/10/data-infrastructure/serverless-jupyter-notebooks-bento-meta/"
tags: "Bento, Jupyter, Pyodide, WebAssembly, Serverless, Kernel, Cell magics, Web worker, Notebook"
concepts: ["pipeline-du-lieu-va-analytics", "tach-compute-va-storage"]
fulltext: true
---
# Serverless notebook trong Bento: chạy kernel Python ngay trong browser (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2024/06/10/data-infrastructure/serverless-jupyter-notebooks-bento-meta/)

> Theo Meta, 2024.

## Bối cảnh
Bento là bản Jupyter nội bộ của Meta. Workload "lite" (chỉ đọc dữ liệu upstream, không side effect, vừa memory một tab Chrome) vẫn phải đặt và cấp phát remote compute như workload nặng, nên chủ workload thấy chi phí khởi động không tương xứng (2024).

## Thay đổi chính
Chạy kernel trực tiếp trong browser bằng Pyodide (Python trên WebAssembly):
1. Kernel bridge dùng chung abstraction cho kernel server và kernel browser qua Jupyter Protocol; notebook chỉ có một selector chuyển giữa hai loại.
2. Kernel chạy trong web worker để thao tác nặng không làm browser đứng (JavaScript single-threaded).
3. Middleware bắt cell magic (`%%sql`, `%%googlesheet`, `%%graphql`), xử lý ở phía JavaScript rồi inject kết quả vào kernel Python nên custom cell chạy không đổi.
4. Upload dataframe (`%%dataframe`) mở job async trên Tupperware, trạng thái hiện ở output cell.

## Cái giá
Thư viện nội bộ chưa port sang WebAssembly thì không dùng được (giới hạn lớn nhất theo bài). Kế hoạch: mặc định notebook mới chạy serverless, tự chuyển sang remote khi cần (theo memory, dữ liệu, thư viện). Bài không nêu số đo.

## Bài học cho SWE
- Khi workload nhẹ phải trả chi phí cấp phát như workload nặng thì thêm kernel chạy ở client sau cùng một protocol (vì phần còn lại của nền tảng không phải đổi).

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[tach-compute-va-storage]]
- [[meta-2023-scheduling-jupyter-notebooks]]
