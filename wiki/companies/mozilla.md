---
type: "company"
name: "Mozilla"
years: "2018–2022"
sources: 5
---
# Mozilla

## Mạch tiến hoá
Postmortem incident add-on Firefox (2019): chứng chỉ trung gian hết hạn vì team tin sai rằng Firefox bỏ qua ngày hết hạn; bản vá phải đi qua kênh thí nghiệm gắn Telemetry vì là kênh nhanh nhất [[mozilla-2019-su-co-add-ons-chung-chi]]. Năm 2022, GCP âm thầm đổi mặc định sang HTTP/3 làm lộ một bug lặp vô hạn trong ngăn xếp network, Firefox treo toàn cầu gần 2 giờ [[mozilla-2022-firefox-outage]]. Ngoài incident, năm 2021 MDN kể một lựa chọn kiến trúc nhỏ: autocomplete search chạy hẳn ở client vì dữ liệu đủ nhỏ và phải chạy cả trên bản preview tĩnh [[mozilla-2021-mdn-autocomplete-search]]. Về thiết kế, Firefox Sync mã hoá dữ liệu sync mà Mozilla không giữ khoá: từ 2014, mật khẩu sinh trên máy cả token xác thực lẫn khoá giải mã, chỉ token lên server [[mozilla-2018-firefox-sync-private-by-design]]. Bài kỹ thuật cùng năm kể cách cứu hơn 15.000 add-on mà không phải ký lại [[mozilla-2019-chung-chi-add-on-chi-tiet]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2014 | 3. Quy mô lớn | Firefox Sync: token xác thực và khoá giải mã dẫn xuất từ passphrase trên máy, khoá không lên server; 4/2014 bỏ ghép khoá thủ công (bài 11/2018). | [[mozilla-2018-firefox-sync-private-by-design]] |
| 2019 | 4. Điều chỉnh | Chứng chỉ ký add-on hết hạn; 8 bản system add-on và 6 dot release để vá; cần kênh cập nhật nhanh riêng. | [[mozilla-2019-su-co-add-ons-chung-chi]] |
| 2019 | 3. Quy mô lớn | Chi tiết kỹ thuật: thay chứng chỉ trung gian cùng public key, phát qua system add-on. | [[mozilla-2019-chung-chi-add-on-chi-tiet]] |
| 2021 | 1. Khởi đầu | Autocomplete của MDN chạy hoàn toàn ở trình duyệt: 11.690 tiêu đề, khoảng 144 KB nén, tải khi focus ô search. | [[mozilla-2021-mdn-autocomplete-search]] |
| 2022 | 3. Quy mô lớn | Firefox treo gần 2 giờ: GCP âm thầm bật HTTP/3 mặc định, lộ bug header chữ thường trong ngăn xếp network. | [[mozilla-2022-firefox-outage]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[deploy-va-release-an-toan]]
- [[ha-tang-tim-kiem]]
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[su-co-va-postmortem]]
- [[transport-protocol]]
- [[xac-thuc-va-phan-quyen]]
