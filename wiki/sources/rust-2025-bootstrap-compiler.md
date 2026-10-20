---
type: "source"
company: "Rust (Rust Foundation)"
year: 2025
year_note: "Ngày 2025-05-29 theo URL (blog Inside Rust); sửa ngày 2025-05-30."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://blog.rust-lang.org/inside-rust/2025/05/29/redesigning-the-initial-bootstrap-sequence/"
tags: "Bootstrapping, rustc, stage 0, standard library, cfg(bootstrap), intrinsics, lang items, beta toolchain, build cache, rebase, x.py"
concepts: ["ci-va-build-quy-mo-lon"]
fulltext: true
---
# Redesigning the Initial Bootstrap Sequence

**[[rust]] · 2025 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://blog.rust-lang.org/inside-rust/2025/05/29/redesigning-the-initial-bootstrap-sequence/)

## Bối cảnh
- **Bootstrap** là dựng compiler mới bằng compiler cũ của chính nó, qua các stage: compiler stage N được dựng từ compiler stage N−1 và các artifact của stage đó. Stage 0 là compiler ban đầu, với hầu hết người đóng góp là bản **beta** tải về.
- Compiler (`rustc`) và thư viện chuẩn (std) của Rust gắn chặt qua **intrinsic** và **lang item**: đổi một bên là phải đổi bên kia. Khác GCC hay Clang (dùng std dựng sẵn của hệ thống ở mọi stage), Rust dựng std từ mã nguồn trong cây.
- **Trình tự cũ:** để dựng rustc stage 1 thì phải dựng std stage 0 từ mã nguồn trong cây **bằng compiler beta** (bật `cfg(bootstrap)`); để dựng rustc stage 2 thì dựng std stage 1 **từ cùng mã nguồn đó** bằng compiler trong cây (tắt `cfg(bootstrap)`). Tức là std phải dựng được bằng hai phiên bản compiler, nên mọi thay đổi intrinsic hay lang item phải bọc `cfg(bootstrap)`, gây nhiều xáo trộn nhất là lúc ra bản mới. Theo Rust, lý do lựa chọn này chủ yếu là lịch sử (thời std đổi nhanh và compiler chưa dùng được crate từ crates.io), không còn ghi chép rõ.

## Thay đổi chính
- **Trình tự mới:** tải về **cả rustc beta lẫn std beta** dựng sẵn làm stage 0; rustc stage 1 dựng bằng chúng; std stage 1 dựng từ mã nguồn trong cây bằng rustc stage 1. std chỉ còn phải dựng được bằng **một** compiler (compiler cùng stage).
- **Lợi ích, theo Rust:**
  - Bỏ `cfg(bootstrap)` cho intrinsic và lang item trong std.
  - **Rebase không còn phải dựng lại tất cả:** std giờ dựng sau compiler chứ không trước, nên các crate compiler và dependency không đổi được cache khi chuyển nhánh git; chỉ phải dựng lại hết khi bump bootstrap mỗi 6 tuần theo chu kỳ phát hành.
  - Sửa std (ví dụ chỉ thêm doc comment) không còn kéo theo dựng lại compiler rồi dựng std lần nữa.
  - Giống cách mọi chương trình Rust khác được dựng (compiler beta + std beta), hết cảnh stage 1 dựng từ rustc beta với std trong cây.
- **Đổi với người đóng góp:** stage tối thiểu để check/build/test thư viện thành 1 (`--stage 0` cho library thành no-op); profile `library` bật mặc định `download-rustc = "if-unchanged"` để tải rustc dựng sẵn từ CI khi không đổi compiler. `cfg(bootstrap)` dời sang compiler nhưng hiếm, chỉ khi compiler muốn dùng tính năng thư viện unstable mới.
- Người đóng gói bản phân phối không bị ảnh hưởng: vẫn dựng N+1 bằng N.

## Vì sao
- Ràng buộc "dựng được bằng hai compiler" đặt lên phía hay thay đổi nhiều nhất (std phải theo mọi thay đổi intrinsic), trong khi compiler hiếm khi cần API thư viện mới; dời ràng buộc sang phía ít thay đổi thì giảm xáo trộn.

## Bài học cho SWE
- Thứ tự dựng quyết định cái gì cache được: đặt phần hay đổi ở cuối chuỗi phụ thuộc để phần ổn định phía trước được dùng lại.
- Ràng buộc tương thích hai phiên bản nên đặt ở phía ít thay đổi; ghi lại lý do của ràng buộc, vì sau nhiều năm không ai còn nhớ.
- Tải artifact đã dựng sẵn khi phần đó không đổi (`download-rustc`) là một dạng remote cache theo đơn vị lớn.

## Liên quan
- [[ci-va-build-quy-mo-lon]]
- Cùng dự án: [[rust-2020-ci-sang-github-actions]] · [[rust-2026-miri-cache-lo-secret]]
- Cùng bài toán: [[mercari-2026-turborepo-remote-cache]] · [[soundcloud-2019-gradle-cache-miss-phan-1]]
