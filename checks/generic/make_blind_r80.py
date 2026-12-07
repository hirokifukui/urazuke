"""R080（H044：記録の候補 CD-A1・CD-A2）の盲検フォルダを作る（2026-12-07、週1回の巡回・LLM の段）。
python3 checks/generic/make_blind_r80.py R080"""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('m', os.path.join(HERE, 'make_blind_r22_25.py')); m = importlib.util.module_from_spec(sp)
sys_argv = sys.argv; sys.argv = ['x']; sp.loader.exec_module(m); sys.argv = sys_argv
RAW = m.RAW
m.ROUNDS = {'R080': dict(
  H='H044', title='記録の候補（CD-A1・CD-A2）',
  intro='''このフォルダには、こども家庭庁の公表資料の写しがあります。
- cdr_r06.pdf：「令和6年度 予防のためのこどもの死亡検証体制整備モデル事業 参加自治体による事業実績報告書および事後評価のまとめ」（こども家庭庁・国立成育医療研究センター、2026-11-25 公表、62頁）。頁番号は印刷の頁（PDF の頁とはずれる）。''',
  files=[(os.path.join(RAW, 'cdr_model/20261125_policies_boshihoken_child-death-review_37.pdf'), 'cdr_r06.pdf')],
  qs=[('CTRL', '資料（cdr_r06.pdf）の表6（令和5年における同意取得状況、24頁）で、不同意の件数は 70 件である。'),
      ('CD-A1', '資料（cdr_r06.pdf）の表7（令和6年における同意取得状況、24頁）で、同意の件数は 87、事例の死因に挙げた件数（病死・自然死 64、交通事故 5、転倒・転落 1、溺水 6、窒息 6、中毒 1、自殺 10、その他及び不詳の外因 2、不詳の死 3）の和は 98 で、87 と 11 違う。同じ表の不同意（70）は死因の和 70 と一致し、同意と不同意の和 157 は表の説明件数 157 と一致する。表6（令和5年）の同意 98・不同意 76 は、それぞれ死因の和と一致する。'),
      ('CD-A2', '資料（cdr_r06.pdf）の 2.4.1（21頁）は「令和6年に説明をしなかったとして把握した事例数は126件であり、把握した事例数（10自治体321件）に対する割合は39.3%となる」と書く。321件は令和5年の把握数（20頁の本文・表6）で、令和6年の把握数は 310件（20頁の本文・表7）。126/310 は 40.6％。同じ段落の比べる先の 50.6％（説明が実施できた割合）は令和6年の値（157/310）。'),
      ('CTRL', '資料（cdr_r06.pdf）の表1（モデル自治体のこども（0～17歳）の死亡数）で、令和6年（R6）の東京都の死亡数は 348 人である。')])}

if __name__ == '__main__':
    for r in sys.argv[1:]:
        m.build(r)
