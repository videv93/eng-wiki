---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-11-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2017/11/09/android/rethinking-android-app-compilation-with-buck/"
tags: "Buck, Java compiler, Stub JAR, Rule pipelining, Source-only ABI, Build graph, Incremental build, Annotation processor"
concepts: ["ci-va-build-quy-mo-lon"]
fulltext: true
---
# Buck biên dịch Java nhanh hơn: bỏ phụ thuộc vào dependency (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2017/11/09/android/rethinking-android-app-compilation-with-buck/)

> Theo Facebook, 2017. Số liệu là theo bài. Bài trước về Buck: [[meta-2013-buck-android-build]]; bản kế nhiệm: [[meta-2023-buck2]].

## Bối cảnh
- Buck lưu build thành DAG các rule, cache output từng rule và chỉ build lại rule phụ thuộc khi output đổi. Với Java, output là JAR; Buck tạo "stub JAR" (bỏ private member và thân method) và dùng stub để quyết định build lại dependent, vì các thay đổi đó không ảnh hưởng dependent.
- Theo bài, các cải tiến trước đó chỉ là incremental, dựa trên giả định cũ; nhóm quyết định xem lại giả định.

## Thay đổi chính
Ba bước, từ ít sang nhiều thay đổi:
1. **Bỏ qua class không dùng:** Buck theo dõi class nào compiler đọc, ghi vào dependency file, và chỉ build lại khi class đã dùng đổi. Facebook: giảm 35% số rule bị build lại; nay mặc định bật ở bản open source.
2. **Rule pipelining:** compiler Java có đủ thông tin tạo stub JAR sau pha "parse+enter", khoảng nửa chặng. Buck thêm compiler plugin sinh stub ở thời điểm đó để dependent bắt đầu compile khi dependency còn đang chạy pha "analyze+generate", giống pipelining của CPU. Facebook: build time giảm 10%; open source cần bật `abi_generation_mode = source`.
3. **Source-only stub generation:** giả định "phải có stub của mọi dependency mới build được rule" bị bỏ. Buck sinh stub chỉ từ source, đoán các thứ lẽ ra lấy từ dependency: một type có tồn tại không, `com.example.base` là package hay class (theo quy ước chữ hoa/thường), tên đầy đủ của type viết ngắn (giả định cùng package), hằng số tham chiếu dependency (giả định không phải compile-time constant). Khi build full JAR, Buck kiểm lại các đoán này và fail build nếu sai; engineer được gợi ý sửa code hoặc opt-out theo từng rule. Annotation processor chạy lúc sinh stub nếu code sinh ra nhìn thấy từ dependent; processor không hợp thì tránh chạy hoặc tắt tính năng cho rule đó.

## Vì sao
- Graph phẳng thì build nhanh vì nhiều rule chạy song song và đường kiểm tra thay đổi ngắn hơn. Nếu không cần build dependency trước, graph nhìn từ Buck có độ sâu gần như không đổi khi app lớn lên, dù graph developer nghĩ vẫn sâu hơn.
- Kết quả trên build Instagram (thử nghiệm đầu): độ sâu graph giảm 77%, cache fetch giảm 50%, build time giảm 30%.
- Cái giá: một số hằng số không inline được (bài nói có thể sửa bằng Redex hoặc ProGuard), có thể fail build khi hằng số cần ở `switch` hoặc annotation; một số rule phải opt-out. Bài không nêu có bao nhiêu rule của Instagram phải opt-out.

## Bài học cho SWE
- Khi build chậm vì chuỗi dependency sâu thì cân nhắc tách bước tạo interface khỏi bước compile đầy đủ (vì dependent chỉ cần interface, và graph nhìn từ build tool phẳng hơn).
- Khi dựa vào giả định để bỏ dependency thì kiểm lại giả định ở bước compile đầy đủ và cho opt-out từng rule (vì giả định sai chỉ làm fail build có hướng dẫn thay vì ra binary sai).

## Liên quan
- [[ci-va-build-quy-mo-lon]]
- [[meta-2013-buck-android-build]] · [[meta-2023-buck2]]
