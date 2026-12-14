"""R083（H045：記録の候補 YB-A1）の盲検フォルダを作る（2026-12-14、週1回の巡回・LLM の段）。
python3 checks/generic/make_blind_r83.py R083"""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('m', os.path.join(HERE, 'make_blind_r22_25.py')); m = importlib.util.module_from_spec(sp)
sys_argv = sys.argv; sys.argv = ['x']; sp.loader.exec_module(m); sys.argv = sys_argv
RAW = m.RAW
m.ROUNDS = {'R083': dict(
  H='H045', title='記録の候補（YB-A1）',
  intro='''このフォルダには、法務省矯正局の公表資料の写しがあります。
- yami.pdf：「少年院在院者に対するいわゆる「闇バイト」に関する特別調査結果について」（法務省矯正局、令和8年4月、10頁）。頁は PDF の頁。''',
  files=[(os.path.join(RAW, 'moj_kyosei_kensho/001460603.pdf'), 'yami.pdf')],
  qs=[('CTRL', '資料（yami.pdf）の「２ 調査結果について（１）回収状況」で、回収数は 1,796 件である。'),
      ('YB-A1', '資料（yami.pdf）の【資料編】単純集計表で、問い「前問で「ある」と答えた人だけ答えてください。頼まれたのはどのような仕事ですか【複数回答】」の n は 1,680 で、各選択肢の割合は人数/1,680（例：指定された場所に荷物を届ける仕事 239人・14.2％＝239/1,680、指定された場所で荷物を受け取る仕事 216人・12.9％＝216/1,680）。前問「過去にSNSやメッセージアプリなどを通じて知らない人に頼まれて仕事をしたことがありますか【複数回答】」（n=1,711）で「ない」は 1,255人。「ある」を選んだ延べ人数は 491（ある（お金はもらっていない）107＋ある（お金をもらった）384）、「ない」以外の人は 456（1,711−1,255）で、1,680 はどちらも超える。'),
      ('CTRL', '資料（yami.pdf）の【資料編】単純集計表で、問い「闇バイトを行ったことを後悔していますか。」（n=536）の「後悔している」は 362人である。')])}

if __name__ == '__main__':
    for r in sys.argv[1:]:
        m.build(r)
