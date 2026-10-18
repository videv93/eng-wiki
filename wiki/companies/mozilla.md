---
type: "company"
name: "Mozilla"
years: "2019–2022"
sources: 3
---
# Mozilla

## Mạch tiến hoá
Postmortem sự cố add-on Firefox (2019): chứng chỉ trung gian hết hạn vì team tin sai rằng Firefox bỏ qua ngày hết hạn; bản vá phải đi qua kênh thí nghiệm gắn Telemetry vì là kênh nhanh nhất [[mozilla-2019-su-co-add-ons-chung-chi]]. Năm 2022, GCP âm thầm đổi mặc định sang HTTP/3 làm lộ một bug lặp vô hạn trong ngăn xếp mạng, Firefox treo toàn cầu gần 2 giờ [[mozilla-2022-firefox-outage]]. Ngoài sự cố, năm 2021 MDN kể một lựa chọn kiến trúc nhỏ: autocomplete search chạy hẳn ở client vì dữ liệu đủ nhỏ và phải chạy cả trên bản preview tĩnh [[mozilla-2021-mdn-autocomplete-search]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 4. Điều chỉnh | Chứng chỉ ký add-on hết hạn; 8 bản system add-on và 6 dot release để vá; cần kênh cập nhật nhanh riêng. | [[mozilla-2019-su-co-add-ons-chung-chi]] |
| 2021 | 1. Khởi đầu | Autocomplete của MDN chạy hoàn toàn ở trình duyệt: 11.690 tiêu đề, khoảng 144 KB nén, tải khi focus ô search. | [[mozilla-2021-mdn-autocomplete-search]] |
| 2022 | 3. Quy mô lớn | Firefox treo gần 2 giờ: GCP âm thầm bật HTTP/3 mặc định, lộ bug header chữ thường trong ngăn xếp mạng. | [[mozilla-2022-firefox-outage]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[ha-tang-tim-kiem]]
- [[su-co-va-postmortem]]
