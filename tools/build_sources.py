"""Sinh raw/, wiki/sources/, wiki/companies/ từ sheet 'Bài chọn lọc'.
Chạy: python3 tools/build_sources.py selected.json
"""
import json, sys, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
if "--force" not in sys.argv and any((ROOT / "wiki/sources").glob("*.md")):
    sys.exit("Chỉ dùng để khởi tạo lần đầu: sẽ GHI ĐÈ raw/ (đã có toàn văn) và wiki/ (đã viết lại). "
             "Thêm --force nếu thật sự muốn.")
args = [a for a in sys.argv[1:] if a != "--force"]
data = json.load(open(args[0] if args else ROOT / "selected.json"))

SLUG = {
 1: "instagram-2011-sharding-ids", 2: "instagram-2011-what-powers-instagram",
 3: "instagram-2015-multi-datacenter", 4: "instagram-2017-tat-python-gc",
 5: "whatsapp-2012-2-trieu-ket-noi", 6: "twitter-2010-snowflake",
 7: "twitter-2013-tweets-per-second", 8: "stackoverflow-2016-architecture",
 9: "discord-2017-billions-messages", 10: "discord-2017-elixir-5m-users",
 11: "discord-2020-go-sang-rust", 12: "discord-2023-trillions-messages",
 13: "uber-2015-soa", 14: "uber-2016-postgres-sang-mysql", 15: "uber-2020-doma",
 16: "shopify-2019-modular-monolith", 17: "shopify-2020-monolith-state",
 18: "github-2021-partitioning-mysql", 19: "slack-2016-php", 20: "slack-2020-vitess",
 21: "figma-2023-db-growing-pains", 22: "figma-2024-horizontal-sharding",
 23: "dropbox-2016-magic-pocket", 24: "segment-2018-goodbye-microservices",
 25: "netflix-2016-cloud-migration", 26: "grab-2017-aws", 27: "grab-2016-rails-sang-go",
 28: "grab-2018-grab-kit", 29: "grab-2022-orders-oltp-olap",
}
C = {
 "sh": "sharding-va-tach-database", "id": "sinh-id-phan-tan", "ms": "monolith-va-microservices",
 "sd": "scale-doc-truoc", "lang": "doi-ngon-ngu-va-runtime", "mig": "migration-khong-downtime",
 "db": "chon-database-theo-workload", "rel": "do-tin-cay-va-multi-region", "rt": "realtime-va-fan-out",
}
CONCEPTS = {
 1: ["sh", "id"], 2: ["ms", "sd"], 3: ["rel"], 4: ["lang", "sd"], 5: ["sd", "lang", "rt"],
 6: ["id"], 7: ["ms", "rel", "rt"], 8: ["ms", "sd"], 9: ["db", "sh"], 10: ["rt", "lang"],
 11: ["lang"], 12: ["db", "mig"], 13: ["ms"], 14: ["db"], 15: ["ms"], 16: ["ms"], 17: ["ms"],
 18: ["sh", "mig"], 19: ["lang"], 20: ["sh", "mig"], 21: ["sh", "sd", "mig"], 22: ["sh"],
 23: ["db"], 24: ["ms"], 25: ["rel", "ms", "mig"], 26: ["ms"], 27: ["lang", "mig"],
 28: ["ms"], 29: ["db"],
}
CO_SLUG = {"Stack Overflow": "stack-overflow"}
def co_slug(c): return CO_SLUG.get(c, c.lower().replace(" ", "-"))

# Mạch tiến hoá cho từng công ty (LLM viết khi ingest)
NARRATIVE = {
 "Instagram": "Bắt đầu bằng stack \"nhàm chán\" (Django + Postgres + Redis + Memcached trên AWS) để 3 kỹ sư vận hành được 14 triệu user [[instagram-2011-what-powers-instagram]]. Cùng năm, lượng ghi buộc họ chia shard logic trên Postgres và tự sinh ID 64-bit [[instagram-2011-sharding-ids]]. Sau khi về hạ tầng Facebook, sự cố bão 2012 đẩy họ lên 3 data center [[instagram-2015-multi-datacenter]]. Ở quy mô hàng trăm triệu user họ vẫn giữ Python, chọn tối ưu runtime (tắt GC) thay vì viết lại [[instagram-2017-tat-python-gc]].",
 "Discord": "Câu chuyện lưu trữ tin nhắn là ví dụ hiếm có về cùng một bài toán qua 6 năm: MongoDB (cố ý chọn để ra sản phẩm nhanh) → Cassandra 12 node với partition key kênh + bucket thời gian [[discord-2017-billions-messages]] → ScyllaDB 72 node thay 177 node Cassandra, thêm data service Rust gộp request [[discord-2023-trillions-messages]]. Song song là mạch về runtime: Elixir/BEAM cho fan-out realtime [[discord-2017-elixir-5m-users]] và viết lại đúng một service từ Go sang Rust vì GC spike [[discord-2020-go-sang-rust]].",
 "Uber": "Từ hai monolith (2012–2013) sang SOA vì lý do tổ chức nhiều hơn traffic [[uber-2015-soa]]; đổi tầng lưu trữ từ Postgres sang MySQL làm nền cho Schemaless [[uber-2016-postgres-sang-mysql]]; rồi khi có hàng nghìn microservice thì gom lại theo domain (DOMA) [[uber-2020-doma]]. Đây là vòng đủ: monolith → microservices → tổ chức lại microservices.",
 "Shopify": "Không tách microservices mà chọn modular monolith: một codebase Rails nhưng ranh giới component bắt buộc [[shopify-2019-modular-monolith]]. Bài nhìn lại sau 18 tháng cho thấy ý tưởng giữ nguyên nhưng cách thực thi (Packwerk, Architecture Guild) phải đổi nhiều [[shopify-2020-monolith-state]].",
 "Twitter": "Khi rời một MySQL duy nhất, việc đầu tiên vỡ là sinh ID, dẫn tới Snowflake [[twitter-2010-snowflake]]. Sau các lần sập ở World Cup 2010, họ tách monolith Ruby sang các service JVM và đến 2013 chịu được đỉnh gấp ~25 lần bình thường [[twitter-2013-tweets-per-second]].",
 "Slack": "Giữ PHP và cải tiến dần sang Hack/HHVM thay vì viết lại [[slack-2016-php]]. Tầng dữ liệu đi từ MySQL shard theo workspace sang Vitess khi khóa shard đó vỡ vì khách doanh nghiệp lớn và Slack Connect [[slack-2020-vitess]].",
 "Figma": "Ví dụ kinh điển của lộ trình Postgres: một máy lớn nhất AWS → read replica → tách dọc theo nhóm bảng [[figma-2023-db-growing-pains]] → shard ngang khi một bảng đơn đã quá lớn, logic trước vật lý sau, qua DBProxy tự viết [[figma-2024-horizontal-sharding]].",
 "Grab": "Dùng AWS từ đầu (MyTeksi 2012). Chuyển từ Rails/Node sang Go từng endpoint bằng shadow traffic [[grab-2016-rails-sang-go]], đi tới microservices trên AWS [[grab-2017-aws]]. Khi số service nhiều thì cần framework chung Grab-Kit [[grab-2018-grab-kit]]. Đến 2022 thiết kế tầng đơn hàng tách OLTP/OLAP qua Kafka [[grab-2022-orders-oltp-olap]].",
}

def fm(d):
    return "---\n" + "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in d.items()) + "\n---\n"

(ROOT / "raw").mkdir(exist_ok=True)
(ROOT / "wiki/sources").mkdir(parents=True, exist_ok=True)
(ROOT / "wiki/companies").mkdir(parents=True, exist_ok=True)

by_co = collections.defaultdict(list)
for d in data:
    n, s = d["STT"], SLUG[d["STT"]]
    co, yr = d["Công ty"], int(d["Năm"])
    cons = [C[k] for k in CONCEPTS[n]]
    by_co[co].append((yr, d, s))
    # raw: chưa có toàn văn → lưu metadata + tóm tắt từ sheet
    (ROOT / f"raw/{s}.md").write_text(
        fm({"title": d["Tiêu đề bài"], "company": co, "year": yr, "url": d["Link"], "fulltext": False})
        + f"# {d['Tiêu đề bài']}\n\n> Chưa có toàn văn. Chạy `tools/crawl.py` để tải về.\n\n"
        f"Tóm tắt từ sheet 'Bài chọn lọc':\n\n- Bối cảnh: {d['Bối cảnh / quy mô lúc đó']}\n"
        f"- Thay đổi: {d['Thay đổi chính']}\n- Vì sao: {d['Vì sao thay đổi']}\n- Bài học: {d['Bài học cho SWE']}\n")
    (ROOT / f"wiki/sources/{s}.md").write_text(
        fm({"type": "source", "company": co, "year": yr, "stage": d["Giai đoạn"],
            "difficulty": d["Độ khó"], "url": d["Link"], "tags": d["Chủ đề"], "concepts": cons, "fulltext": False})
        + f"# {d['Tiêu đề bài']}\n\n**[[{co_slug(co)}]] · {yr} · {d['Giai đoạn']} · Độ khó: {d['Độ khó']}** — [bài gốc]({d['Link']})\n\n"
        f"## Bối cảnh\n{d['Bối cảnh / quy mô lúc đó']}\n\n## Thay đổi chính\n{d['Thay đổi chính']}\n\n"
        f"## Vì sao\n{d['Vì sao thay đổi']}\n\n## Bài học cho SWE\n{d['Bài học cho SWE']}\n\n"
        f"## Liên quan\n" + "\n".join(f"- [[{c}]]" for c in cons) + "\n")

for co, items in by_co.items():
    items.sort(key=lambda x: x[0])
    cons = sorted({C[k] for _, d, _ in items for k in CONCEPTS[d["STT"]]})
    rows = "\n".join(f"| {y} | {d['Giai đoạn']} | {d['Thay đổi chính']} | [[{s}]] |" for y, d, s in items)
    narr = NARRATIVE.get(co) or (f"Hiện mới có 1 nguồn: {items[0][1]['Thay đổi chính']} [[{items[0][2]}]]. "
                                 "Cần ingest thêm bài để thấy mạch tiến hoá.")
    (ROOT / f"wiki/companies/{co_slug(co)}.md").write_text(
        fm({"type": "company", "name": co, "years": f"{items[0][0]}–{items[-1][0]}", "sources": len(items)})
        + f"# {co}\n\n## Mạch tiến hoá\n{narr}\n\n## Timeline\n| Năm | Giai đoạn | Thay đổi | Nguồn |\n|---|---|---|---|\n{rows}\n\n"
        f"## Concept liên quan\n" + "\n".join(f"- [[{c}]]" for c in cons) + "\n")

json.dump({"slug": SLUG, "concepts": {SLUG[k]: [C[x] for x in v] for k, v in CONCEPTS.items()}},
          open(ROOT / "tools/mapping.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(data), "sources,", len(by_co), "companies")
