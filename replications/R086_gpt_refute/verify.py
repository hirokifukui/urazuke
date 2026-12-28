from pathlib import Path
import re, subprocess, unicodedata

def normalize(s):
    return unicodedata.normalize('NFKC', s)

docs = {p.stem: normalize(subprocess.check_output(
    ['pdftotext', '-layout', str(p), '-'], text=True)).rstrip().split('\f')
    for p in Path('.').glob('*.pdf')}
docs['page'] = [normalize(re.sub('<[^>]*>', '', Path('page.htm').read_text(encoding='utf8')))]
for name, pages in sorted(docs.items()):
    for i, page in enumerate(pages, 1):
        print(name, i)
        for line in page.splitlines():
            if re.search(r'更新|訂正|修正|時点|現在|対象|期間|除く|含む|注|※|内数|外数|休職者数は|処分等を受けた|^合計|^発生件数', re.sub(r'\s','',line)):
                print(' '.join(line.split()))

def nums(line):
    return list(map(int, re.findall(r'\d+', line.replace(',', ''))))

def total(name):
    return next(s for s in docs[name][0].splitlines() if re.match(r'^\s*合\s*計\s+\d',s))

g = docs['gaiyo']
rows = [nums(s)[1:] for s in g[3].splitlines() if re.search(r'(?:^|\s)6\s+',s) and len(nums(s))==8 and nums(s)[0]==6]
for name, idx in [('2-1-1',-1), ('2-2-1',0), ('2-3-2',1), ('2-4-2',2)]:
    def main_numbers(s):
        return nums(re.sub(r'\([^)]*\)|<[^>]*>|[\d.]+%', '',s))
    a = main_numbers(total(name))
    b = rows[idx]
    for r in (a,b):
        assert sum(r[:4])==r[4] and sum(r[4:6])==r[6]
    print(name,a,b,'差', [x-y for x,y in zip(a,b)])
    lines = [s for s in docs[name][0].splitlines() if re.match(r'^\s*\d+\s+[一-龥ぁ-ん].*%',s)]
    assert len(lines)==67 and sum(main_numbers(s)[-1] for s in lines)==a[-1]
cases = nums(next(s for s in docs['2-4-1'][0].splitlines() if s.strip().startswith('発生件数')))
print(cases,sum(cases[:-1]))
leave = [int(re.findall(r'\((\d+)\)',s)[-1]) for s in docs['1-1-2'][0].splitlines() if re.match(r'^\s*\d+\s+',s)]
print(len(leave),sum(leave))
for s in (g[1],docs['page'][0]):
    n = int(re.search(r'病気休職者数は、([\d,]+)人',s)[1].replace(',',''))
    print(n,7119-n,sum(leave)-n)
