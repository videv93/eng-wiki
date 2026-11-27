---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-04-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2016/04/13/ios/automatic-memory-leak-detection-on-ios/"
tags: "iOS, Objective-C, Memory leak, Retain cycle, FBRetainCycleDetector, FBAllocationTracker, FBMemoryProfiler, Reference counting, Block ABI, Generation tracking"
concepts: ["observability-va-monitoring", "kien-truc-frontend"]
fulltext: true
---
# Automatic memory leak detection on iOS (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2016/04/13/ios/automatic-memory-leak-detection-on-ios/)

> Theo Facebook, 2016. Facebook open source ba tool: FBRetainCycleDetector, FBAllocationTracker, FBMemoryProfiler. Bài trước về OOM: [[meta-2015-ios-fooms]].

## Bối cảnh
- Mọi tính năng của app Facebook iOS chung một memory space; một tính năng leak là cả app chịu. Nhiều kỹ sư sửa nhiều phần codebase nên leak là chắc chắn xảy ra. Tìm bằng Xcode và Instruments phải làm tay (build profiling, dùng app tái hiện kịch bản, soi spike, lần nguồn) và lặp lại mỗi lần, nên leak khó bị bắt sớm trong dev cycle.
- Objective-C dùng reference counting. Hai object giữ nhau, trực tiếp hoặc thường là qua object trung gian, tạo retain cycle; profiling tay cho thấy app có nhiều cycle như vậy, dễ tạo mà khó tìm.

## Thay đổi chính
1. **FBRetainCycleDetector coi object là node, reference là edge, rồi duyệt DFS.** Chỉ strong reference gây cycle. Với object, runtime cho ivar layout và weak ivar layout, phần chênh là strong; Objective-C++ thì parse type encoding của struct; collection phải enumerate.
2. **Block thì dò bằng blackbox** (ý tưởng từ project Circle của Mike Ash): theo block ABI biết vị trí các reference, rồi dựng object giả có "release detector" ở đúng các vị trí đó. Khi dealloc object giả, detector nào nhận `release` là strong reference.
3. **Client chạy detector trên timer** trong internal build của nhân viên, quét định kỳ một phần memory. Lần chạy đầu detector không duyệt kịp toàn bộ memory, nên FBAllocationTracker theo dõi alloc/dealloc của mọi subclass `NSObject` để cấp candidate, overhead tối thiểu.
4. **Backend gom cycle trong ngày:** lấy tên class riêng của Facebook, tìm cycle tối thiểu đã báo nằm trong mỗi cycle, nhóm theo đó và chỉ báo cycle tối thiểu.
5. **Backend chạy `git/hg blame` trên code của cycle,** đoán change gần nhất là thủ phạm và giao task cho người sửa cuối.
6. **FBMemoryProfiler cho profile tay ngay trong app,** không cần cắm máy vào computer; generation tracking chụp các object còn sống được cấp phát giữa hai mốc, hợp với thao tác lặp như vào/ra một View Controller.

## Vì sao
- Một bad link có thể sinh nhiều cycle: báo riêng từng cycle là trùng, gộp hai cycle chỉ vì chung một link lại có thể trộn hai lỗi khác nhau, nên Facebook nhóm theo cycle tối thiểu. `release` chỉ gửi tới strong reference khi owner bỏ ownership, nên release detector phân biệt được strong/weak mà ABI không cho biết.
- Cái giá: detector không quét nổi toàn bộ memory nên cần thêm tracker chọn candidate; enumerate collection có thể có side effect; người nhận task chỉ là phỏng đoán từ blame.

## Bài học cho SWE
- Khi tìm leak bằng profiling tay phải lặp lại mỗi lần thì chạy detector liên tục trên internal build (vì quy trình tay làm leak không được bắt sớm trong dev cycle).
- Khi một nguyên nhân sinh nhiều báo cáo thì gom về đơn vị tối thiểu trước khi giao task (vì không muốn báo hai lần một lỗi, cũng không gộp hai lỗi khác nhau).
- Khi runtime không cho biết reference là strong hay weak thì dò bằng hành vi: đặt detector vào chỗ reference và xem cái nào nhận `release` (vì chỉ strong reference nhận message đó).

## Liên quan
- [[observability-va-monitoring]] · [[kien-truc-frontend]]
- [[meta-2015-ios-fooms]] · [[pinterest-2021-su-co-oom-ios]] · [[meta-2016-remodel-ios-models]]
