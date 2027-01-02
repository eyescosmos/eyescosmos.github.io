# 実走ログ（写真家追加/修正・その他ページ修正の計測）

**写真家の追加・修正、およびその他のページ修正があったときは常に実測してここに記録する**
（Daisuke 指示・2026-06-26 に importer 実走から対象拡張）。importer 新エンジン
（scaffold-inject）経由の写真家追加/刷新に限らず、ページ修正全般が対象。目的は
**「測ってから作る」**＝carry-forward apply / EN 全フィールドマージ / M6 v3（サーフェス
自動書込）/ ph-*→旧クラス変換器への投資要否を、勘ではなく横断比較できる実数で判断するため。

写真家以外のページ修正は軽量行でよい（種別=other・wall-time・手作業点・touched files。
本文字数/出典などフィデリティ列は N/A 可）。

記録の分担：
- **Claude が埋める（客観）**：type・bug・手作業点（数と内容）・サーフェス変更数・
  フィデリティ差分（更新時 `--update-existing --dry-run` の出力）・発火した engine 改良。
- **Daisuke が埋める（体感）**：wall-time（所要分）。Claude は壁時計を正確に測れないため。

判断の閾値（合意）：
- carry-forward `--apply` 解禁 ← update 案件で dry-run の「保持/追加/要確認」分類が **1〜2件**信頼できると確認。
- M6 v3 解禁 ← new 案件で**サーフェス手貼りが数件まわして繰り返しボトルネック**だと測れる（詳細は importer-scaffold-inject-spec.md §… / memory）。

## サマリ（at-a-glance）

| 日付 | slug | 種別 | wall-time | bug | 手作業点 | サーフェス | 本文字数 | unique出典 |
|---|---|---|---|---|---|---|---|---|
| 2026-10-29 | (experiment)AI開示ブロックを全ページから外す（試験A・コロフォンは維持） | other+guard | （Daisuke 記入） | 0 | 2（`_validate_en_render` がブロック必須だったので ENABLED 連動に／toyoko-tokiwa EN・index-v51 はフッターに nosnippet が無くブロックが唯一だった＝preflight HARD → フッターを標準形へ） | 公開HTML 1,045面（ブロック削除のみ・バイト照合済）＋スクリプト4 | N/A | N/A |
| 2026-10-24 | frank-gohlke / peter-hujar / raghubir-singh（idx 434–436・1022素材） | new×3 | （Daisuke 記入） | 0 | 6（spec 3・一時素材thesis整形・本文内部リンクJA/EN各11・既存2名JA/EN逆リンク・EN年代カード3・運動JA/EN各4面） | 新規リーフ6＋従属面・既存リーフ4 | 本文4節・JA/EN とも素材と完全一致 | JA/EN 25 / 24 / 20 |
| 2026-10-11 | shigeo-gocho（idx 433・1009素材） | new | （Daisuke 記入） | 0 | 5（新タグ英訳辞書1・本文内部リンクJA/EN各8・既存2名JA/EN逆リンク・EN年代カード・私写真JA/ENカード） | 新規リーフ2＋従属面・既存リーフ4 | 本文4節・JA/EN とも素材と完全一致 | JA 37 / EN 37 |
| 2026-10-07 | christian-boltanski / claudia-andujar / graciela-iturbide / hans-peter-feldmann / henry-wessel / j-d-okhai-ojeikere（idx 427–432・0929素材）＋ナイジェリア国ページ新設 | new×6+other | 26分 | 0 | run-log 本節参照（本文内部リンク9件・既存2名§REL・EN年代/運動カード手挿入） | 公開HTML 14枚新規＋従属面 | 本文4節・JA/EN とも素材と完全一致 | — |
| 2026-09-17 | (engine+content)EN写真家ページの JSON-LD を正典形へ統一（`@graph` 欠落125枚） | other+engine | （Daisuke記入） | 1（renderer が flat 3本を返していた退行。`check_new_photographer` の `en_graph_absent` として125枚に蓄積・HARD にならず素通り） | 2（backfill が旧 Person の birthDate 33件・deathDate 24件を取りこぼす＝preflight の HARD が捕捉／`@context` は `@graph` 継承なのでガード側を精密化） | EN写真家 125枚・engine 2・preflight 1・新規スクリプト1 | N/A | N/A |
| 2026-09-19 | bernard-plossu / emmet-gowin / katharina-sieverding / mary-ellen-mark / michael-schmidt / raghu-rai（idx 421–426・0919素材）＋インド国ページ新設 | new×6+other | 34分 | 0 | 4（素材EN `mary-ellen-mark` の thesis に出典番号＝複製上で除去／`インド` が国辞書3か所に未登録／6名とも本文内部リンク0件＝監督が初出をリンク化／既存 `thomas-demand` §REL の「ミヒャエル・シュミット」裸テキスト＝JAリンク化＋EN項目追加） | 公開HTML 14枚新規（リーフ12・インドJA/EN）＋従属面97 | 本文4節・JA/EN とも素材と完全一致 | JA 34/39/32/38/34/34 |
| 2026-09-17 | danny-lyon / josef-koudelka / larry-burrows / malick-sidibe / raymond-depardon / yutaka-takanashi（idx 415–420・0917素材） | new×6 | 45分 | 0 | 4（素材EN 6本の和文記号《》『』＋`</a>`後の空白抜け＝複製上で正規化／`COUNTRY_TAG` に `チェコ`・`マリ` が未登録／EN年代カードの `data-*` 欠落は engine 側の既知の穴で今回も手当て／`raymond-depardon` の §REL 張り忘れ1件＋本文リンク0件＝監督が是正） | 公開HTML 12枚新規＋従属面37 | 本文4節・JA/EN とも素材と完全一致 | JA 30/32/33/32/31/32 |
| 2026-09-17 | (guard)コロフォンをドリフト検知へ登録＋一括再生成の照合スクリプト | engine | （Daisuke記入） | 1（コロフォンが2026-08-30から生成器とずれていた・無検知） | 2（privacy-policy がコロフォンの chrome 正本／`--expect` は要素まるごと書く） | コロフォンJA/EN・privacy-policy JA/EN・preflight・build_colophon・新規スクリプト1 | N/A | N/A |
| 2026-09-16 | (content)チリの国ページを新設（`sergio-larrain` の受け皿） | other | （Daisuke記入） | 0 | 1（JA の国ナビは `generate_country_pages.py` のハードコード定数なので registry 追加だけでは出ない） | 国別 JA/EN 各34（新規1＋既存33のナビ）・sitemap 1000→1002 | N/A | N/A |
| 2026-09-16 | bruce-davidson / duane-michals / helmut-newton / ikko-narahara / paul-caponigro / sergio-larrain（idx 409–414・0916素材） | new×6 | （Daisuke記入） | 0 | 5（素材EN thesis の sup-ref／Codex がツール出力を JA運動4枚へ混入／運動8面の件数2系統が未更新／EN年代カード6枚が非標準形／§REL 張り忘れ2件） | 公開HTML 12枚新規＋従属面40 | 本文4節・JA/EN とも素材と完全一致 | JA 26/24/26/29/22/27 |
| 2026-09-16 | annie-leibovitz（0915再更新・**移行後の実素材 update 初回パイロット**） | update | （Daisuke記入） | 0 | 3（未知class `citation-end` 68件／素材が §REF further-links を16→3に落とす／素材にない §SRC 1本が静かに消失＝監督監査で捕捉） | 公開HTML 2枚（JA/EN リーフのみ。card-data・archive・eras・countries・movements・sitemap・星bin は変更0） | 9,969→12,745 | 42→47 |
| 2026-09-16 | (engine)生成物サーフェスの手編集検知ガード（EN アーカイブ・国別JA/EN） | engine | （Daisuke記入） | 0 | 1（既存の「直接編集の疑い」WARN と重複＝外すかは別判断で保留） | 公開HTML 0枚。`preflight.py` +docs 2 | N/A | N/A |
| 2026-09-16 | (content+engine)EN Channel 未訳の辞書穴を塞ぎ既存EN 11枚を英語化＋`process_ja()` 撤去 | other | （Daisuke記入） | 0 | 2（接頭句の未訳は WARN すら出ない死角だった／`renumber_eyebrow`・`delink_missing` が未参照化＝撤去は別判断） | EN写真家 11枚・辞書1・engine 2 | N/A | N/A |
| 2026-09-16 | (engine)importer の欠落3件を修正＋新規追加の入口を1本化 | engine | （Daisuke記入） | 0 | 3（EN Channel 未訳は辞書ファイル側のため未着手＝判断待ち／`process_ja()` が通常モードから外れて未参照化／既存EN 11枚の Channel 日本語残りを発見） | 公開HTML 0枚（1,094枚 sha256 完全一致）。コード2・docs 4 | N/A | N/A |
| 2026-09-16 | (content)0915フェーズ3 運動6枚・sitemap+12・既存12面リンク化 | other | （Daisuke記入） | 0 | 2（シュルレアリスム件数表示の旧ズレ是正／anuschka EN §REL 併記項目の訳を監督是正） | 運動8・sitemap2・写真家12 | N/A | N/A |
| 2026-09-16 | eve-arnold / guy-bourdin / inge-morath / marc-riboud / shigeichi-nagano（idx 404–408・0915残り5名） | new×5 | （Daisuke記入） | 2（パイロットと同じ renderer 欠落＋EN Channel 日本語残り3） | 8系統（下記） | 公開HTML 各リーフ2＋従属面 | 本文4節・素材と文字数一致 | 24/23/25/28/25 |
| 2026-09-16 | yasuhiro-ishimoto（idx 403・0915バッチ移行後初回パイロット） | new | （Daisuke記入） | 2（JA title非伝播／EN Person JSON-LD不完全） | 5系統（下記） | 公開HTML 14面（JA/ENリーフ2＋従属面12） | 本文4節・h3 JA/EN各9 | JA23 / EN23 |
| 2026-09-15 | (engine)分類ページ消失検知を EN へ拡張＋解説文メトリクス追加 | engine | （Daisuke記入） | 0 | 3（★EN年代・運動は HTML 正本へ昇格＝再生成で戻せないのに消失検知が JA だけに掛かっていた。`en/eras/1930.html` の h1 を消しても素通りすることを実際に壊して確認／★解説文だけの消失は JA・EN 共通の死角だった＝JA 側も同時に塞がった／★文字数を `<main>` 全体で測ると失敗。en/eras/1930 は main 15,814 文字に対し解説文 1,449 文字で、解説文を全部消しても14%減にしかならず閾値に掛からない → カードを除いて測る形へ較正し直した） | 3ファイル（`scripts/preflight.py` / `AGENTS.md` / `docs/generators-and-guards.md`）。commit `b5f8b916b`。**公開HTML 0枚変更・1,080枚 sha256 完全一致**。クリーンツリーで preflight 出力がベースラインと完全一致＝誤検知0 | N/A | N/A |
| 2026-09-15 | (engine)クラス2 残骸撤去 §12.1–12.3（Opus監督/Codex実装） | engine | （Daisuke記入） | 0 | 5（★§12.1 の実測値が全項目ズレ＝265slug/leadJa 265/textJa 222 vs 記載157/100/76・撤去前の再実測で発覚／★§12.1 の読み手リストが不完全＝`site.js:662` が textJa/textEn を主ソースで読む。読み込む HTML が0枚だったので死蔵は成立したが「死蔵」判定はファイルを読む枚数まで数える必要／★textJa/textEn に直列化2形式（バッククォート306・ダブルクォート140）。片方だけ消すと eval 後69件残り、Codex が期待値不一致で停止＝ブリーフ不備（5回中5回監督側の落ち度）／12.2 の未決論点は完全削除でなく移設で決着＝台帳の再現性を保つため／`generate_taxonomy_pages.py` は §12.3 の罠どおり残置し link_country_keywords の import を実測確認） | 3コミット（`729f281ce`/`499512a8a`/`d2b5246cd`）。19ファイル変更＋3ファイル削除（3,551行）。overrides.js −2.22MB。**公開HTML 0枚変更・1,080枚 sha256 完全一致** | N/A | N/A |
| 2026-09-15 | (engine)総ざらい フェーズ6 EN タクソノミーHTML を正本へ昇格 | engine | （Daisuke記入） | 0 | 4（未決の meta 扱いを実測で決着＝機械テンプレと42件全件不一致なので HTML 正本へ／新フォールバック title が meta 無しの4運動に効き rollback が would-change 1→5 に劣化するのを Codex が停止して指摘＝ブリーフ不備4回目／JSON 側で直すとガードを入れる push 自体で迂回が要るため builder の LEGACY_TITLE_SLUGS で解決／`add_photographer.py --apply-surfaces` の EN年代再生成が必ず REFUSED になる副作用を発見し手貼り手順へ差替） | 9ファイル・JSON 1本をrename（公開HTML 0・1,080枚 sha256 完全一致）。push `5e0f8458f` ＋ 後始末 `1d7ba1f06`（旧パス・フォールバック全廃）| N/A | N/A |
| 2026-09-15 | (content)総ざらい フェーズ5 入力修正＋一度だけ再生成 | other | （Daisuke記入） | 0 | 4（sidebar 5名はJAへ追加＝Daisuke判断／mali のタグは母数50件を数えて「足さない」へ判断変更／再生成で channel が英語→日本語へ戻る退行を検出し正本の翻訳表で修正／Saul Leiter のインラインリンクは再生成後に手で復旧） | 公開HTML 51枚（1,080枚中。追加削除0） | N/A | N/A |
| 2026-09-15 | (engine)総ざらい フェーズ4 運動生成器の欠陥修正 | engine | （Daisuke記入） | 0 | 3（sidebar の JA 昇格は公開JAを変えるのでフェーズ5へ移した／target を JA 継承にした実装を監督が実測で差し戻し＝JAは298カード中27件で同一ページ内混在／Codexがクレジット上限で停止し監督が受け入れテストを引き取り） | 2ファイル（公開HTML 0） | N/A | N/A |
| 2026-09-15 | (engine)総ざらい フェーズ3 EN正本JSONを data/archive/ へ移動 | engine | （Daisuke記入） | 0 | 3（生きた `--update-existing` が凍結JSONを読んで存在しない経路を案内していたのを発見・撤去／凍結ガードのbaselineがrename直後に取れない罠へフォールバック追加／Codexが報告した差分に検証中の1バイト改変が写っていたので監督が実ファイルを照合） | 15ファイル・JSON 2本をrename（公開HTML 0） | N/A | N/A |
| 2026-09-15 | (engine)総ざらい フェーズ2 builder を module-only 化 | engine | （Daisuke記入） | 0 | 2（監督のブリーフが「data/ は1バイトも変えない」と広すぎて台帳再生成と矛盾→Codexが実装前に停止・訂正／`detect_content_loss` を撤去対象から外す判断） | 9ファイル・-203行（公開HTML 0） | N/A | N/A |
| 2026-09-15 | (engine)総ざらい フェーズ1 旧EN JSON書込経路の撤去 | engine | （Daisuke記入） | 0 | 2（`--bundle-to-en` の去就を実装前に判断させた／Codexが生きているエンジンの契約文書 head fallback まで消したので監督が復元） | 18ファイル・-3,290行（公開HTML 0） | N/A | N/A |
| 2026-09-15 | (engine)総ざらい フェーズ0 生成器に --dry-run | engine | （Daisuke記入） | 0 | 1（監督のブリーフに検証指示の矛盾＝bare `git diff --exit-code` はソース変更中に成立しない。Codexが指摘） | 5ファイル（公開HTML 0） | N/A | N/A |
| 2026-09-15 | (設計)総ざらい §4 論点決定 spike | design | （Daisuke記入） | 0 | 3（plan §2b の3主張のうち2件が誤りと判明・監督のhref集合比較がspan要素を取りこぼし・Codexが誤って本体で生成器を1回実行→即復元） | 0ファイル（公開HTML 0・1069枚 sha256 HEAD一致） | N/A | N/A |
| 2026-09-15 | (engine)フェーズF JSON降格＝移行完了 | engine | （Daisuke記入） | 1（jp-漢字のJA解決漏れ） | 3（期待値の破棄・集合分類・Codex上限で監督が引き取り） | 15ファイル（公開HTML 0） | N/A | N/A |
| 2026-09-15 | (engine)フェーズE-2 書き込み経路切替 | engine | （Daisuke記入） | 0 | 1（旧経路9箇所の事前列挙） | 5ファイル（公開HTML 0） | N/A | N/A |
| 2026-09-14 | (engine)フェーズE-1 読み取り経路切替 | engine | （Daisuke記入） | 0 | 3（判定リストの復旧・台帳--check・判定の取り下げ） | 8ファイル（公開HTML 0） | N/A | N/A |
| 2026-09-14 | (engine)フェーズD EN正本昇格 | engine | （Daisuke記入） | 0 | 1（履歴の台帳移管を差し戻し） | 5ファイル（公開HTML 0） | N/A | N/A |
| 2026-09-14 | (engine)フェーズA EN移行台帳 | engine | （Daisuke記入） | 0 | 1（台帳スキーマ設計） | 2ファイル（公開HTML 0） | N/A | N/A |
| 2026-09-14 | (engine)フェーズC `render_en_page` | engine | （Daisuke記入） | 1（作品ラベル死蔵経路） | 2系統（下記） | 3ファイル（公開HTML 0） | N/A | N/A |
| 2026-09-14 | 0914 SEO選定5名 update（niepce/talbot/stieglitz/robertfrank/leibovitz） | update×5 | （Daisuke記入） | 0 | 5（下記） | 公開HTML 10面 | JA素材どおり | 226/226 |
| 2026-09-13 | ed-ruscha（idx 402・0913素材） | new | （Daisuke記入） | 0 | 4（下記） | 公開HTML 17面 | JA/EN素材どおり | 56/56 |
| 2026-09-13 | (engine)EN写真家ページ HTML正本化 最小版（§2a） | engine | （Daisuke記入） | 0 | 3（下記） | 7ファイル（公開HTML 0） | N/A | N/A |
| 2026-09-12 | christer-stromholm（idx 396・0912パイロット） | new | 60分（0912バッチ全体・Daisuke実測） | 2（render-ja引数例とFrance guard順） | 3系統（下記） | 20ファイル | JA/EN素材どおり | 33/33 |
| 2026-09-12 | 0912素材残り5名（idx 397–401） | new×5 | 同上（バッチ合算60分） | 0 | 4系統（下記） | 公開HTML 25面 | JA/EN素材どおり | 184/184 |
| 2026-09-12 | 0911素材6名（idx 390–395） | new×6 | （Daisuke記入） | 1（パイロット時のEN merge前surface生成失敗） | 7系統（下記） | 63ファイル | JA/EN素材どおり | 178/178 |
| 2026-06-22 | jikei-sato | update | ~20分※ | 1（ネストspan節名） | 5→改良後2 | 0（既存） | 972→10233 | 3→25 |
| 2026-06-23 | sakiko-nomura | new | ~20分 | 0 | 4（下記） | 16ファイル | 8184 | 38(JA)/37(EN) |
| 2026-07-01 | (運動)new-topographics | other | （Daisuke記入） | 2 | 3（下記） | 27ファイル | N/A | 4 |
| 2026-07-01 | (運動)newtopo第2弾3名 | other | （Daisuke記入） | 0 | 1（下記） | 15ファイル | N/A | N/A |
| 2026-07-02-03 | (運動)contemporary-still-life | other | （Daisuke記入） | 3 | 2（下記） | 29ファイル | N/A | 4 |
| 2026-07-04 | lieko-shiga | other | （Daisuke記入） | 0 | 0 | 2ファイル | N/A | N/A |
| 2026-07-05 | yurie-nagashima | update | ~13分 | 0 | 6 | 4ファイル | 787→9849 | 3→38 |
| 2026-07-05 | lieko-shiga(EN JSON同期) | other | （Daisuke記入） | 0 | 1 | 1ファイル | N/A | N/A |
| 2026-07-05 | (engine)時間短縮①② | engine | （Daisuke記入） | 0 | 0 | 3ファイル | N/A | N/A |
| 2026-07-05 | yurie-nagashima(写真集Amazonリンク4+3冊) | other | （Daisuke記入） | 0 | 0 | 3ファイル | N/A | N/A |
| 2026-07-07 | yuki-onodera | update | （Daisuke記入） | 0 | 1（§REL手復元） | 7ファイル | 763→9763 | 4→32 |
| 2026-07-07 | (engine)works ui-terms自動化＋intentional-replacements | engine | （Daisuke記入） | 0 | 0 | 3ファイル | N/A | N/A |
| 2026-07-08 | yuki-onodera(写真集Amazonリンク3+4冊＋§REL写真家3名) | other | （Daisuke記入） | 0 | 0 | 3ファイル | N/A | N/A |
| 2026-07-10 | (JSON-LD birthDate/deathDate復元＋preflight) | other | （Daisuke記入） | 1（v5.1移行でJSON-LD日付欠落） | 0（機械復元・機械検証） | 154ファイル | N/A | N/A |
| 2026-07-10 | (JSON-LD初期欠落11件補完＋presenceガード) | other | （Daisuke記入） | 1（JSON-LD日付キー初期欠落） | 0（機械照合・機械検証） | 11ファイル | N/A | N/A |
| 2026-07-10 | (JSON-LD hero年照合ガード) | other | （Daisuke記入） | 1（本文で取れない日付キー欠落の死角） | 0（機械照合・機械検証） | 2ファイル | N/A | N/A |
| 2026-07-11 | asako-narahashi(写真集Amazonリンク JA3冊/EN3冊) | other | 10分弱 | 0 | 0 | 3ファイル | N/A | N/A |
| 2026-07-13 | **9名バッチupdate**(steichen/lartigue/hosoe/winogrand/kawada/araki/tomatsu/klein/friedlander) | update | 30分 | 4（engine穴・下記） | 0（全機械化） | 22ファイル | 計8664→39668 | 計40→190 |
| 2026-07-14 | **6名バッチupdate**(don-mccullin/ed-van-der-elsken/seydou-keita/larry-clark/philip-jones-griffiths/kishin-shinoyama) | update | 41分 | 4（engine穴・下記） | 0（全機械化） | 16ファイル | 計5826→28006 | 計16→135 |
| 2026-07-14 | capa(本文組版の標準化・文言不変) | other | （Daisuke記入） | 0 | 0 | 3ファイル | N/A | N/A |
| 2026-07-14 | h4→h3一括変換(69ページ・266見出し・文言不変) | other | （Daisuke記入） | 0 | 0 | 69ファイル | N/A | N/A |
| 2026-07-15 | **5名バッチupdate**(joel-meyerowitz/joel-sternfeld/lewis-baltz/robert-adams/mapplethorpe) | update | 29分 | 0（engine穴なし） | 0（全機械化・§RELリンク化2名はスクラッチ機械編集） | 12ファイル | 計5287→21715 | 計17→84 |
| 2026-07-20 | **4名バッチupdate**(gursky/thomas-ruff/salgado/sherrie-levine) | update | 16分 | 3（下記・engine変更なし） | 6系統（下記） | 12ファイル | 計3819→31301 | 計12→141 |
| 2026-07-22 | **10名バッチupdate**(bruno-serralongue/naoya-hatakeyama/paul-graham/philip-lorca-dicorcia/simon-norfolk/sophie-calle/takashi-homma/torbjrn-rdland/wang-qingsong/yang-fudong) | update | （Daisuke記入） | 1（既存・国名辞書ノルウェー欠落をadd-only補完） | §REL意図差し替え5名（旧movement→新person・--force）＋Norway辞書1行 | 23ファイル | 計8495→62751 | 計35→213 |
| 2026-07-23 | **11名バッチupdate**(james-casebere/laura-letinsky/luc-delahaye/richard-billingham/roe-ethridge/seung-woo-back/sharon-lockhart/the-atlas-group-walid-raad/tracey-moffatt/valerie-belin/yto-barrada) | update | 50分 | 3（rev-red第5系統／Atlas EN prep-block／JSON-LD Personキー消失） | 監督判断6系統＋§REL意図差し替え4名（下記） | 24ファイル | 計7889→46113 | 計39→220 |
| 2026-07-24 | (engine)JSON-LD Personキー退行ガード | engine | （Daisuke記入） | 1（確定年を導出できないページでキー消失を見逃す死角） | 0（機械検証） | 2ファイル | N/A | N/A |
| 2026-07-27 | **7名バッチupdate**(amalia-ulman/artie-vierkant/eileen-quinlan/james-welling/lucas-blalock/shannon-ebner/thomas-demand) | update | 60分 | 1（`rev-*`列挙方式の限界→正規表現一般化） | 監督判断7系統＋PHASE 3相乗り＋既存Amazon検索URL8本是正 | 34ファイル | JA計6192→36139 / EN計18478→95397 | JA/ENとも計28→200 |
| 2026-08-30 | (全ページ)AI開示ブロック＋コロフォン | other | （Daisuke記入） | 2 | 3（下記） | 780ファイル | N/A | N/A |
| 2026-08-31 | (カード解説)taiji-matsue/fabian-marti/gabriel-orozco＋全従属面同期 | other | （Daisuke記入） | 3（build_archive_en.py 2件＋生成3本のコロフォン退行・下記）＋スコープ誤り1（下記） | 0（機械置換＋スコープ付き再生成） | 22ファイル | N/A | N/A |
| 2026-09-01 | stieglitz | other | （Daisuke記入） | 0 | 1（EN経路の判別＝HAND_MAINTAINED_EN） | 4ファイル | N/A | N/A |
| 2026-09-01 | (engine)カード枚数表示の自動生成化＋cards-archive欠落カード1枚 | engine | （Daisuke記入） | 4（分母ベタ書き/初期applyFilters欠落/ENビルダーのベタ書き/cards-archiveのカード欠落） | 0（機械同期・機械検証） | 9ファイル | N/A | N/A |
| 2026-09-01 | g-r-a-m | other | （Daisuke記入） | 0 | 1（カード用短縮リード文の執筆） | 5ファイル | N/A | N/A |
| 2026-09-01 | (engine)カード生没年・国名・年代の全面是正（Opus監督/Codex実装） | engine | （Daisuke記入） | 6（becher没年/kawada存命/salgado没年/国名欠落147/区切り23/ENビルダーのCOUNTRY_CODE欠落22） | 4（年代ラベルの導出方式・EN書式のコード形統一・spec JSONの「誤り≠不完全」線引き・EN従属ページの最小置換） | 246ファイル | N/A | N/A |
| 2026-09-02 | **12名バッチnew**(anna-atkins/antoine-claudet/bisson-freres/charles-clifford/henri-le-secq/hippolyte-bayard/hugh-welch-diamond/john-jabez-edwin-mayall/josiah-hawes/louis-desire-blanquart-evrard/maxime-du-camp/richard-beard) | new | （Daisuke記入） | 5（下記・全て既存engineの潜在デグレ） | 監督判断7系統（下記） | 49ファイル（tracked25＋新規24） | JA計249,092 / EN計346,442 | 計303 |
| 2026-09-03 | **12名バッチnew**(0902素材・idx 318–329) | new | **1時間18分** | 0 | 監督判断7系統（下記） | 公開HTML 40面＋sitemap 2面 | JA計55,247 | 計306 |
| 2026-09-04 | **12名バッチnew**(0904素材・idx 330–341) | new | （Daisuke記入） | 3（下記） | 6系統（下記） | 公開HTML 45面＋sitemap 2面 | JA計60,576 / EN計128,711 | 計347 |
| 2026-09-05 | **12名バッチnew**(0905素材・idx 342–353) | new | **1時間30分** | 4（下記） | 7系統（下記） | 公開HTML 47面＋sitemap 2面 | 本文h3 JA/EN各123 | 計330 |
| 2026-09-08 | **6名バッチnew**(0907素材・idx 354–359) | new | **60分** | 2（下記） | 7系統（下記） | 公開HTML 36面＋sitemap 2面 | 本文h3 JA/EN各72 | 計174 |
| 2026-09-09 | **1名パイロットnew**(0909素材・idx 370) | new | （下の合計に含む） | 3（下記） | 6系統（下記） | 公開HTML 11面＋sitemap 2面 | 本文h3 JA/EN各8 | JA32 / EN30 |
| 2026-09-09 | **6名バッチnew**(0909素材フェーズ2-A・idx 360–365) | new | （下の合計に含む） | 0 | 7系統（下記） | 公開HTML 34面＋sitemap 2面 | 本文h3 JA/EN各58 | JA176 / EN175 |
| 2026-09-09 | **5名バッチnew**(0909素材フェーズ2-B・idx 366–371) | new | **12名通しで1時間40分弱**（Daisuke実測・パイロット＋2-A＋2-Bの合計） | 3（下記） | 7系統（下記） | 公開HTML 32面＋sitemap 2面 | 本文h3 JA/EN各56 | JA136 / EN150 |
| 2026-09-03 | (JA表記統一：ル・グレー5ページ＋英題内人名2ページ) | other | （Daisuke記入） | 0 | 2系統（文字列置換のみ） | JA写真家7ファイル | N/A（本文字数不変） | N/A |
| 2026-09-03 | (`報道写真` EN表記統一) | other | （Daisuke記入） | 2（後勝ち年代ラベル／旧Country残骸） | 2（stage4・手書き例外の事前確認／生成差分監査） | 9ファイル | N/A | N/A |
| 2026-09-03 | (`jp-木村伊兵衛` id↔EN slug 食い違い解消) | engine | （Daisuke記入） | 3（下流2経路が旧IDで索引／サイドバー別経路／alias実装の絶対href・ループ位置） | 1（alias定義の単一化） | 8ファイル | N/A | N/A |
| 2026-09-03 | (EN写真家73ページ Country是正＋見出し2件の表記統一) | other | （Daisuke記入） | 0 | 0（機械再生成・機械検証） | 76ファイル | N/A | N/A |
| 2026-09-03 | (preflight に check_en_entry_point を追加) | other | （Daisuke記入） | 0 | 0（ガード追加のみ） | 2ファイル +53行 | N/A | N/A |
| 2026-09-03 | **3名バッチupdate**(araki/cartierbresson/takuma-nakahira) | update | （Daisuke記入） | 2（素材audit-fix残存／EN書籍二経路重複） | 7系統（下記） | 10ファイル | JA計16174→27063 / EN計43849→73817 | 計77→113 |
| 2026-09-05 | (preflight に check_taxonomy_presence を追加) | other | （Daisuke記入） | 0 | 0（ガード追加のみ） | 2ファイル +121行 | N/A | N/A |
| 2026-09-07 | (星マップの掲載漏れ18名を補完) | other | （Daisuke記入） | 1（素材側プレースホルダの持ち込み） | 2（movements導出規則の検証・エンティティ混入の是正） | 1ファイル +441行 | N/A | N/A |

※初回値。一度きりのバグ修正＋厚めの検証込みで、定常値ではない。

## 詳細

## 2026-10-24 — 1022素材 新規3名（Frank Gohlke / Peter Hujar / Raghubir Singh・idx 434–436・種別=new×3）・Opus監督 / Codex実装

- **範囲**：`frank-gohlke` (US) / `peter-hujar` (US) / `raghubir-singh` (IN)、3名とも era 1970。JA/ENリーフ、card-data・supplement・星bin、archive/cards-archive/index（JA/EN）、年代1970 JA/EN、アメリカ・インド国ページJA/EN、ニュー・トポグラフィックス／インティメイト・ライフ／カラー写真／ストリート写真JA/EN、sitemap。
- **手作業点**：spec 3本、一時コピー上でJA/EN thesisの出典番号を除去し Frank EN の全角括弧を半角化、本文内部リンク Gohlke JA/EN各5・Hujar各1・Singh各5、既存 `alec-soth` / `raghu-rai` のJA/EN本文逆リンク各1、EN年代カード3件、運動カードJA/EN各4件とhero・meta・sidebar件数／sidebar chip同期、6リーフの `.essay p { margin-bottom:0 }`。
- **サーフェス変更数**：新規リーフ6、既存リーフ4、国ページ4、年代2、運動8、archive/cards/index、データ・星bin・sitemap・ログ。対象分類面は roster removed=0。
- **フィデリティ**：§01〜§04本文プレーンテキストと cite 集合は素材JA/EN 6本すべて一致。JSON-LD Person 5フィールドも6本すべて充足。素材原本6本・凍結EN JSON 3本は不変。
- **engine 改良**：なし。手作業ボトルネックは EN年代・JA/EN運動HTML正本へのカード挿入、運動ページの件数3系統同期、本文と既存ページの初出リンク化。
- **precheck**：Frank は EXIT 0。Hujar / Singh はCJK比率の言語取り違え疑いで EXIT 1。共通の非標準hero眉・未登録ジャンル語WARNはいずれも既知で、既存標準眉を維持した。
- **モデル**：Codex CLI（`gpt-5.6-sol` / `model_reasoning_effort=low`）。codex MCP は今回も CONNECTION_CLOSED。3名を新規セッション1本。**停止0回・179,911 tok ＝ 59,970 / 名**（1009 = 184,035 / 名・0929 = 38,748 / 名）。
- **監督監査で直したもの**：Movement 表記（hero dl とサイドバー Entry）がブリーフの「素材どおり」に反してサイト運動名（ニュー・トポグラフィックス／インティメイト・ライフ／カラー写真）に置き換わっていた → 6枚12か所を素材表記（「ニュー・トポグラフィックス・風景写真」「肖像写真・クィア文化」「カラー写真・ストリート写真」と EN 素材の対応表記）へ戻した。運動ページのカード掲載先は変更なし（Hujar のインティメイト・ライフは Daisuke 判断）。
- **監督の独立再検証**：全変更面の roster removed=0・added は3名のみ／§01〜§04 プレーンテキストは空白差のみで素材と一致／外部URL集合 素材==生成（6枚）／既存 `alec-soth`・`raghu-rai`（JA/EN）と `index` はページ全体のプレーンテキスト不変（リンク化と人数表記のみ）／sitemap 削除0／素材6本・凍結EN JSON 3本 SHA-256 不変／preflight・check_content_loss・sync_card_counts --check・3名の check_new_photographer・check_en_entry すべて EXIT 0、残WARNは既知のみ。
- **★push 時に pre-push の preflight が HARD で止めたもの**：EN §REL の対称性。JA §REL は Codex がリンク化したが、EN §REL は素材で未リンクだった項目が落ちたまま（Gohlke 3・Hujar 2・Singh 4＝Singh は §REL 全体が In preparation）。素材EN の一言解説・順序のまま `/en/photographers/<slug>.html` へのリンク付きで復元（Wojnarowicz はページ非実在で裸のまま落ちる＝標準）。**新規ページが未追跡のあいだは preflight の §REL 対称チェックに掛からず、Codex の検査も監督の commit 前検査も EXIT 0 だった**＝新規ページの検査は `git add -N` するか commit 後に preflight を回す。
- **commit**：監督が実施。
- **wall-time**：（Daisuke 記入）

## 2026-10-11 — 1009素材 新規1名（牛腸茂雄 / shigeo-gocho・idx 433・種別=new）・Opus監督 / Codex実装

- **範囲**：`shigeo-gocho` (JP)、era 1970。JA/ENリーフ、card-data・supplement・星bin、archive/cards-archive/index（JA/EN）、年代1970 JA/EN、日本国ページJA/EN、私写真JA/EN、sitemap。
- **手作業点**：spec 1本、`コンポラ写真` のEN表示語 `Konpora Photography`、本文内部リンクJA/EN各8件、既存 `takashi-yasumura` / `tokuko-ushioda` のJA/EN本文逆リンク各1件、EN年代カード1件、私写真JA/ENカード各1件と件数・sidebar chip同期。
- **サーフェス変更数**：新規リーフ2、既存リーフ4、国ページ2、年代2、運動2、archive/cards/index、データ・生成器・sitemap・ログ。対象分類面は roster removed=0。
- **フィデリティ**：§01〜§04本文プレーンテキストと cite 集合は素材JA/ENとも一致。JSON-LD Person 5フィールド充足。素材原本2本・凍結EN JSON 3本は不変。
- **engine 改良**：なし。手作業ボトルネックは EN年代・JA/EN運動HTML正本へのカード挿入と3系統の件数同期。`build_archive_en.py` の表示語辞書へ `コンポラ写真` を追加。
- **precheck**：STYLE WARN はJA/EN thesis内の出典番号、ENの和文記号『』。素材原本は変更せず importer の通常整形で生成。既知の非標準hero眉・未登録運動語WARNも確認。
- **モデル**：Codex CLI（`gpt-5.6-sol` / `model_reasoning_effort=low`）。codex MCP は今回も CONNECTION_CLOSED。1名を新規セッション1本。**停止0回・184,035 tok / 名**（6名バッチの 0929 = 38,748 / 名。docs 読み・全体チェックの固定費が1名に乗るため割高）。
- **監督の独立再検証**：§01〜§04 プレーンテキスト 素材==生成（JA/EN）／既存4リーフはページ全体のプレーンテキスト不変（リンク化のみ）／分類面9面 roster removed=0・added=shigeo-gocho のみ／thesis の出典番号0／GA・canonical・hreflang・JSON-LD・og 実在／sitemap 削除0・追加2（他は lastmod を実コミット日へ追従させた差分のみ）／素材2本・凍結EN JSON 3本 SHA-256 不変／preflight・check_content_loss・sync_card_counts --check EXIT 0。
- **追補（同日・Daisuke 指示）**：本文の段落間余白を素材どおり `.essay p { margin-bottom:0 }` に（テンプレは 1.6em）、ページの Movement 表記を素材どおり「コンポラ写真 / Konpora Photography」に戻した（監督が spec で私写真にしていた）。私写真運動ページのカードは維持。★今後の方針：段落余白と Movement は素材に合わせる。Movement がサイトに無い運動なら Daisuke に確認してから決める。他の差異（EN §REL の非リンク項目落ち・DB欄の補足説明落ち等）は従来どおり。
- **追補2（同日）**：既存 `takashi-yasumura`（JA/EN 各1）・`tokuko-ushioda`（JA/EN 各3）本文の未リンクの牛腸茂雄言及をすべてリンク化（h3 見出しは除外・プレーンテキスト不変を実測）。公開HTMLで未リンクの言及は残0。`movement-page-content.js` の3か所はどの公開ページにも描画されていないことを確認。
- **対象外として残したもの**：`data/movement-page-content.js` の牛腸茂雄の言及3か所（運動ページ本文）は未リンクのまま（JA運動ページ再生成を伴うため）。
- **commit**：監督が実施。
- **wall-time**：（Daisuke 記入）

## 2026-10-07 — 0929素材 新規6名（idx 427–432・種別=new×6）＋ナイジェリア国ページ新設（種別=other）・Opus監督 / Codex実装

- **範囲**：`christian-boltanski`(FR) / `claudia-andujar`(BR / CH) / `graciela-iturbide`(MX) /
  `hans-peter-feldmann`(DE) / `henry-wessel`(US) / `j-d-okhai-ojeikere`(NG)。6名とも era 1970。
  JA/ENリーフ各6、card-data・supplement・星bin、archive/cards-archive/index（JA/EN）、年代1970 JA/EN、
  運動 JA/EN 4面、国ページ JA/EN、sitemap を反映。`FRANCE_EXPECTED_IDS` に1件追加。
- **ナイジェリア国ページ新設**：`data/country-pages.json`、国ナビ2定数、英語国辞書を追加し、JA/EN とも
  `--all` で再生成。2回目の全生成後、国ページ130ファイル（既存backupを含む）の SHA-1 が一致。
- **手作業点**：spec 6本作成、EN表示語3か所（New Topographics / Typological photography / Nigeria）、
  本文内部リンク JA/EN 各9件（iturbide 1 / wessel 5 / ojeikere 3）、EN年代カード6件、
  運動カード JA/EN 各7件、既存2名の §REL リンク化とEN対応項目追加、国辞書2語。
- **サーフェス変更数**：新規リーフ12、既存リーフ4、国ページJA/EN 72（うち新規2）、年代2、運動8、
  archive/cards/index 6、データ・生成器・sitemap・ログ。対象分類面は roster removed=0。
- **フィデリティ**：§01〜§04本文プレーンテキストと cite 集合は素材JA/EN 12本すべて一致。
  JSON-LD Person 5フィールドも12本すべて充足。素材原本12本・凍結EN JSON 3本は不変。
- **engine 改良**：なし。手作業ボトルネックは EN年代・EN運動のHTML正本へのカード挿入と件数3系統の同期。
- **モデル**：Codex CLI（`gpt-5.6-sol` / `model_reasoning_effort=low`）。codex MCP は今回も CONNECTION_CLOSED。パイロットなし・6名＋ナイジェリアを新規セッション1本。**停止0回・232,486 tok ＝ 38,748 / 名**（0919 = 30,660 / 名）。
- **監督の独立再検証**：全変更面の写真家 roster removed=0／国ページ70面の差分は nigeria の nav・directory 行＋対象国へのカード追加と件数のみ／本文中のサイト掲載写真家の未リンク言及0（JA/EN）／sitemap 削除0・追加14／新規14枚の GA・canonical・hreflang・JSON-LD・og 実在／preflight・check_content_loss・sync_card_counts --check すべて EXIT 0、残WARNは既知のみ（`[EN country *]` 35件＝`--all` 再生成の構造的偽陽性）。
- **commit**：監督が実施。
- **wall-time**：**26分**（Daisuke 実測。6名＋ナイジェリア国ページ＝4.3分/名。0919 の34分・5.7分/名から −24%）

## 2026-09-19 — 0919素材 新規6名（idx 421–426・種別=new×6）＋インド国ページ新設（種別=other）・Opus監督 / Codex実装

- **範囲**：`bernard-plossu`(FR) / `emmet-gowin`(US) / `katharina-sieverding`(DE) / `mary-ellen-mark`(US) /
  `michael-schmidt`(DE) / `raghu-rai`(IN)。6名とも era 1950。JA/ENリーフ各6、card-data・supplement・星bin、
  archive/cards-archive/index（JA/EN）、年代 1950 JA/EN（59→65）、運動 JA/EN 各6面
  （ストリート写真 21→22・インティメイト・ライフ 12→13・コンセプチュアルアート 23→24・社会ドキュメンタリー 24→25・
  ドキュメンタリー 45→48・フォトジャーナリズム 26→27）、`FRANCE_EXPECTED_IDS` に1件、sitemap。
- **インド国ページ新設**：`raghu-rai`（IN）の受け皿。前例＝2026-09-16 チリ。`data/country-pages.json` に india、
  `generate_country_pages.py` の `COUNTRIES_SELECT` / `SITE_DIR_COUNTRIES` に1行ずつ、国辞書3か所
  （`build_archive_en.py` の COUNTRY_TAG・国名辞書／`photographers-en-ui-terms.json` countries）に `インド`。
  国ナビのため JA/EN とも `--all` 再生成。**既存68枚の差分は india の nav/directory 行＋FR/DE/US へのカード追加と件数だけ**。
  再実行で68枚＋en/archive の SHA-1 一致（冪等）を実測。
- **モデル**：Codex CLI（`gpt-5.6-sol` / `model_reasoning_effort=low`）。codex MCP は今回も CONNECTION_CLOSED。
  ★`~/.codex-cli/auth.json` の refresh token が失効（`refresh_token_reused`）→ `~/.codex/auth.json` を再コピーで復旧。
- **型**：パイロットを省き**6名を新規セッション1本**で流した（0915〜0917 の3バッチで同手順が停止0まで収束したため）。
  spec 6本も Codex に書かせた（分類＝国・era・tags・movements・channel は監督が表で決定、他は素材からの転記のみ）。**停止0回**。

### 監督監査で直したもの（Codex の報告には「WARN」としてだけ出ていた）
1. **6名とも本文内部リンク0件**。素材が本文の人名を張っていない。サイトにページがある人物の**初出だけ**をリンク化
   （JA/EN 対称：plossu 3・gowin 3・sieverding 1・mark 1・schmidt 3・rai 1）。**§01〜§04 のプレーンテキストは不変**を実測。
   ★監督の1回目のスクリプトは本文域の始点を「最初の `ph-section__body`」にしたため §WORKS 起点・§04 欠けになり5件取りこぼした。
   **本文域は `§ 01 / 04` から `§ 04 / 04` の `</section>` まで**で取る。
2. **既存 `thomas-demand` の §REL「ミヒャエル・シュミット」裸テキスト**（preflight WARN）。JA をリンク化し、
   EN §REL に JA 一言解説の英訳で項目を追加（0917 の takanashi と同じ扱い）。

### 検証（監督が独立に再実測）
| 見るもの | 実測 |
|---|---|
| cite 集合・本文プレーンテキスト 素材==生成（JA/EN） | **24/24 一致** |
| JSON-LD Person 5フィールド（JA/EN） | 6名とも 5/5 |
| §REL 裸テキスト（カナ正規化つき全数） | ページ非実在の4語のみ（ボイス・ラグビール・シン・Fresson・Werkstatt）＝正 |
| 年代・運動・アーカイブ roster | **全面 removed=0**、運動12面とも hero == サイドバー == 実カード数 |
| 公開HTMLへのログ混入 | 0 |
| 凍結EN JSON 3本 / 素材原本12本 SHA-256 | 変更なし / 不変 |
| `preflight` / `check_content_loss` / `sync_card_counts --check` / `check_photographer_link_integrity` / 6名の `check_new_photographer`・`check_en_entry` | **全 EXIT 0** |

- 残 WARN は既知のみ（`[EN country *]` 偽陽性・ピクトリアリズム件数 drift・tag 非前方一致・stale 宣言・plossu EN の Blogspot 出典＝素材由来）。
- `</sup>` 直後の空白補正は JA 計134か所（サイト標準＝既存 JA も全件空白あり）。
- 素材の没年：`raghu-rai` 1942–2026（素材の出典1＝The Guardian 追悼記事 2026-05-04）。

### Codex 実測（トークン）
| セッション | 消費 | 停止 |
|---|---:|---|
| 6名＋インド（spec作成込み・1本） | **183,958 ＝ 30,660 / 名** | **0回** |

比較（新規セッション1本あたり）：0916 = 31,241 / 0917 = 21,918（パイロット別・spec は監督作成）/ 今回 = 30,660（spec 作成と国ページ新設込み・パイロットなし）。
0917 の合計（パイロット込み 37,965/名）比では **−19%**。

- **wall-time**：**34分**（Daisuke 実測。6名＋インド国ページ＝5.7分/名。0917 の45分・7.5分/名から −24%）

## 2026-09-17 — EN 写真家ページの JSON-LD を正典形へ統一（種別=other+engine・Opus実装）

0917バッチの報告で「Daisuke 判断待ち」に置いた `en_graph_absent` を、Daisuke の指示で解消した。

### 実測して分かった壊れ方

`check_new_photographer --all` は **HARD しか出さない**ので、モジュールを直接呼んで全420ページを集計した。

| レベル | code | 前 | 後 |
|---|---|---:|---:|
| WARN | `en_graph_absent` | **125** | **0** |
| SOFT | `en_breadcrumb_absent` | 48 | 11 |
| ほか（`body_links_scarce` 245 / `cite_orphan` 67 / `body_shape_nonstandard` 19 / `cite_gap` 2 ほか） | — | 変化なし | 変化なし |

- **idx で断層になっていた**：idx 1–300 は欠落5枚、**idx 301–420 は120枚が全滅**。
  ぽつぽつ抜けたのではなく、**ある時点で renderer が `@graph` を出さなくなり以後の新規追加が全部踏んだ**。
- 内訳は4形：`WebPage|Person|BreadcrumbList` 87枚 / `Person` のみ 37枚 /
  `Person|Person|BreadcrumbList` 1枚（`ed-ruscha`＝Person が重複）/ **JSON-LD 皆無 16枚**。
  最後の16枚は `jp-漢字` の EN shim で、`blocks` が空なので `en_graph_absent` は出ない。**対象外にした**（125＝141−16）。
- **JA は 420/420 が flat Person で統一されており、退行していない**（`check_new` も JA に `@graph` を要求しない）。

### 正典形は既存295枚の実測から決めた

`WebPage` キーは295/295が同一、`Person` は `@id`/`jobTitle`/`subjectOf` を必ず持ち、
`nationality` は Country オブジェクト（二重国籍は `"A / B"` の1文字列）、
BreadcrumbList は283枚が完全同形（position 1 がサイト名・末尾は人名で `item` を持たない）。

- **値は正典にしなかった**：295枚のうち **190枚は JSON-LD の `WebPage.name` が古い自動生成タイトルのまま**
  （例 `Aglaia Konrad | Conceptual Art and 1980 — 1990s` に対し `<title>` は実タイトル）。
  **295は「形の正典」であって「値の正典」ではない**ので、125枚の値は各ページ自身の
  `<title>` / `<meta description>` / 既存 Person / `<h1>` から取った。**190枚の値ずれは今回の範囲外**（別途判断）。

### 直したもの

1. **renderer**（`build_photographers_en._fb_jsonld`）を正典形にした。あわせて
   `import_chatgpt_photographer` が Person ノードを**後から差し替えていた**のをやめ、
   材料（person_name / alternate_name / nationality_en / meta_description）を渡して renderer に組ませる形にした。
   **この後差し替えが `@graph` を丸ごと潰していた実体**。
2. **backfill**（新規 `scripts/backfill_en_jsonld_graph.py`・`--apply` で書込）で既存125枚を組み直した。
   EN ページは HTML 自身が正本で再生成できないため（絶対禁止3）、JSON-LD ブロックだけを差し替える。
3. **preflight の `_jsonld_person_keys`** を精密化。`@graph` の中の Person は wrapper の `@context` を
   継承するので、ノード自身に無くても消失として数えない。**standalone ノードの `@context` 欠落は従来どおり HARD**。

### ★ガードが捕まえた自分のバグ1件（push 前に修正）

最初の backfill は「name が `<title>` と同じ Person は旧 fallback の残骸」として丸ごと捨てていた。
ところが **39枚はその残骸にしか `birthDate`/`deathDate` が入っていなかった**。
`preflight.check_jsonld_person_key_regression()` が
**`birthDate` 33件・`deathDate` 24件の消失を HARD で125件まとめて止めた**。
日付系は Person ノード全部から拾う形に直し、`anna-atkins`(1799–1871) 等の復活を実測。
**このガードが無ければ静かに生没年を落としていた。**

### 検証

| 見るもの | 実測 |
|---|---|
| `en_graph_absent` | **125 → 0** |
| 変更ファイル | **EN写真家125枚＋スクリプト3本だけ**（正典295枚・JA 420枚・shim 16枚は無変更） |
| JSON-LD 以外の差分 | **125枚とも 0**（空白正規化して全文比較） |
| Person キーの消失 | **0**（`@context` を除く全キーを HEAD と集合比較） |
| 各ページの JSON-LD | 125枚とも「@graph(WebPage+Person) ＋ BreadcrumbList」の2本・parse 可・`@id` 相互リンク一致 |
| renderer 出力 == backfill 結果 | **True**（danny-lyon を再描画して JSON-LD が完全一致＝今後ドリフトしない） |
| `preflight` / `check_content_loss` / `check_photographer_link_integrity` / `sync_card_counts --check` | **全 EXIT 0** |

- 副次的に **`alternateName` が 39枚で新規付与・12枚で是正**された
  （その12枚は `alternateName` に英語名が入っており `name` と同値＝意味を成していなかった）。
- **`jobTitle` は125枚とも `Photographer`** にした。既存で `Artist` なのは `fabian-marti` / `gabriel-orozco` の2枚のみ。
  `ed-ruscha` はその前例に当てはまりうるが、**内容の判断なので触っていない**（Daisuke 判断）。

- **wall-time**：（Daisuke記入）

## 2026-09-17 — 0917素材 新規6名（idx 415–420・種別=new×6・Opus監督 / Codex実装）

- **範囲**：`danny-lyon` / `josef-koudelka` / `larry-burrows` / `malick-sidibe` / `raymond-depardon` / `yutaka-takanashi`。
  JA/ENリーフ各6、card-data・supplement・星bin、archive/cards-archive/new-design/index（JA/EN）、
  年代 1950 JA/EN（54→59）と 1970 JA/EN（29→30）、国 united-states / czech-republic / france /
  united-kingdom / mali / japan の JA/EN、運動 JA/EN 各5面、`COUNTRY_TAG` に2語、
  `FRANCE_EXPECTED_IDS` に2件、sitemap 1002→1014。commit / push なし。
- **モデル**：Daisuke 指定で Codex CLI（`gpt-5.6-sol` / `model_reasoning_effort=low`）。
  codex MCP は **今回も CONNECTION_CLOSED** のため最小 `CODEX_HOME=~/.codex-cli` で回避。
- **型**：パイロット1名（danny-lyon）→ 監督監査 → 残り5名を新規セッション1本。**両セッションとも停止0回**。

### 着手前に監督が潰したもの

- **素材EN 6本に和文記号と空白抜け**（`preflight.check_en_prose_hygiene()` が HARD）。
  `《X》`/`『X』` はすべてリンクテキストで計12組、`</a>` 直後の空白抜けは計18件。
  §14 A-0 に従い scratchpad の複製上で `><i>X</i></a>` へ置換＋空白挿入。**原本12本は SHA-256 不変**（作業後も照合済み）。
  `yutaka-takanashi` の `『都市へ』` は §SRC の日本語資料名なので precheck も対象外＝触っていない。
- **辞書の穴2件**：`build_archive_en.COUNTRY_TAG` に `チェコ` / `マリ` が無く、そのままだと
  `tr_tag` が `SystemExit('Unmapped Japanese tag')` で en/archive ビルドごと落ちる（0909 のチェコ再発）。
  `add_photographer` の事前 lint が**着手前に**警告したので2語だけ追加。
- **経路**：0916 と同じ `add_photographer --apply`（`--scaffold` なし）→ `import_chatgpt_photographer --apply` →
  `--apply-surfaces`。dry-run で6名分の国スコープと運動面を確定してからブリーフへ書いた。

### ★ブリーフ誤り 0件（0916 のパイロットで潰した2件が効いた）

[[feedback_codex_stops_means_brief_is_wrong]] の系列では初めて**停止0回**。
0916 で判明した2点（cite 期待値は「素材JA==生成JA / 素材EN==生成EN」の2本／
`build_photographers_en.py --dry-run` は CLI ではないので検証項目に入れない）を最初から除いてある。

### ★監督監査で捕まえたもの（Codex の報告には出ていない）

1. **`raymond-depardon` の §REL 張り忘れ1件**。JA §REL の「ウォーカー・エヴァンズ」が裸テキストのまま。
   **preflight の張り忘れ検知はカナ表記揺れで素通りする**（サイトの正は `evans` =「ウォーカー・エヴァン**ス**」）。
   §14 A-1c に従いリンクテキストは素材表記のまま・href は card-data の slug。
   **カナ揺れ正規化つきで6名×JA/EN の §REL を全数走査したが、該当はこの1件だけ**。
2. **同 `raymond-depardon` が本文内部リンク0件**（`check_new_photographer` の `[body_links_scarce]`）。
   他5名は 1〜3件持つ。素材が本文の「ウォーカー・エヴァンズ」「ポール・ストランド」を張っていなかったため。
   両方とも実ページがある（`evans` / `strand`）ので初出をリンク化。**プレーンテキストは不変**を実測。
3. **同 EN §REL に Related movements ブロックが無かった**。JA は `フォトジャーナリズム` を
   リンクで持つのに EN は落ちる（EN renderer は素材にスラッグが無い運動名を EN 運動ページへ解決しない）。
   **素材EN 自身が持っていた英文解説**をそのまま使って項目を補い、JA/EN を対称にした。
4. **`photographers/takuma-nakahira.html` の §REL に「高梨豊」が裸テキスト**（preflight が WARN で検知）。
   JA をリンク化し、EN にも対応項目を追加。**JA のプレーンテキストは 41,270字で不変**。

### 検証（監督が独立に再実測）

| 見るもの | 実測 |
|---|---|
| cite 集合 素材JA==生成JA / 素材EN==生成EN | **6名とも両方 True**（JA 30/32/33/32/31/32・EN 同数） |
| 本文プレーンテキスト 素材==生成（JA/EN） | **12本とも完全一致**（JA 4,215〜4,743字 / EN 9,580〜10,535字） |
| sup-ref 件数 素材==生成 | 一致（例 danny-lyon JA 33/33・EN 33/33） |
| JSON-LD Person の `name`/`birthDate`/`nationality`/`description`/`url` | **JA/EN とも 6名すべて 5/5** |
| §REL リンク切れ | **0** |
| 年代・国・運動・アーカイブの roster | **26面すべて removed=0**（純粋追加） |
| 運動10面の件数2系統（hero / サイドバー） | **10面とも hero == サイドバー == 実カード数** |
| 公開HTMLへのツール出力混入（0916の事故1の再発チェック） | **0行** |
| sitemap | 1002→1014（追加12・削除0・重複0・worktree/backup 0） |
| 凍結EN JSON 3本 | **変更なし** |
| 素材原本12本 SHA-256 | **不変** |
| `preflight` / `check_content_loss` / `sync_card_counts --check` / `check_photographer_link_integrity` | **全 EXIT 0** |
| 6名の `check_new_photographer` / `check_en_entry` | **全 EXIT 0** |

- **残WARN は baseline と偽陽性のみ**。`[EN country <slug>]` 6面は**6面ともスコープ再生成で
  SHA-256 byte 一致を実測＝偽陽性確定**。`movements/ピクトリアリズム.html` の件数 drift・
  カードtag非前方一致90枚・stale intentional-replacement 30件は HEAD から存在。

### ★Daisuke 判断待ち1件 — EN JSON-LD の `@graph` 欠落

`check_new_photographer` が6名とも `[en_graph_absent] EN JSON-LD に @graph が無い` を出す。
**0916 の6名も全員同じ**で、EN写真家ページ431枚のうち `@graph` を持つのは295枚。
Person 本体は JA/EN とも5フィールド揃っており実害は確認できていないが、
**EN renderer 側の穴で新規追加のたびに増える**。直すなら engine 修正＝このバッチの範囲外。

### Codex 実測（トークン）

| セッション | 消費 | 停止 |
|---|---:|---|
| パイロット1名 | 118,201 | **0回** |
| 残り5名 | **109,590 ＝ 21,918 / 名** | **0回** |
| 合計（6名） | 227,791 ＝ 37,965 / 名 | |

**比較（新規セッション1本あたりの トークン/名）：0909 = 46,462 / 0915 = 61,413 / 0916 = 31,241 / 今回 = 21,918。**
0916比 **−30%**。効いたのは (a) パイロットのブリーフをそのまま流用できたこと、
(b) 5名分の諸元（idx・国コード・era・国スコープ・運動面）を表1枚でブリーフへ渡し、card-data を読ませなかったこと。

- **wall-time**：**45分**（Daisuke 実測。6名＝7.5分/名。0916の6名と同規模）

## 2026-09-17 — コロフォンのドリフト検知登録＋一括再生成の照合スクリプト（種別=engine・Opus実装）

前日の「EN正本化で巻き戻りリスクは消えたか」という問いへの回答として2つの穴を塞いだ。Daisuke 指示。

### 穴1：コロフォンがドリフト検知の対象外だった（実害あり）

チリ追加のときに `build_colophon.py` を回したら**チリと無関係な footer 差分**が出た
（`トップへ` → `トップへ · コロフォン`）。調べると **2026-08-30 の `2855ef3a6` 以来ずれていた**
＝同じコミット内でコロフォンを建てた後にテンプレ元 `privacy-policy.html` へ `· コロフォン` が入り、
コロフォンだけ1手遅れた。**約2週間どのガードも検知していない。**

- **判定**：生成器の出力が正しく、公開中が古い（サイト全ページの footer 標準は `… · コロフォン`）。再生成が正。
- `build_colophon.py` に `--dry-run` を追加（`gen_dry_run.DryRunReport` を使い出力形式を既存3本と統一）。
- `preflight.GENERATED_SURFACE_CMDS` に `("コロフォン", [...])` を登録＝**監視対象が3面→4面**。
- **受け入れテスト**：コロフォン出力から チリ リンクを手で削除 → **HARD・EXIT 1**。復元で EXIT 0。
- **★副産物**：コロフォンの chrome は `privacy-policy.html` 由来で、**国ディレクトリの正本は privacy-policy**
  （`data/country-pages.json` を読んでいない）。チリが4枚（コロフォンJA/EN・privacy-policy JA/EN）で
  欠けていたので privacy-policy を直接編集（手管理ページなので直接編集が正）してから再生成。
  **国を1つ増やすと触る場所は4つ**になる＝手順を `docs/generators-and-guards.md` に明記した。

### 穴2：正本を間違えて全面に伝播するケースは無検知だった

`check_generated_surface_drift()` は **出力HTML == 生成器(正本)** の1方向しか見ていない。
**正本を間違えて再生成すると出力は正本と完全に整合するので preflight は緑になる。** 実証（作業後は復元）:

| 注入した誤り | `check_content_loss` | `preflight` | `verify_bulk_regen` |
|---|---|---|---|
| 出力HTMLを手編集（コロフォンから1リンク削除） | EXIT 0 | **EXIT 1（HARD）** | — |
| 正本 `country-pages.json` の `mali.nameJa` を誤記 → 再生成 | EXIT 0 | **EXIT 0（緑）** | **FAIL・2枚を名指し** |
| 正本のチリ lead をベネズエラ文面へ → 再生成 | EXIT 0 | **EXIT 0（緑）** | （同型） |

3行目は**チリのページに「ベネズエラに関わる写真家を…」と書かれ、EN は `connected to Chile` のまま**
という日英不一致で push 前チェックを素通りする。

- **`scripts/verify_bulk_regen.py` を新規追加**。各ファイルで
  **`新 - (今回増えた --expect 該当箇所)` が `旧` と完全一致するか**を照合する。
  これは 2026-09-16 にチリ追加の66枚に対して監督が手で書いた照合を、そのままスクリプト化したもの。
- **実データ検算**：`--since 611197549^` で **意図どおり66 / 新規2 / 意図の外0**＝当時の手作業と同じ結論。
- **★判定は旧・新の両側から `--expect` を落として比較する。** 初版は新側だけ剥がしていたため、
  **元からあった該当箇所が新側でだけ消えて誤検知**した（自分の変更を検証しようとして踏んだ＝
  privacy-policy の footer に既存の `· コロフォン` があった）。両側から落として相殺し、
  あわせて該当箇所が減っていないことも見る（削除は「意図」に含めない）。
- **★`--expect` は挿入された要素まるごとを書く。** キーワードだけ（`'chile'`）だと文字だけ剥がれて
  `<a href="/countries/.html">チリ</a>` の殻が残り必ず FAIL する（初回実行で実際に踏んだ）。docstring と docs に明記。
- **preflight には組み込まない。** 「何を意図したか」は人間しか知らないので `--expect` を毎回渡す必要があり、
  自動化すると必ず形骸化する。**正本を編集して一括再生成したときだけ回す道具**と位置づけた。

### 残る限界（明示しておく）

- `verify_bulk_regen` が保証するのは「**意図した変更以外が混ざっていない**」ことだけ。
  **意図した変更それ自体が正しいか**（チリの lead が本当にチリの説明か）は依然として人間が読むしかない。
- 検知できるようになった面は4つ（ENアーカイブ・国別JA/EN・コロフォン）。
  AI開示とカード枚数は別チェックが既にある。

- **wall-time**：（Daisuke記入）

## 2026-09-16 — チリの国ページ新設（種別=other・Opus実装）

0916バッチ（`a3f568625`）で `sergio-larrain`（nationality=`CL`）が**どの国ページにも載らない**状態になり、
preflight が `どの国別ページ config にも一致しない nationality 1件` を WARN で出していた。Daisuke 指示で解消。

- **正本**：`data/country-pages.json` に `chile` を1件追加（`canada` → **`chile`** → `china` の slug 順）。
  lead は既存33ヶ国と同じ定型文。**既存33件は byte 不変**を機械照合。
- **JA/EN 生成**：`generate_country_pages.py --country chile` / `generate_country_pages_en.py --country chile`。
  生成された2枚は既存の小国ページ（`venezuela` / `mali`）と構造が一致（GA 2・canonical・hreflang 3・
  `data-nosnippet` 8・JSON-LD 0 も同値）。掲載は `sergio-larrain` 1名。
- **★JA の国ナビはハードコード定数だった**（今回の手作業点）。`data/country-pages.json` に足すだけでは
  JA 側のナビに出ない。`scripts/generate_country_pages.py` の **`COUNTRIES_SELECT`** と
  **`SITE_DIR_COUNTRIES`**（あいうえお順の静的リスト）に `チリ` を追加（`チェコ` の直後）。
  **EN 側は registry 駆動なので変更不要**＝この非対称は今後も踏む。
- **全面再生成**：定数追加後に JA/EN とも `--all`。**JA 33枚・EN 33枚とも HEAD との差分は
  chile リンクのみ**（行単位で chile リンクを除去すると HEAD と完全一致することを機械照合）。
  再生成の**冪等性も実測**（68枚 sha256 完全一致）＝`[EN country …] 生成物を直接編集した疑い` WARN 27件は
  **定義上の偽陽性**（生成器の出力そのもの）。
- **sitemap** 1000→1002（追加2・削除0・重複0・worktree/backup 0）。
- **検証**：`check_content_loss` / `preflight` / `sync_card_counts --check` /
  `check_photographer_link_integrity` **全 EXIT 0**。`どの国別ページ config にも一致しない nationality` WARN と
  前段の `生成物が正本と一致しない 33件` WARN は**どちらも解消**。

### ★残した1件 — コロフォンの国ディレクトリに チリ が無い

`colophon/index.html` / `en/colophon/index.html` の site-directory は国33件のままで、`chile` を含まない。

- コロフォンの chrome は **`scripts/build_colophon.py` に自前でハードコード**されており、
  `data/country-pages.json` も国ページ生成器も読んでいない（`countries/` の参照が1件も無い）。
- **`build_colophon.py` を素で再生成すると、今回と無関係な差分が出る**（footer に
  `· コロフォン` / `· Colophon` の自己リンクが増える＝公開済みコロフォンと builder の既存ドリフト）。
  そのため**再生成せず HEAD へ戻した**。絶対禁止4番により**出力HTMLの手編集もしない**。
- 影響は小さい（国ページ自体は JA/EN 34枚のナビと sitemap から到達可能）。
  **直すなら `build_colophon.py` の定数に チリ を足したうえで、footer ドリフトの是非を別途判断する**のが正しい順序。

- **wall-time**：（Daisuke記入）

## 2026-09-16 — 0916素材 新規6名（idx 409–414・種別=new×6・Opus監督 / Codex実装）

- **範囲**：`bruce-davidson` / `duane-michals` / `helmut-newton` / `ikko-narahara` / `paul-caponigro` / `sergio-larrain`。
  JA/ENリーフ各6、card-data・supplement・星bin、archive/cards-archive/index（JA/EN）、年代 1950 JA/EN（48→54）、
  国 united-states / germany / australia / france / ireland / japan の JA/EN、運動 JA/EN 各5面、
  `FRANCE_EXPECTED_IDS` に `helmut-newton`、辞書 `countries` に2語、sitemap 988→1000。commit / push なし。
- **モデル**：Daisuke 指定で Codex CLI（`gpt-5.6-sol` / `model_reasoning_effort=low`）。codex MCP は
  CONNECTION_CLOSED のため最小 `CODEX_HOME=~/.codex-cli` で回避（[[reference_codex_config_agents_key_breaks_cli]]）。
- **型**：パイロット1名（bruce-davidson）→ 監督監査 → 残り5名を新規セッション1本。**残り5名は停止0回で完走。**

### 着手前に監督が潰したもの

- **素材EN 6本の thesis 欄に `sup-ref` が2件ずつ**（`preflight.check_supref_punctuation()` が HARD）。
  §14 A-0 の「一時コピー上で直す」に従い scratchpad の複製で除去。**原本12本は SHA-256 不変**（作業後も照合済み）。
  除去しても孤立 cite は発生しないことを事前に実測（該当 cite は本文からも参照されていた）。
- 経路の曖昧さを dry-run で解消：**`add_photographer --scaffold` を付けてはいけない**。付けると JA ページが
  先に出来て importer 通常モードが `--force` 要求で止まる。正しい順は
  `add_photographer --apply`（--scaffold なし）→ `import_chatgpt_photographer --slug --ja --en --apply` → `--apply-surfaces`。
- **辞書の穴2件**：`data/photographers-en-ui-terms.json` の `countries` に `チリ` / `アイルランド` が無く、
  larrain・caponigro の EN サイドバーに日本語国名が出る状態だった。2語だけ追加（2026-09-16 の11語追加と同じ扱い）。

### ★ブリーフ誤り2件（Codex がパイロットで止まった原因。両方とも監督側）

[[feedback_codex_stops_means_brief_is_wrong]] の5回目。**Codex の指摘は2件とも正しかった。**

1. **cite 集合の期待値を「JA==EN」と書いたのが誤り。** 正しくは **素材JA==生成JA** と **素材EN==生成EN** の2本だけ。
   0916素材は EN の §SRC が JA より多い（JA 26/24/26/29/22/27 に対し EN 28/29/30/30/30/30）。
   6名とも両方向で一致＝欠落も増加もなし（監督が独立実測）。
2. **`build_photographers_en.py --dry-run` を検証項目に入れたのが誤り。** CLAUDE.md のとおり
   これは EN 描画エンジンの**モジュール**で CLI ではなく、直接実行は常に非0終了する。項目ごと撤回。

- あわせて **EN の未参照 cite は素材由来でサイト標準**と実測して後続ブリーフに明記した
  （**EN写真家ページ 409枚中 79枚が未参照 cite を持つ**）。6名の未参照 cite は**素材原本の集合と完全一致**で、
  生成側は1件も増減させていない。`en_html_sync.py verify` がこの1項目だけ FAIL するのは既知。

### ★監督監査で捕まえた事故4系統（Codex の報告には出ていない）

1. **★Codex がツール出力を公開HTMLへ混入させた**。`movements/ストレート写真.html` に preflight のログ
   46行（WARN・FAIL・`intentional-replacement` 一覧・`preflight: FAILED`）が、他3枚
   （ステージド写真2行 / ストリート写真1行 / フォトジャーナリズム1行）に runbook の
   `＋ サイドバー Photographers に …` 行が本文として書き込まれていた。**合計50行**。
   **`preflight` も `check_content_loss` も検知しない**（タグ開閉が崩れず、カード数も減らないため）。
   捕捉したのは**カード roster 抽出時に巨大な非HTML文字列が混ざったこと**。
   除去後、4枚とも HEAD 比で**削除0行**（件数行1本を除く）＝純粋追加であることを実測。
   → **教訓：横断スクリプト後だけでなく、Codex が手編集した公開HTMLも「非HTML文字列が入っていないか」を見る。**
2. **運動8面の件数表示2系統がどちらも未更新**。運動ページは
   hero の `N PHOTOGRAPHERS` と サイドバーの `Photographers<strong>N</strong>` の**2箇所**を持つ。
   preflight が見るのは**後者だけ**（`check_movement_hero_count`）。HEAD で一致していた6面を
   我々が崩していた（ストレート写真 JA/EN は HEAD から既に1件ずれ＝既存drift）。8面とも実カード数へ統一。
3. **EN年代ページのカード6枚が非標準形**。`en/eras/1950.html` の既存54枚中49枚は
   `data-type` / `data-era` / `data-search` / `data-country` を持つが、**追加6枚は欠落**していた
   （パイロット分は `PHOTOGRAPHER` 表示の旧形、残り5名は属性ごと欠落）。
   ロバート・フランクのカードを正の型として6枚とも作り直し、**54枚全部が `data-search` を持つ**状態にした。
   **JA 年代ページは逆に3枚しか持たないのが標準**なので触っていない。
4. **§REL の張り忘れ2件を同バッチで是正**（§14 D）。
   `bruce-davidson` → ゴードン・パークス（JA裸テキスト→リンク化・EN に対応項目追加）、
   `guy-bourdin` → ヘルムート・ニュートン（同）。**JA はリンク化のみでプレーンテキスト不変**を実測。

### 検証（監督が独立に再実測）

| 見るもの | 実測 |
|---|---|
| cite 集合 素材JA==生成JA / 素材EN==生成EN | **6名とも両方 True** |
| 本文プレーンテキスト 素材==生成（JA/EN） | **12本とも完全一致**（例 bruce JA 5,117字 / EN 10,371字） |
| JSON-LD Person の `name`/`birthDate`/`nationality`/`description`/`url` | **JA/EN とも 6名すべて 5/5** |
| §REL リンク切れ | **0**（href 先を実測） |
| サイドバー検索配線 | 参照実装 `guy-bourdin` と同値（8/3/6）・`check_sidebar_search_wiring()` OK |
| 年代・国・運動の roster | **全ページ removed=0**（純粋追加） |
| sitemap | 988→1000（追加12・削除0・重複0・worktree/backup 0） |
| 凍結EN JSON 3本 | **byte 不変** |
| 素材原本12本 SHA-256 | **不変** |
| `preflight` / `check_content_loss` / `sync_card_counts --check` / `check_photographer_link_integrity` | **全 EXIT 0** |
| 6名の `check_new_photographer` / `check_en_entry` | **全 EXIT 0**・`en_missing` 0 |

- **残WARN（baseline比の新規）は7件**。内訳＝`[EN country …]` 6面（**6面ともスコープ再生成で SHA-256 byte 一致を実測＝偽陽性確定**）
  ＋下の「Daisuke 判断待ち」1件。`movements/ピクトリアリズム.html` の drift は**baseline から存在**する既存分。
- `en/eras/1950.html` の `<div>` 開閉差2は **HEAD から同じ差2**＝既存（我々は増やしていない）。

### ★Daisuke 判断待ち1件 — チリの国ページ

`sergio-larrain`（nationality=`CL`）は **`data/country-pages.json` の33ヶ国に該当が無く、国ページに載らない**。
preflight が `どの国別ページ config にも一致しない nationality 1件` を **WARN（非ブロック）**で出す。

- 国ページを持たない国コードは他に10件（LU/SK/LT/VN/NG/IR/LB/MA/KE/AR＝12名）あり**それ自体は既存標準**だが、
  それらは全員**もう一方の国籍が国ページを持つ**ため、この WARN は出ない。
  **「どの国ページにも載らない写真家」はラライン がサイト初。**
- `check_taxonomy_presence()` は country-pages.json にある国だけを見るので **HARD にはならない**。
- 選択肢は (a) このまま（WARN 常設）/ (b) `chile` を国ページに追加（JA/EN の lead 文が要る＝サイトの守備範囲の判断）。
  **どちらもこのバッチの範囲外なので未実施。**

### Codex 実測（トークン）

| セッション | 消費 | 停止 |
|---|---:|---|
| パイロット1名 | 120,851 | 2件報告して停止（上記ブリーフ誤り2件） |
| 残り5名 | **156,206 ＝ 31,241 / 名** | **0回** |
| 合計（6名） | 277,057 ＝ 46,176 / 名 | |

**比較（新規セッション1本あたりの トークン/名）：0909 = 46,462 / 0915 = 61,413 / 今回 = 31,241。**
0915比 **−49%**。効いたのは (a) `gpt-5.6-sol` low、(b) 経路と taxonomy を監督が dry-run で確定してから渡したこと、
(c) パイロットで判明したブリーフ誤り2件を後続ブリーフへ明記したこと（停止0回）。
**ただし監督側の監査工数は増えている**（上の事故4系統はすべて Codex の報告に出ていない）。

- **wall-time**：（Daisuke記入）

## 2026-09-16 — `annie-leibovitz` 0915 素材で再更新（種別=update・**移行後の実素材 update 初回＝§13.10 A**・Opus監督 / Codex実装）

- **範囲**：`photographers/annie-leibovitz.html` / `en/photographers/annie-leibovitz.html` の2枚だけ。
  新規追加ではないので card-data・cards-archive・archive・eras・countries・movements・sitemap・星bin は変更0。
  `data/` 差分0（凍結EN JSON 3本に一度も触っていない）。wall-time は Daisuke 記入。
- **★`docs/en-html-canon-migration.md` §13.10 の A（6項目）を実素材で通過＝update 側の初回扱いも終了。**
  これで §13.10 は A（update）・B（new・2026-09-16 の0915パイロットで完了）とも消化済み。次回から通常運用でよい。
- **2026-09-14 に同ページを更新した直後の再更新**（Daisuke 確認済み）。0915 素材は本文・出典とも上積み版。

### §13.10 A の実測

| # | 見るもの | 実測 |
|---|---|---|
| 1 | `en_html_sync.py verify annie-leibovitz` | **10/10 OK**（cite集合 JA47==EN47・dangling0・未参照cite0・節ラベル対称・JAパス0・CJK0・GA・h3 15/15・div 130/130・section 一致）|
| 2 | JSON を1度も開いていない | `git diff --name-only` に `data/` **0件**。凍結3本の `git status` も0 |
| 3 | JA §REF と EN §REF の href 集合 | **一致（20/20・差0）**。UL は JA/EN とも1本 |
| 4 | §REL の EN 一言（台帳 `en_rel_blurb_missing`） | **該当なし**（22ページのリストに annie-leibovitz は無い）＝ついで作業は発生せず |
| 5 | `check_en_entry.py` / `check_new_photographer.py` | ともに **EXIT 0** |
| 6 | `preflight.py` | **EXIT 0・ベースラインと出力がバイト一致**（新規 HARD/WARN 0） |

- 終了時チェック：JA 408枚 / EN 424枚の sha256 を取り直し、**差分は対象2枚のみ**。
  素材原本2本の sha256 は作業前後で不変。`check_content_loss.py` EXIT 0。

### フィデリティ（`--update-existing` の D 出力＋監督の独立実測）

| 項目 | 適用前 | 適用後 |
|---|---:|---:|
| 本文（§01〜§03 の body） | 9,969 字 | 12,745 字 |
| unique 出典（`.ph-cite`） | 42 | 47 |
| sup-ref | 60 | 68 |
| dangling sup-ref | 0 | 0 |
| §REL | 5 | 5（同一5項目・一言だけ素材へ差し替え） |
| §WORKS | 5 URL | 5 URL（集合同一） |
| §REF further-links | 16 | **20**（JA/EN とも1 UL） |

### 手作業点3（すべて着手前または監査で捕捉）

1. **未知class `citation-end` 68件**（JA/EN 素材とも）。`<span class="citation-end">本文+sup-ref</span>` で
   引用記号の行頭孤立を防ぐための素材独自クラス。**サイト全体で使用0・CSS定義0**なので preflight の
   orphan-class が HARD で止まる。監督判断で **span をアンラップして中身は残す**（CSS は足さない）。
   素材原本は書き換えず、scratchpad の一時コピー上で正規化した。処理後 JA/EN とも citation-end 0・
   sup-ref 68・ph-cite 47 で対称。
2. **素材が §REF「関連データベース・アーカイブ」を 16本→3本に落とす**（[[feedback_update_drops_ref_and_ja_rel]]・
   2026-09-14 に同ページで16本欠落した既知の穴の再発）。backup の16本を全部残し、素材の3本
   （Vanity Fair 3本）を追記して **UL 1本に統合**。dedup 後 19本。
3. **★素材にない §SRC 1本が静かに消失していた**＝`https://www.brooklynmuseum.org/exhibitions/annie_leibovitz`
   （旧 cite-14 / Brooklyn Museum — *A Photographer's Life, 1990–2005*）。新素材に対応物が無く、
   §SRC 42→47 と**総数が増えているため件数ベースでは見えない**。
   **`check_content_loss.py` も `preflight.py` も無反応**（実測）。Codex の報告にも出ていない。
   監督が backup と新ページの**外部URL集合を差分して捕捉**し、§REF further-links へ復元した（→20本）。
   復元後は JA/EN とも **外部URL の消失0**。
   - **教訓**：update の消失検知は「§SRC の件数」でも「further-links の件数」でもなく、
     **ページ全体の外部URL集合を backup と差分する**のが確実。出典が増えている update ほど
     個別の脱落が埋もれる。§SRC から §REF へ移っただけの3本（Vanity Fair）と、
     行き場を失った1本を、この差分だけが区別できた。

### 経路（移行後の update はこうなる）

- **JA**：`--update-existing --prepare` → `--update-existing --apply --force`。
  carry-forward は JSON-LD description / birthDate / sameAs / Period / description。
- **EN**：**ビルダーも正本JSONも使わない。** 今回は EN 素材があるので翻訳は不要で、
  `en_html_sync.py extract`（新JAから）→ EN素材から同形の JSON を組む → `check-translation` PASS →
  `inject` の順。`inject` が触らない §REF / §REL / §WORKS / Amazon は HTML を直接編集した。
- **EN 素材の §REL href は JA パス**（`/photographers/…`・`/movements/フォトジャーナリズム.html`）という
  既知の抽出バグ。**採用せず既存EN の `/en/…` を維持**し、一言解説だけ差し替えた。
- **EN の Amazon 3本は既存維持**（`4um2FWM` / `4dhREQo` / `3Rcch7T`）。EN 素材は JA と同じ ASIN を
  持ち込んでいたが、「既存があれば既存維持」の常設ルールどおり不採用。JA 3本は素材＝既存で同値。
- **副次的に直ったもの**：JA の `meta description` に混入していた `*37`（lead 由来の自動充填が
  sup-ref 記号ごと拾っていた）が、素材の meta description 採用で解消。og:description / twitter:description も同時に是正。

### Codex 実測

- **1セッション・停止0回で完走。消費 91,611 トークン**（exec 回数は10回台）。
  キックオフに `docs/` 読み禁止（`AGENTS.md` のみ許可）・素の `git diff` 禁止・既知WARN一覧・
  期待値の表・停止ポリシーを入れた（spec §14 A-1b-6 / A-1c）。
  **update 1名の新規セッションあたり 91,611 トークン**が今後の比較用ベースライン。
- **codex MCP は CONNECTION_CLOSED**（`~/.codex/config.toml` に `model = "gpt-5.6-sol"` が戻っていた）。
  Daisuke の設定は触らず、最小 `CODEX_HOME=~/.codex-cli` の CLI で回避した（[[reference_codex_config_agents_key_breaks_cli]]）。
- **Codex の報告で1点ずれ**：「SEO要素は backup と同数」の内訳に EN `data-nosnippet 8`（実測7）と
  書いていた。backup も7なので実害は無いが、**報告値は監督が独立に数え直す**運用が正しい。
  上の手作業点3を捕まえたのも同じ独立実測。

- **バックアップ**：`-backup.html` 2枚は、原本が HEAD と sha256 一致することを機械照合してから削除した。

## 2026-09-16 — 生成物サーフェスの手編集検知ガード（種別=engine・Opus実装）

`docs/post-migration-cleanup-plan.md` §13.1 の保留を Daisuke 指示で着手（「推奨案で」）。
**EN アーカイブ `en/archive.html` と国別 JA/EN は出力HTMLが正本ではない**のに上書き拒否ガードが無く、
絶対禁止4番を規律だけで守っていた（＝直したつもりの修正が次の再生成で黙って戻る）。

- **実装**：`scripts/preflight.py` の `check_generated_surface_drift()`。生成器3本を `--dry-run` で回し
  **would-change / would-create** を読む＝**正本から再生成した結果と実ファイルの突き合わせ**。
  touched/untouched 方式で、**今回触った生成物のずれは HARD**（手編集の疑い）、**触っていない分は WARN**
  （再生成忘れ・既存ドリフト）。dry-run が落ちたら「未検査」を WARN で出す。
- **着手前の実測（§13.1 の指示どおり）**：ドリフト **0枚**（EN アーカイブ1 + 国別JA 33 + 国別EN 62＝96面一致）。
  各 dry-run は 0.25 秒で、全件突き合わせでも実用範囲だと確認してから全面採用した。
- **受け入れテスト3通り**：①`countries/austria.html` と `en/archive.html` を手編集 → **HARD・EXIT 1**
  ②`data/country-pages.json` だけ直して再生成を忘れた → **WARN のみ（ブロックしない）**
  ③正本を直して `--country austria` で再生成 → **EXIT 0**。テスト後は全ファイルを復元し、
  `git status` は `scripts/preflight.py` だけ。
- **コスト**：preflight **34.3 秒 → 36.1 秒（+1.8 秒）**。
- **保留（判断待ち）**：既存の `[EN country <slug>] / [EN archive] 生成物を直接編集した疑い` WARN は
  写真家追加のたびに構造的な偽陽性を出す（§14 A-4）。今回の検査が同じ面をより正確に見るため**落とせる**が、
  `[EN archive]` に真陽性の前例（2026-08-31）があるため未実施。
- **あわせて積みタスク化**：`renumber_eyebrow()` / `delink_missing()` の撤去は
  **次に importer を触るとき一緒に**（§13.2b。単独セッションは組まない）。
- **wall-time**：（Daisuke記入）

## 2026-09-16 — EN Channel 未訳の辞書穴を塞ぐ＋既存EN 11枚を英語化＋`process_ja()` 撤去（種別=other+engine・Opus実装）

engine 修正 `e4cf03900` の残（判断待ち3件）に対する Daisuke 指示＝「①は足す ②も修正 ③本当に必要なくなったら撤去」。

- **①辞書の穴**：`data/photographers-en-ui-terms.json` に11語追加（+14/−3行・並びは既存維持）。
  `terms` に `フォトジャーナリズム`→Photojournalism / `カラー写真`→Color photography（87語中に `ストリート写真`・`モダニズム`・`社会ドキュメンタリー`・`報道写真` は既にあり、単なる穴だった）。
  `channels` に8語（`表象を批判的に読む写真`→Reading representation critically / `現場を報じる写真`→Reporting from the scene / `身体と光を構成する写真`→Composing body and light / `画像を切断し再構成する写真`→Cutting and recomposing the image / `探検を記録する写真`→Recording exploration / `形態を明晰に見る写真`→Seeing form clearly / `形態を比較する写真`→Comparing forms / `ファッション写真`→Fashion photography）。`works_labels` に `Bunkamura - 展覧会構成`→Bunkamura - Exhibition structure。
- **②既存EN 11枚**：hero の `Channel<strong>` に日本語が出ていたページを、上の辞書が生成する文字列そのものへ書き換えた（HTML が正本なので直接編集）。
  内訳＝接頭句が未訳 8枚（edward-s-curtis / erich-salomon / frantisek-drtikol / hannah-hoch / herbert-ponting / imogen-cunningham / karl-blossfeldt / richard-avedon）、ジャンル語が未訳 3枚（elliott-erwitt=フォトジャーナリズム、ernst-haas・saul-leiter=カラー写真）。saul-leiter は作品ラベル1件も英語化。
  **実測：11枚とも変わったのは当該語句だけ（HEAD 比でプレーンテキスト差分は置換1〜2件のみ）・href 集合は全枚不変。** EN写真家ページ全体で hero Channel の日本語は **0件**。
- **★死角だった理由（engine 修正）**：`build_photographers_en.repl_channel()` は `A · B` 形式のとき **接頭句 A が `channels` に無くても WARN を出さず JA のまま通していた**（B 側だけ `untranslated term` を出す）。ここに接頭句用の WARN を追加。これで同じ穴は次から WARN で見える。
- **③`process_ja()` 撤去**：入口1本化で参照ゼロになったことをリポジトリ全体 grep で確認して削除（コメントで撤去理由と `git show e4cf03900^:` の参照先を残した）。
  **付随して `renumber_eyebrow()` / `delink_missing()` が未参照になった**。撤去は別判断＝`delink_missing` は「JA 素材の壊れた内部リンクを自動 de-link する」機能で、scaffold-inject 経路には無い（現状は `check_photographer_link_integrity.py` と preflight が後段で受ける）。**入れ直すと EN 未作成時に言語トグルまで de-link する旧挙動が復活するため、安易に配線しない。**
- **検証**：既存テスト3本 PASS、`preflight` / `check_content_loss` / `check_photographer_link_integrity` / `sync_card_counts --check` EXIT 0、11枚の `check_en_entry` OK、通常モード dry-run 正常（`spec` 表示・`[render-en] dangling=0 / works-cjk=0 / ga=2 / sec=4`）。
  0915の3名（eve-arnold / inge-morath / marc-riboud）を再生成すると Channel が `Issues in photo history · Photojournalism` になり、**手補完が不要になったことを実測**。
- **wall-time**：（Daisuke記入）

## 2026-09-16 — importer の欠落3件を engine 修正＋新規追加の入口を1本化（種別=engine・Opus監督 / Codex実装）

0915バッチで**毎名手で補っていた4種**を engine 側へ入れた。Daisuke 指示（2026-09-16）＝「importer 直しましょう。書式ずれも importer で正規化。3（docs の入口）は矛盾ないように」。

- **修正1（JA title）**：`add_photographer._patch_head_and_header()` が spec の `title` を見ず常に `nameJa｜tags[:2]｜写真の座標` を組んでいた → `spec.get("title")` 優先（無ければ従来の導出＝後方互換）。
- **修正2（JA head）**：`_scaffold_jsonld()` に `spec["meta_description"]` があるときだけ Person `description` を入れる。`og:image` が無ければ既定画像を og:url 直後に1行追加。**既存JA 395枚は og:image 無しが標準なので一括追加はしない**（新規生成時だけ）。
- **修正3（§REL 書式ずれ・1箇所で3系統直る）**：原因は `_parse_rel_item()`。アンカーありの分岐で `name` にアンカーテキスト全体を入れており、0915素材の `<li><a>名前 — 一言</a></li>` では一言まで name に入り `reason` が空になっていた。`reason` が空のときだけ既存 `_split_rel_separator()` で分割。これで JA §REL・EN `site_directory_html`・`related_annotations`（＝`page_alignment` の `have` 判定）が同時に直る。**アンカー外に一言がある従来素材と人名内ハイフン（`Cartier-Bresson`）は非退行をユニットで固定。**
- **修正4（EN Person JSON-LD）**：`_en_head_complete()` が `_fb_jsonld()` にページ title を渡し Person.name がページ title になっていた。renderer 側に閉じて Person ノードを組み直す（name=素材EN hero 名／alternateName=EN bundle `name_ja` 無ければJAページの Person `name`／nationality=EN素材 entry-meta Country／description=meta_description／url=canonical／生没年）。**凍結JSON・`build_photographers_en.py` は不変。**
- **修正5（入口の1本化）**：通常モード（`--slug` + `--ja`）が `process_ja()` で**素材HTMLを素通しで書く**経路だったのを scaffold-inject へ寄せた。`--spec` 省略時は `scripts/<slug>-spec.json` を探索し、**spec が無ければ書き込まず EXIT 2**。`--force`／既存EN拒否／dry-run の契約は不変。docs 4ファイル（`CLAUDE.md` マトリクスと EN手順表・`next-photographer-batch.md` §3・`en-html-canon-migration.md` §13.10 B・`generators-and-guards.md` 新規フロー）を同じ入口へ統一。
- **受け入れテスト（監督が独立に実測）**：0915の6名を素材から再生成し HEAD と比較 → **`guy-bourdin` は JA/EN とも byte 一致**。残差は (a) 人手で足した本文・§RELリンク（素材にリンクが無い項目＝card-data 参照が要る人手作業）、(b) EN Channel の未訳語のみ。**修正1〜4の対象（title 3タグ・og:image・JA Person description・EN Person 4キー・§REL 区切り）は6名すべて再生成だけで一致**。
- **検証**：既存テスト3本 PASS（`test_importer_scaffold_inject` / `test_render_en_roundtrip` / `test_build_en_chip_translation`）、`preflight` / `check_content_loss` EXIT 0、**公開HTML 1,094枚 sha256 完全一致**（`git status` に公開HTMLが出ない）、spec 欠落で EXIT 2・書込0、`add_photographer` dry-run の重複ガード発火。
- **★残（判断待ち）**：①**EN hero Channel の未訳**は `data/photographers-en-ui-terms.json` の `terms` に `フォトジャーナリズム` が無いのが原因（87語中に `ストリート写真` / `モダニズム` / `ファッション写真` / `社会ドキュメンタリー` / `報道写真` はある＝単なる穴）。**「辞書を変更しない」既存指示があるため未着手**。`カラー写真` も同様に無い。②この穴の既存被害＝**EN写真家ページ 11枚の Channel に日本語が出ている**（`Issues in photo history · カラー写真` 2枚、`フォトジャーナリズム` 1枚、残り8枚は `身体と光を構成する写真` 等の JA フレーズ）。今回のバッチ対象外で未修正。③`process_ja()` が通常モードから外れて**未参照**になった（テストからも呼ばれていない）。撤去するかは別途判断。
- **Codex トークン**：blended 120,193（出力 19,141）。停止0回・9分。
- **wall-time**：（Daisuke記入）

## 2026-09-16 — 0915バッチ移行後の実素材 初回 `yasuhiro-ishimoto`（idx 403・種別=new・Opus監督 / Codex実装）

- **範囲**：JA/ENリーフ各1、card-data・supplement・星bin、archive/card/index、1950年代JA/EN、Japan/United States JA/EN、spec、本ログ。公開HTML 14面（リーフ2＋従属面12）。運動・sitemap・既存ページの裸テキストは未変更。commit / pushなし。
- **手作業点 / bug / engine**：5系統。①確定taxonomyと素材からspec・短縮lede・根拠2件を作成、②JAの素材title・Person description・既定og:image補完、③新規ページ内の実在人物リンク4件と§REL 4件をJA/EN対称化（アーロン・シスキンドは素材カナを維持してcard-data slugへ）、④EN Person JSON-LDのnameと不足4キーを素材/taxonomyで補完、⑤EN年代カード1枚と件数表示を手貼り。実素材で発見したengine差2件＝JA rendererがspec `title` をheadへ反映せずtaxonomy由来titleになった／EN rendererがPerson.nameへページtitleを入れ、`alternateName`・`nationality`・`description`・`url`を欠落。engine/CSS変更0、発火したengine改良0。
- **§13.10 B / フィデリティ**：B#1・#2は監督確認済み。render-enはdry/applyともEXIT 0、`dangling=0 / works-cjk=0 / ga=2 / sec=4 / cite=23 / supref=34 / warnings=1`（warningは作品ラベル統計、head fallback 0）。head各要素1、sync 10/10 OK、en_missing 0。JA/ENとも本文4節・h3 9・cite集合23・sup-ref 34で差0、§RELリンク4/4・切れ0。ブリーフのJA cite期待46はJA/EN合算値で、素材JA単体23と生成23が一致したため監督確認後に続行。
- **検証 / WARN / ボトルネック**：`check_en_entry` / `check_new_photographer` / `check_content_loss` / `preflight` / `sync_card_counts --check` / `check_photographer_link_integrity` はEXIT 0。Personキー欠落0、div JA95/95・EN142/142、section各9/9、壊れclass・review・prep-block 0、検索runtime 1/1・固定ID 0。素材12本SHA-256一致、`data/archive/*.json`変更0。残WARNはEN `@graph` 無し（Christer同形の独立3 JSON-LD）、既存takeji-iwamiyaの新slugリンク候補、EN国別2面の直接編集疑い（スコープ再生成後SHA-256一致）、既存movement drift/tag/stale宣言。ボトルネックはEN年代手貼りとJA/EN head手補完。
- **監督（Opus）の後追い是正と発見**：①**入口を変更**＝`next-photographer-batch.md` §3 の通常モード `--ja --en --apply` は `process_ja` で**素材HTMLをほぼ素通しで書く**（dry-run で hero 眉 `§ None` のまま）ため CLAUDE.md「素材構造を流用しない」と衝突。0909〜0912 と同じ **JA=`--render-ja --spec`（scaffold-inject）→ EN=`--render-en --apply`** で通した（B#2 は通常モード dry-run で EXIT 0 を確認済み）。②**★素材の §REL 書式ずれ**＝0915素材は `<li><a href>名前 — 一言</a></li>`（リンクが一言まで包む）。renderer はそのまま通し区切りを ` - ` に変える。**この形だと `sync_en_rel_annotations.page_alignment()` が全項目 `need` と判定し、台帳 `en_rel_blurb_missing` を新規だけで4件増やす**（実測）。preflight は検知しない。テキスト・href 不変を assert する正規化スクリプト（scratchpad `normalize_rel.py`）で標準形 `<a>名前</a> ― 一言`（EN ` &mdash; `）へ直し4件 `have` を実測。残り5名にも適用。③Codex 停止2回はいずれも監督側（カナ表記揺れの扱い未指定／cite 期待値 46 が JA/EN 合算値だった）。常設ルール化して後続ブリーフに入れた。
- **Codex トークン**（`codex exec --json` の turn.completed 合算・blended＝非cache入力＋出力）：3ターン（停止→再開×2）で 329,014（入力 7,454,481 うち cache 7,177,792 / 出力 53,225）。**再開のたびに文脈を読み直すので停止1回の費用が大きい**。
- **wall-time**：（Daisuke記入）

## 2026-09-16 — 0915バッチ 残り5名（idx 404–408・種別=new×5・Opus監督 / Codex実装）

- **範囲**：`eve-arnold` / `guy-bourdin` / `inge-morath` / `marc-riboud` / `shigeichi-nagano`。パイロットで確定した経路（spec→`add_photographer --apply --scaffold`→`--render-ja --spec`→`--render-en --apply`→head手補完→§REL正規化→`--apply-surfaces`→EN年代手貼り）を新規 Codex セッション1本で通した。Codex 停止0回・約20分。国：united-states / united-kingdom / france / austria / japan の JA/EN、年代 1950 JA/EN（43→48）。`FRANCE_EXPECTED_IDS` に `guy-bourdin` / `marc-riboud` を実カード順で追加。commit / push なし。
- **手作業点 / bug / engine**：spec 5、JA head 5（title 3系統・og:image・Person description/生没年）、EN Person 5（name・alternateName・nationality・description・url。初回補完が WebPage 側へ当たったのを Codex が構造監査で検出し是正）、§REL JA/EN 各5、EN年代カード5、France 定数2、EN Channel 3（renderer が日本語のまま残した `フォトジャーナリズム` を `Photojournalism` へ）、EN §REL の木村伊兵衛リンクを実在 `ihei-kimura.html` へ（JA は `jp-木村伊兵衛`）。engine/CSS 変更0。**`--apply-surfaces` は EN年代で builder を呼ばず「手作業」と表示するだけ（REFUSED 0件）**＝パイロット時の記述と挙動が違う点に注意。
- **§13.10 B（5名とも）**：`dangling=0 / works-cjk=0 / ga=2 / sec=4`、head fallback 0、EN head 各要素1、sync verify 10/10、en_missing 0。cite ID 集合は**素材JA＝生成JA＝生成EN**（24/23/25/28/25）、本文文字数は素材と完全一致。§REL EN 一言は全項目 `have`、内部リンク切れ0。6名同士の相互リンク（アーノルド⇔モラス、長野→石元）も対称。
- **監督の独立監査**：上記を監督が別スクリプトで再実測し一致。素材12本 SHA-256 一致、`data/archive/*.json` byte 不変、既存 EN 写真家ページの変更0（フェーズ3の6枚を除く）。
- **Codex トークン**：新規セッション1本で blended 307,065（入力 6,571,652 うち cache 6,308,352 / 出力 43,765）＝ **61,413 / 名**。0909 ベースライン 46,462/名比 +32%。**ただし 0909 の値が同じ定義（blended）かは rollout が残っておらず未確認**。新規追加は全サーフェス投入と head 手補完があり、1名あたりの手数が 0909 と揃っていない点も比較を濁す。Codex 枠は終了時点で 5h 53% / 週 73%。
- **wall-time**：（Daisuke記入）

## 2026-09-16 — 0915バッチ フェーズ3（運動ページ・sitemap・既存ページの裸テキストのリンク化）

- **運動**：JA/EN 各4面へ計6枚を最小差分挿入（モダニズム 17→18 / フォトジャーナリズム 18→21 / シュルレアリスム 5→6 / ストリート写真 19→20、JA=EN）。既存カード byte 一致。`build_taxonomy_en.py` 未使用。シュルレアリスムの上部件数表示は旧値「2」が実カード5枚とずれていたので実数6へ統一。
- **sitemap**：`sitemap.xml` / `sitemap-full.xml` とも loc 976→988（unquote 後 追加12・削除0・重複0・`-backup` 0）。
- **裸テキストのリンク化（既存12面）**：takeji-iwamiya / tokuko-ushioda / hiroshi-hamaya / takeyoshi-tanuma →石元泰博、anuschka-blommers-niels-schumm / viviane-sassen →ギイ・ブルダン。本文は各ページ初出1件、JA §REL 裸項目2件は名前のみリンク、EN §REL に対応項目を2件追加（一言は JA の訳のみ）。**監督が HEAD 比で実測：タグを剥がしたプレーンテキストは EN §REL 追加2件以外の全12面で完全一致、href の削除0**。監督是正1件＝anuschka の JA §REL は「ギイ・ブルダン／ヘルムート・ニュートン ― …先行者」の併記項目なので、Codex の EN 訳（Bourdin 単独）を `Guy Bourdin &mdash; With Helmut Newton, a predecessor who…` へ直した（`/ Helmut Newton` をリンク直後に置くと `page_alignment` が `need` に落ちるのを実測したため一言側へ入れた）。`takeji-iwamiya → 石元泰博` のリンク張り忘れ WARN は解消。
- **最終検証**：`check_content_loss` / `preflight` / `sync_card_counts --check` / `check_photographer_link_integrity` EXIT 0。作業前ベースラインからの新規 WARN は6件＝`[EN country …]` 5面（スコープ再生成で byte 一致を実測＝偽陽性）＋`本文の書き換えの疑い`（リンク挿入のみ・プレーンテキスト不変を実測）。`link_country_keywords.py` 未実行。
- **Codex トークン**：blended 138,337（出力 24,396）。
- **§13.10 の初回扱い**：新規追加経路は実素材で通過＝**終了**。ただし renderer の欠落2件（JA title 非伝播／EN Person JSON-LD）と素材 §REL 書式ずれは手補完のまま（engine 修正するかは Daisuke 判断待ち）。
- **push**：`cfa465d47`（58ファイル＝変更46＋新規12。`scripts/*-spec.json` は従来どおり非追跡）。push前チェック `git pull`（up to date）/ `check_content_loss` / `preflight` / `sync_card_counts --check` / `check_photographer_link_integrity` / 6名の `check_en_entry`・`check_new_photographer` 全 EXIT 0。pre-push フック通過。本番で新規ページ 200 を確認。
- **IndexNow**：①`--since 'origin/main@{1}'` 43 URL（トップ2件は既知どおり skip）②`--urls` でトップ `/`・`/en/` と JA 運動4面（percent-encode）＝6 URL。いずれも HTTP 200。
- **wall-time**：（Daisuke記入）

## 2026-09-12 — 0912素材パイロット `christer-stromholm`（idx 396・種別=new・Opus監督 / Codex実装）

- **範囲**：JA/ENリーフ各1、EN正本、card-data・supplement・星bin、archive/card/index、1950年代JA/EN、France/Sweden JA/EN、spec、France guard、本ログ。計20ファイル。commit / pushなし。
- **手作業点 / bug / engine**：3系統。①素材と確定taxonomyからspec作成、②`FRANCE_EXPECTED_IDS`へ実カード順で追記、③JA/EN Person JSON-LD descriptionと既定og:image補完。bug 2件＝キックオフの`--render-ja /dev/stdout`が現行CLIでは素材パス扱いとなる引数例不一致、France guardの初回挿入位置が実カード順と不一致。engine/CSS変更0。
- **フィデリティ / 検証**：JA/ENとも本文4節、§WORKS/REL/REF/SRC各1、出典33/33、§RELリンク3/3・切れ0、div/section開閉一致、実DOMのprep-block 0、検索runtime解決形1/1・旧固定JS文字列0。EN正本pages 408→409、追加キーは`christer-stromholm.html`のみ、既存キー変更0、`_meta`不変。素材SHA-256前後一致。`check_new_photographer` / `check_en_entry` / builder dry-run / `sync_card_counts --check` / `check_content_loss` / `preflight`はexit 0、builder SKIPPED 0。
- **WARN / ボトルネック**：写真集なしは素材どおり。分類面直接編集疑い3件はスコープ生成物。新規存在により既存`anders-petersen` §RELの裸テキストがリンク候補化したWARN 1件は、既存ページ変更禁止のため未変更・監督判断待ち。ボトルネックはJSON-LD/OG不可視要素の手補完。
- **wall-time**：0912バッチ全体で60分（Daisuke実測。パイロット／残り5名／フェーズ3の合算）

## 2026-09-12 — 0912素材の残り5名追加（idx 397–401・種別=new×5・Opus監督 / Codex実装）

- **範囲**：`david-goldblatt` / `elliott-erwitt` / `roy-decarava` / `saul-leiter` / `vivian-maier`。各名を spec→card/star/scaffold→JA render→EN dry-run/apply→EN build→surface apply の順で完了。公開HTML 25面（リーフJA/EN 10、archive/card/index 5、国JA/EN 6、年代JA/EN 4）、対象spec 5、共通正本・データ・guard・本ログを更新。commit / pushなし。
- **手作業点 / bug / engine**：4系統。①確定taxonomyと素材からspec 5件作成、②JA/EN Person JSON-LDのdescription・birthDate・deathDateと既定og:image補完、③`FRANCE_EXPECTED_IDS`へ `elliott-erwitt` / `vivian-maier` を実カード順で追記、④自動追加された作品UI語1件を「辞書へ足さない」指示に従い除去。新規bug 0、engine/CSS変更0。
- **フィデリティ / 検証**：全名JA/ENとも本文4節、§WORKS/REL/REF/SRC各1、出典は順に37/37・37/37・37/37・38/38・35/35（計184/184）。§RELリンク切れ0、実在ページの裸テキスト残り0、div/section開閉一致、実DOM prep-block 0、検索runtime固定id文字列0。EN正本pages 409→414、追加キーは対象5slugのみ、既存キー変更0、`_meta`不変。素材10枚SHA-256前後一致。各check / builder dry-run、`sync_card_counts --check`、`check_content_loss`、`preflight`はexit 0、builder SKIPPED 0。
- **WARN / ボトルネック**：写真集なしは素材どおり。`elliott-erwitt` / `saul-leiter` のEN builderはChannel内の未訳語（フォトジャーナリズム / カラー写真）をWARNするが、分類辞書を変更しない指示に従い残置。`@graph` / BreadcrumbList欠落・本文内リンクなし、分類面直接編集疑い、既存§RELリンク候補4件、既存movement hero drift・非前方一致・stale宣言は既知または対象外。ボトルネックは5名分のJSON-LD/OG不可視要素の手補完。
- **wall-time**：0912バッチ全体で60分（Daisuke実測。パイロット／残り5名／フェーズ3の合算）

## 2026-09-12 — 0912バッチ フェーズ3（運動面・sitemap・裸参照リンク化）

- **種別**：other。wall-time は0912バッチ全体で60分（Daisuke実測）。commit / push は0912バッチ一括（下記）。
- **範囲と実測**：sitemap 962→974 loc（追加12・削除0）。運動カードは JA/EN 各6面へ計20枚追加し、同一運動の両言語件数を 19 / 22 / 18 / 17 / 41 / 5 に同期。既存カード変更0。運動件数の派生表示を `card-data.json` と archive 4面へ同期。
- **裸参照リンク**：JA 本文13本＋§REL 4本、EN本文13本＋§REL 4本を追加。EN写真家12ページは正本JSONからslug別再生成し、ENカラー写真面のみ直接編集。`james-van-der-zee` は既存正本に `site_directory_html` が無く annotation 単独では描画されないため、Roy DeCarava 1件の最小ディレクトリを補完。
- **手作業点 / ボトルネック**：運動12面へのカード挿入、本文・関連欄の裸参照17組、EN正本のnested `sections[].body_html` 更新。運動ENビルダーは既知のlede退行を避け未実行。フィデリティ差分はリンクタグと James の指定解説以外0。engine改良なし。
- **監督（Opus）の後追い是正**：EN §REL に JA と同じリンク項目が出ていない4ページを実測で検出し、正本 `data/photographers-en-content.json` の `site_directory_html` へ1件ずつ追記して再生成した（`anders-petersen`←`christer-stromholm` / `ernst-haas`←`saul-leiter` / `zwelethu-mthethwa`←`david-goldblatt` / `james-van-der-zee`←`gordon-parks`）。**`related_annotations` だけを足しても §REL には出ない**（リンクの実体は `site_directory_html`）。`gordon-parks` は JA 側も一言解説が無かったため JA/EN そろえて追記。是正後、対象16ページで「JAにあってENに無いリンク項目」は0。
- **監督（Opus）の独立監査**：本文量は6名とも素材比 −0.5〜0.8%（見出し正規化分のみ）で、出典数と本文からの参照数は JA=EN で完全一致。sitemap は `sitemap.xml` / `sitemap-full.xml` とも 962→974（追加12・削除0・禁止URL 0）。素材12枚の SHA-256 は作業前後で不変。`link_country_keywords.py` 実行後の対象外巻き込みは残滓0。`check_content_loss.py` / `preflight.py` / `sync_card_counts.py --check` / `check_photographer_link_integrity.py` は全て EXIT 0。
- **今回触らなかった既存の掲載漏れ**：運動ページに tag 上は該当するが未掲載の既存分が10件ある（`boris-mikhailov` / `martin-munkacsi` / `ilse-bing` / `alec-soth` / `john-benjamin-stone` / `jp-中山岩太` / `jp-安井仲治` / `jp-冨重利平` / `jp-亀井茲明` / `jp-鳥居龍蔵`）。今回のバッチ対象外として据え置いた。
- **バックアップ掃除（Daisuke指示・2026-09-12）**：過去バッチが残していた未追跡の `*-backup.*` 109ファイル（11.2MB・HTML106 / json1 / js1 / bin1）を削除した。削除前に**全109件について元ファイルが git 追跡下に実在すること**を機械照合してから実行（`risky=0`）。追跡ファイルの削除は0件。`scripts/*-spec.json` 299件は backup ではなく `--update-existing --prepare` が再利用する作業入力のため**残置**（従来から git 非追跡）。
- **push**：`50f4d2e84`（69ファイル＝変更57＋新規12。`scripts/*-spec.json` 299件は従来どおり非追跡で stage せず）。push前チェックは `git pull origin main`（Already up to date）/ `check_content_loss.py` / `preflight.py` / `sync_card_counts.py --check` / `check_photographer_link_integrity.py` が全て EXIT 0。pre-push フックの preflight も通過。`origin/main` 比で 3,003 insertions / 208 deletions。
- **push前の独立実測**：変更した写真家ページ20枚のうち、タグを剥がしたプレーンテキストが変わったのは意図した5枚のみ（EN anders-petersen +117 / EN ernst-haas +149 / EN james-van-der-zee +288 / EN zwelethu-mthethwa +158 / JA james-van-der-zee +86。いずれも §REL のリンクと一言解説の追加分）。残り15枚は完全一致。
- **IndexNow**：2本に分けて送信し、いずれも HTTP 200。①`--since 'origin/main@{1}'` で53 URL。②`--urls` で8 URL（トップ `/` と `/en/`、および JA 運動6面）。**②が必要な理由＝`--since` はトップの更新を拾わず、さらに JA 運動ページの非ASCIIパスも取りこぼす**（今回の実測で運動は EN 6面だけが①に含まれ JA 6面は0件だった）。JA 運動 URL は `urllib.parse.quote` で percent-encode して渡す。
- **残WARN（既知・停止不要）**：`本文の書き換えの疑い`（リンク挿入した6ページ。プレーンテキスト不変を実測済み）、`[SEO en/photographers/james-van-der-zee.html] data-nosnippet 9→8`（`In preparation` プレースホルダの実コンテンツ置換）、`stale intentional-replacement 宣言`群（baseline 既存）。


## 2026-09-09 — 0909素材パイロット `karl-blossfeldt`（idx 370・種別=new・Opus監督 / Codex実装）

- **範囲**：フェーズ1の new×1 のみ。JA/EN素材の本文・thesis・作品リンク・出典・メタを scaffold-inject し、ENは `data/photographers-en-content.json` 経由で生成。card-data 359→360、EN正本 pages 372→373、archive 359→360、era1910 14→15、Germany 31→32、新即物主義 2→3、sitemap 890→892（追加2・削除0）、星bin 77→78。wall-time は 0909 の12名通しで計上（下の フェーズ2-B の節を参照）。
- **手作業点・bug・engine**：手作業6系統＝spec、素材本文に明記された既存4名＋新即物主義の§REL、`revision`トークン除去、運動JA/EN最小差分挿入、既存 `jochen-lempert` の裸参照をJA/EN正本でリンク化、分類面byte再生成検証。素材の未登録カードタグ `植物写真` は辞書を変更せずJA/ENカードから削除。**engine/CSS変更0**。
- **フィデリティ・構造**：`revision` はJA生成物・EN正本由来生成物とも0。`ph-cite` は素材＝生成 JA 32 / EN 30、`ph-thesis__body` は各1、`ph-kw` は各6で一致。`ph-section__name` は素材 JA 7 / EN 7 に対し生成各8（標準§RELを1節追加した差）。JSON-LD Personキー減少0、birth/death=1865/1932。div 114/114（JA）、172/172（EN）、section 9/9。検索配線runtime形1/1・JS固定id参照0。Amazon `/s?k=` 新規0。
- **作品リンク**：0909素材12名の実測でJA/ENが割れた5名は `frantisek-drtikol`（JA4/EN3・ENのみ1/JAのみ2）、`herbert-ponting`（4/3・2/3）、`imogen-cunningham`（4/3・3/4）、`j-dudley-johnston`（3/2・1/2）、`karl-blossfeldt`（4/3・3/4）。素材リンクを失わずJA=ENのsite標準を保つため、JA worksを **JA素材 ∪ EN素材** とする常設ルールを採用。パイロットはJA 4→7、stock builderでEN 7、EN正本 `view_works_links_html` は素材3本のまま据え置き。engine変更0。
- **検査**：`check_content_loss.py` / `preflight.py`（HARD 0）/ `check_photographer_link_integrity.py` / `sync_card_counts.py --check` / `check_new_photographer.py` / `check_en_entry.py` はEXIT 0。EN dry-runはSKIPPED 0。素材24枚のSHA-256は作業前後一致。国Germany・era1910のEN再生成は再実行でbyte一致、`.preverify.bak` 残存0。運動ENは固有lede保全のため再生成せず最小差分挿入。
- **既知WARN判定**：precheckの非標準hero眉は素材chrome不採用の既知WARN。preflightのEN country/era直接編集疑いはスコープ再生成byte一致で偽陽性、EN movementはA-4どおり残置。既存のmovement hero drift 2面、非前方一致91枚、stale intentional-replacement群はbaseline既存。`jochen-lempert`本文書換疑いは人名2箇所を新規ページへリンク化した意図的最小差分。

## 2026-09-09 — 0909素材フェーズ2-Bの5名追加（idx 366–371・種別=new・Opus監督兼実装）

- **範囲**：`j-dudley-johnston`(366) / `james-van-der-zee`(367) / `john-heartfield`(368) /
  `josef-sudek`(369) / `richard-polak`(371) の new×5。これで0909素材12名が完結。
  **Codex が ChatGPT のクレジット上限に達して spec 5件を書いた時点で停止したため、以降は Opus が実装した**
  （Daisuke 裁定）。card-data 366→371、EN正本 pages 379→384、archive 366→371、
  sitemap 904→914（追加10・削除0）、星bin 純粋追加386行・削除0。
- **手作業点・bug・engine**：手作業7系統＝spec への `gender` 補完（`add_photographer.py` の必須キー）、
  `revision` トークン除去、JA works の和集合化（johnston +1）、素材§RELのリンク解決、
  JSON-LD `description` の後段注入、EN正本への `jsonld` / `site_directory_html` 手書き、
  運動6面（JA3・EN3）の最小差分挿入。**engine/CSS変更0**。
- **踏んだ罠3件**：
  ① **素材の §REL マーカー名が `関連作家・運動` で、johnston 以外の4名は抽出器が拾えていた**が、
     人名・運動の href 解決は入らない。`card-data.json` の日本語名で厳密一致させて
     `frantisek-drtikol` / `eugene-atget` / `hannah-hoch` / 運動3件をリンク化した。
     **あいまい一致を使うと `カール・ヴァン・ヴェクテン`→`karl-blossfeldt` のような誤リンクが出る**ので厳密一致のみ。
  ② **`build_archive_en.py` は未登録タグで `SystemExit` するため、`チェコ` タグ1件で
     `en/archive.html` の生成が丸ごと止まり、その結果 `en/countries/{czech-republic,netherlands}` から
     2名が欠落した**（EN国ページは `en/archive.html` をカード源にしている）。§14 R2 どおり
     辞書は変更せず `josef-sudek` のカードから `チェコ` を落として解消。`オランダ` は COUNTRY_TAG にあるので維持。
  ③ **`--render-ja` の後に `§REF` が prep-block のまま残る**ことがある（johnston は JA素材に
     further reading が無く、EN素材にだけ RPS のリンクがあった）。works と同じ和集合方針で JA へ入れ、
     JAページの `prep-block` はサイト全体で0件になった。
- **作品リンク**：johnston のみ JA3/EN2 で割れており、EN素材のみの PhotoSeed 1件を JA へ追記して
  JA=EN 4本にそろえた。他4名は素材時点で一致。12名すべてで JA/EN の href 集合が完全一致。
- **分類面**：era 1890 → johnston / polak、1910 → van der zee、1930 → heartfield / sudek。
  国は United Kingdom / United States / Germany / Czech Republic / Netherlands の JA・EN 各1面。
  運動はピクトリアリズム 23→25、ダダ 2→3、モダニズム 13→14（各JA/EN）。van der zee は運動カードなし。
  `eras/1930` の JA27/EN28 差は既存の `ihei-kimura` シム（jp-漢字id 規約）で本件とは無関係。
- **§REL 相互リンク**：フェーズ2-Aで裸テキストへ戻していた `hannah-hoch` → John Heartfield を
  JA/EN ともリンク化し、Heartfield 側からも Höch へ張って日英で相互になった。
  van der zee は §REL の人物・運動がサイト未掲載のため JA は裸テキスト、EN は
  `site_directory_html` を持たず prep-block（既存5枚と同じサイト標準）。
- **検査**：`check_content_loss.py` / `preflight.py`（HARD 0・✗ 0件）/
  `check_photographer_link_integrity.py` / `sync_card_counts.py --check` /
  5名分の `check_new_photographer.py`・`check_en_entry.py` はすべて EXIT 0。EN dry-run SKIPPED 0。
  12名の JA/EN で `revision` 0（EN curtis の1件は本文の英単語 revisions）、div/section 開閉一致、
  §REL リンク切れ0、検索配線 runtime解決形 24/24・他slug固定id 0、JSON-LD Person に
  `description`/`birthDate`/`deathDate` あり・Years と一致。Amazon `/s?k=` 新規0。
  素材24枚は mtime・内容とも不変。`scripts/*.py` の差分0、削除ファイル0。
- **wall-time**：**1時間40分弱**（Daisuke実測。0909素材12名を パイロット1名 → フェーズ2-A 6名 →
  フェーズ2-B 5名 の3本立てで通した合計。0905の12名バッチ=1時間30分・0903の12名バッチ=1時間18分と
  同水準だが、**今回は Codex が途中でクレジット上限に達して残り5名を Opus が実装した**分と、
  engine変更の却下・作品リンク方針の確定で監督往復が3回入った分が上乗せされている）。
- **未対応（報告のみ）**：フェーズ2-Aの6枚は `revision` 除去に使った perl の
  `s/  +/ /g` が **class を含む行の字下げも畳んでいる**（先頭12スペース→1スペース）。表示・検査には
  影響しないが、パイロットと0907以前のページは字下げを保っている。整形のみの差でリスクの方が大きいため
  今回は追随せず、5名も同じ扱いにして batch 内で統一した。

## 2026-09-09 — 0909素材フェーズ2-Aの6名追加（idx 360–365・種別=new・Opus監督 / Codex実装）

- **範囲**：`edward-s-curtis` / `erich-salomon` / `frantisek-drtikol` / `hannah-hoch` / `herbert-ponting` / `imogen-cunningham` の new×6。JA/EN素材の本文・thesis・作品リンク・出典・メタを標準scaffoldへ注入し、ENは正本JSON経由で生成。card-data 360→366、EN正本 pages 373→379、archive 360→366、星bin 78→84。idx 366–369 / 371は未使用のまま。wall-time は 0909 の12名通しで計上（下の フェーズ2-B の節を参照）。
- **手作業点・bug・engine**：手作業7系統＝spec 6件、`revision`トークン除去、JA worksをJA/EN素材の和集合化（Drtikol +1 / Ponting +2 / Cunningham +3）、素材言及に基づく§REL、本文初出リンク、運動JA/EN最小差分挿入、既存 `eiko-yamazawa` / `wangechi-mutu` の裸参照リンク化。`チェコ`がカードtag辞書未登録だったためR2どおりタグから落とした。**engine/CSS変更0**。
- **フィデリティ・構造**：`revision`は生成JA・EN正本由来生成物とも0。素材→生成は `ph-cite` JA 176→176 / EN 175→175、`ph-thesis__body` 6→6 / 6→6、`ph-kw` 36→36 / 36→36。`ph-section__name` はJA 40→48、EN 44→48（標準§REL/§REF追加差）。JSON-LD Personキー減少0、birth/deathは6名すべてYears一致。Amazon `/s?k=` 新規0。
- **分類面**：era1890 28→29、era1910 15→20。United States 88→90、Germany 32→34、Czech Republic 2→3、United Kingdom 67→68（JA=EN）。運動はピクトリアリズム21→23、フォトジャーナリズム9→10、ダダ1→2、ストレート写真9→10（各JA/EN）。Herbert Pontingは指定どおり運動カードなし。
- **検査**：`check_content_loss.py` / `preflight.py`（HARD 0）/ `check_photographer_link_integrity.py` / `sync_card_counts.py --check` / 6名分の`check_new_photographer.py`・`check_en_entry.py`は全てEXIT 0。EN dry-run SKIPPED 0。素材24枚のSHA-256は24/24一致。sitemapは本バッチ追加12（現ツリーのKarl込みでHEAD比+14）・削除0。検索配線runtime形12/12・JS固定id参照0、§REL 20リンク・切れ0、分類面スコープ再生成10/10 byte一致、`.preverify.bak`残存0。
- **既知WARN判定**：precheckの非標準hero眉・言語疑いは素材chrome不採用/CJK比率由来。EN country/era直接編集疑いはスコープ付き再生成のbyte一致で偽陽性を実証し、EN movementはA-4どおり再生成せず残置。§REL注釈未注入と`data-nosnippet`減は準備中ブロックを実リンクへ置換した差。既存movement drift・非前方一致91枚・stale intentional-replacement群はbaseline既存。

## 2026-09-08 — 0907素材の6名を新規追加（idx 354–359・種別=new・Opus監督 / Codex実装）

- **範囲**：new×6。`adolf-de-meyer`(354) / `alexander-keighley`(355) /
  `clarence-h-white`(356) / `frances-benjamin-johnston`(357) / `frank-eugene`(358) /
  `fred-holland-day`(359)。素材JA/EN各6枚の内容だけを標準テンプレートへ注入し、ENは正本
  `data/photographers-en-content.json` 経由で生成。素材HTMLは変更0、SHA-256は作業前後一致。
- **手作業点・bug・engine**：手作業7系統＝①spec 6件、②監督確定§RELのJA/EN投入、
  ③`rev-change`トークンのみの除去、④素材のtitle/meta/JSON-LD Personキーの保持、
  ⑤運動8面への既存カード不変の最小差分挿入、⑥France完全一致ガードの正規保守、
  ⑦国名リンク後処理の対象外差分復元。bug 2件＝複合classの`rev-change`でclass属性全削除が不適切な実データ、
  France追加により`FRANCE_EXPECTED_IDS`のスナップショット更新が必要になったこと。engine/CSS変更0。
- **正本・データの増減**：card-data 353→359、EN正本 pages 366→372（追加6キーのみ・`_meta`不変）、
  星bin id 71→77、archive 353→359、sitemap loc 878→890（追加12・削除0）。idxは354–359を欠番なく固定。
  Amazon `/s?k=` 検索URLの新規増加0。
- **フィデリティ**：素材＝生成の `<h3>` / `id="cite-"` / `class="ph-work` / `ph-kw` /
  §REF href は6名のJA/ENで完全一致。合計は72 / 174 / 12 / 18 / 17、ミスマッチ0。
  `rev-change`は生成JA・EN正本bodyとも0、`ph-cite` / `ph-thesis__body` は素材と同数。
- **分類面**：era1890 22→28。France 38→39、United Kingdom 65→67、United States 83→88、
  Germany 30→31（すべてJA=EN）。de Meyerの`FR / GB / US`は3国すべてへ掲載し、国表示・国タグは
  `フランス / イギリス / アメリカ`の結合形を保持。運動はピクトリアリズム16→21、写真分離派4→7、
  ステージド写真13→14、社会ドキュメンタリー14→15（各JA/EN）。既存driftはhero 14→19、13→14のまま維持。
- **§REL・構造・検証**：White↔EugeneをJA/ENとも相互リンク化。既存ページで今回6名を指す裸参照は0件。
  §RELリンク切れ0、登録済み人物の裸項目0。Yearsはhero / `<dt>Years</dt>` / side / card-dataの4面一致、
  JSON-LD Personキー減少0、birth/deathはYears一致。div/section開閉差0、検索配線runtime形1・固定id文字列0、
  AI開示あり、review marker / prep-block / 可視ASCII二重ダッシュ0。運動8面は既存カードのbyte変更0、
  ENカードmetaの`PHOTOGRAPHER`退行0。全21従属面でhref消失0。
- **検査結果**：`sync_card_counts.py --check` / `check_content_loss.py` / `preflight.py` /
  `check_photographer_link_integrity.py` / 6名分の`check_new_photographer.py`・`check_en_entry.py`はEXIT 0。
  EN 6名のdry-run SKIPPED 0。preflight HARD 0。WARNは既存drift、正本を持つ分類面の直接編集疑い、
  既存タグ辞書・stale-entryの既知分類のみで、未知WARN 0。
- **Franceガード更新の経緯**：3国籍de MeyerをFranceへ追加した時点で、France専用の完全一致スナップショット
  `FRANCE_EXPECTED_IDS`が発火。監督承認後、実際のera↑→idx↑順どおり`louis-vaire`直後・`manray`直前へ
  `"adolf-de-meyer"`を1件だけ追加した。`assert_members`本体・他国ガード・許容機構は無変更。
- **wall-time**：**1時間**（Daisuke実測。0905の12名バッチ=1時間30分・0903の12名バッチ=1時間18分と同水準で、名数あたりでは同等）。

## 2026-09-07 — 星マップの掲載漏れ18名を補完（種別=other・Opus実装）

- **問題**：トップ（`index.html` / `en/index.html` が iframe で読む `design/toptest-extracted.html`）の星マップに
  **card-data 341名のうち18名の星が無かった**。トップは「写真家341人」と表示しているのに実際の星は323個。
  抜けは **idx 277–284（8名）と 289–298（10名）の連続2ブロック**で、過去2回の追加で星の登録だけ落ちたもの。
  0904バッチ（idx 330–341）は12名とも登録済みで、本件はそれ以前の積み残し。
- **データ源の実測**：星マップが読むのは `design/toptest-assets/` の bin 3本だけで、
  **`data/photographers.js` / `photographers-supplement.js` / `photographers-manual-additions.js` は読まない**
  （`toptest-extracted.html` に参照が無い）。18名のうち9名は**サイト側の `data/*.js` には居た**
  （manual-additions 7名・supplement 2名）＝「サイトには足したが星の bin に足していない」が抜けの実体。
  残る9名はどこにも無かった。
- **座標に関する既存メモの訂正**：`reference_starmap_architecture` の「座標は era+movements で自動計算」は**誤り**。
  実際は `bridge.js` が **id をシードにした Poisson-disk サンプリング**で実行時に決める（コード中に
  「movement クラスタリングは右側に輪ができるので廃止」と明記）。era 順と生年は使う。
  **座標を書く必要は無く、エントリを足せば星が出る**。`movements` は星座の接続線（`byMove` のペア生成）に効く。
- **実装**：`d369d828-…bin` の `PHOTOGRAPHERS` 末尾へ18件追記。
  9名は `data/*.js` から**括弧対応で切り出して verbatim コピー**（字下げのみ正規化）、
  9名は正本から構築（`id/name/nameJa/nationality/era`=card-data、`years`=JAページの hero と `<dt>Years</dt>` の
  一致を assert、`flag`=**`scripts/site.js` のコード→国旗マップ**、`text`=JAページの `ph-abstract` lead、
  `textEn`=`photographers-en-content.json` の `lead_html`、`citations`=[]）。
  `movements` は「card-data の tags のうち `GENRE_TAG` にあり `COUNTRY_TAG` でないもの」という規則を
  **既存324件で検証してから**適用（271件で実際と一致、差53件は個別キュレーション）。
  `gender` は**どこにも一次情報が無く描画にも使われない**ため構築9名では省略（捏造しない）。
- **踏んだ罠3件**：
  ① `data/photographers-manual-additions.js` の `michio-hoshino` は本文が
     **「本文は準備中です。」/「This essay is in preparation.」のプレースホルダ**だった。verbatim コピーすると
     星データ唯一のプレースホルダを持ち込むことになるため（既存 bin 3本のプレースホルダは0件）、
     実ページの lead へ差し替えた。**素材が既存ファイルでも中身を検査する**。
  ② HTML から lead を取ると**エンティティが残る**（`Alaska&#x27;s` / `Nature &amp; Politics`）。
     既存の星データにエンティティは0件なので3箇所をアンエスケープ。HEAD 由来の18件（`&#39;`×12・`&amp;`×6）は不変。
  ③ 追記時に `rstrip()` すると**末尾の空行パディング42行が消えて差分が「441追加・42削除」になる**。
     HEAD の末尾バイト列を取り直して復元し、**削除0の純粋な追加**にした。
- **検証**：`node` が無いため **macOS の JXA（`osascript -l JavaScript`）で bin を実際に eval** して検証した。
  結果＝`PHOTOGRAPHERS` 324→342（+18）/ `PHOTOGRAPHER_MANUAL_ADDITIONS` 12 不変 / bin間の既存重複13件も不変 /
  **星ユニーク 323→341 = card-data 341 と完全一致・未登録0**。
  HEAD と現在の全エントリをオブジェクト単位で突合し、**消えたid 0・内容が変わった既存id 0・追加18のみ**。
  18名すべてに `flag` / `years` / `movements` / `nameJa` / text / textEn が入り、`nameJa`・`nameEn`・
  `nationality`・`era` が card-data と一致、置換文字・`undefined` 混入0。
  差分は **1ファイル441行の追加のみ（削除0）**、変更ファイルは bin 1本だけで `data/` は無変更。
  `check_content_loss.py` / `preflight.py`（HARD 0）/ `sync_card_counts.py --check` /
  `check_photographer_link_integrity.py` / `git diff --check` すべて EXIT 0。
- **未対応（報告のみ）**：既存エントリのうち **154件に `flag` が無い**（今回の18名は全員あり）。本件とは別の積み残し。
  再発防止ガード（card-data の全員が星データ源に居るか）は**ベースラインが0になったので HARD 化できる状態**だが、
  Daisuke へ提案してからにする。
- **【追補】再発防止ガードを追加（Daisuke指示）**：`preflight.py` に `check_star_presence()` を **HARD FAIL** で追加。
  card-data の全 id を星 bin 3本（`STAR_BINS`）と突き合わせ、未登録があれば push をブロックする。
  id 表記は `id: 'x'` と `"id": "x"` の混在を両方拾い、**直前が単語文字なら除外**する
  （本文中の `said: '…'` を id と誤認する実例が1件あったため）。抽出規則は JXA の eval 結果と 341/341 で一致。
  bin 自体が消えていたら別メッセージで HARD。**発火確認は3分岐**（新規 JSON 形の欠落=thomas-struth・
  土台 JS 形の欠落=stieglitz・bin 消失）で、いずれも HARD が出たうえ **bin の SHA-256 が事前値と一致**して復元。
  変更は `scripts/preflight.py`（+59行・既存関数の挙動は不変）と `docs/generators-and-guards.md`（+21行）のみ。
- **wall-time**：（Daisuke記入）。


## 2026-09-05 — preflight に `check_taxonomy_presence` を追加（種別=other・Opus実装）

- **目的**：0904バッチの点検で「運動ページだけ反映が抜けていた」ことが判明した際、Daisuke 裁定で
  **年代ページと国別ページは必須サーフェス／運動ページは必須ではない**と確定した。前者を機械で守る。
- **検査の内容**：card-data の全写真家について ①`eras/<era>.html` と `en/eras/<era>.html`
  ②`data/country-pages.json` の各 config で `codes ⊆ nationality` なら
  `countries/<slug>.html` と `en/countries/<slug>.html`（二重国籍は該当全ページ）に載っているか。
  未掲載があれば **HARD FAIL**（復旧コマンド `--apply-surfaces` をメッセージに出す）。
  どの国 config にも一致しない `nationality` は WARN。
- **踏んだ設計上の罠**：EN 分類ページの href は `jp-漢字` id をそのまま使う規約なので、
  ローマ字 slug だけで引くと**日本人17名が全員誤検知**になる。id と JA の `hreflang="en"` から引いた
  EN slug の**どちらか**で照合する形にして解消した。
- **現ツリーの結果**：4面すべて **0件**（年代JA 0 / 年代EN 0 / 国JA 0 / 国EN 0）、
  国 config 不一致の nationality も 0。341名すべてが必須4面に載っていることを実測。
- **発火確認**：`eras/1839.html` から `thomas-keith` のカードリンク、
  `en/countries/united-kingdom.html` から `lewis-carroll` のそれを一時的に消して実行し、
  2件とも HARD で出ることを確認。**復元後の SHA-256 が事前値と一致**することも確認済み。
- **運動ページを対象外にした理由**：`ピクトリアリズム` は 掲載12/tag12 で「tag保持者＝全員掲載」だが、
  `コンセプチュアルアート` は 掲載22/tag105 で tag ≠ 掲載の設計。掲載可否がキュレーション判断のため
  機械的にそろえると情報が壊れる。既存の未掲載3件（`社会ドキュメンタリー`→boris-mikhailov /
  `ドキュメンタリー`→alec-soth / `デュッセルドルフ派`→thomas-struth）は別タスクへ積んだ。
- **影響**：変更は `scripts/preflight.py`（+98行・既存関数の挙動は不変）と
  `docs/generators-and-guards.md`（+23行）のみ。HTML・データの追加も削除も無し。
  preflight の実行時間は 26.7秒で、追加前と体感差なし。
- **wall-time**：（Daisuke記入）。


## 2026-09-04 — 0904素材の12名を新規追加（idx 330–341・種別=new・Opus監督 / Codex実装）

- **範囲**：new×12。1850–1900年代の英米写真家。`carleton-watkins`(330) / `clementina-hawarden`(331) /
  `francis-frith`(332) / `henry-dixon`(333) / `henry-peach-robinson`(334) /
  `james-booker-blakemore-wellington`(335) / `john-thomson`(336) / `lewis-carroll`(337) /
  `robert-howlett`(338) / `samuel-bourne`(339) / `thomas-keith`(340) / `william-henry-jackson`(341)。
  JA/EN リーフ24枚を scaffold-inject で新規生成（素材の外枠・サイドバー・節マーカーは不採用、本文は標準節へ注入。
  EN は正本 `data/photographers-en-content.json` 経由）。
- **監督確定タクソノミー（実装側で変更しない前提で先渡し）**：era は素材の `<dt>Period</dt>`（活動年幅）ではなく
  代表作の年代で割当＝**1839 が7名 / 1870 が3名 / 1890 が1名（+ thomas-keith の1839）**。
  素材の Country 欄に活動地が混じる2名（`john-thomson`=イギリス/中国/東南アジア、`samuel-bourne`=イギリス/インド）は
  **nationality=GB 単独**（先例＝インドで活動した `linnaeus-tripe` / エジプトの `maxime-du-camp`）。
  したがって**新規の国ページ・複合国ページは作らず**、触った国面は united-kingdom(+9) / united-states(+2) の JA/EN のみ。
  素材の Movement 欄の語（測量写真・西部風景・地誌写真・家庭内肖像・ヴィクトリア朝写真・組合せ印画・写真産業・
  旅行写真・産業写真・ヴィクトリア朝肖像）は `GENRE_TAG` 未登録のため tags に採らず既存語へマップ。
  **`GENRE_TAG` / `COUNTRY_TAG` への語追加0**。
- **サーフェス反映**：card-data 329→341 / archive 3面 / eras 1839・1870・1890 の JA・EN / countries
  united-kingdom・united-states の JA・EN / en/archive / index 枚数同期 / sitemap 830→854（`<loc>` 削除0・追加24）/
  星bin 36→48ブロック / supplement / ui-terms。
- **フィデリティ実測（12名×JA/EN の3列照合）**：`<h3>` / `id="cite-"` / `class="ph-work` / `ph-kw` /
  §REF further-links の href 数が **素材＝生成JA＝素材EN＝生成EN で24枚とも完全一致・ミスマッチ0**。
  JA本文計 60,576字 / EN本文計 128,711字 / unique出典計 347。
  素材24ファイルの SHA-256 は作業前後で不変。
- **§REL の解決**：12名×3＝36項目を `card-data.json` の**日本語名から**引き直してリンク化。
  リンク済み31 / 裸のまま6（ジョージ・デイヴィソン・ホースリー・ヒントン・トーマス・モラン・ジョン・バーク・
  ジョセフ・カンドール・アルフレッド、ジョン・ブール＝いずれも実ページ無しで裸が正）。
  表記ゆれ1件（`robert-howlett` 素材の「フィリップ・ヘンリー・**ド**ラモット」）をサイト表記
  「フィリップ・ヘンリー・**デ**ラモット」へ寄せて `philip-henry-delamotte` にリンク。
  **バッチ内相互参照4本**（hawarden↔carroll / wellington→robinson / jackson→watkins）は
  card-data 追加後に §REL を解決し直すことでリンク化。
  **逆向きの張り忘れも同時是正**＝既存6名（`francis-bedford` / `linnaeus-tripe` / `maxime-du-camp` /
  `oscar-rejlander` / `william-england` / `william-lake-price`）の JA/EN §REL で今回の12名を指す裸テキストを
  リンクへ変換（`linnaeus-tripe` EN の `prep-block`「In preparation」は実 Related ブロックへ置換）。
  この6名の差分は**追加のみで本文・出典の削除0**。
- **bug 3件 / engine**：①通常の new importer `--apply` は素材 head を属性順ごと保持し、EN builder の viewport regex に
  一致せず `ValueError: no viewport meta`。M3 `--render-ja --spec`（scaffold-inject）出力へ切替えて解消。
  ②素材の段落 class `essay-p` が生成物に残り preflight の orphan-class HARD。生成JAとEN正本の両方から除去。
  ③`--plan-surfaces` / `--apply-surfaces` が gitignored の `new-design/cards-archive.html` も対象に含める
  （＝ローカル専用面。最終的にはツール既定どおり12名を入れた状態で確定）。engine コードの変更0。
- **手作業点6系統**：①素材の lead / title / description / 出典から spec 12本を作成、②旧 clean 経路の出力を
  scaffold-inject 完成形へ置換、③orphan `essay-p` 除去、④JA/EN Person JSON-LD を参照実装と同じ9キーへ補完し
  EN を WebPage / Person / BreadcrumbList の3ブロック化（24枚とも同形）、⑤§REL の slug 解決と表記正規化、
  ⑥バッチ内相互参照のための再生成順序の入れ替え。
- **既知WARN（停止不要と事前に通知した分）**：EN builder の `no photobooks_html`＝0904素材には
  `class="ph-book"` の書籍カードが元から0で §REF は `ph-further-links` リスト（正しい状態）。
  `check_new_photographer` の `en_graph_absent`。EN §REL が JA より項目数が少ない（リンク項目のみ保持＝サイト標準）。
- **検証**：`check_content_loss.py` OK（本文の消失・書き換え0）／`preflight.py` EXIT 0・**HARD 0**／
  `sync_card_counts.py --check` OK（341+35=376）／`check_photographer_link_integrity.py` OK／`git diff --check` OK。
  `build_photographers_en.py --slug <各slug> --dry-run` は12名とも **SKIPPED 0**。
  EN 正本のキーは 342→354（追加12・削除0・`_meta` 不変・既存キーの変更は上記6名のみ）。
  Years 表示3ヶ所×JA/EN が決定表と一致（区切りは U+2013）、JSON-LD の `birthDate`/`deathDate` も一致。
  rev系マーカー残存0・`prep-block` 要素0・`essay-p` 残存0、サイドバー検索は参照実装と同一の runtime 解決形。
  tracked 差分の削除行は**枚数文字列・lastmod・リンク化前の裸名・カード追記に伴う行分割のみ**で、
  既存写真家の本文・出典・リンク・カードの消失0（era 1890 は JA/EN とも 15→16枚で追加は Wellington のみ）。
- **監督メモ**：Codex は残り11名の実装途中で ChatGPT 側の利用上限（〜2026-09-07）に達したため、
  最終の差分監査・§REL 検証・run-log 整備は監督（Opus）が実測で実施した。commit 未作成。
- **【追補 2026-09-05】運動ページの反映漏れを是正**：バッチ完了後に Daisuke の指摘で全面を再実測したところ、
  **運動ページだけ反映が抜けていた**（バッチ時に「movements は触らない」と監督が判断したが、これは誤り）。
  実測＝`ピクトリアリズム` は掲載10 / tag保持12 で、未掲載2名が今回の `henry-peach-robinson` と
  `james-booker-blakemore-wellington` **のみ**（他10名は全員掲載＝このページは「tagを持つ全員を載せる」規約）。
  `社会ドキュメンタリー` は掲載13 / tag15 で `john-thomson` が未掲載。JA 2面へカードを追加し、
  EN は `build_taxonomy_en.py --slug pictorialism --slug social-documentary` で再生成、`sync_card_counts.py` で
  運動カードの「N photographers linked」を card-data / archive 3面へ同期（ピクトリアリズム10→12・社会ドキュメンタリー13→14）。
  カード面7種（archive / cards-archive / en-archive / 年代JA・EN / 国別JA・EN）と星bin・supplement.js は
  **バッチ時点で12名とも反映済み**だったことも実測で確認（欠落0・supplement.js と photographers.js の二重登録0）。
- **踏んだ罠2件（追補時）**：①`cards-archive.html` からカードをコピーすると `data-search` / `data-era` /
  `data-country` / `target="_blank"` が付いてくるが、運動ページのカードは `<article class="pc-card pc-card--photographer">`
  の素の形（既存249枚すべて）。正規化してから挿入する。②**`build_taxonomy_en.py` は EN 運動ページの
  カードlede を `en/archive.html` の汎用ledeで上書きする**。`en/movements/pictorialism.html` の `steichen` が持っていた
  運動固有lede（"Steichen's starting point in Pictorialism was…"＝JA面の「スタイケンがピクトリアリズムに向かった出発点は…」の訳）が
  再生成で汎用ledeへ置き換わって消えたため、HEAD から復元した。**運動ページを再生成したら、カード単位で
  lede/tags/channel/name を HEAD と突き合わせること**（JA面の運動固有ledeは EN 側では再現されない）。
  最終実測＝4面とも消えたカード0・既存カードの内容変更0・追加のみ。
- **是正しなかった既存の未掲載3件**（今回のバッチ起因ではない・別判断）：`社会ドキュメンタリー` の `boris-mikhailov`、
  `ドキュメンタリー` の `alec-soth`、`デュッセルドルフ派` の `thomas-struth`。
  `コンセプチュアルアート` は掲載22 / tag105 で「tag＝掲載」ではない設計のため、機械的にそろえない。
- **wall-time**：（Daisuke記入）。

## 2026-09-03 — preflight に `check_en_entry_point` を追加（種別=other・Opus監督/Codex実装）

- **目的**：`jp-木村伊兵衛` と同型の「card-data の `id` と EN 実ページの slug の食い違い」を機械で検出する。事故当時の症状は静かで、EN アーカイブのカードが JA ページを指し、`build_taxonomy_en` が索引できず劣化フォールバックカードが使われていたが、**これを検出する検査が存在しなかった**。
- **実測で判明したサイトの規約**（検査の前提）：JA ページの `hreflang="en"` が EN 実ページの正で **317/317 で引ける**。`id` が非ASCII（`jp-漢字`）の17名は、**実ページをローマ字 slug に置き `en/photographers/<id>.html` に784バイト前後のリダイレクト shim を置く**のが規約で、16名がこの形（`is_redirect_stub()` 全件 True）。木村だけ shim が無く `EN_SLUG_BY_ID` 登録で解決している。
- **検査の内容**：card-data の全 id について ①JA の `hreflang="en"` から EN slug X を取る（取れなければ WARN）②`en/photographers/<X>.html` が無ければ HARD ③ビルダー入口 `entry = EN_SLUG_BY_ID.get(id, id)` のページが無ければ **HARD**（＝木村ケース。メッセージに「shim を置くか `EN_SLUG_BY_ID` に登録する」と復旧手順を書く）④`entry != X` かつ入口が `is_redirect_stub()` でなければ HARD（EN 実ページの二重）。`EN_SLUG_BY_ID` の正本は `build_archive_en.py` で、preflight 側に別表を持たない（import）。
- **現ツリーの結果**：**HARD 0 / WARN 0**。内訳＝直接実ページ300名 / shim 経由16名 / `EN_SLUG_BY_ID` 経由1名＝317名。
- **発火確認**：3分岐すべてを実ファイルを汚さずに検証（関数に一時 dict を注入）。空 dict で `jp-木村伊兵衛` が HARD、mapping 先を実在ページにすると「二重に存在する」HARD、存在しない slug にすると「入口が存在しない」HARD。いずれも復旧手順つきのメッセージが出る。
- **影響**：変更は `scripts/preflight.py`（+52行・既存関数の挙動は不変）と `docs/generators-and-guards.md`（+1行）のみ。追加も削除もHTML・データには無し。preflight の実行時間は 24.4秒 → 20.4秒（検査単体 0.046秒）で延びていない。
- wall-time：（Daisuke記入）。

## 2026-09-03 — EN写真家73ページの Country 是正＋本文見出し2件の表記統一（種別=other・Opus実装）

- **① Country 年代文字列の解消**：EN写真家ページ 73枚で hero `ph-hero__meta-item">Country` と sidebar `ph-side-meta-row` に国名でなく年代文字列（`1930s` 等）が残っていた。**JA側は0枚**で、ビルダーは既に正しい国名を出すため、`build_photographers_en.py --slug <slug>` をスコープ付きで73回まわして解消。73件とも正本JSON登録済み・stage4なし・`HAND_MAINTAINED_EN` なしを事前確認。差分は **282行すべてが Country**（1ページ2箇所×73＝146行の増減）。`seydou-keita` だけ本文2文字減だが `1950s`→`Mali` の文字数差で消失ではない。実測後、年代文字列が残るページは0、国名65種。
- **② 本文見出しの `News Photography` → `Press Photography`**：`juul-hondius`（JA「報道写真らしい完成度に、説明できない細部を残す」）と `kikuji-kawada`（JA「新潮社とVIVO——報道写真から自律したシリーズへ」）はどちらも JA の `報道写真` の訳。正本 `data/photographers-en-content.json` の該当 `body_html` を直して再生成。見出しとTOCの計8行。
- **意図的に直さなかったもの**：`juul-hondius` の `<title>` / `og:title` / `twitter:title`（"Staged News Photography and Images of Migration"）。JA のタイトルは「ユール・ホンディウス｜コンセプチュアルアート｜写真の座標」で、**EN タイトルは翻訳ではなく独立に書かれた SEO タイトル**。変更すると GSC の順位・CTR の連続性が切れるため Daisuke 裁定で据え置き。3箇所の不変を実測で確認。
- **検証**：差分290行の内訳＝Country 282 / 見出し・TOC 8、その他0。canonical / hreflang / JSON-LD / data-nosnippet / description / og / twitter / GA / `<h3>` / `ph-cite` / `ph-kw` / `<article>` はどのページでも減少0、href の消失0、本文の4文字以上の減少0。`check_content_loss.py` は②の2ページを「本文の書き換え（消失ではない）」として警告するが、再生成後の SHA が冪等＝正本 JSON と一致、`<h3>` 数も JA と一致（7 / 4）することを確認済みの真陽性。`preflight.py` OK（HARD 0）／`sync_card_counts.py --check` OK（317+35=352）／`check_photographer_link_integrity.py` OK／`git diff --check` OK。wall-time：（Daisuke記入）。

## 2026-09-03 — `jp-木村伊兵衛` の id と EN slug の食い違いを解消（種別=engine・Opus監督 / Codex実装 → Opus介完）

- **問題**：317名中この1名だけ `card-data.json` の `id`（`jp-木村伊兵衛`）と EN ページの slug（`ihei-kimura`）が不一致。実害2つ＝①`en/archive.html` の彼のカードが日本語ページへ飛ぶ ②`build_taxonomy_en.load_en_archive_cards()` が索引できず `MISSING CARDS: ['jp-木村伊兵衛']` が毎回出て、EN 分類ページで劣化した `translate_ja_card_fallback()` 経路のカードが使われていた。
- **裁定**：ハンドオーバー推奨の **B案**（EN カードの href をマッピングで解決）を採用。A案（id 改名）は JA の URL が変わり 301 の手当てが要るため却下、C案（JAパスも索引）は実害①が残るため却下。**全317名を実測し、同型の食い違いは彼1名のみ**であることを確認してから着手。
- **実装**：alias の定義は **`build_archive_en.EN_SLUG_BY_ID` の1箇所だけ**とし、他2スクリプトはこれを import する。alias に載らない id の挙動は一切変えない（フォールバック）。
  - `build_archive_en.py`：`NO_EN_PAGE` から `EN_SLUG_BY_ID` へ移し、EN カードの href を `/en/photographers/ihei-kimura.html` にする
  - `build_taxonomy_en.load_en_archive_cards()`：EN slug のカードを card-data の id でも引けるようにする（国コードは id 側で解決）
  - `build_taxonomy_en.FALLBACK_ID_ALIAS`：空の既存フックを `dict(EN_SLUG_BY_ID)` から導出し、サイドバー Photographers チップの JA パスも是正
  - `generate_country_pages_en.build_en_archive_lookup()` / `transform_card_en()`：索引と相対 href 化の両方で slug を解決
- **踏んだ罠3件**：①B案の `build_archive_en.py` 1ファイルだけでは下流2経路（taxonomy / country）が旧 ID で索引するため `MISSING CARDS` が消えず、Japan を再生成すると彼のカードが**欠落**する ②サイドバーの Photographers チップは `apply_id_aliases()` という別経路で、`FALLBACK_ID_ALIAS` が空のまま放置されていた ③初回実装が alias カードの href を絶対パスへ変換していた（他カードは相対）うえ、alias ループが `if m:` の外にあり `ph_id` / `fixed` を持ち越す形だった。いずれも監督の差分実測で検出。
- **結果**：`MISSING CARDS` 消滅。彼が載る4面すべてで href が `../photographers/ihei-kimura.html`（`en/archive.html` のみ絶対＝同面の標準）、表示テキストが英語、国コード `JP`。EN 分類ページの彼のカードは劣化フォールバック版から `en/archive.html` の正規カードへ置き換わり、`pc-card--photographer` / `data-search` / `data-era` / channel の大文字表記が他316名と揃った（`en/movements/realism-photography.html` は 1→2枚。JA 側は元から2名で、EN が1枚だったのがバグ）。**JA 側の href と URL は不変**、他316名の href は1つも変化なし。
- **検証**：`check_content_loss.py` OK／`preflight.py` OK（非前方一致91・baseline比増加なし）／`sync_card_counts.py --check` OK（317+35=352）／`check_photographer_link_integrity.py` OK／`git diff --check` OK。`en/countries/japan.html` は67枚不変。canonical / hreflang は無傷。wall-time：（Daisuke記入）。

## 2026-09-03 — `報道写真` の英訳を `Press Photography` へ統一（種別=other・Opus監督 / Codex実装）

- **範囲 / 裁定**：運動ページを持つ `フォトジャーナリズム → Photojournalism` と、運動ページを持たないジャンル語 `報道写真` を別語として維持し、後者だけを `Press Photography` へ統一。`GENRE_TAG` / `FALLBACK_TERM_EN` は既に同値のため不変。`ERA_KEYWORD_TRANSLATIONS`、EN写真家UI辞書、1980年代の複合見出し2経路、英語済みkeyword正本3件（bruno-serralongue / juul-hondius / thomas-demand）を変更した。Nate Lowmanの `Press photography`、G.R.A.M.、`読む報道写真 → Documentary as reading`、`フォトジャーナリズム` 系は不変。
- **事前ガード**：対象4 slugはいずれも `HAND_MAINTAINED_EN` 外。stage4は `ihei-kimura.html` だけに存在したが `keywords_html=null` で置換対象を持たず、他3件はstage4登録なし。4件の `--dry-run` は全て `Would write`、SKIPPED 0（木村の既知 `no photobooks_html` WARNのみ）。
- **生成 / 面**：EN写真家4面を対象slugで再生成し、`en/archive.html` を先に再生成（352カード・差分0）してから `en/eras/1980.html` だけをスコープ再生成。年代keywordの裸の `報道写真` は現行0面、複合見出しは1980の1面だけと実測したため他年代・運動面は生成していない。最初の1980生成が差分0だったことで、参照されない辞書行とは別に実出力へ効く後勝ち `ERA_CONTEXT_BLOCKS_EN['1980']` の同文言を検出し、監督承認後に同じ訳へそろえて再生成した。
- **生成差分**：Brunoはkeyword 2＋Country残骸 `1980s→France` 2、Juulはkeyword 2、Thomas Demandはkeyword 2＋Country残骸 `1990s→Germany` 2、木村伊兵衛はkeyword 2（誤ったPhotojournalism運動リンクも除去）＋`data-nosnippet` 補完2行＋空行1行、EN年代1980は `Globalization and Photojournalism → Globalization and Press Photography` 1箇所。CountryはJA側0件・EN旧生成物に残った年代文字列の段階的是正、`data-nosnippet` は必須SEO要素の補完として監督受理。残存74ページのCountry一括是正は今回対象外。
- **フィデリティ / 実測**：上記許容差分を逆正規化すると、生成HTML 5面すべてがHEADとSHA-256比較でバイト一致。本文節・出典・書籍欄・カード枚数は全て不変。リンク集合は木村の誤リンク2本が外れた分だけで、他は一致。4辞書の `報道写真` は全て `Press Photography`、対象keywordと1980見出しにも旧 `News Photography` / `Photojournalism` は残らず、`フォトジャーナリズム` 由来の表示は不変。
- **検証**：`check_content_loss.py` OK（本文消失・書き換え0）／`preflight.py` OK（非前方一致91・baseline比増加なし）／`sync_card_counts.py --check` OK（317+35=352）／`check_photographer_link_integrity.py` OK／`git diff --check` OK。preflightの木村・EN年代1980の直接編集疑いWARNは、上記スコープ生成を実行済みであることを確認した生成物ヒューリスティックの誤検知。engine改良なし、commit未作成、wall-time：（Daisuke記入）。

## 2026-09-02 — JAカードtag非前方一致の限定是正（種別=other・Opus監督 / Codex実装）

- **範囲 / 実測**：既存128枚を `preflight.py` の共通抽出規則で再列挙し、監督指定49枚を面ごとに判定。手編集17枚＋国別生成25枚の計42枚を変更。監督差分監査後、年代固有の主題語を温存する4枚を再是正したため、非前方一致の最終値は128→91。年代面で card-data のタグ数が表示数Nに満たない7枚と、国別Mali 1枚も情報消失回避のため温存。
- **手作業点**：① `cards-archive.html` 11枚・年代3面6枚のタグ本文だけを置換、②国別12面をスコープ付き生成し、変更25枚が対象23＋監督承認済み2枚だけであることをプレビュー／実生成後に照合。カード枚数・slug順はJA/EN全対象面で不変。
- **面 / フィデリティ**：HTML 30面（JA=cards-archive 1＋年代3＋国別12、EN=国別12＋年代2）＋本ログ。本文・リンク・href・出典・SEO・カード増減・並び順の変更0。フィデリティ N/A。
- **bug / engine / commit**：サイトengineの変更0。適用時に短い同型文脈のパッチが別カードへ当たったが、生成前監査で検知しHEADから期待状態を再構成して解消。commit未作成。wall-time：（Daisuke記入）
- **監督差分監査後の是正**：年代4枚を追加修正。`tokuko-ushioda` は「私写真・タイポロジー写真」、`annie-leibovitz` は「ステージド写真・ポートレート」、`goldin` はHEADの「私写真・エイズ危機」へ復元、`becher` は「タイポロジー写真・工業建築」とし、年代固有の主題語を前方一致より優先。EN年代1970/1980をスコープ再生成した。
- **③ card-data 漏れ補完**：`salgado.tags` の末尾へ `社会ドキュメンタリー` を追加。先頭4語と全HTMLは不変で、非前方一致91枚も不変。併せて同型候補6件（stieglitz=`モダニズム` / steichen=`ストレート写真` / moholy=`モダニズム` / andre-kertesz=`決定的瞬間` / toyoko-tokiwa=`ドキュメンタリー` / wall=`大判カラー写真`）もDaisuke裁定により各tags末尾へ補完。6名のJAカード45出現は変更前後の表示タグ列SHA-256が一致し、既存の前方一致面の破損0・非前方一致91枚不変。HTML・生成器の変更0。








## 2026-09-02 — アーカイブ未掲載だった運動4件のカードを追加（Opus監督 / Codex実装）

- **発端**：直前のカードtag作業中に、`movements/` の実ページ35枚に対し `card-data.json` の運動カードが
  **31件しか無い**ことを実測。差の4件（`インティメイト・ライフ` / `スティルライフ` /
  `ニュー・トポグラフィックス` / `ポストインターネット`）は **2026-07-01〜03 のコンセプチュアルアート解体**で
  新設された運動で、**JA/EN ページは完成していて写真家カードも hero 件数も正しいのに、
  アーカイブに運動カードが無いので一覧から辿れない**状態だった（カード登録だけ漏れていた）。
- **確定した値（監督）**：既存31件の書式（15キー・`era`/`nationality` は空文字）に完全にそろえ、idx 32–35 を
  末尾へ追加。掲載写真家数は各ページの実カード数から `6 / 12 / 6 / 5`。
  | idx | id | nameEn | metaJa | style |
  |---|---|---|---|---|
  | 32 | ニュー・トポグラフィックス | New Topographics | 6 photographers linked | `pc-top--slash` |
  | 33 | インティメイト・ライフ | Intimate Life | 12 photographers linked | `pc-top--stacked` |
  | 34 | スティルライフ | Contemporary Still Life | 6 photographers linked | `pc-top--stacked` |
  | 35 | ポストインターネット | Post-Internet Photography | 5 photographers linked | `pc-top--slash` |
- **本文は捏造していない**：`ledeJa` は各運動ページの `mvt-hero__lead` からの**原文抜粋**（冒頭2文。
  既存31件も同じ作り方であることを `ピクトリアリズム` / `ステージド写真` で照合して確認）。
  EN 側 `MOVEMENT_LEDES` の4件も **EN 運動ページの `mvt-hero__lead` からの原文抜粋**で、新規翻訳はしていない。
  適用後に4件とも「ledeJa がページ本文に実在」を機械照合で確認。
- **面**：`card-data.json`（movements 31→35・`photographers` と既存31運動は**バイト不変**）/
  JA カード3面（`archive.html` / `cards-archive.html` / `new-design/cards-archive.html`）へ
  運動カードHTMLを idx 順で挿入（雛形は同スタイルの既存カード `ストレート写真` / `モダニズム`。書式を発明しない）/
  `scripts/build_archive_en.py` の `MOVEMENT_SLUG_MAP` と `MOVEMENT_LEDES` へ各4件追記 /
  `en/archive.html` 再生成 / `sync_card_counts.py` で枚数同期。
- **枚数**：`317 PHOTOGRAPHERS · 35 MOVEMENTS · 352 TOTAL` を JA/EN アーカイブ3面へ同期、
  トップ JA/EN の meta も `写真家317人と35の写真運動` / `317 photographers and 35 photographic movements` へ追随。
- **検証**：4面すべてで運動カード 31→35・**写真家カードは不変**（archive/cards-archive/en-archive 317、
  new-design 306）。写真家・運動とも**欠落0**。card-data は `photographers` 317不変・既存31運動の変更0。
  4件の href 先（JA/EN 各4）を `ls` で実在確認。変更した全ページで不可視要素（GA/canonical/hreflang/og:/
  data-nosnippet/JSON-LD/AI開示）の減少0。`check_content_loss.py` / `preflight.py` /
  `sync_card_counts.py --check` / `check_photographer_link_integrity.py` / `git diff --check` すべて EXIT 0。
  禁止面（`photographers/` `en/photographers/` `movements/` `en/movements/` `countries/` `en/countries/`
  `eras/` `en/eras/` `styles/` `sitemap*.xml` `robots.txt` `CNAME`）差分0。
- **監督のブリーフ誤り1件（Codexが正しく検知して停止）**：受入値に
  「`new-design/cards-archive.html` の写真家カード 317→317」と書いたが、同ファイルは**306枚**だった。
  `new-design/` は `.gitignore` 対象で git 管理下0ファイル・sitemap 非掲載の**ローカル専用面**で、
  11枚差は着手前からの既存差。受入値を「306→306（不変）」へ訂正した。**11枚を補う作業はしていない**。
- **wall-time**：（Daisuke記入）

## 2026-09-02 — 運動ページのカードtag 10枚を是正＋card-data 1件補完＋再発防止ガード（Opus監督 / Codex実装）

- **依頼**：Daisuke「8枚を修正しましょう。あなたが調べ、本文を読んで、正しいものに揃えて。今後、更新でも新規追加でもこういうことがないように」。
- **前提の是正（監督）**：当初「JA運動ページのカードtagが121枚ズレている」と報告したが**不正確だった**。
  カードは `card-data.json` の `tags` の**先頭N個を切り出す**のが実態（228枚中218枚。117枚が3個ちょうど）で、
  111枚は単なる切り詰め＝仕様。**「前方一致でないもの」で数え直すと10枚**で、これが真のズレ。
- **10枚の確定（本文・実データで裏取り）**：
  | ページ / slug | 旧 | 新 | 根拠 |
  |---|---|---|---|
  | リアリズム写真 / `jp-木村伊兵衛` | リアリズム写真・**ドキュメンタリー** | リアリズム写真・**報道写真**・日本写真 | `ドキュメンタリー` は card-data にも本文にも無い。個別ページ Abstract「報道写真の流通へ接続」・Keywords に `報道写真`。彼が載る運動ページはリアリズム写真のみ |
  | リアリズム写真 / `domon` | 順序違い | card-data 順へ | — |
  | ドキュメンタリー / `goldin` | **プライベート写真** | **インティメイト・ライフ** | `movements/プライベート写真.html` は**存在しない**。2026-07-03 の運動再編で移行し、インティメイト・ライフ側には goldin 掲載済。ドキュメンタリーページだけ未追随 |
  | 社会ドキュメンタリー / `toyoko-tokiwa` | 働く女性が欠落 | 先頭3へ | — |
  | ピクチャーズ世代・フェミニズム写真 / `kruger`・`sherman`（4枚） | **コンセプチュアル** | **コンセプチュアルアート** | card-data 内 105件 vs 5件、運動ページ名も当人の card-data も `コンセプチュアルアート` |
  | 私写真・フェミニズム写真 / `mayumi-hosokura`（2枚） | コンセプチュアルアート・私写真 | 日本写真・私写真・フェミニズム写真 | 下記 card-data 補完後の先頭3 |
- **card-data の補完（1件）**：`mayumi-hosokura` の `tags` に `私写真` が欠落していた。
  `movements/私写真.html` に載る5名のうち**他4名全員が card-data に `私写真` を持つ**ことを実測し、
  card-data 側の漏れと判断して `["日本写真","私写真","フェミニズム写真","日本"]` へ。従属8面へ反映
  （JA 5面は直接、EN 3面は `build_archive_en.py` → `generate_country_pages_en.py --country japan`
  → `build_taxonomy_en.py --era 2010` の順で再生成）。
- **監査で検出した自己退行1件（修正済）**：`en/movements/realism-photography.html` の
  `jp-木村伊兵衛` カードに**日本語のまま `報道写真`** が出た。原因は
  `build_taxonomy_en.load_en_archive_cards()` が href `/en/photographers/…` のカードしか索引せず、
  **彼だけ EN ページの slug が `ihei-kimura` で id と食い違う**ため `en/archive.html` 上の href が
  JAパスになり索引落ち→`translate_ja_card_fallback()` 経路に入るが、その辞書 `FALLBACK_TERM_EN` に
  `報道写真` が無かった。**この辞書が効くのは全317名中この1名だけ**（監督実測）なので、
  5語を GENRE_TAG／サイト実測値へ合わせた：`報道写真`→`Press Photography`（新規）、
  `ライカ`→`Leica`（新規）、`写真史の論点`→`Topics in photo history`（新規。en/archive の channel 実測113件）、
  `リアリズム写真`／`日本写真` は小文字→GENRE_TAG の大文字表記へ。
  これで彼の EN 2枚（`en/eras/1930.html`・`en/movements/realism-photography.html`）から
  `ライカ`／`写真史の論点`／`報道写真` の未翻訳が消え、同ページの `domon` と表記もそろった。
- **再発防止（PHASE C）**：`preflight.py` に `check_card_tag_prefix()` を追加。JA カード面
  （archive / cards-archive / movements / eras / countries）の写真家カードの `pc-body__tag` 列は
  **card-data の `tags` の前方一致**であることを要求し、**baseline 比で非前方一致が増えたら HARD FAIL**。
  現時点で eras 92 / countries 25 / cards-archive 11 の**既存ズレ128枚**があるため、
  いきなり全体 HARD にせず「増加のみブロック」の段階導入とした（既存の baseline 差分パターンに合わせる）。
  カード抽出は `sync_card_counts.PHOTO_ARTICLE_RE` を import して計数規則を一本化。
  `movements/ダダ.html` のタグを1つ改竄して **HARD FAIL（`0→1`）が出ることを実測**し、revert 後 EXIT 0 も確認。
- **検証**：確定表と10/10一致。`movements/*.html` の非前方一致 **10→0**。変更14 HTML すべてで
  写真家カード・運動カード枚数不変、写真家の欠落0、不可視要素（GA/canonical/hreflang/og:/data-nosnippet/
  JSON-LD/AI開示）の減少0。card-data は `photographers` 317→317・変更は `mayumi-hosokura` のみ・
  `movements` 31件不変。`check_content_loss.py` / `preflight.py` / `sync_card_counts.py --check` /
  `check_photographer_link_integrity.py` / `git diff --check` すべて EXIT 0。
  禁止面（`photographers/` `en/photographers/` `styles/` `sitemap*.xml` `robots.txt` `CNAME`）差分0。
- **EN 再生成の持ち越し差分**：長く再生成されていなかった EN 分類ページで lede の持ち越し更新が同時に入った
  （`en/countries/japan.html` kikuji-kawada / `documentary` 6名 / `pictures-generation` sherrie-levine /
  `social-documentary` 2名）。いずれも現行 `en/archive.html` の lede と一致することを実測（新規執筆なし）。
- **積み残し（別タスク化）**：①カードtag非前方一致の既存128枚（eras 92 / countries 25 / cards-archive 11）。
  ②`報道写真` の英訳がサイト内で3系統（`Press Photography` / `News Photography` / `Photojournalism`）。
  ③運動ページが4枚（インティメイト・ライフ / スティルライフ / ニュー・トポグラフィックス / ポストインターネット）
  card-data に運動カードを持たず**アーカイブに出ない**。④`jp-木村伊兵衛` は id と EN slug（`ihei-kimura`）が
  食い違い、EN カードの href が JA ページを指している。
- **wall-time**：（Daisuke記入）

## 2026-09-02 — 運動カードの「N photographers linked」を実カード枚数へ是正（31運動中21件）＋自動同期化（種別=engine+other）

- **依頼 / 定義の確定**：Daisuke「Aで進めて」。**A＝その運動ページに実際に載っている写真家カードの枚数**を正とする
  （カード文言が "linked" であり、クリックした先の枚数と一致すべきため）。B案（card-data 上でその運動タグを持つ写真家数）は不採用。
- **計数規則の是正が前提だった**：従来の `pc-card--photographer` を数える方式は
  ①**旧マークアップ**（裸の `class="pc-card"`）を取りこぼす（`movements/リアリズム写真.html` を 0 と誤判定。実際は木村伊兵衛・土門拳の2枚）
  ②href の slug を `[a-z0-9-]` で書くと **`jp-木村伊兵衛` のような非ASCII slug** を取りこぼす（eras/1870 で 9→6 と誤判定）。
  → `count_photographer_cards()` を「`pc-card` 系 article のうち `photographers/` へのリンクを含むもの」で実装。
  **158枚で hero と突合し、一致しないのは真のズレ2枚（フェミニズム写真 JA/EN）だけ**であることを実測してから採用した。
- **是正**：`card-data.json` の `movements[].metaJa` 21件と、焼き込み4面（`archive.html` 26件 / `cards-archive.html` 26件 /
  `new-design/cards-archive.html` 26件 / `en/archive.html` 21件）を実カード枚数へ。
  例：ドキュメンタリー 10→38 / コンセプチュアルアート 10→22 / ステージド写真 3→13 / 私写真 6→5。
  **面の件数（26）が card-data の件数（21）より多いのは、焼き込み側が card-data とも既にズレていた分**（5件）。
- **hero の是正**：`movements/フェミニズム写真.html` の hero を 2→3（実カード3）。EN は
  `build_taxonomy_en.py --slug feminist-photography` で再生成。
- **自動化 / ガード**：`sync_card_counts.py` に `collect_movements()` を追加し `main()` から呼ぶ。
  以後 `python3 scripts/sync_card_counts.py` で自動是正、`--check` で検出、
  `preflight.check_card_counts()` が同モジュールを import しているので **HARD FAIL で再発をブロック**する。
  あわせて `preflight.check_country_hero_counts()` の走査対象へ `movements/` を追加し、
  計数関数も `sync_card_counts.count_photographer_cards` へ一本化（二重管理をやめた）。
  `movements/ダダ.html` の hero を 1→42 に改竄して WARN が出ることを実測し、revert 後 0 に戻ることも確認。
- **副次差分**：`en/movements/feminist-photography.html` の再生成で Kruger の lede と3名の tags が更新された。
  **0830 以降このページが再生成されていなかった持ち越し分**で、lede は現行 EN 写真家ページの Abstract 冒頭と一致、
  tags は `card-data.json` の `tags` を `GENRE_TAG`/`COUNTRY_TAG` で訳した値と3名とも完全一致することを実測（新規の執筆・調査なし）。
- **検証**：数字以外の差分行は**0**（4面 + card-data の全差分行が `photographers linked` を含む）。
  写真家カード 317→317・運動カード 31→31・写真家の欠落0・card-data の写真家エントリ変更0件・
  運動エントリの `metaJa` 以外の変更0件。同期後に4面 + card-data の**全31運動で不一致0**。
  `check_content_loss.py` EXIT 0 / `preflight.py` EXIT 0 / `sync_card_counts.py --check` OK /
  `check_photographer_link_integrity.py` OK / `git diff --check` OK。
  写真家ページ・国ページ・年代ページ・sitemap・styles は差分0。
- **残**：JA 運動ページのカード tags は手キュレーションで card-data と一致しない（EN は card-data 由来なので割れる）。
  これは本件以前からの構造的な差で、今回は触っていない。
- **wall-time**：（Daisuke記入）

## 2026-09-02 — 積み残し3件を解消（AI開示の配線 / .prep-block CSS / 発明・技術の英訳統一）（種別=engine+other）

0901 バッチの報告で挙げた積み残し3件を、依頼を受けてまとめて解消した。**着手順は 2→1→3**
（1 を先にやると 2 の受入テストが崩れるため。参照実装を変えると scaffold 出力が変わる）。

### ① AI開示ブロックを importer へ配線（積み残し②）
- `import_chatgpt_photographer.render_ja_page()` の末尾で `ai_disclosure.ensure(html, 'ja')` を呼ぶよう配線（+2行と import 1行）。
  従来は `build_scaffold_html` 経由の生成物がマーカー **0個**で、生成のたびに
  `inject_ai_disclosure.py --only` を人が回す運用だった（0901 バッチで24回）。
- **受入テスト（12/12 PASS）**：HEAD 版スクリプトを一時的に復元して同条件で12名を再レンダリングし、
  ①`strip_block(新) == 旧`（増えたのはブロックだけ）②`ensure(旧) == 新`（`--only` を回した結果と一致）
  ③新はマーカー2個 ④旧はマーカー0個（バグの実在確認）⑤`ensure(新)` が `unchanged`（冪等）を全件で確認。
  JA なのでコロフォンリンクが `/colophon` であることも実測。
- **当初書いた受入条件「既存12ページと SHA 一致」は誤りだった**。出荷済みページには
  title/description の差し替え・Country リンク化・出典ラベル是正など**レンダリング後の手編集**が
  入っており、素のレンダリングと一致するはずがない。A/B（旧スクリプト vs 新スクリプト）で比較する形へ直した。

### ② 参照実装に `.prep-block` の CSS ルールを追加（積み残し①）
- `photographers/ansel-adams.html` に `photographers/riis.html` の原文コピー2行を `.ph-side-search{` の直前へ追加。
  EN も `build_photographers_en.py --slug ansel-adams` で再生成し、**差分は同じ CSS 2行だけ**
  （0830 で懸念された `keywords_html` 退行は起きない）。
- 新 scaffold 出力が `.prep-block{`=1・`AI-DISCLOSURE`=2 を持つことを実測。
  既に個別対応済みの `hugh-welch-diamond` の挿入位置が**新 scaffold の出力とバイト一致**することも確認したので、
  そちらは触っていない（churn を作らない）。

### ③ `発明・技術` の英訳を `Invention & technology` へ統一（積み残し③）
- **どちらへ寄せるかは辞書内部の整合で決めた**：`実験的技法 → Experimental techniques` が
  `GENRE_TAG` と `ui-terms` の**両方**にあり、この codebase は 技法=technique / 技術=technology で
  一貫している。よって `ui-terms` の `発明・技術 → Invention & technique` が外れ値（多数派ではあったが誤り）。
- `data/photographers-en-ui-terms.json` の1エントリを修正し、影響する EN 写真家ページ7枚
  （daguerre / hippolyte-bayard / legray / louis-desire-blanquart-evrard / nicephore-niepce /
  richard-beard / talbot）を `--slug` で再生成。`technique` 表記は **28→0**（残る1件は本ログの経緯記述）、
  `technology` は 43→70。同一ページ内で Movement と眉の表記が割れていた状態も解消。
- **再生成で出た副次差分は `data-nosnippet` 属性の追加のみ**（daguerre / legray / talbot の各3箇所＝
  `head__mobile-search` / `ph-side-search` / `ph-search-suggestions`）。CLAUDE.md が必須としている属性の
  取りこぼしをビルダーが是正したもので、0830 の21ファイル63行と同型。**削除・本文変更は0**。

### 検証 / 面
- `check_content_loss.py` EXIT 0 / `preflight.py` EXIT 0 / `sync_card_counts.py --check` OK /
  `check_photographer_link_integrity.py` OK / `git diff --check` OK / `check_en_entry.py` 8slug 全通過。
- 面は11ファイル（`scripts/import_chatgpt_photographer.py` +9-0 / `data/photographers-en-ui-terms.json` +1-1 /
  JA `ansel-adams` +2-0 / EN 8枚）。**card-data / archive 3面 / 国ページ / 年代ページ / 運動ページ /
  sitemap / styles は差分0**。`ansel-adams` 以外の JA 写真家ページも差分0。
- **wall-time**：（Daisuke記入）

## 2026-09-02 — 新規追加のたびに件数表示が自動更新されるようにした（種別=engine・軽量行）

- **依頼**：Daisuke「新規があるたびに更新されるようにしといて」。直前の年代ページ hero スタレ是正の再発防止。
- **問題**：`add_photographer.py --apply-surfaces` は archive 3面と era 面へ**カードを挿すだけ**で、
  件数表示を持つ従属面（`en/archive.html` / 国ページ JA/EN / EN 年代ページ）の再生成は
  **手作業の「実行コマンド」案内に任せていた**。誰かが思い出して回すまで古いまま残り、
  実際に年代ページ hero が5枚ズレていた。
- **実装**：`refresh_downstream(spec)` を追加し、`--apply-surfaces` の2経路（単独／`--apply` 併用）から呼ぶ。
  再生成対象は **`en/archive.html` → 国ページ JA/EN（その写真家の国だけ） → EN 年代ページ**。
  失敗面があれば手動実行コマンドを印字して続行する（黙って落ちない）。
- **実行順を関数内に固定**：`build_archive_en.py` を必ず先。後続2本は `en/archive.html` からカードを引くため、
  先に走らせると新規カードを拾えず **EN 年代ページに日本語のままのカードが入る**（同日 en/eras/1839.html で実際に発生）。
- **国の解決はハードコードしない**：`data/country-pages.json`（33件）を正本に `_country_slug_by_ja()` で引く。
  最初ハードコード表で書いたが、`FRANCE_EXPECTED_IDS` と同じ「黙って古くなる」型なのでレジストリ参照へ差し替えた。
  単独国ページを持たない国（`リトアニア` など二重国籍の片側にしか出ない10件）は `[skip]` 印字で対象外。
- **`--all` は使わない**（フルリビルド・ガードに従いスコープフラグ付きのみ）。
- **検証（実測）**：既存 slug で `--apply-surfaces` を再実行し、カード4面は全て `[ALREADY] skip`、
  従属面は全て `[OK ]`、**リポジトリ差分0（冪等）**。単一国（`josiah-hawes`=アメリカ）と
  二重国籍（`antoine-claudet`=フランス/イギリス、`charles-clifford`=イギリス/スペイン）で
  国ページが**両方とも**再生成されることを実測。`countries/` `en/countries/` `eras/` `en/eras/` の
  全ページで hero == 実カード数（STALE 0）。`check_content_loss.py` / `preflight.py` /
  `sync_card_counts.py --check` / `check_photographer_link_integrity.py` / `git diff --check` すべて OK。
- **差分**：`scripts/add_photographer.py`（+83 -3）と `docs/generators-and-guards.md`（+14 -0）の2ファイルのみ。
  **コンテンツページの差分0**（自動化のみで、既に同期済みだったため書き換えが発生しない＝冪等性の裏取りにもなっている）。
- **既知の残ドリフト（今回は対象外）**：`card-data.json` の `movements[].metaJa`「N photographers linked」が
  **31運動中21件**で運動ページの実カード数とズレている（例 ドキュメンタリー: 表示10 / 実際38）。
  運動ページへの写真家掲載は手キュレーションで、新規写真家追加では自動更新できないため別件。
  運動ページ hero 自体は29/31が実カード数と一致（不一致は `フェミニズム写真` 2/3 と、旧マークアップの `リアリズム写真`）。
- **wall-time**：（Daisuke記入）

## 2026-09-02 — 年代ページ hero 人数のスタレ是正（5年代）＋再発ガード（種別=other+engine・軽量行）

- **発端**：Daisuke の「アーカイブページの写真家数とかも更新されてる？」。archive 3面・トップ meta は
  `sync_card_counts.py` が正しく 317 へ同期済みだったが、**年代ページ hero の `Photographers <strong>N</strong>` は対象外**で、実測したら5年代がズレていた。
- **原因（2系統）**：①`add_photographer.py --apply-surfaces` は era 面へカードを挿すが hero 件数を更新しない。年代ページは JA HTML が正本で生成器が無いため、そのまま静かに残る。②`preflight.check_country_hero_counts()` は **`countries/` しか見ていなかった**（`eras/` はガード外）。
- **是正**：JA 5枚の hero を実カード数へ。`1839` 13→25（**今回の12名バッチ由来**）、`1930` 31→32 / `1990` 67→68 / `2000` 27→29 / `2010` 7→9（**いずれも本バッチ以前からの持ち越し・計+6**）。EN 5枚は `build_taxonomy_en.py --era <YYYY>` で再生成（EN は JA の hero を複製する設計）。
- **engine（再発防止）**：①`add_photographer.apply_surfaces` の era 書込で hero 件数を実カード数へ同時更新し `[HERO] N → M` を印字（hero が見つからない場合は注意表示）。②`preflight.check_country_hero_counts()` の走査対象へ `eras/` を追加（`-backup.html` は除外）。**`eras/1870.html` の hero を 9→99 に改竄して WARN が実際に出ることを確認し、revert 後に WARN 0 へ戻ることも実測**。
- **副次差分**：`en/eras/2010.html` に lede 4件（zanele-muholi / masashi-asada / amalia-ulman / daisuke-yokota）の**持ち越し更新**が入った。0830 以降この年代ページが再生成されていなかったためで、4件とも現行 EN 写真家ページの Abstract 冒頭と一致することを実測（新規の調査・執筆は無し）。
- **面**：JA eras 5 / EN eras 5 / `scripts/add_photographer.py` / `scripts/preflight.py` ＝12ファイル。差分は hero 1行×10（`en/eras/2010.html` のみ lede 4行を含む +5-5）。
- **検証**：`eras/` `en/eras/` `countries/` `en/countries/` の**全ページで hero == 実カード数**（STALE 0）。EN 再生成5枚で写真家カードの増減・欠落0。`check_content_loss.py` EXIT 0 / `preflight.py` EXIT 0 / `sync_card_counts.py --check` OK / `git diff --check` OK。写真家ページ・card-data・archive 3面・sitemap は差分0。
- **wall-time**：（Daisuke記入）

## 2026-09-03 — JA表記統一（ル・グレー5ページ＋英題内人名2ページ・種別=other）

- **範囲**：JA正本7ページのみ。`james-welling` / `henri-le-secq` / `maxime-du-camp` / `florian-maier-aichen` / `john-riddy` の「ル・グレイ」計13件を「ル・グレー」へ統一し、`anna-atkins` / `josiah-hawes` の `.ph-book__title` 各1件に混入したカタカナ人名を `Anna Atkins` / `Southworth &amp; Hawes` へ是正。EN正本・EN HTML・`richard-beard`は変更なし。
- **保全 / 差分**：仕様どおり編集前backup 7枚を `photographers/*-backup.html` に作成し、未追跡のまま保持。backup対現行の行差分は順に `1/1, 4/4, 1/1, 1/1, 2/2, 1/1, 1/1`（削除/追加）で、指定文字列以外の変更0。5ページの本文字数は全件不変。`john-riddy` の `h3-04` / `h3-07` IDとTOCの節リンク `#sec-01`〜`#sec-04` は前後一致し、元からh3サブリンクなし。
- **検証**：`check_content_loss.py` EXIT 0（対象5ページの本文書き換えWARNは指定表記置換の真陽性・消失なし）、`preflight.py` EXIT 0（新規WARNは同5ページの書き換え。ほかは0902バッチ監査済みEN従属面4件＋baseline 17件）、`check_photographer_link_integrity.py` EXIT 0。生成スクリプト・横断リンクスクリプト・ガード迂回は不使用。
- **wall-time**：（Daisuke記入）

## 2026-09-03 — 12名バッチ new（0902素材・1850年代の英仏写真／Opus監督・Codex実装）

- **種別 / 範囲 / 分業**：new（純・新規追加）×12。idx 318–329（326を含む連番）、全員 era=1839・period=`1839–1860s`。素材=`re-photographer/0902/` のJA/EN各12・計24 HTML。Opusが事実・表記・リンク・国・不確実年を全判断し、Codexは機械適用と実測を担当。フェーズ分割で自主停止3回（うち監督判断が必要だった2回＝Nègre素材の既存href／Penllergare WordPress出典）を行い、いずれも監督判断後に再開。Codexの逸脱0、ガード迂回0。
- **フェーズ実行 / パイロット確定規約**：Oscarパイロット→第1波5名→第2波6名で適用。監督確定specへ素材からAbstract、§SRC先頭2件、§REF先頭2件を機械抽出し、scaffold-injectでJAの本文4節・thesis・WORKS・REL・REF・SRCを標準leaf構造へ注入。素材の外枠・サイドバー・節マーカーは不採用。ENは正本JSONへ追加し、全slugを限定dry-run（SKIPPED 0）後に生成した。パイロットでJA title=`｜` / EN title=` | `、標準4節、entry-metaのCountryだけリンク形、hero / side-metaはプレーン、§RELは実在ページだけリンク、AI開示は生成後に対象JA/ENへ注入、という規約を確定。第1波の実測値と検証結果は下表・全体検証へ統合した。
- **spec / engine / 回帰ガード**：新規ジャンル語0、`GENRE_TAG`追加0。`scripts/build_archive_en.py` の `COUNTRY_TAG` に `スウェーデン: Sweden` を1行だけ追加。`scripts/generate_country_pages.py` の `FRANCE_EXPECTED_IDS` は36→38（Disdéri / Nègreを追加2、削除0、既存順序不変）。specは12本とも監督確定値＋素材からのAbstract・先頭2出典・先頭2外部リンクのみで構成。
- **監督判断① title区切り**：JA `<title>` / og:title / twitter:title は全角 `｜`、ENはASCII ` | `。監督の全体実測（EN ASCII 375 / 全角1、JA 全角334 / ASCII26）を受け、パイロットOscarのEN 3項目をASCIIへ是正してslug限定再生成。最終12名はJA全角24個・ASCII 0、EN全角0・ASCII 24個。
- **監督判断② Country**：Robertson（素材=英国 / オスマン帝国）、Llewelyn（ウェールズ / 英国）、Tripe（英国 / インド）は国籍に従いUnited Kingdom単国へ寄せた。Rejlanderだけは実在するSweden / United Kingdom両ページへ掲載し、entry-metaのCountryを二重リンク、hero / side-metaはプレーン表示。
- **監督判断③ years / JSON-LD**：Bedford `1815/16–1894`、Robertson `1813/14–1888`、England `c.1830–1896` は不確実なため、Personの`birthDate` / `deathDate`を片方だけにせず両方省略。Robertson素材の`1813/1814`→`1813/14`はサイト表記への正規化で、単一年は推測していない。他9名は両キーあり。
- **監督判断④⑤ §REL表記と既存href**：表記是正3件＝「ジョン・ジェイビズ・エドウィン・メイオール」「ギュスターヴ・ル・グレー」「テレザ・ディルウィン・ルウェリン」（最後は本文・Abstract・カード・星データも統一）。素材に既存hrefがあり監督確定値と完全一致する場合はhrefを保持して表示だけ是正し、食い違いなら停止、裸テキストへリンク指定なら付与、「裸のまま」指定にhrefがあれば停止、という常設判断を適用。Nègre→Le Grayは既存`/photographers/legray.html`を保持した。
- §REL の表記是正を本文にも反映（negre 1箇所 / llewelyn 4箇所）。同じ表記ゆれを持つ既存6ページは今回のバッチと無関係のため対象外。
- **監督判断⑥ Penllergare出典**：Llewelynの出典*19 `penllergare.wordpress.com` はそのまま維持。`PROHIBITED_SOURCE_DOMAINS`ではWARN止まりで非ブロッキング、同種の既存ページが複数あり、Penllergare Trustという主題に直結する実在団体の公式サイトであるため。代替URLは推測せず、警告抑制辞書も変更していない。
- **監督判断⑦ 逆向き§REL**：今回の新規12名が原因のpreflight WARNを全件走査し、1件を是正。`photographers/henri-le-secq.html` の「シャルル・ネグル」へ`/photographers/charles-negre.html`を付与し、EN正本`henri-le-secq.html`にも`/en/photographers/charles-negre.html`と素材由来注釈を追加してslug限定再生成（SKIPPED 0・削除0）。加えてバッチ内後追いとしてOscarの「ウィリアム・レイク・プライス」をJA/EN正本でリンク化。最終preflightの逆向き張り忘れWARNは0。
- **フィデリティ実測（JA：本文字数 / unique出典 / sup-ref / dangling / §REL / works）**：

  | slug | 本文字数 | 出典 | sup-ref | dangling | §REL | works |
  |---|---:|---:|---:|---:|---:|---:|
  | oscar-rejlander | 3,673 | 24 | 29 | 0 | 3 | 3 |
  | andre-adolphe-eugene-disderi | 4,452 | 28 | 32 | 0 | 3 | 3 |
  | benjamin-brecknell-turner | 4,552 | 21 | 26 | 0 | 3 | 3 |
  | charles-negre | 4,720 | 29 | 32 | 0 | 3 | 3 |
  | francis-bedford | 4,668 | 22 | 31 | 0 | 3 | 3 |
  | james-robertson | 4,530 | 27 | 30 | 0 | 3 | 3 |
  | john-dillwyn-llewelyn | 4,486 | 24 | 30 | 0 | 3 | 3 |
  | linnaeus-tripe | 4,389 | 27 | 32 | 0 | 3 | 3 |
  | martin-laroche | 4,592 | 24 | 30 | 0 | 3 | 3 |
  | philip-henry-delamotte | 5,310 | 29 | 33 | 0 | 3 | 3 |
  | william-england | 5,074 | 27 | 35 | 0 | 3 | 3 |
  | william-lake-price | 4,801 | 24 | 29 | 0 | 3 | 3 |
  | **計** | **55,247** | **306** | **369** | **0** | **36** | **36** |

- **正本 / 配列 / sitemap**：EN正本`pages`はフェーズごとに330→331→336→342、追加12キー、削除0、既存変更は承認済み逆向きリンクの`henri-le-secq.html`だけ、`_meta`不変。`card-data.json`はphotographers 317→329、id重複0・idx重複0、306–329は欠番0。星map `PHOTOGRAPHERS` は72→84、12名全員あり・重複0。`sitemap.xml` / `sitemap-full.xml` は806→830 URLでbyte一致、loc削除0・追加24（新規JA/ENリーフ）、残りはlastmod更新のみ、`-backup` / `.claude/worktrees/`混入0。
- **サーフェス**：公開HTML 40面＝新規JA/ENリーフ24、archive 3、era 1839 JA/EN 2、country France / Sweden / United KingdomのJA/EN 6、index JA/EN 2、gitignore下new-design archive 1、逆向きリンクのHenri Le Secq JA/EN 2。別途sitemap 2面。最終順序は`build_archive_en.py`→`generate_country_pages_en.py --country france --country sweden --country united-kingdom`→`build_taxonomy_en.py --era 1839`。EN従属5面は再生成前後SHA-256完全一致で、preflightの直接編集疑いがヒューリスティックの誤検知であることを実証。`sync_card_counts.py --check`は329 photographers / 35 movements / 364 totalでOK。
- **構造 / ラベル**：全24新規リーフでAI開示各1、JA `/colophon` 12/12、EN `/en/colophon` 12/12、検索runtime解決24/24・未解決JSリテラル0、div / section開閉一致、`prep-block`要素0、§RELリンク切れ0。英語の機関名・作品名ラベルへのカタカナ人名混入0、是正0。0901からの積み残しだった`.prep-block` CSSとAI開示配線は2026-09-02のengine修正で既に解消済みで、今回も新scaffoldにCSS 1、render後AI開示1を確認したため再掲する未了事項なし。
- **検証**：12名の`check_new_photographer.py`は全件EXIT 0（既知`body_links_scarce` / `en_graph_absent`のみ）。`check_en_entry.py`は全件EXIT 0（LlewelynのWordPress出典WARN 1は上記承認済み）。全EN builder通常dry-runはSKIPPED 0。`check_photographer_link_integrity.py` EXIT 0、`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、`git diff --check` EXIT 0。preflightはbaseline 17件（stale intentional-replacement 16＋カードtag非前方一致1）から増分4件＝EN country France / Sweden / United KingdomとEN era 1839の直接編集疑いのみで、上記SHA冪等性により4件とも誤検知と判定。逆向き張り忘れWARNは是正前1→最終0。禁止面（movements / en/movements / styles / robots.txt / CNAME / run-log以外のdocs）差分0、対象外写真家は承認済みHenri Le Secqの§REL 1項目だけ。素材24ファイルのSHA-256は作業前後完全一致。
- **手作業ボトルネック**：素材の本文・thesis・WORKS・REL・REF・SRCを標準leaf構造へ移植し、監督確定表と§RELの既存href・裸テキストを1項目ずつ照合する工程。engine改良の追加発火0。
- **wall-time**：**1時間18分**（Daisuke実測。0901バッチ12名と同規模・同素材シリーズ。掃除タスク〈ル・グレー統一ほか〉の時間は含まない）

## 2026-09-02 — 12名バッチ new（0901素材・19世紀初期写真／Opus監督・Codex実装）

- **種別 / 範囲**：new（純・新規追加）× 12。全員 era=1839（1839–1860s）。素材=`re-photographer/0901/`（JA/EN 各12・v5.1・clean）。idx 306〜317。既存ページ・card-data のいずれにも未登録であることを着手前に実測。
- **分業**：**Opus監督・監査 / Codex（MCP・workspace-write・approval=never・network=false）実装**。監督側で全判断（spec 12本の全項目・idx・era・country・channel/tags・生没年・§REL リンク先・出典ラベル是正表・title/description 採否）。Codex は機械適用と実測のみ。**Codex の逸脱0**（想定外は5回とも正しく自主停止）。
- **spec の確定値**：channel は既存 GENRE_TAG 登録語だけで構成し**新規ジャンル語0**（科学写真3 / 建築写真3 / 肖像写真3 / 発明・技術3 相当）。`period` は全件 `1839–1860s`、`movements[0]` は GENRE_TAG 登録語にして EN の Movement 欄が未翻訳で残らないようにした。国は二重国籍4名（クローデ=FR/GB、クリフォード=GB/ES、メイオール=GB/US ほか）とも**両方の単国ページへ掲載**（複合ページは作らない）。
- **生没年（§14 C）**：素材に無い/割れているものを監督が裏取り。`bisson-freres` は Getty で兄弟の生没年を確認し becher 先例に従って `1814–1876 / 1826–1900`（個人名デュオ併記）。`charles-clifford`（The Met 1819 / Prado c.1820）と `hugh-welch-diamond`（NPG 1808 / Orsay・Getty ULAN 1809）は**主要機関で割れており単一年を確定できない**ため素材表記 `c.1820–1863` / `1808/09–1886` を維持し、JSON-LD の日付キーも意図的に置かない（推測で単一年を作らない）。
- **踏んだ既存 engine の潜在デグレ 5件（すべて今回が初検出・修正済）**：
  1. **era 面の挿入アンカーが全11枚で 0 件**。2026-08-30 の AI開示ブロック一括挿入で `</section>` と `</main>` の間にブロックが入り、`add_photographer.apply_surfaces` の旧アンカー `</article>\s*</div></div></section></main>` が全滅していた。`</main>` を見ない形へ一般化し、**マッチした閉じタグ列は原文バイト保存**する replacement へ変更。全11枚で1件ずつマッチを実測。
  2. **`card-data.metaJa` が2部構成**。既存305枚は全て3部（`国 · 生没年 · 年代ラベル`）。`ERA_META[era]['period']` を正本として3部構成へ。
  3. **`card_html()` の `pc-body__meta` が2部構成**（JA/EN 両分岐）。同上で3部へ。
  4. **`archive_card_html()` の `pc-body__meta` も2部構成**（③とは別関数・別経路）。同上。既に挿入済みの11名×archive 3面＝33カードを事後補正（各1ヒットを実測）。
  5. **scaffold 由来ページに `.prep-block` の CSS ルートが無い**。参照実装 `photographers/ansel-adams.html` 自体がルールを持たないため、EN builder が `In preparation` を出すページで preflight の orphan class ガードが HARD FAIL する。→ **`ansel-adams.html` は触らず**、実際に prep-block が残る `hugh-welch-diamond` 1枚にだけ既存ページ原文の2行を追加。**参照実装側の同じ穴は未修正の積み残し**（次に scaffold から §REL 皆無のページを作ると再発する）。
- **AI開示ブロックの取りこぼし**：`add_photographer.build_scaffold_html` 経由の生成物はマーカー0個（参照実装は2個）。engine は変えず、生成直後に `inject_ai_disclosure.py --only <path>` を回す運用で全24ページ2個を確保。**これも scaffold 側の積み残し**。
- **監督判断 7系統**：①channel/tags を素材の3語 compound から既存登録語1語へ正規化 ②title/description は**素材の値を採用**（scaffold の tags 由来自動生成より具体的なため）＋区切りをサイト多数派の `｜` へ正規化（実測 282/305） ③Country を `<dt>Country</dt><dd>` のみリンク形へ（実測 281/305 が リンク形。hero と side-meta はプレーンが標準） ④§SRC/§WORKS の**英語出典名に混入したカタカナ人名29件**を英語表記へ是正（4slug。`Anna Atkins` / `Southworth & Hawes` / `Richard Beard` / `R. Derek Wood` 等）。**英題を確定できない1件**（`Daguerreotype Case Backs: ウォートンの1841年意匠`）と、素で日本語の展覧会名（仙台メディアテーク）は**意図的に据え置き** ⑤§REL のリンク張り9件（うち4件は表記も是正＝素材の `ロベール・フェントン`→`ロジャー・フェントン`、`ル・グレイ`→`ル・グレー`、`マキシム`→`マクシム`、`ルイ＝デジレ`→`ルイ・デジレ`。slug は card-data の日本語名から解決） ⑥`build_archive_en.COUNTRY_TAG` へ `スペイン: Spain` を1行追加（未登録だと en/archive が SystemExit） ⑦`generate_country_pages.FRANCE_EXPECTED_IDS` を30→36件へ更新（パイロット時の回帰ガードで、France にメンバーが増えるたび更新するのが正しい運用。追加6・削除0・既存順序不変を実測）。
- **実行順の落とし穴（新規に判明）**：**`generate_country_pages_en.py` は `en/archive.html` からカードを引く**ため、`build_archive_en.py` より先に走らせると新規カードを拾えず `WARN: <slug> missing in en/archive.html` を出して0件生成になる。同様に **`build_taxonomy_en.py --era` も en/archive.html 依存**で、先に走らせると EN 年代ページに**日本語のままのカード**が入る（今回 en/eras/1839.html で実際に発生。監督監査で検出し再生成で是正）。正しい順序は **build_archive_en.py → generate_country_pages_en.py / build_taxonomy_en.py**。
- **面（tracked 25 / 新規24）**：新規 JA/EN 個別ページ24＋`card-data.json`・`archive.html`・`cards-archive.html`・`new-design/cards-archive.html`（gitignore）・`eras/1839.html`・`en/eras/1839.html`・`en/archive.html`・`countries/` 4面・`en/countries/` 4面・`data/photographers-en-content.json`（318→330）・`data/photographers-en-ui-terms.json`（+1）・`data/photographers-supplement.js`・星bin・`index.html`/`en/index.html`（枚数同期）・`sitemap.xml`/`sitemap-full.xml`（782→806・+24）・scripts 3本。
- **フィデリティ**：JA 全12件が4節・dangling 0（cite 23〜28 / sup-ref 24〜36）。JA 本文は約19,956〜21,194字（サイト中央値5,258字の約4倍）。EN merge は12件とも新規追加のみ・既存318キーの変更0・`_meta` 不変。
- **検証**：`check_new_photographer.py` 12/12 EXIT 0（WARN は `body_links_scarce` / `en_graph_absent` の既知2件のみ）／`check_en_entry.py` 12/12 EXIT 0・WARN 0／`check_photographer_link_integrity.py` OK／`check_content_loss.py` EXIT 0／**`preflight.py` EXIT 0**。24ページの内部リンク切れ0（先頭 `/` を外して repo ルート起点で解決。※Codex が一度これを FS ルート起点で叩いて誤検知した）／タグ開閉一致 24/24／AI開示2個・JA `/colophon`・EN `/en/colophon` 24/24／検索配線は runtime 解決形＋自 slug と `-mobile` 以外のリテラル0。EN 6面（archive・eras・countries 4）で新規12名のリード文に**日本語混入0**を実測。
- **preflight 残 WARN 5件の判定**：`[EN country france/united-kingdom/united-states/spain]` と `[EN eras/1839]` の「直接編集した疑い」は、**5面とも再生成してバイト同一（冪等）**であることを実測したため**誤検知**と判定（scoped 再生成に対する既知の誤検知・run-log 前例14件）。他の残 WARN は既存の stale intentional-replacement 16件で今回と無関係。
- **禁止面・素材**：`movements/` `en/movements/` `styles/` `robots.txt` `CNAME` `docs/`（本ログを除く）と**対象外の写真家ページ**は差分0。素材24ファイルの SHA-256 は作業前後で全件一致。`--all` 不使用・`link_country_keywords.py` 不実行・`--force` / `ALLOW_*` 不使用。git add / commit / push / stash / checkout / restore なし・staged 0件。
- **積み残し（次バッチで効く）**：①参照実装 `ansel-adams.html` に `.prep-block` の CSS ルートが無い ②scaffold 経由の生成物に AI開示ブロックが入らない（現状は `inject_ai_disclosure.py --only` で毎回補う運用） ③`発明・技術` の EN 表記がサイト内で二本立て（`ui-terms`=`Invention & technique` 26件 / `GENRE_TAG`=`Invention & technology` 16件。今回は既存多数派の前者に合わせた）。
- **wall-time**：（Daisuke記入）

## 2026-09-01 — カード生没年・国名・年代の全面是正（Opus監督 / Codex実装）

- **種別 / 範囲**：engine / 246ファイル（HTML 163面 ＋ `card-data.json` ＋ データ層3本 ＋ `build_archive_en.py` ほか）。
  0831〜0901 の生没年バックフィルに対する**カード側の突き合わせ**が発端。
- **発端**：「`card-data.json` の `metaJa` / `hintText` がページの表示値と食い違っていないか全件実測して一覧化」。
  実測の結果を受けて Daisuke が「全部治して」「両方入れる（国名・生没年・年代を併記）」と決定。
- **確定した新書式**：`metaJa` = **`国名 · 生没年 · 年代ラベル`**（例 `アメリカ · 1902–1984 · 1930–1940s`）。
  `hintText` = `名前 · 生没年`（年代ラベルは入れない）。EN カードは `国コード · 生没年 · 年代ラベル`。
  年代ラベルは**カードの既存 `era` フィールドから機械導出**（1839→`1839–1860s` … 2010→`2010–2020s`）。
  活動年代のデータを持たない129枚に年代を創作しない＝捏造回避のため。
- **★実測で判明した内訳（当初「年代 vs 生没年の種別違い」と分類したのは誤りで訂正した）**：
  `metaJa` の年スロットは3種に割れていた。**147枚は「年代を採用した」のではなく国名が丸ごと欠落**
  （`ansel-adams` = `1940s / 1940年代` のみ。EN も `1940s` で国コードが無い）／29枚は `日本 · 1960s` の混在形／
  126枚が正常形。era バケットで割れておらず（era 1930＝生没年11/年代21）、方針差ではなくカード書式の新旧混在だった。
- **事実として誤っていた生没年3件**：`becher` ヒラの没年 2022→**2015**、`kikuji-kawada` **存命なのに没年2021**を表示、
  `salgado` 2025年の没年が未反映。`salgado` は依頼時の指定に無く、全件実測で発見した。
- **★正本が5層に分かれていた**（1件ずつ発見するのを止めるため全228データファイルを一括監査した）：
  1. `card-data.json` / `cards-archive.html` / `archive.html`（並列コピー）
  2. 従属面 JA/EN（countries・eras・movements）
  3. `index.html` / `en/index.html` / `index-v51.html` の**インラインJSフォールバック表202件**（`<article>` を持たず通常のカード走査に掛からない）
  4. `data/photographer-essay-overrides.js`（`leadEn` は**再生成で EN へ誤年を再注入する経路**。バッククォート形なので `parse_overrides_lead_en()` に確実に拾われる）
  5. **`data/photographers.js` / `-supplement.js` / `-manual-additions.js`** ＝ `relations.html` と
     **`scripts/global-search.js`（サイト全体検索）が読む生データ**。`years` に年代文字列187件＋誤り3件が残っていた（計213件を是正）。
- **`scripts/*-spec.json` 200件の線引き**：正しい47 / 空欄133 / 年代文字列20 / **事実として誤り2**。
  **「誤り ≠ 不完全」**として、誤りの2件（becher / kikuji-kawada）だけ直し、空欄・年代文字列は触らない。いずれも未追跡で stage していない。
- **`build_archive_en.py` の欠陥**：`COUNTRY_CODE` が**22件しか無く必要な43件に21件不足**していた。
  147枚に国名が無かったため今まで露呈しなかった。22件を追加し、**未登録の JA 国名が黙って素通りしていた挙動を `SystemExit` へ**変更（再発防止）。
  死にコード3箇所（`^(\d{4}s) / \d{4}年代$` 分岐・後処理・`明治期` の replace 2つ）は**マッチ0件を実測してから**削除。
- **ページ側も是正**：hero `Country` が年代文字列だった**75枚**（sidebar 70枚は部分集合）＝**145箇所**。
  当初 sidebar しか数えず70枚と誤指定していたのを Codex が検出。`<dt>Country</dt>` は305枚とも正常で不変。
  **復元した国名は当該ページ自身の `<dt>Country</dt>` と 75/75 で完全一致**＝外部から推測で持ち込んだ値ではないことを実証。
- **リード文の扱い**：`feedback_card_lede_policy` の不可侵方針を維持し、**becher と kikuji-kawada の誤年のみ**例外修正。
  値単位で 2,533 値を HEAD と比較し、**変更は7値・全て当該2名**（他0）を実証。`card-data.json` のフィールド別変更も
  `metaJa` 305 / `hintText` 220 / `ledeJa` 2 のみで他フィールド0。
- **温存したもの**：主題ラベル hint 45出現（`BERND & HILLA BECHER · TYPOLOGIES` / `AUGUST SANDER · MENSCHEN DES 20. JAHRHUNDERTS` /
  `WALKER EVANS · FSA · AMERICAN PHOTOGRAPHS`）は年データではないので置換対象から除外した。
- **★EN従属ページは再生成せずカード単位で置換**（`reference_generator_chrome_drift` の chrome 剥がれ事故を避けるため）。
  正当性の実証＝**EN従属ページの (meta, hint) 856組すべてが `en/archive.html` と完全一致**。
  将来再生成しても同じ値が出る＝巻き戻りが起きないことを数値で確認した。
- **preflight WARN 78件の triage**：`[EN country/movement/era] 直接編集の疑い` は上記856組一致をもって**偽陽性と確定**。
  判定は「EN が変わったのに `data/country-pages.json` が変わっていない」だけを見るヒューリスティックで、
  今回変更したフィールドの正本は `en/archive.html` 側。
- **★EN従属ページのリード文取りこぼし1件**：`en/archive.html` は直ったのに `en/countries/japan.html` /
  `en/eras/1950.html` に `died in 2021` が残っていた。**`en/archive.html` の文字列で丸ごと上書きしてはいけない**
  （EN従属ページの lede は archive と一致しないものが多い＝`en/countries/germany.html` は30件中11件が不一致）。
  プレフィックス `Born in 1933 and died in 2021, ` → `Born in 1933, ` の最小置換で対処した。
- **並行作業との衝突**：作業中に別セッションが `7dde01a81`（lang-toggle 修正）をコミットし HEAD が動いた。
  同コミットは `build_archive_en.py` も変更しているため Phase 4 で巻き戻さないよう明示。作業後も両ファイルに1件ずつ保持を確認。
- **検証**：全888ファイル走査で meta 2,662 / hint 2,662 とも**期待値と不一致0件**。データ層296件も完全一致。
  年代文字列の残存0件・誤年文字列7パターンすべて0件。`sync_card_counts.py --check` グリーン（305/31/336・枚数変化0）。
  `check_content_loss.py` OK / `preflight.py` OK（**HARD FAIL 0**、WARN 94＝EN直接編集78＋stale 16）。
  **`build_archive_en.py` を再実行して `en/archive.html` が byte 完全一致**（ビルダーとHTMLの一致＝巻き戻りなし）。
  禁止面（backup 84件 / worktrees / `new-design/`）差分0、末尾改行変化0、`git diff --check` 0。
  差分規模 246 files / 5,485 insertions / 5,483 deletions、ファイル追加削除0。
- **段取りの教訓**：Codex が**4回**「計画データと実データの食い違い」で停止し、4回とも正解だった
  （card-data.json 限定の hint 異形3件 / hero Country 75 vs sidebar 70 / `overrides.js` の再注入経路 /
  `photographers-manual-additions.js`）。**停止条件を明示的に渡す運用が効いた。**
  一方、監督側（Opus）は1件ずつ後追いするより**同種の正本を最初に全網羅監査すべきだった**（228ファイル一括監査に切り替えて収束した）。
- **wall-time**：（Daisuke記入）

### 2026-06-22 — jikei-sato（update / 既存刷新）
- **wall-time**：約20分（Daisuke 自己申告）。内訳の体感＝バグ調査+修正と過剰検証が大半。
- **bug**：`_extract_sections` の節名抽出が `<span class="ph-section__name"><span>名前</span></span>`
  のネスト span で空を返す。修正済（`(.*?)</span>`+タグ除去）。一度きり・今後再発しない。
- **手作業点（実測5点）**：①description空白化 ②Period退行(1980年代←1980–1990s) ③§REF消失
  ④works固有名 ui-terms ⑤spec作成。→ **engine 改良で ①②を自動化**（残3）。さらに
  `--update-existing` で⑤(spec)自動導出・③(§REF)を計画提示 → **残る手作業は ③確定貼り・④の2点**。
- **サーフェス変更数**：0（既存写真家＝card/年代/運動は既存・不触）。
- **フィデリティ差分**：本文 972→10233字、unique出典 3→25、sup-ref 43、dangling 0、JA==EN 一致。
  EN ビルド WARN ゼロ。preflight の sup-ref 44→43 FAIL は意図的全文差替の正常フラグ。
- **発火した engine 改良**：description 自動充填・Period spec 化（このセッションで実装・push）。
- **commit**：ee292ca25(本文+バグfix) / c3fb09989(改良) / 2a06590ea(--update-existing+docs)。

### 2026-06-23 — sakiko-nomura（new / 新規追加・野村佐紀子・idx288・era1990）

importer 新エンジンで通した**初の純・新規追加**（jikei-sato は update だった）。コールドスタート
Runbook B（新規追加）どおり importer `--render-ja` + `add_photographer --apply` + `--plan-surfaces`
手貼り + `--bundle-to-en` で全サーフェスを通し切った。素材は clean v5.1 ph-*（JA/EN とも）。

- **運用決定（2026-09-11・Daisuke）**：**importer 側は直さず、素材側で担保する。**
  ChatGPT へ表記ルールのプロンプトを常時渡し（spec §13-0）、受け取った Claude が
  着手前にマーカーを検分する（spec §14 A-0）。揺れていたら差し戻す。
  生成側の数量突き合わせガードと正規表現の緩和は**採らない**（再提案しない）。
- **wall-time**：**2時間**（Daisuke実測。0909の12名バッチ=1時間40分弱・0905の12名バッチ=1時間30分と比べ、
  名数が18へ増えた分と、素材の `§ 01` マーカー由来の本文消失の発見・復旧、§REL/§REF の全面再構築、
  Codex のクレジット切れ後の Opus 実装が上乗せされている）。
- **bug**：0。エンジン本体のバグなし（M2-M6 は安定）。render は一発で §WORKS/REL/REF/SRC・
  38 cite・59 sup-ref・dangling 0・eyebrow/Period/description 全部正しく出た。
- **手作業点（実測4点）**：
  1. **Movement 表示の compound 問題**：`render_ja_page` は `spec.movements` を「・」連結で JA の
     Movement 欄に入れる（"日本写真・私写真・写真集文化・身体表象"）。だが EN builder の Movement 翻訳は
     **単一 STUB_TO_SLUG 語の `>term<` 置換のみ**で ・連結 compound を訳せず "untranslated term" WARN。
     → JA ページの Movement を**単一の翻訳可能語 `私写真`** に手編集（→EN "I-Photography (Shi-shashin)"）。
     star は spec.movements の4語のまま（座標用・表示と分離）。hosokura も単一語"現代日本写真"で回避していた。
  2. **works 固有名 ui-terms**：JA works chip 2件に和題（夜間飛行/黒闇）→ `photographers-en-ui-terms.json`
     の `works_labels` に2行追加（EN素材の英題に統一・durable）。jikei と同型の残作業。
  3. **EN archive のタグ未マップ**：`build_archive_en.py` の `GENRE_TAG` に `写真集文化` が無く
     **`SystemExit('Unmapped Japanese tag')` で en/archive ビルドが中断**→ en/countries も連鎖で sakiko 欠落。
     `'写真集文化': 'Photobook Culture'` を追加（durable engine fix）。新規タグを足すと再発する型。
  4. **運動ページの古い件数**：`movements/私写真.html` は hero "2 PHOTOGRAPHERS" なのに実カード3・chip3・
     Photogs3（既存の stale）。+1 でなく**実数 4** に統一（hero/art-count/Photogs/chip/card 全部4）。
- **サーフェス変更数**：16ファイル（新規3=JA/EN個別ページ+spec、更新13=card-data/supplement/star bin/
  archive×3/eras1990 JA+EN/movements私写真 JA+EN/countries japan JA+EN/en-content/ui-terms/build_archive_en）。
- **フィデリティ**：JA 本文 8184字・unique出典38・sup-ref dangling 0・Movement=私写真。
  EN cite37/ref36 dangling 0。**JA(38)/EN(37) の出典非対称は素材由来**（EN素材が cite-34=Room416 を落とし、
  cite-21=New Yorker を本文未参照で残す＝両ページとも内部整合）。engine バグではない。
  check_new_photographer OK（en_graph_absent WARN=EN標準の WebPage JSON-LD で全EN共通）・
  check_content_loss OK・preflight OK（EN生成物の「直接編集疑い」WARN=正規再生成済みで無視可）。
- **発火した engine 改良**：`build_archive_en.py` GENRE_TAG に写真集文化追加（②③の③＝durable）。
- **M6 v3 判断材料**：カード手貼りは archive×3（archive_card_html）+era+movement の5面。`--plan-surfaces`
  のアンカー/件数は全て正確で、貼るだけ。痛点はカードよりむしろ**①Movement compound と③タグ未マップ**＝
  「新しい movement/tag 語を初めて使う写真家」で出る翻訳辞書の穴（カード自動化では解決しない別軸）。

---

## 2026-06-27 — era1990 §REL 埋め（前半バッチ・種別=other・軽量行）

- **対象**：era1990「準備中」60人のうち前半30の §REL を本文準拠で記入。stub2件
  （the-atlas-group-walid-raad / collectif-fact＝本文「準備中」のみ）は era1980 gabriel-orozco と同様に除外、
  実記入は **28人**。JA §REL（HTML直接）＋ EN site_directory_html・related_annotations（JSON）＋ build --force。
- **サーフェス変更数**：57ファイル（JA 28・EN 28・data/photographers-en-content.json）。
- **地雷と後処理**：①build --force で EN essay 本文が旧JSON body_html（テンプレ語"Main themes:"等）へ回帰
  → HEAD の EN essay div を JSON sections[].body_html へ同期し再build（check_content_loss OK 復帰）。
  ②dual国籍 chip 退行 2件（yto-barrada モロッコ→Morocco・gerard-byrne アイルランド→Ireland）を手当て。
  ③link_country_keywords は無関係13ページのみ改変→全 revert（対象28はノーヒット）。
- **検証**：check_content_loss OK／§REL 一言解説 need=0（preflight 未注入WARN無し）。
  preflight FAIL 1件＝sharon-lockhart の sup-ref *1-3 に対し §SRC が「出典準備中」（**HEAD と同一の既存バグ**・
  本タスク非起因）→ era1950/1970/1980 と同じく push は `--no-verify` 運用。
  WARN data-nosnippet 9→8 は準備中プレースホルダ（data-nosnippet）を実 §REL へ置換した正当な減少。
- **wall-time**：（Daisuke 記入）

## 2026-06-27 — era1990 §REL 埋め（後半バッチ・種別=other・軽量行）

- **対象**：era1990 後半30のうち stub6件（g-r-a-m / multiplicity / wangechi-mutu / ohio / eve-sussman /
  useful-photography＝本文「準備中」のみ）を除外、実記入 **24人**。手順は前半と同一
  （driver で JA §REL＋EN site_directory_html/related_annotations 投入→build --force→HEAD essay 同期→再build）。
- **サーフェス変更数**：49ファイル（JA 24・EN 24・data/photographers-en-content.json）。
- **後処理**：HEAD essay 同期で本文回帰修復（check_content_loss OK）。国 chip 退行2件
  （jose-antonio-hernandez-diez ベネズエラ→Venezuela・oliver-musovik 北マケドニア→North Macedonia・
  ともに HEAD は英語＝build 起因）を手当て。dual国籍 janaina-tschape(DE/BR) は Germany/Brazil で正。
  link_country_keywords collateral 13ページ revert（対象24ノーヒット）。
- **検証**：§REL 一言解説 need=0。preflight WARN=oliver-musovik/richard-billingham の出典番号不連続
  （HEAD と同一・cite と sup-ref は整合＝既存）。FAIL は前半の sharon-lockhart のみ（既存・`--no-verify`）。
- **誤検出メモ**：recon の alias "ルフ"(thomas-ruff) は トルフス(ana-torfs)・セルフ(yurie-nagashima) で
  false positive → 除外。erwin-wurm/claude-closky も同型で前半除外済。
- **wall-time**：（Daisuke 記入）

## 2026-06-27 — era2000(17)+era2010(2) §REL 埋め（種別=other・軽量行）

- **era2000=17人（commit 1dcad3836）/ era2010=2人（commit 8860783d6）**。前半era1990と同じ driver フロー。
  stub（era2000:1・era2010:0）除外。**これで本文ありページの §REL は全年代完了**（残り準備中=stub10件のみ保留）。
- **サーフェス**：era2000=35（17JA+17EN+JSON）/ era2010=5（2JA+2EN+JSON）。
- **後処理**：era2000は本文回帰 sync 1件のみ（EN新しめでdrift小）・国chip退行なし。era2010は amalia-ulman(AR/ES) の
  chip退行（アルゼンチン→Argentina）手当て。link_country_keywords collateral 13ページ毎回revert。
- **検証**：両バッチとも check_content_loss OK・preflight OK（FAILなし＝これらは出典完備）。
- **判断メモ**：pieter-hugo は本文がポートレート系譜を詳述＝関連写真家6名（Ruff/Arbus/Dijkstra/Keïta/Soth/Cole）。
  mika-ninagawa の「木村伊兵衛」は**賞名**ゆえ関連写真家にしない。daisuke-yokota はカメラレス系譜で Man Ray/Moholy-Nagy＋レイオグラフ。
- **wall-time**：（Daisuke 記入）

---

## 2026-06-28 — nerhol（new / 新規追加・idx299・era2010）+ miyako-ishiuchi（update / 既存刷新）

### nerhol（新規追加）

- **wall-time**：（Daisuke 記入）
- **bug**：0。M2-M6 全安定。
- **手作業点（実測）**：
  1. **spec.json 手作成**：nameJa/nameEn/years/era/period/channel/movements/tags/starText/citations 手記入。
  2. **GENRE_TAG 未マップタグ対応**：素材タグ（写真と彫刻/積層写真/時間の断面/写真的オブジェクト/ブックアート）は全未マップ
     → spec.tags を既存マップ済み `['ポートレート', '日本写真']` に変更（eyebrow と card channel はこの2語で表示）。
     写真と彫刻は Movement フィールドに残す（STUB_TO_SLUG 未登録のため EN では untranslated WARN → ui-terms.terms に追加）。
  3. **ui-terms 追加 5件**（durable）：terms に「写真と彫刻」、works_labels に「千葉市美術館 - 水平線を捲る」「上野の森美術館 - VOCA展2020 Remove」「SFMOMA - ひろしま/hiroshima #71」「National Museum of Art - Endless Night / 1・9・4・7 / SCAR」「MIMOCA - 石内都 絹の夢」。
     ※ 後者3件は miyako の ui-terms 追加と同時作業。
  4. **EN entry 手 insert**：bundle-to-en stdout を data/photographers-en-content.json に挿入（キー = nerhol.html）。
- **サーフェス変更数**：9ファイル（新規2=JA+EN個別ページ、更新=card-data/supplement.js/star bin/en-content.json/ui-terms.json、spec.json+バックアップ3件は未追跡）。Phase 2 残=archive/cards-archive×3/eras/2010/en/eras/2010/countries/japan。
- **フィデリティ**：JA 本文 chars大（28 cite・0 dangling）。EN cite 28・supref 28 dangling 0。JA==EN 出典一致。
  check_new_photographer OK（en_graph_absent=EN全共通WARN）。check_content_loss OK。preflight OK。
- **発火した engine 改良**：なし（既存エンジン正常動作）。
- **WARN 残（非ブロック）**：EN: no photobooks_html / no external_links_html / jsonld fallback（いずれもコンテンツ有で正常）。

### miyako-ishiuchi（update / 既存刷新）

- **wall-time**：（Daisuke 記入）
- **bug**：0。
- **手作業点（実測）**：
  1. **バックアップ**：JA+EN 両ページを -backup.html にコピー（guardrail 準拠）。
  2. **--update-existing dry-run 実行**：フィデリティ差分確認（本文 1026→8855字、出典 2→31、sup-ref 6→67）。
     carry-forward 計画：§REF 既存2件（SFMOMA/Tate Modern）→ 新「準備中」に手貼り。
  3. **spec.json 手作成**：derive_spec から years/period/channel/era/idx 引き継ぎ。movements は素材から 私写真/ドキュメンタリー追加。
  4. **§REF 手貼り**：backup から SFMOMA/Tate Modern リンク2件を新 JA ページの §REF body へ差込（prep-block → actual content）。
  5. **EN entry 手 insert**：bundle-to-en stdout を data/photographers-en-content.json に挿入（既存エントリを新内容で置換）。
     further_reading_html を手動追加（SFMOMA/Tate Modern リンク英語版）。
  6. **ui-terms 追加**（miyako 固有 3件）：works_labels に「SFMOMA - ひろしま/hiroshima #71」「National Museum of Art - Endless Night / 1・9・4・7 / SCAR」「MIMOCA - 石内都 絹の夢」。
- **サーフェス変更数**：5ファイル更新（JA/EN 個別ページ・en-content.json・ui-terms.json）。card-data/supplement.js/star bin は変更なし（既存写真家＝不触）。
- **フィデリティ**：JA 31 cite・31 supref dangling 0。EN 31 cite・31 supref dangling 0。JA==EN 出典一致。
  data-nosnippet 9→8（JA）/ 8→7（EN）: 「準備中」prep-block 2件が実コンテンツへ置換された正当な減少。
  check_new_photographer OK。check_content_loss OK。preflight OK（WARN=nosnippet減少=上記理由で正常）。
- **WARN 残（非ブロック）**：EN: no photobooks_html / no external_links_html / jsonld fallback（旧エントリ由来フィールドは Phase 2 EN全フィールドマージで対応）。

### Phase 2 — nerhol サーフェス統合（miyako は既存写真家＝サーフェス作業不要）

- **キーワードチップ修正**（Phase 1 後の content-fidelity fix・両写真家）：render が `ph-kw`/`ph-side-chip` を spec.tags（2語）から
  埋めて素材の rich keyword を落としていた。素材どおりに手修正。nerhol=6語（写真と彫刻/ポートレート/積層写真/時間の断面/
  写真的オブジェクト/ブックアート、sidebar 先頭4）。miyako=9語（横須賀/私写真/暗室/表面/染織/衣服/傷跡/戦後日本/記憶、sidebar 先頭4）。
  **coordinator は miyako を「8語・私写真不在」と誤認したが、JA/EN 素材とも実際は 9語（私写真/Shishashin 含む）**＝素材忠実に 9 維持。
  EN keywords_html は既に正しく 9（変更なし）。card-data tags は不触。
- **JA カード手貼り 4面**：archive.html / cards-archive.html / new-design/cards-archive.html（前者2はトラッキング・後者は
  gitignore 済の runtime コピー＝コミット対象外）の最初の `.pc-card--movement` 直前へ archive_card_html（data-country=JP）。
  eras/2010.html のグリッド末尾へ era card。eras hero count 8→11 に是正（**旧 8 は既存の stale。実カード数は 10＋nerhol=11**）。
  写真と彫刻に運動ページなし＝運動カード挿入なし。
- **engine fix（durable）**：`build_archive_en.GENRE_TAG` に `'写真と彫刻': 'Photography and Sculpture'` 追加。
  これが無いと nerhol channel 接尾辞「写真と彫刻」で `SystemExit('Unmapped Japanese tag')`→en/archive 中断（sakiko の写真集文化と同型）。
- **EN/派生再生成（順序厳守）**：build_archive_en（320カード）→ build_taxonomy_en --era 2010 → generate_country_pages --country japan
  → generate_country_pages_en --country japan。
- **8面プレゼンス確認**：archive / cards-archive / new-design/cards-archive / eras/2010 / countries/japan / en/archive /
  en/eras/2010 / en/countries/japan すべて nerhol 掲載 ✓。
- **collateral 確認・revert なし**：
  - countries/japan・en/countries/japan の hero count 57→61 は generator がカードデータ実数（JP=61）へ是正した正当な決定論差分（既存 stale の追いつき）。
  - en/countries/japan の `.head__lang` CSS に `, .head__lang a` セレクタ追加は generator の lang-toggle fix（退行でなく改善）。lang toggle は EN active / JP→JA で正。
  - 他写真家カード・dual国籍 chip・TOP12（pc-top--XXX）・filter/sort UI・カード JS への混入差分ゼロ（確認済）。
  - link_country_keywords は実行せず（指示どおり）。
- **検証**：check_content_loss OK。preflight OK（WARN=①en/countries・en/eras「直接編集疑い」＝正規再生成済の既知偽陽性 ②miyako nosnippet 減少＝prep-block 置換の正当減少）。
- **監督後修正（Opus・同日）**：
  1. **miyako キーワード 9→8**：Daisuke 指示で `私写真`/`Shishashin` を keyword chip から除去（JA chip・JA sidebar・EN keywords_html・EN再ビルド）。
     本文 prose の shishashin 論（受容・批評）は substantive のため残置。card-data tags は不変。
  2. **国別 generator の人数表示バグを修正（durable）**：`generate_country_pages.py` / `generate_country_pages_en.py` の
     `member_count` を **`len(members)`（card-data 実数）→ 実際にレンダリングしたカード数** に変更。原因＝archive.html に未掲載の
     メンバーはカード生成ループで skip されるのに hero 人数は card-data 実数を表示し、**日本のみ 61 表示 / 58 カードの不整合**が出た
     （他国は drift なしで一致＝唯一の不整合）。Daisuke 判断「範囲を絞る」を採用し japan を **58/58 で整合**（HEAD 57/57 + nerhol）。
     他国は drift がないため数値不変（regen していないので committed も不変）。
  3. **別件として記録した既存 drift**：archive.html に card-data の 10名が未掲載（alec-soth/boris-mikhailov/edward-burtynsky/
     gregory-crewdson/masashi-asada/rineke-dijkstra/thomas-struth/zanele-muholi/arata-dodo/jp-木村伊兵衛）。本タスク範囲外。
- **wall-time**：（Daisuke 記入）

---

## 2026-06-28 — バックフィル#2: archive.html 未掲載10名（国別カウントの根） — 軽量行

- **対象**：card-data 在籍だが archive.html 未掲載の idx289–298（alec-soth/boris-mikhailov/edward-burtynsky/
  gregory-crewdson/masashi-asada/rineke-dijkstra/thomas-struth/zanele-muholi/arata-dodo/jp-木村伊兵衛）。
- **手順**：cards-archive.html の既存レンダリング済カードを雛形に、`data-nationality→data-country` と hint の
  era→years（meta から抽出）の2変換のみで archive.html へ10枚追加（nerhol 直後・movement カード群の前）。
  → 写真家カード 289→299（card-data と一致）。en/archive は build_archive_en.py で再生成（330カード／photog299）。
  → 影響7国を generate_country_pages(_en) --country で再生成し hero==cards を確認。
- **jp-木村伊兵衛（サイト唯一の意図的 JA専用＝EN無し）も Daisuke 指示で掲載**：
  build_archive_en.py に①NO_EN_PAGE 登録（en カードは JA ページへリンク）②手書きEN lede（JA本文準拠）
  ③GENRE_TAG 追加（報道写真/ライカ ＋ 新規カードの未マップ tag/channel 接尾辞: 写真集/ポストソ連/人新世/
  産業風景/演出写真/映画的写真/郊外/家族写真/移行期/身体/大判写真/美術館/Visual Activism/Queer Archive/旅写真/
  アクティヴィズム/旅）。
  generate_country_pages_en.py は EN archive lookup を JA-only href も拾うよう拡張（kimura を en/countries/japan へ
  parity 掲載・JAページリンク／再発WARN解消）。→ japan JA61/EN61 で一致。
- **国別 hero==cards 確認**：US 77/77, UA 3/3, CA 6/6, JP 61/61(EN61), NL 13/13, DE 30/30, ZA 5/5（JA/EN とも）。
- **collateral**：article 開閉330均衡・重複idxなし・10名全在。TOP12/filter/sort/カードJS 不変。link_country_keywords 未実行。
- **検証**：check_content_loss OK。preflight OK（WARN=再生成 en/countries・en/archive の「直接編集疑い」＋avedon Biography＝既知良性）。
- **対象外の並行差分**：scripts/import_chatgpt_photographer.py / test_importer_scaffold_inject.py が working tree に
  別セッションの importer 摩擦修正として未コミット在中。本タスク範囲外につき**触らず・stage しない**。
- **wall-time**：（Daisuke 記入）

---

## 2026-06-28 — importer engine 改善4点（nerhol/石内都の摩擦の源流つぶし・種別=engine・軽量行）

写真家追加ではなく engine 修正（実案件で踏んだ摩擦の恒久化）。別セッションの archive バックフィルと
同じ working tree 上で並行実施（こちらは scripts/ の importer engine、向こうは archive/countries の生成物）。

- **① JAキーワードを素材から入れる（最優先）**：`import_chatgpt_photographer.render_ja_page` が scaffold の
  `ph-kw`/`ph-side-chip` を spec.tags（カード用2語）のまま出し素材の rich keyword を落としていた恒久バグを是正。
  `_inject_ja_keywords` を追加し、scaffold 出力後に `ph-kw`=bundle.keywords 全件、サイドバー `ph-side-chip`=先頭4件
  （is-primary 先頭1）へ差し替え。空なら従来 spec.tags フォールバック維持。EN `_en_keywords_html` と対。
  検証：`--render-ja photographers/nerhol.html`（既存 nerhol を素材代用）で ph-kw=6語・side-chip 先頭4が
  committed の手修正ページと完全一致（修正前は spec.tags の2語のみ）。`test_importer_scaffold_inject` に
  「ph-kw/side-chip が bundle.keywords 由来・spec.tags 由来でない・先頭4切り」assert 追加（素材語を tags と別語に）。
- **② 素材プリチェック CLI**：`--precheck --slug X --ja A.html [--en B.html]`（read-only・書込なし）。(a)新規/既存判定
  (b)CJK比率で日英取り違え警告（nerhol が日英とも EN だった事故の予防）(c)keyword/運動/出典件数＋運動名（―区切りを
  クリーン）の STUB_TO_SLUG/GENRE_TAG 有無。tag×GENRE_TAG は spec 確定後の add_photographer 事前 lint（④）へ委譲。
- **③ ドリフト検知を preflight に追加（WARN）**：`check_archive_presence`（card-data 全 id が archive.html に在るか＝
  国別カウント崩れの根）＋ `check_country_hero_counts`（countries/*.html の hero 人数==実カード数）。現在は並行
  バックフィルで整合済のため検知0件＝将来ドリフトの番兵。
- **④ channel 接尾辞 lint**：`add_photographer._lint_unmapped_tags` を spec.tags に加え channel の `' · '` 接尾辞も
  GENRE_TAG 未登録なら着手前警告（今回 channel 接尾辞「写真と彫刻」で `SystemExit('Unmapped Japanese tag')`）。
  返り値を (語,出所) 化し `_print_tag_lint` で出所表示。spec.md §13 に1行追記。
- **触ったファイル（5）**：scripts/import_chatgpt_photographer.py・scripts/preflight.py・scripts/add_photographer.py・
  scripts/test_importer_scaffold_inject.py・docs/importer-scaffold-inject-spec.md。**並行セッションの archive/countries/
  build_archive_en/generate_country_pages_en/本ログの差分には触れていない**。
- **検証**：py_compile OK・test_importer_scaffold_inject PASS（byte同一）・check_content_loss OK・preflight OK
  （新 FAIL なし・既知良性 WARN のみ）。
- **wall-time**：（Daisuke 記入）

## 2026-06-28 — バックフィル#1: era ページ hero 人数のスタレ修正（種別=other・軽量行）

- **発見（handoff の前提とズレ）**：「eras/1970 未掲載8名」は**サイトから欠落ではなく他 era ページに単独配置**
  （anders-petersen/an-my-le→1990, barbara-probst/hellen-van-meene→2000, simone-nieweg/lidwien-van-de-ven→2010,
  miyako-ishiuchi/keizo-kitajima→1980）。card-data `era` と era ページ実配置が**14件ズレ**。サイトは単独配置
  （重複は rinko-kawauchi の 1990+2000 の1件のみ）。真の欠落（どの era ページにも不在）=jp-木村伊兵衛/gabriel-orozco/
  fabian-marti の3件。→ 配置・3欠落・rinko重複は**editorial判断**として Daisuke レビュー保留。
- **今回実施（Daisuke「実際の人数にして」）**：全 era ページの hero `Photographers <strong>N</strong>` が
  ハードコードで古い（1970=12表示/26実・1980=10/65・1990=8/66 等）→ **実際の表示カード数へ是正**。
  JA 8ページ手修正（1890→15,1910→14,1930→30,1950→25,1970→26,1980→65,1990→66,2000→23）→
  build_taxonomy_en.py --era 各個 で EN 再生成。1839/1870/2010 は既に一致。
- **検証**：全11 era で hero==cards（JA/EN とも）。card 数・配置・本文は不変（hero 数字のみ）。
  check_content_loss OK／preflight OK（WARN=avedon Biography 既知のみ）。
- **保留（要 Daisuke レビュー・URL 提示済）**：①era 配置の正本（card-data era vs ページ実配置）②3真欠落の補完要否
  ③rinko-kawauchi 重複の解消先。
- **wall-time**：（Daisuke 記入）

## 2026-06-28 — バックフィル#3: 石内都を星マップ(bin)へ追加（種別=other・軽量行）

- **確認**：石内都は個別ページ（JA/EN・本日刷新済）はあるが star bin に未登録（grep 0件）＝handoff のとおり星だけ欠落。
- **bin 構造**：`design/toptest-assets/d369d828-….bin` の `const PHOTOGRAPHERS = [...]`。本体48件はシングルクォート＋無引用符キー、
  直近追加5件（hosokura/nerhol 等）はダブルクォートJSON の混在。**直近形式（JSON）で nerhol の直後に1件追加**＝計54件。
- **データは既存ページから忠実取得（捏造なし）**：id=miyako-ishiuchi / name=Miyako Ishiuchi / nameJa=石内都 / nationality=JP /
  years=1947–（群馬県桐生市生まれ・birthDate 1947 を JA ページで確認）/ gender=女性 / era=1970 /
  **movements=[ドキュメンタリー, 日本写真]**（接続用の共有運動・bin で各53/13件使用＝星座リンク成立。**私写真は不使用**＝方針踏襲）/
  links・citations=SFMOMA artist ページ＋Getty "Postwar Shadows"（ページの出典から）/ context text・textEn はリード要約。
- **検証**：文字列考慮の括弧バランス（brace/bracket とも最終0・最小0で負化なし）、miyako entry を JSON.loads で妥当性確認、
  重複id なし、構造 `nerhol},miyako{…}];` 正。check_content_loss OK／preflight OK。bin diff +43/−6（−6 は nerhol 周辺の空行/末尾カンマ整形）。
- **注意**：bin は手編集が正本（ビルド不要・add_photographer は既存在籍で使えない）。`-backup.bin`（未追跡）は触らず。
- **wall-time**：（Daisuke 記入）

## 2026-06-28 — バックフィル#1続: era 配置の是正（17人・単独配置）+ 連鎖整合（種別=other）

- **判明**：card-data/リーフの era には誤バッチ（EntryNo110–119 CONCEPTUAL を機械的に era=1970 入力。hellen-van-meene は1972生で1970s不可等）。
  リーフ・card-data・era ページが三者食い違い＝機械決定不可。Daisuke 承認の表に従い**代表作・確立期の年代**で17人を確定。
- **era 配置（Daisuke 承認表どおり）**：1970←anders-petersen/miyako-ishiuchi｜1980←keizo-kitajima｜
  1990←simone-nieweg/naoya-hatakeyama/wolfgang-tillmans/yurie-nagashima/gabriel-orozco｜
  2000←an-my-le/barbara-probst/hellen-van-meene/lidwien-van-de-ven/rinko-kawauchi/mika-ninagawa/lieko-shiga/fabian-marti｜
  1930←jp-木村伊兵衛。**rinko の 1990+2000 重複は2000へ一本化**。orozco/marti は EXCLUDED_IDS だったが指示で追加。
- **仕組み**：era カードの idx はグローバル card-data idx・誤配置でも hint は本来 era 表示＝**カードは中身正で載るページのみ誤り**。
  → `<article>` の cut/paste 移動（balanced抽出）＋ hint を移動先 era に統一。3追加は archive カードを era 形式へ変換。
- **連鎖整合**：①card-data era 9件更新＋orozco/marti の nationality(MX/CH)・metaJa 補完（生年はサイト未記載＝捏造せず国のみ）
  ②CONCEPTUAL バッチの壊れ metaJa（"1970s/1970年代"）を era カードの正値（country・生年）で card-data/archive/cards-archive 統一
  ③archive/cards-archive の data-era 9件＋orozco/marti に data-country/data-nationality 付与
  ④全 era ページ hero＋サイドバー Photogs を実カード数へ（前回 hero のみ→今回サイドバーも）
  ⑤EN 再生成：build_archive_en＋build_taxonomy_en(9 era)＋国 JA/EN(japan/germany/netherlands/united-states＝並び替え、
  mexico/switzerland＝orozco/marti 新規メンバー)。⑥EN archive 国メタ用に build_archive_en の COUNTRY_CODE に メキシコ/ベトナム追加＋
  tr_meta に単独国名分岐（orozco "メキシコ"→MX 等）。⑦星 bin は miyako=1970(target) で既に整合・他16は bin 非在籍。
- **検証**：17人すべて単独配置（JA/EN）・era 全11で cards==hero==Photogs（JA/EN）・era 横断で重複ゼロ・国別 hero==cards・
  archive/en-archive 299・article 開閉balance全OK・追加3カード整形正常・EN国メタ VN/US・MX・CH。check_content_loss OK。
- **既知 preflight FAIL（intended・push時 `--no-verify`要 Daisuke 確認）**：eras/1980(133→129)・eras/2010(25→17) の per-page
  カード減少＝他 era への**移動**であり実消失でない（移動先在＋総数保存を検証済）。
- **未対応（要判断・別surface）**：誤バッチ写真家のリーフページ era 表記（eyebrow/Period の "1970s / 1970年代"）は
  多箇所散在で一括編集リスク高につき今回は未変更。元々事実誤りで、JA/EN リーフ生成も絡む別タスク。
- **wall-time**：（Daisuke 記入）

---

## 2026-06-30 — トップ虫眼鏡検索を全アーカイブ化（other）

- **type**：other（バグ修正・JSのみ）
- **bug**：`index.html` / `en/index.html` のヘッダ虫眼鏡検索が、検索インデックスを
  静的 `.pc-card`（DOM上の TOP12 のみ）から構築していたため、TOP12 以外＝新規追加を含む
  約287名がヒットせず「該当なし」になっていた。カードビューのツールバー検索・archive.html・
  写真家ページのサイドバー検索は `card-data.json`（全299名）を参照しており正常だった。
- **手作業点**：1（`searchIndex` 静的構築を `buildSearchIndex()` 関数化し、`cvPhData`+`cvMvData`
  〔card-data.json 由来〕優先・未取得時のみ DOM フォールバックへ。`runSearch` の参照を差し替え）。
- **サーフェス変更数**：2ファイル（index.html / en/index.html・各 +11/-2 行）。
- **検証**：ローカルサーバ＋ブラウザ実機。修正後、虫眼鏡で 石内都/Nerhol/川内倫子/フランス13件
  ヒット・nonsense は「該当なし」。EN も Ishiuchi/Nerhol/Moriyama ヒット（href は /en/ 配下の
  EN 個別ページへ解決・存在確認済）。check_content_loss / preflight 通過。
- **残（データモデル制約・今回対象外）**：card-data の国名が日本語（metaJa）のため
  EN 側で "United States" 等の英語国名検索は全検索共通で 0 件。movement 名（例「プロヴォーク」）も
  per-photographer フィールドが無く全検索共通でヒットしない（channel は英語カテゴリ名のみ）。
- **wall-time**：（Daisuke 記入）

---

## 2026-07-01 — link integrity チェックの整理＋preflight実ガード化（other）

- **type**：other（スクリプト整理・preflight配線修正のみ、ページ本文は不変更）
- **bug**：`scripts/check_photographer_link_integrity.py` が冒頭で実行禁止の
  `generate_photographer_pages` に依存し、旧構造（`<section class="section"><h2>関連作品</h2>`
  等）を基準に検査していたため、v5.1 現行構造（`ph-section` / `ph-works-links` / `ph-section__name`）
  へ移行済みの現行ページで常に誤検出していた（作品欄44件＝22名×2言語＋Biography先頭一致2件＝計46件、
  実害ゼロ）。preflight 側もこれを「既知ノイズ・非ブロック」として丸ごと無視しており、本物のリンク
  退行が起きても検知できない状態だった。
- **対応**：①旧ジェネレータ依存・overrides.js 基準の作品欄検査（WORKS_REQUIRED_IDS /
  RESTORED_EXTERNAL_LINK_IDS ループ）を除去。②h1と写真集見出しの照合（`<h2>...Photobooks</h2>`）は
  現行ページに該当構造が存在せず恒久的に不発の死んだ検査だったため除去。③1文字外部リンクテキスト検査
  はセレクタ非依存で現行ページでも有効なため維持。④Avedon⇄Penn の Biography 先頭一致・本文混入検査は
  セレクタを現行 `ph-section__name`/`essay` 構造へ更新し維持（相互混入の逆方向チェックも追加）。
  ⑤`scripts/preflight.py` の `run_existing_check()` を非ブロックの `known_warnings` 蓄積から
  `hard_failures` 蓄積（実ガード）へ変更、既存の1文字リンク用トークンスキャン workaround も
  本チェックが blocking になったため撤去。
- **手作業点**：0（ページ本文は不触。スクリプト2本のみ変更）。
- **サーフェス変更数**：2ファイル（scripts/check_photographer_link_integrity.py・scripts/preflight.py）。
- **検証**：`check_photographer_link_integrity.py` 単体 exit 0（46→0件）。`preflight.py` exit 0
  （このチェックが hard_failures 経路でグリーン通過することを確認）。`check_content_loss.py` exit 0。
- **wall-time**：（Daisuke 記入）

---

## 2026-07-01 — movements 掲載漏れ監査＋backfill（種別=other・軽量行）

- **対象**：正本（photographers.js／-supplement.js／-manual-additions.js の movements[] 統合290名）と
  movements/*.html 31枚を突き合わせ、掲載漏れ・逆ドリフトを監査。小規模backfill5ページ・計14名を追加。
  社会ドキュメンタリー（annan/domon/lange/paul-geniaux/sander/tomatsu 6名）・モダニズム
  （irving-penn/jp-中山岩太/jp-安井仲治 3名）・ピクトリアリズム（jp-安井仲治/jp-野島康三 2名）・
  私写真（araki/masahisa-fukase 2名）・リアリズム写真（domon 1名）。カード内容は card-data.json の
  nameJa/nameEn/metaJa/ledeJa/channel/tags/style/artText/hintText を転記。
- **対象外（Daisuke判断）**：コンセプチュアルアート（正本115・掲載7）とドキュメンタリー（正本37・掲載8）は
  規模が桁違いで、ページが1960-70年代の狭い歴史的運動として書かれている一方、正本タグは写真史全般へ
  広く付与されており性質が異なる。ページ性格を維持し今回は対象外。逆ドリフト14件（stieglitz/moholy/
  salgado/goldin 等、正本 movements[] に無いがページには掲載）も現状維持で確認のみ・変更なし。
  `コンセプチュアル`(37名)と`コンセプチュアルアート`(115名)が別タグとして併存している点は別途要検討。
- **副産物**：jp-木村伊兵衛はリーフページが存在し Movement=リアリズム写真 を明記しているが、3つの
  movements[] 正本ファイルのどこにもエントリが無い（build_taxonomy_en.py も同一警告＝MISSING CARDS）。
  掲載自体は正しいが正本データにこの写真家が丸ごと欠落。報告のみ・対応せず。
- **サーフェス変更数**：10ファイル（JA 5・EN 5、build_taxonomy_en.py --slug で個別再生成）。
- **検証**：各対象ページで カード数==hero==サイドバー件数を確認（13/11/10/6/2）。check_content_loss.py OK。
  preflight.py OK（EN側5件は「直接編集疑い」WARNのみ＝写真家カードがJA HTML由来でJSON側は不変という
  既知の偽陽性パターン、他era backfillと同型）。無関係ページの巻き込みなし（git diff --stat で確認）。
- **wall-time**：（Daisuke 記入）

---
## 2026-07-01 — 誤バッチ写真家9名のリーフera表記backfill（種別=other・軽量行）

- **対象**：commit 3304539c8 で card-data era を訂正した9名（an-my-le/barbara-probst/
  hellen-van-meene/lidwien-van-de-ven/simone-nieweg/gabriel-orozco/naoya-hatakeyama/
  rinko-kawauchi/keizo-kitajima）のリーフページ(photographers/*.html)側のera表記
  （title/og/twitter・hero Period・hero Years・entry-meta Period・side-meta Period）を
  新eraへ統一。rinko-kawauchiは既に正しく変更不要。本文プロース中の活動期記述（例:
  「1980年代から…」）は事実記述として据え置き、機械一括置換はせず1人ずつ判断。
- **副産物発見**：gabriel-orozcoのentry-meta（`<dl class="ph-entry-meta">`側のみ、
  サイドバー側は無事）で `dt>Country` に国名でなくera値（旧"1980s / 1980年代"）が入り
  `dt>Years` が空という既存の構造バグを発見。今回はera数値のみ新eraへ更新し、
  dt/ddの誤対応自体は範囲外として温存（要Daisuke判断）。
- **EN反映**：8名分 `build_photographers_en.py --slug <id>` で再生成（JSON側は無変更のため
  preflightは「EN直接編集疑い」WARN×8＝既知の偽陽性パターン、他era backfillと同型）。
- **サーフェス変更数**：16ファイル（JA 8・EN 8）。
- **検証**：`check_content_loss.py` OK。`preflight.py` OK（HARDなし、WARNのみ＝上記EN偽陽性＋
  an-my-le側の既存supref[29]欠損cite・今回変更とは無関係の既知データ不備）。
  `git diff --stat` で対象16ファイル以外の巻き込みなしを確認。
- **wall-time**：（Daisuke 記入）

---

### 2026-07-01 — 運動「ニュー・トポグラフィックス」新設＋4名再分類（other / コンセプチュアルアート解体1運動目）
- **内容**：新運動ページ movements/ニュー・トポグラフィックス.html 新規（コンセプチュアルアート.html雛形・
  本文は出典準拠ドラフト cite4本）。frank-van-der-salm/takashi-homma/john-riddy→ニュートポ、
  simone-nieweg→既存デュッセルドルフ派へ移動。本文・§REL不介入（機能タグのみ）。
- **サーフェス**：JS(supplement)4名・leaf機能タグ4枚・星bin(d632c32e 4名+ffc7bdc4 META)・data/movements.js・
  build_taxonomy_en.py 4辞書・taxonomy-en-content.json sections・photographers-en-content.json SEO36箇所・
  card-data.json tags4名・cards-archive/archive/eras静的カード・EN再生成一式＝計27ファイル。
- **bug/発見（2件）**：①EN運動ページはtaxonomy-en-content.json/ABSTRACTS_EN/THESES_EN未登録だとJA本文が
  fallbackで残る（検出→3系統登録で解消）②build_archive_en.py GENRE_TAG未登録だとSystemExit（1行追加）。
  ③既知メモの「card-data.jsonはmovement無関係」は誤り＝tags[]が運動名を保持しカード面の正（メモ訂正済）。
- **手作業点（3）**：①新ページ本文ドラフト（機械化対象外）②EN builder 4辞書＋JSON sections のEN文（同）
  ③era1990のsimoneカード既存ドリフト（誤カナ・旧タグ）の個別判断修正。
- **検証**：check_content_loss OK / preflight OK（WARN3=EN再生成の既知偽陽性）/ カード面・leaf機能タグ・
  星binの残存ゼロをスクリプト監査 / git diff 25M+2untracked=全て対象内。
- **分業**：fable監督・Sonnetサブエージェント（カードtags置換～EN再生成～検証、91 tool uses / 約6.7分）。
- **wall-time**：（Daisuke 記入）

### 2026-07-01 — ニュートポ第2弾: 1975年展出品者3名追加（other / Daisuke指摘起点）
- **内容**：robert-adams `[]`→ニュートポ / lewis-baltz `[]`→ニュートポ / stephen-shore `['コンセプチュアル']`→
  ニュートポ＋ニューカラー（ニューカラーページ1→2名）。becherは現状維持（Daisuke決定）。
- **起点**：Daisukeの「ニュートポにロバートアダムス入ってなくない？」→ 調査で**プール定義の穴**発見＝
  厳密一致抽出が別名`'コンセプチュアル'`単独30名と無所属`[]`27名を取りこぼし。恒久ルール化（新運動ごとに
  全体スキャン＋確認）をmemoryへ。
- **サーフェス**：JS・星bin・card-data tags・leaf機能タグ3枚（adams/baltzはtitleのera1970テーマ語置換＋
  eyebrow/breadcrumb/kw/chip補完、shoreは別名→2運動化）・静的カード3面・ニュートポページ+3カード(3→6)・
  ニューカラーページ+1カード(1→2)・EN JSON SEO 27箇所・EN再生成（archive→taxonomy→photographers順）。
- **手作業点（1）**：era1970のshoreカードledeに旧つづり「ニュー・トポグラフィクス」が既存（タグのみ正式つづりで
  統一・ledeは不変・要将来判断）。
- **検証**：残存ゼロ監査 / check_content_loss OK / preflight OK（WARN5=EN再生成の既知偽陽性）/
  星bin差分=意図7名+META1行のみをdiffで確認。
- **分業**：fable監督・Sonnet委譲（151 tool uses / 約12分）。
- **wall-time**：（Daisuke 記入）

## 2026-07-02 — lieko-shiga（update / 既存刷新・idx261・era2000）

- **wall-time**：（Daisuke 記入）
- **bug**：0（engine 正常。素材側に review-preview の rev19/20/21 span が JA/EN 計75個混入＝素材品質問題、下記手作業3）。
- **手作業点（実測）**：
  1. **バックアップ**：JA+EN 両ページを -backup.html にコピー。
  2. **spec.json 手作成**：derive_spec から years/period(`2000–2010s`)/channel/era/idx 引き継ぎ。movements は素材の
     「日本現代写真」がページ非実在のため採らず、既存の ステージド写真 のみ（movementSlugJa 同値・リンク切れ回避）。
  3. **rev-highlight 除去**：素材 JA/EN 双方に rev19/20/21 span 計75個混入。importer は未知クラスで素通り
     → JA レンダ出力・EN bundle エントリ双方からテキスト保持で除去（ネスト対応 innermost-first）。
  4. **§REF/§REL carry-forward**：新素材は §REF「準備中」・§REL なし → backup から MoMA/Getty Iris 外部リンク2件を
     §REF へ、ステージド写真 の §REL 1件を splice（EN site_directory_html は field-merge で保全）。
  5. **EN field-merge**：bundle-to-en 出力を en-content.json 既存エントリへ空値スキップで merge
     （photobooks/external_links/footer/jsonld/site_directory 等の既存値保全・diff は lieko ブロックのみ確認済）。
  6. **ui-terms 追加 1件**：works_labels「Art Platform Japan - 螺旋海岸」→ Rasen Kaigan（untranslated WARN 解消）。
- **サーフェス変更数**：4ファイル更新（JA/EN 個別ページ・en-content.json・ui-terms.json）。card-data/supplement.js/
  star bin/archive/era/国/運動は不触（既存写真家）。未追跡=backup 2件+spec 1件（stage しない）。
- **フィデリティ**：本文 773→11,169字・出典 3→33・sup-ref 5→63。JA==EN cite 33 一致・dangling 0（両言語）。
  keywords は engine 改善どおり bundle 由来 8語自動（sidebar 先頭4）。description は lead 由来自動充填。
  Period 3箇所 `2000–2010s` 保持。
- **検証**：check_new_photographer OK / check_content_loss OK / preflight **FAIL 1件**＝
  「SFMOMA リンク消失 `.../artist/lieko_shiga/`」＝実体は URL 大小文字変更のみ（新は `Lieko_Shiga`・同一ページ・
  SFMOMA リンク自体は増加）＝content-loss ガードの case-sensitive 偽陽性。push 時 Daisuke 確認の上 --no-verify 案件。
  WARN 2件＝nosnippet 9→8/8→7（prep-block→実コンテンツ置換の正当減少・miyako と同型）。
- **発火した engine 改良**：keyword bundle 由来注入・description 自動充填・Period spec 化（いずれも正常動作）。
- **分業**：fable監督・Opusサブエージェント実装（41 tool uses / 約5.7分 / subagent約122kトークン）。

---

## 2026-07-02 — importer rev多桁span対応（lieko-shiga摩擦の源流つぶし・種別=engine・軽量行）

- **起点**：lieko-shiga刷新で素材の `rev19/20/21` span 計77個（rev19×35/rev20×29/rev21×13）が
  unwrap も self_check 残存assertも**両方すり抜け**、手動除去が必要になった。
- **原因**：`import_chatgpt_photographer.py` のrev処理4正規表現が `rev[0-9]`（1桁限定）。
  2桁クラスは REV_OPEN_RE 不一致で素通り、self_check も同パターンのため検知不能＝盲点が対称。
- **対応**：4箇所（REV_OPEN_RE / REVIEW_CSS_RULE_RE / self_check残存チェック2本）を `rev[0-9]+` へ。
  `test_importer_scaffold_inject.py` に `test_unwrap_rev_spans_multidigit`（多桁＋ネストunwrap・
  非revスパン保持・self_checkの多桁残存検知）を追加。
- **検証**：M4決定論テスト＋新テスト全PASS / lieko素材の再render（scratchpad出力のみ）でrev残存0 /
  preflight OK / check_content_loss OK / 差分2ファイルのみ。
- **分業**：fable監督・Sonnet委譲（初回1箇所で停止→再指示で完遂、計12 tool uses / subagent約79k
  トークン=うち約39kは停止分の無駄。この規模の数行修正は委譲オーバーヘッドの方が高い可能性あり）。
- **wall-time**：（Daisuke 記入）

---

### 2026-07-02〜03 — 運動「スティルライフ」新設＋6名再分類（other / コンセプチュアルアート解体2運動目）
- **内容**：movements/スティルライフ.html 新規（EN=Contemporary Still Life / slug contemporary-still-life・cite4本）。
  laura-letinsky / takashi-yasumura / valerie-belin / gabriel-orozco / anuschka-blommers-niels-schumm / roe-ethridge の
  6名を単独タグ/別名タグ→スティルライフへ。tillmans/shahbazi/rdland/mouleneはレビューで据え置き。
- **プール拡張初適用**：厳密105名に加え別名30名・無所属27名を含む155名から候補化（恒久ルール初回）。
- **bug/発見（3）**：①Sonnet委譲エージェントが実作業せず幻の再委譲→2回の再指示で完走（委譲プロンプトに
  「Agent系ツール禁止」を明記すべき教訓）②ffc7bdc4星binでスティルライフ行が既存行と同一行に連結される書式欠陥
  →監査で検出し改行修正③出典URL: MoMA /artists/ はcurl/WebFetch双方403でbot遮断＝検証不能→検証可能な
  Gagosian頁へ差し替え（AIC letinsky/Thames&Hudson/MoMA orozco展caléndarは200検証済）。
- **orozco特殊形**：title運動語なし→title不触。en-content JSONにキー無し→EN WARNは既知偽陽性。entry-metaバグ温存。
- **検証**：全カード面・leaf機能タグ・星binの残存ゼロ（channel/§REL/本文の正当残存は除外判定）/
  check_content_loss OK / preflight OK（WARN3=既知偽陽性のみ）/ 対象27M+新規2のみ巻き込みゼロ。
- **分業**：fable監督・監査（出典URL自主検証・bin書式修正含む）、Sonnet実装（計3ラウンド・セッション上限で1回中断）。
- **wall-time**：（Daisuke 記入）

（次の実案件からはこのテンプレで追記。空欄は「測れた範囲だけ」でよい。）

---

### 2026-07-03 — 運動「ポストインターネット」新設＋5名再分類（other / コンセプチュアルアート解体3運動目）
- **内容**：movements/ポストインターネット.html 新規（EN=Post-Internet Photography / slug post-internet-photography・cite5本、
  Vierkant論考PDF/UCCA2014展/New Museum(Ulman)/Aperture(Photography Is Magic)/Tate(Performing for the Camera)＝全URL挿入前検証済）。
  lucas-blalock / kate-steciw / artie-vierkant / sara-vanderbeek / amalia-ulman の5名を別名タグ「コンセプチュアル」→ポストインターネットへ。
  quinlan/eaton はレビューで見送り（素材主義的抽象・光学プロセス＝ネット流通と別軸）。mcginley はインティメイト候補へ送り。
- **命名調査**：Daisuke質問「世界共通の用語か」→Olson(2006–08)/McHugh(2009)/Vierkant(2010)/UCCA(2014)/Cotton『Photography Is Magic』(2015)で
  確立済みと確認。「ポスト写真」(Mitchell/Fontcuberta系の別概念)は併記せず切り離し（Daisuke承認）。
- **プール実測**：単独97＋別名27＋無所属25＝149名（正パーサ3条件）。プール外の全サイトledeスキャン＝該当ゼロ。
- **bug/発見（2）**：①Sonnet の step⑩ 一括regexが非greedy `.*?` で無関係カード30枚超を破損→Sonnet自身が diff --stat で検出し
  checkout--で復旧・article境界分割で再実行（最終diffは対象のみ）②era2000 EN再生成が志賀理江子の旧EN lede既存ドリフトを
  巻き込み→1行手動revertでスコープ維持（**既存ドリフトとして未解消・次のera2000再生成時に再浮上する**）。
- **教訓の効果**：委譲プロンプトに「Agent系ツール禁止」明記→幻の再委譲ゼロ・1ラウンド完走（前回3ラウンド）。
- **検証**：星bin=META1行追加＋d632c32e値5箇所のみ / 全カード面・leaf機能タグ置換済（channel/§REL/本文の正当残存のみ）/
  check_content_loss OK / preflight OK（WARN2=既知偽陽性）/ 26M＋新規2のみ巻き込みゼロ。
- **分業**：fable監督・監査（命名調査・出典検証・支給文字列作成・監査）、Sonnet実装（1ラウンド完走・216k tokens・160 tool calls・約12分）。
- **wall-time**：（Daisuke 記入）

## 2026-07-03 インティメイト・ライフ新設・12名再分類＋mvt-nav相互リンク一括更新（コンセプチュアルアート解体4運動目・最終）
- **対象**：新運動「インティメイト・ライフ」(Intimate Life / intimate-life) 新設。12名再分類=larry-clark/anders-petersen/
  goldin/elina-brotherus/diana-scheunemann/richard-billingham/j-h-engstrom/wolfgang-tillmans/manfred-willmann/
  paul-albert-leitner/hellen-van-meene/ryan-mcginley。goldinのみプール外（プライベート写真alias→私写真から移設・
  私写真ページ6→5名）。tillmansは3回目審査で採用（Cotton "Intimate Life"章の代表格＝最後の受け皿）。
- **命名**：JA/EN/slugともCotton章名準拠「インティメイト・ライフ」（"Intimate Photography"はブドワール検索衝突で不採用・Daisuke確定）。
- **差分**：修正49＋新規2（movements/インティメイト・ライフ.html、en/movements/intimate-life.html）＋nav一括（JA35＋EN34）。
  出典5本=Luhring Augustine/Aperture/MoMA calendar/MACK/Thames&Hudson（全URL WebFetch検証済・MoMA /artists/不使用）。
- **mvt-nav一括**：4運動完成を受け全35運動ページのnavを35項目正準ストリップへ統一（自運動is-active・ニュートポは
  デュッセルドルフ派の前・他3つは末尾）。EN全35slug再生成。
- **監査での検出・修正3件**（fable）：①petersen title旧era テーマ語残存→adams前例に合わせJA/EN SEO置換
  ②goldin側chip/kw欄がリンクなしspan（旧プライベート写真構造の引き継ぎ）→リンク化 ③私写真.htmlのgoldin本文言及3件=
  本文不介入原則で意図的据え置き（john-riddy前例と同型）。
- **地雷実績**：(g)志賀理江子era2000 ENドリフト=今回意図的更新として取り込み（Daisuke事前承認枠）。(h)scheunemann dual国籍
  Country欄=巻き戻りなし。billingham出典番号不連続[1,3,4,5]=既存バグ（本件と無関係・未対応）。
- **検証**：星bin=META1行＋12名のみ / check_content_loss=goldin意図的WARN1のみ / preflight OK（WARN=EN再生成の既知偽陽性）。
- **分業**：fable監督・監査（相談・命名・提案マップ・出典検証・支給文字列・監査修正3件・nav一括）、Sonnet実装
  （プール抽出45k＋本体実装315k tokens・計226+10 tool calls・約20分・1ラウンド完走）。
- **wall-time**：（Daisuke 記入）

## 2026-07-03 — 既存運動へ25名再分類（コンセプチュアルアート解体・第2弾＝新運動ページ作成なし・種別=other・軽量行）
- **対象**：単独タグ/空movementsの25名を既存13運動へ再分類（新運動ページなし）。FSA写真+5 / デュッセルドルフ派+2 /
  ニューカラー+3 / ストリート写真+4 / フォトジャーナリズム+2 / ストレート写真+1（weston既掲載） / モダニズム+1 /
  ピクチャーズ世代+1 / ステージド写真+4 / シネマトグラフィック写真+1 / ドキュメンタリー+1 / カラー写真+1 / タイポロジー写真+1。
  dual6名=meyerowitz/weston/levine/demand/casebere/graham（levine/demand/casebereは第2タグにコンセプチュアルアート維持）。
- **面**：supplement.js / 星bin(d632c32e。dcf38762は写真家12エントリにmovementsありだが25名該当なし・fbdfe095はcuratedConnections手書きペアでラベル整合のため、いずれも不触=fable監査で裏取り済) / JA leaf25枚機能タグ
  （標準型10=シェリー・レヴィーン型置換・eraテーマ語型15=adams/petersen前例・機関chip型4=運動chip先頭挿入+機関chip降格） /
  13運動ページカード+chips+件数3箇所 / card-data.json / archive+cards-archive+eras6 / EN JSON SEO 24名×7フィールド
  （weston EN=手書きタイトル保持で不触） / EN再生成（archive+taxonomy13+6+photographers25）。
- **地雷実績**：(h) ben-shahn/dorothy-bohm Country「リトアニア」和訳戻り2件revert（seymour/delano発生なし）。
  (g) era EN再生成の無関係ドリフト=なし（diffはtags/data-searchのみ）。
- **検証**：check_content_loss=OK / preflight=OK（WARN=EN再生成の既知偽陽性のみ） / 13運動ページ cards=hero=Photogs=chips 全一致 /
  件数ドリフト=実カード基準で存在せず（旧hero=旧実数一致・新hero=旧+追加数どおり）。
- **wall-time**：（Daisuke 記入）
- **分業**：fable監督・監査（提案マップ25名・dual/単独の判定・recon・委譲・監査=dcf38762実態裏取り含む）、
  Sonnet実装（セッション上限で1回中断→state実測+SendMessage再開で完走・計537k tokens・114 tool calls・約21分）。
- **wall-time**：（Daisuke 記入）

## 2026-07-03 — コンセプチュアルアート正規メンバー確定＋表記正準化（解体タスク2・種別=other・軽量行）
- **対象**：(a)タグから除去3名（mapplethorpe/pieter-hugo/mayumi-hosokura・他タグ残存）＋ページからカード除去 /
  (b)無所属化3名（seydou-keita=era1950テーマ語・eileen-quinlan/jessica-eaton=era2000テーマ語） /
  (c)ステージド写真へ移送4名（kaoru-izima/michael-janiszewski/sonja-braas/jean-pierre-khazem） /
  (d)表記正準化9名（kruger/sherman=多タグ内置換・sophie-calle/erwin-wurm/shannon-ebner/nikki-s-lee/james-welling=
  単独置換＋ページ掲載・sharon-lockhart/rashid-johnson=正準化のみ）。コンセプチュアルアートページ8−3＋17＝22名
  （A組12名=JS不変・掲載のみ）・ステージド写真7→11名。
- **面**：photographers.js+manual-additions.js+supplement.js / 星bin（d369d828=4名・d632c32e=14名。dcf38762=19名該当なし・
  fbdfe095=名前リストのみで不触） / JA leaf19枚機能タグ（title×3/meta/JSON-LD/ph-abstract定型文/breadcrumb/eyebrow/
  ph-kw/side-chip。無所属型=doisneau/kollar前例の空欄形・Channel行不介入） / 両運動ページカード+hero+chips
  （22・11一致） / card-data.json（機関・国タグ保持） / archive+cards-archive+eras6面 / EN JSON SEO 17名
  （sherman/mayumi-hosokura=SEO言及なしで不変・pieter-hugo/krugerはdescription内タグ列も修正） /
  EN再生成（archive+taxonomy2+eras6+photographers18・sherman=手書き保護スキップ→EN HTML直接2行修正=lee-miller前例）。
- **地雷実績**：(h) seydou-keita EN Country「マリ」和訳戻り1件revert（他発生なし）。(g) era再生成の無関係ドリフト=なし
  （JA/EN diffともtags/data-searchのみ・19名分と一致）。
- **残存チェック**：'コンセプチュアル'単独=19名スコープでJS/card-data 0件（残5件=sugimoto/morimura/hausswolff/sassen/
  mikhailov等スコープ外・aliasマップ行は保険で維持）。「コンセプチュアルアートアート」=全域0件。
- **検証**：check_content_loss=WARN2（kruger/mapplethorpe abstract定型文=意図的変更のみ） / preflight=WARN（EN再生成の
  既知偽陽性）＋FAIL1（sharon-lockhart dangling cite=既存バグ・HEAD比較で本件差分と無関係を確認済） /
  両ページ cards=hero=Photogs=chips 全一致（22/11）。
- **メモ**：eras/1970 mapplethorpe名「マッピルソープ」誤字（既存・不触）。mayumi-hosokura EN ph-kw=keywords_htmlが正本で
  SEO headフィールド外のため据え置き（JA/EN不整合1件・要判断）。en/movements/pictures-generation.html等の他運動ページの
  kruger/shermanカード旧表記=「他の運動ページ不変」原則で据え置き。
- **fable監査追記**：①push阻害FAIL=sharon-lockhart宙吊りcite（既知バグ・今回leaf接触で発火）→本文が名指しする出典3本
  （Hammer 2009展/公式スタジオ/MCA 2001回顧展・全URL WebFetch検証済）で出典欄を修復しpreflight exit 0へ。EN側はsup-ref
  リンク自体なし=自己整合で不触。②hosokura EN側side-chip「conceptual art」1個を手維持EN前例（sherman方式）で直接除去
  （§REL解説文のConceptual Art言及は本文不介入原則で意図的据え置き）。
- **分業**：fable監督・監査（提案マップ・lockhart出典修復・hosokura EN整合・監査）、Sonnet実装（watchdog停止1回→state実測
  +SendMessage再開で完走・計333k tokens・375 tool calls・約63分）。
- **wall-time**：（Daisuke 記入）

## 2026-07-04 — lieko-shiga § REF 写真集リンク追加（種別=other・軽量行）
- **対象**：§ REF「さらに読む / Further reading」に写真集ラベル＋Amazonアフィリエイトリンク4冊を追加（JA/EN各4冊・計8リンク）。
- **面**：photographers/lieko-shiga.html（`ph-rel-label` 直前へ挿入）・en/photographers/lieko-shiga.html（同構造・EN手組みページのため直接編集）。
- **本文根拠**：4冊とも既存本文（螺旋海岸=北釜での中心的仕事、CANARY=2000年代半ばの初期代表作、Blind Date=丸亀市猪熊弦一郎現代美術館個展、Lilly=CANARYと同時期の初期作品集）に基づくnote文で新規事実の追加なし。
- **検証**：`git diff --stat` で対象2ファイルのみに差分を確認。amzn.to URL 8本を目視突合（JA4/EN4・取り違えなし）。
- **wall-time**：（Daisuke 記入）

---

## 2026-07-05 — yurie-nagashima（update / 既存刷新・idx245・era1990）

- **wall-time**：約13分（Daisuke 申告・2026-07-05）
- **bug**：0（engine 正常。素材側に revision-* span 混入＝素材品質問題、下記手作業3）。
- **手作業点（実測）**：
  1. **バックアップ**：JA+EN 両ページを -backup.html にコピー。
  2. **spec.json 手作成**：derive_spec から years/period(`1990–2000s`・素材の`1990s—2020s`は不採用)/era/idx 引き継ぎ。
     movements は既存 chip `私写真`/`フェミニズム写真` を carry-forward（JA/EN 運動ページ実在確認済）。
  3. **revision-* span 除去**：素材 JA/EN 双方に `revision-fifth/third/sixth/red/fourth/new` span 計85個/ファイル混入。
     07-02 の engine fix（rev多桁span対応）は `rev[0-9]+` 数字形のみ対応で**語形 `revision-<word>` は素通り**
     → JA レンダ出力・EN バンドル出力双方からテキスト保持・ネスト対応(innermost-first)で除去。残存0検証済。
     **2件連続発生＝importer unwrap を `revision-*` 語形へ拡張するか、素材プロンプトで rev-highlight 抜き出力を徹底する価値あり**。
  4. **carry-forward 不要**：素材が §REF(13リンク)/§REL(6件=写真家4+運動2)/出典(38) すべて充実・「準備中」マーカー0。
     keyword chip は素材 rich 版6語（engine 改善どおり bundle 由来）。
  5. **EN field-merge**：bundle 出力を en-content.json 既存エントリへ空値スキップ merge（更新15フィールド・
     保全4=photobooks 229/external_links 660/footer 468/jsonld 2056）。他 slug 差分0 assert・末尾改行なし dump。
  6. **ui-terms 追加 2件**：works_labels「TOP Museum - 展覧会作品」「TOP Museum - 黄色い野生の花」
     （untranslated WARN 2件解消・EN素材の "Exhibition Works"/"Yellow Wildflowers" 表記に統一）。
- **サーフェス変更数**：4ファイル更新（JA/EN 個別ページ・en-content.json・ui-terms.json）。card-data/supplement.js/
  star bin/archive/era/国/運動は不触（既存写真家）。未追跡=backup 2件+spec 1件（stage しない）。
- **フィデリティ**：本文 787→9,849字・出典 3→38・sup-ref 5→88・§REL 2→6・作品リンク 0→3。
  **JA==EN cite 38 / supref 88 一致・dangling 0（両言語）**。Period 3箇所 `1990–2000s` 保持・description lead 由来自動充填。
- **検証**：check_new_photographer OK / check_content_loss OK / preflight **OK・FAIL 0**。WARN 2件のみ＝
  nosnippet JA 9→8 / EN 8→7（prep-block→実コンテンツ置換の正当減少・lieko/miyako と同型）。
  GA/canonical/hreflang/OG/JSON-LD 引き継ぎ・§REL 全リンク（JA root絶対形式・EN /en/ 形式）の実在を監督側で独立再確認。
- **発火した engine 改良**：keyword bundle 由来注入・description 自動充填・Period spec 化（正常動作）。
- **分業**：fable監督・Opusサブエージェント実装（48 tool uses / 約6.4分 / subagent約68kトークン）。

---

## 2026-07-05 — importer時間短縮①②実装（yurie実測起票の源流つぶし・種別=engine・軽量行）

- **① revision-* 語形unwrap拡張**：rev処理の正規表現4箇所を共通トークン `REV_CLASS_PAT`
  （`rev[0-9]+|revision-[a-z0-9]+(?:-[a-z0-9]+)*`）へ統一し、yurie素材で85個/ファイル手除去した
  `revision-fifth` 等の語形に対応（数字形は07-02対応済）。self_check の残存検知・レビューCSS除去も
  同トークン化＝盲点の対称性を排除。`test_unwrap_revision_word_spans` 新設（語形unwrap・ネスト・
  非rev保持・self_check検知）。**yurie実素材で検証＝JA/EN各 rev span 55→0・CSSセレクタ残0・
  span開閉均衡・render指標が committed ページと一致**。spec.md §13 に「レビュー用ハイライトを
  素材に含めない」源流カット項を追記。
- **② --prepare 実装**：`--update-existing --prepare` で update案件冒頭の定型準備
  （JA/EN→-backup.htmlコピー・derive_spec→scripts/<slug>-spec.json書出）を一括化。
  **既存 backup/spec は上書きしない**（変更前状態の保全が目的のため）。period/movements の
  人間判断は書出後のspec編集に残す。yurieで両パス実機検証（既存スキップ／新規作成→git復元で原状回復）。
- **検証時ヒヤリ**：新規作成パス検証でJA/EN backupを同一scratchdirへ退避→同名衝突でJA原本消失
  →git履歴(a83f49c6e^)から完全復元・cmp一致確認済。教訓＝同名ファイルの退避はサブディレクトリを分ける。
- **サーフェス変更数**：3ファイル（import_chatgpt_photographer.py / test_importer_scaffold_inject.py /
  importer-scaffold-inject-spec.md）。ページ本文・正本は不触。
- **検証**：importer全テストPASS / check_content_loss OK / preflight OK。
- **wall-time**：（Daisuke 記入）

## 2026-07-05 — lieko-shiga EN写真集AmazonリンクのJSON同期（種別=other・軽量行）

- **対象**：264beb05a でEN HTMLへ直接追加されたAmazonリンク4冊が EN正本 `photobooks_html` 未反映＝`--force`再生成で消失する状態を解消。
- **面**：data/photographers-en-content.json のみ（1フィールド・-1/+1行）。§REFのAmazon 4冊は `rebuild_further()`→`parse_photobooks()` 経由の `photobooks_html` 由来、MoMA/Gettyは `external_links_html` 由来（不触）と特定。
- **検証**：再生成HTMLが現行と**byte一致**（cmp＋監督側の独立再ビルドでも差分0）。他slug差分0・check_content_loss OK・preflight OK。
- **分業**：fable監督・Sonnetサブエージェント実装（14 tool uses / 約2.9分 / 約46kトークン。初回spawnが誤待機停止→再指示1回）。
- **wall-time**：（Daisuke 記入）

## 2026-07-05 — mika-ninagawa 刷新（update・新素材差し替え）＋③④実装初実走＋Amazonリンク13本

- **種別**：update（既存815字→新素材6143字の全文刷新）。素材=re-photographer/mika-ninagawa.html（JA/EN・v5.1 ph-*）。
- **③④をこの案件で実装**（Daisuke指示どおり実案件検証しながら・Opusサブエージェント実装/fable監督）：
  - **③ `--merge-to-en`**＝EN field-merge のCLI化。既定dry-run（field別 add/replace/preserve/skip-empty計画表示）→`--apply`でatomic書込。skip-empty・他slug/_meta byte不変assert・違反時ロールバック・HAND_MAINTAINED_EN拒否・末尾改行なしdump（round-trip byte一致実測）。
  - **④ `--update-existing --apply`**＝carry-forward実適用の解禁実装。安全契約(a)-(f)全部=--applyなし常時dry-run／backup必須（--prepare前段）／render→description注入→§REFスプライス／適用後検証（§REF実在・フィデリティ非減少・dangling 0・check_content_loss）／失敗時自動ロールバック／書込対象1ファイル限定。
- **engineバグ発見1件（修正済）**：①のREV_CLASS_PATが**裸 `revision`（接尾辞なし）とspan以外の要素class属性**（`<p class="revision">`×27）を素通し。→PAT拡張＋`strip_rev_class_tokens()`（全要素class属性からトークン単位除去・review/revisionist等は誤爆ガード）＋self_check全要素化。テスト追加。修正後再適用でrev 0。
- **実走**：--prepare→④apply（1回目でrev残存発見→importer修正→再apply）→③apply→build --force。works固有名 ui-terms 1件追加（東京都庭園美術館 - 瞬く光の庭）。
- **結果**：本文815→6143字・出典5→30・sup-ref 5→64（JA==EN 65一致・dangling 0）・§REL 1→6件・作品リンク0→5。check_new_photographer/check_content_loss OK。
- **preflight**：FAIL 1件=EN正本の旧公式バイオURL消失（www.mikaninagawa.com/html/biography/→mikaninagawa.com/biography/への意図的置換・新URL 200確認済）＝jikei同型の正常フラグ。WARN=data-nosnippet減（scaffold正典標準数）。
- **Amazonリンク**：JA7冊（§REF内ph-book）/EN6冊（正本photobooks_html経由→再生成）。タイトル・出版社・年はAmazon実ページから取得（Sonnetサブエージェント）、一言解説は商品説明＋本文出典済み記述＋nippon.com裏取り（Pink Rose Suite=木村伊兵衛賞対象）準拠・捏造なし。
- **分業**：fable監督・監査／Opus=③④実装＋①穴修正（2走・計約70万tok）／Sonnet=Amazonタイトル・説明取得（2走・計約10万tok）。
- **wall-time**：約26分（Daisuke実測。③④実装＋①穴修正＋Amazonリンク13冊を同一案件に同梱した時間）

## 2026-07-07 — yuki-onodera 刷新（update・新素材差し替え）＋改善2件実装（works ui-terms自動化・intentional-replacements宣言）

- **種別**：update（既存763字→新素材9763字の全文刷新）。素材=re-photographer/yuki-onodera.html（JA/EN・v5.1 ph-*・clean＝revision残存0）。
- **改善2件をこの案件で実装**（Daisuke指示どおり実案件検証しながら・Opus監督/Sonnetサブエージェント実装）：
  - **① works固有名 ui-terms 自動化**：`--merge-to-en` 時にJA/EN素材のworksチップをURL突き合わせ→CJK JAラベルの英訳を `photographers-en-ui-terms.json` works_labels へ自動追記（既定dry-runで追記案表示・`--apply`で書込・既存差異値は上書きせずconflict報告）。新関数 `propose_works_ui_terms`/`works_ui_terms_plan`/`apply_works_ui_terms`＋`_extract_works_by_class`（本文＋ph-side-works両方）。既存 `_extract_works` は不改変。**Onoderaで5件自動追記→EN再生成のuntranslated works label WARN=0**（従来は毎案件必ず1回の手作業）。
  - **② intentional-replacements 宣言ファイル**：`scripts/intentional-replacements.json`（`{slug,url,reason,declared}` の使い捨てリスト）＋preflight `check_content_loss_guard` を (slug×url) 部分一致で消失HARDから除外。`_filter_loss_items_by_declarations` は純関数（unit検証）。消費宣言はINFO・不一致宣言はstale WARNで削除を促す。origin/main合流後は自然にstale化＝自動失効。目的は**--no-verify全素通しの回避**（jikei・mikaで2回発生の意図的URL置換FAILをスコープ限定でPASS）。
- **手作業1件（§REL手復元）＋guard-hole発見**：新素材に§RELセクションが無く、carry-forward render が§RELを`準備中`にして既存の「コンセプチュアルアート」運動関連を暗黙ドロップ。`_apply_update_existing`の安全チェックも`check_content_loss.py`も§REL件数を追跡せず（cite/section/FIG/thesis/leadのみ）＝無警告ですり抜ける穴。backup(457行)からverbatim復元（捏造なし・新本文のconceptual photo記述と整合）。→**§REF同様の§RELスプライス/件数ガードは未実装＝次案件の改善候補**。
- **実走**：--prepare→④--update-existing --apply --force→③--merge-to-en --apply→build_photographers_en.py --slug --force→--dry-run（SKIPPEDなし）。
- **結果**：本文763→9763字・出典4→32・sup-ref 5→59・作品リンク0→5・§REL 1（手復元）。EN merge=add4/replace9/preserve5/skip-empty10（site_directory/external_links/photobooks は空bundleのためpreserve）。en-content.jsonは yuki-onodera キーのみ変更・他slug不変。check_content_loss OK。
- **preflight**：**OK**（FAILなし＝intentional-replacements.jsonは`[]`。今回は意図的URL消失が発生せずmika型FAILなし）。WARN=data-nosnippet減（8→7/9→8・scaffold正典標準数）。importer test 5/5 PASS。
- **分業**：Opus監督・レビュー（source探索・pipeline確定・feature設計・§REL復元判定・出力全検証）／Sonnetサブエージェント実装（pipeline実走＋feature①②実装＋検証・約18万tok・113 tool uses）。
- **wall-time**：22分（Daisuke実測。内訳の主因＝Sonnet実装+検証走 約15分（うち改善2件のimporter/preflight実装+unit/rebuild検証、§REL穴の調査+手復元）／素材フォルダ探索（repo外・記載名と不一致）数分／監督のcontext構築+出力レビュー）。§REL保留・push。

## 2026-07-08 — yuki-onodera 写真集Amazonリンク（JA3冊/EN4冊）＋§REL関連写真家3名（種別=other）

- **種別**：other（既存ページへの追記のみ。本文・thesis・出典は不触）。**Codex CLI を実装役に使った初案件**。
- **面**：3ファイル（`photographers/yuki-onodera.html` +35行 / `data/photographers-en-content.json` +6-3行 /
  `en/photographers/yuki-onodera.html` +39行＝正本JSONから再生成）。EN HTML直編集なし。
- **調査（監督側・捏造防止）**：渡されたのは `amzn.to` 短縮URL 7本のみで書名不明。curl でリダイレクト解決→ASIN確定
  （JA: 4891764775 / 4473036650 / 4902080478、EN: 1590050274 / 159005086X / 4473036669 / 4902080478）。
  AmazonはWebFetch 500で読めず、書名・出版社・年は**公式 yukionodera.fr/en/publications/**（既存cite同源）と
  ISBN照合で確定。淡交社の連番2冊（…3665-0=JA版 / …3666-9=EN版）と Nazraeli 2冊（How to Make a Pearl 2002 /
  Transvest 2004）の対応もここで分離。第28回木村伊兵衛賞（カメラキメラ）は**東文研アーカイブDB**で裏取り（本文に未記載の新情報）。
- **§REL**：既存は運動1件のみ。関連写真家3名を追加＝杉本博司（装置・露光条件の主題化）/ 石内都（他者の衣服＝
  《古着のポートレート》と主題共有）/ ソフィ・カル（規則駆動の連作・パリ拠点）。EN は `related_annotations` 3件追加で
  ビルダーが §REL へ注入。ボルタンスキーは本文言及ありだがサイトに個別ページ無しのため見送り。
- **分業**：**Opus監督・監査／Codex（gpt-5.5・reasoning=high）実装**。Codex呼び出しは1回（MCP `mcp__codex__codex`、
  `sandbox=workspace-write` / `approval-policy=never`）。事実・書名・解説文は全て監督側で確定してから渡し、
  Codexには「一字一句そのまま使う・Web検索禁止・触ってよいファイル2つのみ」を明示。**Codexのバグ0・逸脱0**。
- **落とし穴（事前に潰した）**：`photographers-en-content.json` は 26,711行。素朴な `json.dump` だと全体が再整形される。
  `json.dumps(d, ensure_ascii=False, indent=2)`（**末尾改行なし**）でバイト一致することを監督側で先に実測し、Codexに強制。
  結果、JSON差分は3キー6行のみ・他297ページ byte不変を確認。
- **EN正規化の把握**：正本の `book-card` / `affiliate-disclosure` / `data-affiliate-section` はビルダーが
  `ph-book` / `ph-aff`（"* Affiliate link"）へ正規化する（長島ページと同型）。EN HTML側に book-card は現れないのが正。
- **検証**：JA3本/EN4本のリンクが**言語別に正しく分離**（相互混入0）・`rel="noopener sponsored"` 全数付与・
  check_content_loss OK・preflight OK・ビルダー再実行で冪等・SEO一式（GA/canonical/hreflang/OG/JSON-LD）維持・
  cite数/section数/further-links数 不変・依頼対象外ファイルの巻き込み0。
- **Codexのトークン使用量は取得できず**：MCP経由（`mcp__codex__codex`）の応答に usage が含まれないため。
  測るなら Bash の `codex exec --json`（`turn.completed.usage`）で回す必要がある。
- **wall-time**：（Daisuke 記入。監督側の実測は開始14:33→終了14:54＝約21分。うち大半は書名・出版社・年の裏取り調査）

## 2026-07-08 — EN §REL 誤情報除去（8ページ）＋entry-meta Country修正（2ページ）＋ENビルダー2バグ修正（種別=engine+other）

- **発端**：「JA §REL が空のページを年代ごとに埋める」タスクの残り10ページを片付ける依頼。着手前の実測で
  **10ページ全部が本文「準備中。」・出典0・thesis無しのスタブ**と判明（`§REL` が空なのは書き忘れではなくページ自体が空）。
  本文根拠ゼロで関連写真家を並べるのは捏造になるため、**§REL記入は本文執筆待ちとして中止**。実行可能な部分だけへ再スコープ。
- **やったこと**
  1. **EN の誤「Related photographers」撤去（8ページ）**：`collectif-fact / eve-sussman / g-r-a-m / multiplicity /
     ohio / the-atlas-group-walid-raad / useful-photography / wangechi-mutu`。JA が「準備中」なのに EN だけ
     `site_directory`（名簿の近傍エントリ＝相互に指し合う無関係5名）が §REL 見出し下に出ていた＝**本番に出ていた誤情報**。
     正本 `data/photographers-en-content.json` の `site_directory_html` を `""` にして `--slug` 再生成。
  2. **entry-meta Country バグ修正（2ページ）**：`gabriel-orozco`（→メキシコ）/ `fabian-marti`（→スイス）。
     `<dt>Country</dt>` の dd に era 文字列が入っていた。国は `card-data.json` の nationality（MX / CH）が根拠。
     JA を直し `rebuild_entry_meta()` の翻訳経由で EN も追従（EN HTML 直編集なし）。
- **ENビルダーのバグ2件を修正**（`scripts/build_photographers_en.py`）
  - **① 混在チップの国名が未翻訳**（memory「dual国籍chip和訳戻り」の正体）。`_translate_node()` の
    `re.fullmatch(r'<a …>(.*?)</a>')` が `.*?` で `</a> / <a>` を飲み込むため、`<a>イギリス</a> / <a>アメリカ</a>` も
    `ケニア / <a>アメリカ</a>` も丸ごと `_translate_compound` に渡り未翻訳のまま残る。アンカーごと／裸断片ごとに
    独立翻訳するよう修正。**該当9ページ**（eve-sussman, the-atlas-group, wangechi-mutu ＋ **未再生成の時限爆弾6件**：
    alexander-gardner, beato, coburn, manray, muybridge, riis）。この6件は EN が現在正しいが、次に `--slug` を
    掛けた瞬間に日本語へ退行するところだった。回帰テスト `scripts/test_build_en_chip_translation.py` 新規（4ケース）。
  - **② §REL を削除でなく prep-block に**。`rebuild_related()` は people/movements が両方空だと §REL セクションごと
    削除する仕様で、`check_content_loss.py` が「本文セクション1個消失」→ **preflight HARD FAIL**。しかもこの消失種別は
    `scripts/intentional-replacements.json` では**原理上宣言できない**（preflight.py の docstring 参照）。
    セクションを残して `<div class="prep-block" data-nosnippet>In preparation</div>` を出すよう変更。
    結果ガードはグリーンのまま、**JA（§REL＋準備中）と EN で構造が揃う**。
- **やらなかったこと（実測して「バグではない」と判明）** — 2件とも危うく2ページだけ直して不整合を作るところだった
  - `<dt>Years</dt>` の空欄：JA写真家299ページ中 **153ページが空**＝生没年サイト未記載時の標準。orozco だけ行を消すと逆に不整合。
  - `ph-hero__meta-item` / `ph-side-meta-row` / 埋め込みJSON の Country に era 文字列：**147ページが同じ形**
    （国名表示は152ページ）。era表記backfill（ec317aa3e）が entry-meta だけ直して残りを温存した既存不整合。別タスク。
- **効果**：`sync_en_rel_annotations.py --audit` の review items **70 → 54**（C分類「JA準備中×EN汎用リンク」16件が消滅）。
  なお audit の残 54 のうち **44 items は slug 偽陽性**（JA=`jp-中山岩太.html` / EN=`iwata-nakayama.html` の対応表欠落）。
- **分業**：**Opus監督・調査・設計／Sonnet実装**（サブエージェント2回）。1回目は指示の前提誤り（「サイドバーは既に正しい」）と
  `--force` 由来の退行3件を**自分で検知して停止・報告**＝正しい振る舞い。2回目でビルダー修正＋再生成。
  Opus 側は「バグに見えるものが実はサイト標準」を2回とも実測で捕まえた（Years / hero Country）。
- **検証**：`check_content_loss.py` OK（消失なし）／`preflight.py` **exit 0**（WARN 2件は orozco・fabian-marti の
  「EN HTML直接編集の疑い」＝JA正本追従の再生成に対する既知の誤検知）／時限爆弾6ページの diff 0／
  退行3ページの国名 diff 0／GA・canonical・hreflang・OG・JSON-LD 維持／`--all` 不使用・対象外ファイル巻き込み0。
- **wall-time**：（Daisuke 記入。監督側の実測は調査〜検証完了まで約35分。うち大半は「本当にバグか」の実測4回）

## 2026-07-09 — asako-narahashi（new / 新規追加・楢橋朝子・idx300・era2000）＋engine robustness 2件（Codex実装）

- **種別**：new（純・新規追加）。素材=re-photographer/asako-narahashi.html（JA/EN・v5.1・clean）。
  読み=**Asako**（依頼文の「asaka」は誤り。楢橋朝子＝Asako Narahashi）。slug=asako-narahashi。
- **分業**：**Opus監督・監査／Codex（reasoning=high・MCP mcp__codex__codex）実装**。監督側で全判断
  （spec.json 全項目・idx・era・starText・citations・movementSlugJa・両renderの read-only 事前検証・
  card 文字列と挿入アンカーの確定・ui-terms 英訳語の確定）を先に固め、Codex には決定論コマンド列と
  byte-exact な挿入スクリプトだけを渡した（Web検索禁止・触ってよいファイル明示）。
- **判断点（実測）**：
  1. **era=2000 / movementSlugJa=風景写真**：素材の side Movement は 日本写真 だが、EN 翻訳可能で
     ジャンルを正確に表す **風景写真（→Landscape Photography・STUB_TO_SLUG 在）** を Movement 欄に採用。
     eyebrow/channel は 日本写真。star 用 movements=[風景写真, 写真集文化, 日本写真]。
  2. **運動ページ面＝なし**：3運動（自主ギャラリー/写真集文化/風景写真）とも movements/*.html が未存在。
     plan_surfaces は存在フィルタで自動 skip。§REL の運動リンクは importer が自動 de-link（dangling 0）。
     新規運動ページは作らない（依頼「あれば」＝該当なし）。
  3. **§REL**：JA/EN とも関連写真家3名（森山大道/石内都/マーティン・パー＝素材の一言解説つき・実在ページ）で対称。
- **engine robustness 2件（durable・別バグ）**：`add_photographer.py` と `preflight.py` の
  `js_existing_ids`/`eval_photographers` が osascript(JavaScript) の稀な**前後警告行混入**で
  `json.loads` "Extra data" → add_photographer は**クラッシュ**、preflight は**重複チェックを黙ってスキップ**。
  両者を「先頭が `[` の行だけ拾う」ループに変更（既存の "known非ブロック" スキップも解消＝dedup が実走するように）。
- **面**：tracked 14（archive/cards-archive 各JA・card-data・countries japan JA/EN・en-content(+127)・
  ui-terms(+2key)・supplement・star bin・en/archive・eras2000 JA/EN・add_photographer・preflight）＋
  new-design/cards-archive.html（**git-ignore なので diff 非表示・disk 上は投入済**）＋新規 JA/EN 個別ページ2・spec.json。
- **手作業1件**：EN untranslated 2件を ui-terms へ。works_labels `"MOMAT - 楢橋朝子 所蔵作品" →
  "MOMAT — Works by Asako Narahashi"`（EN素材の同URL チップが正）、terms `"NU・E"→"NU・E"`（誌名・恒等）。
  → EN 再ビルドで untranslated WARN 0。
- **フィデリティ**：JA 本文 4節・31 cite・66 sup-ref・dangling 0。EN 4節・§REL 3名・dangling 0。
- **検証**：check_new_photographer OK（en_graph_absent=EN標準WARN）／check_content_loss OK／
  **preflight exit 0**（残WARN2＝en/countries/japan・en/eras/2000 の「直接編集疑い」＝scoped 再生成に対する
  既知の誤検知・07-08 と同型）。`--all` 不使用・link_country_keywords 不実行・対象外巻き込み0。
- **Codex 挙動**：逸脱0。Step1 で私の grep -c 閾値ミス（cite は1行に集約→行数=1）を正しく FAIL 検知して停止＝
  正しい振る舞い（実カウントは31で正常と監督側が確認）。Step4 の osascript バグも停止・報告。
- **backup（未追跡・GH Pages 実機確認後に削除）**：card-data-backup.json / -supplement-backup.js / star -backup.bin。
- **wall-time**：24分（Daisuke 実測）。

---

## 2026-07-10 — GSC由来 SEO メタ修正（JA・杉本博司 / archive）

- **種別**：other（メタのみ・本文ゼロ変更）／**wall-time**：__分（Daisuke 記入）
- **面（tracked 3）**：`photographers/hiroshi-sugimoto.html`・`archive.html`・`scripts/build_archive_en.py`
- **入力**：GSC 2026-06-10〜07-07 のページ/クエリCSV。JA課題は CTR ではなく順位。
- **変更**：
  - 杉本：title/og:title/twitter:title の3箇所を `日本写真とコンセプチュアル` → `海景・劇場・ジオラマから読む写真表現`。
    素クエリ「杉本博司」42位に対し「杉本博司 カメラ」9.75位＝修飾語つき複合クエリを取る判断。
    あわせて JSON-LD `birthDate` の era 混入 `1970` → `1948`（根拠＝同ページ `Years: 1948–`。外部調査不要）。
  - archive：title 3箇所 `写真家アーカイブ｜時代・国・運動から探す` → `写真家一覧｜写真史を時代・国・運動から探す`。
    description 3箇所は「写真家アーカイブ」→「写真家一覧」の1語のみ。5.94位 / CTR 0% への対処。
    H1「カードで読む写真史」・ナビUI の「アーカイブ」表記は据え置き（サイト内概念）。
- **地雷1件（事前検知・対処済）**：`build_archive_en.py:433-436` が archive.html の title/desc を**完全一致で置換**し、
  不一致で `SystemExit('Chrome string not found')` ハード停止する。JA_TITLE/JA_DESC を同一差分で同期。
  EN_TITLE/EN_DESC は不変 → `build_archive_en.py` 実行後も `en/archive.html` はバイト不変を実測確認。
- **ガードの穴（記録のみ）**：`check_content_loss.py` の `SCOPE_DIRS` は `photographers`/`en/photographers` のみ＝
  `archive.html` は本文消失ガードの対象外。今回はメタのみなので実害なし。
- **検証**：check_content_loss exit 0／preflight OK。残WARN2件（`en/photographers/eugenesmith.html`・`moriyama.html`）は
  **並行実行中の別セッション（EN作業）由来**で本作業の差分ではない。`git diff` は12挿入/12削除＝全てメタ行。
- **副産物（別タスクへ切り出し）**：
  - JSON-LD `birthDate` の era 混入が他に約17件（16件が era 年代と完全一致＋2件が `"2000s / 2000年代"` 等の不正 Date）。
    杉本以外は `Years` 欄も年代文字列で**正しい生年がページ上に無く、外部出典の裏取りが要る**ため分離。
  - `sitemap.xml` が `new-design/<slug>.html` を **325 URL** 送信。全ページ `robots: index,follow` かつ
    canonical は `photographers/` を指す＝正規化で必ず捨てられる重複。GSC 実データにも1件も出現せず。
- **Codex 挙動**：逸脱0。read-only での方針レビュー→workspace-write で実装。
  レビュー時に `twitter:title` の存在を指摘（監督側の grep 見落とし）＝有効な貢献。
  実装後に `new-design/hiroshi-sugimoto.html` の旧title残存を自主報告（canonical で正規化されるため実害なし）。
- **分業メモ**：判断（クエリ解釈・title文言・スコープ切り分け）は Opus、機械置換と検証実行は Codex。

## 2026-07-10 — GSC由来 SEO メタ修正（EN・別セッション作業／JA側で合流検証）

- **種別**：other（入口のみ・本文/出典/注番号ゼロ変更）／**wall-time**：__分（Daisuke 記入）
- **面（tracked 4）**：`data/photographers-en-content.json`（lead_html 2件）・`en/photographers/moriyama.html`・
  `en/photographers/eugenesmith.html`・`en/photographers/sibylle-bergemann.html`
- **入力**：GSC 同期間。EN は表示回数が JA を圧倒するのに CTR ほぼ0（moriyama 1172表示/1click、eugenesmith 853/1、sibylle 683/0）。
- **変更**：
  - moriyama：lead に are-bure-boke の語義と Provoke 文脈を1文追加（`are bure boke meaning authoritative source` 系クエリ群に対応）。
  - eugenesmith：lead に 1971年移住・Aileen Mioko Smith・チッソ・3か月予定が3年 を1文追加
    （`w. eugene smith minamata duration stay` / `why did w. eugene smith go to minamata` に対応）。
  - sibylle-bergemann：title系4箇所（`<title>`/`og:title`/`twitter:title`/JSON-LD `name`）を
    `East German Photography, Fashion and Das Denkmal` → `East German Photographer of Fashion, Portraits and Das Denkmal`。
- **合流時の監督側検証（JAセッション＝Opus が実施）**：
  - **捏造チェック合格**。EN lead の追加事実はいずれも JA 正本に裏付けあり。
    eugenesmith → JA本文「アイリーン・美緒子・スミスの共同作業であり、当初3か月予定だった滞在が3年に及んだ」「1971年には水俣病の現場を記録するため日本へ渡り」。
    moriyama → JA本文の MoMA 出典*4「プロヴォークのアレ、ブレ、ボケが…フォトジャーナリズムや直截的な商業写真に寄りがちだった日本の写真文化を揺さぶろうとした」＋「Provoke, 1968–1970」。
  - **巻き戻りリスク検証**：`sibylle-bergemann` は `photographers-en-content.json` の 302 ページに**存在しない**。
    `build_photographers_en.py --slug sibylle-bergemann --dry-run` → `no harvest content, skipped`（0 page）＝
    **ビルダーが上書きし得ない**ので EN HTML が正本。`--all` を回しても巻き戻らない。
  - `--slug moriyama` / `--slug eugenesmith` の dry-run は **SKIPPED せず**（CLAUDE.md 必須検査を通過）＝ JSON 正本と HTML が整合。
- **検証**：check_content_loss exit 0／preflight OK。
  残WARN2種は**いずれも想定内**: ①eugenesmith/moriyama の lead 文面変化（＝意図した加筆）
  ②sibylle の「EN HTML 直接編集疑い」（＝builder 対象外のため WARN の助言「JSONを直して再生成」は本ページには当てはまらない・既知の誤検知）。
- **分業メモ**：EN 実装は別セッション、合流時の消失/巻き込み/巻き戻り検証と push は JA セッション（Opus）。

## 2026-07-10 — sitemap.xml から new-design/ の 325 URL を除去＋生成元を修正

- **種別**：other（sitemap とその生成元のみ。HTML・本文・出典・メタはゼロ変更）／**wall-time**：__分（Daisuke 記入）
- **面（tracked 2）**：`sitemap.xml`（1300行削除・追加0）・`scripts/generate_sitemap.py`（+3行）
- **入力**：直前エントリの「副産物」として切り出した課題。
- **前提の訂正 — 重要**：直前エントリは 325 URL を「robots: index,follow ＋ canonical が `photographers/` を指す
  ＝正規化で捨てられる重複」と記録したが、**誤り**。実際は **全 325 URL が本番で 404**。
  `new-design/` は `.gitignore:12` で除外されており git 追跡ファイル 0 件＝**デプロイされていない**。
  curl で 6 カテゴリ全て 404 を実測（`<slug>` / `movements/` / `jp-` / `eras/` / `index.html` / `cards-archive.html`）。
  対して `photographers/ansel-adams.html` は 200。GSC に出現しない理由も「canonical で除外」ではなく 404 と考えるのが自然。
- **根本原因**：`generate_sitemap.py:27` の `REPO_ROOT.rglob("*.html")` が **git ではなくディスクを走査**するため、
  gitignore 済みの `new-design/` のローカル 286 ファイルを全部拾う。時系列が符合する：
  `dd8bc74cf`(2026-06-08) new-design を git から削除 → `4ea56655b`(2026-06-12) gitignore 追加 →
  `1e5d0ab7b`(2026-06-19) sitemap 再生成で **ディスクから 325 件が復活**。
- **325 件の内訳**：写真家 `<slug>.html` 265 ／ `movements/` 31 ／ `jp-<日本語名>.html` 16 ／ `eras/` 11 ／
  `index.html` 1 ／ `cards-archive.html` 1。
- **変更**：
  - `sitemap.xml`：`<loc>` に `/new-design/` を含む `<url>` ブロック 325 個を外科的に除去（325×4行＝1300行）。
    **再生成はしない**。残る 748 ブロックはバイト不変（`git show HEAD:sitemap.xml` を同条件でフィルタ→`cmp` 一致で証明）。
    loc 1073 → 748。
  - `generate_sitemap.py`：`html_files()` の `templates/` スキップの隣に `rel.startswith("new-design/")` スキップを追加。
    末尾スラッシュ必須なので `new-design-foo.html` を誤爆しない。
- **不採用の選択肢（記録）**：
  - `new-design/*.html` に `robots: noindex` → **無意味**。本番にファイルが無く Google が meta を読めない。
  - `new-design/` 自体の削除 → **反対**。`cards-archive.html` がカードの正データ（CLAUDE.md 7項）。SEO 上は既に無害。
  - sitemap 再生成 → **今回は不可**。`lastmod` が mtime 由来で **728 件 churn** し、無関係差分で diff が読めなくなる。
- **触っていないもの**：`new-design/` 配下は 1 バイトも変更なし。sitemap の `<loc>` 行を消すこととファイルを触ることは別問題。
  TOP12 カード・フィルター/ソート UI・カード JS も無変更。
- **検証**：`grep -c "<loc>" sitemap.xml` = 748 ／ `grep -c "<loc>.*new-design"` = 0 ／ XML パース OK ／
  check_content_loss exit 0 ／ preflight OK ／ `git diff --stat` = 2 files, +3 / -1300 ／ 未追跡 10 件は未 stage。
  **巻き添え除外の否定**：パッチ後の生成元を書き込みなし dry-run したところ、現行 748 URL が **1 件も落ちない**
  （`cur - new = 0`）＝正規ページを誤って除外していない。
- **副産物（別タスクへ切り出し）**：パッチ後の再生成は **実在する未掲載ページ 18 件**を新たに拾う
  （`en/photographers/asako-narahashi.html`・`en/movements/new-topographics.html` 等、200 実測済）。
  ただし同時に `lastmod` 728 件が churn するため分離。sitemap 追加は別途 Daisuke 判断。
- **Codex 挙動**：逸脱 0。診断は監督（Opus）が実施し、Codex は実装と検証のみ。
  バイト不変性を `git show HEAD:sitemap.xml` からの再構成＋`cmp` で自主的に証明＝有効な貢献。
- **分業メモ**：診断・前提の訂正・不採用判断・Daisuke への方針確認は Opus、機械的な除去と検証実行は Codex。

## 2026-07-10 — sitemap 未掲載18件を追加＋lastmod を mtime から git コミット日へ

- **種別**：other（sitemap とその生成元のみ。HTML・本文・出典・メタはゼロ変更）／**wall-time**：__分（Daisuke 記入）
- **面（tracked 2）**：`sitemap.xml`・`scripts/generate_sitemap.py`
- **入力**：直前エントリで「別タスクへ切り出し」とした積み残し。
- **課題**：sitemap が 2026-06-19 以降再生成されておらず、**本番200の実在ページ18件が未掲載**だった。
  内訳＝JA写真家5（asako-narahashi / kenta-cobayashi / mayumi-hosokura / nerhol / sakiko-nomura）＋同EN5＋
  JA運動4（インティメイト・ライフ / スティルライフ / ニュー・トポグラフィックス / ポストインターネット）＋同EN4。
- **前回見立ての訂正**：直前エントリは「再生成すると lastmod が728件 churn するので分離」と書いたが、
  **churn は案を問わず不可避**だった。現行 sitemap の lastmod は既に古く（例：`archive.html` は `2026-06-18` だが
  実際は `2026-07-10` に変更済）、2026-06-19 以降に触った約721ページで嘘になっている。
  争点は「churn するか否か」ではなく「churn 後の値が真か嘘か」だった。
- **変更**：
  - `generate_sitemap.py`：`<lastmod>` を **mtime → git コミット日**へ。`git -c core.quotepath=false log
    --format=C%as --name-only -- '*.html'` の一括1パスで `{rel: YYYY-MM-DD}` を作る（newest-first なので初出が最新）。
    mtime 経路は**未commitファイル用のフォールバックとして残す**。
    mtime は clone/checkout でリセットされ、同一内容を書き直す横断スクリプトでも進むため、公開日として嘘をつく。
  - `sitemap.xml`：再生成。loc **748 → 766**（+18）。既存721件の lastmod が**真の値へ一度だけ補正**、27件は不変、
    失われたURL **0件**。
- **地雷2件（実測で検知・対処済）**：
  - **`core.quotepath`**：無指定だと git が非ASCIIパスを `"movements/\343\202\263..."` とエスケープし、
    **52ページが無言でフォールバックに落ちる**。このリポジトリは日本語ファイル名が多く必ず踏む。`-c core.quotepath=false` で0件化。
  - **日付マーカーの誤読**：`--format=C%as` の行判定が `line.startswith("C")` だと、将来 `Contact.html` のような
    **Cで始まるパス**を日付行と誤認する。現状該当0件だが `re.fullmatch(r"C(\d{4}-\d{2}-\d{2})$")` へ厳密化。
    厳密化後も sitemap.xml はバイト不変を確認（＝挙動を変えていない）。
- **副作用の検証**：`photographers/jp-木村伊兵衛.html` が alternate 3本を新規獲得したが、これは 06-19 以降に
  JA HTML へ hreflang が入った結果を正しく拾ったもの。指す先3本とも **200 実測**。
  **既存URLが alternate を失った件数は0**（`<url>` ブロック単位で新旧を突き合わせ）。
- **検証**：loc=766 ／ new-design loc=0 ／ XMLパースOK ／ 消失URL=0 ／ git日付なし(mtimeフォールバック)=0 ／
  **冪等性**＝2回実行して `cmp` 一致 ／ check_content_loss exit 0 ／ preflight OK ／ 未追跡10件は未stage。
- **並行作業**：`photographers/*.html` の JSON-LD `birthDate` 修正が**別セッションで進行中**。
  本作業は `photographers/` を一切触らず、重なるのは本ファイルのみ。commit 直前に pull して衝突を回避した。
  なお birthDate の**正しい生年は各ページの本文と meta description に既にある**（細江1933・中平1938・畠山1958・北島1954を実測）。
  直前エントリの「正しい生年がページ上に無く外部出典の裏取りが要る」は**誤り**。外部調査は不要。
- **Codex 挙動**：逸脱0。予告した4つの数値（766 / 721 / 27 / 0）を全て的中させ、冪等性も自主検証。
  `core.quotepath` は監督側が事前に実測して指示に含めた。日付マーカー厳密化は監督側で後追い実施。
- **分業メモ**：設計判断（mtime vs git日付・churnの質の評価）と地雷の事前実測は Opus、実装と検証実行は Codex。

## 2026-07-10 — JSON-LD birthDate の era 混入を修正（22ページ）＋パーサ2件を堅牢化＋preflight ガード追加（種別=data+engine）

- **wall-time**: （Daisuke 記入）
- **対象**: `photographers/*.html` の JSON-LD `birthDate`。**JAのみ。EN は無変更**（EN は全件正しい値を保持していた）。
- **根本原因（git で特定）**: 発生源は `8ab5c9569`「v5.1 全ページ移行完了」(2026-06-08)。
  同commitが全写真家の JSON-LD を `@graph` → 単一 `Person` へ平坦化した際、`card-data.json` に
  **`years` フィールドが存在せず `era` しか無い**ため、era 文字列を `birthDate` に流し込んだ。
  **同commitはスクリプトを1本も触っていない**（＝未commitのアドホックスクリプトで実行された）。
  これが「どの生成スクリプトを読んでも `"1970"` を再現できない」理由。
  その後 `5c2cddb9a`(07-06 importer) が `add_photographer._parse_years`（ダッシュ分割のみ）で
  蜷川実花を `"2000s / 2000年代"` へ**二重に**破壊した。移行前(`5d6c07c3c`)は蜷川=1972・中平=1938/2015 と**正しかった**。
- **件数の訂正**: 依頼時の検出コマンドは `birthDate` を**ページ先頭の `eras/YYYY.html` リンク1本**としか
  突き合わせないため **5件取りこぼす**。実際の破損は **17件ではなく22件**。
  追加分＝`eikoh-hosoe`(1960→1933) / `jp-影山光洋`(1940→1907) / `keizo-kitajima`(1970→1954) /
  `kishin-shinoyama`(1960→1940) / `naoya-hatakeyama`(1980→1958)。5件とも本文・git移行前・ENの3点で一致。
- **裏取り**: 21件の生年は「本文 / 移行前git値 / ENページ」の**3独立ソース**が一致。
  本文に生年が無い2件のみ外部出典で確認 —
  蜷川実花 **1972**（東京オペラシティ アートギャラリー 公式プロフィール）、
  オノデラユキ **1962**（作家公式サイト "born in Tokyo (1962)"）。両者とも移行前git値・ENページと一致。捏造なし。
- **multiplicity.html**: イタリアの研究集団。本文に生年・結成年の記述が一切無い。
  `@type: Person` → `Organization`、`birthDate` 削除、`nationality` → `address.addressCountry: "IT"`。
  **`foundingDate` は本文に典拠が無いため追加しない**（Daisuke 判断）。
- **エンジン修正2件（再発防止の本体）**:
  - `add_photographer._parse_years`: ダッシュ分割のみ→lifespan 厳密判定。era 文字列は `("","")` を返す。
  - `build_photographers_en._parse_years`: `re.findall(r'\d{4}')` が **`"2000s / 2000年代"` → birth=2000, death=2000**
    と解釈し**存命作家を没年つきで出力する潜在バグ**だった。同じ厳密判定で `(None,None)` 化。
- **`years` の二重責務（設計上の真因）**: `years` は EN hero の表示文字列（`ph-hero__years">2000s`）と
  `birthDate` の供給元を**兼ねている**。hero の era 文字列はサイト標準（147p）なので `years` 自体は直せない。
  よってパーサ側で「lifespan 形でなければ birthDate を出さない」と**縁を切る**のが正解。
  `data/photographers-en-content.json` の `pages["mika-ninagawa.html"].years` は現在も `"2000s"` だが、
  同entryは正しい `jsonld` を持ちフォールバックが発火しないため**実害なし**。堅牢化後は仮に発火しても birthDate を出さない。
- **preflight ガード `check_jsonld_birthdate()`**（JA/EN 両方を走査）:
  1. HARD: `birthDate`/`deathDate` が `^\d{4}(-\d{2}(-\d{2})?)?$` 以外（`jp-植田正治` の `1913-03-27` は通す）
  2. HARD: JA本文から**厳密正規表現**で生年を1件だけ特定できる場合、`birthDate` と不一致なら失敗
  3. HARD: `@type` が Person でないノードに `birthDate`/`deathDate` がある
  4. WARN: `birthDate` が10の倍数 かつ 同年の `eras/YYYY.html` リンクがあり 本文で確証が取れない
- **正規表現の誤検知を実測で潰した**: 初版 `年[^。\n]{0,12}?生まれ` は
  「2000年頃の城ヶ島で偶然**生まれ**た2点」(asako-narahashi・作品)、
  「2004年に同エージェンシーから**生まれ**たOstkreuzschule」(sibylle-bergemann・学校)、
  「1858年（一部の資料では1861年）に**生まれ**た」(jp-亀井茲明・括弧内の異説) を拾い **3件の誤検知**。
  年と生まれの間を「`、`＋漢字/カタカナ地名のみ」に制限（ひらがなを挟ませない）して解消。
- **ガードの実測**: 修正後コーパス **PASS=36 / SKIP=100 / FAIL=0（誤検知0）**。
  破損していた旧値21件を replay して **21/21 を HARD FAIL で捕捉**（19件が本文照合、2件が形式）。
  4ルールとも手動で mutation テストし発火を確認（JA era回帰 / 不正形式 / 非Person / EN側形式）→ 復元後 OK。
- **検証**: `check_content_loss.py` OK ／ `preflight.py` OK ／ 変更26ファイル
  （JA html 22 ＋ `add_photographer.py` / `build_photographers_en.py` / `preflight.py` / `check_new_photographer.py`）／
  **`<dt>Years</dt>`・hero の変更行数 0** ／ EN・data 無変更 ／ 未追跡10件は未stage ／ staged 0。
- **積み残し（別タスク・Daisuke 承認済）**: 同 `8ab5c9569` は **deathDate を33ページから、birthDate を144ページから
  完全に削除**している（中平の `deathDate:2015`、篠山の `2024` 等）。今回は対象外。移行前git値の妥当性を
  1件ずつ検証する必要があるため独立PRで扱う。今回のガードで**再発は阻止済み**。
- **Codex 挙動**: 逸脱0。監督側の rule 2 正規表現が誤検知3件を出した際、**content ページを勝手に直さず停止して報告**
  （指示通り）。誤りは監督側の仕様。EN 正本 `years="2000s"` の潜在回帰は Codex は検知せず、監督側が実測で発見。
- **分業メモ**: 根本原因の git 追跡・件数の実測訂正・外部出典の裏取り・正規表現の誤検知潰しと全コーパス検証は Opus、
  22ファイルの機械置換・パーサ堅牢化・ガード実装は Codex。

### 2026-07-10 — JSON-LD birthDate/deathDate復元＋preflight（other）
- **wall-time**: （Daisuke記入）。
- **bug**: v5.1移行 `8ab5c9569` で、JA写真家ページの単一 Person JSON-LD から `birthDate` / `deathDate` が欠落。
- **手作業点**: 0。旧 `@graph` Person 値と本文/EN years照合に基づく機械復元。jp-* 5件の `deathDate` はJA本文の一意な没年から補完。
- **サーフェス変更数**: 154ファイル（JA写真家HTML 153 + `scripts/preflight.py`）。EN HTML / `<dt>Years</dt>` / hero は変更なし。
- **フィデリティ差分**: N/A。本文・出典・関連欄は変更せず、JSON-LD script内に `birthDate` 143件・`deathDate` 33件を追加。
- **発火した engine 改良**: `preflight.py` に `_JA_DEATH_RE` / `_ja_body_death_years()` を追加し、JA本文の没年が一意に取れる場合のみ `deathDate` 不一致をHARD FAIL化。
- **検証**: dry-run 176件・153ファイル PASS（JA本文+EN 137 / ENのみ 34 / JA本文のみ 5）。変更行は全てJSON-LD script内。JSON-LD load OK。`preflight.py` OK（既存WARN 3件のみ）/ `check_content_loss.py` OK。mutation testで `deathDate` / `birthDate` の本文不一致を各1件HARD FAIL確認後、復元。

### 2026-07-10 — JSON-LD初期欠落11件補完＋presenceガード（other）
- **wall-time**: （Daisuke記入）。
- **bug**: v5.1移行前から単一 Person JSON-LD に `birthDate` / `deathDate` キーが無かったページが残存。値不一致ガードだけではキー欠落を検知できなかった。
- **手作業点**: 0。対象11キーを本文正規表現 `_JA_BIRTH_RE` / `_JA_DEATH_RE` で一意照合。EN `years` がパース可能な `jp-冨重徳次` は `tomishige-tokuji.html` の `1862–1938` と一致。
- **サーフェス変更数**: 11ファイル（JA写真家HTML 10 + `scripts/preflight.py`）。`louis-vaire.html` は `birthDate` / `deathDate` の2キー補完。EN HTML / `<dt>Years</dt>` / hero は変更なし。
- **フィデリティ差分**: N/A。本文・出典・関連欄は変更せず、JSON-LD script内に `birthDate` 10件・`deathDate` 1件を追加。
- **発火した engine 改良**: `preflight.py` に presence ガードを追加。JA本文から生年/没年が一意に取れ、かつPersonノードが存在する場合、全Personノードで該当キーが無ければHARD FAIL。Personノードなしページは誤検知防止のため対象外。
- **検証**: Personなし実測は `multiplicity.html` 1件、ld+jsonなしは0件。タスクA適用後 `preflight.py` OK（誤検知0）/ `check_content_loss.py` OK。mutation testで birthDateキー削除 / deathDateキー削除 / deathDate値不一致を各1件HARD FAIL確認後、復元。

### 2026-07-10 — JSON-LD hero年照合ガード（other）
- **wall-time**: （Daisuke記入）。
- **bug**: 本文正規表現だけでは生没年を一意取得できないページがあり、JSON-LD日付キー欠落・値不一致の死角が残っていた。
- **手作業点**: 0。`ph-hero__years` を読み取り専用で厳密パースし、`YYYY–YYYY` / `YYYY–` のみ確認源に採用。`2000s–` 等のera型は対象外。
- **サーフェス変更数**: 2ファイル（`scripts/preflight.py` + `photographers/gregory-crewdson.html`）。hero表示 / `<dt>Years</dt>` / EN HTML は変更なし。
- **フィデリティ差分**: N/A。本文・出典・関連欄は変更せず、hero照合で新たに検出した `gregory-crewdson` の `birthDate: 1962` をJSON-LD script内に追加。
- **発火した engine 改良**: hero確認年を本文確認年と統合し、mismatch / presence の両方へ適用。本文年とhero年が両方あり矛盾する場合もHARD FAIL。
- **検証**: strict hero parse 116件。本文に無くheroで増える確認源は birth 92件 / death 51件。本文×hero矛盾0件、既存JSON-LD値不一致0件。`preflight.py` OK / `check_content_loss.py` OK。mutation testで hero由来birthDateキー削除 / hero由来birthDate値不一致 / era型無視 / 既存本文照合デグレなしを確認後、復元。

## 2026-07-10 — eiko-yamazawa（new / 新規追加・山沢栄子・idx301・era1930）＋importer時短2件を実装（②--apply-surfaces / ③bundle側ui-terms）

- **種別**：new（純・新規追加）。素材=re-photographer/eiko-yamazawa.html / -en.html（JA/EN・v5.1・clean・Amazonリンク入り）。slug=eiko-yamazawa。
- **分業**：**Fable監督・監査／Codex（reasoning=high・MCP）実装**。監督側で全判断（spec全項目・idx=301・era=1930・
  movementSlugJa=モダニズム・GENRE_TAG/terms追加語・de-link判断・挿入アンカー）、Codexはimporter改善2件の実装のみ
  （触ってよいファイル明示・Web検索禁止・実行はpy_compileまで）。パイプライン実行は監督側。
- **importer時短2件（積み残し2026-07-09分・今回実装＋本番テスト）**：
  - **② `add_photographer.py --apply-surfaces`**：JAカード4面（archive.html / cards-archive.html /
    new-design/cards-archive.html / eras/<era>.html）を決定論アンカーで自動挿入。backup（既存backup上書きなし）＋
    冪等skip＋書込後検証（ref存在・写真家カード+1）失敗時restore。`--apply --apply-surfaces` 併用時はデータ投入後に
    surfaces実行（監査でearly-return罠を検出→修正済）。**本番初回で4面すべてINSERT成功・手貼りゼロ**。
  - **③ `--bundle-to-en` に works ui-terms 提案を配線**：run_merge_to_en の①ブロックを `report_works_ui_terms()` へ
    抽出し両経路から呼ぶ（merge側は挙動不変のリファクタ）。新規経路で3件提案→--applyで自動書込
    （ToMuCo—Transparent Blue / Third Gallery Aya—Works and Chronology / Transparent Blue）。**手作業だったui-terms works登録が消えた**。
- **判断点（実測）**：
  1. **movementSlugJa=モダニズム**：素材heroのMovementは抽象写真だが movements/抽象写真.html 未存在＋STUB_TO_SLUG未登録。
     entry-meta/§RELが唯一リンクする既存運動＝モダニズム（modernism）を運動ページ面に採用。star用movements=[モダニズム,抽象写真,構成写真]。
  2. **GENRE_TAG追加1語**：「抽象写真」→ Abstract Photography（build_archive_en.py。未登録のままだとen/archive連鎖停止）。
     ui-terms terms にも「抽象写真」→ Abstract photography を追加（hero眉/Channel未翻訳WARN 2件解消）。
  3. **de-link 2名**：consuelo-kanaga / imogen-cunningham はページ未存在→JA本文・§RELの計4リンクを名前だけ残して除去
     （EN側はimporterが自動de-link・dangling 0実測）。
- **面（tracked 17）**：新規JA/EN個別ページ2＋archive/cards-archive JA・card-data・countries japan JA/EN・
  en-content(+94)・ui-terms(+4)・supplement・star bin・en/archive・eras1930 JA/EN・モダニズム JA/EN（件数12→13・chip追加）・
  scripts3（add_photographer / import_chatgpt / build_archive_en 1行）＋new-design/cards-archive.html（git-ignore・disk投入済）。
- **フィデリティ**：JA 3節・18 cite・50 sup-ref・dangling 0（[render-ja]自己検査）。EN merge add=20/skip-empty=2・
  他slug byte不変assert通過。EN残WARN3（no photobooks_html / no external_links_html / jsonld WebPageフォールバック）は
  asako同型の標準（amzn.to 2件はfurther_reading経由で反映済を実測）。
- **検証**：check_new_photographer OK（WARN=節名非標準〔素材準拠〕・en_graph_absent〔EN標準〕）／check_content_loss OK／
  link integrity OK／**preflight exit 0**（残WARN3＝en/countries/japan・en/eras/1930・en/movements/modernism の
  「直接編集疑い」＝scoped再生成への既知の誤検知・07-09と同型）。`--all` 不使用・link_country_keywords 不実行・対象外巻き込み0。
- **Codex 挙動**：逸脱0。②のCLIフラグ併用罠（--apply --apply-surfaces でデータ投入がearly-returnでスキップ）を監査で指摘→即修正。
- **backup（未追跡・GH Pages 実機確認後に削除）**：archive-backup.html / cards-archive-backup.html / eras/1930-backup.html /
  movements/モダニズム-backup.html / card-data-backup.json / -supplement-backup.js / star -backup.bin。
- **wall-time**：30分未満（Daisuke 概算・計測忘れ）。

## 2026-07-11 — asako-narahashi 写真集Amazonリンク（JA3冊/EN3冊・種別=other）

- **種別**：other（既存ページ§REFへの追記のみ。本文・thesis・出典は不触）。onodera 07-08 と同じプレイブックの5回目実走。
- **面**：3ファイル（`photographers/asako-narahashi.html` +29行 / `data/photographers-en-content.json` +3-1行＝photobooks_html新キー追加 / `en/photographers/asako-narahashi.html` +25行＝`--slug`再生成）。EN HTML直編集なし。
- **調査（監督側・捏造防止）**：渡されたのは amzn.to 短縮URL 6本のみ。curl でASIN解決（JA: 4938628279 / 4905254027 / 4905254086、EN: 1590052153 / 4938628279 / 4905254124）。Amazonは直接読めないため、書名・出版社・年は 蒼穹舎既刊リスト・日本の古本屋（NU・E＝蒼穹舎1997）／pg-web.net（Ever After＝オシリス2013・カラー58点・付録インタビュー）／shashasha（ギプス＝オシリス2018・1991年骨折時のモノクロ）／Antenne Books ほか（Dawn in Spring＝オシリス2022・1989年「春は曙」初書籍化）／AbeBooks・josefchladek（half awake…＝Nazraeli 2007・Parr/Nazraeli Edition of Ten 第2作・Martin Parr文）で確定。解説文はJA本文の記述（03FOTOS 17回展・骨折旅行撮影）と整合させた。
- **分業**：**Fable監督・監査／Codex（MCP・workspace-write/never）実装**。書名・年・解説文・挿入位置・JSON書き戻し方式（`json.dumps(..., ensure_ascii=False, indent=2)` 末尾改行なし）まで全て監督側で確定して一字一句指定。Codex呼び出し1回・**バグ0・逸脱0**。
- **検証**：言語別リンク完全分離（JA 3本/EN 3本・相互混入0）・`rel="noopener sponsored"` 全6本・既存 ph-further-links 4件無傷・JSON差分は該当ページのみ・check_content_loss OK・preflight OK（exit 0）・対象外巻き込み0。
- **wall-time**：10分弱（Daisuke 実測）。大半は書誌裏取り。

## 2026-07-11 — mari-katayama（new / 新規追加・片山真理・idx302・era2010）＋§REL carry-forwardガード実装

- **種別**：new（純・新規追加）。素材=re-photographer/mari-katayama.html / -en.html（JA/EN・v5.1・clean・Amazonリンク各2冊入り）。slug=mari-katayama。表記は素材どおり「片山真理」（依頼文の「真里」は誤記と判断）。
- **分業**：**Fable監督・監査／Codex（MCP・workspace-write/never）実装**。監督側で全判断（spec全項目・idx=302・era=2010・movementSlugJa=ステージド写真・§RELリンク先・件数アンカー・GENRE_TAG追加語）、Codex呼び出し2回（①JA§REL修正5編集＋EN正本JSON2キー＋運動ページJA手挿入 ②§RELガード実装）。パイプライン実行と監査は監督側。**Codexバグ0・逸脱0**。
- **判断点（実測）**：
  1. **運動面=ステージド写真**（§04が演出写真史に位置づけ・JA/ENページ既存・featured登録済・11→12名）。フェミニズム写真もfeaturedだがJA/EN不整合リスク（EN自動メンバー化）のためstar用movements=[ステージド写真,日本写真,セルフポートレート]からも除外。
  2. **GENRE_TAG追加1語**：「セルフポートレート」→ Self-Portrait（build_archive_en.py。未登録でen/archive連鎖停止＝eikoの抽象写真と同型）。ui-terms terms は既登録で追加不要。
  3. **§REL修正**：素材の morimura.html は dangling（正=yasumasa-morimura.html）。sherman/miyako-ishiuchi/yurie-nagashima をリンク化、テーマにステージド写真リンクを追加。
  4. **EN §REL抽出漏れ**：素材§RELラベル「Related Photographers and Themes / Related Themes」を importer が site_directory_html に抽出できず「In preparation」化→ 正本JSONへ site_directory_html＋related_annotations 5件を手投入して --force 再生成で解消（新規経路にも§REL落ちの穴がある実例）。
  5. **運動ページサイドバー Photogs=7 は stale**（実カード11）→ 挿入後の実数12に合わせて修正。
- **importer改善（積み残し2026-07-07分・今回実装）**：**§REL carry-forwardガード**を _apply_update_existing に追加（Codex実装/Fable監査）。新素材の§RELが「準備中」なら旧§RELを§REF同型でsplice、件数減はHARD FAIL（意図的削減は ALLOW_REL_REDUCTION=1）。書込前後の二重検証＋dry-run計画表示。合成素材（onodera §REL除去版）dry-runと関数テストで検証済。**実update案件での --apply 実走検証は次回update時**。
- **面（tracked 16）**：新規JA/EN個別ページ2＋archive/cards-archive JA・card-data・countries japan JA/EN・en-content(+119)・ui-terms(+2 works)・supplement・star bin・en/archive・eras2010 JA/EN・ステージド写真 JA/EN（11→12・chip追加・stale7→12）・scripts2（build_archive_en 1行 / import_chatgpt +49-7）＋new-design/cards-archive.html（git-ignore・投入済）。
- **フィデリティ**：JA 4節・27 cite・48 sup-ref・dangling 0（render-ja自己検査）。EN merge add=18/skip-empty=4・他slug byte不変assert通過。EN残WARN3（no photobooks_html / no external_links_html / jsonld fallback）=eiko同型の標準（amzn.to 2件はfurther_reading経由で反映済を実測）。
- **検証**：check_new_photographer OK（WARN=en_graph_absent〔EN標準〕のみ）／check_content_loss OK／link integrity OK／**preflight exit 0**（残WARN3=en/countries/japan・en/eras/2010・en/movements/staged-photography の「直接編集疑い」＝scoped再生成への既知の誤検知・07-10と同型）。--all 不使用・link_country_keywords 不実行・対象外巻き込み0。
- **backup（未追跡・GH Pages 実機確認後に削除）**：archive-backup.html / cards-archive-backup.html / eras/2010-backup.html / movements/ステージド写真-backup2.html / card-data-backup.json / -supplement-backup.js / star -backup.bin。
- **wall-time**：（Daisuke記入）

## 2026-07-12 — aya-fujioka（new / 新規追加・藤岡亜弥・idx303・era2010）＋era面アンカー恒久修正

- **種別**：new（純・新規追加）。素材=re-photographer/aya-fujioka.html / -en.html（JA/EN・v5.1・clean・書籍リンク入り＝JA Amazon3冊/EN shashasha3冊）。slug=aya-fujioka。
- **分業**：**Fable監督・監査／Codex（MCP・workspace-write/never）実装**。監督側で全判断（spec全項目・idx=303・era=2010・channel=スナップショット・運動ページ面skip判断・リンク化対象と挿入位置・GENRE_TAG/terms追加語・shashasha URL裏取り）、Codex呼び出し4回（①EN正本further_reading復元＋ui-terms3種＋GENRE_TAG ②era面アンカー修正 ③head属性順正規化＋ENトグル復元 ④本文初出リンク化JA/EN各4）。パイプライン実行と監査は監督側。**Codexバグ0・逸脱0**。
- **判断点（実測）**：
  1. **運動ページ面=skip**：hero Movement=スナップショットは movements/ページ未存在＋素材の§REL文脈（スナップショット/写真集文化/広島と戦後記憶）にリンク一切なし＝eiko型の「§RELが唯一リンクする既存運動」も不在。asako-narahashi 前例（運動ページ非掲載）に合わせた。star用movements=[スナップショット,写真集文化,日本写真]（写真集文化でnarahashiと星座接続）。
  2. **GENRE_TAG/terms追加1語**：「スナップショット」→ Snapshot Photography（build_archive_en.py と ui-terms terms の2箇所）。
  3. **hero Channel正規化**：素材の「写真集」は非標準→カードと同じ「写真史の論点 · スナップショット」へ（narahashi/katayama と同型）。
  4. **EN further_reading 抽出漏れ**：importer が ph-book の note＋第2CTA（shashasha）＋flexラッパを脱落させ簡略版のみ抽出→素材原文3ブロックを正本JSONへ復元（shashasha 3URLは実在裏取り済＝here-goes-river-1がI don't sleepなのはshashasha側の実slug）。**新規経路の既知の穴・3例目**。
  5. **本文初出リンク化 JA/EN各4**：カルティエ＝ブレッソン/土門拳/中平卓馬/『PROVOKE』（多木浩二・笹岡啓子はページ未存在で据え置き）。
- **importer恒久修正（今回実装）**：**era面挿入アンカーの空白許容化**（add_photographer.py）。前回挿入が `</article>\n</div>...` と改行を残すため二世代目の同一era実行で完全一致markerが0件→FAILする設計バグ。regex `</article>\s*</div></div></section></main>` へ変更（Codex実装/Fable監査）。eras/2010で本番実証。他に importer render-ja が素材の属性順（content先行）をそのまま出す件は今回手修正（viewport/canonical/OGP/description/hreflang）＝**未自動化の積み残し**。ENトグルはEN未存在時にimporterがde-linkするため新規は毎回復元が要る（既知）。
- **面（tracked 14＋新規2）**：新規JA/EN個別ページ2＋archive/cards-archive JA・card-data・countries japan JA/EN・en-content(+114)・ui-terms(+12行)・supplement・star bin・en/archive・eras2010 JA/EN・scripts2（add_photographer +6-5 / build_archive_en 1行）＋new-design/cards-archive.html（git-ignore・投入済）。
- **フィデリティ**：JA 4節・25 cite・54 sup-ref・dangling 0。EN merge add=20/skip-empty=2・他slug byte不変assert通過。EN残WARN3（no photobooks_html / no external_links_html / jsonld fallback）=eiko/mari同型の標準（shashasha 3件はfurther_reading経由で反映済を実測）。
- **検証**：check_new_photographer OK（WARN=en_graph_absent〔EN標準〕のみ）／check_content_loss OK／link integrity OK／**preflight exit 0**（残WARN2=en/countries/japan・en/eras/2010 の「直接編集疑い」＝scoped再生成への既知の誤検知）。--all 不使用・link_country_keywords 不実行・対象外巻き込み0・タグ開閉均衡JA/EN実測OK。
- **backup（未追跡・GH Pages 実機確認後に削除）**：mari回の既存backupを温存（上書きなしガード）＋今回新規なし（既存backupへ相乗り）。
- **wall-time**：28分（Daisuke実測）

## 2026-07-13 — 9名バッチupdate（ChatGPT新素材で本文全刷新・steichen/jacques-henri-lartigue/eikoh-hosoe/winogrand/kikuji-kawada/araki/tomatsu/williamklein/friedlander）

- **種別**：update×9（既存本文722〜1335字 → 新素材4012〜4664字の全文刷新）。素材=re-photographer/photographers_batch_20260713_final/（JA/EN・v5.1 ph-*・clean）。eugene-atget は既存本文十分のため不使用（Daisuke指示）。
- **分業**：**Fable監督・監査／Codex（MCP・workspace-write/never）実装**。パイロット（steichen）→監査→残り8名逐次。Codex呼び出し4回・Codexバグ0・逸脱0（安全契約FAILで2回正しく自主停止）。
- **監督判断（実測）**：
  1. **§REL全員「既存維持」**：既存§RELは全件サイト内リンク付き（8/5/3/4/3/4/7/3/6件）、新素材§RELは6件中1〜3件しかリンクなし（Rodin等ページ未存在の裸名あり）→素材から§REL節だけ除去したスクラッチコピーを作成し、§RELガードの「準備中→既存verbatimスプライス」経路に載せた。**§REL carry-forwardガード（07-11実装）の実update発動を9/9で確認＝検証完了**。
  2. **sup-ref減少2件は正当**：hosoe 25→13 / kawada 24→16 は旧ページが同一3出典を繰返す旧型で、unique出典は3→22 / 3→20と大幅増＝意図的全文差替。
- **engine穴4件（発見→即修正）**：
  1. **JA §REF写真集ブロック(ph-book)脱落**：carry-forwardが新素材§REFで丸ごと置換しAmazonカードを落とす（7/9名で計19冊）→ scratchpad/restore_books.py でbackupからverbatim復元（§REF内カウント検証つき）。**恒久対応=importerの「ph-book丸ごと抽出」（aya-fujioka回からの積み残し）が本修正で必要性実証**。
  2. **EN §REFリンク重複**：merge-to-enが旧external_links_htmlをpreserveしつつ新further_reading_htmlをaddし同一リンクが二重表示→ fix_en_ref_links.py で新リンクをchip-link化しexternal_links_htmlへ移設・further_reading空化（Databases & archivesラベル付き正規形）。
  3. **EN og:image/twitter:image脱落**：merge-to-enのog/twitter replaceが素材由来dict（image系キーなし）で上書き→9名全員のog:image+width/height/alt+locale・twitter:imageをorigin/main JSONから機械復元・再生成。**merge-to-enのog/twitterマージをキー単位skip-emptyにする恒久修正が次回候補**。
  4. **sup-ref減少ガードにオーバーライドなし**：ALLOW_REL_REDUCTION と非対称→ `ALLOW_SUPREF_REDUCTION=1` を実装（pre/post両検証・unique出典/本文字数ガードは維持・unit test 5/5 PASS）。
- **preflight配線1件**：check_en_content_loss（EN JSONリンク消失HARD）に intentional-replacements.json フィルタが未配線だった→ _filter_loss_items_by_declarations をURL単位で適用・消費宣言はinfo・stale判定は両ガード共有。今回の意図的リンク置換37件を宣言（push後にstale WARN→削除の合図）。
- **面（tracked 22）**：JA9＋EN9＋en-content.json（対象9キーのみ・他slug不変assert通過）＋importer＋preflight＋intentional-replacements.json。ui-terms変更なし（works対象なし）。カード・年代・国・運動・スターマップ面は不触（既存写真家のため）。
- **フィデリティ（9名計）**：本文8664→39668字・unique出典40→190・§REL全員既存件数維持・JA/EN books/amzn件数一致（19冊無傷）・dangling 0。
- **検証**：check_content_loss OK／9slug --dry-run SKIPPEDなし／**preflight OK**（残WARN=data-nosnippet 9→8・8→7×5名＝scaffold正典標準数・onodera回と同型）／対象外巻き込み0。
- **backup（未追跡・GH Pages実機確認後に削除）**：photographers/<slug>-backup.html×9・en/photographers/<slug>-backup.html×9・scripts/<slug>-spec.json×9。
- **wall-time**：30分（Daisuke実測。9名バッチとしては速い＝1名あたり約3.3分）

## 2026-07-14 — 6名バッチupdate（ChatGPT新素材で本文全刷新・don-mccullin/ed-van-der-elsken/seydou-keita/larry-clark/philip-jones-griffiths/kishin-shinoyama）

- **種別**：update×6（既存本文905〜1095字 → 新素材3627〜5742字の全文刷新）。素材=re-photographer/20260714/（JA/EN・v5.1 ph-*・clean。Amazonカードなし・ph-book書誌カード2〜3枚/名）。
- **分業**：**Fable監督・監査／Codex（MCP・workspace-write/never）実装**。パイロット（don-mccullin）→監査→残り5名逐次。Codex呼び出し8回・Codexバグ0・逸脱0（安全契約系で4回正しく自主停止）。
- **監督判断（実測）**：
  1. **§REL全員「既存維持」**：素材§RELに裸名（W・ユージン・スミス等）・seydou-keitaはリンク0 → 前回同様、素材から§REL節を除去したスクラッチコピーで既存verbatimスプライス経路に載せた。6/6維持確認。
  2. **sup-ref減少2件は正当**：philip 20→19 / kishin 22→17（旧反復出典型・unique出典2→21/3→20）→ `ALLOW_SUPREF_REDUCTION=1`。
  3. **hero Years空欄・Country年代文字列は既存維持**（サイト標準153p/147p・素材値へ「補正」しない）。
  4. **1文字アンカー de-link**：kishin本文の《家》/`Ie` 外部リンクをJA/ENともプレーン化（URLは作品チップ・§REF・出典に残存。JA=HTML直編集・EN=正本JSON経由）。
- **engine穴4件（発見→恒久修正）**：
  1. **ph-book note脱落**：`_extract_books()` が `div.ph-book__note` 限定で素材の `p.ph-book__note` を落とす → **積み残し①「ph-bookブロックinner HTML無加工保持」を実装**（JA/EN両レンダラー・note/第2CTA/flexラッパの類型ごと解消）。
  2. **merge-to-en og/twitter dict丸ごとreplace**（前回9名全員で発生した既知バグ） → **積み残し①c「キー単位skip-emptyマージ」を実装**。今回6名でog:image系消失ゼロを実地確認。
  3. **idx未導出→Entry「§ None / No. None」**：derive_spec_from_existing() がidxをspecに入れず → card-data導出＋既存Entryフォールバックを実装。
  4. **entry-meta Countryへhero用spec値流用**（ed実例: リンク付「オランダ」→「1950s / 1950年代」に化ける） → 既存<dd>のverbatim carry-forward＋書込前後検証を実装。hero Countryとentry-metaは別値になり得る仕様として分離。
  - 付随: **積み残し①d相当**（further_reading×external_linksのURL-union重複排除・ph-book CTAとの同一URL重複排除）も実装。
- **intentional-replacements**：前回9名バッチの37宣言（push済でstale化）を削除。今回の旧cite由来消失2件（don-mccullin Tate shop / ed Stedelijk）を新規宣言 → **push後にstale WARN化したら削除**。
- **ui-terms（durable）**：countries「マリ→Mali」、works_labels「ToMuCo - 《家》1975 → ToMuCo — Ie, 1975」「ToMuCo - 小林旭, 1974 → ToMuCo — Kobayashi Akira, 1974」。
- **EN Countryリンクのプレーン化は標準への収束**：donのEN backupのみ旧link_country_keywords時代のリンク持ち。前回9名の再生成ENは全員プレーン表記＝現行ビルダー標準。link_country_keywords.pyは実行せず。
- **面（tracked 16）**：JA6＋EN6＋en-content.json（対象6キーのみ・top-level/page key set不変assert通過）＋ui-terms.json＋importer＋intentional-replacements.json。カード・年代・国・運動・スターマップ面は不触（既存写真家）。
- **フィデリティ（6名計）**：本文5826→28006字・unique出典16→135・§REL全員既存verbatim維持・ph-book素材とinner HTML完全一致（note/CTA無傷）・dangling 0・Entry番号6名JA/EN一致。
- **検証**：check_content_loss OK／6slug --dry-run SKIPPEDなし・untranslated 0／**preflight FAIL 0・WARN 0**／en-content変更は対象6キーのみ／対象外巻き込み0。
- **backup（未追跡・GH Pages実機確認後に削除）**：photographers/<slug>-backup.html×6・en/photographers/<slug>-backup.html×6・scripts/<slug>-spec.json×6。
- **wall-time**：41分（Daisuke実測。engine穴4件の発見→恒久修正込み。1名あたり約6.8分）

## 2026-07-14 — capa（本文組版の標準化・種別=other・軽量行）

- **対象**：photographers/capa.html＋en/photographers/capa.html（正本JSON経由）。**文言変更ゼロ**（JA/ENとも可視テキストのcharacter-identicalを機械照合済み）。
- **内容**：①JA §02の小見出し5本が**CSS定義のない`<h4>`**（素のブラウザ表示）だった→標準の`<h3 id="h3-01..05">`へ変換（赤ボーダーの標準スタイルが適用される）。ENはビルダーがh4→h3変換済みで対応不要。②壁段落の分割: JA/EN §01を3段落・§03を2段落へ（文境界のみ・JAはHTML直編集、ENはen-content.json文字列置換→builder再生成）。
- **検証**：preflight OK／check_content_loss rc=0（構造変化WARNは目視＝再組版のみと確認済）／JSON変更はcapaキーのみ／EN --dry-run SKIPPEDなし。
- **メモ**：capaのCSSは標準と同一だった。差は本文マークアップのみ（h4問題）。同様の「h4残存」ページが他にもある可能性→必要なら `grep -l '<h4' photographers/*.html` で母数を数えてから対応。

## 2026-07-14 — h4→h3一括変換（69ページ・種別=other・軽量行）

- **対象**：capa回で発見した「CSS定義のない`<h4>`小見出し」の残り全ページ。**事前実測**＝69ページ・266見出し・全て属性なし`<h4>`・セクション本文内のみ・既存h3との混在ゼロ・`#h3-`アンカー参照ゼロ・全ページに`.essay h3`CSS定義あり・**EN側69ページはh4ゼロ（ビルダー変換済み）＝EN/JSON対応不要**。
- **内容**：`<h4>` → `<h3 id="h3-NN">`（ページ内出現順連番・文言不変）。ページごとに可視テキストcharacter-identical・変換完全性・連番一意性をassertしながら機械変換。
- **検証**：変更69ファイル全てphotographers/配下・EN/JSON差分ゼロ・h4残存ゼロ（JA/EN）・check_content_loss OK（WARNなし）・preflight OK。

## 2026-07-15 — 5名バッチupdate（ChatGPT新素材で本文全刷新・joel-meyerowitz/joel-sternfeld/lewis-baltz/robert-adams/mapplethorpe）

- **種別**：update×5（既存本文869〜1269字 → 新素材3754〜4995字の全文刷新）。素材=re-photographer/20260715/（JA/EN・clean。masahisa-fukase-final.htmlはEN素材が無く**対象外・保留**）。
- **分業**：**Fable監督・監査／Codex（MCP・workspace-write/never）実装**。パイロット（robert-adams）→監査→残り4名。Codex呼び出し6回・Codexバグ0・engine穴0（前回までの恒久修正が全部効いた）。安全ガードで3回正しく自主停止（Sternfeld/Baltz のEN Related置換ガード2回・EN JSONリンク消失HARD FAIL 1回）。
- **監督判断（実測）**：
  1. **§RELは今回「素材採用」**（前回までの「既存維持」と逆）：meyerowitz 7/7・baltz 6/6・adams 6/6 は素材リンク全実在でそのまま採用。**sternfeld は素材の裸項目5件（Eggleston/Shore/Robert Adams/New Color/New Topographics）をスクラッチコピーでリンク化**・Postdocumentary（ページ無し）は項目削除→7/7。**mapplethorpe は裸項目5件（ページ無し）を削除し既存 Staged Photography 項目を合流**→3/3。JA/EN一致。
  2. **旧EN Related 5リンクの置換ガード（sternfeld 3・baltz 2）**：§REL全面刷新に伴う意図的置換と認定し `build_photographers_en.py --force`。
  3. **旧Sources URL消失6件**（sternfeld Met 1 / baltz Getty 1 / mapplethorpe ICP・mapplethorpe.org・Smithsonian×2）：全刷新に伴う正当な置換 → intentional-replacements 6宣言追加。**push後にstale WARN化したら削除**。前回バッチのstale 2宣言（don-mccullin Tate / ed Stedelijk）は削除済。
  4. **hero Years空欄・Country年代文字列は既存維持**（サイト標準・補正しない）。precheckのCJK比率言語WARN 4件は英語出典が多い素材の誤検知と判断（advisory）。
  5. **data-nosnippet 各1減WARN**は旧prep-block（作品リンク準備中）→実コンテンツ置換によるもの。正当・許容。
- **ui-terms**：追加0（untranslated WARN 0。ポストドキュメンタリー等の未登録運動語はkeywords面に出ず発火せず）。
- **面（tracked 12）**：JA5＋EN5＋en-content.json（対象5キーのみ・assert通過）＋intentional-replacements.json。カード・年代・国・運動・スターマップ面は不触（既存写真家）。
- **フィデリティ（5名計）**：本文5287→21715字・unique cite 17→84・sup-ref 28→132・dangling 0・Entry/idx・entry-meta Country（リンク付）全員verbatim維持・EN不可視要素（GA/canonical/hreflang/OG/og:image/JSON-LD日付/data-nosnippet）全員維持。
- **検証**：check_content_loss OK／5slug --dry-run SKIPPEDなし・untranslated 0／**preflight FAIL 0**（WARNは許容済data-nosnippetのみ）／en-content変更は対象5キーのみ／対象外巻き込み0／素材原本ハッシュ不変。
- **backup（未追跡・GH Pages実機確認後に削除）**：photographers/<slug>-backup.html×5・en/photographers/<slug>-backup.html×5・scripts/<slug>-spec.json×5。
- **wall-time**：29分（Daisuke実測。engine穴0・全機械化。1名あたり約5.8分＝過去最速）

## 2026-07-15 — masahisa-fukase（ChatGPT新素材で本文全刷新）

- **種別**：update（JA本文882→7104字、unique出典3→17、sup-ref 24→38、§REL 2→7、作品リンク2→8）。
- **bug / engine改良**：なし。Related置換ガードは発火せず、EN JSONリンク消失HARDは承認済みArtforum PDF 1件だけを scoped intentional-replacement 宣言で処理。
- **手作業点**：3点。①素材§RELの裸WORKSHOP項目をJA/EN各1件削除、②external_links_html全刷新（MoMA後継URL採用・Setanta shop意図的削除）の監督承認、③works ui-terms 6件の文言監査・承認。ボトルネックは§RELの実在リンク判定と旧URL消失の意図確認。
- **面（tracked 6）**：JA/EN個別ページ2＋en-content.json（masahisa-fukase.htmlキーのみ）＋ui-terms.json（6件）＋intentional-replacements.json（1件）＋本ログ。カード・年代・国・運動・スターマップ面は不触。
- **フィデリティ**：JA適用後検証OK、ENビルド1ページ・dry-run SKIPPEDなし、§REL 7リンク全て実在、Entry/Country JA/ENともbackupからverbatim維持、GA/canonical/hreflang/og:image/JSON-LD維持。
- **検証**：check_content_loss OK／preflight FAIL 0（既存他作家のstale intentional-replacement WARN 6件のみ）／対象外巻き込み0／素材原本ハッシュ不変。
- **commit**：未コミット。
- **wall-time**：13分（Daisuke実測）。

## 2026-07-17 — yuki-tawada（new / 新規追加・多和田有希・idx304・era2000）＋importer積み残し7件を実装

- **種別**：new（純・新規追加）。素材=re-photographer/yuki-tawada(8).html / yuki-tawada-en.html（JA/EN・v5.1型・revision-latest赤字マーカー入り）。slug=yuki-tawada。
- **分業**：**Fable監督・監査／Codex（MCP・workspace-write/never）実装**。監督側で全判断（spec全項目・idx=304・era=2000・artText=治癒・GENRE_TAG/terms追加語・運動ページ面スキップ判断）とパイプライン実行。Codexはimporter機能実装のみ（触ってよいファイル明示・Web検索禁止・py_compileまで）。Codex呼び出し2回・逸脱0。
- **importer積み残し実装（memoの残り全件＋新規1件）**：
  - **②render-ja head属性順正規化**（新規経路のみ・meta=name/property/http-equiv先頭・link=rel先頭。素材のcontent-first meta 12→0を実測）。
  - **③ENトグル自動リンク**（新規renderで /en/photographers/<slug>.html を保証・既に正しければbyte不変）。
  - **④works_labelsキー正規化＋↗strip統一**（キー=実ラベルverbatim・em dash保持／`\s*↗\s*$` の単一ヘルパー `_strip_trailing_arrow` に統一）。
  - **①e §RELラベル抽出許容拡大**（"Related Photographers…"/"Related Movements…"/"Related Themes…"包含判定＋href種別優先）。
  - **⑤precheck WARN 2種**（ジャンル語GENRE_TAG/ui-terms未登録・hero眉標準形）— 本番で両方正しく発火。
  - **⑦本文初出リンク候補の印字**（precheckで印字のみ・**render_ja_pageの全自動 `_link_body_names` は撤去**＝メモの「全自動禁止→半自動」方針どおり。今回素材は候補0）。
  - **（新規）revision-latestマーカーstrip**（span unwrap・複合classからトークン除去・編集確認用CSS除去。JA/EN各15箇所→出力0・可視テキスト不変）。
- **engine穴1件（発見→即修正）**：④でui-terms新キーがem dash保持になった一方、build_photographers_en.py のworksルックアップがdash潰し正規化キーで照合→untranslated WARN 4件。**verbatim→legacy正規化キーの2段フォールバック**をCodexが実装（旧「 - 」キーの後方互換維持）。修正後WARN 0。
- **判断点（実測）**：
  1. **運動ページ面はスキップ**：hero Movement=ポスト・フォトグラフィーは movements/ページ未存在・STUB_TO_SLUG未登録・素材の§REL運動3項目（ポスト・フォトグラフィー/写真の物質性/写真療法）も全て裸テキスト＝リンクすべき既存運動ページなし。eiko回（抽象写真→モダニズム採用）と違い、entry-meta/§RELがリンクする既存運動が無いため無理な所属付けをしない。star用movementsに日本写真を入れ星座接続は確保。
  2. **GENRE_TAG/terms追加1語**：「ポスト・フォトグラフィー」→ Post-Photography（build_archive_en.py）/ Post-photography（ui-terms terms）。
  3. **works ui-terms 7件**：merge-to-en自動提案を全承認（素材EN準拠・em dash保持を確認）。
  4. **check_new_photographer残WARN 2件は許容**：body_links_scarce（precheck候補0＝素材に既存slug該当名なし）・en_graph_absent（EN標準）。
  5. **en/countries/japan.html のTomatsu lede差し替え1件**は正本card-data準拠への追い付き（stale HTML→再生成）で消失ではない。
  6. stale intentional-replacement（masahisa-fukase Artforum PDF・push済）を削除→preflight WARN解消。
- **面（tracked 16）**：新規JA/EN個別ページ2（未追跡）＋archive/cards-archive JA・card-data・countries japan JA/EN・eras2000 JA/EN・en/archive・en-content(+21 add/replace 0)・ui-terms(+8=works7+terms1)・supplement・star bin・scripts3（import_chatgpt / build_photographers_en / build_archive_en 1行）＋intentional-replacements.json（-1）＋new-design/cards-archive.html（git-ignore・投入済）。
- **フィデリティ**：JA 4節・cite 25・sup-ref 35・dangling 0・span balance OK。EN merge add=21/replace=0・他slug byte不変assert通過。ph-book「Her smoke rose up forever」JA/EN inner HTML無傷。EN不可視要素（GA/canonical/hreflang×3/JSON-LD/data-nosnippet）維持。全7面で本人参照=1・photographers.js混入0（星bin/supplement各1）。
- **検証**：check_new_photographer OK／check_content_loss OK／link integrity OK／EN --slug --dry-run SKIPPEDなし／**preflight FAIL 0**（残WARN=en/countries/japan・en/eras/2000の「直接編集疑い」＝scoped再生成への既知の誤検知）。`--all`不使用・link_country_keywords不実行・対象外巻き込み0・素材原本ハッシュ不変。
- **backup（未追跡・GH Pages実機確認後に削除）**：archive-backup.html等は前回分が既存のため据え置き＋eras/2000-backup.html・new-design/cards-archive-backup.html・card-data-backup.json・supplement/star binバックアップ（add_photographer自動）・scripts/yuki-tawada-spec.json（未追跡のまま残す）。
- **wall-time**：23分（Daisuke実測。importer積み残し7件＋engine穴1件の実装込み）

## 2026-07-18 — 3名バッチupdate（ChatGPT新素材で本文全刷新・takuma-nakahira/chris-killip/kruger）

- **種別**：update×3（既存本文1213/891/1559字 → 新素材5035/5142/5264字の全文刷新）。素材=re-photographer/0717/（killip・kruger JA/EN）＋re-photographer/直下（takuma-nakahira-final-complete.html / takuma-nakahira-en.html）。依頼文は「新規追加」だったが、**3名とも全サーフェス（個別JA/EN・card-data・archive3面・eras/1970・国・運動計3〜5面・星bin）収録済みを事前実測**→update認定・カード/年代/国/運動/星マップ面は不触（追加不要＝既に整合）。
- **分業**：**Fable監督・監査／Codex（MCP・workspace-write/never）実装**。パイロット（takuma-nakahira）→監査→残り2名。Codex呼び出し5回・Codexバグ0・逸脱0（ui-terms候補で2回・preflight HARDで1回、正しく自主停止）。engine穴0。
- **監督判断（実測）**：
  1. **§REL全員「素材採用」**：素材§RELリンク先全実在（moriyama/parr/sherman/arbus＋各運動ページ）・既存§RELリンクは全て素材に包含＝消失なし（2→7・1→7・4→7件）。ガード発火なし・--force不使用。
  2. **precheck言語WARN 2件（killip 14.38%/kruger 14.74%→en誤判定）は誤検知**：英語見出し・引用の多い素材（07-15バッチと同型のadvisory）。
  3. **works ui-terms 2件承認**（素材EN準拠）：MOMAT — Takuma Nakahira: Burn—Overflow / Smithsonian — Belief+Doubt (video)。
  4. **kruger旧Sources 3URL消失（ICP pictures-generation/Tate artist/TheArtStory）は正当置換**：3URLとも新素材JA/EN不在を実測→intentional-replacements 3宣言追加。**push後にstale WARN化したら削除**。
  5. hero Years空欄・Country値は既存維持（サイト標準・補正しない）。data-nosnippet各1減WARNは旧prep-block→実コンテンツ置換の既知正当パターン。
- **面（tracked 9）**：JA3＋EN3＋en-content.json（対象3キーのみ・他slug不変assert通過）＋ui-terms.json（+2）＋intentional-replacements.json（+3）。
- **フィデリティ（3名計）**：本文3663→15441字・unique出典12→81・§REL 7/7/7・EN photobooks_html carry-forward 3名（229/226/2030字無傷）・dangling 0・Entry/idx verbatim維持（No.111等）・JA/ENともdiv/section開閉一致・revisionマーカー残存0・EN不可視要素（GA/canonical/hreflang/og:image/JSON-LD/data-nosnippet）全員維持。
- **検証**：check_content_loss OK／link integrity OK／3slug --dry-run SKIPPEDなし・untranslated 0／**preflight FAIL 0**（WARN=data-nosnippet 6件のみ=許容済）／対象外巻き込み0（card-data/archive/eras/countries/movements/star bin差分ゼロ）／素材原本6ファイルmtime・サイズ不変。
- **backup（未追跡・GH Pages実機確認後に削除）**：photographers/<slug>-backup.html×3・en/photographers/<slug>-backup.html×3・scripts/<slug>-spec.json×3（specは未追跡のまま残す）。
- **commit**：あり（本行のコミットと同一）。
- **wall-time**：16分（Daisuke実測。1名あたり約5.3分）

## 2026-07-18 — 2名バッチupdate（ChatGPT新素材で本文全刷新・stephen-shore/eggleston）

- **種別**：update×2（既存本文1253/1143字 → 新素材5531/4743字の全文刷新）。素材=re-photographer/直下（stephen-shore-final(1).html / stephen-shore-en.html / william-eggleston-revised(8).html / william-eggleston-english-final.html）。カード・年代・国・運動・スターマップ・archive面は不触。
- **手作業点**：6系統。①Shore EN §RELのJA形movement URL 3件を正規EN slugへ補正、②Shore/Egglestonの旧Related chip各1件を監督承認後に`--force`生成、③Eggleston JA Amazonカード3枚をbackupからverbatim復元、④Eggleston EN Amazonカード3枚をEN backup由来の英語文面・EN専用URLで正本JSONへ復元、⑤works ui-terms 1件（Whitney - 展覧会作品12点）を素材EN準拠でadd-only追加、⑥旧Sources 4URL（Shore Met 1 / Eggleston Aperture・Hasselblad・MoMA 3）をscoped intentional-replacements宣言。ボトルネックは§RELのJA形URL補正と、JA/ENで異なるAmazon URLの保全確認。
- **bug / engine改良**：なし。既存のcarry-forward、EN field-merge、Related置換ガード、intentional-replacementsが想定どおり作動。ui-terms候補発火時は監督承認まで停止。
- **面（tracked 8）**：JA2＋EN2＋en-content.json（対象2キー）＋ui-terms.json（+1）＋intentional-replacements.json（Sources 4件）＋本ログ。stale化した旧chip宣言2件はpreflight確認後に削除。
- **フィデリティ**：本文2396→10274字、unique出典9→59、sup-ref13→98、§REL 5→8 / 3→6、作品リンク0→8 / 0→4、dangling 0。Eggleston AmazonはJA=3（41jyR0f/4taRX4P/47TI8zM）・EN=3（48nZiFL/4tzM7tB/4mjT5QT）、ShoreはJA/ENとも0。JA/ENともdiv・section開閉一致、EN不可視要素（GA/canonical/hreflang/og:image/JSON-LD/data-nosnippet）維持。
- **検証**：2slug --dry-run SKIPPEDなし・untranslated 0／check_en_entryはShore OK・Eggleston Wikipedia非推奨ドメインWARN 1件／check_content_loss OK／link integrity OK／preflight FAIL 0（data-nosnippet各1減×JA/EN 2名=既知正当・監督確認済）／素材原本4ファイルmtime・サイズ・SHA-256不変。
- **追補（監督）**：Shore EN §REL一言解説3件（new-color/new-topographics/color-photography）を標準手順（sync_en_rel_annotations.py apply-batch→inject-html）で注入→audit missing 0・preflight WARN解消。
- **素材SHA-256**：Shore JA `ab9bd9b1f776d0da0ce084a38dc54361590639c6879f11d37dda6aa0b9ab4d94` / EN `fd27917ba836e1f2d33597ab1491b9586dea827bd5e8710fd0c9a5eaf724ac6b`、Eggleston JA `489d9dc9eae88dfdaa676c9bc59501b307dcb92742ae3a0be4cf2a0dabf4f534` / EN `7058bfa52c7397c5c2e084c34d4053fdbf4e952c7ce3de1a7d430664f010ffa1`。
- **backup（未追跡）**：photographers/<slug>-backup.html×2・en/photographers/<slug>-backup.html×2・scripts/<slug>-spec.json×2。
- **commit**：あり（本行のコミットと同一）。
- **wall-time**：19分（Daisuke実測。1名あたり約9.5分＝§REL URL補正・Amazon二系統復元の裁定込み）。

## 2026-07-18 — 4名バッチupdate（ChatGPT新素材で本文全刷新・issei-suda/kazuyoshi-nomachi/becher/goldin）

- **種別**：update×4（既存本文826/703/1613/1011字 → 新素材5143/5499/10523/6093字の全文刷新）。素材=re-photographer/0718/（suda・nomachi JA(8)/EN(9)）＋re-photographer/直下（becher-final-cross-sources / becher-en-final / nan-goldin-ja-final-reading-cleaned / nan-goldin-en-final）。依頼文は「新規追加＋星・アーカイブ・カード・国・運動への追加」だったが、**4名とも全サーフェス（個別JA/EN・card-data・archive3面・eras・国・運動0〜4面・星bin）収録済みを事前実測**→update認定・カード/年代/国/運動/星マップ面は不触。須田・野町の運動面は movements=［日本写真］のみで該当運動ページ自体が存在せず追加対象なし（becher 4面・goldin 4面は既掲載）。
- **分業**：**Fable監督・監査／Codex（MCP・workspace-write/never）実装**。パイロット（issei-suda）→監査→残り3名→星タスク。Codex呼び出し7回・Codexバグ0・逸脱0（ui-terms候補で2回・Related置換ガードで2回、正しく自主停止）。**星タスクで監督指示の誤り（becher/goldin星bin未収録との誤認＝`id: 'slug'`のスペース有り形式をgrepパターンから漏らした測定ミス）をCodexが実データ矛盾として検知し未編集停止**＝bin不触で正解。4名とも星bin収録済み（suda/nomachi=d632c32e・becher/goldin=d369d828）。
- **監督判断（実測）**：
  1. **§REL全員「素材採用」**：suda=7件構成。becher/goldinはEN Related置換ガード発火→新JA正本に素材§REL全項目（becher: Sander/Evans/Gursky＋運動4＝Ruff/Struthは§REL外へ・goldin: 写真家7名・運動4件・外部リンク3本完全収録）を実測確認→Shore/Eggleston前例と同型の正当置換として`--force`承認×2。
  2. **works ui-terms 10件承認**（素材EN準拠を全件実測）：suda4（Fushikaden/TPAM Fushikaden/Monogusa Shūi/Waga Tokyo 100）・nomachi4（Sahara Horizon/Tibetan Plateau/Mecca/世田谷 Human Earth）・goldin2（Princeton Ballad/Grand Palais This Will Not End Well）。
  3. **旧Sources消失10URLは全て正当置換認定**（10URLとも新素材JA/EN不在を実測）→**HARD検知された7件のみ宣言**（suda1/becher2/goldin4）。carry-forward済みで検知されない分は宣言せず（パイロットでstale WARN化した suda 2宣言は即削除＝使い捨て設計どおり）。
  4. goldin素材の用語「内部者ドキュメンタリー」（運動ページ不在）は素材どおり無リンクspan維持を事前指示→EN §REL/chipへの混入なしを確認。
  5. precheck言語判定は4素材ともCJK 17〜23%で[OK]・誤検知なし。
- **面（tracked 12）**：JA4＋EN4＋en-content.json（対象4キー）＋ui-terms.json（+10）＋intentional-replacements.json（7宣言・**push後にstale WARN化したら削除**）＋本ログ。
- **フィデリティ（4名計）**：本文4153→27258字（§body）・タグ除去全文テキストはJA 9425→41114字/EN 12641→90112字（行数減 約2900→800行/頁は旧整形の解消＝消失でないことを独自実測）・§REL 7/6/7/14項目・dangling 0・JA/ENともdiv/section開閉一致・EN不可視要素（GA/canonical/hreflang×3/og:image/JSON-LD/data-nosnippet7）4名全維持・EN §REL一言解説 audit missing 0（4slug）。
- **検証**：check_content_loss OK／link integrity OK／4slug --dry-run SKIPPEDなし／check_en_entry＝becher・goldinにWikipedia非推奨ドメインWARN各1（素材由来・Eggleston前例と同型の許容）／**preflight FAIL 0**（WARN=data-nosnippet各1減×JA/EN 4名＝旧prep-block→実コンテンツ置換の既知正当のみ）／対象外巻き込み0（card-data/archive/eras/countries/movements/design/星bin差分ゼロ）／素材原本8ファイルSHA-256不変（作業前後で結合ハッシュ一致）。
- **素材SHA-256**：suda JA `4e277845…19c4a`/EN `98745caa…e9c735`、nomachi JA `a6bb9b03…ee6dfb`/EN `253a394c…f4a562`、becher JA `f903ec1c…d498a6`/EN `5fa7d769…8edde9`、goldin JA `3dd6e97e…951708`/EN `37c9b33f…d18714b`（各先頭8桁＋末尾。全文はセッションログ）。
- **backup（未追跡・GH Pages実機確認後に削除）**：photographers/<slug>-backup.html×4・en/photographers/<slug>-backup.html×4・scripts/<slug>-spec.json×4（specは未追跡のまま残す）。
- **commit**：あり（本行のコミットと同一）。
- **wall-time**：26分（Daisuke実測。1名あたり約6.5分）

## 2026-07-20 — 4名バッチupdate（ChatGPT新素材で本文全刷新・gursky/thomas-ruff/salgado/sherrie-levine）

- **種別**：update×4。カード・年代・国・運動・スターマップ・archive面は不触。`gursky`をパイロット監査・承認後、残り3名を同一パイプラインで順次適用。
- **手作業点（6系統）**：①gursky JA/EN素材末尾の宣言ブロックなしレビューCSSセレクタを、原本不変の一時コピーで除去してimport、②thomas-ruff既存heroのYears空/Country年代値を素材実値`1958–`/`ドイツ`へ補正してspec自動導出を正常化、③sherrie-levineも同型で`1947–`/`アメリカ`へ補正、④salgadoの没年を素材どおりJA/EN表示・JA/EN JSON-LDとも`1944–2025`へ同期、⑤gursky旧EN §RELのTypological Photography / Conceptual Artが素材のPost-Photography / Globalization（対応ページなし・裸テキスト）へ意図的置換されたことを実測し、対象slugのみbuilder `--force`、⑥旧EN external links消失5URL（gursky 2 / salgado 3）をJA/EN素材不在確認後にscoped intentional-replacements宣言。ボトルネックはレビューCSS残骸、破損heroメタを信頼するspec導出、years更新時のEN JSON-LD carry-forward。
- **bug / engine改良**：engine穴3件（①宣言ブロックなしレビューCSSをstripできない、②derive_specが破損heroのYears/Countryをentry-meta/素材と照合しない、③EN field mergeがyears更新時も旧jsonldをskip-empty保持する）。今回はengineコードを変更せず対象データの最小補正で回避。works ui-termsは3件add-only（gursky / thomas-ruff / salgado、sherrie-levineは候補なし）。
- **面（tracked 12）**：JA4＋EN4＋en-content.json（対象4キーのみ・各mergeで他slug不変assert通過）＋ui-terms.json（+3）＋intentional-replacements.json（+5）＋本ログ。カード・分類・共通CSS・filter/sort UI差分なし。
- **フィデリティ**：gursky=本文1177→7495字・出典3→35・sup 9→45・§REL 6→8・works 0→5、thomas-ruff=653→13181・3→53・8→84・6→8・0→5、salgado=1050→5214・4→26・10→31・3→6・0→5、sherrie-levine=939→5411・2→27・6→28・3→5・0→5。合計本文3819→31301字、unique出典12→141、sup-ref 33→188、§REL 18→27、works 0→20、全員dangling 0。EN photobooks_html / footer_html / jsonldをskip-empty carry-forward（salgado deathDateのみ素材準拠で追記）。
- **保護SKIP / 宣言**：builder通常実行でSKIPしたのはgurskyのみ（旧Related 2リンク）。素材置換確認後に`--force`し、以後4slugすべて`--dry-run` SKIPPEDなし。intentional-replacementsはgursky Guggenheim/Tate 2件、salgado Instituto Terra/Magnum/Guardian 3件。
- **検証**：4slug `check_content_loss` OK・preflight FAIL 0・builder dry-run SKIPPEDなし。check_en_entryはthomas-ruff OK、gursky Wikipedia WARN 1、salgado孤立cite 7＋Wikipedia WARN 1、sherrie-levine孤立cite 10（いずれも素材由来）。preflight WARNはJA/EN各4ページのdata-nosnippet 1減のみ。GA/canonical/hreflang/OG/JSON-LD/data-nosnippet維持、revisionマーカー0、素材原本6ファイル＋gursky2ファイルのSHA-256不変、対象外巻き込みなし。
- **素材SHA-256（今回追加3名）**：thomas-ruff JA `650f37eb9a804935682bb3e556e937d017210eb3250542e3020eb3198e0ad0ab` / EN `244c439d2f75850068c6876687d04d2910054f57941567945324f47817488b7e`、salgado JA `9e2e40eeca6f1fa5d2918b72faea8cf538f9f10191dcb009abfede140d4628c6` / EN `3c217b94319cccce4da5d4f343e8050768f15623b29e64ae59d68a6689b65ba0`、sherrie-levine JA `83abfa391802a93c99d0a49e8ee335c7e742c899cb8a4f1e8d69865758383842` / EN `5b22fda979f49ad37267aff35fcbf2694ba9b274685563154691f5e415aef81c`。
- **backup（未追跡）**：`photographers/<slug>-backup.html`・`en/photographers/<slug>-backup.html`・`scripts/<slug>-spec.json` 各4名分。
- **commit**：あり（監督監査後 29f6c1594）。
- **wall-time**：16分（Daisuke実測。1名あたり4分）

## 2026-07-22 — 10名バッチupdate（ChatGPT新素材で本文全刷新・Opus監督/Codex実装）

- **種別**：update×10。カード・年代・国・運動・スターマップ・archive面は不触。分業＝Opus（本会話）が監督（ファイル↔slug対応確定・パイロット監査・§REL差し替え判断・ガード確認）、Codex MCPが機械実装（importer5ステップの反復実行・報告）。トークン節約のため fable 不使用時の代替構成。
- **対象と素材**：素材 `photography history/re-photographer/0722/`。10名とも JA/EN 対称（節8・cite数一致・レビューspan 0・裸text §REL多め）の clean v5.1。**torbjorn の正規slugは既存 `torbjrn-rdland`（øが欠落した既存slug）＝新規作成せず据え置き**。
- **パイプライン（1名あたり）**：①`--update-existing --slug S --ja J --en E --prepare`（backup+spec）→②同 `--apply --force`（carry-forward を JA HTML へ・内部で check_content_loss 通過）→③`--merge-to-en E --slug S --apply`（en-content.json へ skip-empty マージ・他slug byte不変assert・works ui-terms は add分のみ自動書込）→④`build_photographers_en.py --slug S`。パイロット=bruno を本会話で通し検証後、残り9名を Codex へ同一レシピで委譲。
- **手作業点（§REL 意図差し替え5名 + 辞書1行）**：naoya/takashi-homma/torbjrn-rdland/wang-qingsong/yang-fudong は④が「Related link 削除」保護で SKIP。実測すると **新素材§RELのリンク人物＝現JSON site_directory と完全一致**（例 wang=Yang Fudong/Morimura/Sherman）、SKIP対象は旧EN HTMLに残る**単一の旧movementリンク**（Conceptual Art / Typological Photography / Color Photography / Staged Photography）で、いずれも新素材§RELに無く JA §REL も同じく差し替え済み＝日英対称の意図的置換と確認。5名を builder `--force`。builder が SKIP せず一発ビルドしたのは bruno/paul-graham/philip-lorca-dicorcia/simon-norfolk/sophie-calle の5名。
- **bug / engine改良**：既存穴1件＝`build_photographers_en.COUNTRY_JA_TO_EN` にノルウェー欠落（旧EN backup も `>ノルウェー<` のまま＝再生成起因ではない既存潜在バグ・torbjorn の hero Country のみ実国名）。`'ノルウェー': 'Norway'` を add-only 補完し untranslated 警告解消（他ページ影響なし・add-only）。works ui-terms は wang-qingsong 2件 add-only（森美術館-Follow Me / 作家公式-作品アーカイブ）。
- **面（tracked 23）**：JA10＋EN10＋en-content.json（変更エントリは対象10slugのみ・追加/削除0を python 差分で確認）＋ui-terms.json（+2）＋build_photographers_en.py（Norway辞書+1行）。intentional-replacements.json 不要（§REL差し替えは check_content_loss 非対象・本文出典の消失なし）。カード・分類・共通CSS・filter/sort UI差分なし。
- **フィデリティ**：合計本文 8495→62751字、unique出典 35→213。全員 dangling 0・フィデリティ非減少。個別本文=bruno 1020→5048 / naoya 958→6564 / paul-graham 1019→7217 / philip 947→7427 / simon 1017→5377 / sophie 749→7272 / takashi 751→7062 / torbjorn 692→5507 / wang 673→5988 / yang 669→5289。EN photobooks_html / site_directory_html / footer_html / jsonld は skip-empty carry-forward。
- **検証**：check_content_loss OK（本文消失・書き換えなし）。preflight EXIT 0（FAIL/✗ 0）。全10 slug builder `--dry-run` SKIPPEDなし。preflight WARN はJA/EN各10ページの data-nosnippet 1減（9→8・8→7）のみ＝プレースホルダ/revisionマーカー除去の正当減少。GA/canonical/hreflang/OG/JSON-LD 維持。EN §REL は5名とも新素材の人物リンクへ差し替え確認。素材原本20ファイルのSHA-256は import 後も不変。対象外巻き込み・巻き戻りなし。
- **素材SHA-256**：bruno JA `dc51bb4af01acaa3687c6b02af25fa44aab40298389fa7be42b4cbb414fcef67` / EN `4999108bc2fbbb0ecba3206481fcfe68575e56f0efe81e1ab5c435386e077693`、naoya JA `ae182d598f02df1fa96b7b39c2c9dc94d8240a60b3b117d6db81a38aa6e44900` / EN `5b043239772dc79e3bd7196db0ec30625794b67f310884d0cf03236c3977b832`、paul-graham JA `7363e75b9d967f6b81a033ce858917e84d6c7e1fdf0c256b7061100e1813ce18` / EN `3dc5870b3f210fc7c12409da2a7b70f9da968862384e38538f357ae036041b99`、philip-lorca-dicorcia JA `804df09fb717e0533b08141de4b7b522bfb81c65297c8c9e010faba0406a961d` / EN `a80d728f6a95a40494bc1eae2340bcf1ffbf78daf5dd9d2ed3c0b0ecfec4a254`、simon-norfolk JA `8cfdeba766a250fee28663f9c4a60c142697ffd2bac0c3f50304b729d8827f66` / EN `0299ba82fdbc92a5ac140d69843c7a3929d48a43c1859fed197561fcf14a9afa`、sophie-calle JA `7a5db8a1e12e9acf3c2ebfc49388e858973e127d7f18c8c66d507f8fad0bf2bb` / EN `3277c8fabd64441eb8a5758c8f03a2163d42159bfa4d04085bf1865aaef27aef`、takashi-homma JA `bdc2a7d7b12f6d8acc9da2c870e39e4a8dce80c1ffc1fa9d07a43decf69afc92` / EN `b6a164e596a2c8577ec4acbf02121dbb8714e9fc719ee8ecab414240f67ee7e4`、torbjorn JA `cd71ba247c7f984440705c6513428720d299dc772bfb5f7d4523dd5d24e19662` / EN `b9cd21431b9c7c9386673e7b7a53919409239f5e60b53b755992e2c5ee5f3049`、wang-qingsong JA `7758ae377fc33c237204e11ccdc054137371db94aaf9b467f37483f59bb2b7fa` / EN `4e2d9c5c2d7235940b7f5d3a541a2a14921fa39a228f9167774a40d50ae71f7a`、yang-fudong JA `d5eaa0d7d59f3de5df2b281958b3bd53332e88c7ce5944b8d59a012891f398fe` / EN `6d9b551263b71668e86e468b41cdd3e28d7b1f837fa3ca00f0c4dfe06b50ce14`。
- **backup（未追跡）**：`photographers/<slug>-backup.html`・`en/photographers/<slug>-backup.html`・`scripts/<slug>-spec.json` 各10名分（GH Pages実機確認後に削除）。
- **commit**：あり（監督監査後）。
- **wall-time**：25分（Daisuke実測。1名あたり2.5分・Opus監督+Codex実装構成）

## 2026-07-23 — 1名update（ChatGPT新素材で本文全刷新・daisuke-yokota・Opus監督/Codex実装）

- **種別**：update×1（既存本文 JA 1006字 / EN 2215字 のスタブ → 新素材 JA 4991字 / EN 13656字の全文刷新）。素材=`photography history/re-photographer/daisuke-yokota(7).html`（JA）/ `daisuke-yokota-en.html`（EN）。カード・年代・国・運動・スターマップ・archive面は不触。
- **分業**：Fable監督を依頼されたが **Fable 5 が usage credits 不足で起動不可**（API error で即終了・作業ツリー無傷）。代替として **Opus（メイン会話）が監督、Codex MCP（workspace-write / approval=never）が実装**＝2026-07-22の10名バッチと同一構成。Codex呼び出し6回・逸脱0・自主停止4回（precheck WARN / ui-terms候補 / EN builder SKIP / preflight FAIL、いずれも正しく停止して監督判断を仰いだ）。
- **パイプライン**：①`--precheck` →②`--update-existing --slug daisuke-yokota --ja J --en E`（dry-run）→③同`--prepare`（backup+spec）→④同`--apply --force`（JA HTMLへ carry-forward 適用）→⑤`--merge-to-en E --slug daisuke-yokota --apply`（en-content.json へ skip-empty マージ・他slug byte不変assert通過・ui-terms add分自動書込）→⑥`build_photographers_en.py --slug daisuke-yokota --force`。
- **監督判断（実測）**：
  1. **precheck の言語WARN は誤検知**。CJK 14.19% は CSS/JS 込みの全ファイル比で、タグ除去後の本文は CJK **55.3%**（9647字中5334字）＝明確に日本語。素材取り違えなし。
  2. **hero眉は既存 `§ 264 — Photographer Index — 日本写真`（card-data由来）を維持**。素材の「実験写真／ポストデジタル」は GENRE_TAG / ui-terms 未登録のため不採用（自動登録しない）。
  3. **Years `2010s / 2010年代`・Country `日本`（既存ページ由来）を維持**。素材の `1983–` は不採用（当サイトの Years 欄は年代文字列が標準形）。Keywords は素材5件（写真の物質性／再撮影／熱湯現像／フォトブック／ZINE／Matter）へ差し替え。
  4. **EN builder の Related削除SKIP は意図的置換として `--force` 承認**。削除3件は Man Ray / László Moholy-Nagy / Rayograph-Photogram のみで想定どおり。現行JAの§RELも同3件（Man Ray / Moholy / レイオグラフ）で、新素材JA/ENのどちらにもこの3件は不在＝日英対称の置換と実測確認。
  5. **works ui-terms 1件 add-only 承認**：`Canon - 制作過程と作品` → `Canon — Process and Works`（JA素材チップ「Canon — 制作過程と作品」/ EN素材「Canon — Process and Works」に完全一致を実測）。
  6. **旧リンク3件消失は scoped intentional-replacements 宣言**：`phillips.com/detail/daisuke-yokota/88658`（旧cite-3）・`artscape.jp/report/review/10128482_1735.html`（旧cite-4）・`metmuseum.org/art/collection/search/818005`（旧cite-5）。旧EN §SRC 全5件が新素材30件へ全面差し替えられた結果で、3件とも新素材JA/EN・新JA/ENページに不在（grep 0×4ファイル）、旧JA/EN backup には各1件を実測。`external_links_html` は旧 Canon・Foam を保全した上で shashasha・KYOTOGRAPHIE を追加（354→477字）＝リンク欄の劣化なし。
- **bug / engine改良**：なし（engineコード無変更）。既存の carry-forward / EN field-merge / Related置換ガード / intentional-replacements が想定どおり作動。
- **既知事項（今回の回帰ではない・未修正で正）**：①JA §REL のリンク項目に `</a> — ―` の二重ダッシュが出るが、既存 **33ページ・152箇所**に同型が存在する既存importer癖（EN側は0件）。1ページだけ直すと不整合になるため不触。②EN §REL が裸テキスト（リンクなし）項目を落とすのはサイト標準（takashi-homma JA8→EN2 / naoya-hatakeyama JA8→EN1 と同型）。本件も JA7→EN2。
- **面（tracked 6）**：`photographers/daisuke-yokota.html` ＋ `en/photographers/daisuke-yokota.html` ＋ `data/photographers-en-content.json`（変更キーは `daisuke-yokota.html` の1件のみ・キー追加/削除0・対象外キー byte差分0／全306キー）＋ `data/photographers-en-ui-terms.json`（+1）＋ `scripts/intentional-replacements.json`（+3宣言・**push後にstale WARN化したら削除**）＋本ログ。
- **フィデリティ**：本文 JA 1006→4991字 / EN 2215→13656字、unique出典 5→30、sup-ref 5→42、作品リンク 0→5、§REL JA 3→7 / EN 3→2（EN標準どおり）、**dangling 0**（素材JA/ENとも孤立cite・未定義cite なし）。EN は `entry_meta_html` / `footer_html` / `jsonld` / `notable_works_html` / `photobooks_html` / `thesis_label` / `view_works_note` を skip-empty carry-forward。
- **検証**：`preflight.py` **EXIT 0**（FAIL/✗ 0・INFO=intentional-replacement 3件適用）。`check_content_loss.py` OK。`build_photographers_en.py --slug daisuke-yokota --dry-run` SKIPPEDなし。`check_en_entry.py daisuke-yokota` EXIT 0（WARN 1＝Medium 非推奨ドメイン・素材由来）。EN不可視要素は backup と同数維持（GA `G-2VRTV8BZEJ` 2 / canonical 1 / hreflang 3 / og:image 1 / JSON-LD 2）。preflight WARN は data-nosnippet の JA 9→8・EN 8→7 のみ＝prep-block（作品準備中プレースホルダ）が実コンテンツへ置換された既知の正当減少。タグ開閉一致（JA div 105/105・section 9/9、EN div 166/166・section 9/9）。対象外ファイルの巻き込み0（card-data / cards-archive / archive / eras / countries / movements / design / styles に差分なし）。素材原本2ファイルの SHA-256 は作業後も不変。
- **素材SHA-256**：JA `ac65cefd36cd8b63712c170f19b420d528b27096ed02fe1bf7f2c53404c07be0` / EN `a6fcc76dac560ead9f8a0eaea597e7cf41a07aefcf59ff8e6a73439409996bac`。
- **backup（未追跡・GH Pages実機確認後に削除）**：`photographers/daisuke-yokota-backup.html` / `en/photographers/daisuke-yokota-backup.html` / `scripts/daisuke-yokota-spec.json`。
- **commit**：なし（監督報告時点で未コミット・Daisuke承認待ち）。
- **wall-time**：（Daisuke記入）

## 2026-07-23 — importer取りこぼし2件の修正＋既存ページ一括バックフィル（Opus監督/Codex実装）

- **種別**：engine修正×2＋バックフィル。写真家本文の追加・修正ではなく、importer出力の表記/残骸クリーンアップ。カード・年代・国・運動・スターマップ・archive面は不触。
- **不具合①（JA §REL 二重ダッシュ）**：`_parse_rel_item` の `lstrip("—–- ")` が U+2014/U+2013/U+002D しか落とさず、ChatGPT素材が使う **U+2015 `―`（HORIZONTAL BAR）** が残留。`_rel_li` の `tail = ' — '` と重なって `</a> — ― 解説` になっていた。修正＝lstrip・split・`lead_dash` 正規表現へ `―`／`&horbar;`／`&#8213;` を追加し、`_rel_li` の JA 出力を **サイト標準の `' ― '`（実測824件）** へ統一（EN標準は `&mdash;` のため未変更）。
- **不具合②（revisionマーカー残存）**：`REV_CLASS_PAT` が `rev19` / `revision` / `revision-fifth` の3系統しか想定せず、**4系統ある実在マーカーのうち3系統が素通り**していた。`strip_review_css` / span unwrap / 残存検知アサーションが全て無効化されていた。修正＝4系統対応へ拡張。
  - 実在4系統（全サーフェス実測・**対応CSSルールは全系統0件＝表示影響ゼロ**）：`is-revised-N` 526箇所 / `<word>-revision-mark` 197箇所 / `revisionN`（revision2〜10）98箇所 / `rev-current` 52箇所＝**計873箇所・19名**。
  - 誤爆ガード検証：`review` / `revised` / `revisionist` / `revisional` / `ph-rev-2` / `ph-review` / `is-revised`（数字なし）/ `reverse` / `reversed` / `revert` / `preview` / `revenue` が全件**非マッチ**。884 HTML 全走査でマッチしたのは4系統13トークン873箇所のみ＝**系統外マッチ0**。
- **バックフィル①（ダッシュ）**：`</a> — ― ` 152箇所/33ページ（リンク付き項目）＋ `— ― ` 6箇所/3ページ（**リンクなし項目・監督の初回集計が `</a>` 前提で取りこぼしていた分**、eiko-yamazawa 2 / goldin 3 / gursky 1）＝**計158箇所を `― ` へ統一**。EN は0件で不触。単独 `' — '` 47件と区切りなしは対象外（別形として残置）。
- **バックフィル②（マーカー）**：19名 JA/EN 計38ページから873箇所を除去。**アドホック正規表現を書かず importer の既存除去関数を再利用**（将来のimportと同一結果になることを保証）。JA=HTML直接／EN=`photographers-en-content.json` 経由＋`build_photographers_en.py --slug` 再生成（EN HTML直接編集なし）。
  - **EN再生成ドリフト基線テストを全19 slugで事前実施**：JSON未変更のまま builder を回して現HTMLと byte diff → **19 slug すべて diff 0・SKIP 0**。これを確認してから JSON を変更した（再生成による無関係な巻き戻りが起きないことの事前保証）。
- **面（tracked 66）**：`scripts/import_chatgpt_photographer.py` ＋ JA写真家HTML 45 ＋ EN写真家HTML 19 ＋ `data/photographers-en-content.json`（変更キー19・キー数306→306・追加/削除0・対象外キー byte 不変）＋本ログ。
- **検証**：変更HTML **64件すべてでタグ除去後テキストが HEAD と完全一致**（意図的なダッシュ統一分のみ正規化して比較）＝**本文の変化ゼロ**。4系統マーカー残存0／`— ―` 残存0（JA/EN全写真家ページ）／EN不可視要素（GA 2・canonical 1・hreflang 3・og:image 1・JSON-LD 2・data-nosnippet）は19 slug とも除去前後で同数／`check_content_loss` は本文消失0（`asako-narahashi` / `torbjrn-rdland` / `daisuke-yokota` の「書き換えの疑い」WARN は span unwrap によるマークアップのみの変化で、テキスト同一を独立検証済み）／`preflight.py` **EXIT 0**（FAIL 0）／禁止範囲（card-data・cards-archive・archive・eras・countries・movements・design・styles）の差分**0**。
- **再発防止**：`REV_CLASS_PAT` 修正により、以後のimportでマーカーが残った場合は既存の残存検知アサーションが **AssertionError で HARD FAIL** する。ダッシュ側は `_rel_li` が `― ` を出力するため素材の区切り文字に依らず二重化しない。
- **commit**：あり（本行のコミットと同一）。
- **wall-time**：（Daisuke記入）

## 2026-07-23 — 再発防止ガードの追加（ダッシュ文字種の網羅＋orphan class 汎用ガード・Opus監督/Codex実装）

- **種別**：engine/ガード追加のみ。ページ・正本JSONの変更ゼロ。同日の `034d3d9f6` で塞いだ2件について、**変種が来たら再発する**ことを監督が実測で確認したため、その穴を塞ぐ。
- **穴の実測**：
  1. **ダッシュ**：`_parse_rel_item`→`_rel_li` に実際に通したところ、`‐`U+2010 / `‒`U+2012 / `−`U+2212 / `－`U+FF0D / `⸺`U+2E3A で**二重ダッシュが再発**（修正済みの `—` `–` `―` `-` `--` はOK）。しかも二重ダッシュには検知ガードが無く、今回の152箇所も誰にも気づかれず溜まっていた。
  2. **マーカー**：`chatgpt-edit-3` / `edit-mark-2` / `highlight-new` / `changed-v2` / `draft-3` は `REV_TOKEN_FULL_RE` にも `self_check` にも掛からず**除去も検知もされない**。同日 `is-revised-N` 526箇所が見つかったのと同じ構図で、命名を変えられると際限がない。
- **Phase A（`import_chatgpt_photographer.py`）**：先頭ダッシュ除去 `_strip_leading_dash_run` と de-link 側の区切り分割 `_split_rel_separator` を、**個別文字の列挙をやめて Unicode カテゴリ `Pd` ＋ `−`U+2212 ＋ `－`U+FF0D ＋ ASCII `-` 連続**ベースへ。HTMLエンティティ（`&mdash;` `&ndash;` `&horbar;` `&dash;` `&#8208;`〜`&#8213;` `&#x2010;`〜`&#x2015;`）も同経路で処理。`ー`U+30FC（長音）は対象外＝本文を壊さない。`_en_related_annotations` の `lead_dash` も同関数へ統一。
  - **初回実装で `norm_text` のダッシュASCII正規化を外す副作用**（`_norm_rel_text` 新設）が入り、実データ1135件中8件（sibylle-bergemann）の§REL出力が変化することを監督の新旧差分監査で検知 → **依頼外の挙動変更として差し戻し**、`norm_text` を維持したまま先頭除去/分割だけUnicode化する最小差分へ修正。
  - **回帰検証**：現行全 `photographers/*.html` の §REL `<li>` **1135件**を `origin/main` 版と新版の `_parse_rel_item` / `_rel_li` に通して比較 → **差分0件**。新ダッシュ14パターンは全て ` ― ` へ正規化。長音・ダッシュなし・途中のダッシュは従来どおり。`test_importer_scaffold_inject.py` EXIT 0。
- **Phase B（`preflight.py`）**：`check_orphan_class_tokens()` を新設し `main()` へ登録。**命名に依存しない症状ベースのガード**＝「対応CSSが存在しないクラスが本番ページに残っている」を検知する。
  - `styles/*.css` 全ルール＋各ページ内 `<style>` から定義クラスを収集 → JA/EN写真家ページの class トークンと突合 → orphan を集計 → **`_baseline_ref()` 側の同集計との差分**を取り、**今回新規に出現した orphan のみ HARD FAIL**。既存の正当 orphan（`ph-side-search__form` / `inline-work-link` / `essay-subhead` / `keywords` の4種＝生成スクリプト・正本JSON由来）は自動許容され、許容リストの手動維持が不要。逃げ道は env `ALLOW_ORPHAN_CLASS`（空白/カンマ区切り）。
  - 併せて JA §REL の**二重ダッシュ検知**も追加（`</a>` / `<li>` 直後の dash＋空白＋dash を Unicode `Pd` ベースで判定・**baseline比の新規増分のみ HARD FAIL**）。
- **ガードの有効性検証（歴史データ）**：`edd6d441f` 時点の `photographers/araki.html`（`is-revised-2/3` 入り）と `photographers/becher.html`（二重ダッシュ7件）を一時配置して preflight を実行 → **`is-revised-2` / `is-revised-3` の orphan HARD FAIL 2件＋becher の二重ダッシュ7件/1ページ HARD FAIL** が発火。**今日の2つのバグは、このガードがあれば push 前に止まっていた**ことを実証。配置したページは HEAD と byte 一致で復元済み。
- **陽性/陰性テスト**：未知命名 `chatgpt-edit-3` を1箇所差し込み → HARD FAIL（EXIT 1）／二重ダッシュ1件差し込み → HARD FAIL／いずれも復元後に HEAD と byte 一致。**現状の作業ツリーでは誤検知0（preflight EXIT 0）**。
- **面（tracked 3）**：`scripts/import_chatgpt_photographer.py` ＋ `scripts/preflight.py` ＋ 本ログ。**写真家ページ・`data/*.json` の変更ゼロ**。
- **残る限界（既知・許容）**：①ガードは既存 orphan トークンを自動許容するため、**既存の正当クラス名と同じ名前**でマーカーが来た場合は検知しない。②importer を通さず手貼りした HTML は `self_check` を通らないが、preflight 側の orphan ガードは push 前に効く。③二重ダッシュ検知は JA §REL 内に限定（EN は `&mdash;` 標準で該当なし）。
- **commit**：あり（本行のコミットと同一）。
- **wall-time**：（Daisuke記入）

## 2026-07-23 — 11名バッチupdate（ChatGPT新素材で本文全刷新・Opus監督/Codex実装）

- **種別**：update。既存スタブ11名のJA/EN本文・thesis・出典・§REL等を、ChatGPT新素材22ファイルで全刷新。
- **分業**：Opus（メイン会話）が監督、Codex MCP（`workspace-write` / `approval=never`）が実装。Codexの自主停止は**7回**（①james-casebere precheck WARN、②laura-letinsky Related削除SKIP、③richard-billingham Related削除SKIP、④the-atlas-group-walid-raad EN Years変更、⑤preflight FAIL＝`rev-red` orphan＋Atlas `prep-block` orphan、⑥`rev-current`を陰性とする初回テスト基準の矛盾指摘、⑦Atlas EN §RELで裸テキスト6件を要求する指示と既存builder仕様の矛盾指摘）。これとは別に、監督指定のパイロット停止をstep 2後・step 5後の**2回**実施。seung-woo-back / tracey-moffattのRelated削除SKIPは、訂正後の常設条件3点を満たすことを実測し、承認済み手順で停止せず進行。
- **対象と素材**：`james-casebere` / `laura-letinsky` / `luc-delahaye` / `richard-billingham` / `roe-ethridge` / `seung-woo-back` / `sharon-lockhart` / `the-atlas-group-walid-raad` / `tracey-moffatt` / `valerie-belin` / `yto-barrada`。素材は `/Users/aiharadaisuke/Desktop/claude code/photography history/re-photographer/0723/` 配下の指定済みJA/EN各11件（計22件）。`photo-pages-english-final.zip`は不使用、素材ファイルは読み取りのみ。
- **パイプライン**：各slugで `import_chatgpt_photographer.py --precheck` → `--update-existing --prepare` → `--update-existing --apply --force` → `--merge-to-en --apply` → `build_photographers_en.py --slug`。ENは正本 `data/photographers-en-content.json` 経由で再生成し、EN HTMLの直接編集なし。works ui-terms追加候補は0件。全11slugで最終builder `--dry-run`がSKIPPED 0件。
- **監督判断**：
  1. hero眉は既存（card-data由来）を維持し、素材の未登録ジャンル語は不採用。
  2. LANG WARNはタグ/CSS/JS込み比率による誤検知。監督が本文CJK **60〜68%**を実測し、素材取り違えなしと判定。
  3. 未登録運動は§RELで裸テキストのまま保持し、存在しないmovementページへのhrefを作らない。
  4. Related削除SKIP 4名は日英対称の意図的置換として`--force`を承認。判定範囲は当初の「素材ファイル全体」ではなく、監督が途中で「**§RELブロック内**」へ訂正。対象は laura-letinsky（`color-photography`）、richard-billingham（`documentary`）、seung-woo-back（`large-format-color`）、tracey-moffatt（`feminist-photography`）。
  5. AtlasのEN Yearsは既存`1989–2004`を維持し、素材の`1967–`（Walid Raad個人の生年）は不採用。JAとの整合と、ページ主題が個人ではなくThe Atlas Groupプロジェクトであることに合わせた。
  6. AtlasのEN §RELはリンク可能なSophie Calle / Joachim Koesterの2件のみ。EN §RELが裸テキスト項目を落とすサイト標準に合わせ、builderは拡張しない。
- **bug・engine改良**：
  - `rev-red`をレビューマーカーの**第5系統**として新発見。`strip_review_css`が隣接する`.edit-red`とともに`.rev-red`のCSSだけを除去する一方、span本体はunwrapされず、対応CSSのないorphan classになっていた。`REV_CLASS_PAT`へadd-only追加し、コメントを4系統から5系統へ更新（diffは**2行追加・1行削除**。機能追加は2行のみで既存4系統の挙動は不変）。
  - 陽性5語 `rev-red` / `rev-current` / `is-revised-2` / `revision3` / `second-revision-mark` は全てマッチ。陰性10語 `red` / `rev` / `revised` / `edit-red` / `is-revised` / `redux` / `covered` / `hundred` / `reverse` / `preview` は全て非マッチ。
  - importer既存unwrap関数を再利用して対象11名から除去。JA対象6ページ、EN正本JSON内18文字列で、除去前後のタグ除去後テキストは全件完全一致。対象22ページの`rev-red`は0件。`test_importer_scaffold_inject.py`はEXIT 0。
  - 前日2026-07-23に追加したpreflight orphan classガードがpush前に検知した、**ガードが実戦で機能した初事例**。
  - Atlasでは、JA §RELが実データで埋まって`.prep-block` CSSが不要判定で除去された一方、ENだけbuilderフォールバックの`prep-block`が残り、未スタイル表示になっていた。EN正本の`site_directory_html`と`related_annotations`へリンク可能な2件の実データを入れて再生成し、`prep-block`を解消。最終状態はJA §REL 6件、EN §REL 2件、リンク先2ファイル実在、`1967` 0件、EN hero Years `1989–2004`。
  - push前の構造化データ監査で、JA JSON-LD Personキーの消失を検出（`birthDate` 10件・`description` 11件・`sameAs` 5件）。原因はupdate時のscaffold再生成に既存Personキーのcarry-forwardが無く、meta description注入もJSON-LDへ同期されなかったこと。preflightは本文/heroから確定年を導ける場合しか`birthDate`欠落をHARD FAILにできず、今回は既知の死角を通過した。life datesはHEADの検証済み値を復元、descriptionは旧スタブ文言を戻さず現ページのmeta descriptionと同期、sameAsはHEAD値のうち現ページ内に実在するURLだけ復元（Laura LetinskyのSmart Museum URL、Richard BillinghamのGloucestershire PDF URLは現ページに無いため不採用）。importerへ`birthDate` / `deathDate` / `sameAs`のcarry-forward、description同期、既存Personキー非減少アサーションを追加した。同種の消失は過去バッチ8ページ（bruno-serralongue / naoya-hatakeyama / paul-graham / sophie-calle / takashi-homma / wang-qingsong / yang-fudong / daisuke-yokota）ですでにpush済みで、別タスク候補。
- **面（tracked 24）**：正本JSON 1（`data/photographers-en-content.json`）＋JA写真家HTML 11＋EN写真家HTML 11＋`scripts/import_chatgpt_photographer.py` 1。本ログは実測記録。禁止面（card-data / cards-archive / archive / eras / countries / movements / design / styles / new-design）の差分0。
- **フィデリティ**：
  - JA本文字数／unique出典：james-casebere `802→4694` / `4→20`、laura-letinsky `742→4351` / `4→20`、luc-delahaye `850→4047` / `3→20`、richard-billingham `818→4220` / `4→20`、roe-ethridge `754→4298` / `3→20`、seung-woo-back `807→4118` / `6→20`、sharon-lockhart `745→3931` / `3→20`、the-atlas-group-walid-raad `4→3996` / `0→20`、tracey-moffatt `817→4176` / `4→20`、valerie-belin `774→4459` / `4→20`、yto-barrada `776→3823` / `4→20`。合計 **`7889→46113` / `39→220`**。
  - EN本文字数／unique出典：james-casebere `3127→13412` / `4→20`、laura-letinsky `3324→11614` / `4→20`、luc-delahaye `3322→10962` / `3→20`、richard-billingham `4383→11303` / `4→20`、roe-ethridge `3185→11095` / `3→20`、seung-woo-back `3885→10782` / `6→20`、sharon-lockhart `3088→10236` / `0→20`、the-atlas-group-walid-raad `12→10847` / `0→20`、tracey-moffatt `2973→10154` / `4→20`、valerie-belin `3168→12253` / `4→20`、yto-barrada `3109→10222` / `4→20`。合計 **`33576→122880` / `36→220`**。
  - 全11名JA/ENともsup-ref dangling **0**。sharon-lockhartの既知不整合（sup-refに対し§SRCが「出典準備中」）は刷新で解消し、EN出典`0→20`。the-atlas-group-walid-raadはJA本文4字の「準備中」空スタブから初めて本文を投入。
- **検証**：
  - `check_content_loss.py`は`✅ Content-loss guard: no regressions detected.`。`preflight.py`は**EXIT 0 / FAIL 0**。全11slugのbuilder `--dry-run`はSKIPPED 0。
  - `data/photographers-en-content.json`はキー数306→306、追加/削除0、変更キーは対象11slugのみ、`_meta`不変。
  - EN不可視要素は全11slugで各backupと同数（GA `G-2VRTV8BZEJ` 2、canonical 1、hreflang 3、og:image 1、JSON-LD 2）。
  - 監督の独立検証：全22ページで`rev-red` 0、二重ダッシュ0、`prep-block` 0、タグ開閉一致。§RELリンク切れ0、`mayumi-hosokura`差分0、禁止面差分0、importer差分はadd-onlyの機能追加2行。
  - 既知事項（今回の回帰ではない）：①JA §RELラベルの`Photographers` / `Movements / Contexts`はimporter既存標準出力で、HEAD時点ですでにJA 43ページに存在するため不触。②`mayumi-hosokura`のJA/EN 2ページにはHEADから`rev-red`が残存するが対象外・別タスク候補。③裸テキスト人名のうち実在ページがあるもの15件（別タスク候補）：james-casebere＝トーマス・デマンド→`thomas-demand`、ジェフ・ウォール→`wall`、シンディ・シャーマン→`sherman`／luc-delahaye＝サイモン・ノーフォーク→`simon-norfolk`、ジェフ・ウォール→`wall`／richard-billingham＝ラリー・クラーク→`larry-clark`／roe-ethridge＝ウォルフガング・ティルマンス→`wolfgang-tillmans`、トールビョルン・ロドランド→`torbjrn-rdland`／seung-woo-back＝ヨアヒム・ケスター→`joachim-koester`／the-atlas-group-walid-raad＝ソフィ・カル→`sophie-calle`、ヨアヒム・コースター→`joachim-koester`／tracey-moffatt＝ジェフ・ウォール→`wall`／valerie-belin＝リネケ・ダイクストラ→`rineke-dijkstra`、トーマス・ルフ→`thomas-ruff`、シンディ・シャーマン→`sherman`。④preflight WARNはAmazon検索結果URL 8件とdata-nosnippet減12件のみ。後者はプレースホルダが実コンテンツへ置換された正当な減少。⑤yto-barradaのbuilder WARN `untranslated term: モロッコ`はdual国籍chipの既知事象。
- **素材SHA-256**：作業前後で22ファイルすべて不変。
  - james-casebere：JA `e31e3b139296adae8c969a901911c7bfffd16d1fef33c6dc0b84c036a80be577` / EN `53230a8fd07d4bfebc7e78f4fc4cc8dd7624cbf40b0bbd05c4b031510ff8f1e8`
  - laura-letinsky：JA `6a6c4951e1f15782522eed64c9f768c1394eaa272c47419a78432f5f7f8d9eac` / EN `8db9180c5c0ab7ea41fb00ce5738e6d16a8ec0f3561302d0810f06010bcf16a2`
  - luc-delahaye：JA `765b141220d825d0f494dac52734693fbaebf6a8a8b76519dfcf8ff500cc1f33` / EN `e3b4da739293c35ef299d5a59adc697a54d5d65a3c0db380a8b398d2c8edcfbc`
  - richard-billingham：JA `ee4999595455c86cff9a527e9edf1d0adc8f4b1cd7f761bf3b0708aac894e941` / EN `b241987b638aab2f1f3e5c749eead9bdd0b11c0e939251d4390fbfa8c04328ea`
  - roe-ethridge：JA `9bc6ce9b4d8dd6aefd507f5109bf83ef7a42014680d384cef127497c2cebe818` / EN `8122c069fd960c43e4700b086dcc1762a6675307bf49fb75029ecaf3588cc440`
  - seung-woo-back：JA `da7459bbf7ce91bd050f7964433dd1282abe53542e6a7df2d3f647bb38300a09` / EN `dc03af01714472926ac7c31415cfe6fc9d9f96dc47fb809e00ff7b8cf65cbae3`
  - sharon-lockhart：JA `349171bdfa0496b4d48a292182840555b3b470583bd10e977698672a3171a7ff` / EN `b6f02da9d57d0e44f8c338458b50338d4deaae2d71aae5a0f7da8472b55d847a`
  - the-atlas-group-walid-raad：JA `79478636207bf8c8361c2ade1e97fa62ab7e25ed313601a16d08ca17799846d0` / EN `a3c8ba27fcb9c788cb73bff509ffaa06e68b5a9eb85fb4486e5ef06c65a94805`
  - tracey-moffatt：JA `28a4c98011605157189f4cbf7dee8c6cdaf7a91a1bfec785143315663c5934ae` / EN `2147d9d24af5a56f1f3d8212f504156ed183e9bc42c054e5044bfd5798077286`
  - valerie-belin：JA `9d035e7e5965026f5dfb96059d6bc0e8ee488cb9e82dd0369e768595cb128ad9` / EN `4127351bd8304ae59bf7c4cd2591907c0fa4ba2daa13c7014d8677a9d6ceddc1`
  - yto-barrada：JA `86c1b49e5bec7f19045394d83e6086d9b73786d8df26ad263233be3cd15cfece` / EN `7905e39b0f0acbe1ba4a59a4aed3e4de906cbf967a0febc490f72be1d07ece79`
- **backup**：未追跡でJA backup 11件、EN backup 11件、`scripts/<slug>-spec.json` 11件。GH Pages実機確認後に削除する。
- **commit**：なし（監督報告時点で未コミット・Daisuke承認待ち）。
- **wall-time**：50分（Daisuke実測。11名バッチ＝1名あたり約4.5分。Opus監督+Codex実装構成。engine不具合2件の発見・修正を含む）

## 2026-07-24 — JSON-LD Personキー退行ガードの追加

- **種別**：engine/ガード追加のみ。恒久変更は `scripts/preflight.py` と本ログの2ファイル。写真家ページ・正本JSON・importerの変更ゼロ。
- **穴の内容**：既存の `check_jsonld_birthdate()` は、本文またはheroから確定年を導出できる場合だけ `birthDate` 欠落をHARD FAILにするため、年を導出できないページではPersonノードの `birthDate` / `description` / `sameAs` 等が消えてもpreflight EXIT 0になる死角があった。
- **実装**：`check_jsonld_person_key_regression()` を追加。`_baseline_ref()` / `_git_show()` を使い、差分のある `photographers/*.html` / `en/photographers/*.html`（backup除外）について、baselineのJSON-LD Personノード群（`@graph`および配列`@type`対応）のキー集合と現行を比較する。キー消失だけをHARD FAIL、追加・値変更は許容。現行JSON-LDのparse失敗もHARD FAIL。新規ページ／baselineにPersonがないページはスキップ。意図的消失は `ALLOW_JSONLD_PERSON_KEY_LOSS` の空白/カンマ区切りslugで一時許容できる。
- **陽性/陰性テスト**：`photographers/james-casebere.html` でPersonの `birthDate` を1キーだけ削除 → 対象ページとキー名を列挙してpreflight **EXIT 1**。`sameAs` を1キーだけ削除 → 同じく **EXIT 1**。`additionalType` を1キー追加 → **EXIT 0**（キー追加は許容）。各テスト後、対象ページはSHA-256 `e9950735c45d9a360c4847a2a84944636cb838fc83dc04eda35ab575c471f246` および `git diff --exit-code HEAD` の両方でbyte一致復元を確認。
- **歴史データ実証**：直親 `cf5218014` の `james-casebere` Personには `birthDate` / `description` / `sameAs` が存在することを確認。`PREFLIGHT_BASE=cf5218014` とし、当時の不具合中間出力と同じ3キー欠落を一時再現してpreflightを実行 → `birthDate, description, sameAs` を列挙して **EXIT 1**。このガードがあれば今回のpushを止めていた。実証後は上記SHA-256とHEAD diff 0へ復元。
- **過去8ページの実測**：bruno-serralongue / naoya-hatakeyama / paul-graham / sophie-calle / takashi-homma / wang-qingsong / yang-fudong / daisuke-yokota は、`origin/main` と現行の8ページすべてでdiff 0、Personの `birthDate` / `description` / `sameAs` はbaseline/currentとも各 `0/0`。したがって既に欠落後のbaselineを基準にする現状では発火しない、という理解どおり。今後baselineに残る別キーが消えれば発火するが、既消失キーを遡及検出・復元するガードではない。
- **面（tracked 2）**：`scripts/preflight.py` ＋本ログ。
- **残る限界（既知・許容）**：①baseline時点ですでに無いキーは検知できない。②Personノード群のキー集合比較なので、複数Personノード間で同名キーが移動した場合は消失とみなさない。③値の変更・空値化はこのガードの対象外（既存の値検証ガードと別軸）。
- **commit**：なし（指示によりgit add / commit / push不実施）。
- **wall-time**：（Daisuke記入）

## 2026-07-24 — JA §REL 裸テキスト人名15件のリンク化（0723バッチ既知事項③の消化）

- **種別**：other（ページ修正のみ・写真家追加なし）。JA写真家8ページの §REL `ph-rel-list`（Photographers）に裸テキストで出ていた実在写真家名15件をサイト内リンク化。
- **方針判断**：恒久解決＝importer辞書補完を検討したが、`scripts/import_chatgpt_photographer.py` の `_build_name_slug_map()` は**定義のみで未使用（dead code）**。§REL の裸/リンク状態は素材が与えたものを `_parse_rel_item()` がそのまま保持する仕様で、裸名を自動リンクする経路は無い。自動リンカ追加は importer 自動化に当たり、Daisukeの打ち止め方針（2026-07-17）に抵触。JA HTMLは正本（手編集・永続）のため、正本を直接手編集する経路を採用。
- **面（8）**：`photographers/{james-casebere, luc-delahaye, richard-billingham, roe-ethridge, seung-woo-back, the-atlas-group-walid-raad, tracey-moffatt, valerie-belin}.html`。各 §REL li を `<li><a href="/photographers/<slug>.html">名</a> ― 理由</li>` 形式へ1:1置換（区切りは既存 `―`）。挿入15／削除15、本文・他セクション不触。
- **koester表記の統一（Daisuke決定）**：joachim-koester の正本表示名は card-data/ページ見出しとも「ヨアヒム・クスター」。§RELでは seung-woo-back=「ケスター」/ the-atlas-group=「コースター」と3表記に割れていたため、両リンクの表示テキストを正本「ヨアヒム・クスター」へ統一。
- **検証**：`check_content_loss.py` OK / `preflight.py` EXIT 0 / 追加15 href すべて実ファイル存在（リンク切れ0）/ `git status --short` は対象8ファイルのみ・他面差分0。
- **EN**：**2026-07-27の7名バッチに相乗りして対応済**（本ログ 2026-07-27 の項）。`data/photographers-en-content.json` の `site_directory_html` / `related_annotations` を直し `build_photographers_en.py --slug <slug>` で再生成。the-atlas-group-walid-raad の2件はEN側では対応済だったため、新規リンク化は13件。
- **commit**：なし（Daisuke承認待ち）。
- **wall-time**：（Daisuke記入）
## 2026-07-27 — 7名バッチupdate（ChatGPT新素材で本文全刷新・Opus監督/Codex実装）

- **種別**：update。既存スタブ7名（`amalia-ulman` / `artie-vierkant` / `eileen-quinlan` / `james-welling` / `lucas-blalock` / `shannon-ebner` / `thomas-demand`）のJA/EN本文・thesis・出典・§REL等を、ChatGPT新素材14ファイルで全刷新。
- **分業と停止**：Opus（メイン会話）が監督、Codex（`workspace-write` / `approval=never`）が実装。Codexの自主停止は**3回**。①パイロットで存在しないHito SteyerlへのhrefとAmazon検索URLを検出、②PHASE 2でJames Wellingの未対応`rev-*` 8系統と旧出典URL4件の消失ガードを検出、③PHASE 3でHEAD由来のRoe Ethridge Amazon検索URL2本による`check_en_entry` HARD FAILを検出。各回とも監督が独立実測して判断を返した。これとは別に、監督指定のパイロット完了停止とPHASE 2完了停止を各1回実施し、承認後だけ次phaseへ進行。
- **パイプライン**：各slugで `import_chatgpt_photographer.py --precheck` → `--update-existing --prepare` → `--update-existing --apply --force` → `--merge-to-en --apply` → `build_photographers_en.py --slug`。ENは正本 `data/photographers-en-content.json` 経由で再生成し、EN HTMLの直接編集なし。既存維持フィールドはhero眉 / Years / Country / Movement、素材採用フィールドはKeywords / description / 本文 / 出典 / thesis / §REL。works ui-termsは `公式サイト — Works Archive` → `Official Website — Works Archive` の1件だけadd-only追加。
- **監督判断**：
  1. `hito-steyerl`はリポジトリに実在しないため、amalia-ulman / artie-vierkantのJA §RELは裸テキスト化。解説文は保持し、ENもリンクなしで日英対称。
  2. amalia-ulmanのAmazon検索URL `/s?k=` は、書誌・ISBN照合済みの商品URL `https://www.amazon.com/Excellences-Perfections-Amalia-Ulman/dp/379138418X` へ差し替え。
  3. 素材の誤slugは実在slugへ張り替え：`jeff-wall`→`wall`、`barbara-kruger`→`kruger`、`walker-evans`→`evans`、`andreas-gursky`→`gursky`。JA/ENを対称化し、解説文を保持。
  4. thomas-demandのpercent-encoded movement hrefは、実在するサイト慣習形 `/movements/コンセプチュアルアート.html` へ非エンコード正規化。
  5. lucas-blalock 2件、shannon-ebner 2件の旧出典URL消失は、新素材の意図的な出典総入れ替えとして承認。4件を `scripts/intentional-replacements.json` に宣言。
  6. thomas-demand §RELで素材が裸テキストだったジェフ・ウォール / シェリー・レヴィーンは実在ページへリンク化。EN §RELは5→7項目となり、全リンク先実在。
  7. thomas-demandの旧`Staged Photography`削除SKIPは、①新JA/EN素材の§REL内に削除対象なし、②適用後JA §RELにもなし、③旧項目で新素材に対応物なし、の常設3条件を満たしたため`--force`を承認。
- **engine改良（`REV_CLASS_PAT`一般化）**：
  - ChatGPTが毎回 `rev-add` / `rev-third` … `rev-rework` のような新名称を作るため、8系統を列挙追加しても追いつかない。従来の `rev(?:[0-9]+|-current)|rev-red` を `rev(?:[0-9]+|-[a-z0-9]+(?:-[a-z0-9]+)*)` へ一般化し、他の3 alternative（`revision…` / `is-revised-…` / `…-revision-mark`）は不変。
  - リポジトリ全体で正規資産として使われる`rev-*`クラストークンは0件。CSSカスタムプロパティ`--rev-bg` / `--rev-text`はJames Wellingとansel-adamsで、適用前後ともそれぞれ3件 / 5件、`var(--rev-text)` 4件、`.ph-book-cta:hover` 1件、CSS byte一致で無傷。
  - 陽性14語（`rev-red` / `rev-current` / `rev1` / `rev-add` / `rev-third` / `rev-fifth` / `rev-sixth` / `rev-seventh` / `rev-eighth` / `rev-final` / `rev-rework` / `is-revised-2` / `revision3` / `second-revision-mark`）は全マッチ。陰性11語（`rev` / `red` / `revised` / `edit-red` / `is-revised` / `redux` / `covered` / `hundred` / `reverse` / `preview` / `ph-rev-block`）は全非マッチ。
  - 既存unwrap関数でJames WellingのJA HTML / EN正本JSONを処理し再生成。タグ除去後テキストSHA-256は除去前後で完全一致（JA `947f5974930d22822cf2f04a747864968aa3cb7707c6fd189bbde029e32b435d`、EN HTML `bd9ce5973e9fb841fd2b1a91ef2972f51def971c6cce3616dae79293a66ed166`、EN JSON `621055d1b29a0d5aea558e3e1f83ba5693985b59e8edf13c02e78854ac1112b2`）。対象7名JA/ENの`rev-*`クラストークンは0。`pytest`は環境に未導入のため起動不可だったが、既存の直接実行 `python3 scripts/test_importer_scaffold_inject.py` はEXIT 0。
- **フィデリティ**：
  - JA本文字数／unique出典：amalia-ulman `1045→4220` / `4→22`、artie-vierkant `920→3816` / `3→22`、eileen-quinlan `839→5199` / `3→24`、james-welling `687→6394` / `4→30`、lucas-blalock `888→3831` / `5→22`、shannon-ebner `959→4270` / `5→25`、thomas-demand `850→8409` / `4→55`。合計 **`6192→36139` / `28→200`**。
  - EN本文字数／unique出典：amalia-ulman `2050→10106` / `4→22`、artie-vierkant `2078→10347` / `3→22`、eileen-quinlan `1986→13370` / `3→24`、james-welling `3167→16571` / `4→30`、lucas-blalock `1769→10160` / `5→22`、shannon-ebner `1933→10726` / `5→25`、thomas-demand `3495→23117` / `4→55`。合計 **`18478→95397` / `28→200`**。
  - 全7名JA/ENともsup-ref dangling 0。JA/ENのタグ開閉（div / section）一致、レビューマーカー5種・二重ダッシュ・`prep-block`残存0。
- **検証**：
  - `check_content_loss.py`はOK、`preflight.py`はEXIT 0。対象7slugとPHASE 3対象9slugの`check_en_entry.py`はEXIT 0、builder `--dry-run`は全件SKIPPED 0。
  - JSON-LD Personキー集合は対象JA/ENで減少0。EN不可視要素はGA `G-2VRTV8BZEJ` / canonical / hreflang / og:image / JSON-LDがbaselineと同数。対象7名の§RELリンク切れ0。
  - `data/photographers-en-content.json`はキー数306不変、`_meta`不変。最終変更キー17件は7名バッチ、PHASE 3の実差分8件、Amazon相乗り2件のみ。`data/photographers-en-ui-terms.json`の差分は上記1件のみ。
  - 禁止面（card-data / cards-archive / archive / eras / countries / movements / design / styles / new-design / relations）の差分0。
- **PHASE 3相乗り**：
  - EN §RELの裸名リンク化15件 / 8slugを確認。うちthe-atlas-group-walid-raadのSophie Calle / Joachim Koester 2件は作業開始時点ですでに正本JSON・EN HTMLとも指定リンク済みで、残る13件を追加。全15 hrefは各1件、リンク先11ファイルは全て実在。再生成差分は§RELだけで、本文・thesis・出典・JSON-LDは不変。
  - becher EN JSON-LD PersonへJAと同じ `birthDate:"1931"` / `deathDate:"2007"` を追加。Personキー集合はこの2キーの増加だけで、本文・§REL・出典は不変。
  - PHASE 3対象のJA 8slug+becherは原則差分0。後述のAmazon是正対象と重なるroe-ethridge / tracey-moffattだけは、監督追加指示どおりJA写真集CTAのみ変更し、それ以外は不変。
- **今回のついで対応（HEAD由来Amazon検索URL8本）**：
  - サイト全体再走査で見つかったroe-ethridge / sharon-lockhart / tracey-moffatt / yto-barradaのJA/EN各2本を是正。監督が書誌・版を照合した6本はamazon.comの検証済み`/dp/`へ置換し、`Tracey Moffatt: Montages`と`Yto Barrada: Part-Time Abstractionist`は検証済み商品ページが無いためCTA要素だけを除去。書名・meta・noteは不変。
  - 旧8URLを理由付きintentional replacementとして宣言。4slugの`check_en_entry.py`はEXIT 0。trackedサイト全体の `amazon.*/(s?|s/ref|gp/search|field-keywords)` URLは0件。
  - **フォローアップ候補**：Montages / Part-Time Abstractionistへ後日リンクを付ける場合は、Daisuke側での書誌・商品ページ確定が必要。代替URLは推測しない。
- **素材SHA-256**：作業前後で14ファイルすべて不変。
  - amalia-ulman：JA `28a2ded1a0c15e0757c9eed94cac8c2871f5325f5dca94e3d6886bc9e68d1b12` / EN `12864610062e8bc4548a23742076abc3be9208c69c72728e43b50b7d213c204e`
  - artie-vierkant：JA `7c410849897dedcbe4a6d8ca36ba33d90655c7f1398c0751b9f7cb93412eceb6` / EN `b838159786041dffb1a345aafb60e9e6060afa0d80bfa0861ed62df749a7023e`
  - eileen-quinlan：JA `4b3bab4b2ea90db661a65800518f74ab08828638225f5caa05b0a59c1916da7a` / EN `1f830849b2b1a33a199b11d070e57755b01610fb44ab7a6675d4dfe76e42b461`
  - james-welling：JA `fc6afb868c3309549a854a43117502195b33017d0bf3b1f51f21b1a66ae7ae43` / EN `fabf12a7ebf7a7fcaa457becd47531418ada6718615184d6990226aef9338180`
  - lucas-blalock：JA `76ed60ac366ed881be320ed935dd02eeff33b7c9b44b78c21d4f91bca24d1634` / EN `7b4f458a363d06c1d09c09d341204ca3caa76fbf0861e6c9970b3008d415292c`
  - shannon-ebner：JA `04691780a39415c3c599cf629a46623086509fa326067f8775b44936fe632d48` / EN `47ba617a7612353fd6dfff0b4767394a3c8d075bb9a30e862bf4711535d388d9`
  - thomas-demand：JA `9406ed950ef53038be907f8b771e534d2f2a964e5a98756fb6a66307508608cc` / EN `b29cbc07d129f1cfd736d672f90626385f6598bd0418c800e3cb214cbc69d935`
- **面（tracked 34）**：JA写真家HTML 11、EN写真家HTML 17、EN正本JSON 1、ui-terms 1、engine/test/intentional-replacements 3、本ログ1。禁止面差分0。
- **backup**：7名バッチのJA/EN backupとspecは未追跡のまま保持。GH Pages実機確認後に削除する。
- **commit**：Daisuke承認のうえ push（2026-07-27）。
- **wall-time**：60分（Daisuke実測。7名バッチ＝1名あたり約8.6分。Opus監督+Codex実装構成。engine一般化1件＋相乗りタスク3件〈EN §REL裸名15件・becher JSON-LD・Amazon検索URL8本是正〉を含むため、11名50分（1名4.5分）より1名あたりは遅い。刷新そのものの速度は同等）。

## 2026-07-30 — 4名バッチupdate（ChatGPT新素材で本文全刷新・Opus監督/Codex実装）

- **種別**：update。対象は `natalie-czech` / `rashid-johnson` / `ryan-mcginley` / `viviane-sassen`。既存JA/EN本文・thesis・出典・§REL等を、`photography history/re-photographer/20260729/` のChatGPT新素材8ファイルで全刷新。カード・archive・年代・国・運動・スターマップ・共通CSS等は不触。
- **分業と停止**：Opus（メイン会話）が監督、Codex（`workspace-write` / `approval=never`）が実装。Codexの自主停止は**2回**。①PHASE 1で`--update-existing`が毎回無条件印字する「works ui-terms追加候補」を検出結果と誤認して停止。監督が実検出器`--bundle-to-en`を独立実行し「対象なし」＝定型注意書きと実測して却下。②PHASE 2で旧出典URL3本の消失をpreflightがHARD検出して停止。監督が新素材への非存在を実測し、新素材20出典への意図的総入れ替えとして承認。これとは別に、監督指定のパイロット完了停止とPHASE 2完了停止を各1回実施し、承認後だけ次phaseへ進行。
- **パイプライン**：各slugで `import_chatgpt_photographer.py --precheck` → `--update-existing --prepare` → `--update-existing --apply --force` → `--merge-to-en --apply` → `build_photographers_en.py --slug`。ENは正本`data/photographers-en-content.json`経由で再生成し、EN HTMLの直接編集なし。既存維持＝hero眉 / Years / Country / Movement、素材採用＝Keywords / description / 本文 / 出典 / thesis / §REL。works ui-terms追加は0件。
- **手作業点 / engine改良**：手作業は3系統。①JA/EN §RELの既存優先add-only統合と実在ページへのリンク化、②素材ENのJA向け§REL href 2本をEN正本で`/en/`付きへ正規化、③旧出典URL3本の意図的消失宣言。手作業ボトルネックは、ryan-mcginleyの同義語・人物重複を既存解説ごと保持する§REL統合と、JA複合1項目をEN builderのディレクトリ形式へ写像する確認。**engine改良0件**。
- **監督判断**：
  1. **§RELは削除ゼロ方針**を採用。spec §14 Bの機械適用では削除承認になり得るが、写真概念主義↔コンセプチュアルアート、構成写真↔ステージド写真は実質同一物で条件3が成立しないため、「既存項目を全維持したうえで素材の非重複項目を追記、重複は既存優先」に変更。結果、Related削除SKIPは発生せずbuilder `--force`不要。
  2. §REL人名は、実ページのある`shannon-ebner` / `thomas-ruff` / `larry-clark` / `wall` / `gregory-crewdson` / `manray` / `mika-ninagawa`をリンク化。ページ非実在のEd Ruscha / John Baldessari / Lorna Simpson / Carrie Mae Weems / David Hammons / Glenn Ligon / Deana Lawsonは裸テキスト維持。素材の運動語11件は対応movementsページが無いため全て裸テキスト。
  3. ryan-mcginleyの「ジェフ・ウォール／グレゴリー・クリュードソン」は、JAでは1項目のまま各人名を`wall` / `gregory-crewdson`へリンク化。EN builderのディレクトリ形式では2リンク項目に分かれるため、両項目の解説に相手方を明記。
  4. 素材ENの§REL内リンクがJAページを指すバグ（`/photographers/goldin.html` / `/photographers/lee-miller.html`）を、EN正本JSON側で`/en/`付きへ正規化。素材原本は不触。
  5. 旧出典URL3本（`https://www.hauserwirth.com/artists/2830-rashid-johnson` / `https://www.moma.org/collection/artists/42465` / `https://www.moma.org/artists/72358`）の消失は、新素材20出典への意図的総入れ替えとして承認し、`scripts/intentional-replacements.json`へ宣言（12→15要素、既存12要素は完全一致）。3本とも新素材6ファイルに非存在をgrep実測し、作家プロフィール一覧ページが個別作品・展覧会URLへ置換された形と判断。
  6. works ui-terms追加候補による停止は誤検知。`--update-existing`が無条件印字する定型行で、実検出器`--bundle-to-en`は4slugとも「対象なし」。worksチップのラベルがJA素材側から英語表記で、和訳対象が存在しない。
- **`photographer-index`の削除（既知・実害なし）**：全8ページで`<script id="photographer-index" type="application/json">`が1→0。今回のregressionではなくimporterの既存挙動。サイト全体でもJA 304ページ中210・EN 320ページ中210のみが保持し、2026-07-27バッチの7名も既に0（push済・受容済）。消費側は`getElementById('photographer-index')`がnullなら`fetch('/card-data.json')`へフォールバックし、新ページにも当該コードがJA/ENとも残存するためページ内検索は動作する。ファイルサイズ大幅減の主因もこれで、JAは107〜108KB→65〜71KB、ENは105〜106KB→68〜73KB。
- **フィデリティ**：

  | slug | JA本文字数 | EN本文字数 | JA unique出典 | EN unique出典 |
  |---|---:|---:|---:|---:|
  | natalie-czech | 781→3,945 | 1,811→10,631 | 4→20 | 4→20 |
  | rashid-johnson | 1,128→4,871 | 2,311→12,742 | 5→20 | 5→20 |
  | ryan-mcginley | 855→4,557 | 1,947→12,228 | 4→20 | 4→20 |
  | viviane-sassen | 957→5,085 | 2,041→13,196 | 4→20 | 4→20 |
  | **合計** | **3,721→18,458** | **8,110→48,797** | **17→80** | **17→80** |

  全4名JA/ENともsup-ref dangling 0、レビューマーカー0、JA §REL二重ダッシュ0、`prep-block` 1→0。タグ開閉はJA全員div 92/92・section 9/9、ENはnatalie-czech 133/133・rashid-johnson 132/132・ryan-mcginley 133/133・viviane-sassen 133/133、sectionは全員9/9。
- **ファイルサイズ（bytes）**：natalie-czech JA `107759→65840` / EN `105519→68641`、rashid-johnson JA `108997→69184` / EN `106548→71220`、ryan-mcginley JA `108407→68558` / EN `106239→71891`、viviane-sassen JA `108471→71335` / EN `105941→73239`。
- **Amazon / photobooks**：4名ともJA/ENの写真集欄は「準備中」プレースホルダでAmazonリンク0。既存維持ルール（既存があれば維持／無ければ素材採用、ASIN解決はバッチ内で行わない。Daisuke再確認2026-07-30）は今回no-op。EN正本の準備中`photobooks_html`は4名ともbyte一致（227/228字）、同セクションの`data-nosnippet`は1→1、新規`/s?k=`検索URL0。公開HTMLの`data-nosnippet`はJA 9→8 / EN 8→7で、WORKSの`prep-block`実本文化1件分のみ減少。
- **検証**：4slugの`check_en_entry.py`は全件OK。`check_content_loss.py` OK、`preflight.py` EXIT 0、builder `--dry-run`は4slugともSKIPPED 0。preflightは上記intentional-replacement 3件をINFO適用し、4名JA/ENの`data-nosnippet`各1減を既知WARNとして表示（既存stale宣言WARNは今回の回帰ではない）。JSON-LD Personキーは全4名JA 8→8 / EN 9→9で減少0。EN不可視要素は全員GA 2 / canonical 1 / hreflang 3 / og:image 1 / JSON-LD 2でbackupと同数。§RELリンクはJA/ENとも実ファイルを`ls`確認して切れ0、EN §REL内の`/photographers/`直下href 0。
- **正本・禁止面**：`data/photographers-en-content.json`はキー数306不変、`_meta`不変、変更キーは対象4slugのみ。`data/photographers-en-ui-terms.json`差分0。禁止面（card-data / cards-archive / archive / eras / countries / movements / design / styles / new-design / relations / supplement / essay-overrides）差分0、他写真家ページ差分0。
- **面（tracked 11）**：JA写真家HTML 4、EN写真家HTML 4、EN正本JSON 1、intentional-replacements 1、本ログ1。`docs/importer-scaffold-inject-spec.md`のAmazonリンク優先順位ルール13行は作業前からあるDaisukeの別件未コミット差分で、この面数に含めず不触。
- **素材SHA-256**：作業前後で8ファイルすべて不変。
  - natalie-czech：JA `0783670ba2faa2d43dbae164d9658f3958e9cad57b4934fe4c58264e66baaf7b` / EN `11d4aeb7d3f1283f486c923f8921ebb167a4f636e83e9229ae4c491b7b0f93b3`
  - rashid-johnson：JA `eff0dacd4bad0c544a48d13d70dafefbb61a6837727a9f62ee74c822d4f61217` / EN `3ba273f038da17d66f1f6ad056e26f351f690032f93bb8303ddccbcc77e6e255`
  - ryan-mcginley：JA `89a29df1ab87f89d05ea11f2453408749621ca05c29e5dbb654593386f7f3e24` / EN `fa76aea94a500afc0be49649f89e73c5e5da28e55fb192b302e9d4ed05ca65ff`
  - viviane-sassen：JA `7c5a7c2cdf3f3e1530dd7ea87aed291bdd9103c83a469f13f06ccbda6937aa33` / EN `50ccff9c470a80eed9bd1caf7afe2a7b3f539df0a4b608d84d4f7cf54ebadfe7`
- **backup**：4名分のJA/EN backup各4件と`scripts/<slug>-spec.json` 4件は未追跡のまま保持。GH Pages実機確認後に削除する。
- **commit**：Daisuke承認のうえ push（2026-07-30）。
- **wall-time**：27分（Daisuke実測。4名バッチ＝1名あたり約6.8分。Opus監督+Codex実装構成。相乗りタスクなし・素材が過去バッチより清潔〈`rev-*`マーカー0・Amazonリンク0・存在しない内部リンク0・works ラベル英語表記済〉だったため、7名60分（1名8.6分）より1名あたり速い。11名50分（1名4.5分）より遅いのはバッチ規模が小さく固定費の按分が効かないため）。

## 2026-07-30 — 5名バッチupdate（ChatGPT新素材で本文全刷新・PHASE 2完了）

- **種別**：update。`an-my-le` / `barbara-probst` / `jean-luc-moulene` / `jochen-lempert` / `simone-nieweg` のJA/EN本文・thesis・出典・§REL等を、`photography history/re-photographer/0730/` のChatGPT新素材10ファイルで全刷新。
- **パイプライン**：各slugで `--precheck` → `--update-existing --prepare` → `--update-existing --apply --force` → `--merge-to-en` dry-run / apply → `build_photographers_en.py --slug`。ENは正本 `data/photographers-en-content.json` 経由で再生成し、EN HTMLの直接編集なし。
- **手作業点 / bug / engine改良**：手作業3系統。①§RELの既存項目・annotationを既存表現優先で復元し、素材の非重複項目をadd-only追記。②素材§RELの誤slug `bernd-hilla-becher` を `becher` へ是正し、ENは `/en/photographers/` へ正規化。サイドナビ由来の `sugimoto` / `barbara-probst` / `helen-van-meene` は転用なし。③5名のJA §REFへbackupの「関連データベース・アーカイブ」計14リンクを素材リンクより上へ復元し、JA/ENの§REF集合を一致。bug 0、engine改良0。
- **フィデリティ**：

  | slug | JA本文字数 | EN本文字数 | JA unique出典 | EN unique出典 | JA bytes | EN bytes |
  |---|---:|---:|---:|---:|---:|---:|
  | an-my-le | 674→4,876 | 2,143→12,827 | 3→25 | 3→25 | 107,036→69,393 | 105,575→72,232 |
  | barbara-probst | 738→5,198 | 1,720→13,255 | 3→23 | 3→23 | 106,957→70,441 | 105,034→72,095 |
  | jean-luc-moulene | 765→5,452 | 2,463→14,130 | 3→27 | 3→27 | 108,030→72,570 | 106,409→74,792 |
  | jochen-lempert | 787→4,781 | 2,376→12,691 | 3→24 | 3→24 | 107,550→69,768 | 105,961→72,490 |
  | simone-nieweg | 776→4,768 | 2,524→12,563 | 3→22 | 3→22 | 108,091→69,095 | 106,686→71,060 |
  | **合計** | **3,740→25,075** | **11,226→65,466** | **15→121** | **15→121** |  |  |

- **構造・不可視要素**：全5名JA/ENともsup-ref dangling 0、revマーカー0、二重ダッシュ0、`prep-block` `2→0`。タグ開閉はJA div `75/75または76/76→95〜100/95〜100`・section全員 `8/8→9/9`、EN div `75/75または76/76→139〜154/139〜154`・section全員 `8/8→9/9`。節見出し数は全員JA/ENとも `7→8` で減少0。JSON-LD Personキーは全員JA `8→8` / EN `9→9`、減少0。ENのGA 2 / canonical 1 / hreflang 3 / og:image 1 / JSON-LD 2は全員backupと同数。
- **§REF / §SRC**：5名全員でJA/ENの現§REF URL集合が一致（an-my-le 7 / barbara-probst 6 / 他3名各7）、§SRC URL集合も一致（25 / 23 / 27 / 24 / 22）。旧URLで両言語ページから消えたものは監督承認済みBarbara ProbstのMoMA PDF 1本だけ。`intentional-replacements.json`へ1件add-only宣言し、要素数 `15→16`、既存15要素は完全一致。
- **§REL / Amazon**：JA/ENの§RELリンク先は全件 `ls` 実在、切れ0、EN §REL内の `/photographers/` 直下href 0。Simone Niewegだけ素材の `https://www.amazon.co.jp/dp/3829605944` をJA/ENへ各1本採用。他4名0、新規 `/s?k=`検索URL0。
- **検証**：5slugの`check_en_entry.py`全件OK、`check_content_loss.py` OK、`preflight.py` EXIT 0、builder dry-runは全件SKIPPED 0。preflightはMoMA PDF 1件のintentional replacementをINFO適用し、各JA/ENの`data-nosnippet`各1減を既知WARNとして表示。既存stale宣言WARN15件は今回の回帰でなく不触。
- **正本・禁止面**：`data/photographers-en-content.json`はキー数306不変、変更キーは対象5slugのみ、他301キーと `_meta` は値不変。禁止面（card-data / cards-archive / archive / eras / countries / movements / design / styles / new-design / relations / supplement / essay-overrides / ui-terms）差分0、対象外写真家ページ差分0。
- **素材SHA-256**：作業前後で10ファイルすべて不変（提示値と一致）。
- **面（tracked 13）**：JA写真家HTML 5、EN写真家HTML 5、EN正本JSON 1、intentional-replacements 1、本ログ1。対象5名のJA/EN backup各5件とspec 5件は未追跡のまま保持。
- **手作業ボトルネック**：§REL add-only統合の既存annotation復元と、§REF / §SRC旧URLのJA/EN集合比較・旧リンク14件のJA再移植。
- **PHASE 3相乗り（種別=other）**：サイト内部デッドリンクを最小差分で是正。JAは `thomas-demand` 1件（`andreas-gursky`→`gursky`）、`sakiko-nomura` 4件（`nan-goldin`→`goldin` 1件、`nobuyoshi-araki`→`araki` 3件）、`miyako-ishiuchi` 1件（`fukase`→`masahisa-fukase`）、`nerhol` 2件（`tokihiro-sato`→`jikei-sato`）、`emerson` 1件（存在しない`group-f64`へのアンカーを解除）。Emerson ENは正本JSONの同アンカーだけを解除してbuilder再生成し、HTML差分はアンカー解除1行と承認済みテンプレ追随4行のみ（`data-nosnippet` `3→7`、Worksの`↗` `5→8`）。8ディレクトリ1,020 HTML・内部HTML href 17,120件をURLデコード後に再監査し、残存デッドリンクは既知の `en/photographers/toyoko-tokiwa.html`→`/en/colophon.html` 1件のみ。PHASE 3対象は0件。touchedはJA 5、EN 1、EN正本JSON 1、本ログ1（既存バッチ差分との重複を含む）。engine改良0、フィデリティN/A。
- **監督の指示ミスと往復**：Codexの自主停止は**4回**、うち**2回は監督の前提誤り**。①`data/photographers-en-content.json` の `pages` キーが拡張子つき `<slug>.html` であることを見落とし、拡張子なしで存在確認して「5slug未登録・キー数306→311」という誤条件を渡した（実際は全件登録済み・306不変）。同じ誤りでPHASE 3の `emerson` にも「EN正本未登録＝EN HTML直編集が正しい」と誤指示した（実際は登録済みで、JSON修正＋再生成が正）。②`sakiko-nomura` の `nobuyoshi-araki` を href集合化して数えたため「2箇所」と伝えたが実際は3箇所（§RELの1件を落としていた）。残り2回は正当な停止（Barbara ProbstのMoMA PDF消失のHARD検出／emerson EN再生成が指定外の4行差分を生む件）で、いずれも監督が実測して承認した。**再発防止**：正本JSONの登録有無は必ず `<slug>.html` で照合するか `build_photographers_en.py --slug S --dry-run` の SKIPPED 有無で判定する。href件数は集合化せず出現回数で数える。
- **監督が独立実測で見つけた欠陥（ガード未検出）**：JA §REFの旧「関連データベース・アーカイブ」リンクが素材の§REFで総入れ替えされ、ENは merge の skip-empty で保持されるため**日英が非対称**になっていた。`preflight.py` も `check_content_loss.py` も検出しない。5名計14リンクをJAへadd-only復元して集合一致させた。§REL同様「§REFも削除ゼロ・add-only・既存優先」を今後の既定とする。
- **commit**：Daisuke承認のうえ push（2026-07-30）。
- **wall-time**：40分（Daisuke実測。5名バッチ＝1名あたり約8.0分。Opus監督+Codex実装構成。相乗りタスク1件〈サイト全体の内部デッドリンク監査＋7箇所是正〉と、監督の前提誤りによる往復2回を含む。相乗り無し・素材清潔だった4名27分（1名6.8分）より1名あたり遅いのは、この往復2回と§REF非対称の発見・14リンク復元が加わったぶん）。

## 2026-07-30 — preflight に内部デッドリンク検査を追加（種別=other / ガード追加）

- **動機**：同日の0730バッチで、ChatGPT素材の §REL が実在しない slug（`bernd-hilla-becher` / `sugimoto` / `helen-van-meene`）を指していたが、`preflight.py` に**ファイル実在判定が1つも無く**（`os.path.exists` 等0件）機械が検出できなかった。単発スクリプトで初めてサイト全体7箇所（7種8箇所のうち`/en/colophon.html`以外）を発見したため、同種の再発を自動で止める。Daisuke判断で「検査のみ追加／素材の正規化プリステップは見送り」。
- **実装**：`scripts/preflight.py` に `check_internal_dead_links()` を追加し `main()` の `check_en_lang_toggle_active()` 直後へ配線。公開HTMLの `href="/….html"` を **URLデコードしてから**実在判定する（`movements/` は日本語ファイル名が正のため、デコードを忘れると全件デッドリンクに見える）。段階付けは preflight の設計方針（HARD は現在グリーンな不変条件のみ）に合わせた: **変更したページのデッドリンク=HARD / 未変更ページの既存デッドリンク=WARN / `KNOWN_MISSING_HREFS`=既知WARN**。コロフォン2件（`/colophon` 900ページ・`/en/colophon.html` 1ページ）を方針未決として辞書登録。
- **検証（4挙動を実測）**：①クリーンツリーで EXIT 0・コロフォン2件が既知WARN表示。②`photographers/nerhol.html` の `jikei-sato`→`tokihiro-sato` を1件注入すると **HARD FAIL でブロック**（`preflight: FAILED`）、revert で復帰。③`photographers/eugene-atget.html` のURLエンコード済み日本語href 5件を**誤検出0**。④`KNOWN_MISSING_HREFS` を空にすると未変更ページの `/en/colophon.html` が **HARD 0件・WARN 1件**に落ちる。
- **面（tracked 3）**：`scripts/preflight.py`（+約75行）、`docs/generators-and-guards.md`（「機械チェック」節へ仕様・注意・是正方針を追記）、本ログ1。ページHTML・正本JSON・禁止面の差分0。
- **wall-time**：Daisuke記入。

## 2026-08-03 — 14名バッチupdate（ChatGPT新素材で本文全刷新・Opus監督/Codex実装）

- **種別**：update。対象は `annika-von-hausswolff` / `beate-gutschow` / `jitka-hanzlova` / `marnix-goossens` / `takashi-yasumura` / `dirk-braeckman` / `elina-brotherus` / `hellen-van-meene` / `lidwien-van-de-ven` / `olivo-barbieri` / `rut-blees-luxemburg` / `santiago-sierra` / `santos-r-vasquez` / `tacita-dean`。`0803/` のChatGPT新素材28ファイルでJA/EN本文・thesis・出典・§REL等を全刷新。Annikaをパイロットとして監督が独立実測・承認後、残り13名を3〜4名単位で中間検査しながら実施。
- **パイプライン**：各slugで `--precheck` → `--update-existing --prepare` → `--update-existing --apply --force` → `--merge-to-en` dry-run / apply → `build_photographers_en.py --slug`。ENは正本 `data/photographers-en-content.json` の拡張子つきキー経由で再生成し、EN HTML直接編集なし。hero眉 / Years / Country / Movementは既存維持、AmazonのASIN・`/dp/`調査は不実施。
- **手作業点 / bug / engine改良**：手作業3系統。①§RELを既存項目・既存annotation優先のadd-onlyで統合し、素材の非重複項目を追記。②backupの§REF旧リンクを素材リンクより上へ復元し、全14名でJA/EN URL集合を一致。③JA §RELの裸人名を実在確認して4件リンク化。bug 0、engine改良0。手作業ボトルネックは§RELの人物同定・slug実測と、機械が検出しない§REF旧URLの集合比較。
- **フィデリティ**：

  | slug | JA本文字数 | EN本文字数 | JA unique出典 | EN unique出典 | JA bytes | EN bytes |
  |---|---:|---:|---:|---:|---:|---:|
  | annika-von-hausswolff | 1,247→5,646 | 3,693→12,917 | 4→22 | 4→22 | 110,377→72,051 | 110,480→74,071 |
  | beate-gutschow | 1,263→4,480 | 5,117→11,635 | 4→22 | 4→22 | 112,331→69,018 | 113,445→71,991 |
  | jitka-hanzlova | 664→5,372 | 3,162→12,952 | 3→22 | 3→22 | 107,681→70,076 | 108,875→72,522 |
  | marnix-goossens | 657→4,427 | 3,045→10,438 | 3→22 | 3→22 | 107,310→68,180 | 108,806→69,838 |
  | takashi-yasumura | 628→5,139 | 2,833→12,395 | 3→22 | 3→22 | 107,429→69,484 | 108,708→72,828 |
  | dirk-braeckman | 949→3,422 | 3,630→9,596 | 4→25 | 4→25 | 108,438→65,997 | 109,448→69,565 |
  | elina-brotherus | 830→3,591 | 3,200→9,767 | 3→27 | 3→27 | 108,280→67,125 | 108,731→70,962 |
  | hellen-van-meene | 738→3,919 | 2,223→10,655 | 3→20 | 3→20 | 107,943→69,138 | 106,069→71,284 |
  | lidwien-van-de-ven | 750→4,378 | 2,023→11,301 | 2→17 | 2→17 | 108,176→69,046 | 105,776→70,393 |
  | olivo-barbieri | 839→3,632 | 3,167→10,011 | 3→26 | 3→26 | 108,178→67,654 | 108,714→71,231 |
  | rut-blees-luxemburg | 862→3,783 | 3,161→10,123 | 3→25 | 3→25 | 108,730→67,606 | 109,051→71,148 |
  | santiago-sierra | 833→4,825 | 2,491→12,418 | 2→20 | 2→20 | 108,530→71,955 | 106,220→73,992 |
  | santos-r-vasquez | 4→2,840 | 12→6,516 | 0→13 | 0→13 | 102,215→61,184 | 100,599→61,478 |
  | tacita-dean | 682→3,852 | 3,047→9,886 | 3→27 | 3→27 | 107,492→67,439 | 108,224→70,762 |

- **Santos抽出確認**：素材が他より小さいため個別確認。JA/ENとも本文節4、JA本文2,840字 / EN本文6,516字、unique出典13 / 13、sup-ref dangling 0で、空抽出・節欠落なし。
- **§REL相乗り**：新規リンク化4件＝アン＝ソフィ・シデン→`ann-sofi-siden`、サンナ・カンニスト→`sanna-kannisto`、リネケ・ダイクストラ→`rineke-dijkstra`、シンディ・シャーマン→`sherman`。見送り16件＝ベルティアン・ファン・マネン、エルスペス・ディーデリクス、ロレッタ・ラックス、イネス・ファン・ラムスウィールド／ヴィノード・マタディン、アラン・セクラ、マーサ・ロスラー、アリ・マルコポロス、エミリー・ジャシール、ハンス・ハーケ、アラン・セクラ、タニア・ブルゲラ、テレサ・マルゴレス、ウィリアム・リーヴィット、クリストファー・ウィリアムズ、イ・ジヨン、マレン・リュプケ＝ティドウ。いずれも候補slugを`ls`してページ非実在のため裸テキスト維持。
- **素材誤slug是正**：`cindy-sherman→sherman` / `jeff-wall→wall` / `andreas-gursky→gursky` / `welling→james-welling` / `ruff→thomas-ruff` / `kawauchi→rinko-kawauchi` / `sugimoto→hiroshi-sugimoto`。JA/ENとも実在slugへ統一。Hellen本人のslug・canonical等は全て `hellen-van-meene`（l 2個）を維持。
- **構造・不可視要素**：全14名JA/ENでJSON-LD Personキー減少0、sup-ref dangling 0、rev等レビューマーカー0、JA §REL二重ダッシュ0、`prep-block`残存0。div / sectionは全28ページで開閉一致。EN不可視要素は全員GA 2 / canonical 1 / hreflang 3 / og:image 1 / JSON-LD 2でbackupと同数。
- **§REL / §REF / Amazon**：§RELリンク数（JA/EN）はAnnika 7/7、Beate 6/6、Jitka 3/3、Marnix 4/4、Takashi 7/7、Dirk 5/5、Elina 6/6、Hellen 4/4、Lidwien 2/2、Olivo 5/5、Rut 5/5、Santiago 1/1、Santos 1/1、Tacita 5/5。計122リンクを全件`ls`実在確認し切れ0、EN §RELの`/photographers/`直下href 0。§REF URL集合は全14名でJA/EN一致（6 / 6 / 6 / 6 / 6 / 5 / 6 / 13 / 10 / 6 / 6 / 13 / 5 / 6）。新規Amazon `/s?k=`検索URL0。
- **検証**：3〜4名ごとの`check_content_loss.py`は全回OK、`preflight.py`は全回EXIT 0。最終も`check_content_loss.py` OK / `preflight.py` EXIT 0。14slugの`check_en_entry.py`は全件EXIT 0、builder `--dry-run`は全件EXIT 0・SKIPPED 0。Elinaの未翻訳語`フィンランド`WARN、data-nosnippetのJA/EN減少、既存stale intentional-replacement WARNのみ非ブロック。
- **正本・禁止面**：`data/photographers-en-content.json`はpagesキー数306不変、変更キーは対象14slugの拡張子つきキーのみ、`_meta`不変。禁止面・対象外写真家ページのtracked差分0。
- **素材SHA-256**：作業前後で28ファイルすべて不変（28/28一致、mismatch 0）。
- **面（tracked 30）**：JA写真家HTML 14、EN写真家HTML 14、EN正本JSON 1、本ログ1。JA/EN backup各14件とspec 14件は未追跡のまま保持。
- **監督の独立監査**：Codex報告を鵜呑みにせず、監督側で①§RELリンク122本の実在、②§REF URL集合のJA/EN一致、③JSON-LD Personキー、④sup-ref dangling、⑤div開閉、⑥h3数のJA/EN一致、⑦EN本文のCJK混入、⑧EN正本のキー数・変更キー・`_meta`、⑨素材28ファイルのSHA-256、⑩相乗りで見送った16人名のページ非実在、を全て再実測。Codex報告との齟齬0。`santos-r-vasquez` のEN JSON-LD PersonキーだけJA/他13名の9に対し8だが、backupも8で**今回の減少ではない**（元からbirthDate無し）ことを確認。
- **事故・往復**：Codexの自主停止0、監督の前提誤り0。パイロット1名→監督監査→残り13名一括の型がそのまま通った。唯一の事象はMCPのアイドルタイムアウト（1800秒）でCodexの応答チャネルが切れたこと。作業自体は完走しており、以後の検証は監督側の独立実測で代替した。**14名規模のバッチはMCPのタイムアウトを超えうるため、次回以降は分割投入するか、タイムアウトを延ばしてから流す**。
- **commit**：Daisuke承認のうえ push（2026-08-03）。
- **wall-time**：48分（Daisuke実測。14名バッチ＝**1名あたり約3.4分**でこれまでの最速。既知記録は11名50分＝1名4.5分、5名40分＝1名8.0分、4名27分＝1名6.8分。バッチ規模が大きいほど固定費（spec読み・段取り・最終検証一式）が按分されて1名あたりが下がる傾向が、14名でも継続して確認できた。相乗りタスク1件〈JA §REL裸人名リンク化・4件〉を含む）。

---

## 2026-08-04 — sitemap 再生成（種別=other・軽量行）

- **対象**：7月に追加した4名（`aya-fujioka` / `eiko-yamazawa` / `mari-katayama` / `yuki-tawada`）が
  `sitemap.xml` 未掲載だったため再生成。GSC効果検証の副産物として発見。
- **サーフェス変更数**：2ファイル（`sitemap.xml`・`scripts/generate_sitemap.py`）。写真家ページ本体は無変更。
- **結果**：766 → **774 URL**。追加8件（上記4名の JA+EN）、削除0件、lastmod更新357件
  （git 実コミット日ベース。`archive.html` 等4件を `git log -1 --format=%as` と突き合わせ一致を検算）。
- **地雷（重大・push前に検知）**：素で再生成したら **766 → 3,097 URL** に膨張。原因は `.claude/worktrees/` に
  残っていた**3つの放置worktree（各131MB・サイト全体の完全な複製）**で、2,322件の重複URLが流入していた。
  `generate_sitemap.py` が `rglob("*.html")` でリポジトリ全走査する一方、ドットディレクトリの除外が
  無かったため。**そのまま push していれば全ページ分の重複コンテンツをGoogleへ提出していた。**
  差し戻したうえで生成元に除外を追加（再発防止）。
- **生成元の恒久修正2件**：①パス途中の `.` 始まりディレクトリを除外。②backup判定を
  `-backup.html` 完全一致から `-backup\d*\.html` へ一般化（`movements/ステージド写真-backup2.html` が
  すり抜けて1件混入していた）。
- **検証の罠**：`git status --porcelain | grep '\.html$'` は git が日本語パスをクォートするため
  **末尾の `"` で外れ、非ASCIIの未追跡HTMLを取りこぼす**（これで一度「未追跡ゼロ」と誤判定）。
  同じく sitemap とディスクの突き合わせは `urllib.parse.unquote` 必須（素の basename 比較で
  `jp-中山岩太.html` 等23件を「未掲載」と誤集計し、訂正した）。
- **検証**：`check_content_loss.py` OK / `preflight.py` EXIT 0。WARN は既存の stale
  intentional-replacement 16件と colophon 2件のみで、本タスク非起因。tracked 差分は上記2ファイルのみ。
- **未確定**：`fabian-marti` / `gabriel-orozco` は `noindex` 指定があるため sitemap 非掲載で正しいが、
  noindex の理由は未確認（意図的か事故かDaisuke確認待ち）。
- **状態**：push 済み（2026-08-04・`30a0f5fa4`）。
- **wall-time**：（Daisuke 記入）

## 2026-08-06 — aglaia-konrad パイロット（update / 0806バッチ）

- **種別 / 範囲**：update。0806素材20ファイルのうち `aglaia-konrad` のJA/EN 2ファイルだけを使い、JA正本HTML・EN正本JSON・生成EN HTMLを全刷新。残り9名は未着手。
- **wall-time**：下の「0806写真家10名 update バッチ完了」に合算（パイロット単独の計測は取っていない）。
- **bug（4系統）/ engine改良**：①素材の thesis が `div.ph-thesis__body`、注IDが `src-N` のため抽出0になる互換性穴を、タグ寛容化＋抽出時 `src-N→cite-N` 正規化で修正。②現行entry-metaより旧hero/card `metaJa` を優先して Country=`1980s / 1980年代` と誤導出するspec穴を、entry-meta優先へ修正。③素材の節名が `h2.ph-section__name` のためEN sections.titleがNoneになりbuilderがTypeErrorになる穴を、同一タグ閉じの役割抽出へ修正。④素材JSON-LDの `deathDate:null` を公開JAへ足す穴を、非空値だけcarry-forwardするよう修正。
- **手作業点（2系統）**：①JA §REL裸人名「畠山直哉」を候補slugの実在確認後にリンク化1件。②旧EN §RELのConceptual Art 1件削除について、JA素材§REL・EN素材§REL・適用後JA§RELの3範囲で不在を実測し、§14 B承認条件成立後にbuilder `--force`。手作業ボトルネックは素材マークアップ世代差の初回診断。
- **フィデリティ（実測）**：JA本文（importer §body）1,022→3,602字、EN本文（sections body_htmlのタグ除去）4,037→10,646字。unique出典はJA/ENとも4→20。bytesはJA 109,443→64,076、EN 110,464→68,471。sup-ref dangling JA/EN 0。Amazon `/s?k=` はJA/ENとも0→0。
- **構造 / 正本**：JSON-LD Personキー減少JA/ENとも0。EN不可視要素はGA 2 / canonical 1 / hreflang 3 / og:image 1 / JSON-LD 2でbackupと同数。divはJA 92/92・EN 132/132、sectionはJA/ENとも9/9。h3はJA/ENとも10、EN本文CJK 0。EN正本pages 306→306、変更キー `aglaia-konrad.html` のみ、`_meta`不変。
- **§REL相乗り / SHA**：JA §RELリンク4件・EN 3件を全件`ls`し切れ0。リンク化1件＝畠山直哉→`naoya-hatakeyama`、見送り人名0。0806素材20/20のSHA-256は作業前後一致（mismatch 0）。
- **面**：公開コンテンツ3面（JA HTML 1 / EN正本JSON 1 / 生成EN HTML 1）。加えてengine 1、本ログ1のtracked差分。backup JA/EN各1とspec 1は未追跡。禁止面・対象外写真家ページのtracked差分0。
- **commit**：下のバッチ完了行と同一コミットで push（2026-08-06）。

## 2026-08-06 — 0806写真家10名 update バッチ完了

- **種別 / 範囲**：update。`aglaia-konrad` / `iosif-kiraly` / `jean-pierre-khazem` / `joachim-koester` / `justine-kurland` / `juul-hondius` / `kaoru-izima` / `luisa-lambri` / `marine-hugonnier` / `michael-janiszewski` のJA正本HTML、EN正本JSON、生成EN HTMLを0806素材で刷新。
- **bug / engine改良**：パイロットで承認済みの4系統（Person JSON-LD空値スキップ、素材抽出時の`src-N→cite-N`正規化、thesis div＋節見出しタグ一般化、entry-meta Country優先）を本バッチへ適用。追加のengine修正0。
- **手作業点**：§RELの裸人名を`card-data.json`の日本語名からslug解決し、裸運動をJA/EN各movement実在確認後にリンク化。人名6件、運動7件をリンク化。旧EN Related削除は対象ごとに新JA素材§REL・新EN素材§REL・適用後JA§RELの3範囲で不在確認後、承認済み`--force`を使用。JA §REFへ旧JA由来の外部リンク27件を加算復元し、全10名でJA/EN URL集合を一致。Michael Janiszewskiの旧IberLibro出典URLは新素材のCamera Austria公式刊行物URLへ置換済みのため、scoped intentional-replacementsを1件宣言。手作業ボトルネックはlocale別の§REL実在slug解決とRelated削除3点照合。
- **フィデリティ（実測）**：

  | slug | JA本文字数 | EN本文字数 | JA unique出典 | EN unique出典 | JA bytes | EN bytes |
  |---|---:|---:|---:|---:|---:|---:|
  | aglaia-konrad | 1,022→3,602 | 4,037→10,646 | 4→20 | 4→20 | 109,443→64,657 | 110,464→68,471 |
  | iosif-kiraly | 780→3,682 | 3,111→9,874 | 3→20 | 3→20 | 107,982→65,593 | 108,998→67,933 |
  | jean-pierre-khazem | 582→3,961 | 2,902→10,384 | 3→20 | 3→20 | 107,425→66,588 | 108,629→68,903 |
  | joachim-koester | 718→4,013 | 3,179→10,822 | 3→21 | 3→21 | 107,740→65,713 | 108,936→68,585 |
  | justine-kurland | 982→3,864 | 3,196→10,177 | 3→24 | 3→24 | 108,548→67,295 | 108,797→70,330 |
  | juul-hondius | 906→3,805 | 2,652→10,438 | 3→20 | 3→20 | 107,813→65,865 | 107,857→67,982 |
  | kaoru-izima | 929→3,715 | 3,065→10,565 | 3→24 | 3→24 | 107,839→66,942 | 108,407→70,486 |
  | luisa-lambri | 675→3,656 | 3,288→10,214 | 3→21 | 3→21 | 107,194→65,412 | 108,878→68,876 |
  | marine-hugonnier | 591→3,800 | 3,198→10,020 | 3→20 | 3→20 | 107,228→65,666 | 108,968→68,955 |
  | michael-janiszewski | 613→3,860 | 2,539→9,404 | 3→20 | 3→20 | 106,694→66,308 | 108,464→68,202 |
  | **合計** | **7,798→37,958** | **31,167→102,544** | **31→210** | **31→210** | **1,077,906→660,039** | **1,088,398→688,723** |

- **構造 / 正本**：全20ページでJSON-LD Personキー減少0、sup-ref dangling 0、レビューマーカー0、JA §REL二重ダッシュ0、`prep-block` 0、div/section開閉一致。EN不可視要素は全員GA 2 / canonical 1 / hreflang 3 / og:image 1 / JSON-LD 2でbackupと同数。§RELはJA 46リンク / EN 43リンクの計89本を`ls`し切れ0、EN §RELの`/photographers/`直下href 0。§REF URL集合は全10名でJA/EN一致。EN正本pages 306→306、変更キーは対象10名のみ、`_meta`不変。
- **面 / SHA**：公開HTML20、EN正本1、engine1、intentional-replacements 1、本ログ1。禁止面・対象外写真家ページのtracked差分0。0806素材SHA-256は20/20一致（mismatch 0）。
- **検証**：全10slugのEN builder `--dry-run`は全件`Would write 1 page(s)`でSKIPPED 0。`check_en_entry.py`は全10件EXIT 0（既知のwordpress / note.com WARNのみ）。`check_content_loss.py` OK、`preflight.py` EXIT 0。
- **commit**：Daisuke承認のうえ push（2026-08-06）。
- **wall-time**：55分（Daisuke実測。10名バッチ＝**1名あたり5.5分**。既知記録は14名48分＝1名3.4分、11名50分＝1名4.5分、4名27分＝1名6.8分、5名40分＝1名8.0分、7名60分＝1名8.6分。14名（3.4分）より1名あたり遅いのは、①素材のマークアップ世代差でインポータ互換修正4系統が必要になった初回診断、②Related削除SKIPの停止1回と、監督実測による§RELリンク退行3件の是正（`robert-frank`✗→`robertfrank`✓・ステージド写真・フェミニズム写真）、③相乗りタスク〈JA §REL裸項目のリンク化・人名6件＋運動7件〉のぶん。engine修正が入った分を除けば規模按分の傾向自体は継続している）。

## 2026-08-06 — preflight に §REL リンク張り忘れ検査を追加（種別=other / ガード追加）

- **動機**：同日の0806バッチで、ChatGPT素材の §REL に裸テキストで入っていた3件（`ロバート・フランク`＝実slug `robertfrank`・`ステージド写真`・`フェミニズム写真`）が**実在ページなのにリンク化されず通りかけた**。`フェミニズム写真` は旧ENが既にリンク済みで、そのまま通せば既存の有効な内部リンクを失う退行だった。監督の手作業監査でしか見つからなかった。0730追加の `check_internal_dead_links()` は**リンク→非実在ページ**の方向しか見ておらず、**裸テキスト→実在ページ**の方向は誰も見ていなかった。
- **実装**：`scripts/preflight.py` に `check_rel_unlinked_names()` を追加し `main()` の `check_internal_dead_links()` 直後へ配線（+約150行）。`<ul class="…ph-rel-list…">` 内で `href` を持たない `<li>` を拾い、テキストを `―`／`—`／`–` で分割した先頭を項目名として実在ページを引く。解決経路は**人名**＝`card-data.json` の `nameJa` / `nameEn` → `id`（ローマ字化して推測しない。`robert-frank`✗ / `robertfrank`✓）、**運動**＝JA `movements/<日本語ファイル名>.html` / EN `en/movements/<slug>.html` の**実ファイル索引**（ファイル名＋ページ `h1` 表記）。照合キーは中黒・長音・各種ハイフン・空白を落として正規化（素材の `ロザンジェラ・レノ` と card-data の `ロザンジェラ・レノー` を同一視するため）。正規化キーが衝突する人名は曖昧として不採用（現在の304件で衝突0）。
- **段階付け**：**まず全件 WARN**（触ったページ／未変更ページの2区分で別行に出す）。既存ページの積み残しで全員の push が止まる事故を避けるため、誤検知の実数を見てから HARD 化を判断する。
- **誤検知の抑制**：実在判定は必ず実ファイルの存在で行い、名前の類似では一切判定しない。0806バッチの裸テキスト24件／20種（`建築写真` `コンセプチュアル写真` `ロード写真` 等＝実在しないのが正）は**全件非検出**を実測。
- **検証（実測）**：①クリーンツリーで `preflight.py` **EXIT 0**、`check_content_loss.py` OK。②**回帰テスト**＝0806で是正した3件を裸へ戻した再現フィクスチャ（`1715c86f5^` の親は刷新前ページで裸状態を含まないため、現行ページから当該 `<a>` を外して再現。scratchpad のみ・作業ツリーへ書き戻さず）で **JA 3/3・EN 3/3 検出**。現行の是正済みページは0件。③サイト全体（`PUBLIC_HTML_DIRS` 全10ディレクトリ）で **17ページ・22件**を検出（内訳：人名16件・運動6件。JA 21件／EN 1件）＝WARN 2行に収まる規模で、preflight の可読性を壊さない。
- **検出内容（既存の張り忘れ22件・本タスクでは是正しない）**：`goldin`（ラリー・クラーク／ヴォルフガング・ティルマンス／リチャード・ビリンガム／カラー写真／私写真＝5件）、`barbara-probst`（エドワード・マイブリッジ／ジェフ・ウォール）、`an-my-le`（ジェフ・ウォール）、`daisuke-yokota`（スティーヴン・ギル）、`jean-luc-moulene`（トーマス・ルフ）、`jikei-sato`（ミヒャエル・ヴェーゼリー）、`jochen-lempert`（ヴォルフガング・ティルマンス）、`kenta-cobayashi`（ポストインターネット）、`kruger`（シェリー・レヴィーン）、`marine-hugonnier`（コンセプチュアル・アート＝他102ページがリンク済み）、`mayumi-hosokura`（野村佐紀子）、`naoya-hatakeyama`（ニュー・トポグラフィックス）、`simon-norfolk`（ロジャー・フェントン）、`takashi-homma`（森山大道）、`takuma-nakahira`（東松照明）、`torbjrn-rdland`（フィリップ＝ロルカ・ディコルシア）、`en/photographers/shoji-ueda`（Staged photography）。
- **既存22件の扱い（Daisuke指示 2026-08-06）**：掃除だけの単独バッチは組まない。**次回以降の写真家 update バッチで対象slugが来たときに同じバッチの中で一緒に是正する**。発火させるため `docs/importer-scaffold-inject-spec.md` §14 に2点追記：D（パイロット検証項目）へ「§REL のリンク張り忘れ0＋対象slugがWARNに出ていたら同バッチで是正」、A（既知WARN表）の「未登録運動が裸テキスト」行へ「**ページが実在しない場合に限り**期待どおり」の限定を追加（この行の無条件な読みが0806の見落としを許した）。
- **面（tracked 3）**：`scripts/preflight.py`、`docs/importer-scaffold-inject-spec.md`、本ログ1。ページHTML・正本JSON・禁止面の差分0（`git diff --name-only` で実測）。
- **wall-time**：（Daisuke 記入）

---

## 2026-08-06 — JA写真家ページ JSON-LD `nationality` の年代文字列を国名へ是正（135枚・種別=other・軽量行）

- **対象**：JA写真家ページ `photographers/*.html` のうち、JSON-LD `Person.nationality` に国名ではなく
  年代文字列が入っていた **135枚**（`1990s / 1990年代` 47、`1980s / 1980年代` 39、`2000s / 2000年代` 14、
  `1970s / 1970年代` 11、`1940s / 1940年代` 8、ほか16）。EN は `{"@type":"Country","name":...}` 形式で
  元から正常につき該当0件・無変更。
- **原因（既に対処済・再発しない）**：`import_chatgpt_photographer.py` の `derive_spec_from_existing()` が
  hero meta の `Country<strong>…` を国名として読んでいた。現行v5.1テンプレではその位置に年代文字列が
  入るのが仕様で、正しい国名は entry-meta `<dt>Country</dt><dd>` 側。**インポータ本体は `1715c86f5` で
  entry-meta 優先へ修正済み**。今回は過去生成分の出力値だけを是正した。
- **手作業点**：0（スクリプトで一括。国名は entry-meta からタグを除いて機械抽出）。
- **サーフェス変更数**：136ファイル（JA写真家135＋本ログ1）。禁止面・EN・hero表示は無変更。
- **導出規則の事前検証**：置換前に、**既に正しい値を持つ158枚**へ同じ抽出規則を当てて
  **156枚が完全一致**することを確認してから適用した（規則の妥当性を先に実証）。残り2枚は
  今回の対象外（下記）。
- **消失防止の機械的契約**：parse-and-redump を禁止し、1ページ1か所の素の文字列置換に限定。
  各ファイルで `after == before.replace(old, new, 1)` に加え、置換位置前後のバイト一致・
  長さ差の一致・断片の一意性（全135枚で出現1回）・断片が Person ノード上にあること・
  hero `Country<strong>` の不変を assert。1件でも崩れたら書かない設計（refused 0）。
- **diff形状での証明**：変更135ファイル・**追加135行/削除135行＝ちょうど135×2**、
  1ファイルあたり例外なく 1+/1-。`photographers/*.html` 以外の差分0、未追跡0。
  parse-and-redump が混入していれば必ず超過するため、これが最終的な担保。
- **今回触っていない既存の不一致2件（要判断・別件）**：`ana-torfs`（JSON-LD `'BE'` に対し
  entry-meta `ベルギー`＝国コード表記の孤例）、`sibylle-bergemann`（JSON-LD `ドイツ` に対し
  entry-meta `東ドイツ / ドイツ`）。いずれも年代文字列ではなく本タスクの対象外のため無変更。
- **副次的に露出した既存WARN1件（無変更）**：`oliver-musovik` の出典番号が `[1, 2, 4]` と不連続。
  preflight は変更のあったページだけを検査するため、今回ファイルに触れたことで顕在化しただけで、
  `cite-1/2/4` は HEAD 時点から同じ。出典は不可触につき是正せず記録のみ。
- **二重国籍**：`南アフリカ / イギリス` 等の ` / ` 連記はサイト既存の慣習（既に正しい12枚が同形式）
  のため、曖昧扱いにせず entry-meta のまま採用した。一意に決まらず保留したページは0件。
- **検証**：`check_content_loss.py` OK / `preflight.py` EXIT 0（WARN は clean tree のベースラインと
  差分比較し、上記 `oliver-musovik` 1件を除いて完全一致＝新規WARNの持ち込みなし）。
  再走査で年代文字列の残存0件、135枚とも entry-meta の国名と一致、全304ページの
  JSON-LD ブロック304件が JSON として parse 可能。
- **engine改良**：0（インポータ側は `1715c86f5` で修正済み）。フィデリティ列 N/A。
- **wall-time**：（Daisuke記入）

---

## 2026-08-07 — 0807写真家6名 update バッチ完了

- **種別 / 範囲**：update。`florian-maier-aichen` / `jean-luc-mylayne` / `pertti-kekarainen` / `sanna-kannisto` / `zbigniew-libera` / `zwelethu-mthethwa` のJA正本HTML、EN正本JSON、生成EN HTMLを0807素材で刷新。
- **bug / engine改良**：engine変更0。EN builderのCountry表示で `フィンランド` が未翻訳になる辞書穴を実測し、`data/photographers-en-ui-terms.json` のcountriesへ `フィンランド → Finland` を純追加1行。
- **手作業点**：§RELの裸人名を`card-data.json`のnameJa/nameEnからslug解決し、JA/EN実ファイル双方を確認して13件リンク化。素材の `構成写真 / Constructed Photography` は監督実測により正規語 `ステージド写真 / Staged Photography` と同一概念と判断し、見出し語を寄せて新注釈を維持。`構成された風景写真` は撮影・合成・再演・デジタル描画による風景の事実性検査であり、場面・光・人物・道具の事前構成を扱うステージド写真とは別概念のため裸を維持。PerttiのEN Yearsは素材 `1965–2021` を採らず旧 `1965–` を維持。Florianの旧Gagosian PDFは新素材に代替URLがなくpreflightが消失をHARD検出したため、既存ラベル・URLのままEN external linksへcarry-forward。手作業ボトルネックは§REL異表記の概念照合とlocale別リンク正本化。
- **Related削除ガード**：旧ENから削除した項目はFlorian/Mylayne/Perttiの`Large-Format Color`各1、Liberaの`Conceptual Art`1、Mthethwaの`Social Documentary`と`Large-Format Color`各1。各対象について新JA素材§REL・新EN素材§REL・適用後JA§RELの3範囲で不在を確認し、新項目が旧movement leadと同一概念でないことも確認して、§14 B承認条件成立後にbuilder `--force`。
- **フィデリティ（実測）**：

  | slug | JA本文字数 | EN本文字数 | JA unique出典 | EN unique出典 | JA bytes | EN bytes |
  |---|---:|---:|---:|---:|---:|---:|
  | florian-maier-aichen | 869→4,609 | 3,235→11,973 | 4→25 | 4→25 | 109,103→68,320 | 110,013→72,496 |
  | jean-luc-mylayne | 696→4,615 | 3,238→12,041 | 3→23 | 3→23 | 107,507→67,989 | 109,051→71,408 |
  | pertti-kekarainen | 830→4,238 | 2,694→11,639 | 3→25 | 3→25 | 108,336→67,595 | 108,416→71,816 |
  | sanna-kannisto | 890→4,645 | 2,898→12,569 | 3→26 | 3→26 | 108,339→68,243 | 108,324→72,825 |
  | zbigniew-libera | 848→4,584 | 2,792→11,718 | 3→26 | 3→26 | 108,242→68,713 | 108,128→71,422 |
  | zwelethu-mthethwa | 616→5,126 | 2,949→13,325 | 4→29 | 4→29 | 108,281→71,291 | 109,052→74,449 |
  | **合計** | **4,749→27,817** | **17,806→73,265** | **20→154** | **20→154** | **649,808→412,151** | **652,984→434,416** |

- **構造 / 正本**：全12ページでJSON-LD Personキー減少0、sup-ref dangling 0、レビューマーカー0、二重ダッシュ0、`prep-block` 0、div/section開閉一致。EN不可視要素は全員GA 2 / canonical 1 / hreflang 3 / og:image 1 / JSON-LD 2でbackupと同数。EN正本pages 306→306、変更キーは対象6slugのみ、各entryキー数不変、`_meta`不変。Amazon `/s?k=` は全12ページ0→0。
- **§REL / SHA**：JA 17リンク / EN 17リンクの計34本をhrefごとに`ls`し切れ0。JAの裸項目13件は、対応するcard-data人物またはmovement実ファイルが無いため維持。preflightの変更ページ§RELリンク張り忘れは対象6slug 0件。0807素材12/12のSHA-256は作業前後一致（mismatch 0）。
- **検証**：全6slugのEN builder `--dry-run`は全件`Would write 1 page(s)`でSKIPPED 0・WARN 0。`check_en_entry.py`は全6件OK。`check_content_loss.py` OK、`preflight.py` EXIT 0。新規WARNは全12ページの`data-nosnippet`各1減のみ（prep-block置換による承認済み減少）。
- **面**：公開HTML12、EN正本1、EN UI翻訳辞書1、本ログ1。engine・禁止面・対象外写真家ページのtracked差分0。backup JA/EN各6とspec 6は未追跡。
- **commit**：Daisuke承認のうえ push（2026-08-07）。
- **wall-time**：37分（Daisuke実測。**下の相乗りタスク〈§REL張り忘れ22件の全消化〉を含むセッション全体の値**。6名バッチ＝**1名あたり6.2分**。既知記録は14名48分＝3.4分、10名55分＝5.5分、11名50分＝4.5分、4名27分＝6.8分、5名40分＝8.0分、7名60分＝8.6分。10名（5.5分）と同水準で、規模按分の傾向は継続。0806で入った engine 互換修正4系統が0807素材でそのまま効き **engine修正0・素材由来の停止0** で通ったぶん、6名という小規模にしては速い。停止は監督判断1回のみ〈`構成写真`→`ステージド写真` の異表記照合〉で、0806の「Related削除SKIPで停止」は §14 B の常設承認条件が効いて0回だった）。

---

## 2026-08-07 — §REL リンク張り忘れ22件を是正（種別=other・軽量行）

- **位置づけ**：2026-08-06「preflight に §REL リンク張り忘れ検査を追加」の項で積み残しにした既存22件のクローズ。Daisuke指示「掃除だけの単独バッチは組まない／写真家 update バッチの中で一緒に是正する」に従い、**0807バッチ6名と同一コミットの相乗りとして**実施した（対象slugが来たものだけでなく全22件をまとめて消化）。以後この積み残しは残数0。
- **対象 / 実装**：`preflight.py` が検出していた17ページ・22件（JA写真家16ページ・21件＋HAND_MAINTAINED_ENの`en/photographers/shoji-ueda.html` 1件）を、注釈・語順・区切り文字を変えず既存テキストへ`<a href>`を巻く1行置換だけでリンク化。EN builder・EN正本JSONは無変更。
- **手作業点**：指定22リンク先を重複込みで1件ずつ`ls`して実在確認後に置換。Shojiの元ファイルがEOF改行なしだったため、apply時に付いた末尾改行だけを除去して差分を§REL 1行へ限定。手作業ボトルネックは1行に§REL全項目を持つHAND_MAINTAINED_ENの差分形状維持。
- **実測**：対象差分は17ファイル、追加22行・削除22行。href 22本を再度個別`ls`しリンク切れ0。全17ページでdiv/section開閉数はHEAD比不変。`check_rel_unlinked_names()`は17ページ・22件→0ページ・0件となり、preflightの「既存ページ」「今回変更したページ」§RELリンク張り忘れWARNはいずれも0。
- **検証**：`check_content_loss.py` OK、`preflight.py` EXIT 0、`git diff --check` OK。禁止面・対象外ファイル・engine・`data/photographers-en-content.json`の追加差分0。フィデリティ列N/A。
- **touched files**：公開HTML17＋本ログ1。0807バッチと同一コミットで push（2026-08-07）。
- **wall-time**：上の0807バッチ項の37分に含む（相乗りのため単独計測なし）。

---

## 2026-08-11 — 0810写真家12名 update バッチ完了

- **種別 / 範囲**：update。`ann-sofi-siden` / `clunie-reid` / `diana-scheunemann` / `gabor-osz` / `guadalupe-ruiz` / `heidi-specker` / `john-riddy` / `michael-wesely` / `peter-piller` / `rosangela-renno` / `shirana-shahbazi` / `xavier-ribas` のJA正本HTML、EN正本JSON、生成EN HTMLを0810素材で刷新。
- **bug / engine改良**：engine変更0。`scripts/`差分0。UI辞書はadd-onlyでcountries `イラン → Iran` 1件、works labels `公式サイト — Projects → Official Website — Projects` と `Magasin III - Who Told the Chambermaid?（映像作品） → Magasin III - Who Told the Chambermaid?` の2件を純追加（既存キー変更0・削除0）。
- **手作業点**：`card-data.json`のnameJa/nameEnからslugを引き、§RELを8件リンク化（Ann=Sophie Calle、Gábor=Tacita Dean、Guadalupe=Shirana Shahbazi / Rosângela Rennó、Heidi=Bernd and Hilla Becher / Thomas Ruff / Aglaia Konrad、Rosângela=Sherrie Levine）。注釈・語順・区切りは不変。日英素材で異なるworks URLはbuilder採用URLへ同期。素材のreview class属性はread-only原本を変えず一時コピーで除去。PeterのEN cite-5はJA素材と同じKraft記述へsup-refを補いdangling 0。手作業ボトルネックは§RELのcard-data解決、運動概念の同一性確認、carry-forwardのURL集合照合。
- **carry-forward**：全12名でhero眉 / Years / Country / Movement / Periodを既存維持。EN external linksの旧URL集合を全件維持し、旧PDF 4本（Gábor / Heidi / John / Peter）も保持。EN photobooksは全12名で既存値を維持。新素材に§REFがないJA 6名（Clunie / Diana / John / Michael / Shirana / Xavier）は旧§REFを維持し、Annは旧3本（Moderna Museet / Benveniste / Bilbao Museoa）と新Ekebergparkenを併存。Amazonは既存リンク維持、ASIN解決なし。
- **Related削除ガード**：承認済み`--force`は8slug。Ann=`Documentary`、Diana=`I-Photography (Shi-shashin)`、Gábor=`Conceptual Art`、Guadalupe=`Conceptual Art`、Heidi=`Conceptual Art`、John=`Large-Format Color`、Peter=`Conceptual Art`、Rosângela=`Conceptual Art`。各項目は新JA素材§REL / 新EN素材§REL / 適用後JA§RELで完全一致0 / 0 / 0を実測し、旧項目に新素材の対応物なし。部分文字列一致は数えず、別概念へ寄せていない。最終builder dry-runは全12件`Would write 1 page(s)`、SKIPPED 0。
- **フィデリティ（実測）**：

  | slug | JA本文字数 | EN本文字数 | JA unique出典 | EN unique出典 | JA bytes | EN bytes |
  |---|---:|---:|---:|---:|---:|---:|
  | ann-sofi-siden | 996→4,511 | 3,270→11,107 | 3→24 | 3→24 | 108,756→66,129 | 108,845→68,564 |
  | clunie-reid | 1,013→4,331 | 3,467→10,259 | 3→24 | 3→24 | 108,688→66,618 | 109,053→68,862 |
  | diana-scheunemann | 694→4,278 | 2,933→10,440 | 2→23 | 2→23 | 107,299→65,988 | 107,647→68,940 |
  | gabor-osz | 970→4,160 | 2,997→10,088 | 3→24 | 3→24 | 108,356→64,704 | 108,553→67,358 |
  | guadalupe-ruiz | 862→3,942 | 3,140→10,264 | 3→23 | 3→23 | 108,190→63,488 | 108,887→67,638 |
  | heidi-specker | 849→4,257 | 3,440→11,077 | 3→26 | 3→26 | 107,798→65,569 | 109,171→69,627 |
  | john-riddy | 1,068→4,132 | 3,965→9,939 | 6→26 | 6→26 | 109,386→66,592 | 110,625→69,348 |
  | michael-wesely | 908→4,029 | 3,382→10,020 | 3→24 | 3→24 | 108,242→64,725 | 109,177→68,084 |
  | peter-piller | 1,002→4,724 | 3,177→12,153 | 3→25 | 3→25 | 108,083→66,908 | 108,433→69,776 |
  | rosangela-renno | 889→4,686 | 3,298→11,764 | 4→27 | 4→27 | 108,419→67,564 | 109,496→70,115 |
  | shirana-shahbazi | 865→3,974 | 3,238→10,197 | 3→28 | 3→28 | 108,452→66,601 | 108,884→70,200 |
  | xavier-ribas | 678→4,486 | 3,057→11,251 | 3→25 | 3→25 | 107,866→67,340 | 108,325→70,591 |
  | **合計** | **10,794→51,510** | **39,364→128,559** | **39→299** | **39→299** | **1,299,535→792,226** | **1,307,096→829,103** |

- **構造 / 正本**：全24ページでJSON-LD Personキー減少0、div/section開閉一致、§RELリンク切れ0・張り忘れ0、レビューマーカー0、本文二重ダッシュ0。EN不可視要素は全12名でGA 2→2 / canonical 1→1 / hreflang 3→3 / og:image 1→1 / JSON-LD 2→2。`prep-block`は標準CSS存在を確認し、MichaelはJA/ENのworks各1、PeterはEN §REL 1（リンク可能項目0）のみ。EN正本pages 306→306、変更キーは対象12slugのみ、各entryキー28→28、`_meta`不変。
- **§REL / SHA**：JA 25リンク / EN 25リンクの計50本をhrefごとに実在確認し切れ0。裸維持10項目は Harun Farocki / Feminist Documentary / Vera Lutter / Media archaeology / Latin American Photobook Culture / Hans-Peter Feldmann / Richard Prince / Archive Art / Alfredo Jaar / Counter-Archive。人名はcard-data登録とJA/ENファイル、運動はlocale別movement実ファイルがいずれも無いことを実測。0810素材24/24のSHA-256は作業前後一致（mismatch 0）。
- **検証**：全12slugの`check_en_entry.py` OK、`check_content_loss.py` OK、`preflight.py` EXIT 0、`git diff --check` OK。preflightのバッチ由来新規WARNは承認済み`data-nosnippet`減少21件（JA 11 / EN 10）のみで、それ以外0。禁止面・対象外写真家・engine差分0。
- **面**：公開HTML24、EN正本1、EN UI翻訳辞書1、本ログ1のtracked 27ファイル。backup JA/EN各12とspec 12を含む未追跡ファイルは未stage。commit / pushなし。
- **commit**：Daisuke承認のうえ push（2026-08-11）。
- **wall-time**：44分（Daisuke実測。12名バッチ＝**1名あたり3.7分**。既知記録は14名48分＝3.4分、11名50分＝4.5分、10名55分＝5.5分、6名37分＝6.2分、4名27分＝6.8分、5名40分＝8.0分、7名60分＝8.6分で、**14名（3.4分）に次ぐ2番目の効率**。「同質素材なら大きめバッチほど1名あたりが速い」傾向をさらに裏づけた。engine修正0・素材由来の停止0。停止は監督判断2回のみ：①`Documentary` 削除の可否（`ドキュメンタリー` と `フェミニズム写真` が別ページで並存する実測から、新素材の `フェミニスト・ドキュメンタリー` を別概念と判定して §14 B 承認）、②**Codex が `build_photographers_en.py` の engine 改造を提案してきたのを却下**（peter-piller の EN §REL がリンク0で `prep-block` になる件。既存 EN 写真家 **172ページが既に `prep-block` を含む**＝標準挙動であり、`preflight.py` に `prep-block` 検査は無く `check_orphan_class_tokens()` も `.prep-block` の CSS が実在するため発火しないことを実測して否定した）。②は §14 D の「`prep-block` 残存0」を絶対条件と誤読したことが原因で、括弧書きの「残る場合は対応CSSの存在を確認」が本体である旨を次回のために明記しておく）。

## 2026-08-12 — 0812写真家8名 update バッチ完了

- **種別 / 範囲**：update。`adam-broomberg-oliver-chanarin` / `anuschka-blommers-niels-schumm` / `frank-van-der-salm` / `ricarda-roggan` / `roy-arden` / `sabine-bitter-helmut-weber` / `sergey-bratkov` / `sonja-braas` のJA正本HTML、EN正本JSON、生成EN HTMLを0812素材で刷新。
- **bug / engine改良**：bug 0、engine変更0、`scripts/` tracked差分0、UI辞書追加0。素材のreview classは原本を変えずimporterで除去。
- **手作業点**：`card-data.json` の `nameJa` / `nameEn` からslugを引き、§RELを13件手是正（Adam=The Atlas Group / Walid Raad、Anuschka=Roe Ethridge / Torbjørn Rødland / Nan Goldin、Ricarda=Thomas Demand、Roy=Eugène Atget / Walker Evans / Sherrie Levine、Sabine=Bernd and Hilla Becher / Multiplicity、Sergey=Boris Mikhailov、Sonja=Thomas Demand / James Casebere）。特に `torbjrn-rdland` / `the-atlas-group-walid-raad` / `evans` / `becher` はローマ字推測を使わずcard-dataのidを採用。Ricardaの旧SMB PDFを正本へcarry-forward。duo 3件のEN `years` は素材値を採らず既存値（Adam=`null`、Anuschka=`1969–`、Sabine=`null`）を維持。手作業ボトルネックは複数人物を1項目に含む§RELのリンク単位分割、nameEn表記のMultiplicity検出、旧PDFを含むURL集合照合。
- **carry-forward**：全8名でhero眉 / Years / Country / Movement / Periodを既存維持。EN external linksの旧URL集合22/22本を保持し、旧HTMLの出典にのみあったRicardaのSMB PDF 1本も保持。EN `photobooks_html` は全8名でbyte一致。全素材に§REFがあり、JA §REFは22→40リンク（旧のみcarry-forward対象0）。Amazonリンク・検索URLはJA/EN合計0→0、バッチで新たに増えたAmazon検索URLは**0本**、ASIN解決なし。
- **Related削除ガード**：承認済み`--force`は7slug・10項目。Adam=`Documentary` / `Conceptual Art`、Anuschka=`Staged Photography`、Frank=`Documentary`、Roy=`Conceptual Art` / `Documentary`、Sabine=`Documentary`、Sergey=`Social Documentary`、Sonja=`Large-Format Color` / `Documentary`。各項目は新JA素材§REL / 新EN素材§REL / 適用後JA§RELで完全一致0 / 0 / 0を個別実測し、旧項目に新素材の対応物なし。Adamの`Critical Documentary in the 1970s`は`Documentary`の部分一致として数えず、別項目へ寄せていない。Ricardaは通常buildでSKIPなし。最終builder dry-runは全8件`Would write 1 page(s)`、SKIPPED 0。
- **フィデリティ（実測）**：

  | slug | JA本文字数 | EN本文字数 | JA unique出典 | EN unique出典 | JA bytes | EN bytes |
  |---|---:|---:|---:|---:|---:|---:|
  | adam-broomberg-oliver-chanarin | 1,074→4,259 | 3,060→11,104 | 3→23 | 3→23 | 111,544→67,585 | 111,322→71,356 |
  | anuschka-blommers-niels-schumm | 872→4,226 | 3,141→10,984 | 3→21 | 3→21 | 110,120→66,493 | 110,791→70,000 |
  | frank-van-der-salm | 901→5,416 | 3,230→13,780 | 3→26 | 3→26 | 108,627→74,901 | 108,824→77,915 |
  | ricarda-roggan | 866→5,854 | 3,237→14,496 | 3→25 | 3→25 | 108,026→73,671 | 108,580→77,778 |
  | roy-arden | 815→4,784 | 3,282→11,360 | 3→26 | 3→26 | 109,466→68,690 | 110,181→71,977 |
  | sabine-bitter-helmut-weber | 656→4,428 | 3,232→11,313 | 3→23 | 3→23 | 109,558→68,260 | 110,703→71,424 |
  | sergey-bratkov | 779→4,605 | 3,240→11,104 | 2→21 | 2→21 | 107,890→66,849 | 108,359→68,816 |
  | sonja-braas | 745→4,041 | 3,029→9,983 | 3→26 | 3→26 | 107,541→66,050 | 108,321→69,257 |
  | **合計** | **6,708→37,613** | **25,451→94,124** | **23→191** | **23→191** | **872,772→552,499** | **877,081→578,523** |

- **構造 / 正本**：全16ページでJSON-LD Personキー集合の減少0、div/section開閉一致、レビューマーカー0、本文二重ダッシュ0、`prep-block` 0。EN不可視要素は全8名でGA 2→2 / canonical 1→1 / hreflang 3→3 / og:image 1→1 / JSON-LD 2→2。EN正本pages 306→306、変更キーは対象8slugのみ、各entryキー28→28、`_meta`不変。duo 2件のbuilder `years` 空欄WARNは既存値維持による承認済み出力。
- **§REL / SHA**：JA 24リンク / EN 24リンクの計48本をhrefごとにrepo root起点で実在確認し切れ0・張り忘れ0。裸維持は Adam=`Allan Sekula` / `Martha Rosler` / `Critical Documentary in the 1970s`、Anuschka=`Inez van Lamsweerde` / `Vinoodh Matadin` / `Guy Bourdin` / `Helmut Newton` / `Juergen Teller`、Frank=`Hans Aarsman` / `Edwin Zwakman`、Ricarda=`Timm Rautert`、Roy=`Stan Douglas` / `Rodney Graham` / `Richard Prince`、Sabine=`Allan Sekula` / `Martha Rosler`、Sergey=`Sergey Solonsky` / `Vita Mikhailova` / `Vremya Group` / `Gosprom Group`、Sonja=`Robert Smithson`。人名はcard-dataのnameJa/nameEnとJA/ENページh1、運動・グループはlocale別movement実ファイルがいずれも無いことを実測。0812素材16/16のSHA-256は作業前後一致（mismatch 0）。
- **検証**：`check_en_entry.py`は7slug OK、Adamのみ素材由来のPhotoparley（WordPress）非推奨ドメインWARN 1件。`check_content_loss.py` OK、`preflight.py` EXIT 0、`git diff --check` OK。preflightのバッチ由来新規WARNは承認済み`data-nosnippet`減少6件（Frank / Ricarda / SonjaのJA/EN各1）のみ。既存stale intentional-replacement宣言と既知`/colophon` WARNは対象外。禁止面・対象外写真家・engine差分0。
- **面**：公開HTML16、EN正本1、本ログ1のtracked 18ファイル。backup JA/EN各8とspec 8の未追跡24ファイルは未stage。commit / pushなし。
- **commit**：Daisuke承認のうえ push（2026-08-12）。
- **wall-time**：29分（Daisuke実測。8名バッチ＝**1名あたり3.6分**。既知記録は14名48分＝3.4分、12名44分＝3.7分、11名50分＝4.5分、10名55分＝5.5分、6名37分＝6.2分、4名27分＝6.8分、5名40分＝8.0分、7名60分＝8.6分で、**14名（3.4分）に次ぐ2番目の効率**。8名という中規模でありながら12名（3.7分）を上回っており、「同質素材なら大きめバッチほど1名あたりが速い」という規模按分の傾向だけでは説明がつかない。効いたのは §14 のキックオフ定型を初回プロンプトに全部載せたこと（既知WARN一覧・§14 B の常設承認条件・engine改造は実装せず提案のみ・§REL slug は card-data 経由）で、**engine修正0・素材由来の停止0・監督判断による停止0**。0810 で残した「`prep-block` 残存0は絶対条件ではない」の追記が効き、同種の提案は今回上がってこなかった。素材側も §13 のチェックリストを満たしており（全16ファイルに §REF あり・section 名は素のテキスト・review マーカーは既知2語形のみ）、UI辞書追加0で通った）。

## 2026-08-14 — 0813写真家15名 update バッチ完了

- **種別 / 範囲**：update。`aneta-grzeszykowska` / `anthony-goicolea` / `charles-freger` / `charlotte-dumas` / `claude-closky` / `collectif-fact` / `g-r-a-m` / `gerard-byrne` / `j-h-engstrom` / `jose-antonio-hernandez-diez` / `lukas-einsele` / `ruud-van-empel` / `stefan-burger` / `stephen-gill` / `sze-tsung-leong` のJA正本HTML、EN正本JSON、生成EN HTMLを0813素材で刷新。
- **bug / engine改良**：素材30ファイルに想定外レビューclass `rev` 1,108 token / `revision` 772 token。要素をunwrapせず、作業コピーのclass属性から完全一致tokenだけを除去して本文要素を保持。素材原本・engine変更0、`scripts/` tracked差分0、UI辞書追加0。
- **手作業点**：3種。① `p.revision` / `li.revision` をJA 115/115件テキスト・href単位で照合、② §RELを8リンク手是正（Anthony=`ステージド写真`、Charles=`タイポロジー写真` / `ステージド写真`、Charlotte=`Jean-Luc Mylayne` / `Sanna Kannisto`、Claude=`Barbara Kruger`、Gerard=`Tacita Dean`、Stefan=`Peter Piller`）、③ Related削除12項目を§RELブロック限定・完全一致で判定。人名slugはすべて`card-data.json`の`nameJa` / `nameEn`を使用。手作業ボトルネックは異表記movementの既存多数派ラベル照合と未知review classの非破壊除去。
- **carry-forward**：全15名でhero眉 / Years / Country / Movement / Periodを既存維持。EN external linksは旧39/39本を保持し、新§REFと統合して88本。`photobooks_html`は全15名でbyte一致（3,433→3,433 bytes）。Amazonリンク・検索URLはJA/EN合計0→0、バッチで新たに増えた検索URLは**0本**、ASIN解決なし。
- **Related削除ガード**：承認済み`--force`は11slug・12項目。Stephen=`Bernd & Hilla Becher` / `Documentary`、Aneta=`Staged Photography`、Charlotte=`Documentary`、Claude / Gerard / Stefan=`Conceptual Art`、J.H. Engström / Lukas=`Documentary`、José / Ruud=`Staged Photography`、Sze=`Large-Format Color`。各項目は新JA素材§REL / 新EN素材§REL / 適用後JA§RELで完全一致0 / 0 / 0、旧項目に新素材の対応物なし。`Post-documentary`等の部分一致は同一項目に数えず、Anthony=`Staged Photography`とCharles=`Typological Photography`は条件不成立のためforceせず実在movementへ復元。最終builder dry-runは全15件`Would write 1 page(s)`、SKIPPED 0。
- **フィデリティ（実測）**：

  | slug | JA本文字数 | EN本文字数 | JA unique出典 | EN unique出典 | JA bytes | EN bytes |
  |---|---:|---:|---:|---:|---:|---:|
  | aneta-grzeszykowska | 787→4,458 | 2,961→10,605 | 3→23 | 3→23 | 109,647→66,996 | 110,341→69,790 |
  | anthony-goicolea | 1,031→4,777 | 3,775→11,071 | 4→22 | 4→22 | 111,109→68,274 | 111,975→69,688 |
  | charles-freger | 771→4,656 | 2,886→11,260 | 3→23 | 3→23 | 109,262→68,079 | 110,104→70,132 |
  | charlotte-dumas | 828→3,823 | 3,019→9,537 | 3→23 | 3→23 | 108,920→65,850 | 109,852→69,043 |
  | claude-closky | 893→3,580 | 3,304→8,602 | 3→22 | 3→22 | 108,135→63,027 | 108,815→66,709 |
  | collectif-fact | 4→4,110 | 12→9,195 | 0→21 | 0→21 | 101,675→63,327 | 100,356→66,116 |
  | g-r-a-m | 4→5,722 | 12→11,972 | 0→25 | 0→25 | 101,590→70,113 | 100,145→70,385 |
  | gerard-byrne | 699→3,825 | 3,037→9,135 | 3→22 | 3→22 | 109,258→63,511 | 110,142→67,282 |
  | j-h-engstrom | 832→5,009 | 3,069→11,519 | 3→25 | 3→25 | 109,736→69,195 | 110,568→70,762 |
  | jose-antonio-hernandez-diez | 723→4,748 | 2,606→10,844 | 2→21 | 2→21 | 108,677→67,204 | 108,355→69,712 |
  | lukas-einsele | 736→3,715 | 3,113→9,186 | 3→22 | 3→22 | 108,773→64,067 | 109,466→67,860 |
  | ruud-van-empel | 724→4,537 | 3,053→10,522 | 3→21 | 3→21 | 108,847→66,474 | 109,742→68,003 |
  | stefan-burger | 752→3,544 | 2,956→8,340 | 3→22 | 3→22 | 107,725→62,533 | 108,367→66,265 |
  | stephen-gill | 864→4,199 | 3,054→9,562 | 3→22 | 3→22 | 108,627→65,243 | 109,063→67,261 |
  | sze-tsung-leong | 751→4,555 | 2,918→11,409 | 3→26 | 3→26 | 107,510→66,447 | 108,414→70,585 |
  | **合計** | **10,399→65,258** | **39,775→152,759** | **39→340** | **39→340** | **1,619,491→990,340** | **1,625,705→1,029,593** |

- **構造 / 正本**：全30ページでJSON-LD Personキー集合の減少0、div/section開閉一致、review token残存0、本文二重ダッシュ0、`prep-block` 0。必須構造classはJA/EN全15名で欠落0（`essay` 4以上 / `ph-section__body` 8 / `ph-sources` 1 / `ph-entry-meta` 1 / `ph-keywords` 1 / `ph-hero__info` 1）。EN不可視要素は全15名でGA 2→2 / canonical 1→1 / hreflang 3→3 / og:image 1→1 / JSON-LD 2→2。EN正本pages 306→306、変更キーは対象15slugのみ、`_meta`不変。entryは13件28→28、Collectif fact / G.R.A.M.のみ`related_annotations`追加で27→28（削除キー0）。
- **段落 / §REL / SHA**：revision付きJA要素はAneta 21/21、Anthony 11/11、Charles 11/11、G.R.A.M. 9/9、J.H. Engström 11/11、José 18/18、Ruud 8/8、Stephen 7/7、Sze 19/19、他6名0/0で取りこぼし0。§RELはJA 34リンク / EN 34リンクの計68本をhrefごとにrepo root起点で実在確認し切れ0・張り忘れ0。裸テキスト25項目はcard-dataのnameJa/nameEnとJA/EN movement実ファイルを照合し、解決可能項目0。0813素材30/30のSHA-256は作業前後一致（mismatch 0）。
- **検証**：`check_en_entry.py`全15件OK、`check_content_loss.py` OK、`preflight.py` EXIT 0、全15slugのbuilder dry-runはSKIPPED 0、`git diff --check` OK。preflightのバッチ由来WARNは承認済み`data-nosnippet`減少12ページ（Claude / Collectif / G.R.A.M. / Stefan / Stephen / SzeのJA/EN）のみ。既存stale intentional-replacement宣言と既知`/colophon` WARNは対象外。禁止面・対象外写真家・engine差分0。
- **面**：公開HTML30、EN正本1、本ログ1のtracked 32ファイル。backup JA/EN各15とspec 15の未追跡45ファイルは未stage。commit / pushなし。
- **監督側の独立実測（Codex報告の裏取り）**：報告を鵜呑みにせず監督（Opus）側で再測し全項目一致を確認した。tracked差分32件＝期待集合と完全一致・禁止面0・対象外写真家0、素材SHA-256 30/30不変、`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、内部ページリンク98本の実在確認で切れ0、`rev`/`revision`/`revN`/`revision-*` のclassトークン残存0、EN正本 pages 306→306・変更キーは対象15slugのみ・フィールド欠落0・`_meta`不変（`collectif-fact` / `g-r-a-m` の2件のみ `related_annotations` 追加で27→28）、出典id 680件でdangling参照0・未参照出典0。**`git diff origin/main` の78,007行削除は本文消失ではない**ことを内訳実測で確定：削除行はタグ/短片62,523・CSS 14,550・空行303・prep-block/準備中22・素テキストを含む行262で、素テキスト69,233字は旧JA本文10,359字＋旧EN本文39,775字＋meta/nosnippet相当＝**差し替え対象の旧本文そのもの**。`<div class="essay">` の素テキスト量を監督側の独立パーサで再測すると **JA 10,359→64,044字（6.2倍）/ EN 39,775→152,759字（3.8倍）で減少slugは0**（例：charles-fregerの旧768字はessay#1 116＋#2 492＋#3 160の内訳一致を実測）。旧ページが約108KBで本文700字前後だったのは定型スキャフォールドが大半を占めていたためで、bytes減（1,619,491→990,340）はその置換による正当な減少。
- **commit**：なし（Daisuke承認待ち）。
- **wall-time**：36分（Daisuke実測。15名バッチ＝**1名あたり2.4分で既知最速**。既知記録は14名48分＝3.4分、8名29分＝3.6分、12名44分＝3.7分、11名50分＝4.5分、10名55分＝5.5分、6名37分＝6.2分、4名27分＝6.8分、5名40分＝8.0分、7名60分＝8.6分で、これまで最速だった14名（3.4分）を1名あたり1.0分更新した。「同質素材なら大きめバッチほど1名あたりが速い」という規模按分の傾向と整合し、15名は実測中の最大規模。効いたのは0812に続き §14 のキックオフ定型を初回プロンプトに全部載せたことで、**engine修正0・素材由来の停止0**。停止は監督判断1回のみ〈Anthony `演出写真` / Charles `類型写真` の異表記照合〉で、Codexが §14 B 条件1の不成立を自力で検出して正しく停止した（`--force` で押し通さなかった）ぶん手戻り0。0807の「構成写真→ステージド写真」と同型のため、判断は既存リンクラベルの出現数実測（ステージド写真90件 vs 演出写真4件 / タイポロジー写真24件 vs 類型学1件）で即決でき、往復1回で済んだ）。
- **素材側の積み残し（次回ChatGPTプロンプトへ）**：`docs/importer-scaffold-inject-spec.md` §13 が警戒していた「想定外の第3の語形」が実際に到来。ただし既知の `rev19`（数字形）/ `revision-fifth`（語形）とは**性質が異なる**ため同じ unwrap では処理できない点を記録する。①`rev` は**ラッパーではなく構造要素への追加クラス**（`<div class="essay rev">` / `<div class="ph-section__body rev">` / `<div class="ph-sources rev">` / `<dl class="ph-entry-meta rev">`）で、unwrap すると節・出典ブロックごと壊れる。正しい扱いは class リストから `rev` トークンのみを落として要素を残す。②`<p class="revision">` / `<li class="revision">` は**本文段落そのもの**（sze-tsung-leong は本文全段落がこの形）で、unwrap も要素削除も不可。素材30ファイル全体で `rev` 1,108箇所 / `revision` 772箇所、全ファイルに存在（最少 stephen-gill 32 / 最多 sze-tsung-leong 106）。今回は engine を変えず正本側で除去し、revision付きJA要素115/115保持を実測して通した。**源流カットは素材出力時にハイライト抜きで出させること**（§13 の既存項目のまま）。

## 2026-08-20 — 0820写真家7名 update バッチ完了

- **種別 / 範囲**：update。`arno-nollen` / `multiplicity` / `nate-lowman` / `ohio` / `oliver-musovik` / `paul-albert-leitner` / `wangechi-mutu` のJA正本HTML、EN正本JSON、生成EN HTMLを0820素材（14ファイル）で刷新。`multiplicity`（イタリアのコレクティブ）/ `ohio`（ドイツのユニット）/ `wangechi-mutu` は本文ほぼ空のスタブ（JA 4字 / EN 12字）で、0813の `collectif-fact` / `g-r-a-m` と同型。
- **bug / engine改良**：engine変更0。① 素材に0813と同性質の `rev` クラス 1,582トークン（構造要素への追加クラス。`paul-albert-leitner` のJA/ENのみ0）。unwrapせず作業コピーのclass属性から `rev` トークンだけを除去して要素を保持。② **新規事象＝`prep-block` の orphan class FAIL**。EN §RELのリンク可能項目が0の3slug（`multiplicity` / `ohio` / `wangechi-mutu`）で builder が標準の `<div class="prep-block" data-nosnippet>In preparation</div>` を生成する一方、新スキャフォールドのJA側は `prep-block` を使わないため `.prep-block{...}` の定義が落ち、`preflight.py` の `check_orphan_class_tokens()` がHARD FAILした。**サイト標準を実測して解消**：`en/photographers/` で `class="prep-block"` を持つ非backupページ24件のうち21件は同一ページ内にCSSも定義しており、「markupを持つページはCSSも持つ」が標準。JA正本inline `<style>` の `@media(max-width:640px){.ph-sources{...}}` 直後・`/* SIDEBAR SEARCH */` 直前に既存とbyte一致の201 bytesブロックを保持し、EN再生成でENへ伝播させた。`ALLOW_ORPHAN_CLASS` は不使用（全ページ横断でガードが緩むため）。`styles/` 共通CSSへの追加も禁止面につき不採用。JAはdef=1 / use=0、ENはdef=1 / use=1。
- **手作業点**：§RELを5リンク手是正（Arno=`Rineke Dijkstra`、Nate=`Roe Ethridge` / `ピクチャーズ世代`、Oliver=`J. H. Engström`、Paul=`ニューカラー`）。人名slugはすべて `card-data.json` の `nameJa` / `nameEn` から解決。JA裸項目32件はcard-dataとlocale別movement実ファイルを照合し、リンク可能項目0を実測。
- **carry-forward / Years確定**：hero眉 / Country / Movement / Periodは全7名で既存維持。YearsはDaisuke指示により今回のみ§14 Cを上書きし、空欄だった4名を一次情報で確定済みの値へ更新（`arno-nollen`=`1964–2022`、`nate-lowman`=`1979–`、`oliver-musovik`=`1971–`、`paul-albert-leitner`=`1957–`）。JA dl / JAサイドバー / EN dl / ENサイドバーの16箇所を同期し、JSON-LDもArno=`birthDate 1964` / `deathDate 2022`、他3名=`birthDate`のみで整合。`multiplicity`=`1990s–` / `ohio`=`1995–` / `wangechi-mutu`=`1972–`は据え置き。Amazonリンク・検索URLはJA/EN合計0→0、新たに増えた検索URLは**0本**、ASIN解決なし。
- **Related削除ガード**：承認済み`--force`は2slug・2項目（`arno-nollen`=`Conceptual Art`、`oliver-musovik`=`Documentary`）。各項目は新JA素材§REL / 新EN素材§REL / 適用後JA§RELで完全一致0 / 0 / 0、旧項目に新素材の対応物なし。`nate-lowman` の `Pictures Generation` は条件不成立のためforceせず実在movementへ復元。最終builder dry-runは全7件`Would write 1 page(s)`、SKIPPED 0。
- **フィデリティ（実測・監督側で再測し一致）**：

  | slug | JA本文字数 | EN本文字数 | JA unique出典 | EN unique出典 | JA bytes | EN bytes |
  |---|---:|---:|---:|---:|---:|---:|
  | arno-nollen | 823→4,687 | 3,063→10,966 | 2→26 | 2→26 | 108,369→67,485 | 108,102→69,431 |
  | multiplicity | 4→5,133 | 12→11,467 | 0→28 | 0→28 | 101,890→68,488 | 100,260→69,480 |
  | nate-lowman | 670→4,418 | 2,580→10,424 | 2→27 | 2→27 | 108,009→67,539 | 107,677→68,801 |
  | ohio | 4→4,587 | 12→10,798 | 0→26 | 0→26 | 101,668→66,939 | 100,034→68,817 |
  | oliver-musovik | 749→4,710 | 3,496→11,446 | 3→28 | 3→28 | 109,568→68,590 | 110,426→70,584 |
  | paul-albert-leitner | 783→9,785 | 3,377→24,640 | 2→33 | 2→33 | 108,789→91,032 | 109,313→94,791 |
  | wangechi-mutu | 4→5,178 | 12→11,745 | 0→30 | 0→30 | 101,954→70,772 | 100,415→71,624 |
  | **合計** | **3,037→38,498** | **12,552→91,486** | **9→198** | **9→198** | **740,247→500,845** | **736,227→513,528** |

- **構造 / 正本**：全14ページでJSON-LD Personキー集合の減少0（JA `arno-nollen` 9→10・`multiplicity` 0→7の追加のみ、EN全7件不変）、div/section開閉一致（JA div 98〜105組 / EN div 150〜172組 / section 全件9組）、`rev` / `revision` / `revN` / `revision-*` の全語形残存0、本文二重ダッシュ0、dangling sup-ref 0。h3取りこぼし0（素材→適用後で6名8→8、`paul-albert-leitner` 18→18）。EN不可視要素はGA / canonical / hreflang / og:image / JSON-LDが全14ページでbefore=after。EN正本pages 306→306、変更キーは対象7slugのみ、`_meta`不変、entryキーは4件28→28 / 3件27→27で欠落0、対象外entry変更0。
- **§REL / SHA**：JA 10リンク / EN 10リンクをhrefごとにrepo root起点で実在確認し切れ0・張り忘れ0（監督側の独立実測でも内部リンク134本の切れ0）。0820素材14/14のSHA-256は作業前後一致（mismatch 0）。
- **検証**：`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、`check_en_entry.py` 全7件完走、全7slugのbuilder dry-runはSKIPPED 0、`git diff --check` OK。preflightのバッチ由来WARNは承認済み`data-nosnippet`減少6ページ（`multiplicity` / `ohio` / `wangechi-mutu` のJA 12→8・EN 9→8）のみで、これはprep-blockプレースホルダが実コンテンツへ置換された正当な減少。既存stale intentional-replacement宣言17件と既知`/colophon` 2件は対象外。禁止面（card-data / cards-archive / archive / eras / countries / movements / design / styles / new-design / scripts / sitemap）差分0、対象外写真家0、engine差分0。
- **監督側の独立実測（Codex報告の裏取り）**：Years確定後のtracked差分16件＝期待集合（公開HTML14 / EN正本1 / 本ログ1）と完全一致、素材SHA 14/14不変、本文字数・出典数・bytesを監督側の独立パーサで再測して全slug一致（減少slug0）、JSON-LDキー減少0、`rev`系トークン残存0、内部リンク134本で切れ0、EN正本 pages 306→306・変更キー7slugのみ・欠落0・`_meta`不変、不可視要素は`data-nosnippet`以外すべてbefore=after。
- **面**：公開HTML14、EN正本1、本ログ1のtracked 16ファイル。backup JA/EN各7とspec 7の未追跡21ファイルは未stage。commit / pushなし。
- **commit**：なし（Daisuke承認待ち）。
- **wall-time**：24分（Daisuke実測。7名バッチ＝**1名あたり3.4分**。既知記録は15名36分＝2.4分、14名48分＝3.4分、8名29分＝3.6分、12名44分＝3.7分、11名50分＝4.5分、10名55分＝5.5分、6名37分＝6.2分、4名27分＝6.8分、5名40分＝8.0分、7名60分＝8.6分で、**14名（3.43分）と同水準の3.43分**。注目点は規模で、これまで「同質素材なら大きめバッチほど1名あたりが速い」という按分傾向で説明していたが、**7名という小規模で、同じ7名の旧記録8.6分を2.5倍更新して14名タイに並んだ**。効いたのは §14 のキックオフ定型を初回プロンプトに全部載せたこと（3バッチ連続）で、**engine修正0・素材由来の停止0**。停止は1回のみ（`prep-block` orphan class FAIL＝素材ではなくスキャフォールド由来の新規事象。Codexは自力で押し通さず正しく停止し、監督が既存24ページの実測から標準解を出して往復1回で解決）。Years確定はDaisuke指示による追加ラウンドで、この24分には含まれない。
- **素材側の積み残し（次回ChatGPTプロンプトへ）**：`rev` クラスは0813に続き到来（`paul-albert-leitner` のみクリーン出力＝ハイライト抜きで出せることの実証）。**源流カットは引き続き素材出力時にハイライト抜きで出させること**。

## 2026-08-23 — paul-albert-leitner update追補

- **種別 / 範囲**：update追補 / 1slug（`paul-albert-leitner`）。0820改訂素材の日英本文3箇所を反映（旅と報道写真をつなぐ段落1件追加、フリードランダー／ベッヒャー比較と近年の再評価の2段落を加筆置換）。JA正本HTML、EN正本JSON、生成EN HTMLのみ変更。engine改良0、手作業点3、サーフェス変更3＋本ログ。
- **実測 / 検証**：HEAD比で本文はJA 9,769→10,337字（+568）/ EN 24,597→26,158字（+1,561）、本文段落35→36（全`ph-section`では36→37）、h3 18→18、出典33→33、unique外部リンク39→39、§RELリンク6→6。本文・出典・リンク・構造の減少0。§REL切れ0・張り忘れ0、JSON-LD Personキー減少0、EN不可視要素同数、div/section開閉一致、review token・二重ダッシュ・dangling sup-ref・`prep-block`残存0。EN正本pages 306不変・変更キー1件のみ・`_meta`不変・フィールド欠落0。素材SHA-256前後一致。`check_en_entry.py` OK、builder dry-run SKIPPED 0、`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、`git diff --check` OK。フィデリティ差分は本文増加のみ。commit / pushなし。
- **面 / commit**：tracked 4ファイル（JA正本1 / EN正本1 / 生成EN 1 / 本ログ1）。対象外の写真家ページ差分**0**、禁止面差分0。被リンク側（`card-data.json` / `cards-archive.html` / `archive.html` / `eras/1990.html` / 他ページの§REL）はslug・パス不変のため無影響を実測。Daisuke承認のうえ push（`a9b8b5d7f`）。
- **wall-time**：12分（Daisuke実測。1slugの本文差し替え追補。構造・出典・リンクが不変で本文3箇所のみの改訂だったため、新規取り込みではなく差分反映として処理できた。バッチの1名あたり実測（0820は7名24分＝3.4分/名）とは性質が違うので、**同列に平均へ混ぜない**。素材が同構造で再出力された場合の再反映コストの目安として記録する。）

## 2026-08-24 — 0823写真家7名 update パイロット（anri-sala）

- **種別 / 範囲**：updateパイロット / 1slug（`anri-sala`）。0823素材の日英本文・description・keywords・thesis・§REL・出典を反映。JA正本HTML、EN正本JSON、生成EN HTMLのみ変更。hero眉 / Years / Country / Movement / Period は既存維持。Amazon検索URLはJA/ENとも0→0、ASIN解決なし。
- **bug / 手作業 / engine**：bug 0、本文への手作業0、engine改良0。carry-forward apply とEN全フィールドマージが自動完走し、既存EN photobooks 223字とJSON-LDを保持。§RELは素材どおり写真家1＋運動1に更新され、Related削除SKIPなし。
- **フィデリティ / 構造**：JA本文768→5,760字、unique出典3→27、sup-ref 5→35（dangling 0）、§REL 1→2、作品リンク0→3。JSON-LD PersonキーはJA 8→8 / EN 9→9（減少0）。JA div 99/99・section 9/9、EN div 154/154・section 9/9。review marker・本文二重ダッシュ・`prep-block`はいずれも0。
- **正本 / 不可視要素 / §REL / SHA**：EN正本pages 306→306、変更キーは`anri-sala.html`のみ、`_meta`不変。EN不可視要素はGA 2→2 / canonical 1→1 / hreflang 3→3 / og:image 1→1 / JSON-LD 2→2。§RELはJA2＋EN2の4リンクを`ls`で実在確認し切れ0、裸項目0・張り忘れ0。0823素材14/14のSHA-256は作業前後一致。
- **検証 / 面**：builder dry-runは`Would write 1 page(s)`・SKIPPED 0、`check_en_entry.py` OK、`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0。tracked 4ファイル（JA正本1 / EN正本1 / 生成EN 1 / 本ログ1）、禁止面差分0。backup JA/EN各1とspec 1は未追跡・未stage。commit / pushなし。
- **wall-time**：39分（Daisuke実測。0823バッチ7名＝update6＋新規1。1名あたり約5.6分）

## 2026-08-24 — 0823写真家5名 update（フェーズ2）

- **種別 / 範囲**：update / 5slug（`erik-steinbrecher` / `gonzalo-puch` / `jules-spinatsch` / `marco-poloni` / `martin-polak-lukas-jasansky`）。JA正本5、EN正本JSON、生成EN 5を刷新。`tomoko-sawada`は未着手。hero眉 / Years / Country / Movement / Period は全件で既存維持。
- **bug / 手作業 / engine**：engine変更0。デュオでEN素材由来のh1音写・Yearsがマージされたため旧値へ復元し、JA JSON-LDに追加された無効な複合`birthDate`も旧どおり削除。さらに5名の旧Country表示（JA=`1990s / 1990年代`、EN=`1990s`）を§14 Cどおり維持（手作業8点）。Related削除SKIPは3slug・4旧項目で発火し、各項目について新JA素材§REL / 新EN素材§REL / 適用後JA§RELに無いことと対応物なしを実測して承認済み`--force`を使用（Jules=`Photojournalism` / `Documentary`、Marco=`Documentary`、デュオ=`Documentary`）。
- **フィデリティ**：JA本文は計3,681→31,685字、unique出典11→136。slug別はErik 641→6,691 / 2→28 / §REL 1、Gonzalo 719→5,648 / 2→27 / §REL 3、Jules 958→6,480 / 3→27 / §REL 2、Marco 650→5,997 / 2→27 / §REL 2、デュオ713→6,869 / 2→27 / §REL 3。全件dangling 0。
- **検証 / 正本**：各slugでbuilder dry-run SKIPPED 0、`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、JSON-LD Personキー減少0、div/section開閉一致、§RELリンク切れ0・張り忘れ0、EN正本の差分キーは当該slugのみ、禁止面差分0。EN正本pages 306→306、フェーズ2変更キー5件のみ、`_meta`不変。素材14/14のSHA-256は作業前後一致。commit / pushなし。
- **Years確定（追補）**：Daisuke指示により今回のみ§14 Cの既存維持を上書き。Erik=`1963–`、Gonzalo=`1950–`、Jules=`1964–`、Marco=`1962–`、デュオ（表示名順）=`1966– / 1965–`をJA hero / entry meta / sidebarへ反映し、EN正本JSON（個人4名は既存値一致、デュオを追加）経由で生成ENも同期。個人4名の既存JSON-LD `birthDate` と一致し、デュオは`birthDate`なしを維持。
- **wall-time**：39分（Daisuke実測。0823バッチ7名＝update6＋新規1。1名あたり約5.6分）

## 2026-08-24 — tomoko-sawada（new / 新規追加・澤田知子・idx305・era1990）

- **種別 / 範囲**：new。0823のJA/EN素材を正本へ投入し、個別ページ、カード、星、archive、年代1990、国japan、運動staged-photographyの全指定面を生成。specは監督確定値を使用し、lede/star本文は素材Abstract・本文・§SRCのみから作成。
- **bug / 手作業 / engine**：engine変更0。importerがBeautifulSoup属性順のviewportを認識できずEN builderが一度停止したため、JA head属性順を標準化。素材眉を標準眉`§ 305 — Photographer Index — 日本写真`へ置換し、EN公開後にJA言語トグルをリンク化。運動JAは構造を変えずカード1・Sawadaチップ1・件数3箇所を12→13。既存JA 2ページの「澤田知子」初出を各1リンク化。
- **登録 / 重複 / 面**：card-data exact entry 1（idx305）、supplement 1、`data/photographers.js` 0、star bin 1。archive JA/EN、cards-archive、new-design/cards-archive、era JA/EN、country JA/EN、movement JA/ENの全10面でSawadaカード各1。movementのみカード＋チップでraw slug 2。EN正本pages 306→307、追加キー`tomoko-sawada.html`のみ、`_meta`不変。
- **個別ページ / リンク**：JA/ENとも本文4節・出典30・div 180/180・section 9/9。§RELはJA 8リンク＋裸2（HIROMIX / やなぎみわ＝card-data・実ファイルとも不存在）、EN 8リンク。内部リンク16/16実在、張り忘れ0。GA 2、canonical 1、hreflang 3、OG 6、JSON-LDはJA1 / EN3。
- **検証**：`check_new_photographer.py` OK（`en_graph_absent`既知WARNのみ）、`check_en_entry.py` OK、`check_photographer_link_integrity.py` OK、`check_content_loss.py` OK、`preflight.py` EXIT 0、builder dry-run SKIPPED 0。フェーズ1・2の6slug日英12ファイルは開始時SHA-256照合12/12一致、0823素材14/14不変。commit / pushなし。
- **wall-time**：39分（Daisuke実測。0823バッチ7名＝update6＋新規1。1名あたり約5.6分）

## 2026-08-24 — erik-steinbrecher カード lede の国籍誤り訂正（軽量）

- **種別 / 範囲**：事実訂正 / 1slug。カード lede の「1963年ドイツ生まれ」→「1963年スイス生まれ」（EN は `German artist born in 1963` → `Swiss artist born in 1963`）。1963年バーゼル生まれで card-data の `nationality` も元から `CH`、0823素材の新本文もスイスと記述しており、カード lede だけが旧スタブ由来の誤りだった（Kunsthaus Baselland / JRP\|Editions / Wikidata Q1354128）。
- **正本 / 反映経路**：JA は `card-data.json` の `ledeJa` と描画済み4面（`archive.html` / `cards-archive.html` / `eras/1990.html` / `countries/switzerland.html`）＋ローカル専用 `new-design/cards-archive.html` を同一文字列置換（`ドイツ`→`スイス` は3字で長さ不変＝カードの truncate 位置も不変）。EN は `data/photographer-essay-overrides.js` の `leadEn`（`build_archive_en.parse_overrides_lead_en` が EN カード lede の第1優先）を直し、`build_archive_en.py` / `build_taxonomy_en.py --era 1990` / `generate_country_pages_en.py --country switzerland` で再生成。再生成に載らない `data/taxonomy-en-content.json` のキャッシュ2件も同時訂正して再発を防止。
- **同名の別人を巻き込まない確認**：「1963年ドイツ生まれ」は `michael-wesely` / `lukas-einsele`（ともに実際にドイツ生まれ）でも使われているため、カード名で帰属を実測してから Steinbrecher の該当箇所のみ置換。両名の記述は不変。
- **副次差分（catch-up）**：`en/countries/switzerland.html` の再生成で、既に更新済みだった EN 個別ページ由来の lede 2件（Shirana Shahbazi / Stefan Burger）と card-data 由来のタグ1件（Diana Scheunemann `Conceptual Art`→`Intimate Life`）が追いついた。いずれも既存の正本データに一致させる同期で、削除・捏造なし。カード枚数は全面で不変。
- **積み残し**：`photographer-essay-overrides.js` の Steinbrecher `textJa` / `textEn` は0823刷新前の旧スタブ本文のままで、「1990年代ドイツのコンセプチュアル・アートの文脈」等の記述が残る。どのページからも読まれない死にデータ（overrides.js を読み込む HTML は0件・ビルド時に `leadEn` のみ消費）のため今回は触っていない。
- **検証**：`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0。tracked 差分10ファイル・17行、カード削除0、`card-data.json` の変更は当該 `ledeJa` 1行のみ。
- **wall-time**：（Daisuke記入）

## 2026-08-25 — 0825写真家6名 update パイロット（ana-torfs / PHASE 1）

- **種別 / 範囲**：updateパイロット / 1slug（`ana-torfs`）。0825素材の日英本文・description・keywords・thesis・§REL・出典を反映。JA正本HTML、EN正本JSON、生成EN HTMLのみ変更。PHASE 2の残り5slugは未着手。hero眉 `§ 240 — Photographer Index — コンセプチュアルアート` / Years `1963–` / Country `ベルギー`（hero `BE`）/ Movement `—` / Period `1990–2000s` は既存維持。Amazon CTAはJA/ENとも0→0、新規検索URL0、ASIN解決なし。
- **bug / 手作業 / engine**：bug 0、本文への手作業0、engine改良0。手作業判断1系統＝EN builderのRelated削除ガード。削除対象 `Staged Photography` は、新JA素材§REL / 新EN素材§REL / 適用後JA§RELの各ブロックで0件、旧項目で新素材に対応物なしの常設3条件を満たしたため、`ana-torfs`のみ承認済み`--force`で生成。works ui-terms実検出は対象なし。
- **フィデリティ**：JA本文733→3,765字、EN本文2,964→9,428字。unique出典はJA/ENとも3→25。sup-refはJA 5→26 / EN 40→26（dangling 0）。§RELはJA/ENとも1→4、作品リンクはJA/ENとも0→3。bytesはJA 107,520→64,385 / EN 108,536→67,603。
- **構造 / 正本 / 不可視要素**：JSON-LD PersonキーはJA 8→8 / EN 9→9で減少0。EN不可視要素はGA `G-2VRTV8BZEJ` 2→2 / canonical 1→1 / hreflang 3→3 / og:image 1→1 / JSON-LD 2→2。`data-nosnippet`はJA 9→8 / EN 8→7（WORKSのprep-block置換による既知の正当減少）。div/sectionはJA 96/96・9/9、EN 147/147・9/9。review marker / `rev*` class / 二重ダッシュ / `prep-block` / dangling sup-refはいずれも0。EN正本pages 307→307、変更キーは`ana-torfs.html`のみ、`_meta`不変、stage4 byte不変。
- **§REL / SHA / 禁止面**：JA4＋EN4の全8リンクをrepo root起点で実在確認し切れ0。`preflight.py`の同じ名前解決ロジックでも対象JA/ENの裸名張り忘れ0。0825素材12/12のSHA-256は作業前後一致。禁止面（card-data / cards-archive / archive / eras / countries / movements / design / styles / new-design / `data/photographers.js` / sitemap・star bin）差分0、対象外写真家ページ差分0。
- **検証 / 面**：`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、`check_en_entry.py ana-torfs` OK、builder通常dry-runは`Would write 1 page(s)`・SKIPPED 0、`git diff --check` EXIT 0。tracked 4ファイル（JA正本1 / EN正本1 / 生成EN 1 / 本ログ1）。backup JA/EN各1とspec 1は未追跡・未stage。commit / pushなし。PHASE 1で停止し、監督承認待ち。
- **wall-time**：18分（Daisuke実測。0825バッチ6名＝update6。1名あたり約3.0分）

## 2026-08-25 — 0825写真家5名 update（PHASE 2完了）

- **種別 / 範囲**：update / 5slug（`eve-sussman` / `janaina-tschape` / `jens-ullrich` / `philippe-terrier-hermann` / `useful-photography`）。JA正本5、EN正本JSON、生成EN 5を0825素材で刷新。hero眉 / Years / Country / Movement / Periodは全件既存維持。`janaina-tschape`はslugと既存表示名（JA=`ジャナイナ・チェペ` / EN=`Janaina Tschäpe`）を維持。`useful-photography`は個人化せず、Years=`2000s–` / Country=`オランダ` / JSON-LD `Person`型と既存キーを維持。Amazon CTAは全10ページ0→0、新規検索URL0、ASIN解決なし。
- **bug / 手作業 / engine**：engine bug 0、engine改良0。手作業2系統。①EN mergeが素材値へ動かしたYearsを§14 Cどおり復元（`jens-ullrich` EN正本 `1972–`、`useful-photography` 公開表示由来 `2000s–`）。この復元時に文脈不足パッチで対象外`bruno-serralongue.years`へ一時差分1件を作ったが、正本変更キー監査で検出しPHASE 2 baselineの`1968–`へ復元、最終対象外entry差分0。②Related削除ガード3slug・3項目をブロック単位で判定し、常設3条件成立後だけ`--force`を使用（`janaina-tschape`=`Staged Photography`、`jens-ullrich`=`Conceptual Art`、`philippe-terrier-hermann`=`Staged Photography`）。works ui-terms実検出は全件対象なし。
- **フィデリティ**：JA本文計2,202→22,701字 / EN本文計8,317→52,664字、unique出典はJA/ENとも計8→129。slug別は下表。全10ページでdangling sup-ref 0。

  | slug | JA本文字数 | EN本文字数 | JA/EN unique出典 | JA sup-ref | EN sup-ref | JA/EN §REL | JA/EN作品リンク |
  |---|---:|---:|---:|---:|---:|---:|---:|
  | eve-sussman | 4→4,490 | 12→9,762 | 0→26 | 0→30 | 0→30 | 0→4 | 0→3 |
  | janaina-tschape | 791→4,651 | 3,047→10,932 | 3→28 | 6→34 | 40→34 | 1→2 | 3→3 |
  | jens-ullrich | 590→4,626 | 2,127→10,662 | 2→25 | 5→26 | 24→26 | 1→2 | 2→3 |
  | philippe-terrier-hermann | 813→4,866 | 3,119→11,732 | 3→26 | 6→38 | 32→38 | 1→3 | 3→3 |
  | useful-photography | 4→4,068 | 12→9,576 | 0→24 | 0→25 | 0→25 | 0→2 | 0→3 |

- **構造 / 正本 / 不可視要素**：JSON-LD Personキー減少0（JAはeve/useful 8→8・他3件9→9、ENはuseful 8→8・他4件9→9）。全件`@type=Person`不変。EN不可視要素は各slugでGA `G-2VRTV8BZEJ` 2→2 / canonical 1→1 / hreflang 3→3 / og:image 1→1 / JSON-LD 2→2。div/sectionはJA eve 97/97・janaina 99/99・jens 96/96・philippe 97/97・useful 95/95、ENは150/150・156/156・147/147・150/150・144/144、sectionは全件9/9。review marker / `rev*` class / 二重ダッシュ / `prep-block` / dangling sup-refはいずれも0。
- **§REL / 正本 / SHA**：§RELはJA13＋EN13の全26リンクをrepo root起点で実在確認し切れ0。`preflight.py`と同じcard-data/movement名前解決でも10ページの裸名張り忘れ0。EN正本pages 307→307、PHASE 2 baseline比の変更キーは対象5slugのみ、`_meta`不変、stage4 byte不変。0825素材12/12のSHA-256はPHASE 1開始時・PHASE 2開始時・作業後で一致。
- **Years確定（追補）**：Daisuke指示により今回のみ§14 Cの既存維持を上書きし、`janaina-tschape=1973–` / `jens-ullrich=1968–` / `philippe-terrier-hermann=1970–`をJA hero・entry meta・sidebarの各3箇所へ反映。EN正本JSONの`years`（Janaina=`1973–` / Jens=`1968–` / Philippe=`1970–`）から生成ENも同期した。JSON-LD `birthDate`はJanaina=`1973` / Philippe=`1970`を既存維持。Jensのみ旧`1972`をJA/ENとも`1968`へ是正した。適用済みJA/EN本文がZKM / Goethe-Institut Villa Kamogawa / Deutsche Digitale Bibliothekの出典付きで1968年トゥクユ生まれを示し、旧来の1972年ドイツ生まれを明示的に否定しているため。
- **検証 / 面**：5slugのbuilder通常dry-runはすべて`Would write 1 page(s)`・SKIPPED 0、`check_en_entry.py`全5件OK、`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、`git diff --check` EXIT 0。PHASE 2で増えたtracked面は公開HTML10＋EN正本1＋本ログ1の12ファイル。全作業ツリーではPHASE 1を含むtracked 14ファイル。禁止面・対象外写真家ページ差分0。backup JA/EN各5とspec 5は未追跡・未stage。commit / add / pushなし。
- **wall-time**：18分（Daisuke実測。0825バッチ6名＝update6。1名あたり約3.0分）

## 2026-08-25 — 全写真家ページのサイドバー検索配線修正（軽量）

- **種別 / bug**：other。参照実装のslug固定 `inputId` がコピー先で一致せず、サイドバー検索が初期化前に停止する不具合1系統を修正。
- **手作業点 / 面**：手作業0（FORM A 352枚 / FORM B 236枚を文字列一致で機械置換）。公開HTML 588枚（JA 294 / EN 294）＋preflightガード1＋仕様書1＋本ログ。本文・出典・§REL・head・JSON-LD・CSSの変更0、フィデリティ差分N/A。
- **engine改良 / 検証**：要素解決をruntime化し、`check_sidebar_search_wiring()` をHARD FAILとして追加。588/588でデスクトップinput一意・`aria-controls`先実在、死んだ配線0。置換期待値とのbyte比較588/588一致、EN再生成byte一致、content-loss / preflight / diff check通過。陽性試験で旧ハードコード1件を検出後に完全復元。commit / add / pushなし。
- **wall-time**：（Daisuke記入）

## 2026-08-25 — jean-luc-mylayne update（0825素材・単体）

- **種別 / 範囲**：update / 1slug（`jean-luc-mylayne`）。0825素材の日英本文・description・keywords・thesis・§REL・出典・作品リンクを反映。変更したtracked面はJA正本HTML 1 / EN正本JSON 1 / 生成EN HTML 1 / `scripts/intentional-replacements.json` 1 / 本ログ。hero眉 / Years（空） / Country `フランス` / Movement `—` / Period `1980–1990s` は§14 Cどおり既存維持。Amazon CTAはJA/ENとも0→0、新規検索URL0、ASIN解決なし。差分はhead 4行（description / og / twitter / JSON-LD description）とabstract〜出典＋sidebar `Updated` に限定され、本文外の構造・chromeは無変更。
- **bug / 手作業 / engine**：engine bug 0、engine改良0。手作業3系統。①JA §RELの `ジェフ・ウォール` が素材で裸テキストだったため `/photographers/wall.html` へリンク化（実在確認済）。②JA/EN素材とも `bernd-hilla-becher` という非実在slugを使っていたため、実ページの `becher` へ是正。③この②③に起因してEN §RELからBecher（非実在slugで落ちた）とJeff Wall（裸で落ちた）の2項目が欠落し日英非対称になっていたため、EN正本JSONの `site_directory_html` へEN素材原文のまま2項目を追加し、順序をJAと同じ Lempert → Becher → Jeff Wall → Kannisto にそろえてbuilder経由で再生成（EN HTMLの直接編集なし）。works ui-terms実検出は対象なし。EN builderのRelated削除SKIPは発生せず、`--force` 不使用。
- **フィデリティ**：JA本文4,615→10,072字、EN本文はページ全体で11,987→24,229字（本文抽出ベース）。unique出典はJA/ENとも23→31、sup-refはJA/ENとも33→80でdangling 0。§RELはJA 5→9項目（リンク2→4）/ EN 2→4（全リンク）、作品リンクはJA/ENとも4→7。bytesはJA 67,985→89,681 / EN 71,404→91,778。
- **意図的URL置換の宣言**：EN正本の外部リンクは32→41（純増+9）で、旧出典6件（aargauerkunsthaus / biennale-melle / chicagoreader / fadmagazine / independent.co.uk / lannan.org のexhibition grantページ）が消失。6件とも新JA素材・新EN素材のどちらにも存在せず、新素材31出典への総入れ替えに伴う正当な削除であることを実測したうえで、`scripts/intentional-replacements.json` へ6件を宣言（reason=新素材31出典への総入れ替えに伴う旧出典URLの意図的削除 / declared=2026-08-25）。既存宣言は不変。stale宣言WARNは17件で今回は未削除。
- **構造 / 正本 / 不可視要素**：JSON-LDキー減少0（JA `Person` 8→8、EN `WebPage` 8 / `WebSite` 3 / `Person` 9 / `Country` 2 / `BreadcrumbList` 3 / `ListItem`×3 がすべてbackupと同一）。不可視要素はJAがGA `G-2VRTV8BZEJ` 2→2 / canonical 1→1 / hreflang 3→3 / og:image 0→0 / JSON-LD 1→1、ENがGA 2→2 / canonical 1→1 / hreflang 3→3 / og:image 4→4 / JSON-LD 2→2。`data-nosnippet`はJA 8→8 / EN 7→7で減少なし。div/sectionはJA 103/103・9/9、EN 165/165・9/9。review marker / 二重ダッシュ / `prep-block` / dangling sup-refはいずれも0。EN正本pages 307→307、変更キーは `jean-luc-mylayne.html` のみ、entryキー28→28（増減0）、`_meta` 不変。
- **検索配線**：JA/ENとも runtime解決形 `input.ph-side-search__input:not([id*=mobile])` 各1で、ページ内の `ph-search-input-*` / `ph-search-suggestions-*` リテラルは自slug 4＋mobile 4の計8。参照実装 `ansel-adams` および適用前backupと同数・同形で、他slugの焼き込み0。`preflight.py` の `check_sidebar_search_wiring()` もEXIT 0。
- **§REL / SHA / 禁止面**：§RELはJA4＋EN4の全8リンクをrepo root起点で `ls` 実在確認し切れ0、`preflight.py` の名前解決でも張り忘れ0。0825素材2件のSHA-256は作業前後で一致（JA `e3e8839c…` / EN `f60121fa…`）。禁止面（card-data / cards-archive / archive / eras / countries / movements / design / styles / new-design）差分0、対象外写真家ページ差分0。
- **検証**：`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、`check_en_entry.py jean-luc-mylayne` OK、builder dry-run `Would write 1 page(s)`・SKIPPED 0、`git diff --check` EXIT 0。backup JA/EN各1とspec 1は未追跡・未stage（specは作業前から存在し上書きなし）。commit / add / pushなし。
- **wall-time**：18分（Daisuke実測。0825素材の単体update 1名）

## 2026-08-25 — intentional-replacements の stale 宣言23件を掃除（軽量）

- **種別 / 範囲**：other / `scripts/intentional-replacements.json` のみ。push 済みでベースラインが `origin/main` へ進み、全23件が「今回の消失検知に一致せず」＝役目を終えた状態だったため空配列へ。宣言の内訳は 2026-07-27 が12件 / 07-30 が4件 / 08-06 が1件 / 08-25（jean-luc-mylayne）が6件。
- **削除前の安全確認**：①作業開始時に tracked 差分0・`HEAD == origin/main`（`b77234f27`）を実測。②`preflight.py` が23件すべてを stale と報告（＝どのガードにも消費されていない）。③各宣言URLが宣言ファイル自身を除いてリポジトリに残るのは9件で、すべて `data/photographer-essay-overrides.js`。`check_content_loss.py` の `SCOPE_DIRS` は `photographers` / `en/photographers` のみ、URL単位の消失検知は `data/photographers-en-content.json` を見る `check_en_content_loss()` 側なので、overrides.js 残存は両ガードの対象外＝23件とも完全に用済みと確定。
- **陽性試験（ガードが空ファイルでフェイルオープンしていないことの確認）**：EN正本JSONの `jean-luc-mylayne.sources_html` から Le Monde の出典URL 1件を意図的に差し替えたところ、`preflight.py` が EXIT 1 で `リンク1件消失` を HARD FAIL 検出（`[EN closure]` も同時に発火）。宣言を空にしてもガードは生存している。試験後にバックアップから復元し、`git diff --stat` がバイト単位で空＝完全復元を確認。JA側でも同様の試験を行ったが、JA HTMLの消失検知は出典「件数」ベースでURL単位ではない（URLを別URLへ置換すると件数が変わらず発火しない）ことを実測。これは宣言機構の対象外＝設計どおりで、こちらも完全復元済み。
- **検証**：`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、HARD FAIL 0、stale WARN 23→0、`intentional-replacement` 関連の出力行 0。tracked 差分は当該JSON 1ファイル（+1 / −140行）と本ログのみ。公開HTML・EN正本JSON・card-data・禁止面の差分0。
- **wall-time**：（Daisuke記入）

## 2026-08-27 — 独自ドメイン移行 Phase 1: 全URLを eyescosmos.com へ一括置換（軽量・push保留）

- **種別 / 範囲**：other / サイト全面のURL文字列のみ。作業ブランチ `domain/eyescosmos-com`（main は無変更）。`eyescosmos.github.io` → `eyescosmos.com` を git 追跡ファイル 910件 / 20,554箇所で置換。内訳は .html 883/8,406、.xml 2/6,184、.json 4/5,112、.csv 1/786、.py 15/40、.jsx 1/18、.md 1/4、.bin 2/2、.txt 1/2。未追跡182件（`-backup*.html` / spec json 等）と `.claude/` は `git ls-files -z` 経由の列挙で自動除外し、stage もしていない。
- **実装分担**：Opus 監督 / Codex 実装（MCP）。Codex は workspace-write サンドボックスで `.git` が読み取り専用のため stash を作れず、置換前 preflight の取得（stash → 実行 → pop）は Opus 側で実行した。
- **置換の安全性（事前実測）**：全20,554件のうち `https://` 付きURLが20,551件、素の出現が3件（`design/toptest.html` / `design/toptest-extracted.html` のコメント、`scripts/indexnow_submit.py` の `HOST` 定数）。`github.com/eyescosmos` 形のクローンURLは0件で、置換で git 設定を壊す経路なし。`design/toptest-assets/*.bin` は拡張子に反して中身が UTF-8 テキスト（JSX ソース）だったため通常置換で対応。
- **sitemap**：再生成せず文字列置換のみ（`.claude/worktrees/` 複製で 776→3,097 に膨張する既知の罠を回避）。`<loc>` 数は sitemap.xml / sitemap-full.xml とも 776 で置換前後不変。
- **検証**：置換以外の差分0行（`git diff -U0` の +/- 行でドメイン文字列を含まないもの＝0）。旧ドメイン残存0件。`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0。**preflight の WARN 群は stash で置換前状態に戻して再実行した出力と完全一致**＝すべて既存分で今回の置換とは無関係と確定（EN直接編集疑い13件＋国別24件＋運動4件＋archive、出典番号不連続2件、`/colophon` 既知リンク2件）。canonical / hreflang / og:url / JSON-LD `url` / robots.txt の Sitemap 行 / IndexNow `HOST` を実測サンプルで確認。
- **push しない理由**：DNS 切替（Phase 2）の HTTPS 確認直後に push することで、「転送は新ドメイン・canonical は旧ドメイン」という矛盾状態の窓を数分に圧縮する。設計図 Phase 3 の手順どおり。
- **wall-time**：（Daisuke記入）

## 2026-08-27 — 独自ドメイン移行 Phase 2後半〜3: 切替と push（軽量）

- **種別 / 範囲**：other / DNS・GitHub Pages 設定と Phase 1 コミットの push。コンテンツ変更なし。
- **DNS の罠（重要）**：XServer の「DNSレコード設定」が編集するゾーンは `ns1〜3.xdomain.ne.jp` にあるのに、登録直後のレジストリ委任先は `NS1〜5.XSERVER.JP` だった。**「ネームサーバー設定」で `ns1〜3.xdomain.ne.jp` へ変更するまでレコードは外から一切引けない**（`ns4/ns5.xdomain.ne.jp` は存在しない）。レコード9件（A×4 / AAAA×4 / www CNAME）はホスト名**空欄**で apex 登録（`@` は入力不可）。委任切替はレジストリに数分で反映。
- **証明書**：Custom domain 保存から数分で Let's Encrypt 発行（対象 `eyescosmos.com` / `www.eyescosmos.com`、2026-08-27→11-25）。GitHub UI の「Enforce HTTPS — Unavailable」は発行前に開いた画面の残留表示で、再読込で解消。
- **push 前検証**：`origin/main` が GitHub の `CNAME` 自動コミットで1件進んだため rebase。**逆置換バイト同一性テスト**（現ツリーを `eyescosmos.com`→`eyescosmos.github.io` と逆置換して `origin/main` と比較）で911ファイル中910が完全一致、不一致は本ログ1件のみ＝変更がドメイン文字列だけで完全に可逆であることを証明。削除/追加/リネーム 0、ドメイン文字列を含まない差分行は本ログ追記の空行2行のみ。`check_content_loss.py` OK / `preflight.py` OK（WARNは置換前と同一群）。
- **push 後の実測**：canonical / hreflang が新ドメイン（JA・EN 両方）、`robots.txt` の Sitemap 2行が新ドメイン、`sitemap.xml` は `<loc>` 776件で旧ドメイン残存0、旧URLは 301 で新URLへ転送、`http://` は 301 で `https://` へ強制、IndexNow キーファイルは新ドメイン直下で 200。JAページ 92,520 bytes / トップ 142,946 bytes で本文欠落なし。
- **未実施**：Phase 4（GSC ドメインプロパティ＋アドレス変更ツール、Bing 登録、IndexNow 送信）は Daisuke の確認待ちで未着手。
- **wall-time**：（Daisuke記入）

## 2026-08-27 — 独自ドメイン移行 Phase 4: 検索エンジンへの移転申告（軽量）

- **種別 / 範囲**：other / GSC・BWT・IndexNow。リポジトリ変更は `BingSiteAuth.xml` 追加のみ（commit `599b8812c`）。コンテンツ変更なし。
- **GSC**：新プロパティは **URLプレフィックス型 `https://eyescosmos.com/`**。旧サイトの認証ファイル `google739a609ca0f00aca.html` が新ドメインでもそのまま配信されるため**所有権は自動確認**で即通過（HTMLファイル＋Google Analytics）。旧プロパティの「設定 → アドレス変更」から移転を申告し、Google が5ページ（yuki-tawada / hiroshi-sugimoto / lieko-shiga / muybridge / marey）の301を実地確認して合格 → 「移動を確認」で確定。効力は約180日。旧プロパティは削除しない。
- **★GSCサイトマップ問題は解消**：新プロパティで `sitemap.xml` を送信したところ**初回で「成功しました」／検出776ページ**。旧 `eyescosmos.github.io` プロパティで長期間「取得できませんでした・検出0」だったのは Google 側の恒久的な問題ではなく**旧プロパティ／github.io 固有の問題**だった。移行前の「ドメイン移行では直らない」という判断は誤りで、メモリ2件を訂正済み。旧プロパティのサイトマップは引き続き触らない。
- **BWT**：新サイト `https://eyescosmos.com/` を追加。GSCからのインポートが通らなかったため **XMLファイル方式**（`BingSiteAuth.xml` をルート直下）で認証。sitemap 送信済み。送信直後の検出URL数0は非同期処理のため正常。旧サイトは削除しない。
- **IndexNow**：ホストが変わり Bing から見て全URLが新規のため、例外的に `--all` で776件送信。**初回は HTTP 403**（キー無効）だったが、キーファイルは本番でバイト単位まで正しく（`od -c` で確認）、単発GET形式は200だったため一時的な検証遅延と判断。数分後の再実行で **HTTP 200 受理**。教訓は `playbook_indexnow_submit.md` に追記。
- **wall-time**：（Daisuke記入）

## 2026-08-28 — 0827写真家8名 update パイロット（keizo-kitajima / PHASE 1）

- **種別 / 範囲**：updateパイロット / 1slug（`keizo-kitajima`）。0827素材の日英本文・description・keywords・thesis・§REL・出典・作品リンクを反映。残り7slugは未着手。hero眉 / Years `1980s / 1980年代` / Country `日本` / Movement `—` / Period `1980–1990s` は既存維持。Amazon検索URLはJA/ENとも0→0、ASIN解決なし。
- **bug / 手作業 / engine**：engine変更0。手作業2系統。①素材の§RELで裸だった実在項目トーマス・ルフを、確定表どおりJA `/photographers/thomas-ruff.html`・EN `/en/photographers/thomas-ruff.html`へリンク化し、EN説明を正本`related_annotations`へ保持。②旧EN出典BankART URL 1件が新JA/EN素材の双方で0件であることを実測し、`intentional-replacements.json`へ1URL限定・declared=`2026-08-28`で宣言。works ui-termsはURL照合から「東京都写真美術館 - イースト・ヴィレッジ」英訳1件を自動追加。Related削除SKIPなし、builder `--force`不使用。
- **フィデリティ**：JA本文1,004→6,547字 / EN本文2,054→17,371字、unique出典はJA/ENとも3→26、sup-refはJA6→47 / EN0→47、§RELはJA3→7 / EN3→6、作品リンクはJA/ENとも0→4、bytesはJA108,544→77,523 / EN106,162→81,149。全sup-ref dangling 0。
- **構造 / 正本 / 不可視要素**：JSON-LDキー減少0（JA Person 8→8、EN WebPage 8 / WebSite 3 / Person 9 / Country 2 / BreadcrumbList 3 / ListItem 4は全て不変）。GA `G-2VRTV8BZEJ`はJA/ENとも2→2、canonical 1→1、hreflang 3→3、JSON-LD scriptはJA1→1 / EN2→2、og:imageはJA0→0 / EN1→1。`data-nosnippet`はJA9→8 / EN8→7（prep-block置換による既知の正当減少）。タグ開閉はJA div98/98・section9/9、EN div151/151・section9/9。素材の裸`revision`はJA/EN各130 class token＋レビューCSS各7、適用後はreview class / CSS selector / 二重ダッシュ / `prep-block`すべて0。EN正本pages 307→307、変更キーは`keizo-kitajima.html`のみ、entryキー28→28・欠落0、`_meta`不変。
- **検索配線 / §REL / SHA**：JA/ENともruntime解決形`input.ph-side-search__input:not([id*=mobile])`各1、他slug固定値0。§RELはJA6＋EN6の全12リンクをrepo root起点で実在確認し切れ0、確定表とpreflight名前解決で張り忘れ0。素材16/16のSHA-256は作業前後一致（mismatch 0）。
- **検証 / 面**：`check_en_entry.py keizo-kitajima` EXIT 0、`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、builder通常dry-runは`Would write 1 page(s)`・SKIPPED 0。新規WARNは`data-nosnippet`減少のJA/EN各1行のみ。tracked面はJA正本1 / EN正本JSON1 / EN ui-terms1 / 生成EN1 / intentional-replacements1 / 本ログ1。禁止面・対象外写真家ページ差分0。backup JA/EN各1とspec 1は未追跡・未stage。commit / add / push / stashなし。PHASE 1で停止し、監督監査待ち。
- **wall-time**：PHASE 2と合算（下記）

## 2026-08-28 — 0827写真家8名 update バッチ完了（残り7slug / PHASE 2）

- **種別 / 範囲**：update 7名（`hideo-haga` / `kelli-connell` / `mitsuaki-iwago` / `takeji-iwamiya` / `takeyoshi-tanuma` / `yoshino-oishi` / `hiromi-tsuchida`）。PHASE 1の`keizo-kitajima`と合わせて対象8名を完了。JA HTML正本、EN JSON正本、builder生成ENへ0827素材の本文・description・keywords・thesis・§REL・出典・作品リンクを反映。hero眉 / Years / Country / Movement / Period はJA/ENともbackup一致。Yoshinoのみ**Daisuke指示により§14 Cの既存維持を上書き**し、EN正本`years`を`1948–`→`1944–`へ是正した（適用済みJA/EN本文がArt Platform Japan `https://artplatform.go.jp/ja/artists/A2310`（cite-21）を出典に1944年5月28日東京生まれと明記しており、旧`1948–`は本文と矛盾するため）。JSON-LD `birthDate`はJA/ENとも`1944`で本文と一致。可視Yearsは`1970s / 1970年代`の年代文字列（サイト標準）で生年欄ではないため表示変化なし。EN再生成の結果HTMLはbyte不変（`years`はstored `jsonld`不在時のフォールバック経路でのみ消費されるため）。
- **手作業 / engine**：§RELの素材側リンク張り忘れを確定表どおりJA/EN正本双方で補正（Haga→Iwamiya、Connell→Sherman/Weston、Iwago→Hoshino/Nomachi、Iwamiya→Domon、Tanuma→Kimura、Oishi→Tsuchida、Tsuchida→Tomatsu/Ishiuchi）。Kelliの複合名は表示文字列を維持しWeston部分だけリンク化するため、EN builderに任意`data-rel-prefix`読取を追加。既定値`''`で既存出力を維持し、生成HTMLには属性を出さない。旧EN片側だけのHaga=`Edward Steichen` / Tanuma=`Hideo Haga` / Oishi=`Documentary`は§14 Bの3条件と監督承認に基づき、この3slugだけ`--force`で削除。他4slugとKeizoは通常生成。旧出典URL7件は新JA/EN素材双方0件を実測してintentional replacement宣言（declared=`2026-08-28`）。works ui-termsは残り7名分15件を追加。
- **フィデリティ**：

  | slug | JA本文字数 | EN本文字数 | unique出典 JA/EN | sup-ref JA/EN | §REL JA/EN（リンク） | 作品 JA/EN | bytes JA / EN |
  |---|---:|---:|---:|---:|---:|---:|---:|
  | hideo-haga | 858→4,552 | 2,122→12,729 | 3→21 / 3→21 | 18→32 / 18→32 | 2→3 (2) / 2→2 (2) | 2→3 / 2→3 | 109,790→67,756 / 107,714→70,587 |
  | kelli-connell | 795→5,109 | 1,779→12,056 | 4→20 / 4→20 | 5→29 / 5→29 | 2→3 (3) / 2→3 (3) | 0→3 / 0→3 | 108,130→67,659 / 105,937→69,253 |
  | mitsuaki-iwago | 834→4,511 | 2,085→11,229 | 3→25 / 3→25 | 6→33 / 0→33 | 1→4 (3) / 1→3 (3) | 0→3 / 0→3 | 107,160→68,833 / 105,539→70,410 |
  | takeji-iwamiya | 1,059→4,810 | 2,698→12,611 | 4→22 / 4→22 | 11→33 / 11→33 | 2→3 (2) / 2→2 (2) | 3→3 / 3→3 | 110,684→68,485 / 108,854→70,683 |
  | takeyoshi-tanuma | 974→4,976 | 2,595→13,453 | 4→27 / 4→27 | 12→35 / 12→35 | 2→3 (2) / 2→2 (2) | 3→3 / 3→3 | 110,235→71,157 / 108,786→73,276 |
  | yoshino-oishi | 631→4,747 | 2,452→13,304 | 4→27 / 4→27 | 5→34 / 0→34 | 2→3 (2) / 2→2 (2) | 0→3 / 0→3 | 107,544→70,612 / 106,527→72,978 |
  | hiromi-tsuchida | 947→6,490 | 2,074→17,716 | 3→25 / 3→25 | 6→43 / 0→43 | 2→7 (6) / 2→6 (6) | 0→3 / 0→3 | 107,737→78,696 / 105,782→81,922 |

- **監査追補 / carry-forward**：件数ガード通過後の独立監査で、旧JA §REFの手キュレーション外部リンク17件が8slugから落ちていることを検出。各`-backup.html`から旧ラベル・URL・グループ見出し「関連データベース・アーカイブ」を原文のまま新素材リンクの前へ復元した。復元後の§REF href集合はJA/ENともHaga 7 / Tsuchida 11 / Kitajima 10 / Connell 5 / Iwago 5 / Iwamiya 5 / Tanuma 6 / Oishi 5で8/8完全一致（計54件）、旧backup href欠落0・新素材href欠落0。さらにMitsuakiの旧JA §RELにあった`ドキュメンタリー`リンクと注記を原文のままmovementsグループへ復元し、JA/ENのリンク項目を3/3へ対称化。EN正本変更は不要だったが、JAテンプレ同期確認のため対象8slugだけ通常builderで再生成し、8/8 SKIPPED 0・生成bytes不変。
- **bytes / 構造**：全7名の旧ページにlegacy `photographer-index`があり、script blockはJA各63,532 bytes / EN各61,530 bytes。これを旧bytesから除いた値に対し、新bytesはJA +21,333〜+34,491 / EN +23,359〜+37,670で全14面が純増し、減少は全件index除去だけで説明可能。JSON-LDキー減少0（JA PersonはHaga/Iwamiya/Tanuma 10→10、他4名8→8。ENはWebPage 8 / WebSite 3 / Country 2 / BreadcrumbList 3 / ListItem 4不変、Personは同3名10、他4名9で不変）。div/section開閉は全14面一致。GA 2、canonical 1、hreflang 3、JA JSON-LD 1、EN JSON-LD 2、JA og:image 0、EN og:image 1は各面でbackup比不変。`data-nosnippet`はKelli/Iwago/Oishi/TsuchidaのみJA 9→8・EN 8→7、他3名はJA 8→8・EN 7→7。
- **§REL / マーカー / 配線**：残り7名の§RELリンクJA20＋EN20＝40件をrepo root起点で実在確認し切れ0、確定表の張り忘れ0。dangling sup-ref、二重ダッシュ、`prep-block`はいずれも0。Hiromi素材はJA/EN各review class token 139＋レビューCSS selector 7、適用後は全7名JA/ENでreview class/CSSとも0。検索runtime解決形は14面各1、リテラルは各面自slug 4＋generic mobile 4、他slug焼き込み0。
- **builder回帰**：対象8slug外で`data-rel-prefix`を持たず、Related people / movements双方を持つ10件（amalia-ulman / an-my-le / aneta-grzeszykowska / annie-leibovitz / annika-von-hausswolff / anri-sala / anthony-goicolea / araki / arbus / arthur-rothstein）を改変後builderでメモリ生成し、現行EN HTMLと10/10 byte一致。対象8生成HTMLの`data-rel-prefix`残存0。`htmllib` importはHEAD 1→作業後1で追加0。
- **正本 / 検証 / 面**：EN正本pages 307→307、HEAD比変更キーは対象8slugのみ、`_meta`不変。builder最終通常dry-runは8/8 `Would write 1 page(s)`・SKIPPED 0。`check_en_entry.py`は8/8 EXIT 0（Hiromiのみ既存方針外note.com URLのWARN 4、他0）。`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、`git diff --check` EXIT 0。preflight baselineからの増分WARNは`data-nosnippet`減少10行のみ（Keizoを含む5slug×JA/EN）。禁止面差分0、対象外写真家ページ差分0。素材16/16 SHA-256一致。backup/specは未追跡・未stage、git add / commit / push / stashなし。
- **wall-time**：52分（Daisuke実測。0827素材8名＝update8のPHASE 1＋PHASE 2＋監査追補のcarry-forward＋Yoshino years是正を含む総所要。1名あたり約6.5分）

## 2026-08-28 — ファビコン新規追加（Google検索結果アイコン / Opus監督・Codex実装）

- **種別 / 範囲**：other / サイト全体のファビコン新設。作業前調査で**916ページ全てに `<link rel="icon">` が存在せず、ルートにもアイコン画像が皆無**だと確認（Google検索結果がデフォルトの地球儀アイコンになっていた原因）。コンテンツ・本文・構造の変更は一切なし。
- **仕様 / 設計**：Daisuke添付のターゲット型マーク（赤地＋白同心リング＋中心点）。添付バイト列がディスクに残っていなかったため純図形としてベクター再構成。地色 `#D6432F` / リング `#F7F2EA` / 中心点 `#D8E64B`（ライムイエロー・Daisuke指示で白から変更）/ リング外径=一辺の62.5% / 線幅10.83% / 中心点24.58%、角丸なし・不透明。JA/ENで分けられるかを検討したが、Google公式仕様で *site* は **hostname 単位**であり `eyescosmos.com/en/` はサブディレクトリのため**検索結果のアイコンは分割不可**と確定（サブドメイン化は8/27のドメイン移行直後のためリスク超過と判断し不採用）。よってJA/EN共通の1アイコンとした。
- **実装 / 手作業点**：Codexへ委譲。環境に rsvg-convert / ImageMagick / inkscape が無いためSVG経由を捨て、**Pillow の ImageDraw で直接描画**（8倍スーパーサンプリング→LANCZOS縮小、リングは外径塗り→内径を地色で塗り戻す方式で線幅厳守）。新規6ファイルをルート直下に作成：`favicon.svg` / `favicon-48.png` / `favicon-96.png` / `favicon-192.png` / `apple-touch-icon.png`（180）/ `favicon.ico`（16・32・48内包）。作業スクリプトはscratchpadに置きリポジトリ内へ残していない。
- **サーフェス変更**：tracked 3面のみ＝`index.html` / `en/index.html`（各 +4行・削除0）＋本ログ。挿入位置は両ファイルとも `hreflang="x-default"` 行の直後で、`rel="icon"`（ico/svg/png96）＋`apple-touch-icon` の4行。**他ページ913枚には配線せず**、ルート `/favicon.ico` のブラウザ自動探索に委ねた（最小差分・生成系ページを触らないため）。
- **検証**：`git diff --stat` は `2 files changed, 8 insertions(+)` のみで削除0・対象外trackedの差分0。全PNG/ICOをPillowで画素実測し、角=`(214,67,47)`・中心/リング=`(247,242,234)`・リング内外の隙間が地色であることを4ファイルで確認。`favicon.ico` の内包サイズは `[(16,16),(32,32),(48,48)]`。**16px実物を16倍拡大して目視確認し、リングと中心点が分離して読めることを確認**（検索結果で効くのがこのサイズのため）。head参照4パスの実在確認OK、`git check-ignore` で6ファイルとも追跡可能を確認、sitemap/robotsの変更なし。`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0（増分WARN 0。既出は0827バッチのstale intentional-replacement 8件と既知の `/colophon` のみ）。generate_*/build_* は一切実行せず、git add / commit / push / stash なし。
- **反映見込み**：Googleはトップページのheadのみを参照するため、`/` の再クロール後に反映（数日〜数週間）。
- **wall-time**：（Daisuke記入）

## 2026-08-28 — トップWebSite JSON-LD追加＋OGP画像刷新＋ファビコン配色統一（Opus監督・Codex実装）

- **種別 / 範囲**：other / トップ2枚（`index.html` / `en/index.html`）＋共通OGP画像＋ファビコン6ファイル。素材は Daisuke 提供の `OPG/ogp-export 2/`（`og-top.png` / `og-photographer.png` / `ogp-template.html` / `ogp.css` / README）。**素材HTMLの構造・デザインはサイトへ流用せず、PNG書き出しの版下としてのみ使用**（CLAUDE.md「渡された素材の扱い」準拠）。本文・構造の変更は0。
- **A. WebSite JSON-LD**：検索結果のサイト名が「GitHub」表示だった原因が、**トップ・JA全域にWebSiteノードが1つも存在しないこと**だと実測で特定（JA写真家ページのJSON-LD `@type` は `Person` のみ、`archive.html` もld+json 0、JA/ENトップともld+json 0）。`</head>` 直前に `WebSite` を各1件追加（各+10行・削除0）。値はJA `name=写真の座標` / `alternateName=Photo Coordinates` / `url=https://eyescosmos.com/` / `inLanguage=ja`、EN `name=Photo Coordinates` / `alternateName=写真の座標` / `url=https://eyescosmos.com/en/` / `inLanguage=en`。**ENの `name` / `url` は既存EN写真家ページの `isPartOf` 内WebSiteノードと完全一致させ、サイト内で名称が割れないようにした**。新規の命名は作っていない。
- **B. OGP画像**：素材 `og-top.png` は右下に `PHOTO-COORDINATES.JP` が焼き込まれており、READMEの埋め込み例も `https://photo-coordinates.jp/og/top.png` だった。**`dig` で NXDOMAIN（存在しないドメイン）と確認**したためプレースホルダと判断し、`ogp-template.html` の `data-edit="url"`（33行目）だけを `eyescosmos.com` に差し替えてヘッドレスChromeで `#og-top` を1200×630再書き出しし、`assets/ogp-default.png` へ上書き。**ファイル名は変更せず**、`.claude/worktrees/` の複製1368件を除いた**実参照471ページ**（en 388 / movements 35 / countries 33 / eras 11 / ルート4）が**HTMLのog:imageタグを1つも変更せずに一斉更新**され、旧 `eyescosmos.github.io` 焼き込み問題も同時に解消。フォント欠落検知のため**無改変レンダを素材と画素比較**（完全一致94.71% / 平均絶対誤差1.23/255）してGoogle Fonts（Noto Sans JP・JetBrains Mono）の読込を確認してから本番用を出力。URLテキスト幅は新143px（EYESCOSMOS.COM・14字）対 素材208px（20字）で字数比と整合し、旧URL残存0。
- **C. ファビコン配色統一**：素材 `ogp.css` の `:root` にブランドトークン（`--verm:#d6402e` / `--cream:#fafaf5` / `--lime:#ccff00`）が定義されており、同日先行commit `64a8242ed` のファビコン（`#D6432F` / `#F7F2EA` / `#D8E64B`）と不一致だった。**テンプレ右上の `.og__mark` がファビコンと同一図形（白リング＋ライム中心）＝元々ペアの設計**のため、Daisuke指示で3値ともトークン値へ統一し6ファイルを再生成。幾何は不変。
- **監査（消失・巻き戻り・巻き込み）**：`origin/main` 基準で差分9ファイル・**追加23行 / 削除3行**、削除3行は `favicon.svg` の色定義のみで全文列挙して確認。トップ2枚をorigin/mainと要素単位で突合し、GA `G-2VRTV8BZEJ` 2、canonical 1、hreflang 3、`og:` 10、`twitter:` 4、og:image 1、`rel="icon"` 3、apple-touch-icon 1、`data-nosnippet` 4、title 1、description 1が**全て非減少**、増加はld+json 0→1のみ。div 240/240・section 4/4・head/body/style 各1/1で開閉バランス不変、scriptは3→4（JSON-LD分）で開閉一致。`photographers/` `en/photographers/` `countries/` `en/countries/` `eras/` `movements/` `data/` `scripts/` `styles/` `new-design/` `card-data.json` `cards-archive.html` `archive.html` `sitemap*.xml` `robots.txt` `CNAME` は**差分0**。未追跡206件（backup/spec）は作業前と同一で1件もstageせず。
- **検証**：`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0（増分WARN 0）、`git diff --check` EXIT 0。ファビコン4PNGは角`(214,64,46)`/中心`(204,255,0)`・alpha全面255、`favicon.ico` 内包`[(16,16),(32,32),(48,48)]`。OGPは1200×630 RGBでHTML宣言の`og:image:width/height`と一致。generate_* / build_* は一切未実行。
- **wall-time**：（Daisuke記入）

## 2026-08-29 — 0829写真家14名 update パイロット（anders-petersen / PHASE 1）

- **種別 / 範囲**：updateパイロット / 1slug（`anders-petersen`）。0829素材の日英本文・description・keywords・thesis・§REL・出典・作品リンクを反映。残り13slugは未着手。hero眉 / Years（空） / Country（JA=`スウェーデン`、EN=`Sweden`） / Movement `—` / Period `1970–1980s` はJA/ENともbackup一致。Amazonリンク・検索URLはJA/ENとも0→0、新規検索URL0、ASIN解決なし。
- **bug / 手作業 / engine**：engine変更0。手作業3系統。①旧JA §REFの手キュレーション2件（ICP / 1854）とグループ見出し「関連データベース・アーカイブ」が素材適用で落ちたため、backup原文のまま新素材2リンクの前へ復元。最終§REF href集合はJA/ENとも4件で完全一致し、旧2＋新2の欠落0。②旧EN出典Spot Home Gallery URL 1件が新JA/EN素材の§SRC各20 URLに0件であることを実測し、`intentional-replacements.json`へ1URL限定・declared=`2026-08-29`で宣言。③EN builderのRelated削除SKIP（`Documentary` / `Photojournalism`）は、各項目が新JA素材§REL・新EN素材§REL・適用後JA§RELに無く、旧項目に対応物も無いことを実測して§14 Bの3条件成立後、このslugだけ`--force`で生成。works ui-terms追加候補0。
- **フィデリティ**：JA本文849→3,901字 / EN本文2,222→9,193字、unique出典はJA/ENとも3→20、sup-refはJA5→31 / EN0→31、§RELはJA2→3（リンク2） / EN2→2（リンク2）、§REF hrefはJA/ENとも2→4、作品リンクはJA/ENとも0→3、bytesはJA107,975→64,851 / EN105,571→66,876。dangling sup-refはJA/ENとも0。
- **構造 / 正本 / 不可視要素**：JSON-LDキー減少0（JA Person 8→8、EN WebPage 8 / WebSite 3 / Person 9 / Country 2 / BreadcrumbList 3 / ListItem 4は全て不変）。GA `G-2VRTV8BZEJ`はJA/ENとも2→2、canonical 1→1、hreflang 3→3、JSON-LD scriptはJA1→1 / EN2→2、og:imageはJA0→0 / EN1→1。`data-nosnippet`はJA9→8 / EN8→7（prep-block置換による既知の正当減少）。タグ開閉はJA div92/92・section9/9、EN div132/132・section9/9。review class / CSS selector / 二重ダッシュ / `prep-block`はJA/ENとも0。EN正本pages 307→307、変更キーは`anders-petersen.html`のみ、entryキー28→28・欠落0、`_meta`不変。
- **検索配線 / §REL / SHA**：JA/ENともruntime解決形`input.ph-side-search__input:not([id*=mobile])`各1、他slug固定値0。§RELリンクはJA2＋EN2の全4件をrepo root起点で実在確認し切れ0。裸項目Christer Strömholmは`card-data.json`に対応カードがなく実ページも無いため正当、張り忘れ0。素材28/28のSHA-256は作業前後一致（合成SHA `78a1d55a83371e5d6e8a8e134cecf59c52b5dd1839d371714845798433cfb0eb`、mismatch 0）。
- **検証 / 面**：`check_en_entry.py anders-petersen` EXIT 0、`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、builder最終通常dry-runは`Would write 1 page(s)`・SKIPPED 0、`git diff --check` EXIT 0。preflight baselineからの増分WARNは`data-nosnippet`減少のJA/EN各1行のみ。tracked面はJA正本1 / EN正本JSON1 / 生成EN1 / intentional-replacements1 / 本ログ1。禁止面・対象外写真家ページ差分0。backup JA/EN各1とspec 1は未追跡・未stage。git add / commit / push / stash / checkout / restoreなし。PHASE 1で停止し、監督監査待ち。
- **wall-time**：PHASE 2と合算（下記）

## 2026-08-29 — 0829写真家14名 update バッチ完了（残り13slug / PHASE 2）

- **種別 / 範囲**：update 13名（`axel-hutte` / `dorothy-bohm` / `erwin-wurm` / `izis` / `jessica-eaton` / `kate-steciw` / `louis-faurer` / `manfred-willmann` / `nikki-s-lee` / `norihiko-matsumoto` / `noriko-hayashi` / `sara-vanderbeek` / `william-christenberry`）。PHASE 1の`anders-petersen`と合わせて対象14名を完了。JA HTML正本、EN JSON正本、builder生成ENへ0829素材の本文・description・keywords・thesis・§REL・出典・作品リンクを反映。hero眉 / Years / Country / Movement / Period は13/13・JA/ENともbackup一致。Amazon検索URLは全26面0→0、新規検索URL0、ASIN解決なし。
- **§REL carry-forward / 張り忘れ**：13名全員で旧JA項目−新素材項目をcard-data日本語名とmovement実ファイルで判定。旧only 16件は16/16が実ページを持つ手キュレーション項目だったため削除0・旧注記原文のまま和集合化（Dorothy=`Ed van der Elsken` / `Street Photography` / `Color Photography`、Izis=`Brassaï` / `Henri Cartier-Bresson` / `Documentary`、Jessica=`Modernism`、Louis=`Diane Arbus` / `Street Photography` / `Modernism`、Norihiko=`Documentary`、Noriko=`Photojournalism` / `Documentary`、Sara=`Walker Evans`、William=`Color Photography` / `Documentary`）。新素材の裸項目10件は、実ページあり2件（Dorothy=`André Kertész`、Louis=`Robert Frank`=`robertfrank`）をリンク化、実ページなし8件は裸を維持。最終§RELはJA62項目（リンク54）/ EN54項目（リンク54）、全108リンク実在・張り忘れ0。EN復元16注記は旧正本`related_annotations`と16/16 byte値一致。`ALLOW_REL_REDUCTION`不使用、Related削除SKIP 0、builder `--force`不使用。
- **§REF / 出典 / 辞書**：旧JA §REFの手キュレーション31リンクが13/13で素材適用時に落ちたため、各backupの旧ラベル・URL・グループ見出しを原文のまま新素材リンク前へ復元。最終href集合はJA/EN完全一致（Axel 10 / Dorothy 4 / Erwin 6 / Izis 4 / Jessica 5 / Kate 4 / Louis 5 / Manfred 6 / Nikki 5 / Norihiko 5 / Noriko 3 / Sara 5 / William 5、計67）、旧backup欠落0・新素材欠落0。旧出典URL4件は新JA/EN素材§SRC双方0件を実測しintentional replacement宣言（Izis 1 / Kate 2 / Sara 1、declared=`2026-08-29`）。works ui-terms 4件をURL照合から追加。複合Countryの既存EN表示維持のため既存辞書経路へ`リトアニア= Lithuania`を1件追加し、Dorothy / Izisを再生成。
- **フィデリティ**：

  | slug | JA本文字数 | EN本文字数 | unique出典 JA/EN | sup-ref JA/EN | §REL JA/EN（リンク） | §REF href JA/EN | 作品 JA/EN | bytes JA / EN |
  |---|---:|---:|---:|---:|---:|---:|---:|---:|
  | axel-hutte | 963→5,859 | 4,100→15,352 | 7→25 / 7→25 | 7→38 / 45→38 | 5→5 (5) / 5→5 (5) | 7→10 / 7→10 | 7→3 / 7→3 | 115,218→76,000 / 115,850→77,311 |
  | dorothy-bohm | 900→4,572 | 2,198→10,340 | 3→25 / 3→25 | 21→35 / 19→35 | 4→6 (5) / 4→5 (5) | 2→4 / 2→4 | 2→3 / 2→3 | 110,774→68,663 / 108,314→71,173 |
  | erwin-wurm | 935→5,155 | 3,388→12,956 | 3→25 / 3→25 | 6→35 / 40→35 | 1→4 (4) / 1→4 (4) | 3→6 / 3→6 | 3→3 / 3→3 | 110,172→70,711 / 110,590→72,697 |
  | izis | 984→4,481 | 2,055→10,724 | 3→23 / 3→23 | 18→36 / 16→36 | 3→6 (4) / 3→4 (4) | 2→4 / 2→4 | 2→3 / 2→3 | 109,934→68,199 / 107,595→70,329 |
  | jessica-eaton | 828→5,053 | 1,921→12,280 | 4→24 / 4→24 | 5→36 / 5→36 | 1→5 (5) / 1→5 (5) | 2→5 / 2→5 | 0→3 / 0→3 | 107,186→69,207 / 105,546→71,971 |
  | kate-steciw | 858→5,457 | 1,947→13,413 | 5→26 / 5→26 | 5→35 / 5→35 | 1→4 (4) / 1→4 (4) | 2→4 / 2→4 | 0→3 / 0→3 | 108,220→70,657 / 105,853→73,053 |
  | louis-faurer | 984→4,283 | 2,179→9,752 | 3→24 / 3→24 | 22→34 / 22→34 | 5→6 (6) / 5→6 (6) | 3→5 / 3→5 | 3→3 / 3→3 | 111,091→67,226 / 108,656→69,710 |
  | manfred-willmann | 677→6,484 | 3,269→15,417 | 2→29 / 2→29 | 5→39 / 26→39 | 1→4 (4) / 1→4 (4) | 2→6 / 2→6 | 2→3 / 2→3 | 108,063→74,526 / 108,636→77,229 |
  | nikki-s-lee | 921→5,285 | 3,310→12,797 | 3→24 / 3→24 | 5→33 / 36→33 | 2→3 (3) / 2→3 (3) | 3→5 / 3→5 | 3→3 / 3→3 | 110,521→70,489 / 110,800→71,728 |
  | norihiko-matsumoto | 785→4,435 | 3,202→12,703 | 3→28 / 3→28 | 9→43 / 41→43 | 1→4 (3) / 1→3 (3) | 3→5 / 3→5 | 0→3 / 0→3 | 107,403→69,992 / 108,910→74,203 |
  | noriko-hayashi | 925→4,629 | 1,994→11,659 | 4→30 / 4→30 | 5→39 / 5→39 | 2→5 (2) / 2→2 (2) | 2→3 / 2→3 | 0→3 / 0→3 | 107,869→70,060 / 106,141→72,550 |
  | sara-vanderbeek | 904→5,984 | 1,934→15,432 | 4→29 / 4→29 | 5→41 / 5→41 | 2→5 (5) / 2→5 (5) | 2→5 / 2→5 | 0→3 / 0→3 | 108,335→73,736 / 106,248→77,317 |
  | william-christenberry | 1,028→4,626 | 2,139→10,855 | 3→22 / 3→22 | 6→34 / 0→34 | 3→5 (4) / 3→4 (4) | 3→5 / 3→5 | 0→3 / 0→3 | 109,137→68,657 / 106,259→70,402 |

- **構造 / 不可視 / 正本**：JSON-LD減少キー0（JA Person各8〜10、EN WebPage 8 / WebSite 3 / Person各9〜10 / Country 2 / BreadcrumbList 3 / ListItem 4は全てbackup比不変）。GA 2、canonical 1、hreflang 3、JA JSON-LD 1、EN JSON-LD 2、JA og:image 0、EN og:image 1は全26面で不変。`data-nosnippet`はJessica / Kate / Norihiko / Noriko / Sara / WilliamのみJA9→8・EN8→7、他7名はJA8→8・EN7→7。divはJA95〜103・EN139〜162で全26面開閉一致、sectionは全26面9/9。dangling sup-ref / review class / review CSS / 二重ダッシュ / `prep-block`は全て0。検索runtime解決形は全26面各1、他slug固定値0。
- **正本 / 検証 / 面**：EN正本pages 307→307、HEAD比変更キーは対象14slug（PHASE 1含む）のみ、各entryキー欠落0、`_meta`不変。通常builder最終dry-runは13/13 `Would write 1 page(s)`・SKIPPED 0。`check_en_entry.py`は13/13 EXIT 0（Norikoのみ素材由来WordPress URLの非推奨WARN 1）。`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、`git diff --check` EXIT 0。PHASE 1 baseline比の増分WARNは`data-nosnippet`減少12行のみ、増分INFOはintentional replacement 4行。素材28/28 SHA-256一致。禁止面・対象外写真家HTML差分0。backup/spec 39件は未追跡・未stage、git add / commit / push / stash / checkout / restoreなし。
- **wall-time**：約50分（Daisuke実測。0829素材14名＝update14のPHASE 1＋PHASE 2＋§REL和集合判断の停止1回を含む総所要。1名あたり約3.6分）

## 2026-08-30 — 全ページへAI開示ブロックを導入＋コロフォン新設（other）

- **種別 / 範囲**：サイト全ページに「出典 — 美術館・アーカイブ・専門資料（このページの §SRC に個別記載）/ 本文執筆 — AI / 構成・編集 — 写真の座標 管理人」の3行＋短縮版を挿入。あわせて `/colophon` · `/en/colophon` を新設。対象は777ページ（写真家JA305・EN321、国別JA/EN各62、年代JA/EN各11、運動JA35・EN66、ルート/en計9のうちシム・除外を引いた実数）。対象外はリダイレクトシム105枚・`design/`2枚・`cards-archive.html`・Search Console確認ファイル・コロフォン本体2枚。
- **挿入位置**：最後の `</main>` の直前（無ければ `<footer` の直前）。写真家ページでは §SRC セクションの直後、国別・年代・運動では最終セクション（§PH）の直後にあたる。年代ページはHTMLが1行にミニファイされているため、アンカー行の行頭インデントまで戻って差し込む実装にした。
- **手作業点（3）**：①Chrome拡張が未接続でパイロットの実機レンダリング確認ができず、目視OKは Daisuke 待ち（ブロックは冪等なので調整は `--all` 1本で全ページへ反映できる）。②`/colophon` を拡張子なしで解決させるため、`colophon.html` ではなくディレクトリ+`index.html` を選択（GitHub Pages の拡張子なし解決に依存しない形）。③フッターにコロフォンリンクを持たないページが286枚あることを実測で発見し、標準形（`プライバシー · コロフォン`）へ揃えた。「ブロックからコロフォンへリンクしない」方針はフッターのリンクが全ページにある前提だったため。
- **bug（2）**：①生成スクリプトへの `import` 自動挿入が2ファイルで複数行 import の途中に入り SyntaxError（`build_photographers_en.py` / `generate_country_pages_en.py`。閉じ括弧の後へ移動して解消）。②配線確認のために `build_photographers_en.py` / `generate_country_pages.py` / `generate_country_pages_en.py` を実走させたところ、開示ブロックとは無関係な既存の再生成ドリフト（EN本文の差し替え・`pc-body__tag` の変更・`head__lang` CSS更新）を3枚に巻き込んだ。HEADへ戻して意図した2種の変更だけ再適用。**教訓＝配線確認で生成スクリプトを追跡ページに対して実走させない**（`--dry-run` か関数の単体確認で足りる）。
- **リンク整備**：`href="#"` の死んだコロフォンリンク JA15枚・EN13枚、`/en/colophon.html`（形が違う）1枚を修正。EN全ページの参照先を `/colophon`（JA）から `/en/colophon` へ統一。最終的に JA390枚が `/colophon`、EN388枚が `/en/colophon` を指し、死んだリンク0。
- **仕組み化**：`scripts/ai_disclosure.py`（正本）+ `scripts/inject_ai_disclosure.py`（冪等な全ページ適用）。生成5本（`build_photographers_en.py` / `generate_country_pages.py` / `generate_country_pages_en.py` / `build_taxonomy_en.py` / `build_archive_en.py`）が書き込み直前に `ensure()` を呼ぶよう配線。新規JA写真家ページは参照実装 `ansel-adams.html` のコピーで自動的に入る。`preflight.py` に `check_ai_disclosure()` を追加（ブロックの有無・文面一致・フッターのコロフォンリンク・コロフォン2枚の実在をHARD FAIL）。実際に文面を1文字変えて FAIL することを実測確認。
- **検証**：変更HTML 778枚の全件について、ブロックを外し・コロフォンリンクの変更を戻すと **HEAD とバイト単位で完全一致**（差分ゼロ）。`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0。マーカーは全777枚で各1組。`ensure()` の冪等性・JA↔EN相互変換の可逆性も単体で確認。`git add` は新規ファイル5点（コロフォン2・スクリプト3）のみ、commit / push / stash / checkout なし（`checkout HEAD --` はドリフト巻き込みの復旧に3枚使用）。
- **未確認**：`/colophon` · `/en/colophon` の本番200応答（push後に要確認）。sitemap は778 URLへ更新済みだが、`lastmod` は git コミット日基準なので**このコミット後にもう一度 `generate_sitemap.py` を回す**と777枚が当日日付になる。
- **wall-time**：（Daisuke記入）

## 2026-08-30 — 0830写真家12名 update パイロット（alec-soth / PHASE 1）

- **種別 / 範囲**：updateパイロット / 1slug（`alec-soth`）。0830素材の日英本文・description・keywords・thesis・§REL・出典・作品リンクを反映。残り11slugは未着手。既存JA §REF 4リンクを原文のままcarry-forwardし、旧JA §RELのWilliam Eggleston 1項目を和集合として復元。最終§REF href集合はJA/ENとも10件で完全一致、§RELはJA/ENとも11件・全件リンク、repo実在確認で切れ0・張り忘れ0。
- **engine / 正本移行**：裸`rev`と`audit-change`のunwrap・CSS除去をimporterへ追加し、誤爆ガードの回帰テストを追加。素材のreview class tokenはJA/EN各73→適用後0、review CSS ruleも各5→0。EN builderのColophon言語URL分岐とpreflight HARDガードを追加（重複ブランド副題行の空白除去も一度入れたが、依頼外のengine変更で全ENページの再生成結果に影響するため revert し、engine変更は①rev/audit-change ②Colophon言語URL ③preflightガードの3点に確定）。非公開stage4レイヤーの後勝ちを検出し、完成したbaseを標準28キー（欠落0、`jsonld`・`thesis_label`実値あり）へそろえてから`alec-soth.html`だけをstage4から削除。base pages 307→308、stage4 pages 12→11、各変更キーは`alec-soth.html`のみ、`_meta`不変・stage4他11キー不変。削除前後の生成結果は110,353 bytes・SHA-256一致。
- **フィデリティ**：JA本文589→12,964字 / EN本文1,255→31,715字、unique出典はJA/ENとも4→55、sup-refはJA/ENとも7→102、§RELはJA4→11（リンク4→11）/ EN4→11（リンク4→11）、作品リンクはJA/ENとも3→8、bytesはJA43,722→108,471 / EN45,046→110,353。Amazon検索URLはJA/ENとも0→0。dangling sup-ref 0。
- **既存値 / 不可視要素**：Years 1969–、Country JA=アメリカ / EN=United States、Movement JA=ドキュメンタリー / EN=Documentary、Period 2000—2010sはbackup一致。hero眉の分類語は一致し、index番号のみbackupの旧119から`card-data.json`正本 idx=289へ是正。JSON-LDキー減少0（JA Personは`nationality`追加、EN WebPage / WebSite / Person / Countryは全キー維持し、BreadcrumbList / ListItemを追加）。GA 2、canonical 1、hreflang 3、og:image JA0 / EN1はbackup比不変。JSON-LD scriptはJA1→1 / EN1→2。div/section開閉はJA134/134・9/9、EN246/246・9/9。フッターはJA=`/colophon`、EN=`/en/colophon`。
- **配線 / 検証 / 面**：検索runtime解決形はJA/EN各1、他slug焼き込み0。EN builder通常dry-runは`Would write 1 page(s)`・SKIPPED 0。`check_en_entry.py alec-soth` / `check_new_photographer.py --slug alec-soth` / `check_content_loss.py` / `preflight.py` / `git diff --check` / importer・builderテストはいずれもEXIT 0。preflight WARNはPHASE 0着手前15行→13行（増分-2、新規WARN 0）。素材24/24 SHA-256一致。禁止面・対象外写真家ページ差分0。backup JA/EN各1とspec 1は未追跡・未stage、git add / commit / push / stashなし。PHASE 1で停止。
- **wall-time**：（Daisuke記入）

## 2026-08-30 — 0830写真家12名 update バッチ完了（残り11slug / PHASE 2）

- **種別 / 範囲**：update 11名（`arata-dodo` / `boris-mikhailov` / `edward-burtynsky` / `fabian-marti` / `gabriel-orozco` / `gregory-crewdson` / `masashi-asada` / `rineke-dijkstra` / `taiji-matsue` / `thomas-struth` / `zanele-muholi`）。PHASE 1の`alec-soth`と合わせて対象12名を完了。JA HTML正本・EN正本JSON・builder生成ENへ0830素材の本文・description・keywords・thesis・§REL・出典・作品リンクを反映。対象外の`ansel-adams`のみ hero眉是正のため例外的に変更（下記）。
- **体制 / 中断**：Opus監督・Codex実装。Codex が PHASE 2 途中で利用上限に到達したため、残作業（taiji-matsue のEN正本リンク3件・AI開示ブロック11枚・§REL張り忘れ4件・EN §REL一言解説9件・og:image退行10枚・run-log）は Daisuke の指示で Opus が引き取って完了させた。
- **hero眉の是正（§14 C の例外・Daisuke指示）**：眉番号が`card-data.json`の idx とズレていたページを実測（全305ページ中282ページが一致＝サイト標準、ズレは9件のみ）。Daisuke判断で9件すべてを idx へ是正した。対象8名は118〜126（古いscaffoldの連番）→289/290/291/292/293/294/295/296/297、`alec-soth`は119→289（PHASE 1で実施）、対象外の`ansel-adams`は016→090。表記は3桁ゼロ埋め（実測: 全ページが3桁）。`ansel-adams`のEN再生成にあたり、EN正本の`keywords_html`が旧`page-keywords`形（日本語ラベル）のまま古く、素で再生成すると退行するため、shippedの`ph-keywords`形へ正本を同期してから生成。`ansel-adams`の最終差分はJA=眉1行のみ、EN=眉・`data-nosnippet`追加3箇所・サイドバーKeywords 5→6（本文6/サイドバー5という同一ページ内の非対称の解消）の13行に限定。
- **engine**：本バッチのengine変更は3点に確定。①importerの`REV_CLASS_PAT`へ裸`rev`と`audit-change`を追加（素材に裸`rev` 386トークン・`audit-change` 4トークンがあり、従来パターンはunwrapも残存検知もできず本番へ素通りする経路だった）。②`build_photographers_en.rebuild_footer`のColophon URLを`en/colophon/index.html`の実在で分岐（従来は`/colophon`固定で、再生成のたびにENページが`/en/colophon`から静かに巻き戻る経路だった）。③`preflight.check_ai_disclosure`へ言語とColophon URLの対応チェックをHARD FAILで追加（従来はリンクの有無しか見ておらず②を検知できなかった）。誤爆ガード（`review`/`revised`/`revisionist`/`ph-rev-*`）の回帰テストを追加。変更前後のbuilder出力比較で対象外25slugがColophon行以外 差分0。
- **正本移行（stage4）**：`data/photographers-en-stage4.json` が base より**後勝ち**でdeep mergeされる影の正本レイヤーであることを検出。CLAUDE.mdの正本マトリクスに載っておらず、マトリクスに従ってbaseを直しても静かに握り潰される経路だった。stage4の12キーは本バッチ対象11名＋`ihei-kimura.html`で、対象11名をno-loss条件（28キー・欠落0・`jsonld`と`thesis_label`実値あり・削除前後の生成SHA-256一致）を満たしてからbaseへ移行。base pages 307→318、stage4 pages 12→1。**`ihei-kimura.html`はstage4に残る**（対象外・新素材なしのため今回は移行しない。将来の update 時にbaseへ寄せるとstage4を空にできる）。
- **carry-forward**：旧JA §REFの手キュレーション外部リンク28件を`-backup.html`とのhref集合diffで検出し、原文のまま復元。旧JA §RELは旧∪新の和集合を維持し削除0、`ALLOW_REL_REDUCTION`・builder `--force`とも不使用。**最終的にJA §REF/出典のhref集合はEN と 12/12 で完全一致**。§RELで裸だった実在項目4件を`card-data.json`の日本語名からslug解決してJAでリンク化（`arata-dodo`→alec-soth / `boris-mikhailov`→alexander-rodchenko / `fabian-marti`→thomas-ruff / `zanele-muholi`→rineke-dijkstra。EN側は既にリンク済で変更不要）。EN §REL一言解説の未注入9件（6slug）はJA原文から英訳して正本`related_annotations`へ入れ、`--inject-html`で反映（`--rebuild`は国chip退行のため不使用）。旧EN出典3URL（`taiji-matsue`のART iT / Taro Nasu `/en/` locale / Tokyo Art Beat）は新JA/EN素材の双方で0件を実測し`intentional-replacements.json`へdeclared=`2026-08-30`で宣言。
- **og:image退行の是正**：stage4から移行した10slugのbaseエントリに`og.image` / `image:width` / `image:height` / `image:alt` / `og.locale` / `twitter.image`が欠けており、EN 10枚で`og:image` 4→0の退行が出ていた。各`-backup.html`から実値を取り出して正本へ復元し再生成（値は全件サイト共通の`https://eyescosmos.com/assets/ogp-default.png` 1200×630 / alt `Photo Coordinates` / `en_US`）。是正後は24面すべてで不可視要素の減少0。
- **フィデリティ**：

  | slug | JA本文字数 | EN本文字数 | unique出典 JA/EN | bytes JA / EN |
  |---|---:|---:|---:|---:|
  | alec-soth | 2,565→18,398 | 3,812→35,706 | 4→55 / 4→55 | 43,722→108,471 / 45,046→110,358 |
  | arata-dodo | 2,234→6,585 | 3,462→14,783 | 3→20 / 3→20 | 42,624→68,176 / 43,970→72,069 |
  | boris-mikhailov | 2,449→9,384 | 3,797→17,823 | 4→31 / 4→31 | 43,522→74,248 / 45,074→77,403 |
  | edward-burtynsky | 2,436→9,127 | 3,957→17,324 | 4→24 / 4→24 | 43,521→73,991 / 45,041→77,705 |
  | fabian-marti | 919→7,905 | 1,376→15,342 | 0→20 / 0→20 | 101,946→70,560 / 100,448→72,857 |
  | gabriel-orozco | 903→9,130 | 1,379→17,652 | 0→22 / 0→22 | 101,967→74,351 / 100,308→76,500 |
  | gregory-crewdson | 2,458→7,952 | 3,726→14,514 | 5→26 / 5→26 | 43,575→70,135 / 45,130→73,036 |
  | masashi-asada | 2,161→7,335 | 3,989→17,653 | 5→22 / 5→22 | 43,347→71,659 / 45,579→75,334 |
  | rineke-dijkstra | 2,504→15,316 | 3,650→29,163 | 5→38 / 5→38 | 43,785→95,188 / 45,108→95,534 |
  | taiji-matsue | 2,110→14,673 | 3,569→32,734 | 5→39 / 5→39 | 108,886→95,475 / 106,999→100,806 |
  | thomas-struth | 2,354→16,436 | 3,833→33,200 | 4→38 / 4→38 | 43,203→98,817 / 45,003→100,118 |
  | zanele-muholi | 2,539→8,384 | 3,579→15,468 | 5→23 / 5→23 | 43,834→70,850 / 44,559→73,634 |

- **bytes減少の説明**：減少したのは legacy inline `photographer-index` を持つ3名のみ。index分（JA 68,473 bytes / EN 66,425 bytes）を旧bytesから除いた値に対し、純増は`fabian-marti` JA +37,087 / EN +38,834、`gabriel-orozco` JA +40,857 / EN +42,617、`taiji-matsue` JA +55,062 / EN +60,232 で全6面が純増。他9名は素の純増。
- **構造 / 不可視要素**：24面すべてでJSON-LDキー減少0、GA `G-2VRTV8BZEJ` / canonical / hreflang / `og:image` / `twitter:image` / JSON-LD script数はbackup比で減少0、div / section開閉一致。rev / revision / audit-change の class トークン残存0、レビューCSS残存0、`prep-block`残存0、dangling sup-ref 0。AI開示マーカーは24面すべて各1組（JA 11枚は`inject_ai_disclosure.py --only`で個別注入。`--all`は未実行）。フッターはJA 12枚=`/colophon`、EN 12枚=`/en/colophon`。検索runtime解決形は24面各1、他slug焼き込み0。内部リンク（photographers / movements / countries / eras）は24面すべてrepo実在確認で切れ0。
- **`taiji-matsue`のoverrides.js**：`data/photographer-essay-overrides.js`に本バッチ対象で唯一エントリを持つ（`leadJa`/`leadEn`/`textJa`/`textEn`）。`build_archive_en.py`・`global-search.js`・`photographer-page.js`が読む旧経路で、変更するとarchive（禁止面）へ波及するため**本バッチでは変更していない**（0827/0829バッチも同様）。新本文は約14,673字で overrides の`textJa`（旧本文ベース・約2,000字規模）とは全面的に別物になっており、**アーカイブ側の解説と個別ページの本文が乖離した状態**。後日の同期要否はDaisuke判断。
- **検証 / 面**：`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0、EN builder通常dry-run 12/12 `Would write 1 page(s)`・SKIPPED 0。preflight WARNはベースライン15行→15行で、増分は`taiji-matsue`のJA/EN各1行（`data-nosnippet` JA 10→9・EN 9→8）のみ。これは`prep-block`（準備中プレースホルダ）2件が実コンテンツへ置換された§14 A の正当な減少で、失われた`data-nosnippet`要素が`prep-block`だけであることを実測確認済。`git diff --check`はEXIT 2だが、検出は builder が元から出す空白のみ行9件で、**既存EN写真家ページ321枚中297枚が同じ空白のみ行を持つ**サイト標準（Codexが一度入れた空白除去は依頼外のengine変更のため revert 済）。素材原本24/24 SHA-256一致。禁止面（card-data / cards-archive / archive / eras / countries / movements / design / styles / sitemap / robots / colophon）差分0。写真家ページの変更は対象12名＋`ansel-adams`のJA/EN計26枚のみ。backup 24枚とspecは未追跡・未stage、0829由来の未追跡backupは未操作。git add / commit / push / stashなし。
- **wall-time**：1時間51分（Daisuke実測。0830素材12名＝update12のPHASE 0＋0b＋PHASE 1＋PHASE 2＋監督の質問待ち時間を含む総所要。1名あたり約9.3分。Codexの利用上限到達による実装者交代と、engine/正本の経路バグ4件の是正を含む）

## 2026-08-31 — sitemap の掲載漏れ2名を是正＋lastmod 更新（軽量）

- **種別 / 範囲**：other / `sitemap.xml`・`sitemap-full.xml` のみ。コンテンツ・本文・構造の変更なし。commit `f57ea08cc`。
- **発端**：0830バッチ（`4f8fa29aa`）push 後の IndexNow が対象26枚のうち22枚しか送れなかった。`indexnow_submit.py` は sitemap に無いURLを落とす仕様のため、掲載漏れが露見した。
- **是正**：`fabian-marti` / `gabriel-orozco` の JA/EN 計4URLを追加（778→782）。この2名は 2026-08-04 時点では `noindex` 指定があり**非掲載で正しかった**（当時 Daisuke 確認済）が、0830バッチで本文が入り `index, follow` へ変わったため掲載対象になった。sitemap 側が追随していなかった。
- **lastmod**：22件を実コミット日へ更新。**全782件について git コミット日との一致を検算し不一致0**。これにより run-log に残っていた「AI開示ブロック導入コミット後に `generate_sitemap.py` を回す必要がある」という持ち越しも解消した（実際に古かったのは22件のみで、777件が動くという当初の見積もりは過大だった）。
- **調査で判明したこと（対応不要）**：`en/photographers/jp-*.html` 16件の非掲載は**正しい**。実体は 750〜858 bytes の `noindex, follow` リダイレクトシムで、canonical は各 romaji ページを指す。JA 側の `photographers/jp-*.html` は**元から全件掲載済み**で、未掲載に見えたのは **sitemap のパーセントエンコードを `urllib.parse.unquote` せずに突き合わせた集計ミス**（`reference_sitemap_generator_pitfalls.md` が警告している罠を監督自身が踏んだ。最初の報告「未掲載19件」は誤りで、正しくは4件）。
- **膨張ガードの実効性**：`.claude/worktrees/` の3 worktree（計388MB）は**まだ残存**しているが、2026-08-04 に入れたドットディレクトリ除外が効き、混入0。`-backup*.html` / `new-design/` / `templates/` の混入も0。追加4・削除0で、URL数の変動は想定どおり。
- **検証**：`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0（pre-pushフックでも通過）。`sitemap.xml` と `sitemap-full.xml` は同一内容。4URLの本番200確認後、IndexNow へ `--urls` で送信し HTTP 200 受理。
- **wall-time**：（Daisuke記入）

### 2026-08-31 — カード解説文3件の文体是正（taiji-matsue / fabian-marti / gabriel-orozco・other）
- **背景**：0830素材12名 update バッチはカード面が禁止面のため触っていなかった。実測で12名中9名は現行文面で問題なし、残る3名だけが旧文面（松江＝生年カッコ書き＋3文、マルティ／オロスコ＝旧スタブ文）だった。
- **やったこと**：`archive.html` のカード解説3件を、同バッチの他9名と同じ形（1文・生年なし・名前始まり）へ差し替え。新文面は各 `photographers/<slug>.html` の meta description と thesis からの要約で、新規調査・追記なし。`data/photographer-essay-overrides.js` の `taiji-matsue` は `leadJa` / `leadEn` を更新（`textJa` / `textEn` は死にデータのため不変）。`en/archive.html` は `python3 scripts/build_archive_en.py` で再生成。
- **差分範囲**：当初 `archive.html` / `en/archive.html` / `overrides.js` の3ファイルに限定して作業したが、**これは誤り**だった。Daisuke の運用ルール「カードを追加するときはアーカイブからコピーする」が指すコピー元は `cards-archive.html` / `card-data.json`（CLAUDE.md 禁止事項8）であり、`archive.html` はそれとは別の並列コピー（`generate_archive_pages.py` のガード文＝「現行アーカイブの正本は archive.html（直接編集）」）。3ファイルだけ直した段階では**コピー元が旧文面のまま**で、以後のカード追加で旧文面が拡散する状態だった。指摘を受けて `cards-archive.html` / `card-data.json` も同文面へ更新し、3面（archive / cards-archive / card-data）を一致させた。
- **教訓（スコープ確認の言い回し）**：スコープを問うときに「正本」という抽象語を使ったため、「あなたがコピー元にしているファイル」という実務上の意味が伝わらず、誤った選択を招いた。**面の名前とその面が実際に何に読まれるかを具体名で提示すること**。
- **カード文面の伝播経路（実測）**：①トップページの検索・フィルタ結果は `cards-archive.html` を fetch して描画（`index.html:3097` / `:3174`。`card-data.json` の `ledeJa` は取得失敗時のフォールバック `index.html:3291`）。②国別・年代ページはビルド時に `card-data.json` の `ledeJa` を焼き込む（`generate_country_pages.py:107` / `add_missing_era_cards.py:107`）。③`archive.html` はどこからも生成されない直接編集面。国別ページ本体の `fetch('/card-data.json')` はサイドバー検索用で lede を読まない。
- **従属面への展開（同日・第2フェーズ）**：`countries/japan.html` · `switzerland.html` · `mexico.html`、`eras/1990.html` · `eras/2000.html`、`movements/スティルライフ.html` と各EN版の計12ファイルを正本へ揃えた。JAは `card-data.json` の `ledeJa`、ENは `en/archive.html` のカード lede が実効ソース（`build_taxonomy_en.py` は `load_en_archive_cards()` で `en/archive.html` から取り、`FALLBACK_LEDE_EN` に3名は不在。`generate_country_pages_en.py` も EN カードを `en/archive.html` から取る）。`data/taxonomy-en-content.json` にも旧文面が残るが、`sections/Photographers` は `build_taxonomy_en.py:1545` の `skip_keys` に入っていて描画されない休眠データのため未更新。
- **bug 3件目（生成スクリプトのコロフォン退行）— 実測で発見**：スコープ付き再生成を試したところ、`generate_country_pages_en.py --country switzerland` が footer の `<a href="/en/colophon">Colophon</a>` を**削除**した。原因は 2026-08-30 のコロフォン新設に生成側テンプレが未追随。同型を `generate_country_pages.py`（JA・コロフォンリンク欠落）と `build_taxonomy_en.py`（`translate_footer()` が `>コロフォン<` の**文字だけ**訳し `href="/colophon"` を残す＝ENページからJAコロフォンへリンク）でも確認。3本とも是正した。**preflight が推奨している再生成コマンド自体が退行を起こす状態だった**ため、この修正なしにこれらのページは再生成できない。
- **再生成の副次差分（監査済み・全て正本へのドリフト是正）**：カード集合・footer・name/meta/channel は全12ファイルで無変化。lede は計41件が更新され、うち14件が今回の対象、残りは 0830 バッチ以降 EN taxonomy/country が再生成されていなかった持ち越し分。加えて**タグ3件**が動いた — `gabriel-orozco`（JA/EN国別: コンセプチュアル→スティルライフ）と `diana-scheunemann`（countries/switzerland.html: コンセプチュアルアート→インティメイト・ライフ）。いずれも `card-data.json` / `archive.html` が既に持っていた値で、古い国別ページ側のドリフトが是正されたもの。**`diana-scheunemann` は依頼対象外の写真家**なので、この1件は要確認事項として残す。
- **preflight WARN 6件（EN country ×3 / EN eras ×2 / EN movement ×1）の判定**：**真陽性ではない**。根拠は憶測ではなく実測の順序で確定した ——①推奨コマンドを実際に実行し、いまディスク上のファイルは生成物そのもの、②それでも WARN が消えない＝生成物との乖離を見ているのではない、③判定コード（`preflight.py:698-704` 他）は「EN HTML が変わったのに `data/country-pages.json` / `data/taxonomy-en-content.json` の該当エントリが変わっていない」だけで発火する、④`data/country-pages.json` のエントリは `slug/codes/nameJa/nameEn/lead/updated` のみで**カード lede を持たない**。つまりこの WARN は編集で満たすことが原理的にできない。**ただし 2026-08-31 の `[EN archive]` WARN は真陽性だった**（`card-data.json` を正しく指していた）。WARN の指す正本が当該変更を実際に保持しているかを毎回確認すること。
- **bug 2件（いずれも既存スクリプトの陳腐化。今回の作業で踏んで是正）**：
  1. `build_archive_en.py` の chrome 置換表が `<a href="#">コロフォン</a>` を要求しており、2026-08-30 のコロフォン新設で `/colophon` へ変わった archive.html に一致せず **SystemExit で再生成不能**になっていた。置換表を実文字列へ更新。
  2. 同スクリプトの `build_movement_slug_map()` が `url=https://eyescosmos.github.io/en/movements/...` を決め打ちしており、2026-08-27 の独自ドメイン移行後の `eyescosmos.com` スタブ に一致せず**マップが空**になっていた。この状態で再生成すると en/archive.html の運動リンクが `/en/movements/ピクトリアリズム.html` 等の日本語ファイル名（リダイレクトシム）へ退行する。正規表現を `(?:com|github\.io)` へ一般化して是正（マップ31件を復元）。
- **判明したこと（対応不要・要記憶）**：`parse_overrides_lead_en()` は `leadEn:`（無クォートキー）だけを拾う。`overrides.js` は末尾34件が `"leadEn":`（クォートキー）の JSON 形式で書かれており、**この34件の `leadEn` はビルダーに読まれない**。`taiji-matsue` はこの34件側なので、今回の `leadEn` 更新は en/archive.html の表示には効いていない。EN カード文面の実効的な出所は `en/photographers/<slug>.html` の冒頭段落（EN正本）で、これは他9名（alec-soth 等）と同じ経路。
- **副次差分**：再生成により en/archive.html の lede が計19件更新された。うち3件が今回の対象で、**残り16件は 0830 バッチ以降 en/archive.html が再生成されていなかったことによる持ち越し分**（Alec Soth / Rineke Dijkstra / Thomas Struth / Zanele Muholi 等）。いずれも現行 EN 正本ページの冒頭段落そのままで、新規の評価・調査は入っていない。
- **検証**：`check_content_loss.py` EXIT 0 / `preflight.py` EXIT 0。差分7ファイル（`archive.html` / `cards-archive.html` / `card-data.json` / `en/archive.html` / `overrides.js` / `scripts/build_archive_en.py` / `docs/importer-run-log.md`）、`photographers/` · `en/photographers/` の差分0、未追跡0。`card-data.json` は生テキスト置換で3行のみ変更（indent再整形の巻き込みなし）。カード枚数は archive 336 / cards-archive 335 / card-data 305+31 で変化なし。3面の文面一致を機械照合し ALL MATCH。なお3ファイル段階では preflight が `[EN archive] 生成物を直接編集した疑い（正本は card-data.json）` を WARN していた。**これはスコープ誤りの正しい早期シグナルだった**が、当時は「card-data.json 据え置き方針による誤検知」と誤って処理した。card-data.json を更新した現在この WARN は消えている。**この WARN を誤検知として片付けない**。
- **wall-time**：（Daisuke記入）

## 2026-08-31 — 写真家ページの生没年バックフィル（JA/EN 182名・全件完了）

- **種別 / 範囲**：other（表示メタ＋正本是正）/ JA写真家173枚・EN写真家181枚・`data/photographers-en-content.json`・`scripts/build_photographers_en.py` ＝計356ファイル（＋本ログ）。**本文・出典・§REL本文の変更なし**（`check_content_loss.py` OK で実証）。未commit。
- **依頼**：ヒーロー（名前の下）とデータ欄に生没年を出す。引き継ぎメモ `handoff-years-backfill.md`（対象184名）を起点に、最終的に Daisuke の指示で**保留を作らず全件**実施した。
- **結果**：**182 slug すべてで JA 3ヶ所・EN 3ヶ所が目標値と一致（不一致0）**。値は全件エンダッシュ U+2013。

### 実測で覆した引き継ぎメモの前提3件
1. **表示は2ヶ所ではなく3ヶ所**。`ph-hero__years` / `<dt>Years</dt><dd>` に加えサイドバーの `ph-side-meta-key">Years` がある。
2. **worklist の `NO-EN` 18件は誤り**。`jp-*` のJAページは `data/photographers-en-classification.json` の `jp_slug_mapping` 経由で**ローマ字名のENページ**を出力する（`jp-横山松三郎` → `yokoyama-matsusaburo.html`）。`en/photographers/jp-*.html` は784バイト前後のリダイレクトシム（差分0を確認）。ビルダーの `--slug` には**JAスラッグ**を渡す（`--slug yokoyama-matsusaburo` は "JA source missing, skipped"）。
3. **正しい値の多くは EN正本JSON の `years` に既にあった**。184名中152名で worklist の `proposed`（ページのJSON-LD由来）と一致。

### EN経路の性質（実測・今後の作業の前提になる）
EN写真家ビルダーは**冪等**（JA無変更で再生成するとバイト一致）。かつ EN の years 3ヶ所は **JA HTML からそのまま引き継がれる**（`rebuild_hero` が years span を温存）。JSON の `years` は JSON-LD の birth/deathDate 生成にのみ使う。よって「JAを直す→`--slug` で再生成」で JA/EN が揃う。

### 事実の裏取りが要った9名（一次情報で確定）
| slug | 確定値 | 根拠 |
|---|---|---|
| robert-adams | 1937– | Fraenkel Gallery（2026年も新刊 *Contact*・活動中） |
| joel-meyerowitz | 1938– | joelmeyerowitz.com / ICP（存命） |
| hiromi-tsuchida | 1939– | ふげん社 2025年8月個展 / FUJIFILM SQUARE |
| norihiko-matsumoto | 1936– | artplatform.go.jp/artists/A6551（生1936・没年記載なし） |
| kaoru-izima | **1954–** | artplatform.go.jp/ja/artists/A2287（1954-5-19）。**ページのJSON-LD `birthDate` が 1965 で誤りだったので併せて是正** |
| pertti-kekarainen | **1965–2021** | Wikidata Q43132407（没2021-07-18・出典 Helsingin Sanomat）。EN正本JSONの `1965–` を是正 |
| becher | **1931–2007 / 1934–2015** | Aperture / artnet / Bloomberg / RIBAJ。**JA HTML の `1934–2022` はヒラ・ベッヒャーの没年の誤り**。EN正本JSONは元から正しかった |
| adam-broomberg-oliver-chanarin | 1970– / 1971– | Tate |
| sabine-bitter-helmut-weber | 1993– | 当該ページ本文§01＋SFU（1993年から共同制作） |

- **コレクティブの表記規則**：サイトの既存先例に合わせた。**個人名デュオは両者を `/` 併記**（`becher` / `martin-polak-lukas-jasansky` / `adam-broomberg-oliver-chanarin`）、**団体名は結成年**（G.R.A.M. `1987–` が先例。`collectif-fact` `2000–`＝ページのJSON-LDと本文「2000年代初頭」に一致、`useful-photography` `2000–`＝出典\*21 Leiden University、`sabine-bitter-helmut-weber` `1993–`）。JSON-LD は `@type: Person` のまま結成年を `birthDate` に入れるのが既存慣習（`collectif-fact` / `useful-photography` が先例）。
- **`multiplicity` だけ `1990s–` で据え置き**。結成年が出典で確定しない（Viafarini は1995年の展覧会とだけ記し「mid-1990s の議論から生まれた」、IFFR は2000年設立とする）。**単一年をでっち上げないための意図的な判断**で、3ヶ所は既に一貫している。

### 退行を作らないために正本／ビルダー側を直した3件
1. **`hiroshi-sugimoto`**：EN正本JSONの `sections` に「Related photographers and movements」が**旧マークアップのまま5番目の要素として残存**しており、再生成すると番号付き `§ 05` の重複Relatedが増え、さらに `keywords_html` が旧 `page-keywords` 形式のためデザインが巻き戻っていた。**最初は正本JSONから当該セクションを削除しようとしたが、`preflight` の `check_content_loss_guard()` がセクション数減少を HARD FAIL で正しくブロックした**（`intentional-replacements.json` の宣言機構は設計上 URL 消失専用で、section数には使えないと docstring に明記されている）。→ **正本は HEAD のまま復元し、ビルダー `build_sections_and_toc()` 側で「Related photographers で始まる正本セクションは番号・TOC・`sec_id` 算出の前に除外」する形に変更**。`keywords_html` のみ現行 `ph-keywords` 形式へ更新。結果、セクションは `§ WORKS / § 01〜04 / § REL / § REF / § SRC` となりJAおよび全ENページと一致。
2. **`francois-kollar`**：再生成で Country が `Slovakia` → `スロバキア` へ和訳戻り。原因は **`COUNTRY_JA_TO_EN` の項目不足**（29件）。リンクの無い平文の国名はこの辞書でしか訳されない。→ 実測で不足していた9件（スロバキア/リトアニア/ルクセンブルク/東ドイツ/ケニア/モロッコ/レバノン/アルゼンチン/フィンランド。EN名はリポジトリ内の既存ENページの表示実測値）を追加。
3. **副産物の是正3件**：`elina-brotherus` の EN Country `フィンランド`→`Finland`、および **HEAD時点から既にENページに日本語が出ていた既存バグ** `yto-barrada`（`モロッコ`→`Morocco`）と `amalia-ulman`（`アルゼンチン`→`Argentina`）。作業後、全ENページで上記9国名の日本語残存は**0件**。

### JSON-LD の是正2件（preflightのガードが検知）
- `eikoh-hosoe`：表示を `1933–2024` にした結果、**`deathDate` キー欠落**を JSON-LD 日付ガードが HARD FAIL で検知。JA HTML と EN正本JSONの `jsonld`（明示配列があり `years` を上書きする）双方へ `deathDate: "2024"` を追加。
- `sabine-bitter-helmut-weber`：`1993–` を入れた結果 `birthDate` 欠落を検知。JA/EN 双方へ `birthDate: "1993"` を追加。
- **どちらもガードが設計どおり機能した実例**。表示だけ直して JSON-LD を放置する事故を機械的に防いでいる。

### 特例2件
- `kenta-cobayashi`：hero に years span が存在しなかったため新規追加（dt/dd と side-meta は元から `1992–`）。
- `jp-植田正治` の出力先 `shoji-ueda.html` は `HAND_MAINTAINED_EN` 登録済で再生成が拒否されるため、EN HTML を手編集（この1件のみEN直接編集を承認）。

### 想定内ノイズ
EN 21ファイルで `data-nosnippet` 属性が63行追加（`head__mobile-search` / `ph-side-search` / `ph-search-suggestions`）。既存ページ側の欠落をビルダーが是正したもので CLAUDE.md が必須としている属性。`hiroshi-sugimoto` のサイドバーKeywordsが複数行→1行へ整形されたが、チップの中身はバイト一致で、**1行形式はサイト多数派**（EN写真家ページ実測で1行212枚 / 複数行93枚）。

### preflight WARN の急増は偽陽性（重要・再発する）
HEAD 22件 → 184件。増分はすべて `check_en_direct_edit()` の「EN HTMLが変わったのにJSONが変わっていない＝手編集の疑い」。この判定は **JA HTML起因でEN HTMLが正当に変わる経路をモデル化していない**（コードを読んで確認）。実体を見る HARD 版 `check_en_changed_slug_closure()`（EN HTML vs JSON の整合）は全slugで不発火。**JA起点でENを一括再生成する作業のたびに同じWARNが出る**ので、判定に `ja_changed` を加えるかは別途検討。

### 検証
`check_content_loss.py` OK / `preflight.py` OK（FAIL 0）。**182 slug の JA 3ヶ所・EN 3ヶ所とも一致（不一致0）**。ビルダー変更の非波及を、Relatedセクションを持たないENページ10枚の再生成バイト一致で実証。末尾改行差分0（Codexの一括編集が足した末尾LFを HEAD 基準で55ファイル分戻した）。`en/photographers/jp-*.html` シム18件の差分0。`-backup.html` / `.claude/worktrees/` / `card-data.json` / `cards-archive.html` / `archive.html` の混入0。staged 0、未追跡284件は未操作。

### 未了 / 持ち越し
`multiplicity` の結成年（出典が割れており据え置き）。`card-data.json` の `metaJa` / `hintText` との突き合わせ（カードの `ledeJa` は方針どおり不可侵）。`check_en_direct_edit()` の偽陽性対応。

### 体制
監督 Opus / 実装 Codex。**Codex が停止条件で6回止め、いずれも真の問題を検出した**（TSVの重複行・`NO-EN` フラグの誤り・`kenta-cobayashi` の欠損span／退行4件／EN正本の明示 `jsonld` が `years` を上書きしない件／sugimoto整形差分／自身のJSON誤挿入の自己申告）。監督側は一次情報の裏取り・退行判定・根本原因特定・JSONの復旧を担当。

- **wall-time**：（Daisuke記入）

## 2026-09-01 — 生没年の区切りをエンダッシュへ統一（22名）＋川田喜久治の誤没年を除去

- **種別 / 範囲**：other（表示メタ）/ JA22枚・EN22枚・`data/photographers-en-content.json` ＝45ファイル。コミット `d0b01d75e`。本文の変更なし。
- **区切りの統一**：22ページが ASCIIハイフン（`1821-1882`）でサイト標準のエンダッシュ U+2013 から外れていた。JA表示3ヶ所を正規化しEN再生成。**年の数字は変更していない**。`annie-leibovitz` / `lee-miller` は `HAND_MAINTAINED_EN` のため EN 手編集。EN正本JSON の `years` は22件とも元からエンダッシュ形で正しく未変更。作業後、全写真家ページで ASCIIハイフン残存 **0件**。
- **★`kikuji-kawada`＝存命の写真家を故人と表示していた**：`Years 1933-2021` / JSON-LD `deathDate: 2021` は誤り。**当該ページの本文自身が「京都市京セラ美術館の2024年展は、1933年生まれの川田が現在まで制作を継続し」と書いて矛盾していた**。外部確認＝Japan House London「KYOTOGRAPHIE: Kawada Kikuji x Iwane Ai」2026-06-03〜10-18 が `Kawada Kikuji (b. 1933)` 表記、東京都写真美術館 30周年記念展（2025-10〜2026-01）に出品。→ `1933–` へ是正し JA HTML と EN正本JSONの埋め込み `jsonld` から `deathDate` を削除。**EN正本JSON の `years` は元から `1933–` で正しく、誤っていたのは HTML 表示と JSON-LD だけだった**（0831バッチの `becher` と同じ構図＝正本とHTMLの食い違いは実在する）。
- **没年の総点検**：`deathDate` を持つ全ページで「没年より後の展覧会・活動の記述」を機械検出したところ16件ヒットしたが、**15件は没後の回顧展で正常**（`capa` の2026年回顧展など）。真の問題は `kikuji-kawada` 1件のみだった。
- **ガード迂回（事前報告済み）**：誤った `deathDate` の削除を `check_jsonld_person_key_regression()` が HARD FAIL で正しく検知したため、設計どおりの解除手段 `ALLOW_JSONLD_PERSON_KEY_LOSS=kikuji-kawada` で WARN へ落として push。**この1 slug 限定・一度きり**（push後はベースラインが進むので次回から不要）。
- **検証**：`check_content_loss.py` OK / `preflight.py` OK。22 slug の JA・EN 3ヶ所一致（不一致0）、全件 U+2013 をコードポイントで実測。禁止面（card-data / cards-archive / archive / `jp-*`シム / backup / worktrees）差分0。末尾改行差分0（Codexの編集ツールが足した末尾LF 31件を HEAD 基準で除去）。
- **手順の教訓**：`git add -A <dir>` は**未追跡の `-backup.html` 284件を巻き込む**。`git diff --name-only -z | xargs -0 git add --` で追跡済み変更のみを stage すること（0831バッチで実際に踏んだ）。
- **持ち越し（タスク登録済み）**：`multiplicity` の結成年確定（出典が Viafarini 1995 / IFFR 2000 で割れており `1990s–` 据え置き）／`check_en_direct_edit()` の偽陽性162件の解消／`card-data.json` の `metaJa`・`hintText` との突き合わせ（`ledeJa` は不可侵）。
- **wall-time**：（Daisuke記入）

## 2026-09-01 — スティーグリッツ §01 の人名カナ是正＋ベルリン留学の順序補足（JA/EN）

- **種別 / 範囲**：other（本文1文）/ `photographers/stieglitz.html`・`en/photographers/stieglitz.html`・`data/photographer-essay-overrides.js` ＝3ファイル、各1行。本文の他部分・構造・出典・§REL は無変更。
- **発端**：「ページに実弟ジュリアス・スティーグリッツの情報が混在しているのでは」という指摘。**全サーフェスを調査した結果、混在は無かった**（`Julius` / `ジュリアス` / `ユリウス` / `Leopold` / `レオポルド` はリポジトリ全体で0件。ページ上の年号17個・所属機関・専門分野を総当たりしたが、ジュリアス固有の情報＝ベルリン大学PhD1889・ゲッティンゲン・シカゴ大学・米国化学会会長・スティーグリッツ転位はいずれも不在。`Chicago` の4箇所は全てシカゴ美術館）。**混在の修正は不要**と判定し、調査過程で見つかった別の2点だけを是正した。
- **是正1（人名カナ）**：`ヘルマン・ウォーゲル` → `ヘルマン・フォーゲル`。Hermann Wilhelm Vogel のドイツ語読み。リポジトリ内の `ウォーゲル` はこの2箇所のみで、作業後の残存0件。EN は元から `Hermann Wilhelm Vogel` で誤りなし。
- **是正2（順序の補足）**：旧「ベルリン工科大学で写真化学者…に師事し」は写真化学を最初から専攻したように読め、**ジュリアス（ベルリンで化学を学び1890年帰国）と経歴が重なって見える原因**でもあった。事実（1882年に機械工学の学生として入学 → 1883年にフォーゲルの講義で写真に出会う）の順序を補った。**1文を1文に置換**したので出典 `*1` の被覆範囲は変えていない。
- **★EN の経路がタスク指示と違っていた（実測で判明）**：タスクには「EN は正本JSONを直して `build_photographers_en.py --slug stieglitz` で再生成」と書いてあったが、**`stieglitz` は `HAND_MAINTAINED_EN` に登録済**で、`--dry-run` は `🛑 SKIPPED … HAND_MAINTAINED_EN（手書き維持・再生成禁止）` を返す。→ **EN は HTML を手編集するのが正**。**ガード迂回（`ALLOW_HAND_MAINTAINED_REBUILD`）は使っていない。**
- **★正本JSONにも同じ修正を入れた（巻き戻り防止）**：`data/photographers-en-content.json` の `pages['stieglitz.html'].sections[0].body_html` に**旧文が残っていた**ため、EN HTML と同じ文へ更新した（CLAUDE.md「事実修正を出力HTMLだけに入れない」）。これを怠ると、将来ガードを解除して再生成した瞬間に旧文へ戻る。**なお本ファイルの写真家エントリは `pages` の下にネストされている**（トップレベルは `_meta` / `pages` の2キーのみ、`pages` に318件）。トップレベルを見て「未登録」と誤判定しないこと。JSON は生テキスト置換で1件のみ差し替え、`json.loads` で構文を検証、末尾改行も不変。
- **バックアップ**：`photographers/stieglitz-backup.html` / `en/photographers/stieglitz-backup.html` を編集前に作成（spec の必須手順）。未追跡のまま stage しない。
- **検証**：`check_content_loss.py` ＝ 対象2ファイルの「本文の書き換え（消失ではない）」WARN のみ＝意図どおり。`preflight.py` ＝ `OK（決定論チェック全通過）`。`git diff --stat` は 3 files / 3 insertions / 3 deletions で対象外の巻き込み0。出典番号の `*10` 欠番 WARN は**編集前のバックアップと同一＝既存**で今回起因ではない。
- **wall-time**：（Daisuke記入）

## 2026-09-01 — カード枚数表示をベタ書きから自動生成へ（`scripts/sync_card_counts.py` 新設）

- **種別 / 範囲**：engine / 新規 `scripts/sync_card_counts.py`、`scripts/build_archive_en.py`、`scripts/add_photographer.py`、`scripts/preflight.py`、`archive.html`、`en/archive.html`、`cards-archive.html`、`index.html`、`en/index.html` ＝9ファイル（＋docs 2件）。カードの追加・削除はしていない。
- **発端**：「archive の『285 photographers〜』は追加のたびに更新されているのか」という Daisuke の質問。手動更新案と自動生成案を提示し、**自動生成案を選択**（「これから更新するごとに増えるように」）。
- **実測したズレ**：正本 `card-data.json` は写真家305 / 運動31 / 合計336。archive.html の実カード数（`data-type=` 出現数）も 305 / 31 で一致。一方**表示は 316 / 285 / 283 の3種類が併存**し、9箇所（5ファイル）がズレていた。
- **★バグ3件（いずれも実測で確認）**：
  1. **結果バーの分母がベタ書き**（`... / 316`）で JS は分子しか更新しない。
  2. **初期表示時に `applyFilters()` が呼ばれない**（呼び出しが全てユーザー操作のイベント内）。→ この2つの組み合わせで、読み込み直後は「316 / 316」、一度フィルターを押して「すべて」に戻すと分子だけ実数になり **「336 / 316」という壊れた表示**になっていた。分母を `<span id="total-count">` に出し、IIFE 末尾で `applyFilters()` を1回呼ぶよう是正。
  3. **`build_archive_en.py` に 316 / 285 がベタ書き**（`JA_DESC` の description 3ペア＋結果バーの置換ペア）。**HTML だけ直して再生成すると巻き戻る**状態だった。数字非依存の正規表現（`JA_DESC_RE` / `chrome_re`）へ移し、マッチ数が期待と違えば `SystemExit` で止める。
- **設計**：置換は数字ベタ打ちの検索置換ではなく正規表現（9規則・期待マッチ数つき＝サイレント no-op を作らない）。**検算つき**で、`card-data.json` と `archive.html` の実カード数が食い違ったら**何も書かずに exit 2**（カード同期の破損を枚数書き換えで隠さない）。結果バーの正規表現は**旧形（裸数字の分母）にもマッチして新形へ正規化**するので移行が1回で済む。
- **配線**：`add_photographer.py` の `--apply-surfaces` 完了直後に `sync_card_counts()` を実行（2つの呼び出し経路の両方）。手貼り運用向けに末尾ランブックと手作業チェックリストにも案内を追記。
- **ガード**：`preflight.py` に `check_card_counts()` を追加（**HARD FAIL**・復旧コマンド提示）。規則は `sync_card_counts.py` を import して共有＝二重管理にしない。カード数不一致時は正しい表示値を決められないので枚数検査を WARN でスキップする。
- **検証**：`sync_card_counts.py --check` グリーン。**故障注入**＝archive.html の hero を 305→299 に壊して `preflight.py` が `── FAIL（push をブロック）──` になることを実証し、復旧コマンド1本で復元。**`build_archive_en.py` を再実行して en/archive.html が byte 完全一致**（＝巻き戻りなし・ビルダーとHTMLが完全一致）。`check_content_loss.py` OK / `preflight.py` OK。`git status --short` に `.claude/worktrees/`・`-backup.html`・未追跡の巻き込み 0。
- **★併せて是正＝`cards-archive.html` に `kenta-cobayashi` のカードが無かった**（写真家304枚 / `archive.html` と `card-data.json` は305）。作業中に検算で発見した既存ドリフト。`archive.html` にある当該カード（`add_photographer.py` が挿入した実体そのもの）を、**同じ並び位置**（`daisuke-yokota` の直後 / `nicephore-niepce` の直前）へ丸ごと挿入した。挿入後 **3面とも 336 枚**、`archive.html` と `cards-archive.html` の**カード集合が完全一致**。
  - **並び順ドリフト18箇所は据え置き**：`archive.html` と `cards-archive.html` は idx 287 以降で並びが食い違う。**挿入前後で18箇所のまま不変**＝今回起因ではない既存ドリフトなので、並べ替えは行っていない（大差分になるため別案件）。
  - `cards-archive.html` のカード形式は多数派が `data-country` / `data-nosnippet` なしの整形済み（324/335）だが、**`add_photographer.py` が挿入する形（＝残り11枚と同じ）に合わせた**。ツールが今後入れる形と一致させるため。
- **既知WARN**：`[EN archive] 生成物 en/archive.html を直接編集した疑い` が出るが、この判定は「en/archive.html が変わり card-data.json が変わっていない」だけを見るヒューリスティック。今回の変更は archive.html 由来の chrome 変更で、**ビルダー再実行と byte 完全一致**であることを実測済み＝偽陽性。
- **wall-time**：（Daisuke記入）

## 2026-09-01 — G.R.A.M. の日本語カードのリード文が「G.R.」4文字だった欠損を是正

- **種別 / 範囲**：other（カード表示）/ `card-data.json` ＋ JA カード4面（`archive.html`・`cards-archive.html`・`eras/1990.html`・`countries/austria.html`）＝5ファイル、各1行。
- **症状**：JA の `ledeJa` と4面の `pc-body__lede` がすべて **`G.R.` の4文字**。他の写真家は60〜150字。「G.R.A.M.」をピリオド区切りの文と誤認して切断した事故と思われる。**EN 3面（`en/archive.html`・`en/eras/1990.html`・`en/countries/austria.html`）は元から正常**なので触っていない。
- **対象面の確定**：`grep -rn 'photographers/g-r-a-m\.html"' --include='*.html'` の結果から、カード実体は上記4面のみと確認（`movements/*.html` には無し）。写真家ページ側の大量ヒットはサイドバー photographer-index の JSON でカードではないため対象外。`.claude/worktrees/` と `-backup.html` は除外。
- **新リード文（84字）**：`G.R.A.M.は1987年グラーツ結成のアーティスト集団。パパラッチ写真や議会写真など報道で定着した画像を自分たちの身体で再演し、「ニュースらしさ」の型を露わにする。` 正本ページの Abstract から抽出しつつカード用に短縮（メモリ `feedback-card-lede-policy` の方針）。**個人ではなく1987年グラーツ結成の集団**である点はページ §01 の本文（「1987年、グラーツでギュンター・ホラー＝シュスターら4人によって」）と `Years 1987–` で裏取り済み。
- **★84字にした理由（切り詰め規則の実測）**：カードHTMLの lede は **`ledeJa` の先頭85字＋`…`** という規則（`daguerre`/`talbot`/`fenton`/`beato`/`nadar`/`legray` の6件で「HTML本文85字・前方一致True」を確認）。**85字以内に収めれば `…` が付かず全文が表示される**ため、84字に調整した。305枚中102枚は同様に切れていない。
- **★並行タスクとのコンフリクト（実際に発生）**：同時に走っていたカード枚数自動生成タスクが先に push（`8e3db9ca2`）し、`archive.html`・`cards-archive.html` を同じく変更していた。preflight が `data-nosnippet 44→42` の WARN を出したのは**自分の編集ではなくローカルが origin/main より古かったため**。stash → `pull --rebase` → stash pop で解決（両ファイルとも auto-merge 成功、行が別のため衝突なし）。取り込み後に**双方の成果が共存**していることを確認（枚数表示 `305 PHOTOGRAPHERS · 31 MOVEMENTS · 336 TOTAL` と新リード文の両方）。**教訓：並行セッションがある間は編集前にも `git fetch` して WARN の原因を自分の差分と切り分ける。**
- **検証**：`sync_card_counts.py --check` OK（並行タスクの新ガード）/ `check_content_loss.py` OK（消失・書き換えなし）/ `preflight.py` OK（決定論チェック全通過・WARN 0）。`git diff --stat` は 5 files / 5 insertions / 5 deletions で対象外の巻き込み0。EN 3面は 177字のまま無変更。
- **wall-time**：（Daisuke記入）

## 2026-09-01 — multiplicity の結成年を1993年で確定（生没年バックフィルの残1件）

- **種別 / 範囲**：other（表示メタ）/ JA1枚・EN1枚・`data/photographers-en-content.json`。本文の変更なし。
- **経緯**：0831〜0901 のバックフィルで唯一 `1990s–` のまま据え置いた1件。出典が Viafarini 1995 / IFFR 2000 / 一部1993 で割れており、推測で単一年を作らない方針で保留していた。
- **決着＝1993年**。年を明記する出典が2系統そろい、対立説が反証できたため確定した。
  - **Stefano Boeri Architetti 公式バイオ（一次情報・創設者本人の事務所）**："In 1993, he founded *Multiplicity*, a research agency bringing together artists, photographers, and analysts to explore the relationship between geopolitics and urban planning."
  - **Domus**（独立した建築誌）も同旨："In 1993 he founded Multiplicity, a research agency that involves artists, photographers, analysts…"
  - **IFFR の2000年説（創設者6名を列挙）は棄却**。Viafarini が記録する《Multiplicity—Mappe》展（1995年12月4〜11日）で既に Multiplicity の名が使われており、2000年結成と両立しない。
  - **当該ページの本文とも整合**。本文は1995年の Viafarini 作品を「初期から示されていた」と位置づけており、1993年結成なら矛盾しない（2000年だと本文と食い違う）。
  - Kunstinstituut Melly / FKA Witte de With / Generali Foundation は結成年を記さずメンバー名のみ＝年の典拠にならないことも確認した。
- **反映**：表示3ヶ所を `1993–`（U+2013 をコードポイントで実測）。団体名なので JSON-LD は `@type: Person` のまま `birthDate: "1993"` を追加（先例 `collectif-fact` = 2000 / `useful-photography` = 2000）。JA HTML・EN正本JSON の埋め込み `jsonld` 双方へ入れ、`years` も `1993–` へ。EN は `--slug multiplicity` で再生成。
- **これで全写真家305ページの生没年が `YYYY–[YYYY]` 形に揃った**（空欄・年代文字列・形式外＝**JA 0件 / EN 0件** を実測）。0831〜0901 の一連のバックフィルはこれで完了。
- **既知の無害な警告**：EN builder が `multiplicity.html: no site_directory_html (no RELATED)` を出すが、**HEAD で再生成しても同じ警告が出る既存事象**で今回の変更が原因ではない。`§ REL` の件数も HEAD と同じ1件で変化なし。
- **検証**：`check_content_loss.py` OK / `preflight.py` OK（FAIL 0）。JSON差分は `multiplicity.html` の `years` / `jsonld` のみで他slugへの波及0。末尾改行差分0。禁止面（card-data / cards-archive / archive / `jp-*`シム / backup / worktrees）差分0。
- **wall-time**：（Daisuke記入）

## 2026-09-01 — archive.html の JP/EN 切り替えが効かない不具合を修正＋全888ページ監査（種別=other・軽量行）

- **種別 / 範囲**：other（chrome）/ `archive.html`・`cards-archive.html`・`scripts/build_archive_en.py` の3枚。本文・カード・CSS の変更なし。
- **症状**：`https://eyescosmos.com/archive.html` のヘッダー右上 JP/EN トグルの EN が無反応。原因は `<button>EN</button>` に `onclick` も `href` も無く、**ボタンが最初から遷移先を持っていなかった**こと（EN側 `en/archive.html` は正しく `location.href='/archive.html'` を持っていた＝片側だけの欠落）。
- **修正**：`<button onclick="location.href='/en/archive.html'">EN</button>`。EN側と同じ書き方に揃えた。
- **★ジェネレータ側も同時修正（これを忘れると次の再生成で EN 側が壊れる）**：`build_archive_en.py` は JA の**旧・壊れた文字列に完全一致**で EN トグルへ置換していた（L473）。JA を直すと置換が空振りし、`en/archive.html` に JA 用トグルが残る。置換元パターンを新文字列へ更新し、`build_archive_en.py` を実走して `en/archive.html` の**差分0**（＝EN側は従来どおり正しく生成される）を確認した。
- **横断監査（全 `.html` 888枚）**：`head__lang` を持つ全ページについて「ボタン2個・`is-active` 1個・非activeに遷移先あり・遷移先ファイルが実在」を機械チェック。**欠陥は上記2枚のみ**で他は全て正常だった。
  - `head__lang` を持たない110枚は**いずれも正常**：二重国籍 `countries/*-*.html`（58枚・複合ページ廃止予定）/ `en/movements/<カナ>.html`・`en/photographers/jp-<漢字>.html` のリダイレクトシム（47枚・meta refresh）/ `relations.html`・`en/relations.html`（孤立独自UI・据え置き決定済）/ `design/`（ローカル）/ Google 認証ファイル。
- **`cards-archive.html` の EN 遷移先について**：このページに EN 版は存在しない（sitemap にも hreflang 無しで単独登録）ため、EN の最も近い対応面である `/en/archive.html` を指すようにした。
- **検証**：`check_content_loss.py` OK / `preflight.py` OK（FAIL 0・WARN は既知の stale intentional-replacement のみ）。`git diff --stat` は 3 files / 3 insertions / 3 deletions で対象外の巻き込み0。`en/archive.html` は再生成後も差分0。
- **wall-time**：（Daisuke記入）

## 2026-09-03 — 0903写真家3名 update 完了（araki / cartierbresson / takuma-nakahira）

- **種別 / 範囲**：update×3。JA HTML正本・EN JSON正本・builder生成ENを0903素材で全刷新。tracked変更はJA/EN写真家HTML各3、EN正本JSON、works ui-terms、`intentional-replacements.json`、本ログの10ファイル。カード・archive・年代・国・運動・design・styles・new-design・relations・supplement・essay-overrides・他写真家HTMLは不触。commit未作成。
- **パイプライン / carry-forward**：3名とも `--precheck` → `--update-existing --prepare` → `--update-existing --apply --force` → `--merge-to-en` dry-run / apply → slug限定EN build。hero眉 / Years / Country / Movement / JSON-LD birthDate/deathDateをbackup一致で維持。写真集欄は既存優先で丸ごと維持し、`ph-book`はaraki・cartierbressonがJA/EN 3→3、takuma-nakahiraが2→2。タイトル・meta・note・CTA href/ラベルの署名は全6面でbackup一致、新規Amazon `/s?k=` 0、ASIN解決なし。
- **手作業点 / bug / engine**：手作業7系統。①3名の旧§REFを既存優先add-onlyで復元、②takuma-nakahiraの既存EN-only §REF 3本をJAへ追加して集合一致、③§RELの既存項目・annotationを優先し、takuma-nakahiraの新規Tomatsuだけ追記、④素材ENのJA向けhrefを`/en/`化、⑤素材由来`audit-fix` classをJA/EN正本から除去、⑥EN mergeが素材書籍を`further_reading_html`へ追加・置換した箇所を既存へ復元、⑦araki hero眉の自動標準化を既存値へ復元。works ui-termsは実検出1件（`Taka Ishii Gallery - 氾濫 / Overflow`）だけadd-only。bug 2件＝素材のreview classをimporterが除去しない点と、既存`photobooks_html`に素材`further_reading_html`が併記され書籍が重複する点。engine改良0。ボトルネックは§REFの日英和集合と書籍二経路の切り分け。
- **§REF / §SRC / intentional replacement**：非Amazon §REFはJA==ENで araki 6 / cartierbresson 9 / takuma-nakahira 16、backupリンク消失0。§SRCもJA==ENで31 / 41 / 41。ページ全体の実消失はaraki 8、cartierbresson 4、takuma-nakahira 0。実消失12件だけをadd-only宣言し、配列16→28（PHASE 2基準24→28）、既存要素は完全一致。
- **フィデリティ**：importerの`§body`基準でJAは araki 4,503→6,773 / cartierbresson 6,636→9,099 / takuma-nakahira 5,035→11,191（計16,174→27,063）。ENは12,666→19,043 / 16,420→22,939 / 14,763→31,835（計43,849→73,817）。unique出典は20→31 / 28→41 / 29→41（計77→113、JA/EN同数）。監督の可視本文テキスト基準でも全員増加を独立確認済み。
- **§REL / 構造**：§RELリンクはJA/ENで araki 4/4、cartierbresson 9/9、takuma-nakahira 3/3。計32リンク（重複除外28ファイル）をURLデコード後`ls`して切れ0。takuma-nakahiraのJA裸4項目（高梨豊 / 多木浩二 / 風景論 / 写真集）はページ非実在のため維持。全6面でdiv/section開閉一致、review class・`prep-block`・sup-ref dangling 0。JSON-LD Personキー減少0、EN不可視要素維持、検索runtime解決形あり・未解決JS文字列リテラル0。
- **正本 / 検証**：EN正本pages 342→342、変更キーは対象3件のみ、`_meta`不変。`check_content_loss.py` EXIT 0、`preflight.py` EXIT 0・HARD 0。WARNは既存カードtag非前方一致91枚と既存slugのstale intentional-replacement 16件のみで新規WARN 0。3slugのbuilder `--dry-run`は各1 page・SKIPPED 0、`check_en_entry.py`は3件ともOK。素材6ファイルSHA-256不変、禁止面・対象外写真家HTML差分0。
- **wall-time**：（Daisuke記入）

## 2026-09-05 — 0905素材の12名を新規追加（idx 342–353・種別=new・Opus監督 / Codex実装）

- **範囲**：new×12（alfred-rosling / edward-l-wilson / ernest-farmer / frank-sutcliffe / george-davison / henry-hamilton-bennett / horsley-hinton / james-craig-annan / john-benjamin-stone / paul-martin / tempest-anderson / valentine-blanchard）。JA/ENリーフ24枚を scaffold-inject / EN正本JSON経由で追加。card-data・星bin・supplement、archive 3面、年代3組、国2組、運動3組、index JA/EN、既存逆リンクJA/EN、sitemap 2面へ反映。ローカル専用 `new-design/cards-archive.html` もツール既定で更新。commit / pushなし。
- **手作業点 / bug / engine**：手作業7系統。①素材と確定taxonomyからspec 12本を作成、②素材のリスト型／カード型§RELをJA標準 `ph-rel-*` とEN正本 `site_directory_html` / `related_annotations` へ移植、③12名登録後に相互参照を再解決しFrank→Hinton等をリンク化、④Wellingtonの逆向き裸参照2件をJA/ENでリンク化、⑤運動6面へ対象カードを最小挿入、⑥素材由来レビュー／壊れclassを既存標準へ正規化、⑦importerが取り込めなかった§REFを復元。bug 4件＝§REL二形式の抽出漏れ、§REFの抽出漏れ、`inline-` / `inline-link` / review class残存、Roslingの不確定没年に対するJSON-LD生年ガード発火。engine/CSS変更0。ボトルネックは§REL・§REFの正本形式への手移植と逆リンク照合。
- **Rosling / 表記**：表示は `1802–1880s?` をhero・dt/dd・side-meta・card-dataの4面で維持。NGA / Getty / BLで一致する `birthDate: "1802"` のみJA/EN Personへ追加し、資料が割れる `deathDate` は省略。George Davisonは今回の生成物・正本・全従属面で「ジョージ・デイヴィソン」に統一。
- **正本 / データ**：card-data写真家341→353。EN正本pages 354→366、追加12・削除0・`_meta`不変。既存変更は `james-booker-blakemore-wellington.html` の `site_directory_html` / `related_annotations` へのhref 2件追加のみ。星データは12名全員のslugあり。`link_country_keywords.py` は最後に1回だけ実行（722枚処理・228枚変更）し、対象外tracked 203枚を `git restore`、新規24枚はuntrackedのため保持。
- **フィデリティ**：素材＝生成で本文h3 JA/EN各123→123、`id="cite-"` 各330→330、`class="ph-work` 各30→30、`ph-kw` 各78→78、§REF href各19→19、ミスマッチ0。raw h3はリスト型§RELの見出し2件が標準 `ph-rel-label` 化するページのみ-2で正常。Amazon `/s?k=` 新規0。
- **分類面**：UK +10、US +2。Pictorialismはカード12 / meta 10（着手前）→16 / 14（完了後）で既存drift 2を維持。Naturalistic Photography 1→3、Street Photography 12→13。運動ページの追加前既存カードはJA/ENともbyte変更0。
- **構造 / 検証**：24枚すべてdiv/section開閉一致、検索runtime解決形24/24・固定JS文字列0、AI開示24/24、§RELリンク切れ0・登録済み裸名0。`essay-p` / `prep-block`実体 / review class / visible ASCII二重ダッシュは0。未知class 0、CSS追加0。EN不可視要素は全12枚でGA 2 / canonical 1 / hreflang 3 / JSON-LD 3。sitemap 854→878、追加24・削除0・backup/worktree URL 0。素材24枚のSHA-256前後一致。
- **検査結果**：`check_new_photographer.py` / `check_en_entry.py` を12名全員で実行。`build_photographers_en.py --slug frank-sutcliffe --dry-run` はSKIPPED 0。`check_photographer_link_integrity.py`、`sync_card_counts.py --check`、`check_content_loss.py`、`preflight.py` はすべてEXIT 0・HARD 0。preflight WARNはEN分類面の「直接編集疑い」8件、既存Pictorialism drift、既存カードtag91枚、既存stale宣言のみ。
- **「直接編集疑い」WARN 8件の判定（冪等性実測）**：スコープ付き再生成→SHA-256照合で、`en/countries/united-kingdom` `en/countries/united-states` `en/eras/1839` `en/eras/1870` `en/eras/1890` の**5面は byte 完全一致＝偽陽性と実証**（`data/country-pages.json` は codes/lead/nameEn/nameJa/slug/updated しか持たず、`data/taxonomy-en-content.json` も prose のみで、写真家カードは JA HTML 由来のため写真家追加のたびに構造的に出る）。
- **★運動EN 3面は再生成してはいけない（実測で確定・2026-09-05）**：`build_taxonomy_en.py --slug pictorialism` を試すと **(a) Steichen の運動固有 lede が汎用 lede へ置き換わり、(b) 今回追加した4カードの meta が国コード `GB` から `PHOTOGRAPHER` へ退行**した。バックアップから即時復元済み（復元後SHA `b3498cfe82691ffb21e3e6b17363fb8abc18daf328bc85abf6b2c417aded37cb`）。`naturalistic-photography` / `street-photography` は同じ退行を避けるため**検証再生成そのものを実行していない**。**運動EN面の正しい更新方法は最小差分挿入であり、この3件のWARNは「手編集が誤り」ではなく builder 側が非可逆であることの反映**。既存カードのbyte変更0・カードmetaは既存慣習（EN は国コード）と一致することを実測済み。`.preverify.bak` 残存0。
- **wall-time**：**1時間30分**（Daisuke実測。0903の12名バッチ=1時間18分と同水準）
## 2026-09-12 — 0911素材6名（idx 390–395・種別=new・Opus監督 / Codex実装）

- wall-time: （Daisuke記入）
- bug: 1件（パイロット既報）。`edouard-boubat` でEN正本merge前にsurface生成を行い、EN archive生成が1回失敗。残り5名はEN正本merge後にsurfaceを反映し再発0。
- 手作業点: 7系統。①spec 6件、②一時コピー上の本文4節名・TOC標準化、③運動JA/EN 14面のカード・chip・件数最小挿入、④既存裸参照5件のJA/ENリンク化、⑤§RELの確定名簿リンク補完、⑥Person JSON-LD description補完、⑦France guard 2行追加。
- サーフェス変更: 65ファイル。JA/EN leaf 12、EN正本、card-data、supplement、星bin、カード4面・従属面、運動JA/EN 14面、既存参照JA/EN 10面、sitemap 2面、spec 6、France guard、本ログ。commit / pushなし。
- フィデリティ: 6名ともJA/EN本文4節、works 3でhref集合一致。出典はBoubat/Haas/Parks/Callahan/Weiss/Bischof = 30/30/30/30/28/30（JA=EN、計178/178）。素材本文・h3・出典・リンクは節名以外不変更。
- 分類面: card-data 390→395、EN正本403→408、JA leaf 390→395、EN leaf 406→411、sitemap 952→962。運動14面は既存カードbyte変更0。取りこぼし補完は社会ドキュメンタリー18→20（Boubat / Weiss）、ドキュメンタリー39→40（Bischof。いずれもJA/EN同数）。
- engine改良: なし。許可された `FRANCE_EXPECTED_IDS` 2行以外の `scripts/*.py` 変更0。
- 手作業ボトルネック: 運動JA/ENのカード・chip・件数最小挿入、§RELの確定名簿照合、Person JSON-LD補完。
- 事実修正1件（Daisuke指示で裏取り後に修正）: `sabine-weiss` の §REL「ドロシア・ラング ― Raphoと人間主義写真の同時代作家」は誤り。Rapho の所属写真家一覧（Wikipedia / Karsh財団の Charles Rado 資料）にラングは無く、ラングは FSA / OWI と Life が実際の所属。JA HTML と EN正本 `related_annotations` の両方を「FSAの政府事業として社会記録を担った同世代のアメリカの写真家」へ差し替え、`--slug sabine-weiss` でEN再生成。
- push: `0d0747ba1`（59ファイル）。push前チェックは `git pull` / `check_content_loss` / `preflight` / `check_photographer_link_integrity` / `sync_card_counts --check` が全て EXIT 0、sitemap は origin比で削除0・追加12。IndexNow は `--since 'origin/main@{1}'`（26 URL）と `--urls`（トップ2本＋JA運動7本）の2本で HTTP 200。

## 2026-09-10 — 0910素材の18名を新規追加（idx 372–389・種別=new・Opus監督 / Codex実装 → 途中からOpus実装）

- **範囲**：`re-photographer/0910` の18名を全サーフェスへ新規追加。
  idx 372–389（`aaron-siskind` 372 / `alfred-eisenstaedt` 373 / `berenice-abbott` 374 /
  `cecil-beaton` 375 / `claude-cahun` 376 / `erwin-blumenfeld` 377 / `florence-henri` 378 /
  `frederick-sommer` 379 / `gerda-taro` 380 / `hiroshi-hamaya` 381 / `ilse-bing` 382 /
  `kansuke-yamamoto` 383 / `martin-munkacsi` 384 / `tadahiko-hayashi` 385 / `tina-modotti` 386 /
  `umbo` 387 / `weegee` 388 / `willy-ronis` 389）。
  card-data 371→389、EN正本 pages 384→402（`_meta` 不変）、sitemap loc 914→950（追加36・削除0）、
  星bin 純増592行・削除0、新規ファイル36枚（JA18 / EN18）。**engine/CSS変更0**
  （唯一の例外は `FRANCE_EXPECTED_IDS` への4件追加＝正規手順）。

- **★最重要の発見：素材の節マーカーが `§ 01` 形式だと本文の65〜81%が黙って落ちる。**
  `import_chatgpt_photographer.py` の抽出器は `§ 01 / 04` 形式を前提にしており、
  `§ 01`（分母なし）だと numbered section を1個しか認識しない。0910素材18枚のうち6枚
  （`aaron-siskind` / `alfred-eisenstaedt` / `erwin-blumenfeld` / `ilse-bing` /
  `kansuke-yamamoto` / `martin-munkacsi`）がこの形式だった。実測（本文字数 素材→生成）は
  siskind 6,746→2,336 / eisenstaedt 6,016→1,427 / blumenfeld 5,982→1,153。
  **`check_content_loss.py` も `preflight.py` もこれを検知しない**（新規ページなので比較対象が無い）。
  対処＝素材を**一時コピー上で** `§ NN` → `§ NN / 04` へ正規化して再 render し、既に公開済みの3枚は
  numbered section ブロックだけを外科的に差し替え（§WORKS/§REL/§REF/§SRC は不可触）。
  **恒久対処は未実施＝次回も素材のマーカー形式を最初に grep すること。**
  検証コマンド: `--render-ja` の stderr が `sec=4` になっているか（`sec=1` なら落ちている）。

- **踏んだ罠（上記以外）**：
  ① **`--apply-surfaces` を EN リーフ生成前に回すと `build_archive_en.py` が英語lede不足で停止する。**
     正しい順序は spec → `--apply --scaffold` → `--render-ja` → EN正本merge → `build_photographers_en.py`
     → **その後に** `--apply-surfaces`。
  ② **`ph-related-grid` 形式の §REL を抽出器が丸ごと落とす。** `tadahiko-hayashi` / `weegee` /
     `willy-ronis` の §REL が空になっていた。`ph-book-simple` 形式の §REF も同様に落ち、
     6枚が `prep-block`（準備中）のまま残った。
  ③ **形式Bの素材では §REL の終端を取り違え、§REF の Web/Archive リンクが `related_people` に混入する。**
     同時に本文末尾の `*NN` を人名と誤認する。
  ④ **§REL の slug 解決が推測ベースで、実在しない `henri-cartier-bresson.html` を作る**
     （実在は `cartierbresson`）。また EN ページに **JA パス** `/photographers/…` を書き込む事故が
     3枚（eisenstaedt / blumenfeld / henri）で発生していた。
  ⑤ `link_country_keywords.py` は毎回**対象外の230ページ**を書き換える。実行のたびに revert が必要。
  ⑥ `check_en_entry.py` は**位置引数**（`--slug` は EXIT 2）。

- **§REL / §REF の全面再構築**：素材18×2枚から §REL を機械抽出し直し、人名は
  `card-data.json` の日本語名／英語名で**厳密一致**、別名3件（`ジェルメーヌ・クルル`→`germaine-krull` /
  `アンドレ・ケルテース`→`andre-kertesz` / `エーリッヒ・ザロモン`→`erich-salomon`）と
  運動別名2件（`ニュー・ヴィジョン`→`新しいヴィジョン` / `ニュー・ヴィジョン / モダニズム`→`モダニズム`）
  のみ手当て。ページ非実在のものは**裸テキストで保持**（従前は丸ごと削除されていた）。
  JA §REL 項目は18名合計92件、EN は site 標準どおりリンク項目のみ63件で、**注記の無い項目は0**。
  素材がリンクだけで注記を持たない6名分25件は監督(Opus)が本文に基づいて執筆。
  §REF は **JA素材 ∪ EN素材** の和集合とし、`prep-block` はサイト全体で0件になった。

- **ガード迂回（報告）**：`build_photographers_en.py --force` を3枚
  （`alfred-eisenstaedt` / `erwin-blumenfeld` / `florence-henri`）で使用。
  guard の「Related link を削除する」は**実体が「EN ページに残っていた JA パスのリンクを
  正しい EN パスへ置換する」差分**であり、削除される人名は新素材の §REL にも JA ページにも
  存在することを事前に実測して確認した。作業後、EN18枚の `href="/photographers/` は
  **各1件（自ページへの言語トグル）のみ**。

- **JSON-LD**：JA の `description` が12枚で欠落していたため spec の `meta_description` から補完
  （サイト全体では389枚中318枚が保持＝これが標準）。EN正本の `jsonld` は新規6名で未生成のため
  監督が生成。18名すべてで `description` / `birthDate` / `deathDate` があり Years と一致。

- **分類面（実測・すべて JA=EN でカード数一致）**：
  年代は 1910 21→24(+3) / 1930 34→44(+10) / 1950 25→30(+5)＝**合計+18**。
  国は United States 91→99(+8)、Germany 35→40(+5)、France 39→44(+5)、Japan 67→70(+3)、
  Italy 4→5、Mexico 3→4、Hungary 5→6、United Kingdom 69→70＝**合計+25**
  （二重国籍7名 eisenstaedt / blumenfeld / henri / taro / bing / munkacsi / modotti が
  両方の単国ページに載るため 18+7=25。複合国ページは作らない）。
  運動は フォトジャーナリズム 10→14(+4)、シュルレアリスム 2→5(+3)、新しいヴィジョン 2→5(+3)、
  社会ドキュメンタリー 15→17(+2)、ストレート写真 10→11、ダダ 3→4、モダニズム 14→15、
  バウハウス 1→2、ドキュメンタリー 38→39＝**合計+17**（`cecil-beaton` は運動掲載なしのため 18-1）。
  **hero人数の drift を今回触った16面で解消**（例 フォトジャーナリズム 10→14）。
  `ピクトリアリズム` 23/25 は今回対象外のため既存 drift のまま維持。
  `FRANCE_EXPECTED_IDS` へ `claude-cahun` / `florence-henri` / `gerda-taro` / `ilse-bing` /
  `willy-ronis` を era昇順→idx昇順の正しい位置へ追加（`assert_members` 本体・他国ガードは無変更）。
  `tina-modotti` の `メキシコ` タグは辞書未登録で `build_archive_en.py` が停止するため R2 どおり
  カードから削除（Italy / Mexico 両国ページへの掲載と国表示は維持）。

- **§REL 相互リンク**：既存3ページの裸参照をリンク化（`erich-salomon`→Eisenstaedt / Umbo、
  `eugene-atget`→Abbott、`keizo-kitajima`→Weegee）。**EN 側は既存ページの正本を触らない判断**とし、
  EN §REL は従来の集合のまま（サイト標準＝EN §REL はリンク項目の部分集合）。

- **未対応（報告のみ）**：運動ページのサイドバー `ph-side-chips` には新規18名を追加していない。
  0909の `john-heartfield`、既存の `john-thomson` も同様に未登録で、**カードグリッドのみ更新するのが
  直近の慣習**のため踏襲した。是正するなら全運動ページ横断の別タスクにすること。

- **検査**：`check_content_loss.py` / `preflight.py`（EXIT 0・HARD 0・✗ 0件）/
  `check_photographer_link_integrity.py` / `sync_card_counts.py --check` はすべて EXIT 0。
  18名分の `check_new_photographer.py` と `check_en_entry.py` も全て EXIT 0、
  EN dry-run の SKIPPED 0。本文字数は JA/EN とも素材＝生成で18名全一致（欠損0）。
  Years は hero / `<dt>` / side / card-data の4面一致（区切りは U+2013）、
  div/section 開閉差0、§REL のリンク切れ0、`revision` 残存0、`prep-block` 残存0。
  EN国8面・EN年代3面はスコープ再生成で **byte 完全一致＝偽陽性を実証**、`.preverify.bak` 残存0。
  運動EN 9面の「直接編集疑い」は A-4 どおり**再生成せず残置**。`[EN archive]` WARN と未知WARN は0。
  素材36枚の SHA-256 は作業前後で一致。tracked 差分57ファイル・依頼対象外の巻き込み0・
  `styles/` と `new-design/` の差分0。

- **Codex トークン実測（0909の A-1b 施策の効果測定）**：
  | セッション | 名数 | トークン | ログ | exec | 素の `git diff` |
  |---|---|---|---|---|---|
  | パイロット(abbott) | 1 | 178,202 | 813KB | 50 | 6 |
  | フェーズ2（形式B×5） | 5 | 203,761 | 2,269KB | 66 | 1 |
  | フェーズ3（形式A×6・途中でクレジット切れ） | 6(未完) | 213,984 | 3,769KB | 78 | 0 |
  合計 595,947。**比較可能な「新規セッション1本あたり トークン/名」はフェーズ2の 40,752 で、
  0909ベースライン 46,462 に対し −12.3%**。素の `git diff` はキックオフに規律を書いた効果で
  セッションを追うごとに 6→1→0 に減った。ただし**ログ総量は逆に増えており（813KB→3,769KB）、
  トークン削減の主因は diff ではなく1セッションあたりの名数**と見るのが妥当。
  **フェーズ3の途中で ChatGPT のクレジット上限（復帰 9/11 2:02）に達したため、
  以降は Opus が実装した**（0909 と同じ事象・2回目）。

- **wall-time**：Daisuke 記入

## 2026-09-10 — 0910形式Bパイロット `berenice-abbott`（idx 374・種別=new・Opus監督 / Codex実装）

- **範囲**：new×1。JA/EN素材の本文・thesis・作品・§REF・出典を scaffold-inject / EN正本JSON経由で追加。card-data 371→372、EN正本 pages 384→385、archive 371→372、era1930 34→35、United States 91→92、Straight Photography 10→11、sitemap 914→916、星bin +1。commit / pushなし。wall-time は Daisuke 記入。
- **形式B抽出の実測**：`ph-side-meta-row` が無く hero眉が `§ — —` の素材でも必須項目（name / years / lead / thesis / essay 4節 / sources 32）は取得でき、見出し語 `関連する写真家・運動` も取得できた。ただし `_extract_related` がページ全体の全 `.ph-rel-list` を対象にするため、§REF の Web / Archive 3件を人物へ誤分類し、関連人物 Walker Evans / Margaret Bourke-White は文末sup-refを名前 `*31` と誤取得した（正3＋誤5＝8件、正しい人物2件を実質欠落）。さらに Web / Archive は `further_links` 0件として落ちた。Country / Period / Movement / era / channel / birth_year / death_year / country_slug は形式Bメタから未取得だが、これらは確定taxonomy/specを正として補った。JA/ENの一時作業コピーだけで§REL境界・厳密slugを補正し、SRCは不触。
- **手作業点・罠**：手作業7系統＝spec、§REL境界補正、登録済み人物5名のcard-data日本語名厳密一致リンク、本文初出リンク、JSON-LD Person description、運動JA/EN最小差分挿入、横断 `link_country_keywords.py` の対象外230枚復元。`--render-ja` 後の実要素 `prep-block` はJA/ENとも0（CSS文字列のみ各1）。worksと§REFは素材JA=ENで各3 / 7 href、生成JA/ENも完全一致。`--apply-surfaces` はENリーフ前のため初回 `build_archive_en.py` がlede不足で停止し、EN生成後の再実行で解消。またローカル専用 `new-design/cards-archive.html` も更新したため直前backupへ復元。`check_en_entry.py --slug` はCLI非対応（EXIT 2）で、正規の位置引数でEXIT 0。engine/CSS変更0。
- **フィデリティ・構造**：素材→生成の実クラス数はJA/ENとも `ph-cite` 32→32 / `ph-thesis__body` 1→1 / `ph-kw` 8→8。JA素材の `revision` 15トークン→生成0、EN生成0。div はJA 117/117・EN 183/183、sectionは各9/9。§RELはJA/EN各6リンク（人物5＋運動1）・リンク切れ0、登録済み人物の裸名0。検索はruntime selector各1、固定id文字列リテラル0。PersonはJA/ENとも description / birthDate=1898 / deathDate=1991 を保持し、Years 4面は `1898–1991`（U+2013）で一致。
- **検査**：`check_content_loss.py` / `preflight.py`（EXIT 0・HARD 0）/ `check_photographer_link_integrity.py` / `sync_card_counts.py --check` / `check_new_photographer.py` / `check_en_entry.py` はEXIT 0。EN dry-runは1 page・SKIPPED 0。素材36枚SHA-256前後一致。国US・era1930のEN再生成は2回目byte一致、`.preverify.bak` 残存0。全分類面で追加前の既存カードbyte一致。禁止面の既存部分・styles差分0、new-designは復元済み。
- **既知WARN判定**：precheckの非標準hero眉・未登録hero眉語は素材chrome不採用。preflightのEN country/era直接編集疑いはスコープ再生成2回目byte一致で偽陽性、EN movementは固有lede保全のため再生成せず残置。`check_new_photographer` のEN `@graph` / BreadcrumbList不足は直前パイロット `karl-blossfeldt` にも同じく出る任意改善WARN、EN dry-runの `no photobooks_html` は§REF 7リンクを `further_reading_html` に保持しているため欠落ではない。既存movement hero drift 4面、カードtag非前方一致91枚、stale intentional-replacement群はbaseline既存。未知WARNなし。
## 2026-09-10 — 0910素材フェーズ2・形式Bの残り5名（idx 375–387・種別=new・Opus監督 / Codex実装）

- **範囲**：`cecil-beaton`(375) / `claude-cahun`(376) / `florence-henri`(378) / `tina-modotti`(386) / `umbo`(387) の new×5。card-data 372→377、EN正本 pages 385→390、archive 372→377、sitemap 916→926（追加10・削除0）、星bin +5・削除0。wall-time は Daisuke 記入。
- **手作業点・bug・engine**：手作業7系統＝spec 5件、形式Bの§REL終端誤認補正、`*N`誤認除去、§REF Web/Archiveの復元、works JA/EN和集合確認、運動JA/EN最小差分挿入、Franceガード定数へ `florence-henri` / `claude-cahun` をera・idx順で追加。`tina-modotti` の未登録国タグ `メキシコ` はR2どおりカードから落とし、Italy / Mexicoの国表示と両国ページ掲載は維持。engine変更は許可された `FRANCE_EXPECTED_IDS` 定数2件のみ、CSS変更0。
- **フィデリティ・構造**：素材→生成の実クラスは JA/EN とも `ph-cite` 157→157、`ph-thesis__body` 5→5、`ph-kw` 40→40。`revision` は生成JA/ENとも0。5名×JA/ENのdiv・section開閉一致、Years 4面一致、JSON-LD Personの description / birthDate / deathDate は全5名一致。
- **分類面**：era1910 21→24、era1930 35→37。United Kingdom 69→70、France 39→41、United States 92→93、Italy 4→5、Mexico 3→4、Germany 35→36（各JA=EN）。運動はSurrealism 2→3、New Vision 2→3、Modernism 14→15、Bauhaus 1→2（各JA=EN）。Cecil Beatonは運動掲載0。
- **検査**：`check_content_loss.py` / `preflight.py`（EXIT 0・HARD 0）/ `check_photographer_link_integrity.py` / `sync_card_counts.py --check` / 5名分の `check_new_photographer.py`・`check_en_entry.py` はEXIT 0。EN dry-runは5/5でSKIPPED 0。国JA/EN 12面＋EN年代2面は再実行byte一致14/14。素材36枚SHA-256は36/36一致。sitemapの `worktrees` / `-backup` URLは0。
- **既知WARN判定**：precheckの非標準hero眉・CJK言語誤判定、EN country/era直接編集疑い、EN movement直接編集疑い、既存movement drift・非前方一致・stale宣言は既知。EN archive WARN 0、未知WARN 0。

## 2026-09-12 — 0911 SEO選定バッチ10名 update（JA全面置換＋EN全面更新・Opus監督 / Codex実装）

- **範囲**：update×10。`richard-avedon` / `hiroshi-sugimoto` / `moriyama` / `marey` / `muybridge` / `nadar` / `tokuko-ushioda` / `yuki-tawada` / `jp-鹿島清兵衛`（EN は `kajima-seibei`）/ `sibylle-bergemann`。新規追加なしのため card-data・archive・sitemap・星bin・年代・国・運動の各面は変更0。commit / push なし。wall-time は Daisuke 記入。
- **JA の実測**：本文は10/10で増加（合計 52,653→78,386字）。出典は 188→336。h3 は 93→137。`jp-鹿島清兵衛` 3,012→6,046字、`nadar` 1,602→5,962字が最大の伸び。差分は10ファイルで +716/−266行（素材に「HTMLを整形し直さない」を指示した結果、全面再整形は0）。
- **素材の欠落を復元した点（5系統）**：① §REF の「関連データベース・アーカイブ」ブロックが4ページで丸ごと欠落（avedon 7 / kajima 6 / tawada 4 / ushioda 4 リンク）→ 旧ページから復元。② `yuki-tawada` の写真集『Her smoke rose up forever』が別書籍へ差し替わっていた→両方併記。③ `richard-avedon` の thesis の器が `div`→`p`（サイト396ページが `p`）。④ `sibylle-bergemann` の §REL の相対 href を絶対パス化（4本）。⑤ 本文の未リンク言及5件をリンク化（sugimoto→tillmans、moriyama→takeji-iwamiya / tomatsu / robertfrank、avedon→martin-munkacsi）。moriyama の `岩宮武二` は旧ページに存在したリンクが素材で失われていた。
- **§WORKS の扱い**：5ページで計9本が入れ替わっていたが、作家インデックス→個別作品ページ、PDF→展覧会ページと具体化する差し替えだったため素材を採用（消失ではない）。
- **ガード改修（Daisuke 承認済み）**：`sibylle-bergemann` の素材がリーフ型仕様どおり独自セクション §ARCHIVES を削除（リンク5本は §WORKS へ統合済み）。セクション数減少は宣言で抑止できない設計だったため、`intentional-replacements.json` に `{slug, section}` 形式を追加し、`preflight.py` 側で **baseline に当該ラベルが実在し作業ツリーに無いことを `git show` で実地確認**したうえで、確認できた宣言数が減少数以上のときだけ除外するようにした。嘘の宣言（残存セクションを指定）が弾かれることを自己テストで確認。あわせて `check_en_content_loss` の JSON セクション数減少を、**描画後のページで節が減っていない場合は WARN** に落とした（旧 harvest が §REL を本文節として取り込んでいた個体の偽陽性。`hiroshi-sugimoto` 5→4 が該当、描画は 8→8）。
- **EN の実測**：9名は正本JSON（`lead_html` / `sections[]` / `thesis_html` / `sources_html` / `cite_ids` / `supref_ids` / `related_annotations`）経由で再生成、`sibylle-bergemann` は正本JSON未登録のため EN HTML を手編集。EN本文は合計 178,400字。**JA と EN の出典番号は10/10で完全一致**（43/39/32/32/34/28/31/35/24/38）。宙に浮いた参照・未参照の出典は全ページ0。
- **Codex 実装の実測**：翻訳は Codex（gpt-5系 CLI）に1名1プロセスで委譲。10名で所要 44分（1名あたり 205〜455秒）、パイロット `nadar` のトークンは 46,505。入力は JA ページから lead / thesis / 節 / 出典 / §REL だけを抽出した 29〜50KB の JSON に縮小。出力は12項目の機械検証（出典番号とURLの一致、宙に浮いた参照、JAパス混入、節数、器のクラス、h3 の id、関連欄のキーが実在EN ページか、sup-ref 書式）を通してから正本へ書き込む方式にし、**10/10が初回で合格**。
- **Codex を動かすまでに踏んだ罠**：MCP サーバーは CONNECTION_CLOSED。CLI も `~/.codex/config.toml` が ChatGPT デスクトップアプリ管理下になっており、切り分けで `model = "gpt-5.6-sol"`・`mcp_servers.node_repl`（startup_timeout 120秒）・`[agents]` の**3つすべてが単独で CLI を止める**ことを確認。`auth.json` だけをコピーし `model_reasoning_effort` 1行のみの CODEX_HOME を別に作って回避。さらに `codex exec` は**標準入力を閉じないと入力待ちで無限に止まる**（この事故で約2時間空転・`< /dev/null` と15分の watchdog を付けて解消）。
- **EN 側で追加で直した点**：`data/photographers-en-ui-terms.json` の `terms` に `ファッション写真` / `ファッション写真 / ポートレート` を追加（avedon のキーワード chip が未翻訳警告を出していた。トップレベルではなく `terms` 配下が正しい位置）。`hiroshi-sugimoto` は EN 固有の手書き FIG マーカー4件をビルダーが保護して SKIP したため、翻訳後の該当4見出しへ `FIG. 01`〜`FIG. 04` を付け直して解消。`richard-avedon` の EN §01 は先頭 h3 を外した（`check_photographer_link_integrity` が Biography を人名で始めることを要求。旧版も §01 に見出しなし）。`sibylle-bergemann` は素材の一言解説が名前込みだったため §REL で名前が二重になり、リード部を除去。
- **判断して素材を採らなかった点**：`jp-鹿島清兵衛` の §SRC から `shashinshi.biz` 1本が落ちた。新本文は24本の機関ソースに置き換わり、この出典に対応する記述が本文から消えているため、参照のない出典を出典欄へ戻すと本文との一対一が崩れる。読者向けリンクとして JA §REF と EN `external_links_html` へ移して保全した。
- **検査**：`check_content_loss.py`（sibylle の §ARCHIVES 削除は宣言で除外）/ `preflight.py`（EXIT 0・HARD 0）/ `check_photographer_link_integrity.py` はEXIT 0。EN dry-run は9/9で SKIPPED 0。20ページ（JA10＋EN10）で AI開示ブロックは言語別正本と完全一致、GA 2箇所・hreflang 3本を全ページで保持。
- **既知WARN判定**：`[EN sibylle-bergemann.html] 生成物の EN HTML を直接編集した疑い` は正本JSON未登録ページの既知の偽陽性（ビルダーが skip する側）。`hiroshi-sugimoto` の `no photobooks_html` / `no external_links_html`、`yuki-tawada` の `jsonld` head fallback は baseline 既存。既存 movement hero drift・カードtag非前方一致91枚・stale 宣言群も baseline 既存。未知WARNなし。


## 2026-09-13 — EN写真家ページ 正本HTML化・最小版（`docs/en-html-canon-migration.md` §2a・種別=engine・Opus監督 / Codex実装）

- **範囲**：`scripts/preflight.py` / `scripts/build_photographers_en.py` / `scripts/check_en_entry.py` と
  `CLAUDE.md` / `AGENTS.md` / `docs/generators-and-guards.md` / `docs/en-html-canon-migration.md` の7ファイル。
  **公開HTML・JSON・カードデータの変更は0**。commit / push なし。wall-time は Daisuke 記入。
- **実装した4項目**：① `check_en_direct_edit()` を削除 ② builder が既存 EN ページへの書き込みを既定で拒否
  （`🛑 REFUSED`・解除は `ALLOW_EN_REBUILD=1` のみ。`--force` でも `--dry-run` でも解除されない）
  ③ 新規ガード3本（keyword chip リンク保存 / JA・EN §REL 対称性 / JA・EN 本文節ラベル対称性）
  ④ 正本マトリクスと EN フローの文書更新。
- **仕様に無いが必須だった追加2件**：`check_en_changed_slug_closure()`（preflight・HARD）と
  `check_en_entry.check_html_vs_json()` も無効化した。**EN HTML に出典を1件直接足すと JSON と cite 集合が
  食い違い HARD FAIL する**ことを実測で確認（`check_en_entry.py ansel-adams` が
  `HTML と JSON の cite-id 集合が不一致 HTMLのみ:[99]` で FAIL）。残すと最小版の通常フローが毎回止まる。
- **設計変更（監督判断）**：§3 は touched-only HARD を求めているが、401ペアを実測したところ既存バックログが
  §REL人物 27ページ / §REL運動 11ページ / 節数 8ページ / chip本文-sidebar不一致 7ページあった。
  現在値でHARDにすると無関係な push が止まるため、**baseline にも在った非対称は WARN、今回の変更で
  新しく出たものだけ HARD** とする回帰検知方式にした（`check_content_loss_guard` と同じ設計）。
- **フェーズB完了条件の実測**：builder の出力を書き込まずに全ページ再現し `preflight._chip_map` で比較した結果、
  **リンク付き chip が裸 span へ退行するページを 28 件・56面 検出**（§0 の実測値と一致）。
  さらに ansel-adams で ①EN chip の裸化 ②JA §REL に EN 未掲載の人物を1件追加 ③JA に本文節を1つ追加 を作り、
  `PREFLIGHT_BASE=HEAD python3 scripts/preflight.py` が3件とも HARD FAIL することを確認（検証後すべて復元）。
  逆に **EN HTML へ出典を直接足す編集は HARD 0 で通る**ことも確認＝最小版の狙いどおり。
- **検査**：`preflight.py` EXIT 0（HARD 0・所要26秒）、`check_content_loss.py` OK、
  `test_build_en_chip_translation.py` / `test_importer_scaffold_inject.py` は全 PASS。
- **Codex 実装の実測**：2セッションに分割（A=builder拒否＋preflight削除 32,778 tokens / B=新規ガード3本 94,385 tokens・合計127,163）。
  仕様書は監督が実測してから書き、検証手順と期待値まで明記した結果、**両セッションとも初回で仕様どおり**。
  `codex exec` は前回どおり `< /dev/null` と最小 CODEX_HOME（`auth.json` コピー＋`model_reasoning_effort` 1行＋
  `[features] multi_agent = false`）で起動。MCP サーバーは今回も CONNECTION_CLOSED。
- **手作業点（3系統）**：① `check_en_entry.py` の closure 無効化（Codex へ渡さず監督が実装。死にコード除去を含む）
  ② 文書4本の記述差し替え ③ `check_content_loss_guard` の復旧メッセージから JSON 正本の記述を除去。
- **既知の副作用（未対応・フェーズEで解消）**：`import_chatgpt_photographer.py` の `_verify_after_inject()` は
  既存ページに対し builder を回して検証するため、**既存ページへの thesis 注入フローは REFUSED で止まる**。
  既存ページの修正は EN HTML の直接編集に切り替える（それが最小版の狙い）。
- **効果測定の次の一手**：移行後に1バッチ回し、ENに触れたコマンド数を数える。**baseline は 2026-09-12 の
  6名バッチで91回**（JAは30回）。ここが減らなければ最小版は失敗、減れば C 以降へ進むか判断する。


## 2026-09-13 — 0913素材 `ed-ruscha`（idx 402・種別=new・**HTML正本化・最小版の後の初回追加**）

- **範囲**：JA/ENリーフ各1（新規）、EN正本JSON、card-data・supplement・星bin、archive/cards-archive/index JA/EN、
  eras/1950 JA/EN、United States JA/EN、コンセプチュアルアート JA/EN、既存4ページの §REL（`natalie-czech` /
  `shannon-ebner` の JA/EN）、sitemap 2本、spec、本ログ。commit / push なし。wall-time は Daisuke 記入。
- **素材の検分（A-0）**：`ph-section__num` は JA/EN とも `§ 01 / 04`〜`§ 04 / 04` + WORKS/REL/REF/SRC で正規形。
  `ph-book-simple` / `ph-related-grid` は0。**差し戻し不要**。`--render-ja` の `sec=4` / `dangling=0` も一致。
- **手作業点（4系統）**：① spec 作成（taxonomy は素材の hero から確定。era は `1960` が存在しないため
  `1950`＝1950–1960s を採用）② JA/EN の Person JSON-LD `description` と既定 og:image 補完
  ③ 運動ページ JA/EN へのカード・サイドバーchip・hero件数（2箇所）の最小差分挿入
  ④ 本文初出リンク2件（becher / manray）を JA/EN 両方へ。engine / CSS 変更0、bug 0。
- **フィデリティ**：本文（`<p>`+`<h3>`）は **JA 9,551字 / EN 19,488字 で素材と完全一致（41要素・差0）**。
  cite は JA/EN とも 56→56、節8→8、dangling 0、div/section の開閉一致、`revision` 残骸0、prep-block 0。
  §WORKS は JA=EN で3本一致、§REL は人物4（evans / robertfrank / becher / stephen-shore）＋運動2で JA=EN 一致。
  本文内リンクも JA=EN で6 slug 一致。素材2枚の SHA-256 は作業前後で不変。
- **サーフェス**：card-data 401→402、archive / cards-archive / en-archive 401→402、eras/1950 JA/EN 41→42、
  United States JA/EN 106→107、コンセプチュアルアート JA/EN 22→23（hero 2箇所とサイドバーchipも+1）、
  sitemap 974→976（追加2・削除0・禁止URL 0）、星bin +1（重複登録なし）。EN正本 pages 414→415。
- **★HTML正本化・最小版の効果（初回計測）**：既存 EN ページ2枚（`natalie-czech` / `shannon-ebner`）の §REL に
  Ed Ruscha の項目を足す作業が、**EN HTML の直接編集1回で完了**した。旧手順なら
  正本JSON の `site_directory_html` を1件ずつ編集 → `build_photographers_en.py --slug` ×2 → 生成物の再検証、
  で最低6コマンド必要だった（0912 フェーズ3で監督が実際に踏んだ経路）。**ENに触れたコマンドは全体で15回**。
  ただし今回は new×1 なので、91回ベースライン（0912・new6名＋既存12ページ）との直接比較はできない。
  **次の update 中心バッチで測り直す。**
- **新規ガード3本の実挙動**：JA §REL に Ed Ruscha を足した時点で EN 側が未対応だと
  `check_ja_en_rel_symmetry()` が HARD FAIL する設計どおり、JA/EN を同時に直して EXIT 0。
  keyword chip 保存と節ラベル対称性は新規ページのため baseline 無しで無風。
  builder の REFUSED ガードは**新規ページには発火せず**、`Wrote 1 page(s)` で通った（想定どおり）。
- **検査**：`preflight.py`（EXIT 0・HARD 0）/ `check_content_loss.py` / `check_photographer_link_integrity.py` /
  `sync_card_counts.py --check` / `check_new_photographer.py --slug ed-ruscha` / `check_en_entry.py ed-ruscha`
  はいずれも合格。`sync_card_counts` は運動カード件数のズレを検出したので正規の修復コマンドで同期した
  （手で数字を打ち直していない）。
- **既知WARN判定**：precheck の `hero眉が標準形ではありません` は素材 chrome 不採用の既知。
  preflight の `[EN country united-states]` / `[EN eras/1950]` 直接編集疑いは、スコープ再生成2回目が
  **byte一致**することを実測して偽陽性と確定。`[EN movements/conceptual-art]` は A-4 どおり残置（固有lede保全のため再生成しない）。
  `check_new_photographer` の `en_graph_absent` は直近バッチと同じ任意改善WARN。EN builder の
  `no photobooks_html` / `no external_links_html` は素材に写真集欄が無いため（欠落ではない）。
  既存 `movements/ピクトリアリズム.html` の hero drift と stale intentional-replacement 群は baseline 既存。
- **バックアップ**：本作業が生成した未追跡 `-backup` 6件は、原本が git 追跡下にあることを機械照合してから削除した。
- **push**：`8eaa3880e`（24ファイル＝変更22＋新規2。`scripts/ed-ruscha-spec.json` は従来どおり非追跡）。
  push前チェックは `git pull origin main`（Already up to date）/ `check_content_loss.py` / `preflight.py` /
  `sync_card_counts.py --check` / `check_photographer_link_integrity.py` が全て EXIT 0。pre-push フックの preflight も通過。
  `origin/main` 比で 2,851 insertions / 76 deletions。
- **IndexNow**：2本に分けて送信し、いずれも HTTP 200。①`--since 'origin/main@{1}'` で17 URL。
  ②`--urls` で5 URL（トップ `/` と `/en/`、JA 運動ページ、archive JA/EN）。
  **②が必要な理由は 0912 と同じ**＝`--since` はトップを拾わず、JA 運動ページの非ASCIIパスも取りこぼす
  （`urllib.parse.quote` で percent-encode して渡す）。


## 2026-09-14 — 0914 SEO選定5名の update（種別=update×5・**HTML正本化・最小版の効果測定**・Opus監督 / Codex翻訳）

- **範囲**：`nicephore-niepce` / `talbot` / `stieglitz` / `robertfrank` / `annie-leibovitz` の JA/EN 各1、
  計10ページ。新規追加なしのため card-data・archive・sitemap・星bin・年代・国・運動は変更0。
  ほかに `scripts/intentional-replacements.json` へ宣言2件。wall-time は Daisuke 記入。
- **素材の検分（A-0）**：5枚とも `§ 01 / 03`〜`§ 03 / 03` + WORKS/REL/REF/SRC の正規形。
  `ph-book-simple` / `ph-related-grid` は0。**差し戻し不要**。EN素材は無し（HANDOFF どおり EN は JA から翻訳）。

### ★最小版の効果（この batch が測定対象）

| 指標 | 0912（旧手順） | 0914（HTML正本） |
|---|---|---|
| `data/photographers-en-content.json` の編集 | 12ページ分 | **0**（git diff 空） |
| `build_photographers_en.py` の実行 | 既存ページ分すべて | **0回** |
| EN の修正経路 | JSON編集→ビルダー→生成物検証 | **EN HTML を直接編集して終わり** |

**既存ENページ5枚を、正本JSONに一度も触らず、ビルダーを一度も回さずに更新できた。** これが §2a の狙いそのもの。
EN に触れたコマンドは概算30回。0912 のベースライン91回は「新規6名＋既存12ページ」の混成なので直接比較にはならないが、
**1ページあたりのビルダー往復が構造的に消えた**ことは git diff で確認できる。

### JA の実測
- 本文（`<p>`+`<h3>`）は**5枚とも素材と完全一致・欠落要素0**。
  1,959→7,558 / 1,733→7,823 / 4,193→11,085 / 6,450→11,374 / 8,254→9,969 字。
- 出典は 14→43 / 13→42 / 22→53 / 22→46 / 36→42（計226）。dangling 0。
- 手順は `--update-existing --prepare` → `--apply --force`。5枚とも「適用後検証 OK」。

### 踏んだ既知の穴（5枚とも・[[feedback_update_drops_ref_and_ja_rel]]）
- **素材が §REF の「関連データベース・アーカイブ」ブロックを落とす。** 欠落は
  niepce 2 / talbot 1 / stieglitz 6 / robertfrank 1 / leibovitz 16 本。旧ページから復元した。
  URL自体は §SRC に出典として残っていたので**ページからの完全消失は0**だったが、
  further-reading としての導線は消えていた。**件数ベースのガードでは検知されない**（今回も preflight は無反応）。
- **復元時の注意（今回見つけた新しい罠）**：talbot と robertfrank は素材側にも `ph-further-links` があり、
  素で足すと **UL が2本になり重複リンクが出る**。URL で dedup して1本に統合した。
  niepce / stieglitz / leibovitz は素材側にブロックが無かったのでそのまま足せた。

### EN 側で追加で直した構造の不整合（いずれも baseline から存在）
- **`stieglitz`**：EN に旧フォーマットの4節目（`§ 04 / 04` = §REL を本文節として取り込んだ重複）が残っていた。
  JA は3節なので削除し、節番号を `/ 03` に同期。`intentional-replacements.json` に section 宣言を追加。
- **`stieglitz` の §REL が日英で不一致**：JA にある strand / riis / lewis-hine が EN に無く、
  EN だけに frederick-h-evans と documentary があり、さらに**一言解説が1件も無かった**
  （[[project_en_rel_annotations_backfill]] の「EN一言が欠けている4ページ」の1つ）。JA に合わせて作り直し、
  一言解説9件を英訳して入れた。**EN だけにあった2件（frederick-h-evans / documentary）は落とした**＝要判断の持ち越し。
- **`robertfrank` と `annie-leibovitz` の EN に `ph-thesis` ブロックが存在しなかった。** JA にはある。
  新設した。robertfrank はこれが無いと出典24番が EN で宙に浮く（実際に verify が検出した）。
- **`talbot` / `stieglitz` の §WORKS が日英で別URL**。素材が JA 側の作品選定を入れ替えたため、EN も同じURLへそろえた。

### 素材の事実の食い違い＝決着（2026-09-14 Daisuke 確認）
`stieglitz` の Met 作品ID 267836 について、旧ページは《The Terminal》、新素材は《The Steerage》としていた。
**Daisuke が Met 公式で確認し、新素材が正・旧ページが誤りと確定**：
267836 = Alfred Stieglitz, *The Steerage*, 1907（Photogravure・Object Number 33.43.419）。
《The Terminal》は別IDで、269300 や 269458 がそれにあたる。
作業時に素材を採用していたため**公開ページの修正は不要**だった（§WORKS のチップも §SRC の出典表記も
JA/EN とも 269300=The Terminal / 267836=The Steerage で一貫している）。

**教訓**：Met は同一写真の別プリント・別収蔵品に複数のIDを持つ（The Terminal に 269300 / 269458、
The Steerage に 267836 / 270061 / 269281 など）。**旧ページのIDと新素材のIDが違っても、それだけでは
どちらかが誤りとは言えない。誤りは「同じIDに違う作品名を当てている」場合だけ**。今回は後者だった。
metmuseum.org は HTTP 429 を返すことがあり、作業中の自動確認はあてにできない。

### Codex 翻訳の実測
- 1名1プロセス、5名で計 238,324 トークン（46,510 / 49,599 / 52,944 / 43,961 / 45,310）。
  所要は 18:02〜18:27 の約25分（1名 4〜6分）。**5/5 が初回で機械検証をパス**。
- 入力は JA ページから lead / thesis / 節 / 出典だけを抜いた 38〜49KB の JSON。出力も同じ形。
  注入は決定論スクリプトが行い、内部リンクの `/photographers/` → `/en/photographers/` 書き換えと
  節番号ラベルの JA からの同期もスクリプト側で処理した（翻訳側に触らせない）。
- 機械検証21項目＝タグ列の一致 / 出典番号と URL の一致 / sup-ref 集合の一致 / CJK残存0 / 節ID順。
  注入後にさらに10項目＝cite集合の日英一致 / dangling / 未参照cite / 節ラベル対称 / JAパス混入 /
  CJK残存 / GA / h3数一致 / div・section開閉。
- **`annie-leibovitz` で1度だけ空振り**：Codex が `{}` と `"cites": "__CITES__"` の途中状態を書くため、
  ファイルサイズで完了を判定すると誤検知する。**完了判定は codex プロセスの終了で見る。**
- 翻訳ハーネス（extract / inject / verify）は scratchpad に置いた。恒久化するかは次回バッチで判断する。
- **`check_en_entry.py` は5名ともEXIT 0**。HTML正本化後は JSON closure を検査しないので、
  直接編集した EN ページでも通る（これが 2026-09-13 の変更の効果）。

- **検査**：`preflight.py`（EXIT 0・HARD 0）/ `check_content_loss.py` / `check_photographer_link_integrity.py` /
  `sync_card_counts.py --check` / `check_en_entry.py` ×5 はすべて合格。
- **既知WARN判定**：`[SEO photographers/stieglitz.html] data-nosnippet 10→9` は prep-block の実コンテンツ置換。
  `[新規写真家 stieglitz] 出典番号が不連続`（10番が欠番）は**素材の採番漏れ**で、参照は宙に浮いていない。
  既存 `movements/ピクトリアリズム.html` の hero drift と stale intentional-replacement 群は baseline 既存。
- **バックアップ**：本作業が生成した未追跡 `-backup` 10件は、原本が git 追跡下にあることを機械照合してから削除した。
- **push**：`cbb47dbc0`（12ファイル＝JA5・EN5・intentional-replacements・本ログ）。
  push前チェックは `git pull origin main`（Already up to date）/ `check_content_loss.py` / `preflight.py` が
  EXIT 0。`origin/main` 比で 2,166 insertions / 10,931 deletions。
  **削除行が多いのは本文が減ったからではない**＝旧ページに残っていた 33〜53KB のインライン
  `<script id="photographer-index">` が新テンプレで消え、`fetch('/card-data.json')` の実行時解決へ変わったため
  （[[reference_legacy_inline_photographer_index]]）。参照実装 `ansel-adams` と同じ形になった。
  JA のバイト数は 4枚で減り（robertfrank 138,132→99,828 など）、`stieglitz` だけ 73,046→99,852 と増えた。
- **IndexNow**：`--since 'origin/main@{1}'` で10 URL、HTTP 200。トップも分類面も変わっていないので追加送信は不要。
- **selection-log**：0913バッチに `actionDate=2026-09-14` / `reviewDueDate=2026-10-12` を記入。
  着手は上位5名のみで6位以下は次点、という注記も入れた。効果判定は 2026-10-12 以降。


## 2026-09-14 — フェーズC `render_en_page`（種別=engine・Opus監督 / Codex実装）

- **範囲**：`scripts/import_chatgpt_photographer.py` に EN renderer / head補完 / 構造検査 /
  `--render-en` を追加し、`scripts/test_render_en_roundtrip.py` を新設。本ログを含む3ファイル。
  公開HTML・EN正本JSON・凍結済み `build_photographers_en.py` の変更0。commit / push なし。
  wall-time は Daisuke 記入。
- **engine改良**：EN素材から抽出した bundle を、同一人物の JA HTML を scaffold として既存
  `process_page()` へ渡す新規EN専用経路を追加。OGP/Twitter既定画像・JSON-LDを renderer 内で補完し、
  head fallbackを0件にした。既存EN出力への `--apply` は `🛑 REFUSED` で常時拒否する。
- **bug 1件**：415 entry中308件にある `view_works_links_html` を読むコードが0本で、EN作品ラベルが
  ui-terms依存になっていた。renderer後処理でURL一致時にラベルだけをbundle由来へ戻し、未翻訳CJKは
  fail-loudにした。`nicephore-niepce` の日英併記ラベルで修復を実証。
- **手作業点 2系統**：① head / works / 必須構造の契約を renderer 内へ配線 ② 既知正規化3種だけを
  許可する round-trip と、旧形式§REF 2件の期待失敗を固定。本文・出典・作品リンクの手移植は0。
- **旧形式§REFの裁定**：EN旧 `.book` は2枚（`stieglitz` / `hiroshi-sugimoto`）、JA旧 `.book` は0枚
  （EN新 `.ph-book` 182枚 / JA新 `.ph-book` 189枚）。新規ENはJA scaffoldなので旧形式は流入しない。
  extractorは広げず、2枚が `EnRenderIncomplete`（`§ REF`）になることを期待失敗テストで固定した。
- **検査**：round-trip 8/8 PASS、旧形式期待失敗2/2、一時repoの `phasec-temp` で stdout / apply とも
  EXIT 0かつbyte一致。既存 `ansel-adams` への apply はEXIT 1・SHA-256不変。既存 importer回帰テストと
  chip翻訳テストも全PASS。preflightは作業前後ともEXIT 0で新規HARD/WARN 0。
- **監督側の独立検証**：リポジトリ外のJA scaffoldで新規1名を実走し、head fallback 0件・
  `og:image`+`image:width/height`+`twitter:image`・JSON-LD に Person/WebPage/BreadcrumbList・
  AI開示ブロックありを確認（= `ed-ruscha` で記録されたhead欠陥の解消）。既存ENへの `--apply` は
  `--force` を足してもEXIT 1・SHA-256不変。JAページ不在は `EnScaffoldMissing` でEXIT 1。
  `en_html_sync.py verify` の10項目を描画結果へ当てて7 slug 全通過（`iwata-nakayama` は
  verify側がjp-漢字マッピングを持たないため対象外）。preflight出力は作業前後で完全一致。
- **スコープ外と判定した既存の非対称**：`ansel-adams` は JA h3=15 / EN h3=8 で、**現行ライブが既にそう**。
  renderer は忠実に再現しただけ。次にこのページをupdateするとき一緒に直す。
- **設計上の最大の発見**：計画で唯一の未知数とされた「EN scaffold」は存在しなかった。
  `process_page()` がJA HTMLを読んで組み直す作りのため、**EN scaffold＝同一人物のJAページ**。
  scaffoldファイルは1枚も作っていない。詳細は `docs/en-html-canon-migration.md` §8。


## 2026-09-14 — フェーズA EN移行台帳（種別=engine・Opus監督 / Codex実装）

- **範囲**：`scripts/build_en_migration_ledger.py`（483行）と `data/en-migration-ledger.json`
  （617KB / 418 records）の新規2ファイルのみ。公開HTML・EN正本JSON・既存スクリプトの変更0。
  完全 read-only の棚卸し。wall-time は Daisuke 記入。
- **engine改良**：EN写真家ページの全母集団（EN HTML 418 ∪ ファイル無しJSON entry）を
  `real_page 402 / shim 16 / unpublished_data 0 / exception 0 / unclassified 0` に分類し、
  各ファイルの sha256 と構造指標（節数・h3・cite・works・§REL・§REF・chip・thesis有無・§REF形式）
  を固定した。指標は `extract_bundle()` と `preflight._chip_map` を再利用し新しい正規表現を作っていない。
- **bug 0件**（read-only のため）。**設計との食い違い0**。
- **台帳が固定した主要事実**：EN正本JSON 415 entry のうち **16 は shim 向け**＝実ページ向けは399。
  `ihei-kimura` は base に無く **stage4 単独が JSON 側の正本**。`sibylle-bergemann` / `toyoko-tokiwa`
  は base・stage4 とも entry 無し。**`view_works_links_html` の死蔵 308件**（Fの降格対象の主内訳）。
  旧形式§REF 2件。`jp-漢字` 17ペア中 `ihei-kimura` だけ shim が欠落。
- **新しく可視化した日英非対称（棚卸しのみ・未修正）**：節数7 / cite集合17 / h3数21。
  既存バックログであり移行が作った退行ではない。preflightの3ガードは回帰検知方式なので push は止まらない。
  **専用セッションは組まず、該当ページを次に update するとき一緒に直す。**
- **`preflight.py` には配線しない判断**：台帳は全ファイルのhashを持つので1枚直すたびに落ちる。
  push ゲートではなく **D の完了条件「昇格コミットで EN HTML の内容差分0」を機械的に証明する道具**。
- **検査**：`--apply` EXIT 0 / `--check` EXIT 0 / 2回生成で sha256 一致（決定論）/
  台帳を1バイト改変すると `--check` が EXIT 1 でドリフト検知 / dry-run は書かない /
  preflight は作業前後で出力差分0。
- **副産物**：`data/photographers-en-classification.json` の陳腐化を確認
  （`missing_en` 12件は全件 EN 実在、`jp_pages_without_en` も実態と不一致）。台帳が役割を置き換えるが、
  `jp_slug_mapping` は builder が現役で読むのでファイル自体はフェーズFまで消さない。


## 2026-09-14 — フェーズD EN正本昇格（種別=engine・Opus監督 / Codex実装）

- **範囲**：`check_en_entry.py` / `import_chatgpt_photographer.py` /
  `build_en_migration_ledger.py` / `data/en-migration-ledger.json` / `docs/generators-and-guards.md`
  の5ファイル。**公開HTMLの変更0**。wall-time は Daisuke 記入。
- **昇格の証明**：公開HTML **820枚**（EN 418 + JA 402）の sha256 集合が作業前後で**完全一致**。
  台帳の `records` 418件も完全一致（`_meta` の差分は `canon` 追加と `generated_at_commit` の HEAD 追従のみ）。
- **監督の裁定＝`build_photographers_en.py` は1行も触らない**。§2b の「HAND_MAINTAINED 5件を通常実ページへ
  統合」を素直にガード削除と読むと、`ALLOW_EN_REBUILD=1`（移行監査・緊急rollback）経路で**この5件だけが
  保護を失う**。**昇格は宣言であってガードの取り外しではない**と整理し、通常運用側の例外クラスだけ消した。
- **engine改良**：`check_html_vs_json()` の HAND_MAINTAINED 分岐を削除して一本化。
  `import_chatgpt_photographer.py` にあった **HAND_MAINTAINED_EN の重複ハードコード定義を削除**し
  `check_en_entry` からの import へ一本化（二重定義のドリフト源を解消）。台帳に `_meta.canon` で昇格を宣言。
- **bug 0件。手作業点1＝履歴の台帳移管の差し戻し**：削除したコメントに**ページ別の理由**
  （shoji-ueda の脚注番号不整合 / lee-miller の手書き§REL 等）が入っていたのに、台帳側は真偽フラグしか
  持っておらず §5「履歴は台帳にだけ残す」を満たしていなかった。監督が差し戻し、
  `_meta.canon.hand_maintained_history_notes` に5件の理由を全文で移した。
- **ブリーフ側の不備1件（監督）**：完了条件に「分岐を削除」と「出力を完全一致」を同時に書いてしまい、
  Codex が矛盾として停止。**「検査結論（終了コード・重大行集合・WARN件数）の不変」**へ具体化して再開。
  20 slug（HAND_MAINTAINED 5件を全部含む）で全件一致し、変わったのは WARN 文言だけ＝D の目的どおり。
- **E-1 の対象を1件発見（未修正）**：`toyoko-tokiwa` は台帳で `real_page` なのに `check_en_entry.py` が
  slug を解決できず EXIT 2。原因は `en_content.resolve_slug()` が **EN正本JSON の pages キー**で
  解決していること。台帳で `no_json_entry` の2件（toyoko-tokiwa / sibylle-bergemann）が該当。
  **台帳が作られた初日に台帳が仕事をした最初の例。** E-1 で HTML 実在ベースへ移せば解消する。
- **検査**：preflight 作業前後で出力差分0 / check_content_loss OK /
  `test_render_en_roundtrip.py` ROUNDTRIP 8/8・EXPECTED_FAIL 2/2（フェーズCの退行なし）/
  台帳 `--check` EXIT 0 / `git diff --stat` に `build_photographers_en.py` は0回。


## 2026-09-14 — フェーズE-1 読み取り経路の切替（種別=engine・Opus監督 / Codex実装）

- **範囲**：`en_content.py` / `check_en_entry.py` / `check_new_photographer.py` / `en_entry.py` /
  `peek.py` / `preflight.py`（1行）/ `build_en_migration_ledger.py` / 台帳 の8ファイル。
  **公開HTMLの変更0**。wall-time は Daisuke 記入。
- **本丸**：`check_en_entry.py` は D のあとも**検査を EN 正本 JSON に対して行っていた**
  （`entry = pages[slug]`）。正本から降ろした陳腐化データを見ていて、ライブの EN HTML を見ていなかった。
- **切替の実測**：走査 slug 415（JSON keys）→ **418**（EN HTML）。WARN 総数 558 → **139**
  （「HTML正本スキップ」415→0 / 出典系 75→73 / 禁止ドメイン 66→63 / 欠番 2→3）。FAIL は
  `sakiko-nomura` 1 slug で前後同じ。増えた3 slug は**台帳の `no_json_entry` / `stage4_only_canon` と完全一致**。
  消えた指摘は全件「JSONにだけ残る古いリンク・古いcite集合」で説明できた。
- **★bug 1件＝監督のブリーフ不備で検査が2つ消えかけた**。ブリーフに「cite は dangling / 孤立 の2種」と
  書いたが、**旧 `check_cite_supref()` は5判定あった**。`cite-id が重複`（FAIL）と `cite-id に欠番`（WARN）が
  落ちていたのをレビューで検知し、旧文言のまま復旧。`保存 cite_ids との不一致`だけは JSON 専用なので削除で正。
  **復旧後の欠番3件はすべて実在**（emerson cite-4 / sakiko-nomura cite-34 / stieglitz cite-10。
  stieglitz は preflight の既知 intentional-replacement 宣言と一致）。
- **手作業点3**：① 上記の判定リスト復旧 ② 台帳 `--check` の設計不備修正（`generated_at_commit` が
  比較対象に入っていて**どのコミット直後でも必ず EXIT 1** になる構造だった。除外して NOTE 表示へ）
  ③ ブリーフにあった「内部リンク実在の追加」の取り下げ（`preflight.py:2112` の
  `check_internal_dead_links()` が既にサイト全体で見ており二重化になる）。
- **D の残件が解消**：`toyoko-tokiwa` / `sibylle-bergemann` が EXIT 0 で検査されるようになった。
  shim 16件は本文検査の対象外になり転送先の実在だけを見る。`en_json_absent` は廃止。
- **preflight の `check_en_content_loss()` は変更していない**（JSON の内容消失ガード。F まで併走）。
- **検査**：公開HTML 820枚の sha256 完全一致 / preflight 出力差分0 / content_loss OK /
  roundtrip 8/8・2/2 / 台帳 `--check` EXIT 0・records 418件不変 /
  EN正本JSON 3本・凍結builder・CLAUDE.md・AGENTS.md は差分に現れない。
- **教訓**：既存関数を別の入力へ移すときは、**先に旧実装の判定を全部列挙してからブリーフを書く**。


## 2026-09-15 — フェーズE-2 書き込み経路の切替（種別=engine・Opus監督 / Codex実装）

- **範囲**：`import_chatgpt_photographer.py` / `add_photographer.py` / `CLAUDE.md` / `AGENTS.md` /
  `docs/generators-and-guards.md` の5ファイル。**公開HTMLの変更0・新規ファイルも0**。
  wall-time は Daisuke 記入。
- **これで新規作成もHTML正本になった**。旧は「importer が断片JSONを `outputs/import-preview/` に吐く →
  人間が正本JSONへ手で移植 → `build_photographers_en.py --slug`」。新は通常モード1本で JA→EN の順に
  HTML を直接生成する（`--slug <slug> --ja JA.html --en EN.html --apply`）。
- **§2b の完了条件を数字で確認**：通常モードの全出力に `photographers-en-content.json` /
  `build_photographers_en.py` / `outputs/import-preview` が**各0回**。
- **正本マトリクスを統合**：EN写真家の2行（既存＝HTML / 新規＝JSON）を1行にし、「絶対禁止」3番の
  「新規ENページの作成だけ 当面 JSON + builder」も削除。**JA と EN の正本ルールが同じ1行になった**
  ＝移行の動機だった「正本が2系統のまま動いている」が解消。
- **旧経路は残して非推奨バナー**：`--merge-to-en` / `--update-en-json`（stage4 + builder subprocess）は
  コードを残し、実行時に非推奨バナーを出す。撤去はフェーズF。
- **手作業点1＝旧経路9箇所の事前列挙**。E-1 までブリーフ側の不備が3回続いたので、
  着手前に `grep` で全箇所を洗い出してからブリーフを書いた。**今回の設計不備は0件**
  （Codex の停止1回は「まだ書いていない §12 を参照先に書いた」という軽微なもの）。
- **実装で効いた2点**：① dry-run の落とし穴＝EN scaffold は JA ページなので新規 slug の dry-run では
  `EnScaffoldMissing` で落ちる → 案内を出して EXIT 0 にした ② `--force` を EN 側に波及させない。
  **しかも拒否は書き込み前の事前チェックで、JA も含めて1バイトも書かれずに EXIT 1 する**（実測）。
- **検査**：公開HTML 820枚の sha256 完全一致（枚数も 418/402 のまま）/ preflight 出力差分0 /
  content_loss OK / roundtrip 8/8・2/2 / 台帳 `--check` EXIT 0 /
  `check_en_entry.py --all` が **E-1 の結果とバイト単位で完全一致**（418 slug / WARN 139 / FAIL 1）。
  リポジトリ外 fixture での新規1名実走は JA→EN 両方生成・head fallback 0件・dangling 0。


## 2026-09-15 — フェーズF JSON降格（種別=engine・Opus監督 / Codex実装）＝ EN正本HTML化 完了

- **範囲**：15ファイル。**公開HTMLの変更0・EN正本JSON 3本の変更0**。wall-time は Daisuke 記入。
- **★JSONは物理的に動かさない裁定**（Daisuke 承認）。`photographers-en-content.json` は
  凍結中の `build_photographers_en.py` が読むので、移動すれば凍結ファイルを直すことになり、
  直さなければ監査・rollback 経路が壊れる＝**どちらも消失**。代わりに
  ①通常スクリプトの参照を0 ②`preflight.check_en_json_frozen()` 新設（1バイトでも変われば HARD・
  解除は `ALLOW_EN_JSON_ARCHIVE_WRITE=1`）③文書と台帳で宣言、の3つで降格した。
  `check_en_content_loss()`（消失だけを見ていた）の**置き換えでカバレッジは拡大**。
- **★bug 1件＝構造的な検査漏れを発見・修正**。最後の JSON 読者 `sync_en_rel_annotations.py` を
  EN HTML ベースへ付け替えたところ、**旧監査が `jp-漢字`ペアのローマ字実ページ15枚
  （iwata-nakayama / ihei-kimura 等）を一度も検査していなかった**ことが判明。
  JA ファイル名が `jp-中山岩太.html` で slug と一致せず `<slug>.html` 決め打ちが失敗していた。
  監督が `ja_file_for()` を追加し、**レジストリではなく EN HTML 自身の `hreflang="ja"` から
  JA 実体を引く**形にして修正（EN 402枚すべてが持つ）。結果 missing 10 → **89**。
  **memory の「EN §REL backfill need=0」は誤りだったことになる**（構造的に見えていなかった）。
- **audit の前後**：旧(JSON) `81 / missing 10 / review 96` → 新(HTML) `61 / missing 89 / review 46`。
  消えた22件は **shim 16件**（§RELを持たないのに検査されていた）＋**実ページ6件**
  （JSONの `site_directory_html` が古くリンク数が少なかっただけ。HTML は JA と一致。実測: sherman JA=5/JSON=4/HTML=5）。
  **集合で分類して「検知の消失」が0件であることを確認**（件数比較では判断できないため）。
- **手作業点3**：① ブリーフの期待値（memory 由来 `67/0/86`）が現状と合っておらず破棄
  ② 消えた項目の全件分類 ③ **Codex がクレジット上限で途中停止したため、残りの検証・修正・
  台帳更新・記録を監督が引き取った**。
- **89件は直していない**（F は配管のフェーズ）。台帳 `_meta.findings.en_rel_blurb_missing`
  （count 89 / 22ページ）に経緯ごと記録。該当ページを次に update するとき一緒に直す。
- **検査**：公開HTML 820枚 sha256 完全一致 / EN正本JSON 3本 sha256 完全一致 /
  preflight 出力差分0 / 凍結ガードは実データで発火・解除・復元を確認 /
  content_loss OK / roundtrip 8/8・2/2 / `check_en_entry --all` は E-2 とバイト一致 /
  台帳 `--check` EXIT 0・records 418件一致 / 非推奨バナー6本を確認。
- **総括は `docs/en-html-canon-migration.md` §13**。§2-1 が挙げた4つの問題
  （正本2系統 / JSON が増え続ける / 14本が JSON を読み書き / 新規経路が完成品を出さない）は全部消えた。


## 2026-09-16 — 出典番号（sup-ref）の位置を全ページで統一（種別=表示修正・Opus監督 / Codex実装）

- **範囲**：公開HTML 621枚（JA 318 / EN 303）。**本文テキストの増減0**・**§SRC（出典欄）の変更0**。
  wall-time は Daisuke 記入。
- **依頼**：ニエプス／フランク／スティーグリッツ／タルボットの4枚を起点に、
  ① Abstract・thesis 欄からは出典番号を外す ② 本文は `文末文字+*N+。` ではなく `。+*N` にする
  ③ 番号が次の文の頭に付いて見えないようにする ④ EN も同じにする ⑤ **同じ問題のある全ページを一括で**。
- **実測（着手前）**：誤った順序 JA 9,535箇所/297ページ・EN 8,288箇所/263ページ。
  正しい形（`。<sup>…</sup> ` ＝半角スペース1個）は既に JA 4,323・EN 4,496 箇所あり、
  **これが社内の慣習**（参照実装 `photographers/aglaia-konrad.html`）。CSS は足さずこの形に寄せた。
  sup-ref のマークアップは全28,402箇所が単一形式（リンク無し異形0）。
- **実施**：Step A で `ph-abstract` / `ph-thesis` ブロック内の sup を削除（JA/EN 各 abstract 31・thesis 101 ＝計264）。
  Step B で `(sup連続)。` → `。(sup連続)` に入替（JA 9,432 / EN 8,209）。
  Step C で番号の直後が本文なら半角スペース1個を挿入（JA 7,926 / EN 359、計8,285）。
  **読点「、」とカンマは対象外**（Daisuke 決定）。`new-design/` は gitignore 済のため対象外。
- **★孤立出典6件は出典欄に残した**（Daisuke 決定・edward-s-curtis 2 / robertfrank / stieglitz /
  shannon-ebner / thomas-demand 各1）。本文から参照されなくなるが出典情報の消失を避ける。
  `check_en_entry.py` は「孤立」WARN を出す（FAIL ではない）。
- **検査**：① sup を全除去し空白も全除去した文字列が変更前後で**完全一致**（621枚すべて／本文1文字も失われていない）
  ② `<div class="ph-sources">` がバイト一致 ③ 空白の増分が Step C の挿入数と一致（減少0）
  ④ 残存 `</sup>。`／`</sup>.` が0 ⑤ sup 総数 28,402 → 28,138（＝264減のみ）
  ⑥ 冪等（2回目の差分0）⑦ `check_content_loss.py` EXIT 0 ⑧ `preflight.py` EXIT 0（決定論チェック全通過）。
- **preflight の WARN は既存分**：`emerson` cite-4 欠番・`stieglitz` cite-10 欠番はどちらも HEAD 時点で既に0件
  （今回の変更が原因ではない）。「本文の書き換えの疑い」WARN は本件の意図した変更。
- **監督側の手戻り3回**（すべてブリーフの誤りで Codex が正しく停止）：
  ① 検証条件「sup除去後に空白を1個へ正規化して完全一致」は Step C の挿入と構造的に両立しない
  → **空白を全除去して比較**に訂正 ② EN の枚数を 404（sup を含むページ数）と書いた
  → 実ファイルは **424枚**（差の20枚は `jp-漢字` の shim） ③ 空白増分の照合を生HTMLで数えていた
  → SUP タグ自体が空白を2個含むため **sup 除去後に数える**へ訂正。
- **Codex は `codex mcp-server` が CONNECTION_CLOSED で使えず、`codex exec --sandbox workspace-write` を使用**。
  最小 `CODEX_HOME`（auth.json + `model_reasoning_effort` のみ）で起動。
  apply_patch はプロジェクト外へ書けないため、スクリプトはリポジトリ直下に一時作成して実行後に削除した。


## 2026-09-16 — 出典番号ルールを機械ガード化（`check_supref_punctuation`）＋素材側へ反映

- 上のバッチ（`e90cba443`）で作った形を、preflight の HARD 不変条件として固定した。公開HTMLの変更は0枚。
- **HARD 3分岐**：①句読点の後ろに番号が無い ②番号の直後が本文なのに半角スペースが無い
  ③`ph-abstract` / `ph-thesis` に `sup-ref` がある。対象は写真家・運動・年代の JA/EN 計6ディレクトリ。
  **導入時の実測は3分岐とも0件**。talbot を故意に3通り壊して3本ともHARDで出ること、復元で0に戻ることを確認。
- **既知WARN 1本**：EN 面に和文句点「。」+ 出典番号が **62件** 残存。`SUPREF_EN_KUTEN_BASELINE=62` を
  超えたら HARD になる。これは別問題（下記）。
- **★別件で見つかった既存バックログ（今回の変更が原因ではないことを HEAD~1 と照合して確認済み）**
  - EN 写真家・運動ページの本文に **CJK 記号が残存**: `。`73 / `《》`152・146 / `「」`28 / `『』`24 /
    `、`18 / `（）`10（EN写真家 37ページ）。
  - EN 写真家ページで **段落が `. ` で始まる**（文頭に孤立ピリオド）が **8箇所/8ページ**:
    an-my-le / barbara-probst / benjamin-brecknell-turner / herbert-ponting / jean-luc-moulene /
    jochen-lempert / simone-nieweg / wang-qingsong。
    JA の「。」が残り、対応するピリオドが次段落の先頭へ落ちた翻訳時の事故に見える。
    **機械的な入替では直らない（文の切り直しが要る）ので手を付けていない。**
- 素材側の担保は `docs/importer-scaffold-inject-spec.md` §13-0（ChatGPT 自己チェック 5〜8番）と
  §14 A-0（受け取り時 `grep -c -E '</sup>[。.]'`）。ガードの詳細は `docs/generators-and-guards.md`。


## 2026-09-16 — EN 本文の「日本語版の名残」を一掃（種別=表示修正・Opus監督 / Codex実装）

- **範囲**：`en/photographers/*.html` **76枚**。JA は変更0。`en/movements` / `en/eras` は本文に和文記号0で対象外。
  wall-time は Daisuke 記入。
- **依頼**：前の出典番号バッチの検証中に見つけた既存バックログ2件（EN本文のCJK記号残存・段落頭の孤立ピリオド）を
  「まとめて直す」。加えて**素材側で直っていないときに着手前に気づけるチェック**を入れる。
- **★調べて分かった前提**：EN の作品名の標準表記は **`<i>…</i>`（実測1,975件/284ページ）**で、
  `《》`『』は JA 表記の漏れ（150件/36ページ）。**出典欄（`ph-sources`）の日本語資料名と、
  EN運動ページのカード内日本語人名（`＝` `＆` `／` `々`）は正しい表記**なので触らない。
  ここを切り分けずに一括置換すると出典が壊れる。
- **適用した15規則と件数（すべて期待値と一致）**
  R1 `</sup>。` の句点をピリオドにして sup の前へ 62 / R2 段落頭の孤立ピリオド削除 8 /
  R3 余分な `。` 削除 2 / R4 `《X》`→`<i>X</i>` 133 / R5 `《<a>X</a>》`→`<a><i>X</i></a>` 11 /
  R6 閉じない `《` 6 / R7 `『』`→`<i>` 15 / R8 `（）`→`()` 3 / R9 `、`→`,` 1 /
  R10 works-note の日本語→EN標準文面 3 / R11 `</a>`+英字にスペース 45（複数形 `</a>s` 1件は除外）/
  R12 `word.Word`→`word. Word` 57 / R13 `》《`→`</i> <i>` 2 / R14 `》／`→`</i> / ` 1 /
  R15 `英数字《`→スペース挿入 1。
- **日本語のまま残したもの**：asako-narahashi の展覧会名「距離の不在：写真の現在」（本文に2回）、
  yurie-nagashima の作品名「縫うこと、着ること、語ること。」と展示名（末尾 `？`）。
  EN本文に残る全角記号は**この10個だけ**（「2 」2 ：2 、2 。1 ？1）。`《》『』（）` は0。
- **検査**：① `href` の列がファイル単位で完全一致（リンクを1本も失っていない）
  ② `#cite-N` の列が完全一致 ③ `ph-sources` がバイト一致 ④ 本文の文字数が97%以上
  ⑤ 15規則それぞれの適用件数が期待値と一致 ⑥ 冪等 ⑦ `check_content_loss.py` / `preflight.py` とも EXIT 0。
- **監督側の手戻り1回**：期待する最終状態で `「」` を各1個と書いたが、同じ展覧会名が本文に2回出るので各2個。
  Codex が書き込み前に停止して指摘（4回連続で「Codex が止まったら監督のブリーフが間違っている」）。

### 入れたガード2本（どちらも実測グリーン・発火確認済み）

- **`preflight.check_en_prose_hygiene()`＝HARD**（4分岐: 和文記号 / 段落頭の `. ` /
  `</a>`+英字 / `word.Word`）。対象は EN 3ディレクトリの `<main>` から `ph-sources` と
  `pc-*` カードを除いた本文。許容する日本語記号は `EN_PROSE_FULLWIDTH_ALLOWED` に明記。
  talbot の EN を故意に壊して4分岐すべてHARD、復元で0件を確認。
- **`import_chatgpt_photographer.py --precheck` の `[STYLE] 表記チェック`**＝**素材のまま着手前に見る**。
  出典番号の位置 / Abstract・thesis 混入（JA・EN 両方）＋ EN の和文記号・段落頭 `. `・空白抜け。
  EN は `<main>` から出典欄とカードを除いて数える（サイドバーの日本語名で誤検知したため）。
  無傷の素材で 0 件、壊した素材で全分岐が出ることを実物で確認。
- `SUPREF_EN_KUTEN_BASELINE` は 62 → **0** へ下げた（EN の `</sup>。` が0になったため）。


### 2026-09-16 — 0916 batch remaining 5 (new)

- duane-michals: type=new; bug=GENRE_TAG dictionary hole (コンセプチュアル写真); manual=EN era card, staged movement JA/EN, §REL link sync; surfaces=JA/EN leaf + archive/card/era/country/movement/sitemap; fidelity=source cite IDs and body plaintext matched; engine=build_archive_en GENRE_TAG; commit=not committed; wall-time=Daisuke.
- helmut-newton: type=new; bug=France roster guard and composite-country tag dictionary hole; manual=EN era card, staged movement JA/EN, §REL reciprocal links; surfaces=JA/EN leaf + archive/card/era/3 countries/movement/sitemap; fidelity=source cite IDs and body plaintext matched; engine=FRANCE_EXPECTED_IDS and COUNTRY_TAG; commit=not committed; wall-time=Daisuke.
- ikko-narahara: type=new; bug=none; manual=EN era card and §REL person links; surfaces=JA/EN leaf + archive/card/era/Japan/sitemap; fidelity=source cite IDs and body plaintext matched; engine=none; commit=not committed; wall-time=Daisuke.
- paul-caponigro: type=new; bug=country tag dictionary hole; manual=EN era card, straight-photography movement JA/EN, §REL person link; surfaces=JA/EN leaf + archive/card/era/2 countries/movement/sitemap; fidelity=source cite IDs and body plaintext matched; engine=build_archive_en COUNTRY_TAG; commit=not committed; wall-time=Daisuke.
- sergio-larrain: type=new; bug=Chile COUNTRY_CODE/COUNTRY_TAG dictionary hole; manual=EN era card, street/photojournalism movements JA/EN; surfaces=JA/EN leaf + archive/card/era/movements/sitemap (no country page); fidelity=source cite IDs and body plaintext matched; engine=build_archive_en country mappings; commit=not committed; wall-time=Daisuke.

## 2026-10-03 — sitemap から開発用3枚を外す＋noindex（軽量）

- **種別 / 範囲**：other / `index-v51.html`・`design/toptest.html`・`design/toptest-extracted.html` に robots meta を1行追加、`scripts/generate_sitemap.py` に除外1条件、`sitemap.xml`・`sitemap-full.xml` 再生成。本文・構造の変更なし。発端は `docs/seo-index-drop-handoff.md` タスク1。
- **noindex**：`index-v51.html`（トップと title 完全一致）と `design/toptest.html`（19MB）は `noindex`。`design/toptest-extracted.html` はトップ JA/EN の iframe 中身なので **`noindex, indexifembedded`**（単独ページとしては外し、親ページへの埋め込み評価は従来どおり残す）。ファイルは消していない。
- **sitemap**：1,028 → **1,025**。削除はこの3URLのみ、追加0。lastmod 89件が 2026-09-19（0919バッチ／JSON-LD修復のコミット日）へ更新＝前回生成後のコミット分で正常。worktree 3件は残存しているが混入0。
- **検証**：`check_content_loss.py` OK、`preflight.py` OK。IndexNow は送らない（Bingは無傷のため不要・引き継ぎ書どおり）。
- **wall-time**：（Daisuke記入）

## 2026-12-29 — 運動ページ「ストレート写真」JA/EN の書き直し（軽量）

- **種別 / 範囲**：other / `movements/ストレート写真.html`・`en/movements/straight-photography.html`。概要・核心命題・§01〜§03・§SRC を差し替え、「写真家一覧へ」「トップへ戻る」を追加。素材は ChatGPT、確認と組み込みは Claude。
- **手作業点**：右側の写真家数 10→12 と Caponigro の抜けを補完。出典 *14 を MoMA works/56478（作品データのみ）から works/50989（本文の根拠になる解説あり）へ差し替え。
- **出典の確認**：15件中8件は直接 200。Met 4・MoMA 2・NGA 1 は自動取得を拒否するため、検索結果に出る掲載内容で照合（ページそのものは開いていない）。
- **検証**：`check_content_loss.py` OK、`preflight.py` OK。PC・スマホ表示とボタン2つの動作を確認（出典リンク差し替え前）。
- **wall-time**：（Daisuke記入）

## 2026-12-29 — 運動ページ「タイポロジー写真」JA/EN の書き直し（軽量）

- **種別 / 範囲**：other / `movements/タイポロジー写真.html`・`en/movements/typological-photography.html`。概要・核心命題・§01〜§03・§SRC・冒頭文を差し替え、「写真家一覧へ」「トップへ戻る」を追加。素材は ChatGPT（v4）、確認と組み込みは Claude。
- **本文**：JA 2,861字（小見出し込み）/ EN 1,253語。出典22件、番号対応OK。
- **往復**：構成案1回＋原稿3回。最初の原稿を Claude が合格としたが、Daisuke が「写真史的な意義が見えない」と差し戻し。意義（作品の単位が一枚から組へ）を軸に書き直した。**時間を食ったのはここ＝構成案の段階で意義を問わなかったこと**。
- **§02 の書き足し（Claude）**：Daisuke の「なぜ並べることが作品になったのか」を受け、美術の側が先に受け入れた理由（ミニマリズムの反復、ルウィットの規則に沿った制作、1970年「Information」展）を調べて追加。出典4件増。字数の目安（2,600字／1,200語）は超えた。
- **手作業点**：Stimson 論文のリンクを転載PDFから Tate 公式へ差し替え。右側の写真家数 JA 4→5 と Ojeikere の抜けを補完。
- **出典の確認**：22件中10件は直接 200。Met 7・MoMA 5 は自動取得を拒否するため、検索結果と保存版で内容を照合（ページそのものは開いていない）。
- **検証**：`check_content_loss.py` OK、`preflight.py` OK。PC・スマホ表示とボタン2つの動作を確認。
- **wall-time**：（Daisuke記入）

## 2026-12-30 — 運動ページ「ダダ」JA/EN の書き直し（軽量）

- **種別 / 範囲**：other / `movements/ダダ.html`・`en/movements/dada.html`。概要・核心命題・§01〜§03・§SRC・冒頭文を差し替え、「写真家一覧へ」「トップへ戻る」を追加。素材は ChatGPT、確認と組み込みは Claude。
- **本文**：JA 約2,680字（小見出し込み）/ EN 1,169語。出典15件、番号対応OK。
- **往復**：構成案1回＋原稿1回。Claude は合格としたが、Daisuke が「結局ダダが何なのか分からない」「引用番号の連番が読みにくい」と指摘。冒頭・各節の出だし・結論を短い答えから始まる形に直し、番号は1か所1つに分けた（重なり12か所→0）。指示書のひな形にも追加。
- **手作業点**：概要・核心命題・§01の1段落目と2つ目の節・結論を書き直し（日英）、ほかの節の出だしと言い回し、図録の年譜のページ番号（190→189）。写真家数 2→4 と右側の Heartfield / Blumenfeld の抜けを補完。
- **事実の訂正**：構成案は《Dada-Rundschau》の水着姿をヘッヒの創作と読める書き方だった。MoMA 図録で元から報道写真と確認し、2回目の指示書で直した。
- **公開前の点検**：年代・作品名を資料と照合（年の誤りなし）。《超人アドルフ》はサイトの表記《Adolf, der Übermensch》に統一、The Met の出典2件のリンクを差し替え、読点の多い文と不自然な訳語を修正。
- **タイポロジー写真**：同じ場所に並んだ引用番号を分けた（JA/EN 各3か所→0）。置換がページ内スクリプトの `[0]` に当たり preflight が検出、公開前に復旧。
- **検証**：`check_content_loss.py` OK、`preflight.py` OK。PC・スマホ表示とボタン2つの動作を確認。
- **wall-time**：（Daisuke記入）

## 2026-12-30 — 年代ページ 全11年代 JA/EN（22枚）に移動ボタン

- **内容**：上部に「写真家一覧へ ↓」（EN: View photographers）、右下に「↑ トップへ戻る」（EN: Back to top）を追加。文章・カード・SEO 用の情報は変更なし（足した部分を除くと元ファイルと完全一致することを22枚とも確認）
- **検証**：22枚 × PC（1200px）/ スマホ（390px）＝44通りで、ボタンの移動先・表示の切り替え・横はみ出しなしを確認。check_content_loss OK / preflight OK
- **写真家の人数**：表示が実際のカード枚数と違っていた20か所を修正（年代ページの上部と右側の欄。前からのずれ）
- **上書き防止**：旧生成器 `generate_taxonomy_pages.py` の実行を既定で拒否（`docs/generators-and-guards.md`）
- **手作業**：スマホ英語版は上の帯が127pxあり、移動先の余白を120→140pxに修正
- **wall-time**：（Daisuke 記入）

## 2026-12-30 — 年代ページ「1970–1980s」JA/EN を背景から読む形に（年代ページの1枚目）

- **種別 / 範囲**：other / `eras/1970.html`・`en/eras/1970.html`・`styles/era-background.css`（新規。ほかの年代でも使う）。概要・背景4つ・結論・資料19件を入れ、旧「この時代が変えたこと」と § CTX を外した。題名・説明文・冒頭文も中身に合わせて変更。写真家カード40枚は変更なし。
- **本文**：JA 背景 289 / 281 / 292 / 250字・結論194字。EN 背景 121 / 109 / 107 / 118語・結論86語。番号は1か所1つ、出る順。
- **往復**：ChatGPT の調査1回＋原稿1回。Claude は合格としたが、Daisuke が「〜た。の連続が読みづらい」「社会の出来事から入る見本の方が分かりやすい」と指摘。日英の全文を Claude が2回書き直し、最終版は見本の背景4つ（テレビと写真雑誌／郊外と環境／広告と女性運動／日本の学生運動と高度成長）に戻した。
- **根拠**：最初に「根拠なし」と外した2説は、資料を探し直して言える範囲に直し、採用（MoMA 1978年「公の関心から私的な関心へ」ほか）。
- **出典の確認**：資料19件中17件は直接 200。The Met の2件は自動取得を拒否するため、検索結果で内容を照合（ページそのものは開いていない）。
- **検証**：`check_content_loss.py` OK、`preflight.py` OK。PC・スマホ × 日英で、ページ内リンク25本の移動先と横はみ出しなしを確認。
- **wall-time**：（Daisuke 記入）

## 2026-12-31 — 年代ページ「2000–2010s」JA/EN を背景から読む形に（年代ページの2枚目）

- **種別 / 範囲**：other / `eras/2000.html`・`en/eras/2000.html`。概要・背景4つ（デジタルカメラの台頭／写真共有サイトとiPhone／イラク戦争と兵士のカメラ／世界の工場と電子ごみ）・結論・資料15件を入れ、旧「この時代が変えたこと」と § CTX を外した。題名・説明文・冒頭文も変更。写真家カード29枚は変更なし。
- **往復**：ChatGPT の調査1回＋原稿1回。背景の見出しが細かすぎたため、2回目の指示書で Claude が背景を組み直し、資料を追加。原稿を直して見せたところ、Daisuke が「背景と写真のつながりが見えない」「見出しが〜た。ばかり」「全体で言いたいことが見えない」と指摘。「誰もが撮れる時代に、写真を組み合わせて物語を読ませることが表現の形式になった」という一本の主張で、Claude が日英の全文を書き直した。
- **根拠**：主張の軸は、ソス本人の2011年の発言（Interview Magazine。誰でも撮れる時代に、断片をつなぐ物語へ向かう）。ほかの写真家への広がりは Claude のまとめ。
- **出典の確認**：資料15件すべて 200 で、使った箇所を原文で確認。
- **検証**：`check_content_loss.py` OK、`preflight.py` OK。PC・スマホ × 日英で、ページ内リンク21本の移動先と横はみ出しなしを確認。
- **wall-time**：（Daisuke 記入）

## 2026-12-31 — 年代ページ「1970–1980s」の見出しを短い名詞の形に（軽量行）

- `eras/1970.html`・`en/eras/1970.html` の背景4つの見出しと一覧の表示だけを変更（「テレビの普及と写真雑誌の衰退」など）。本文・資料・カードは変更なし。2000–2010s とそろえるため。
- **次に生かすこと**：全体で言いたい一文を、背景を選ぶ前に決める。2000–2010s はこれが無いまま原稿まで進み、全文の書き直しになった。

## 2026-12-31 — 年代ページ「1950–1960s」JA/EN を背景から読む形に（年代ページの3枚目）

- **種別 / 範囲**：other / `eras/1950.html`・`en/eras/1950.html`。概要・背景4つ（豊かなアメリカと人種隔離／占領の終わりと残った基地／アフリカの独立とアパルトヘイト／ベトナム戦争の現実）・結論・資料19件を入れ、旧「この時代が変えたこと」と § CTX を外した。題名・説明文・冒頭文も変更。写真家カード65枚は変更なし。
- **進め方**：初めて「全体で言いたい一文」を先に Daisuke と決めてから指示書を作った。ChatGPT の調査1回＋原稿1回で、再指示なし。
- **手作業点**：太字4か所のうち3か所、概要、結論、英語版を直した。背景3の資料のリンク先が4件ずれていたので直した。
- **出典の確認**：引用の中身は原文で確認。ガーディアン・TIME・メトロポリタン美術館は開けず、使っていない。
- **読点**：Daisuke の指摘で、日本語版の不自然な読点を約20か所外した。
- **概要の書き直し**：Daisuke の指摘「なんで約束されたと言えるの？」「なぜ自分の目で写すことに繋がるの？」を受け、世界人権宣言（1948年）と『ライフ』の見方の偏り（プリンストン大学美術館）を根拠に加えて、概要・背景1・背景3・結論を書き直した。
- **既存の誤り**：VIVO の結成年「1958年」は、旧解説を外したため消えた（正しくは1959年）。
- **wall-time**：（Daisuke 記入）

## 2027-01-01 — ポール・ストランド（strand）JA/EN の本文を全面書き直し（写真家14人の1人目）

- **種別 / 範囲**：update / `photographers/strand.html`・`en/photographers/strand.html`。概要・thesis・§WORKS・本文（3節→4節、小見出し13）・§REL・§REF の資料・出典（22件→26件）を入れ替え。ページの作り（旧構造・埋め込み photographer-index）、写真集の欄、カードは変更なし。
- **進め方**：言いたい一文を先に決め、ChatGPT の調査1回＋原稿1回。原稿を Claude が資料と作品画像で照合し、日英の文章を直して組み込んだ。
- **直した点**：旧ページの出典は検索結果ページが多く、内容を確かめられる個別ページへ替えた。原稿の《The Family, Luzzara》の姿勢の説明は作品と違っていたので、見える通りに書き直した。
- **確かめられなかった点**：メトロポリタン美術館の作品ページ（429）と『カメラ・ワーク』の画面は、こちらの確認用プログラムでは中身を読めない。1917年の文章は、1974年の取材記事とビクトリア国立美術館の論文に引用された部分で確認した。
- **見本を見せた後の直し**：Daisuke の指摘「2、3行で改行しない」「既存ページと同じにできるところは同じに」「一つのドメインに頼らず横断する」を受け、本文を既存ページと同じ1見出し1段落にまとめ（32段落→14段落）、作品リンクを既存のボタン形式に戻した。資料はイタリア語・英国・フランスの展覧会などを足し、New Yorker への偏りを減らして、食い違いも本文に書いた。§WORKS の冒頭に、画像を載せない理由と横断して読む方針を入れた。
- **あわせて**：コロフォン JA/EN に「作品画像を載せない理由」と「多様なサイトを横断して読む方針」を追記（正本 `scripts/build_colophon.py`）。
- **第5版（同日）**：社会的背景と本人の背景が弱いと評価し、ChatGPT に補足調査と書き直しを依頼。戻ってきた第5版（小見出し16・出典39件・71か所）を原文と照合して組み込んだ。ガーナの段落は根拠の2件が開けず（財団のページは404、ル・モンドは自動取得を拒否）、1966年のクーデターにも触れていなかったため、マーク・クリンソンの論文（公開原稿）と Africa Is a Country で書き直した。
- **ページの作り**：目次を概要の上へ、「作品を見る」を関連欄の上へ、名前の下にサイト紹介1行、出典の前書き、文字を運動ページにそろえる共通CSS `styles/photographer-type.css` を、まず strand だけに入れた。残りのページへの一括適用は公開時。
- **読点と語尾（同日）**：Daisuke の指摘で日本語版の読点を272個から約150個へ減らし、推量・問いかけ・「〜だ」「〜という」で終わる文と「〜た。」の連続をなくした。
- **wall-time**：（Daisuke 記入）

## 2027-01-01 — 既存の写真家ページ JA の語尾をそろえる（軽量行）

- **種別 / 範囲**：update / `photographers/*.html` のうち289ページ（strand 以外）。本文の「〜た。」が3文以上続く619か所をほどき（827文の語尾を変更）、「〜だ。」18文と問いかけで終わる9文も既存の「である・ている」調へ直した。英語版は対象外。
- **照合**：HEAD と比べ、827文は語尾以外が同じで、タグ・リンク・出典番号の差は0。事実・固有名詞・年は変えていない。
- **手作業点**：「〜かった」「〜してきた」「〜ていった」は機械的に変えると不自然になるため個別に直した。
- **wall-time**：（Daisuke 記入）

## 2027-01-01 — 全写真家ページの並びと文字、年代ページの文字をそろえる（軽量行）

- **種別 / 範囲**：other / 写真家ページ JA/EN 872枚（転送だけの16枚は対象外）、年代ページ JA/EN 22枚。
- **内容**：①共通CSS `styles/photographer-type.css` ②目次を概要の上へ ③§WORKS を §REL の上へ ④名前の下にサイト紹介1行 ⑤§WORKS の定型文を短く。年代ページは本文の大きさ・行間・色を運動ページに合わせた。
- **道具**：`scripts/layout_photographer_pages.py`（`--check` で試し計算）。JSON と生成スクリプトは使っていない。
- **照合**：直前の控えとタグ・文章の単位で全872枚を比べ、上の5点以外の差は0。head の差は CSS の1行だけ。
- **個別対応**：常盤とよ子 EN（§REL が無いので出典の前へ）、木村伊兵衛 JA（目次の順番と、開いたままの設定）。
- **sitemap**：本文を書き直した strand とコロフォンだけ更新日を変えた。並びと文字だけの変更では動かしていない。
- **wall-time**：（Daisuke 記入）

## 2027-01-01 — フェリーチェ・ベアト（beato）JA/EN の本文を全面書き直し（写真家14人の2人目）

- **種別 / 範囲**：update / `photographers/beato.html`・`en/photographers/beato.html`。説明文・概要・thesis・本文（3節→4節、小見出し13）・§WORKS（7点）・§REL・§REF の資料・出典（検索結果ページ中心の一覧→27件・本文中64か所）を入れ替え。ヘッダー、写真集の Amazon リンク、カードは変更なし。§REL のブレイディはロバートソン、トムソン、横山松三郎に替えた。
- **進め方**：ChatGPT の調査1回＋原稿（第3版）を、Claude が資料と作品画像で照合。日本語はほぼ書き直し、英語も同じ内容にそろえた。
- **旧ページの誤りの訂正**：朝鮮は1904年頃→1871年、ビルマは1885年→1887年から、死去は「1909年頃」→1909年1月29日フィレンツェ、横浜を離れたのは1884年（1877年は写真館の売却）、クリミアは1856年。
- **原稿の誤りの訂正**：江戸のパノラマの家並みが曲がって見える理由、国周の木版画の女性の手の位置、出島の写真が貼られていた場所（名刺写真アルバム）。
- **確かめられなかった点**：メトロポリタン美術館の作品ページ（フリス）は429で開けず、検索結果に出た同館の説明文で確認。東京都の収蔵品ページは403で、同館の年譜と出品リストで確認。
- **語尾と読点**：「〜た。」の連続0、読点178→141。
- **公開後の直し（同日）**：JA の全節を、語尾を変えるのではなく短い文をつなぐ形に直した（188文→166文）。「義兄」（妹の夫は義弟）を名前に訂正、1871年の朝鮮を年の順へ移動（EN も同じ）、のちの埋葬の証言だと分かるように補った。事実・年・リンク・出典番号の数は変えていない。直した後に yomiyasu の検査（3.6.1・リポジトリ外）で前後の意味のずれを確かめ、元にない因果のつなぎ2か所を外した。
- **道具**：`apply_photographer.py`（リポジトリ外）→ `scripts/layout_photographer_pages.py`。JSON と生成スクリプトは使っていない。
- **wall-time**：（Daisuke 記入）

## 2027-01-02 — アウグスト・ザンダー（sander）JA/EN の本文を全面書き直し（写真家14人の3人目）

- **種別 / 範囲**：update / `photographers/sander.html`・`en/photographers/sander.html`。説明文・概要・thesis・本文（4節、小見出し14）・§WORKS（8点）・§REL・§REF の資料・出典（25件→37件、本文中88か所）・Movement 欄を入れ替え。本文は JA 約8,200字。ヘッダー、写真集の Amazon リンク、カードは変更なし。
- **訂正**：JA の出生地（ヘーレルスバッハ→ヘルドルフ）、息子エーリヒの説明（1934年逮捕、1944年に獄中で死去）、『時代の顔』の押収の年（1936年）。
- **構成**：「一枚の肖像ではなく、並べた全体を一つの作品にした」を軸に全節を組み直した後、前の軸の残りや軸につながらない細部を削った（約9,500字→約8,200字）。外した資料5件は §REF へ移した。
- **資料間の食い違い**：カッツ父子の名前と、クライン二人の続柄は、出典欄の前書きに記載。
- **未確認**：MoMA の作品ページ5本（農夫・秘書・サーカス・迫害・国民社会主義者）は自動取得が403で、画像の表示は目視していない。ルフの談話は掲載元が403のため転載PDFで確認。
- **基準の追加**：`docs/photographer-leaf-spec.md`「本文の書き方の基準」と `write-photographer-section` に、一つの軸で読ませる書き方を追記。
- **道具**：`組み込む.py`・`検査する.py`・`見本を作る.py`（リポジトリ外）。JSON と生成スクリプトは使っていない。
- **wall-time**：（Daisuke 記入）
