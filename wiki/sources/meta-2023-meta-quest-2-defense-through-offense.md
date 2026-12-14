---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-09-12 (trong URL); lỗ hổng được tìm ở code review năm 2021. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2023/09/12/security/meta-quest-2-defense-through-offense/"
tags: "Meta Quest 2, VROS, Android, VR Runtime, Runtime IPC, Memory corruption, ASLR, RELRO, SELinux, Exploit"
concepts: ["bao-mat-ha-tang-va-secret", "kiem-thu-do-tin-cay"]
fulltext: true
---
# Meta Quest 2: viết exploit để cải thiện phòng thủ (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/09/12/security/meta-quest-2-defense-through-offense/)

> Theo Meta, 2023. Lỗ hổng chưa bao giờ lên production; bài mô tả exploit do team Native Assurance tự viết.

## Bối cảnh
- 2021, team Native Assurance (Product Security) review tay service đặc quyền VR Runtime trên VROS (bản AOSP của Quest) và thấy nhiều lỗi memory corruption mà app bất kỳ cũng kích hoạt được. Lỗi do một commit năm 2021 thêm handler cho message Runtime IPC mới.
- VR app nói chuyện với VR Runtime (domain `priv_app`) qua Runtime IPC tự viết, dùng UNIX pipe và ashmem, có broker kiểm quyền; app thường chạy ở `untrusted_app`. Mọi input từ app sang service này là attack surface.

## Thay đổi chính
Thay vì chỉ vá, team viết trọn exploit leo thang đặc quyền để biết kẻ tấn công thật sẽ làm gì:
1. Handler `SetPerformanceIdealFeatureState` dùng `request.Feature` do client điều khiển để đánh chỉ số vào mảng tĩnh 31 phần tử trong `.bss`, cho phép ghi 8 byte tại offset tuỳ ý, lặp lại ổn định.
2. Phân tích layout `.bss` bằng Ghidra, team chọn con trỏ hàm Vulkan nằm sau mảng (`vkGetPhysicalDeviceImageFormatProperties`) làm đích ghi, rồi gọi RPC `CreateSwapChain` để chương trình nhảy vào đó.
3. ASLR bị vượt vì app và VR Runtime đều fork từ `zygote64`, nên thư viện nạp ở cùng địa chỉ trong hai process.
4. Chuỗi gadget cuối nạp một `.so` từ thư mục data của app thường; kết quả là chạy native code tuỳ ý trong VR Runtime.

## Vì sao
Kịch bản chọn là app độc hại hoặc app sideload để jailbreak, vì ai sở hữu headset cũng bật được developer mode. Exploit chỉ ra hai điểm yếu có thể sửa chung:
- VR Runtime nạp nhiều con trỏ hàm bằng `dlopen`/`dlsym` vào vùng global ghi được. Meta đã đổi code để đánh dấu các con trỏ này read-only sau khi khởi tạo (kiểu full RELRO) và đang làm LLVM compiler pass để tổng quát hoá.
- Chính sách SELinux mặc định của Android cho app đặc quyền chạy code dưới `/data/app`, tức thực thi được thư viện của app kém đặc quyền hơn. Bài nói đây là chỗ Android nên cải thiện; Meta chưa có giải pháp.

## Cái giá
Tối thiểu là công sức của một exploit đầy đủ để lấy bài học phòng thủ. Bài không nêu số lỗi tìm thấy, thời gian bỏ ra hay độ phủ của RELRO sau khi áp dụng.

## Bài học cho SWE
- Khi review thấy lỗi memory corruption trong service đặc quyền thì viết exploit tới cùng trên bản chưa phát hành (vì chỉ khi đó mới thấy mitigation nào thật sự chặn được).
- Khi con trỏ hàm được gán lúc khởi động thì đặt vùng nhớ chứa nó thành read-only sau khi gán (vì nếu không, một primitive ghi tuỳ ý sẽ chiếm được control flow).

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[kiem-thu-do-tin-cay]]
- [[meta-2019-zoncolan]] · [[meta-2020-pysa]]
