---
type: "source"
company: "Mistral AI"
year: 2026
year_note: "Ngày trong metadata: 21/1/2026."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://mistral.ai/news/debugging-memory-leak-in-vllm/"
tags: "vLLM, UCX, NIXL, Memory leak, BPFtrace, GDB"
concepts: ["ha-tang-llm-inference", "su-co-va-postmortem"]
fulltext: true
---
# Heap đứng yên mà RAM vẫn tăng 400 MB mỗi phút: truy leak từ Python xuống UCX (Mistral AI, 2026)

**[[mistral]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://mistral.ai/news/debugging-memory-leak-in-vllm/)

> Số liệu là theo Mistral, 2026, ở môi trường thử trước production.

## Bối cảnh
Mistral thử tách prefill và decode thành hai nhóm instance vLLM, chạy model Mistral Medium 3.1 có bật graph compilation. Với traffic giống production, RAM hệ thống tăng đều khoảng 400 MB mỗi phút, vài giờ là hết. Không có lỗi nào khác.

Request đi như sau:
1. Router gửi request prefill với `max_tokens=1` để một instance tính KV cache.
2. Router chuyển metadata của KV cache cùng request decode sang instance thứ hai.
3. Instance decode kéo KV cache về qua NIXL. NIXL dùng thư viện UCX trên InfiniBand.

Leak chỉ có ở phía decode. Model nhỏ hơn hay cấu hình đơn giản hơn đều không tái hiện được.

## Truy tìm
1. **Memray và Guppy 3** không thấy gì. GDB gắn thẳng thì làm sập process, Valgrind quá nặng.
2. **Heaptrack** cho thấy heap ổn định, nhưng RSS lúc cuối cao hơn lúc đầu. Vậy leak nằm ngoài heap.
3. **`pmap`** chạy mỗi giây chỉ ra vài vùng anonymous mapping lớn dần và đổi địa chỉ.
4. **Hook `mmap` bằng `LD_PRELOAD`** không bắt được các vùng này. **BPFtrace** thì bắt được: chúng đến từ `mmap` gọi qua hàm `syscall` thô, nhưng stack trace chỉ có một tầng.
5. **GDB với breakpoint có điều kiện**, đặt đúng địa chỉ `syscall` đó, in ra stack trace đầy đủ. Thủ phạm là UCX.

## Nguyên nhân
UCX giữ một cache các vùng memory đã đăng ký với card InfiniBand, vì đăng ký rất tốn. Để biết vùng nào bị trả lại, nó sửa bảng GOT lúc chạy và chặn **mọi** lời gọi `mmap`/`munmap` của process, kể cả của Python. Khi có `munmap`, UCX không trả memory ngay mà đưa vùng đó vào một queue chờ dọn. Queue mặc định không có trần, và chính nó cũng cần thêm memory. Vì vậy mới có cảnh `munmap` lại gọi ra `mmap`.

## Cách sửa
- Tắt hook bằng `UCX_MEM_MMAP_HOOK_MODE=none`. Hiệu năng không giảm, vì vLLM chỉ đăng ký một vùng liền lớn đúng một lần.
- Cách khác là đặt trần queue: `UCX_RCACHE_MAX_UNRELEASED=1024`.

Mistral đưa bản vá vào vLLM, còn UCX và NIXL sẽ đổi mặc định. Hàm `ucp_worker_progress()` đáng lẽ phải kích hoạt việc dọn; vì sao nó không làm vậy thì vẫn chưa rõ.

## Bài học cho SWE
- Khi profiler heap báo ổn mà RSS vẫn tăng thì chuyển sang xem mapping và syscall (vì thư viện native có thể xin memory mà không qua `malloc`).
- Khi một cache hay queue nội bộ có mặc định là vô hạn thì đặt trần (vì ở đây bước dọn không chạy và không có gì chặn lại).

## Liên quan
- [[ha-tang-llm-inference]] · [[su-co-va-postmortem]]
- [[meta-2025-llm-inference-parallelism]] (cùng hướng tách prefill khỏi decode)
