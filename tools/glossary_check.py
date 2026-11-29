# 用語集（glossary.md）と教材のページの食い違いを知らせる（pre-commit から呼ぶ。止めない）。
# 1. 引数で渡したページ（コミットに含めたもの）で、用語の印 <span class="term"> を付けた語のうち、用語集に行の無いもの。
#    固有の名前など、わざと用語集に入れない語も出るので、目で見て判断する。
# 2. 用語集の各行の初出のリンク先の節に、その語（括弧の補足を除く。「・」で並べた語はどれか 1 つ）が出てこないもの。
# 2026-11-29 のふり返りで足した（用語集の漏れと初出の食い違いが、通しのレビューで 4 回続けて指摘されたため）。
import glob, re, sys

def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip().lower()

rows = []
for l in open('glossary.md', encoding='utf-8'):
    c = l.split('|')
    if len(c) < 6 or not l.startswith('| ') or c[1].strip() in ('用語', '---'):
        continue
    name = c[1].strip()
    bases = [norm(re.sub(r'（[^）]*）', '', b)) for b in name.split('・')]
    m = re.search(r'\]\(([^)#]+\.html)#([^)]+)\)', c[4])
    rows.append((name, bases, m.group(1) if m else None, m.group(2) if m else None))
known = {b for _, bs, _, _ in rows for b in bs}

pages = {f: open(f, encoding='utf-8').read() for f in sorted(glob.glob('[0-9]*.html'))}
missing = {}
staged = set(sys.argv[1:])
for f, t in pages.items():
    if f not in staged:
        continue
    for x in re.findall(r'<span class="term">(.*?)</span>', t, re.S):
        k = norm(x)
        if k not in known:
            missing.setdefault(k, f)
out = []
if missing:
    out.append('用語の印があるのに用語集に無い語: ' + '、'.join(f'{k}（{f}）' for k, f in sorted(missing.items())))
bad = []
for name, bases, f, sid in rows:
    if not f or f not in pages:
        continue
    t = pages[f]
    i = t.find(f'id="{sid}"')
    if i < 0:
        bad.append(f'{name}（{f}#{sid} が無い）')
        continue
    j = re.search(r'<h[23] [^>]*id="', t[i + 10:])
    sec = t[i:i + 10 + j.start()] if j else t[i:]
    if not any(b in norm(sec) for b in bases):
        bad.append(f'{name}（{f}#{sid}）')
if bad:
    out.append('用語集の初出の節に、その語が出てこない: ' + '、'.join(bad))
print('\n'.join(out))
