---
type: concept
name: Supply chain và vá lỗ hổng
sources: [meta-2016-yarn, go-2022-chong-supply-chain, shopify-2022-dependency-confusion, lyft-2022-vulnerability-cascade, zalando-2023-sbom, posthog-2025-shai-hulud, vercel-2025-cve-2025-66478, tanstack-2026-npm-compromise, rust-2026-miri-cache-lo-secret]
---
# Supply chain và vá lỗ hổng

## Bài toán
Phần lớn code chạy ở production do người ngoài viết. Hai việc khác nhau nhưng dùng chung công cụ. Một là **chặn code độc** đi vào qua dependency hay qua CI. Hai là **vá thật nhanh** khi một thư viện phổ biến có lỗ hổng, trên hàng trăm tới hàng nghìn repo mà mỗi repo có chủ riêng.

## Diễn tiến theo thời gian
- **2016 · Facebook:** Yarn thêm lockfile và checksum để mọi máy cài ra cùng một kết quả. [[meta-2016-yarn]]
- **2022 · Shopify:** 600 ứng dụng Ruby dính dependency confusion; tách bản vá khỏi việc nâng version rồi tự động hoá. [[shopify-2022-dependency-confusion]]
- **2022 · Go:** version không tự đổi, nội dung không sửa được, build không chạy code lạ. [[go-2022-chong-supply-chain]]
- **2022 · Lyft:** graph các image cho biết lỗ hổng đến từ image cha nào. [[lyft-2022-vulnerability-cascade]]
- **2023 · Zalando:** SBOM của mọi ứng dụng nằm trong data lake, ai cũng query được. [[zalando-2023-sbom]]
- **2025 · PostHog:** một pull request lấy token của bot, rồi token npm, và worm bắt đầu từ đó. [[posthog-2025-shai-hulud]]
- **2025 · Vercel:** lỗ hổng CVSS 10.0 ở React Server Components, chỉ có cách vá, không có workaround. [[vercel-2025-cve-2025-66478]]
- **2026 · TanStack:** 84 version độc hại lên npm qua cache của CI, dù không token npm nào bị lộ. [[tanstack-2026-npm-compromise]]
- **2026 · Rust:** Miri ghi biến môi trường vào thư mục được cache, nên pull request đọc được secret. [[rust-2026-miri-cache-lo-secret]]

## Các lựa chọn và đánh đổi
| Biện pháp | Chặn được | Không chặn được | Nguồn |
|---|---|---|---|
| Lockfile và checksum | Bản mới tự lọt vào build | Bản độc hại có người chủ động nâng lên | [[go-2022-chong-supply-chain]] [[meta-2016-yarn]] |
| Tắt script lúc cài, đợi vài ngày mới nhận bản mới | Worm chạy ngay khi cài | Code độc chạy khi test hay khi chạy ứng dụng | [[posthog-2025-shai-hulud]] |
| Trusted publishing (OIDC) | Token npm lâu dài bị đánh cắp | Code lạ chạy ngay trong workflow phát hành | [[tanstack-2026-npm-compromise]] |
| SBOM cho mọi ứng dụng | Không biết ai đang dính | Thư viện bị gộp, mất metadata | [[zalando-2023-sbom]] |
| Tự mở pull request hàng loạt | Đợi từng team tự làm | Lỗi nằm ở image cha chưa được vá | [[shopify-2022-dependency-confusion]] [[lyft-2022-vulnerability-cascade]] |

## Quy tắc rút ra
1. **Code của người ngoài không được chạy chung vùng với secret,** và cache cũng là một đường đi qua ranh giới đó. [[posthog-2025-shai-hulud]] [[tanstack-2026-npm-compromise]] [[rust-2026-miri-cache-lo-secret]]
2. **Lập danh sách trước khi có lỗ hổng.** Câu hỏi đầu tiên luôn là ai đang dùng. [[zalando-2023-sbom]] [[shopify-2022-dependency-confusion]]
3. **Chỉ báo thứ sửa được, cho đúng người sửa được.** [[lyft-2022-vulnerability-cascade]]
4. **Tách bản vá khỏi việc nâng cấp khác** để diff đủ nhỏ mà tự động hoá. [[shopify-2022-dependency-confusion]]
5. **Theo dõi việc phát hành của chính mình.** TanStack biết tin từ người ngoài. [[tanstack-2026-npm-compromise]]

## Câu hỏi mở
- Đợi vài ngày mới nhận bản mới thì bản vá khẩn cũng tới chậm. Chưa có nguồn nào kể cách cân hai việc này.
- Chưa có nguồn đo thời gian vá trung bình trên cả fleet trước và sau khi tự động hoá.
- Liên hệ: [[bao-mat-ha-tang-va-secret]], [[ci-va-build-quy-mo-lon]], [[quan-ly-fleet-va-migrate-code]], [[deprecation-va-technical-debt]].
