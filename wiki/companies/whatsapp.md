---
type: "company"
name: "WhatsApp"
years: "2012–2014"
sources: 2
---
# WhatsApp

## Mạch tiến hoá
Năm 2012, một server FreeBSD + Erlang giữ 2,28 triệu kết nối TCP mà vẫn dư CPU, nhờ nâng giới hạn kernel [[whatsapp-2012-2-trieu-ket-noi]]. Bản tóm tắt của HighScalability đầu 2014 cho thêm phần câu chuyện (nguồn thứ cấp, tác giả tự nói chưa biết kiến trúc tổng thể): server bắt đầu từ ejabberd rồi viết lại phần lớn, đổi XMPP sang giao thức riêng; tin nhắn chỉ xếp hàng trên server tới khi client lấy; đi từ 200K lên 2,8 triệu kết nối mỗi máy bằng cách gỡ tranh chấp khoá trong BEAM và FreeBSD, đo mỗi giây theo độ dài hàng đợi message, kiểm thử bằng traffic production. Đầu 2014: 450 triệu user, 50 tỉ tin/ngày, 32 kỹ sư [[whatsapp-2014-kien-truc-erlang]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2011 | 2. Tăng trưởng | 1 triệu kết nối TCP trên một máy (được nhắc lại trong bài 2012). | [[whatsapp-2012-2-trieu-ket-noi]] |
| 2011 | 2. Tăng trưởng | (Qua HighScalability) 200K → 2,8 triệu kết nối/máy: gỡ tranh chấp khoá trong BEAM, vá FreeBSD, đo mỗi giây, test bằng traffic thật (bài 2014). | [[whatsapp-2014-kien-truc-erlang]] |
| 2012 | 2. Tăng trưởng | 2,28 triệu kết nối/máy (FreeBSD 8.2, Erlang R14B03, 24 luồng, ~96GB RAM). | [[whatsapp-2012-2-trieu-ket-noi]] |
| 2014 | 3. Quy mô lớn | (Qua HighScalability) 450 triệu user, 50 tỉ tin/ngày, 32 kỹ sư, hơn 8.000 core; ejabberd → giao thức riêng, không lưu lịch sử chat. | [[whatsapp-2014-kien-truc-erlang]] |

## Concept liên quan
- [[doi-ngon-ngu-va-runtime]]
- [[kiem-thu-do-tin-cay]]
- [[load-test-va-capacity]]
- [[realtime-va-fan-out]]
- [[scale-doc-truoc]]
