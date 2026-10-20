---
type: "source"
company: "Tokio"
year: 2019
year_note: "Ngày đăng 14/8/2019 hiện trên trang."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://tokio.rs/blog/2019-08-tracing"
tags: "tracing crate, Rust, async, span, event, structured fields, Subscriber, dynamic filtering, tokio-trace, log crate"
concepts: ["tracing-phan-tan", "observability-va-monitoring"]
fulltext: true
---
# Diagnostics with Tracing

**[[tokio]] · 2019 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://tokio.rs/blog/2019-08-tracing)

> Bài giới thiệu thư viện của dự án mã nguồn mở Tokio. Đây là tracing **trong một tiến trình**; tracing phân tán (OpenTelemetry, Jaeger) được nêu là việc tương lai.

## Bối cảnh
- Trong code đồng bộ, thứ tự dòng log đủ để suy ra ngữ cảnh (các dòng giữa "nhận kết nối" và "đóng kết nối" thuộc về một client). Trong runtime async như Tokio, một thread chạy xen nhiều task và nhiều thread chạy song song, nên log của các request đan vào nhau và thứ tự không còn nói lên nhân quả. Log truyền thống chỉ ghi ngữ cảnh tĩnh (file, module), không ghi ngữ cảnh lúc chạy.
- `tracing` (trước là `tokio-trace`) ra đời cho việc này và không bắt buộc dùng runtime Tokio.

## Thay đổi chính
- **Span** là một khoảng thời gian có bắt đầu và kết thúc, lồng nhau thành cây; **event** là một thời điểm nằm trong cây span. Span và event mang **field** có kiểu (key-value) như địa chỉ client, path, method, thay cho chuỗi tự do.
- **Lọc động theo ngữ cảnh:** ví dụ demo có endpoint admin đổi bộ lọc lúc đang chạy; có thể chỉ bật mức TRACE cho các span có `req.path` bằng một giá trị, nhờ đó theo trọn vòng đời một loại request đang lỗi giữa tải nền liên tục.
- **API:** `#[instrument]` tự tạo span với tham số hàm làm field; macro `trace!` … `error!` thay thế được macro của `log`. **Subscriber** là điểm mở rộng để ghi dữ liệu (console, sau này metric, profiling).
- **Hệ sinh thái:** `tracing-core` là lõi nhỏ ổn định nối instrumentation với Subscriber; có lớp tương thích với `log` và `tower`. Lúc đó đã được Linkerd 2 và Vector dùng.

## Vì sao
- Theo bài, để hiểu hệ async phải ghi rõ quan hệ ngữ cảnh và nhân quả thay vì suy từ thứ tự thời gian; dữ liệu có cấu trúc còn cho phép máy đọc, như đếm request theo path hay chỉ giữ trọn một request khi nó kết thúc bằng lỗi.

## Bài học cho SWE
- Ở code đồng thời, gắn ngữ cảnh (request, kết nối) vào từng bản ghi; đừng trông vào thứ tự dòng log.
- Tách API instrument (ổn định, nằm trong thư viện) khỏi nơi tiêu thụ dữ liệu (thay được) để thư viện và ứng dụng dùng chung một chuẩn.

## Liên quan
- [[go-2023-structured-logging-slog]] (cùng ý tách frontend khỏi backend) · [[stripe-2019-canonical-log-lines]] · [[discord-2026-tracing-elixir]]
- [[tracing-phan-tan]] · [[observability-va-monitoring]]
