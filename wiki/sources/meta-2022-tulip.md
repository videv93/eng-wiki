---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-11-09 (trong URL). Phần 1 của hai bài về Tulip; phần 2 là meta-2023-tulip-migration. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2022/11/09/developer-tools/tulip-schematizing-metas-data-platform/"
tags: "Tulip, Serialization, Schema evolution, Thrift, TCompactProtocol, Hive Text, JSON, Logging, Scribe, Forward compatibility, Backward compatibility"
concepts: ["pipeline-du-lieu-va-analytics", "event-driven-va-message-queue", "rpc-va-schema-evolution"]
fulltext: true
---
# Tulip: Schematizing Meta's data platform (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2022/11/09/developer-tools/tulip-schematizing-metas-data-platform/)

> Số liệu là theo Meta, năm 2022.

## Bối cảnh
- Library logging analytics chạy ở web tier và trong service nội bộ (Hack, C++, Java, Python, Haskell), ghi payload theo logging schema vào Scribe. Ingestion Service của warehouse và các hệ thống real-time (Puma, Stylus, XStream) đọc từ đó. Mỗi tháng hàng nghìn kỹ sư tạo, sửa, xoá schema; mỗi ngày hàng petabyte chạy qua.
- Mỗi hệ thống downstream tự chọn format: warehouse dùng Hive Text Delimited, nơi khác dùng JSON.

## Thay đổi chính
Tulip là format binary dùng Thrift TCompactProtocol, đánh field ID theo đúng luật của Thrift struct. Điểm khác: kỹ sư chỉ khai báo tên và kiểu field, còn ID do **module quản lý data platform** gán.
1. **Kỹ sư** tạo hoặc sửa logging schema; sau khi validate, thay đổi được publish sang các hệ thống của data platform.
2. **Module quản lý** dịch logging schema thành serialization schema (tên, kiểu, ID và lịch sử field) trong một transaction, lưu vào serialization schema repository.
3. Thêm field thì nhận ID mới. Đổi kiểu field (ví dụ `isbn` từ i64 sang string) thì cũng nhận ID mới, ID cũ vẫn giữ; nếu store bên dưới không cho đổi kiểu thì library chặn.
4. ID không bao giờ bị xoá; đổi tên được coi là xoá rồi thêm.

## Vì sao
- Hive Text theo vị trí cột và row không tự mô tả: chỉ thêm được cột ở cuối, chèn hoặc xoá cột giữa làm lệch mọi cột sau và row không đọc được nữa. Bài coi đây là vấn đề gốc: reader và writer có lịch deploy riêng nên cần forward và backward compatibility.
- Format text còn phải escape ký tự phân cách ở mọi writer và reader, khó gắn metadata (hostname, checksum), và chậm hơn binary.
- Một format giải được cả sáu vấn đề (chuẩn hoá, reliability, hiệu năng, correctness, compatibility, metadata) nên đáng đầu tư hơn sửa từng cái. So với Hive Text và JSON, Tulip cần ít hơn 40–85% byte và ít hơn 50–90% CPU để serialize và deserialize.
- Bài nói thẳng cái giá: đổi format cho toàn bộ data infrastructure là cược lớn, khó trong ngắn hạn.

## Bài học cho SWE
- Khi producer và consumer deploy độc lập, để hệ thống gán field ID và giữ chúng vĩnh viễn, vì ID dùng lại hoặc format theo vị trí sẽ làm dữ liệu cũ không đọc được.
- Khi đổi kiểu field, cấp ID mới thay vì sửa tại chỗ, vì payload đã ghi với kiểu cũ vẫn phải deserialize được.

## Liên quan
- [[rpc-va-schema-evolution]]
- [[pipeline-du-lieu-va-analytics]] · [[event-driven-va-message-queue]]
- [[meta-2023-tulip-migration]] · [[meta-2019-scribe]] · [[meta-2020-turbine]]
