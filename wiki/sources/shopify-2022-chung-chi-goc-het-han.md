---
type: "source"
company: "Shopify"
year: 2022
year_note: "Năm lấy từ danh sách nguồn; incident ngày 30/9/2021."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://shopify.engineering/that-old-certificate-expired-and-started-an-outage-this-is-what-happened-next"
tags: "TLS, Let's Encrypt, Dependency, Keep-alive, Deploy lock"
concepts: ["su-co-va-postmortem", "bao-mat-ha-tang-va-secret", "deploy-va-release-an-toan"]
fulltext: true
---
# Chứng chỉ gốc hết hạn, và lệnh lock deploy cứu cả platform (Shopify, 2022)

**[[shopify]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/that-old-certificate-expired-and-started-an-outage-this-is-what-happened-next)

> Mô tả là theo Shopify, 2022.

## Bối cảnh
Let's Encrypt báo trước nhiều tháng rằng chứng chỉ gốc cũ hết hạn ngày 30/9/2021. Shopify đã chuẩn bị phần edge, nơi khách truy cập. Lỗi lại nổ ra giữa **các service nội bộ**.

## Điều gì xảy ra
1. 10:00: chứng chỉ gốc cũ hết hạn. 10:15: monitor báo lỗi chứng chỉ.
2. Việc đầu tiên team làm là **lock deploy** của monolith.
3. Trình duyệt và `curl` không tái hiện được, `openssl` thì có. Vậy lỗi tuỳ client.
4. Lần theo cây dependency, họ thấy `httpclient`, một thư viện Ruby được kéo vào gián tiếp. Nó mang theo bộ chứng chỉ gốc riêng, đã **sáu năm** chưa cập nhật.
5. Họ fork thư viện, thay file chứng chỉ, thử ở canary rồi dùng automation mở pull request cho các repo khác.

## Vì sao lỗi tới trễ 15 phút
TLS chỉ kiểm tra chứng chỉ khi mở kết nối. Các kết nối keep-alive cũ vẫn chạy. Chỉ khi một deploy tạo lại pod thì kết nối mới bị từ chối.

Vì thế lock deploy có tác dụng lớn: monolith chỉ hỏng ở canary, phần còn lại giữ kết nối cũ. Ảnh hưởng dừng ở gợi ý sản phẩm, chiến dịch marketing và xác nhận đơn bị trễ.

## Cái giá
Fork là bản vá tạm, nên phải thêm hệ tự cập nhật chứng chỉ vào fork. Dùng bộ chứng chỉ của hệ điều hành được coi là hướng tốt hơn, nhưng cần rà lại mọi môi trường.

## Bài học cho SWE
- Khi có lỗi chưa rõ nguyên nhân thì dừng deploy trước (vì process đang chạy có thể còn sống nhờ trạng thái mà bản mới không có).
- Khi chuẩn bị cho một mốc hết hạn thì rà cả client nội bộ và thư viện gián tiếp (vì chúng có thể mang bộ chứng chỉ riêng).

## Liên quan
- [[su-co-va-postmortem]] · [[bao-mat-ha-tang-va-secret]] · [[deploy-va-release-an-toan]]
- [[mozilla-2019-chung-chi-add-on-chi-tiet]] (cũng do chứng chỉ hết hạn) · [[shopify-2022-dependency-confusion]]
