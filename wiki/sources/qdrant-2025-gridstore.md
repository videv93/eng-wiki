---
type: "source"
company: "Qdrant"
year: 2025
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://qdrant.tech/articles/gridstore-key-value-storage/"
tags: "RocksDB, Gridstore, Bitmask, WAL, Model testing"
concepts: ["storage-engine", "kiem-thu-do-tin-cay"]
fulltext: true
---
# Gridstore: bỏ RocksDB vì chỉ cần một phần rất nhỏ của nó (Qdrant, 2025)

**[[qdrant]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://qdrant.tech/articles/gridstore-key-value-storage/)

> Bài của nhà cung cấp về engine của chính họ; benchmark do Qdrant tự đo.

## Bối cảnh
Qdrant là vector database viết bằng Rust, ban đầu nhúng RocksDB để giữ payload. Theo thời gian họ gặp bốn vướng mắc:
- compaction gây latency nhảy vọt ngẫu nhiên;
- RocksDB lo cho key bất kỳ, còn Qdrant chỉ có ID nguyên tăng dần;
- quá nhiều tham số, chỉnh sai thì mất công tìm;
- phải đi qua C++.

Họ cũng đã có sẵn WAL và bộ tối ưu chạy nền, nên hai phần tương ứng của RocksDB thành thừa.

## Thay đổi chính
Gridstore có ba layer, thay compaction bằng việc **dùng lại chỗ trống**:
- **Data:** ID là chỉ số của một mảng con trỏ; con trỏ dẫn tới các block liền nhau, mặc định 128 byte.
- **Mask:** mỗi block một bit, dùng hay trống. Xoá là trả bit về 0. Cập nhật là ghi bản mới ở chỗ khác rồi trả block cũ.
- **Gaps:** mỗi vùng của bitmask ghi sẵn khoảng trống dài nhất và khoảng trống ở hai đầu. Tìm chỗ cho value mới chỉ quét chừng 6 KB cho mỗi 1 GB dữ liệu.

## Khi crash giữa chừng
Ba layer phải khớp nhau. Gridstore ghi value trước, giữ thay đổi metadata trong buffer, và chỉ chốt khi được yêu cầu. Vì vậy crash không thể làm mất bản cũ trước khi bản mới đã bền. Sau đó WAL replay lại, và mọi thao tác phải idempotent. Tệ nhất là ghi trùng một value, tốn thêm chút chỗ.

## Kiểm thử
1. Model testing: chạy thao tác ngẫu nhiên song song trên Gridstore và một hash map trong RAM, so sau mỗi bước.
2. Crasher: ghi liên tục, giết process ngẫu nhiên, khởi động lại rồi kiểm dữ liệu. Chạy lâu thì có lộ ra lỗi thật.

## Kết quả
Trên Qdrant 1.12.6, nạp 1 triệu điểm hai lần: nhanh gấp đôi và đều hơn RocksDB. Dung lượng gần như bằng nhau, 2.333 MB so với 2.319 MB.

## Cái giá
Gridstore gắn chặt với Qdrant và chỉ hợp với key nguyên liên tiếp. Bài không nêu phân mảnh sau thời gian dài cập nhật.

## Bài học cho SWE
- Khi định thay engine đa dụng thì liệt kê phần nào của nó mình thật sự dùng (vì viết riêng chỉ đáng khi yêu cầu hẹp hơn hẳn).
- Khi viết storage engine thì so với một mô hình đơn giản trong RAM và giết process nhiều lần (vì lỗi nằm ở thứ tự ghi, test thường không chạm tới).

## Liên quan
- [[storage-engine]] · [[kiem-thu-do-tin-cay]]
- [[qdrant-2026-filtered-vector-search-acorn]] · [[meta-2013-rocksdb]]
