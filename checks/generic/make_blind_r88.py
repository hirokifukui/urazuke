"""R088（H048：GY-Q1 の書き直し）の盲検フォルダを作る（2026-12-28、週1回の巡回・LLM の段）。
python3 checks/generic/make_blind_r88.py R088"""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('m', os.path.join(HERE, 'make_blind_r22_25.py')); m = importlib.util.module_from_spec(sp)
sys_argv = sys.argv; sys.argv = ['x']; sp.loader.exec_module(m); sys.argv = sys_argv
RAW = m.RAW
G = os.path.join(RAW, 'gyakutai')
m.ROUNDS = {'R088': dict(
  H='H048', title='GY-Q1 の書き直し',
  intro='''このフォルダには、児童相談所における児童虐待相談の対応件数（福祉行政報告例）の公表資料の写しがあります。頁は PDF の頁。
- sokuhou.pdf：令和4年度の速報値の資料（こども家庭庁）。
- kekka_gaiyo.pdf：令和4年度福祉行政報告例（児童福祉関係の一部）の結果の概要（厚生労働省）。
- houkoku.pdf：同じ公表の報告の概要（厚生労働省）。
- houdou.pdf：同じ公表の報道発表資料（厚生労働省、令和6年9月24日）。
- teisei.pdf：「令和３年度以前の福祉行政報告例（児童福祉関係の一部）の訂正について」（厚生労働省、令和8年12月25日）。''',
  files=[(os.path.join(G, 'sokuhou/R4_sokuhou_cfa_20230401_19.pdf'), 'sokuhou.pdf'),
         (os.path.join(G, 'kakutei_gaiyo/gyousei222_kekka_gaiyo.pdf'), 'kekka_gaiyo.pdf'),
         (os.path.join(G, 'kakutei_gaiyo/gyousei222_houkoku.pdf'), 'houkoku.pdf'),
         (os.path.join(G, 'kakutei_gaiyo/gyousei222_houdou.pdf'), 'houdou.pdf'),
         (os.path.join(G, 'teisei/R3izen_teisei_000040551384.pdf'), 'teisei.pdf')],
  qs=[('CTRL', '報道発表資料（houdou.pdf）の結果のポイントで、児童相談所における児童虐待相談を含む「養護相談」の対応件数は 29万2,191件である。'),
      ('GY-Q1', '令和4年度の児童虐待相談対応件数は、速報値の資料（sokuhou.pdf）の2頁で 219,170件、確定値の結果の概要（kekka_gaiyo.pdf）の1頁で 214,843件である。確定値の公表時の報道発表資料（houdou.pdf、令和6年9月24日）の別紙は、一部の地方自治体が記入要領において求める数値とは異なる数値を計上した報告表を報告していたこと、その例として児童虐待相談対応件数に、判定会議等により児童虐待相談に該当しない事案（非該当事案）まで含めた数字が計上されていたこと（注１）、誤りのあった地方自治体における報告表の訂正作業が終了したため公表したことを書く。結果の概要（kekka_gaiyo.pdf）と報告の概要（houkoku.pdf）には、令和4年度の訂正の経緯の記載はなく、報告の概要の利用上の注意(3)は、令和3年度以前について一部の地方自治体が記入要領どおりに報告できていなかったことを書く。令和3年度以前の訂正のお知らせ（teisei.pdf、令和8年12月25日）の別紙1の令和3年度の報告表第49は、富山県が「○」、埼玉県・東京都・京都府・名古屋市が「×」（訂正なし（誤りはあるが、当時の資料が廃棄済み又は保存資料の内容では訂正不能））である。'),
      ('CTRL', '訂正のお知らせ（teisei.pdf）の別紙2で、児童虐待相談の対応件数の令和3年度の総数は、【正】が 207,600 である。')])}

if __name__ == '__main__':
    for r in sys.argv[1:]:
        m.build(r)
