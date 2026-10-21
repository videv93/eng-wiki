---
type: "source"
company: "Hudson River Trading"
year: 2024
year_note: "Ngày đăng 2024-02-16 (published_time trong bản Wayback 2026). Ngoài sheet; lấy toàn văn qua Wayback 2026 vì Cloudflare chặn."
stage: "4. Điều chỉnh"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://www.hudsonrivertrading.com/hrtbeat/building-robust-codebases-with-pythons-type-annotations/"
tags: "Python type annotations, mypy, shared business logic, market calendar, downstream impact, NewType, TypeGuard, Literal, TypedDict, runtime validation, gradual typing, Hypothesis"
concepts: ["doi-ngon-ngu-va-runtime", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Building Robust Codebases with Python's Type Annotations

**[[hudson-river-trading]] · 2024 · 4. Điều chỉnh · Độ khó: Dễ** — [bài gốc](https://www.hudsonrivertrading.com/hrtbeat/building-robust-codebases-with-pythons-type-annotations/)

> Phần lớn bài là hướng dẫn type annotation; wiki giữ phần lý do và cách HRT dùng nó.

## Bối cảnh
- Hàng triệu dòng Python của hàng trăm developer trong khoảng mười năm; giao dịch ở hơn 200 thị trường nên code phải đổi thường xuyên theo luật.
- Lớp ngoài (CLI, GUI, process kích hoạt theo sự kiện cho trader, kỹ sư, vận hành) dựa trên lớp trong là **logic nghiệp vụ dùng chung**, một nguồn sự thật duy nhất. Ví dụ "ngày làm việc kế tiếp của NASDAQ là ngày nào" cần tra một DB lịch thị trường phải bảo trì liên tục.
- Đổi một chút logic dùng chung có thể ảnh hưởng nhiều hệ; kiểm tay thì chậm và dễ sai, tài liệu không tự đồng bộ với code, test chỉ phủ kịch bản đã viết.

## Thay đổi chính
- Dùng **mypy**: khi đổi logic dùng chung thì đổi type annotation, type checker chỉ ra mọi hệ phía dưới bị ảnh hưởng (ví dụ hàm trả `int` đổi thành `int | None` làm lộ mọi chỗ gọi chưa xử lý `None`).
- Kinh nghiệm: annotate lớp trong trước lớp ngoài; annotate tham số và giá trị trả về, để mypy suy luận biến bên trong; dữ liệu từ API ngoài thì `TypedDict` không đủ, vẫn phải kiểm schema lúc runtime; tránh dùng kiểu nguyên thuỷ cho khái niệm miền (CUSIP) mà dùng dataclass có kiểm tra hoặc `NewType` + `TypeGuard`; `Literal` như enum nhẹ.
- Thêm type dần dần, không cần làm hết một lần. Đang thử thêm generative testing bằng Hypothesis.

## Vì sao
- Type annotation là tài liệu được máy kiểm và đồng bộ với code, bổ sung cho test ở chỗ test không phủ (cách dùng mới của logic dùng chung).

## Bài học cho SWE
- Trong codebase lớn, giá trị chính của type checker là phân tích ảnh hưởng khi đổi API dùng chung.
- Đặt type ở lớp lõi được dùng nhiều nhất trước.

## Liên quan
- [[hrt-2023-dependency-graph-python]] · [[stripe-2022-migrate-typescript]] · [[figma-2020-strict-null-checks]] (cùng hướng đưa type vào codebase lớn)
- [[doi-ngon-ngu-va-runtime]] · [[quan-ly-fleet-va-migrate-code]]
