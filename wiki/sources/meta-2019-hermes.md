---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-07-12 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2019/07/12/android/hermes/"
tags: "Hermes, JavaScript engine, React Native, Bytecode precompilation, No JIT, Garbage collector, TTI, APK size, JSI"
concepts: ["kien-truc-frontend", "doi-ngon-ngu-va-runtime"]
fulltext: true
---
# Hermes: JavaScript engine tối ưu cho React Native trên mobile (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2019/07/12/android/hermes/)

> Theo Facebook, 2019. Bài trước: [[meta-2015-react-native-android]], [[meta-2016-react-native-performance]].

## Bối cảnh
- Facebook thấy JavaScript engine ảnh hưởng đáng kể tới startup và download size của app React Native, nhất là trên thiết bị phổ thông ít RAM, flash chậm. Nhóm tự xây engine mới là Hermes.
- Metric chính của app là time to interact (TTI), download size (APK) và memory; theo bài, chúng ít nhạy với CPU khi thực thi JavaScript, nên đánh đổi khác với engine thông thường.

## Thay đổi chính
1. **Bytecode precompilation:** compiler ahead-of-time chạy lúc build app, nên engine không phải parse source lúc chạy và có thời gian tối ưu bytecode (function deduplication, string table packing). Bytecode được map vào memory và đọc theo nhu cầu, không đọc cả file trước.
2. **Không có JIT:** Hermes cố ý bỏ JIT và tập trung vào interpreter.
3. **Garbage collector riêng:** cấp virtual address space theo chunk khi cần, không cần liên tục (tránh giới hạn của thiết bị 32 bit), moving (chống phân mảnh) và generational.
4. **Lazy compilation ở debug build** để giữ tốc độ reload; production dùng ahead-of-time.
5. **JSI** (API nhẹ nhúng JavaScript engine vào C++) để migration dễ hơn và vẫn giữ JavaScriptCore trên iOS; Fabric và TurboModules dùng JSI.

## Vì sao
- Bytecode map vào memory chỉ đọc có file backing nên OS không swap như Android vẫn có thể evict trang khi thiếu memory, giảm số lần process bị kill do hết memory.
- Bài giải thích không có JIT vì JIT phải warm up khi app khởi động nên khó cải thiện TTI và có thể làm tệ, đồng thời tăng native code size và memory; Hermes kém ở benchmark phụ thuộc CPU nhưng bài cho rằng các benchmark đó không đại diện workload mobile.
- Cái giá: Hermes nhắm ES6 và bỏ một số tính năng ít dùng (như proxy, `eval()` cục bộ); bài không có kế hoạch tích hợp với browser hay Node.js.

## Bài học cho SWE
- Khi metric chính là startup, kích thước và memory thì ưu tiên biên dịch trước và nạp bytecode theo nhu cầu thay vì JIT (vì JIT cần warm up và thêm native code, memory).

## Liên quan
- [[kien-truc-frontend]] · [[doi-ngon-ngu-va-runtime]]
- [[meta-2015-react-native-android]] · [[meta-2016-react-native-performance]]
