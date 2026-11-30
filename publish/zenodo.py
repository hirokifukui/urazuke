"""Zenodo の DOI（2026-11-19、運営者の指示）。トークンは環境変数 ZENODO_TOKEN か、運営者の鍵のファイルの「Zenodoトークン」の次の行から読み、表示しない。
  python3 publish/zenodo.py check     … 認証を確かめる（読むだけ）
  python3 publish/zenodo.py reserve   … 下書き（非公開）を作り、DOI を予約する。publish/zenodo_state.json に記録
  python3 publish/zenodo.py release <tar.gz>  … 公開の日だけ：下書きにファイルを上げて公開する（GitHub の公開と同じ日に行う）
  python3 publish/zenodo.py newversion <tar.gz> <commit>  … 公開後、毎週：公開リポジトリが変わっていれば新しい版を作って公開する（2026-11-20）。
    その週の状態（取得元のハッシュの一覧を含む）を、第三者が日付を保証する形で残すため。commit が前回と同じなら何もしない。
下書きは公開されない。公開（release）は、GitHub を公開する日まで行わない（運営者の決定）。"""
import json, os, re, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = 'https://zenodo.org/api'
KEYFILE = os.path.expanduser('~/Library/Mobile Documents/com~apple~CloudDocs/APIキー.txt')
STATE = os.path.join(ROOT, 'publish/zenodo_state.json')


def token():
    t = os.environ.get('ZENODO_TOKEN')
    if t: return t.strip()
    L = open(KEYFILE, encoding='utf-8').read().splitlines()
    for i, l in enumerate(L):
        if 'Zenodo' in l:
            for x in L[i:i + 3]:
                m = re.search(r'[A-Za-z0-9]{40,}', x)
                if m: return m.group(0)
    raise SystemExit('Zenodo のトークンが見つからない')


def req(method, path, data=None, raw=None, ctype='application/json', timeout=120):
    url = path if path.startswith('http') else API + path
    body = raw if raw is not None else (json.dumps(data).encode() if data is not None else None)
    r = urllib.request.Request(url, data=body, method=method, headers={'Authorization': 'Bearer ' + token(), 'Content-Type': ctype})
    with urllib.request.urlopen(r, timeout=timeout) as res:
        t = res.read(); return json.loads(t) if t else {}


def upload(bucket, fn, tries=3):
    """ファイルを上げる。2026-11-23 に 10MB の PUT が 120 秒で時間切れになったため（2026-11-25）、待ちを 900 秒にし、3回まで試す。"""
    import time
    for i in range(tries):
        try:
            return req('PUT', bucket + '/' + os.path.basename(fn), raw=open(fn, 'rb').read(), ctype='application/octet-stream', timeout=900)
        except Exception as ex:
            if i == tries - 1: raise
            print(f'アップロード失敗（{i + 1}回目）：{ex}。60秒後にやり直す', file=sys.stderr); time.sleep(60)


def open_draft(latest, concept):
    """新しい版の下書きを開く。前の回で作ったまま残った未公開の下書きがあれば、それを使い直す（2026-11-25）。"""
    for x in req('GET', '/deposit/depositions?size=50&all_versions=true'):
        if not x.get('submitted') and str(x.get('conceptrecid')) == str(concept):
            print('残っていた下書きを使い直す：', x['id'], file=sys.stderr)
            return req('GET', f"/deposit/depositions/{x['id']}")
    d = req('POST', f"/deposit/depositions/{latest}/actions/newversion")
    return req('GET', d['links']['latest_draft'])


def meta():
    z = json.load(open(os.path.join(ROOT, '.zenodo.json')))
    return {'metadata': {**z, 'prereserve_doi': True}}


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        d = req('GET', '/deposit/depositions?size=1'); print('認証できた。既存の deposition の数（1件まで表示）:', len(d))
    elif cmd == 'reserve':
        if os.path.exists(STATE): raise SystemExit('予約済み: ' + open(STATE).read())
        d = req('POST', '/deposit/depositions', meta())
        st = dict(id=d['id'], doi=d['metadata']['prereserve_doi']['doi'], bucket=d['links']['bucket'], state=d['state'], submitted=d['submitted'])
        json.dump(st, open(STATE, 'w'), indent=1); print(st)
    elif cmd == 'newversion':
        import datetime
        st = json.load(open(STATE)); fn, commit = sys.argv[2], sys.argv[3]
        if st.get('last_commit') == commit: print('公開リポジトリは前回の版から変わっていない：何もしない'); sys.exit(0)
        latest = st.get('latest_id', st['id'])
        concept = req('GET', f"/deposit/depositions/{latest}").get('conceptrecid')
        draft = open_draft(latest, concept)
        for f in draft.get('files', []): req('DELETE', f"/deposit/depositions/{draft['id']}/files/{f['id']}")
        upload(draft['links']['bucket'], fn)
        day = datetime.date.today().isoformat()
        z = json.load(open(os.path.join(ROOT, '.zenodo.json'))); z.update(version=day, publication_date=day)
        req('PUT', f"/deposit/depositions/{draft['id']}", {'metadata': z})
        p_ = req('POST', f"/deposit/depositions/{draft['id']}/actions/publish")
        st.update(latest_id=p_['id'], latest_doi=p_.get('doi') or p_['metadata'].get('doi'), last_commit=commit, last_version=day)
        json.dump(st, open(STATE, 'w'), indent=1); print('新しい版を公開した：', st['latest_doi'])
    elif cmd == 'release':
        st = json.load(open(STATE)); fn = sys.argv[2]
        upload(st['bucket'], fn)
        d = req('POST', f"/deposit/depositions/{st['id']}/actions/publish"); st.update(state=d['state'], submitted=d['submitted']); json.dump(st, open(STATE, 'w'), indent=1); print(st)
