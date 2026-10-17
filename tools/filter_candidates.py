"""Lọc sheet "Roadmap đọc" lấy ứng viên chưa ingest/chưa bỏ (theo từ khoá tiêu đề). Chạy: .venv/bin/python tools/filter_candidates.py"""
import json, re, glob, openpyxl
m = json.load(open('tools/mapping.json'))
used = set(m['url_slug'].keys()) | set((m['skipped'] or {}).keys() if isinstance(m['skipped'], dict) else [x if isinstance(x,str) else x[0] for x in m['skipped']])
for f in glob.glob('wiki/sources/*.md'):
    for l in open(f):
        if l.startswith('url:'): used.add(l.split(':',1)[1].strip().strip('"'))
norm = lambda u: u.rstrip('/').replace('http://','https://').replace('www.','')
usedn = {norm(u) for u in used}
wb = openpyxl.load_workbook('engineering_blog_timeline.xlsx', read_only=True)
ws = wb['Roadmap đọc']
rows = list(ws.iter_rows(values_only=True))
hdr = rows[0]; print(hdr)
kw = re.compile(r'reliab|resilien|capacity|autoscal|operator|replica|backup|disaster|quorum|consensus|raft|paxos|failover|availability|durab|consisten|queue|rate limit|throttl|partition|index|storage|postgres|mysql|cassandra|kafka|redis|dynamo|sharding|shard|migrat|monolith|microservice|cache|outage|incident|postmortem|post-mortem|scal|architecture|region|latency|database|deploy|rollout|kubernetes|k8s|service mesh|load balanc|cdn|search|stream|pipeline|ledger|payment|idempot|transaction|lock|cluster', re.I)
bad = re.compile(r'\bAI\b|\bML\b|machine learning|LLM|GPT|model|frontend|react|css|android|ios|mobile|design system|accessib|hiring|career|culture|test', re.I)
out=[]
for r in rows[1:]:
    d = dict(zip(hdr, r))
    link = d.get('Link'); t = d.get('Tiêu đề bài') or ''
    if not link or norm(str(link)) in usedn: continue
    if kw.search(t) and not bad.search(t):
        out.append((d.get('Công ty'), d.get('Năm'), d.get('Giai đoạn đọc'), t, link))
print(len(out))
for o in out: print(' | '.join(str(x) for x in o))
