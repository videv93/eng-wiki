---
type: "source"
company: "Meta"
year: 2023
year_note: "Bài đăng 2023-10-17 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2023/10/17/data-infrastructure/automating-product-deprecation-meta/"
tags: "SCARF, Product deprecation, Deletion roadmap, Workflow management, Dead code, Dependency graph"
concepts: ["quan-ly-fleet-va-migrate-code", "tu-dong-hoa-van-hanh", "deprecation-va-technical-debt"]
fulltext: true
---
# Automating product deprecation (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2023/10/17/data-infrastructure/automating-product-deprecation-meta/)

> Số liệu là theo Meta, năm 2023. Bài là phần một của ba bài về SCARF và không nêu số liệu.

## Bối cảnh
- Meta liên tục ship và bỏ product, feature. Bài nêu failure mode khi không có quy trình: giữ code không dùng nhiều năm (ví dụ feature cho sự kiện vài năm một lần); kỹ sư tự dọn mất nhiều thời gian vì phải xác định đúng mọi mảnh code và data của product và không đụng thứ khác; có nguy cơ xoá nhầm table hay code còn dùng chung, gây trải nghiệm xấu cho user.
- Playbook mô tả cách thông báo, cho user tải dữ liệu, tắt product và khi nào xoá; còn xoá code và data thực tế là bài toán engineering, đó là việc của **SCARF (Systematic Code and Asset Removal Framework)**.

## Thay đổi chính
1. **Import:** kỹ sư đưa product vào SCARF; SCARF xác định code và data thành phần, cùng dependency nội bộ và bên ngoài.
2. **Scoping:** kỹ sư chỉ quyết "Flag Dependency" hoặc "Add to Project" ở biên (ví dụ tích hợp Moments với Sharing của app Facebook phải cắt vì Sharing không bị xoá); SCARF tự tính thứ tự xoá cho phần bên trong.
3. **Deletion roadmap:** thứ tự xoá an toàn, làm mới hằng ngày, mã hoá logic nghiệp vụ liên hệ thống để xoá thượng nguồn trước phụ thuộc (ví dụ không xoá data trước code đọc ghi nó vì sẽ sinh data mới phải dọn lại).
4. **Phân tích tĩnh và động** cấp metric: asset có metric là đang dùng và bị chặn xoá tự động; asset không có metric thì xoá tự động; kỹ sư thấy chính xác cái gì đang chặn.
5. **Override và instant code change:** kỹ sư đánh dấu tín hiệu không đủ chặn (ví dụ endpoint nhận một request mỗi ngày) và chọn một cách cắt dependency để tạo change request ngay.
6. SCARF cũng được gợi ý khi nhắc migrate API cũ, vì bỏ call site hay product nhiều khi rẻ hơn migrate.

## Vì sao
- Nhiều dependency không gây lỗi compile nếu bỏ qua (traffic vào endpoint), nên cần người quyết trên tín hiệu mang tính chủ quan; feedback loop giữa tự động và kỹ sư làm project tiến lên.
- Xoá cả thư mục một lần không được vì hệ thống ngoài không commit nguyên tử; liên kết giữa các hệ thống thường yếu hơn liên kết giữa hai class cùng ngôn ngữ và chỉ lộ ra khi test change request.
- Bài không nêu số project hay thời gian tiết kiệm; hai bài sau nêu số.

## Bài học cho SWE
- Khi gỡ một product lớn, lập roadmap xoá theo thứ tự phụ thuộc rồi mới xoá (vì xoá đồng loạt hoặc xoá data trước code sinh lại data cần dọn).
- Khi tự động hoá việc xoá, coi "có metric sử dụng" là chặn và cho người override có ghi nhận (vì tín hiệu như traffic nhỏ cần phán đoán của người).

## Liên quan
- [[deprecation-va-technical-debt]]
- [[quan-ly-fleet-va-migrate-code]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2023-automating-dead-code-cleanup]] · [[meta-2023-automating-data-removal]]
