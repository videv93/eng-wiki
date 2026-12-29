---
type: "source"
company: "Shopify"
year: 2022
year_note: "Ngày đăng 2022-01-27 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://shopify.engineering/fixing-dependency-confusion-ruby-applications"
tags: "Dependency confusion, Bundler, Gemfile.lock, Ruby, CI, Migration"
concepts: ["supply-chain-va-lo-hong", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Shopify vá dependency confusion cho 600 ứng dụng Ruby (Shopify, 2022)

**[[shopify]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/fixing-dependency-confusion-ruby-applications)

> Theo Shopify, 2022. Bài không nêu tổng thời gian của cả dự án.

## Bối cảnh
Một báo cáo bug bounty cho thấy lỗ hổng: nếu ai đó đăng gem công khai trùng tên gem nội bộ với version cao hơn, Bundler sẽ cài gem công khai. Code lạ khi đó chạy trên máy dev, CI và production.

Bundler đã có cách sửa: format `Gemfile.lock` mới ghi rõ mỗi gem lấy từ nguồn nào. Nhưng chuyển sang format mới lại nâng version **mọi** gem, nên ứng dụng nào cũng phải test lại.

## Các bước
1. Một cron job trong CI đưa version Bundler của mọi repo vào data lake. Kết quả: khoảng **600 ứng dụng** dính, và có luôn số đo tiến độ.
2. Team viết plugin cho Bundler: đổi lockfile sang format mới, rồi trả các version về như cũ.
3. Plugin chạy thử ở vài ứng dụng không phục vụ merchant, rồi mở rộng theo lô. Lỗi lộ ra ở build, version Ruby và image.
4. Chạy trên máy cá nhân không kham nổi, nên họ viết CLI chạy trên CI: mỗi repo một môi trường đúng, chạy lệnh, mở pull request.
5. Chủ ứng dụng chỉ còn việc deploy, trước một hạn chót đã báo.

## Vì sao
Tách việc vá lỗ hổng khỏi việc nâng version làm diff nhỏ và ít rủi ro, nên mới tự động hoá được. Công cụ dùng lại được: khi Bundler ra bản chống quay về format cũ, toàn bộ ứng dụng lên bản mới trong **chưa đầy một ngày**.

## Giữ cho khỏi tái phát
CI lỗi khi gặp Bundler cũ, và máy dev mặc định dùng đúng version. Shopify cũng làm việc với nhóm Bundler để sửa tận gốc, thay vì tự viết công cụ canh.

## Cái giá
Họ chấp nhận không lường hết trường hợp lạ từ đầu, nên có một số ứng dụng quay lại format cũ giữa chừng và phải xem tay. Một phần ứng dụng còn phải đợi buildpack của Heroku hỗ trợ bản Bundler mới.

## Bài học cho SWE
- Khi vá lỗ hổng cho hàng trăm repo thì đếm trước đã (vì con số vừa cho biết phạm vi vừa là thước đo tiến độ).
- Khi bản vá kéo theo nâng cấp khác thì tìm cách tách ra (vì diff chỉ có bản vá mới tự động hoá được).

## Liên quan
- [[supply-chain-va-lo-hong]] · [[quan-ly-fleet-va-migrate-code]]
- [[zalando-2023-sbom]] (biết ứng dụng nào dùng gì, từ image đang deploy)
