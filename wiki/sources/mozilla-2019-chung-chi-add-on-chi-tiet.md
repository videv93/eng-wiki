---
type: "source"
company: "Mozilla"
year: 2019
year_note: "Bài đăng 5/2019 theo URL; incident từ 3–4/5/2019."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://hacks.mozilla.org/2019/05/technical-details-on-the-recent-firefox-add-on-outage/"
tags: "Certificate chain, HSM, Add-on signing, Hotfix"
concepts: ["su-co-va-postmortem", "bao-mat-ha-tang-va-secret", "deploy-va-release-an-toan"]
fulltext: true
---
# Sửa hơn 15.000 add-on mà không phải ký lại cái nào (Mozilla, 2019)

**[[mozilla]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://hacks.mozilla.org/2019/05/technical-details-on-the-recent-firefox-add-on-outage/)

> Mô tả là theo Mozilla, 2019. Đây là bài kỹ thuật viết ngay sau incident; kết luận về tổ chức nằm ở bài postmortem.

## Bối cảnh
Firefox chỉ chạy add-on có chữ ký. Chuỗi gồm chứng chỉ gốc cất offline trong HSM, một chứng chỉ trung gian, và mỗi add-on một chứng chỉ cuối. Gần như mọi add-on dùng chung **một** chứng chỉ trung gian, và nó hết hạn ngày 4/5/2019. Firefox kiểm tra lại khoảng mỗi 24 giờ, nên người dùng hỏng dần chứ không cùng lúc.

## Cầm máu
Team đẩy ngay một hotfix ngừng kiểm tra lại chữ ký, để ai chưa hỏng thì giữ nguyên.

## Chọn cách sửa
- **Ký lại hơn 15.000 add-on:** hệ ký không làm hàng loạt được, và add-on cài từ nơi khác phải cập nhật tay.
- **Sửa cách Firefox đọc ngày:** phải phát hành bản mới.
- **Thay chứng chỉ trung gian:** khi kiểm chữ ký, Firefox thử mọi chứng chỉ nó biết, không chỉ cái đi kèm add-on. Chứng chỉ mới có **cùng tên và public key** thì chữ ký cũ tự hợp lệ lại.

Mozilla làm song song hai cách sau và phát hành cách thứ ba.

## Đưa tới người dùng
1. Dùng khoá gốc trong HSM để cấp chứng chỉ mới. Có người phải lái xe tới nơi cất, và vài lần cấp sai mất thêm mỗi lần 1–2 giờ.
2. Đóng một system add-on, ký bằng chính chứng chỉ mới, để cài chứng chỉ và buộc Firefox kiểm tra lại.
3. Phát qua Normandy, kênh vốn dùng cho thử nghiệm. Client hỏi kênh này mỗi 6 giờ.

Từ lúc biết tới lúc phát chưa tới 9 giờ, thêm 6–12 giờ để phần lớn người dùng nhận.

## Cái giá
Kênh này không tới được người tắt Studies hay Telemetry, bản Android, và máy sau proxy chặn HTTPS; họ phải chờ bản dot release. Một số người mất dữ liệu gắn với add-on.

## Bài học cho SWE
- Khi hệ phụ thuộc vào thứ có ngày hết hạn thì lập danh sách mọi "bom hẹn giờ" và người theo dõi (vì một chứng chỉ chung làm hỏng tất cả cùng lúc).
- Khi phát hành phần mềm cho client thì giữ một kênh hotfix riêng, tách khỏi telemetry (vì mượn kênh thử nghiệm sẽ bỏ sót người đã tắt nó).

## Liên quan
- [[su-co-va-postmortem]] · [[bao-mat-ha-tang-va-secret]] · [[deploy-va-release-an-toan]]
- [[mozilla-2019-su-co-add-ons-chung-chi]] (kết quả postmortem của cùng incident) · [[shopify-2022-chung-chi-goc-het-han]]
