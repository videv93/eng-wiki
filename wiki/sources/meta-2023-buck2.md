---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-04-06 (trong URL), bài thông báo open source nhưng giải thích các quyết định thiết kế. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "5. Tổ chức & quy trình"
url: "https://engineering.fb.com/2023/04/06/open-source/buck2-open-source-large-scale-build-system/"
tags: "Buck2, Buck1, Bazel, Build system, Rust, Starlark, Incremental dependency graph, Remote execution, Virtual file system, Sapling, Watchman, Transitive set"
concepts: ["ci-va-build-quy-mo-lon", "doi-ngon-ngu-va-runtime"]
fulltext: true
---
# Build faster with Buck2: Our open source build system (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/04/06/open-source/buck2-open-source-large-scale-build-system/)

> Số liệu là theo Meta, năm 2023, từ test nội bộ.

## Bối cảnh
- Buck1 viết bằng Java, mọi rule (cách build C++, Java...) nằm trong core. Build đi qua nhiều graph riêng: dựng target graph, dựng action graph, rồi chạy action graph; một số thay đổi buộc bỏ cả graph.
- Buck2 là bản viết lại từ đầu, giữ khái niệm và workflow của Buck1 (file BUCK phần lớn tương thích), học thêm từ Bazel, Adapton, Shake.

## Thay đổi chính
1. **Core bằng Rust** không biết gì về ngôn ngữ cụ thể; mọi rule viết bằng Starlark, kể cả C++ và Java (Bazel vẫn để hai ngôn ngữ này trong core).
2. **Daemon thường trú** giữ một dependency graph incremental duy nhất, không chia phase. Mỗi node có key, value và hàm tính value từ các key liên quan; khi file BUCK hay source đổi, chỉ phần liên quan bị invalidate.
3. **Rule API** có primitive cho hiệu năng và dependency động. Ví dụ `dynamic_output` cho phép chạy `ocamldep`, đọc kết quả rồi nối tiếp graph, thay cho cách Buck1 chạy nó ngay sau khi parse mà không theo dõi dependency. Transitive set (tset) biểu diễn bao đóng bắc cầu khi link C++, gắn thẳng vào graph.
4. **Remote execution** dùng cùng API với Bazel; **virtual file system** (Sapling, Watchman): chỉ tải file khi được truy cập, hỏi cả digest của file thay vì đọc file trực tiếp.

## Vì sao
- Tách rule khỏi core làm rule dễ sửa và dễ hiểu. Bỏ phase loại được nhiều loại bug và tăng parallelism.
- Nếu mỗi tầng copy lại tập dependency khi đi lên graph, memory tăng O(n²); Buck1 xử lý bằng code riêng trong từng rule, Buck2 có ranh giới trừu tượng chặt hơn nên cần tset chung.
- Kết quả: build nhanh gấp đôi Buck1; không có thay đổi source thì build lại gần như tức thì. Hàng nghìn kỹ sư chạy hàng triệu build mỗi ngày.
- Cái giá theo bài: viết toàn bộ rule bằng Starlark buộc phải trừu tượng hoá các tối ưu từng nằm rải rác trong rule Java của Buck1 thành API chung, vừa an toàn vừa nhanh là "cân bằng khó".

## Bài học cho SWE
- Khi build system có nhiều phase và graph riêng, gom về một graph incremental với key và hàm tính, vì invalidate đúng phần nhỏ nhất rẻ hơn dựng lại cả graph.
- Khi dependency chỉ biết được sau khi chạy một tool, cho rule API một cách khai báo dependency động có theo dõi, vì suy luận ngoài graph sẽ cho lỗi build giả khi import đổi.

## Liên quan
- [[ci-va-build-quy-mo-lon]] · [[doi-ngon-ngu-va-runtime]]
- [[meta-2023-facebook-ios-architecture]] · [[meta-2018-predictive-test-selection]]
