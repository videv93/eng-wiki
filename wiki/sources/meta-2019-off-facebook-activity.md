---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-08-20 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2019/08/20/data-infrastructure/off-facebook-activity/"
tags: "Off-Facebook Activity, Data warehouse, Daily partition, Separable identifier, SID, Encrypted ID, Measurement ID, Privacy, Data deletion, Facebook Login"
concepts: ["pipeline-du-lieu-va-analytics", "ma-hoa-dau-cuoi-va-quyen-rieng-tu", "data-retention-va-xoa-du-lieu"]
fulltext: true
---
# Redesigning our systems to provide more control over Off-Facebook activity (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2019/08/20/data-infrastructure/off-facebook-activity/)

> Theo Facebook, 2019. Số liệu là theo bài.

## Bối cảnh
- Off-Facebook Activity cho user xem hoạt động mà app, website đối tác gửi cho Facebook và ngắt liên kết hoạt động đó khỏi tài khoản (kế hoạch công bố ở F8 2018, rollout 2019).
- Nội dung user (post, ảnh) nằm trong online storage real-time tổ chức theo user, xoá trực tiếp được. Phần lớn off-site activity lại nằm trong data warehouse: bảng chia partition theo ngày như server log, ghi thêm vào cuối, hết hạn thì bỏ từ đầu, không tổ chức theo người.

## Thay đổi chính
1. Facebook chạy discovery từ root table xuống leaf table để xác định bảng nào chứa off-site activity (dữ liệu doanh nghiệp gửi qua business tool) và phân biệt với on-site.
2. Họ dựng bản sao tập trung các điểm dữ liệu chính, tổ chức theo user, để hiện trong UI và truy vấn real-time.
3. Data warehouse không sửa hay xoá từng dòng (chỉ thay cả bảng), nên Facebook chọn ngắt liên kết thay vì xoá: cấp mỗi người một separable identifier (SID), thay khoá UID bằng SID trong bảng, và giữ mapping SID↔UID ở nơi riêng. Khi user chọn ngắt, mapping bị xoá thường trong 48 giờ rồi cấp SID mới; chọn ngắt về sau thì SID xoay hằng ngày.
4. Bảng chứa lẫn UID và SID bị bỏ UID, đổi sang SID, hoặc bỏ hẳn; bảng trộn on-site và off-site được tách cùng owner. Trường ghép chứa identifier thì mã hoá bằng encrypted ID (EID): xoá hoạt động thì huỷ key và mapping không phục hồi được.
5. Ca đặc biệt: đo lường cho doanh nghiệp dùng Measurement ID (MID), ngắt thì đổi MID ngẫu nhiên, còn user chọn ngắt về sau được gán bucketed MID chung cho nhiều người; điều tra security giữ một tập nhỏ dữ liệu bị gắn cờ trong bảng riêng có kiểm soát truy cập; Facebook Login giữ app-scoped ID lẫn giữa hàng trăm ASID chưa từng kết nối làm nhiễu.

## Vì sao
- Theo bài, xoá dữ liệu khỏi nhiều database, bảng, dòng thì chậm và không chắc đáng tin; ngắt liên kết với tài khoản nhanh và chắc hơn.
- Vì chỉ có bulk method, Facebook cho ngắt toàn bộ off-site activity hiện tại cùng lúc, cộng với ngắt một đối tác về sau, thay vì xoá từng mục.
- UI yêu cầu mật khẩu và không hiện activity của browser dùng chung hay lúc chưa đăng nhập, vì activity theo device/browser có thể thuộc người khác.

## Cái giá
Bài nói chi phí kỹ thuật cao và đây là "version 1". Bulk disconnect mất độ chi tiết; ngắt Login có thể khiến user mất truy cập app bên thứ ba, nên phải giữ ASID cùng noise. Bài không nêu số lượng bảng hay thời gian dự án.

## Bài học cho SWE
- Khi storage không cho xoá từng dòng (warehouse theo partition) thì khoá dữ liệu bằng identifier tách rời và phá mapping (vì xoá hàng loạt nhiều bảng chậm và khó chắc đúng).
- Khi cần cả quyền riêng tư lẫn số liệu tổng hợp thì cấp identifier riêng cho từng mục đích, nhóm user đã ngắt vào bucket chung (vì đo lường không cần biết từng người).

## Liên quan
- [[data-retention-va-xoa-du-lieu]]
- [[pipeline-du-lieu-va-analytics]] · [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[meta-2019-partially-blind-signatures]]
