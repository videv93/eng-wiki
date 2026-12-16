---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-10-05 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2023/10/05/developer-tools/python-312-meta-new-features/"
tags: "Python 3.12, CPython, Cinder, Immortal Objects, PEP 683, PEP 709, Eager asyncio tasks, JIT hooks, Benchmark"
concepts: ["doi-ngon-ngu-va-runtime", "chi-phi-ha-tang"]
fulltext: true
---
# Meta đóng góp tính năng cho Python 3.12 (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/10/05/developer-tools/python-312-meta-new-features/)

> Theo Meta, 2023. Số đo (tới 2 lần, 5%, 3,8 lần) là từ bài và là trường hợp tốt nhất hoặc benchmark cụ thể.

## Bối cảnh
Meta chạy runtime Python riêng (Cinder) và đưa dần tính năng vào CPython để cộng đồng cùng dùng. Python nằm trong Instagram server stack và là ngôn ngữ chính cho AI/ML.

## Thay đổi chính (Python 3.12)
1. **Immortal Objects (PEP 683):** object không tham gia reference counting. Động cơ ban đầu: giảm copy-on-write do cập nhật refcount ở web server Instagram dùng fork; cũng là bước tới object dùng chung giữa các interpreter không cần lock.
2. **`@typing.override` (PEP 698)** của team Pyre: type checker cảnh báo khi class cha đổi làm override thành dead code.
3. **Inline comprehension (PEP 709):** bỏ việc tạo function object mỗi lần chạy, nhanh tới hai lần ở trường hợp tốt nhất; còn lộ một bug compiler ở 3.11 (đã sửa).
4. **Eager asyncio task:** nhiều async function trả kết quả ngay nên coroutine, Task và event loop là overhead. Cinder có eager async đầy đủ nhưng phá vỡ tương thích và không hợp `TaskGroup`, nên 3.12 chỉ có bản đơn giản (resolve ngay không qua event loop), opt-in qua custom task factory vì đổi ngữ nghĩa.
5. Tối ưu nhỏ: tạo task nhanh hơn (tới 5% trên benchmark asyncio), opcode `LOAD_SUPER_ATTR` cho `super()`, `Mock` nhanh gấp 3,8 lần.
6. **Benchmark mới** (`async_tree`, comprehension, `super()`) cho Python Performance Benchmark suite, vốn là điểm mù.
7. **Hook cho Cinder JIT** (tách thành CinderX): API vectorcall entrypoint, các watcher (dict, type, function, code object) để JIT biết khi giả định bị phá, API duyệt GC-tracked object, API ghi perf-map an toàn thread.

## Vì sao
CPython open source không có workload production để kiểm, nên Meta thêm benchmark mô phỏng workload của mình. Phần Cinder không hợp upstream (platform hạn chế, C so với C++, đổi ngữ nghĩa, code lớn) thành extension riêng nên cần hook trong runtime lõi.

## Cái giá
Eager task phải opt-in vì đổi ngữ nghĩa. Bài không nêu mức tiết kiệm memory của Instagram.

## Bài học cho SWE
- Khi giữ fork runtime riêng thì tách phần tối ưu thành đề xuất upstream nhỏ và hook mở rộng (vì giảm chi phí mang fork và người khác cũng dùng được).
- Khi tối ưu open source không có workload của mình thì đóng góp benchmark mô phỏng workload đó (vì tối ưu mới đo được và không gây regression ở nơi khác).

## Liên quan
- [[doi-ngon-ngu-va-runtime]] · [[chi-phi-ha-tang]]
- [[meta-2023-buck2]]
