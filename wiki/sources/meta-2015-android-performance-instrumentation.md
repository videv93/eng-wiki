---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-10-26 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/10/26/android/performance-instrumentation-for-android-apps/"
tags: "Android, Bytecode rewriting, ASM, Production telemetry, Async tracing, Lock-free ring buffer, Folly, Priority inversion, Instrumentation"
concepts: ["tracing-phan-tan", "observability-va-monitoring"]
fulltext: true
---
# Performance instrumentation for Android apps (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2015/10/26/android/performance-instrumentation-for-android-apps/)

> Theo Facebook, 2015. Bổ sung cho đo trong lab: [[meta-2015-ct-scan-mobile-performance]].

## Bối cảnh
- Hệ Android quá đa dạng để test hết trong lab, nên Facebook thu telemetry từ máy thật. Trước đó telemetry là marker cắm tay (bắt đầu/kết thúc một hành động như pull-to-refresh): chỉ đo được thứ người viết đoán trước (bỏ sót, ví dụ, một lần ghi disk từ hành động trước), khó nối qua nhiều thread (phải tự truyền identifier), và hay hỏng khi code đổi (code path mới, exit point mới).
- Hai hướng bị loại: profiler có sẵn của Dalvik/ART (`startMethodTracing`) overhead lớn và có bản Android tắt cả JIT, làm lệch dữ liệu; bản sampling ít lệch hơn nhưng vẫn vướng vấn đề nhân quả như stack trace. Mở rộng marker tay: tốn công, dễ sai, chỉ là phương án cuối.

## Thay đổi chính
1. **Bytecode rewriter theo rule** (dựa trên ASM) chạy trong build, giữa `javac` và `dx`: vài rule đơn giản khớp nhiều vị trí, chèn log ở entry/exit, ví dụ mọi lifecycle callback của Activity. Độ mịn ban đầu là ranh giới giữa app và Android framework.
2. **Async trace:** rule chuyển hướng các API đẩy việc sang thread khác (ví dụ `Handler.post`) để mang context theo, nối được luồng logic từ cú click tới `notifyDataSetChanged` qua mọi thread; một nhóm nhỏ rule phủ phần lớn chỗ async trong app.
3. **Ghi event:** chuyển từ Java object (kể cả có pool) sang native code với lock-free ring buffer kích thước cố định (nay ở Folly); event chỉ chứa ID 32-bit của vị trí code, symbolicate trên server, khoảng 50 byte mỗi event.

## Vì sao
- Instrumentation tự động phủ cả code mới và exit point mới, nên không bị bit-rot khi code đổi nhanh. Event là Java object thì GC tỉ lệ với số object sống và pool cạn thì UI thread phải tự cấp phát; một buffer chung cho mọi thread cộng ưu tiên khác nhau gây priority inversion, mutex kế thừa ưu tiên lại gọi kernel quá nhiều. Lock-free thì phần lớn lần ghi không cần system call.
- Cái giá: mỗi vị trí chèn thêm vài byte vào app, một rule quá rộng làm phình app size, nên phải theo dõi size liên tục; theo Facebook, engineer vẫn nên dùng hết công cụ profile cục bộ trước khi cần telemetry production.

## Bài học cho SWE
- Khi marker cắm tay luôn đi sau code thì sinh instrumentation tự động lúc build theo rule (vì exit point và override mới được phủ mà không cần ai nhớ).
- Khi ghi telemetry trên hot path của nhiều thread thì dùng buffer cấp phát sẵn, không lock, event nhỏ cố định (vì cấp phát và syscall của chính công cụ đo sẽ làm lệch thứ đang đo).

## Liên quan
- [[tracing-phan-tan]] · [[observability-va-monitoring]]
- [[meta-2015-ct-scan-mobile-performance]] · [[meta-2015-ios-fooms]] · [[meta-2025-strobelight]]
