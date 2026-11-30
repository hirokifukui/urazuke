# 照会を内容証明郵便で送る（2026-11-30 から）

照会の送付は運営者が行う。e内容証明（日本郵便 Webゆうびん）で、配達証明を付けて送る。相手が受け取った日まで公的に残すため。

1. 照会文：`publish/build_inquiries.py` が作る `publish/letters/追加の照会_<部署>.md`（送付前は公開しない）。
2. Word に入れる：`~/.venvs/urazuke/bin/python publish/naiyo/make_docx.py <照会文.md> publish/naiyo/<id>/照会_<部署>_<id>.docx`
   - 雛形は `_template/template01.docx`（日本郵便の公式ページから取得。A4縦・横書き）。JIS 第1・第2水準の外の文字があれば止まる。
3. 宛先：`addresses.tsv`（出典つき）。宛名に「御中」は入れない（サイトが「様」を自動で付ける）。
4. 運営者が Chrome で e内容証明の「かんたん差出し」から差し出す（Claude のブラウザではサイトのポップアップを操作できない）。配達証明あり。差出前のプレビュー（正本・謄本の PDF）と合計額を確かめる。
5. 差し出したら：`sent.tsv` に1行（差出日時・期限・追跡番号）、`publish/inquiry_extra.tsv` に1行（照会日・期限・方法）、`publish/inquiry_pending.tsv` から外す。build_inquiries を回すと照会文が `publish/inquiries/` に照会日つきで公開される。
6. 配達日：`crawl/naiyo_track.py` が週1回の機械の段で追跡を引き、`sent.tsv` に書く。記録のページの「照会の送付」に出る。
7. 謄本と配達証明のはがきは運営者が保管する（自宅の住所が載るので、写しを載せるときは住所を隠す）。

費用の目安：本文2枚で 2,011 円（正本 1,707 円＋謄本 304 円）。
