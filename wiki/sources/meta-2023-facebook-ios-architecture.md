---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-02-06 (trong URL); bài kể các quyết định 2014–2022, phần lớn thời Facebook. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Kiến trúc"
url: "https://engineering.fb.com/2023/02/06/ios/facebook-ios-app-architecture/"
tags: "iOS, FBiOS, ComponentKit, Declarative UI, Core Data, Dylib, App startup, Buck, Code generation, Plugin system, Swift, C++"
concepts: ["kien-truc-frontend", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# The evolution of Facebook's iOS app architecture (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/02/06/ios/facebook-ios-app-architecture/)

> Theo Meta, năm 2023. Các quyết định 2014–2020 thuộc thời Facebook.

## Bối cảnh
- App Facebook cho iOS (FBiOS) được viết lại native năm 2012, từ đó có hàng nghìn kỹ sư và hàng trăm người sửa cùng lúc. Codebase trộn C++, Objective-C(++) và Swift, gồm hàng chục dylib, gần như không gọi thẳng SDK của Apple, sinh code nhiều qua Buck; không có cache của build system thì build mất cả ngày.
- Bài nói kiến trúc này không được thiết kế trước, mà là kết quả của mười năm quyết định.

## Thay đổi chính
1. **2014, UI và data model**: News Feed dùng Core Data (object mutable) trong kiến trúc nhiều thread, cộng MVC với data flow hai chiều, sinh bug không xác định khó tái hiện. Apple chưa có declarative UI, nên team tự viết framework theo kiểu React với data flow một chiều, sau open source là ComponentKit. Bài nói hiệu năng FBiOS tăng 50%.
2. **2015–2016, startup**: cuối 2015 app khởi động gần 30 giây, có nguy cơ bị OS kill. Thời gian trước `main()` tăng theo kích thước code, và hệ thống module cho mỗi sản phẩm tự gắn việc nặng vào startup. Team dời phần lớn code sản phẩm vào dylib lazy load.
3. **2016, cái giá của dylib**: code ở startup gọi vào dylib phải bọc bằng `FBCallFunctionInDylib` kèm enum dylib viết cứng; chọn sai enum chỉ lỗi lúc chạy, và `NSClassFromString()` hỏng khi class nằm trong dylib chưa nạp.
4. **2017–2018, Buck query và code generation**: Buck dựng dependency graph truy vấn được; từ đó sinh bảng "function/class sang dylib" lúc build, call site không còn cần enum. Cách này thành nền cho plugin system thay hệ thống module lúc chạy.
5. **Plugin system** báo lỗi lúc build: plugin có thể nạp dylib trên đường startup, màn hình không có plugin nào render, hai plugin trùng chức năng.
6. **2020, ngôn ngữ**: Apple ra nhiều API chỉ có Swift, mà C++ chưa interop với Swift. Hướng dẫn mới: API hướng tới product không chứa C++, phần C++ được giấu sau plugin.

## Vì sao
- Data flow một chiều và object bất biến làm code dễ suy luận trong môi trường nhiều thread.
- Dylib chặn được việc startup tăng không giới hạn theo số sản phẩm. Mapping sinh lúc build từ input cục bộ nên không phải check in, không có merge conflict, quan trọng khi số kỹ sư có thể gấp đôi mỗi năm.
- Plugin system đổi lỗi lúc chạy thành lỗi lúc build: app build xong thì không crash vì thiếu chức năng hay nạp dylib lúc startup, và code chia sẻ được với app khác.
- Cái giá theo bài: kỹ sư mới phải bỏ kiến thức API Apple để học infra nội bộ; lỗi plugin không có trên Stack Overflow, khó debug; registry tính năng bị sinh ra nên khó tìm. Năm 2020 là lần đầu kích thước app và tính biểu đạt nhường chỗ cho hiệu suất của developer.
- Bài thừa nhận phần cứng và OS mới (dyld3, chain fixups, SwiftUI) làm một số tối ưu cũ bớt cần thiết, nên FBiOS đang xem lại để gần cách làm chuẩn của nền tảng.

## Bài học cho SWE
- Khi startup tăng theo số tính năng, lazy load phần code không cần lúc khởi động và kiểm tra lúc build rằng đường startup không chạm vào phần đó, vì kiểm lúc chạy chỉ bắt được lỗi sát ngày release.
- Khi call site phải biết chi tiết đóng gói (dylib nào chứa hàm nào), sinh mapping từ build graph thay vì viết tay, vì thông tin viết tay sai thì chỉ lộ lúc chạy.
- Khi thay SDK của nền tảng bằng framework nội bộ, tính cả chi phí đào tạo và việc xem lại sau vài năm, vì nền tảng có thể bắt kịp và framework riêng thành gánh nặng.

## Liên quan
- [[kien-truc-frontend]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2020-messenger-lightspeed]] · [[meta-2023-buck2]] · [[meta-2014-messenger-mobile-first]]
