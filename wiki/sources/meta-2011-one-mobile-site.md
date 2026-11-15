---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-03-31 (trong URL), lúc bắt đầu rollout m.facebook.com mới. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2011/03/31/android/one-mobile-site-to-serve-thousands-of-phones/"
tags: "Mobile web, XHP, Javelin, WURFL, UI component, Progressive enhancement, Single codebase"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# One Mobile Site to Serve Thousands of Phones (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2011/03/31/android/one-mobile-site-to-serve-thousands-of-phones/)

> Theo Facebook, 2011. Dữ liệu capability: [[meta-2010-crowdsource-mobile-device-capabilities]].

## Bối cảnh
- Hai site mobile: m.facebook.com (máy ít tính năng, không JavaScript) và touch.facebook.com (máy cảm ứng). Mỗi site bị kéo xuống mẫu số chung thấp nhất, và mỗi tính năng phải làm lại cho web, m, touch, app native; theo bài, làm không đều nên máy này thiếu tính năng máy kia.

## Thay đổi chính
- Một site, một framework (XHP, Javelin, WURFL); server chọn bản hợp với từng máy.
- Engineer dùng component XHP như `<m:button label="Share" />`; component tự render theo máy: không CSS, CSS cơ bản, hay màn cảm ứng.
- Máy WebKit mới dùng CSS3 và API HTML5; máy khác được xử lý riêng (không bàn phím, màn nhỏ, bug browser).

## Vì sao
- Khác biệt giữa máy nằm trong component nên tính năng chỉ làm một lần. Bài không nêu cái giá của framework.

## Bài học cho SWE
- Khi phục vụ nhiều loại client, đặt việc chọn cách render vào tầng component, vì nhiều codebase song song sẽ lệch nhau.

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2010-crowdsource-mobile-device-capabilities]]
