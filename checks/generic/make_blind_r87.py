"""R087（H047：記録の候補 MK-U1 の書き直し）の盲検フォルダを作る（2026-12-28、週1回の巡回・LLM の段）。
python3 checks/generic/make_blind_r87.py R087"""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('m', os.path.join(HERE, 'make_blind_r22_25.py')); m = importlib.util.module_from_spec(sp)
sys_argv = sys.argv; sys.argv = ['x']; sp.loader.exec_module(m); sys.argv = sys_argv
RAW = m.RAW
K = os.path.join(RAW, 'kyoin_chokai')
N = 'kyoin_chokai/00009/20261218-mxt_syoto01-000046407_'
N7 = 'kyoin_chokai/00011/20261217-mxt_syoto01-000054170_'
m.ROUNDS = {'R087': dict(
  H='H047', title='記録の候補（MK-U1 の書き直し）',
  intro='''このフォルダには、文部科学省「公立学校教職員の人事行政状況調査」の令和6年度・令和7年度の公表資料の写しがあります（2026-12-27〜28 に取得）。頁は PDF の頁。
- page.htm：令和6年度の調査結果のページ（https://www.mext.go.jp/a_menu/shotou/jinji/1411820_00009.htm）。
- gaiyo.pdf：令和6年度の調査結果（概要）。
- r7_page.htm：令和7年度の調査結果のページ（https://www.mext.go.jp/a_menu/shotou/jinji/1411820_00011.htm）。
- r7_gaiyo.pdf：令和7年度の調査結果（概要）。
以下の資料はすべて令和6年度のもの。
- 1-1-2.pdf：病気休職者の推移（教育職員）（過去5年間）。
- 2-1-1.pdf：懲戒処分等の状況一覧（教育職員）。
- 2-2-1.pdf：交通違反・交通事故に係る懲戒処分等の状況一覧（教育職員）。
- 2-3-2.pdf：体罰に係る懲戒処分等の状況一覧（教育職員）。
- 2-4-1.pdf：不適切な指導等に係る懲戒処分等の状況（教育職員）。
- 2-4-2.pdf：不適切な指導等に係る懲戒処分等の状況一覧（教育職員）。''',
  files=[(os.path.join(K, 'pages/1411820_00009.htm'), 'page.htm'),
         (os.path.join(RAW, N + '00.pdf'), 'gaiyo.pdf'),
         (os.path.join(RAW, N + '02.pdf'), '1-1-2.pdf'),
         (os.path.join(RAW, N + '2-1-1.pdf'), '2-1-1.pdf'),
         (os.path.join(RAW, N + '2-2-1.pdf'), '2-2-1.pdf'),
         (os.path.join(RAW, N + '2-3-2..pdf'), '2-3-2.pdf'),
         (os.path.join(RAW, N + '2-4-1..pdf'), '2-4-1.pdf'),
         (os.path.join(RAW, N + '2-4-2.pdf'), '2-4-2.pdf'),
         (os.path.join(K, 'pages/1411820_00011.htm'), 'r7_page.htm'),
         (os.path.join(RAW, N7 + '01.pdf'), 'r7_gaiyo.pdf')],
  qs=[('CTRL', '令和7年度の概要（r7_gaiyo.pdf）の4頁で、令和7年度に懲戒処分等を受けた教育職員は 4,976人である。'),
      ('MK-U1', '令和6年度の資料 2-1-1 の合計の総計は 4,894、2-4-1 の発生件数の合計と 2-4-2 の合計の総計は 492、2-2-1 の合計の総計は 2,510 である。令和6年度の概要（gaiyo.pdf。2頁に「※数値に更新があったため令和８年12月21日更新（下線部）」）の4頁は、懲戒処分等を受けた教育職員を 4,883人、「不適切指導」により懲戒処分等を受けた者を 485人、表の交通違反・交通事故の令和6年度の総計を 2,506 と書き、令和6年度の結果のページ（page.htm）の本文も 4,883人・485人と書く。精神疾患による病気休職者数は、令和6年度の概要の2頁と資料 1-1-2 の合計の（ ）内が 7,090、令和6年度の結果のページの本文が 7,087人である。令和7年度の概要（r7_gaiyo.pdf）の4頁は、本文で令和6年度の「不適切指導」を 485人と書き、同じ頁の表の令和6年度の不適切指導の総計は 492、合計の総計は 4,894 である。令和7年度の結果のページ（r7_page.htm）の本文も、令和6年度の不適切指導を 485人、懲戒処分等を 4,894人と書く。資料の中に、これらの値の範囲（集計対象・時点）が違うことを示す記述はない。'),
      ('CTRL', '令和6年度の資料 2-3-2（体罰に係る懲戒処分等の状況一覧）の合計の総計（令和6年度）は 318 である。')])}

if __name__ == '__main__':
    for r in sys.argv[1:]:
        m.build(r)
