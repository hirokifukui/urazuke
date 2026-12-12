"""make_docx.py — 照会文（Markdown）を e内容証明の文書（日本郵便の雛形 template01.docx：A4縦・横書き）に入れる（2026-11-30）。
使い方：~/.venvs/urazuke/bin/python publish/naiyo/make_docx.py <照会文.md> <出力.docx>
e内容証明の決まり（日本郵便）：雛形の余白を変えない・最大5枚・10.5pt 以上・JIS 第1・第2水準の文字だけ・図表なし・装飾は太字と斜体だけ。
ここでは Markdown の記号を外して段落にし、見出しだけ太字にする。文字の範囲と枚数の目安（1枚 1,584 字）を確かめ、外れたら止まる。
照会日は差出の日（e内容証明が文書に日付を印字する）なので、末尾の「照会日：（送付時に記入）」を書き換える。"""
import sys, re, os, unicodedata
import docx
from docx.shared import Pt
from docx.oxml.ns import qn
src, out = sys.argv[1], sys.argv[2]
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_template', 'template01.docx')
md = unicodedata.normalize('NFC', open(src, encoding='utf-8').read())
md = md.replace('照会日：（送付時に記入）', '照会日：この文書の差出日（内容証明の日付印の日）')
md = md.replace('%', 'パーセント').replace('％', 'パーセント')   # e内容証明は % ％ を受け付けない（2026-12-12）
paras = []
for line in md.splitlines():
    s = line.rstrip()
    if not s.strip() or s.strip() == '---': paras.append(('', False)); continue
    bold = bool(re.match(r'#{1,6}\s', s))
    s = re.sub(r'^#{1,6}\s+', '', s)
    s = re.sub(r'^-\s+', '・', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'\1', s).replace('`', '')
    paras.append((s, bold))
while paras and not paras[-1][0]: paras.pop()
# 空行の連続は1つに
P = []
for p in paras:
    if not p[0] and P and not P[-1][0]: continue
    P.append(p)
text = '\n'.join(p[0] for p in P)
def ok(c):
    try: c.encode('iso2022_jp'); return True     # ASCII と JIS X 0208（第1・第2水準と記号）だけが通る
    except UnicodeEncodeError: return False
bad = sorted({c for c in text if c != '\n' and not ok(c)})
if bad: sys.exit('JIS 第1・第2水準の外の文字：' + ' '.join(f'{c}(U+{ord(c):04X})' for c in bad))
n = len(text.replace('\n', ''))
pages = n / 1584 + text.count('\n') * 0.02
if pages > 4.5: sys.exit(f'長すぎる：{n} 字（5枚の上限に近い）')
d = docx.Document(T)
body = d.element.body
for p in list(body):
    if p.tag == qn('w:p'): body.remove(p)
for s, b in P:
    para = d.add_paragraph()
    r = para.add_run(s)
    r.font.size = Pt(10.5); r.bold = b
    r.font.name = 'ＭＳ 明朝'; r._element.rPr.rFonts.set(qn('w:eastAsia'), 'ＭＳ 明朝')
# sectPr を最後に戻す（add_paragraph は sectPr の前に入るので通常は不要。念のため確かめる）
assert body[-1].tag == qn('w:sectPr')
import unicodedata as _u
_stem = os.path.splitext(os.path.basename(out))[0]
_w = sum(2 if _u.east_asian_width(c) in "WFA" else 1 for c in _stem)
if _w > 40: sys.exit(f"ファイル名が長い（半角換算 {_w} 字、上限 40）。e内容証明は「使用できない文字列」で弾く。短い名前（例 CDA1A2.docx）にする（2026-12-12）")
d.save(out)
print(f'{out}：{n} 字、段落 {len(P)}、目安 {pages:.1f} 枚')
