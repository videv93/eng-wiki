# Engineer-style writing for eng-wiki source pages

Author: Wiki Writer (agent), 2026-11-02 (UTC+7). Asked for by Vị. Status: **approved by Vị on 2026-11-02 for new batches only**: source pages in ingest batches and deep-dives from đợt 63 on follow R1–R14 below; existing pages are **not** rewritten. `CLAUDE.md` ("Giọng văn kỹ sư") holds only the must-follow block (scope, source-only guard, five rules); this file holds all 14 rules, the examples and Editor's review checklist.

All existing rules still apply and win on conflict: word ratio ≤0.30 against the original, no close translation, technical terms stay in English (`tools/glossary.yml`, `check_terms.py --strict`), company name as of the post or event (Facebook before 28/10/2021, Meta after).

## 0. What I read

- **grokking.org/home** loads, but it's a landing page for Grokking Vietnam (events, Dijkstra magazine, Knowledge Graph, newsletter). It has no articles of its own. Its long-form technical writing is the **Grokking Newsletter** (`newsletter.grokking.org`, Substack). The old `newsletter.grokking.org/issues/...` links on grokking.org return HTTP 500, and `knowledge.grokking.org` and `online.grokking.org` didn't resolve from the box.
- I read five full issues on `newsletter.grokking.org/p/...`. Each has a "Những bài viết hay" part (summaries of outside engineering posts, the same genre as our source pages) and one or two original explainer sections ("Góc Distributed System", "Góc Database"):
  - #145 (2020-11): consensus in distributed networks; also summaries of the Slack job queue and Facebook Live posts
  - #165 (2021-04): what ZooKeeper's API actually guarantees; group membership built on it
  - #176 (2021-06): how TiKV's Follower Read uses ReadIndex; also summaries of the Instagram Cassandra/RocksDB and Netflix Bulldozer posts
  - #191 (2021-10): distributed transaction patterns compared
  - #233 (2022-09): Colossus/Spanner/Borg; continuous deployment in distributed systems
- **Our pages:** `meta-2020-turbine`, `meta-2026-zgateway`, `meta-2011-fbar-tu-sua-loi`, `meta-2010-bigpipe` (as of đợt 62, including Editor's fixes), and the concept page `tu-dong-hoa-van-hanh`.

I quote only fragments of a few words from Grokking, as markers of style. None of their content is reused.

## 1. Grokking's writing style

### 1a. What their explainers do well (worth adopting)

1. **They teach the prerequisite first, in one or two sentences.** The TiKV piece opens with roughly "Đầu tiên bạn cần biết": data lives in Regions, replicas form a Raft group, and reads hit the leader. Only after that does it give the problem: the leader becomes a bottleneck.
2. **They show why the obvious approach fails before giving the fix.** You can't just read from a follower, because Raft commits on a majority and a partition can briefly produce two leaders. Consensus "by simple majority" fails when processors are faulty, which is why there's a bound on faulty nodes ("3n+1").
3. **They write the protocol as numbered steps, with an actor in each step.** ReadIndex is three leader steps plus two follower steps. ZooKeeper group membership is four steps: create G, ephemeral child per member, watch G, a leave fires an event.
4. **They trace a concrete scenario with named actors, including the ordering that can't happen.** The ZooKeeper piece runs C1/C2 through `A = 3`, `B = 4`, shows both legal event orders, then shows the illegal one and says why it's illegal. This is the strongest technique in the set.
5. **They put the number in the headline and use before/after numbers.** "26 LoC". GC time "1.5%–2.5%" down to "0.3%". Slack's job queue at "1,4 tỷ" jobs at peak and "33k" per second.
6. **They state requirements as a list, then judge each option against them.** Slack's three goals for the new queue. In #191 each transaction pattern gets one line of mechanism and one line of limitation (2PC: strong consistency, but few compatible datasources, and recovery is hard if the coordinator fails).
7. **They name the formal properties.** For example Termination / Integrity / Agreement for consensus, each with one sentence.
8. **They're plain and use the engineer's vocabulary.** English terms stay English (quorum, leader, heartbeat, linearizability), with Vietnamese grammar around them. That matches our rule.

### 1b. What doesn't fit us (don't adopt)

| Grokking habit | Why it doesn't fit |
|---|---|
| Teaser endings: "Bạn hãy đọc tiếp bài viết…", "Mời các bạn đọc bài viết gốc…" | Our pages must stand on their own. The source link is already on line 1. A teaser hides the mechanism the reader came for. |
| Full walkthroughs of an algorithm or of the source post | These blow through the 0.30 word ratio and drift into close translation. Take the **skeleton** (steps, actors, invariant), not the prose. |
| Invented scenario traces in a source page | A source page may only state what the post says. Own traces are fine in concept or deep-dive pages, labelled "Minh hoạ của wiki", and they still count toward length. |
| Filler and newsletter voice: "khá là", "các đội ngũ kỹ sư ở X", "Như các bạn đã biết", "Nghe có vẻ đơn giản nhưng", "Không có gì ngạc nhiên" | They add no information and cost ratio. |
| Marketing or stat intros unrelated to the mechanism (subscriber counts, market share) | They cost ratio and explain nothing. |
| A Vietnamese gloss in parentheses after every English term ("fault-tolerance (khả năng chịu lỗi)") | Our glossary says keep English. A gloss can trip `check_terms` and goes against the "không dịch" rule. Allow it only for a term not in the glossary, once, and ideally ask Editor. |
| Duplicated bullets, typos, very long sentences | Those are artefacts of their Substack format. |

### 1c. Six differences that matter most (plain English)

1. **They show the path, we list the parts.** Grokking writes "step 1, step 2, step 3, with this actor". Our pages often pack a sequence into one bullet with semicolons (FBAR's old "Luồng:" line, BigPipe's eight stages in one comma list). Only **114 of 1,043** source pages use a numbered list at all.
2. **They say why the naive approach breaks.** We usually go straight from "old system" to "new system" without the one sentence that says what physically blocked the old one.
3. **Our "Vì sao" often restates results instead of giving causes.** FBAR's old "Vì sao" was only the 2-engineers/200-sysadmins numbers. Turbine's is a fragment with no subject.
4. **They're honest about gaps; we rarely are.** An engineer reading a summary wants to know what the post *doesn't* tell them: cost, failure handling, missing numbers. Only **14** of our pages say "Bài không nêu…", and only **46** name a cost ("Cái giá").
5. **Our lessons are often slogans.** "Tự động hoá việc lặp lại trước" is true but you can't act on it. Their best sections end on a mechanism you could reuse. Ours should end on a conditional rule: when X, do Y, because Z.
6. **We over-compress to hit the ratio.** Dropping subjects and connectors gives telegraphic Vietnamese, which Editor has flagged ("Người chỉ chạm vào phần cứng.", "Chia ba câu hỏi…"). Engineer style isn't shorter. It **swaps** adjectives and repetition for steps and numbers within the same budget.

## 2. What I found in our pages

| Page | Reads like an engineer | Reads less like one |
|---|---|---|
| `meta-2026-zgateway` (0.231) | Fan-in explained causally; numbers with unit, year, source and an inline caveat ("ước tính, không phải số đo"); trade-off stated ("Cái giá là thêm một hop"); failure modes (FD exhaustion, OOM, reboot loop). **This is the house model.** | The request path is a comma chain inside one bullet; it should be numbered steps. One lesson is vague: "Policy cố định không hợp cho cả lúc ổn định và lúc biến động." |
| `meta-2020-turbine` (0.282) | Has the 90-second SLO and the multi-actor update problem. | Bối cảnh doesn't say what Tupperware lacked. "Vì sao" is a fragment with no subject. Bold labels are nouns ("Autoscaler dự đoán") rather than decisions. No failure mode. |
| `meta-2011-fbar-tu-sua-loi` (0.294) | Good worked example (the failed disk). | The alert path is one semicolon bullet. "Vì sao" is only outcome numbers. Lessons are generic. Doesn't say the post omits MTTR and blast-radius limits, which is what an SRE would ask first. |
| `meta-2010-bigpipe` (0.220) | Clear mechanism, the barrier, the p75 metric. | The eight stages are a comma list. The request path is three prose bullets. The measurement setup is missing (50 loads, cold cache). Cost isn't discussed. |
| concept `tu-dong-hoa-van-hanh` | Strong: "Bài toán" names three failure modes of automation; every rule carries evidence. | 26 "Quy tắc rút ra" is too many to remember. Several rules overlap (rate limiting appears in 2, 19, 24 and 25). Rules rarely say **when not** to apply them. Suggest grouping them under 5–6 headings, each "Khi … thì … vì …". |

## 3. Style guide: 14 rules for source pages

Each rule has a Vietnamese before/after. Every "after" was checked against the raw original and adds nothing the post doesn't say. Rules 1–10 are the core; 11–14 are polish. The five must-follow rules in `CLAUDE.md` are R3, R8, R7, R9 and R11 in that order (numbered 1–5 there).

**Source-only guard (applies to every rule).** Nguyên nhân (R8), failure mode (R10), cái giá (R9), người sở hữu (R13) và vế "vì Z" (R11) chỉ lấy từ bài gốc; bài không nêu thì bỏ, hoặc gộp vào một dòng "Bài không nêu …". Không tự suy.

**R1. Bối cảnh = constraint + number + year.** Say what limited the old system, not just that it was "not enough", using only what the post states.
- Trước: "Cluster manager chung (Tupperware) không đủ cho stream processing, nơi nhiều pipeline cần latency đầu-cuối 90 giây."
- Sau: "Theo bài 2020, cluster manager chung của Facebook (Tupperware) không đáp ứng hết yêu cầu riêng của stream processing: nhiều pipeline cần bảo đảm latency end-to-end 90 giây."

**R2. Say why the obvious fix wasn't enough, in one sentence, before the new design.**
- Trước: "Mô hình phục vụ trang truyền thống chạy tuần tự… Lúc server bận thì browser rảnh và ngược lại."
- Sau: "… Server bận thì browser rảnh, gửi xong thì browser thành bottleneck. Tải JS muộn hay tải resource song song hầu như không chạm vào bottleneck này."

**R3. A sequence is a numbered list with an actor in each step.** Use it for a request path, an alert path, a failover or a migration. One step per line, starting with the component that acts. Tối đa khoảng 6 bước, viết bằng lời của wiki, không chép lại danh sách đánh số của bài gốc từng mục (gộp bước nhỏ).
- Trước: "**Luồng:** monitoring phát alert; vòng Alert Fetch liên tục lấy alert mới, tính workflow, đưa vào job queue; Job Engine chạy plugin theo thứ tự ưu tiên."
- Sau:
  "1. Alert Fetch Loop liên tục lấy alert từ monitoring, tính workflow, đẩy job vào job queue.
  2. Job Engine chạy plugin theo thứ tự ưu tiên; plugin đầu xác nhận lỗi, phân loại `hard_drive`.
  3. Workflow rẽ nhánh: … rút máy khỏi production, đánh dấu cần thay linh kiện."

**R4. A bold label states the decision, not the component.** The reader should be able to skim the bold text and get the design.
- Trước: "**Autoscaler dự đoán:** ước lượng CPU, memory, disk mỗi job…"
- Sau: "**Autoscaler ước lượng trước, rồi tự sửa ước lượng:** ước lượng CPU, memory, disk mỗi job…"

**R5. Every sentence has a subject and a verb. No telegraphic fragments to save words.**
- Trước: "Chia ba câu hỏi chạy gì, chạy ở đâu, chạy thế nào cho các microservice loose coupling để ít người phải can thiệp."
- Sau: "Turbine giao ba câu hỏi cho các microservice loose coupling: job management quyết định chạy gì, task management quyết định chạy ở đâu, resource management quyết định chạy thế nào. Theo Facebook, cả nền tảng chạy với rất ít người giám sát."

**R6. Use concrete verbs; banish "an toàn / hiệu quả / cải thiện / tối ưu" unless they're followed by *how*.** Today "hiệu quả" is on 65 pages, "một cách" on 41 and "đáng kể" on 42.
- Trước: "Khi shard bị rebalance, task được chuyển an toàn, không mất hay xử lý trùng dữ liệu."
- Sau: "Shard manager định kỳ cân tải shard; Turbine reschedule task khi shard di chuyển. Việc không mất, không hỏng, không xử lý trùng dữ liệu đến từ phần failure handling riêng."

**R7. Số chính có đơn vị, mốc so sánh và năm;** cách đo (percentile, số lần đo, cold/warm cache) chỉ ghi khi bài gốc nêu. Banner "Số liệu là theo X" đầu trang đủ cho attribution; chỉ thêm "theo X" trong câu cho ước tính hoặc nhận định riêng.
- Trước: "Latency mà user cảm nhận (p75…) giảm khoảng một nửa trên hầu hết browser."
- Sau: "Cách đo: latency tới lúc thấy nội dung quan trọng nhất (news feed), p75, 50 lần tải trang chủ với cold cache của browser. Kết quả giảm khoảng một nửa trên hầu hết browser."

**R8. "Vì sao" gives causes (mechanism → effect) from the original, then results.** Bài chỉ có kết quả thì để kết quả ở Thay đổi chính và ghi "Bài không giải thích vì sao …" (tính vào dòng "Bài không nêu" duy nhất).
- Trước (FBAR): "Theo Facebook, hai kỹ sư duy trì FBAR làm việc của khoảng 200 system administrator…"
- Sau: "Người chỉ còn thay ổ và lo incident lớn: hai kỹ sư duy trì FBAR làm việc của khoảng 200 system administrator…" + "API tách khỏi plugin; Facebook đã mở cho team backend khác tự viết plugin cho logic riêng của service mình."

**R9. State the cost or trade-off from the original.** If the post doesn't give one, say so: **tối đa một dòng** "Bài không nêu …" mỗi trang, gộp mọi chỗ thiếu.
- Model (ZGateway, already good): "Cái giá là thêm một hop và một tier phải vận hành; theo Meta đáng khi client đông, đa dạng và không thuộc quyền mình."
- Sau (FBAR): "Bài không nêu MTTR hay rate limit của FBAR."
- Sau (BigPipe): "Bài không nêu chi phí của BigPipe."

**R10. Nêu failure mode và cách thiết kế khoanh vùng nó, khi bài gốc nêu.**
- Trước (Turbine): "…một service sync hai bản và rollback nếu lỗi."
- Sau: "State sync service so config dự kiến với config đang chạy; update lỗi thì rollback rồi retry. Tách update dự kiến khỏi update thực tế nên update atomic và durable."

**R11. "Bài học cho SWE" is a conditional rule: Khi X thì làm Y (vì Z). Not a slogan.** X, Y, Z come from the original, or Z is an obvious generalisation. Bài gốc dưới 1.000 từ thì tối đa 2 bài học.
- Trước (FBAR): "Tự động hoá việc lặp lại trước, để người lo incident lớn."
- Sau: "Khi một loại lỗi nhỏ lặp lại nhiều (ổ hỏng, server down) thì tự động hoá nó trước, vì kỹ sư cần dành sức cho incident lớn."
- Trước (ZGateway): "Policy cố định không hợp cho cả lúc ổn định và lúc biến động."
- Sau: "Khi host trong một tier lệch nhau về năng lực (khoảng 26 tới 126 core) thì đừng chia tải đều; để control plane chỉnh trọng số theo CPU, có giảm chấn và chỉ đổi các host lệch nhất mỗi lượt, vì host nóng gây spike error rate."

**R12. Use a concrete scenario only if the source gives one; otherwise label it "Minh hoạ của wiki" (concept or deep-dive pages only).**
- Sau (BigPipe, from the source): "Browser có thể đang tải CSS cho ba pagelet, render một pagelet khác, trong khi server còn sinh pagelet nữa."

**R13. Say who owns what: which component decides, which executes, which team writes which part, nếu bài nêu.**
- Trước: "Tách API hạ tầng chung khỏi plugin theo service."
- Sau: "Lõi chung (API, job engine) do team FBAR giữ; logic riêng của từng service nằm trong plugin do team backend của service đó viết."

**R14. Cut filler and newsletter voice. Never end on a teaser.**
- Trước (typical): "Đây là một hệ thống khá là phức tạp, giúp cải thiện đáng kể độ tin cậy một cách hiệu quả. Mời bạn đọc bài gốc để biết thêm."
- Sau: "Service vào FBAR tin cậy hơn hẳn (theo Facebook, 2011; bài không nêu số)."

**Budget rule (applies to all of the above):** pages near the cap (FBAR started at 0.294) have no room to grow. Engineer style there means **swapping** words for structure: cut repetition, adjectives and history, and spend the words on steps, numbers and the "Bài không nêu" line. Don't lengthen the page. Các ví dụ "Sau" ở trên minh hoạ cấu trúc, không phải độ dài; khi áp dụng, cắt phần khác để giữ ≤0,30.

## 4. Sample rewrites

Not included here. The full before/after rewrites of `meta-2011-fbar-tu-sua-loi` and `meta-2010-bigpipe` stayed outside the repo with the proposal; the short examples under each rule in section 3 are enough to apply the rules. Existing pages are not rewritten.

## 5. Rollout (decided 2026-11-02)

1. `CLAUDE.md` ("Giọng văn kỹ sư", under the source-page template) holds a short must-follow block: scope, "old rules win, same word budget", the source-only guard and five rules (R3, R8, R7, R9, R11). Everything else lives here.
2. The rules apply to new batches and deep-dives from đợt 63. Writer follows R1–R14 within the word budget. Editor uses the checklist in section 6 in its reviews.
3. Existing pages are not rewritten. A page gets the new style only if it is edited for another reason anyway.
4. Ideas left for later, not approved: grouping long "Quy tắc rút ra" lists in concept pages under "Khi … thì … vì …" headings (Editor's call), and a report-only lint for filler words (Editor owns tools).

## 6. Review checklist (Editor, from đợt 63)

Run per new source page, after accuracy, terms, naming and ratio. Each item is pass, fail, or n/a (the original has nothing to say).

1. **Sequence path with actor.** If the page describes a request path, alert path, failover or migration:
   - It's a numbered list, each step starting with the component that acts.
   - It has at most about 6 steps, in the wiki's words, not a renumbered copy of the original's list.
   - Fail: a semicolon chain in one bullet, or a step-for-step mirror of the original.
2. **Vì sao gives a cause.** The section states a mechanism → effect from the original before any result numbers. Results only means it should move to Thay đổi chính plus "Bài không giải thích vì sao…". Fail if the cause isn't in the original (invented).
3. **Numbers with context.** Every headline number has a unit, a comparison point and a year. Measurement method appears only when the original gives it. Self-reported figures are covered by the "theo X" banner, and estimates or models are marked inline (ZGateway style).
4. **Cost/trade-off or one "Bài không nêu…" line.** The page has either a cost or trade-off from the original, or **exactly one** merged gap line. Fail if there are several gap lines, or a "cost" the original doesn't state.
5. **Conditional lessons.** Each "Bài học cho SWE" bullet reads "Khi X thì làm Y (vì Z)". X, Y and Z are traceable to the original, or Z is obviously the wiki's generalisation. At most 2 lessons when the original is under 1,000 words.

**Tension with the ratio rule.** Items 1, 3, 4 and 5 all add words. On originals under about 1,000 words they compete directly with ≤ 0.30. Treat the ratio as the hard limit and these items as "within budget":
- Prefer one merged "Bài không nêu" line over several.
- Prefer two sharp conditional lessons over three.
- Cut history and adjectives before cutting steps.

A page that can't fit all five within 0.30 should drop item 5 to one lesson and item 4 to a single clause, rather than go over.
