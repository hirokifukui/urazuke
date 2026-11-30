"""R079（H043：記録の候補 SK-C2 の書き直し）の盲検フォルダを作る（2026-11-30、週1回の巡回・LLM の段）。
python3 checks/generic/make_blind_r79.py R079
図表100 は画像のため、その頁（PDF の151頁、印刷の147頁）を 150dpi の PNG にした写しも入れる。"""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('m', os.path.join(HERE, 'make_blind_r22_25.py')); m = importlib.util.module_from_spec(sp)
sys_argv = sys.argv; sys.argv = ['x']; sp.loader.exec_module(m); sys.argv = sys_argv
RAW = m.RAW
PG = os.path.join(m.ROOT, 'data/derived/r077_pages')
m.ROUNDS = {'R079': dict(
  H='H043', title='記録の候補（SK-C2）',
  intro='''このフォルダには、法務省の公表資料の写しがあります。
- shuro_2023.pdf：「受刑者の就労意欲喚起及び出所後の就労継続に係る課題分析を通じた問題性別就労指導プログラム及び就労問題アセスメントツール開発のための調査研究業務 報告書」（令和4年度 法務省委託事業、令和5年3月、282頁。法務省のファイル番号 001396881）。頁番号は印刷の頁（PDF の頁とはずれる）。
- shuro_pages/pg-151.png：同じ PDF の151頁（印刷の147頁、図表100）を 150dpi の画像にしたもの（図表100 は PDF の中で画像）。''',
  files=[(os.path.join(RAW, 'moj_kyosei_kensho/001396881.pdf'), 'shuro_2023.pdf'), (PG, 'shuro_pages')],
  qs=[('SK-C2', '報告書（shuro_2023.pdf）の第II章（6頁）は「SCRP データの分析の結果、就労支援を受けている人は就労しやすいことが明らかになった」と書く。根拠の第V章 3.(2)（144〜147頁）は、保護観察終了時に職に就いているかを被説明変数とするロジスティック回帰で、対象は令和元・2年の出所者のうち欠損を除き、出所から保護観察終了まで13か月以下で期間満了の者に限った 16,499人。「就労支援あり」のオッズ比は全体 1.25（図表100、147頁）。図表100 の説明変数は、就労支援の有無と受刑中に基本的に変化しない属性で、表注の統制変数は出所年月と所属刑務所。第I章（1頁）は就労支援の対象を「受けることを希望し、その支援の対象となる者」と書くが、その希望・就労意欲を表す変数は図表100 にない。第V章 4.(2)（152頁）は「本分析では相関分析にとどまっており、因果関係を論じることは難しい」と書く。'),
      ('CTRL', '報告書（shuro_2023.pdf）の図表100（保護観察終了時有職に関するロジスティック回帰モデルの推定結果、147頁）の「女性」の列で、「就労支援あり」のオッズ比は 1.25 である。'),
      ('CTRL', '報告書（shuro_2023.pdf）の第V章 3.(2)「就労している人はどんな人か」（144頁）は、出所後から保護観察終了までの期間が 12 か月以下の出所者に分析の対象を限定する。')])}

if __name__ == '__main__':
    for r in sys.argv[1:]:
        m.build(r)
