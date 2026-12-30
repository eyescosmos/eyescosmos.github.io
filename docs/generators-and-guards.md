# ジェネレータ・機械チェック（門番）・EN生成フロー・テンプレ移行

**いつ読むか:** スクリプト（ジェネレータ／ビルダー）を実行するとき、EN 写真家ページを
編集するとき、機械チェックの意味を知りたいとき、テンプレ差し替え・デザイン移行をするとき。

---

## 旧ジェネレータ2本は削除済み（2026-09-15・§12.3） — 復活させない — CRITICAL

`scripts/generate_photographer_pages.py`（3,079行）と `scripts/generate_archive_pages.py`（362行）は
**2026-09-15 に削除した**。どちらも長く「実行禁止」で物理ガード付きのまま放置されていた残骸で、
Python の import 元は0（`generate_taxonomy_pages` を import する側だった）。

**なぜ禁止だったか（履歴）:** 現行の JA 写真家ページは v5.1 新デザイン
（`<header class="head">` ＋ `head__lang` トグル ＋ `<section class="ph-hero">`）だが、
旧ジェネレータは**別物の旧デザイン**（`lang-toggle`/`lang-btn`・`title-block`・
`lead-abstract`・`facts` テーブル等）を出力した。実行すると JA 写真家ページ全枚の
デザインが旧版へ巻き戻り、JA→EN 言語トグルが無反応の `<button>EN</button>` に戻り、
`ph-hero`・現行ヘッダー・モバイル検索が消えた。`generate_archive_pages.py` は同様に
v5.1 アーカイブ（`<article class="pc-card">`）を旧デザイン（`<div class="photographer-card">`
＋ `toggleDetail()`）へ巻き戻した。

**中身を見たいとき:**
```bash
git show legacy-generators-2026-09-15:scripts/generate_photographer_pages.py
git show legacy-generators-2026-09-15:scripts/generate_archive_pages.py
```
tag `legacy-generators-2026-09-15`（annotated・origin へ push 済み）。**この tag は消さない。**

**現在の正（source of truth）:**
- 日本語写真家ページの**構造・デザイン・ヘッダー・言語トグルは `photographers/*.html` 自身**
  （JA HTML が正）。構造・本文・解説・出典・関連欄の修正は HTML を直接編集する。
- **EN 写真家ページは新規・既存とも `en/photographers/*.html` 自身が正本**（2026-09-15 フェーズE-2。
  `docs/en-html-canon-migration.md` §11）。本文・thesis・§REL・出典は EN HTML を直接編集する。
  `data/photographer-essay-overrides.js` の `textJa` / `textEn` は 2026-09-15 に撤去済み（§12.1）。
  そろえる対象はもう無い（`leadEn` / `leadJa` は残っており、これは消さない）。
- 新規 EN は `scripts/import_chatgpt_photographer.py --slug <slug> --ja JA.html --en EN.html --spec scripts/<slug>-spec.json --apply`
  （既定位置なら `--spec` 省略可）で、JA を scaffold-inject してから EN HTML を直接生成する。spec 不在は書込なし・非0終了。既存 EN 出力先への書込みは `--force` の有無によらず拒否される。
- `scripts/build_photographers_en.py` は importer が import する EN 描画エンジンの module-only ファイル。
  CLI と JSON 再生成経路はフェーズ2で撤去済みで、rollback は git で行う。

**言語トグルが再び壊れていないかの確認:**
```bash
# JA 側に無反応の素の EN ボタンが無いこと（0 件であるべき）
grep -l '<button>EN</button>' photographers/*.html movements/*.html eras/*.html
# 再発時の冪等修正
python3 scripts/fix_ja_lang_toggle.py --apply   # countries は除外・EN実在を検証
```

アーカイブ側の現行の正は、JA `archive.html`（正本・手編集）と、そこから
`scripts/build_archive_en.py` が card-data.json 経由で pc-card を翻訳生成する
`en/archive.html`。

旧ジェネレータを現行デザイン用に作り直す場合は、Daisuke の明示依頼があったときのみ着手し、
着手前に本注意書きを更新すること。**復活させるのでなく、新規に書くこと。**

---

## フルリビルド・ガード — 無指定実行は拒否 — CRITICAL — 2026-06-21 追加

**問題（2026-06-21）:** 写真家追加作業で `build_taxonomy_en.py` を無指定（フルリビルド）
実行し、en/eras 全11・en/movements 全31・en/countries 複数を巻き込み **43ファイルを手で
revert** した。EN 分類ページは正本 JSON より HTML が本文リッチなケースがあり、フルリビルドは
手編集を JSON 由来へ巻き戻す（＝静かに劣化させる）。

**対策:** 広範囲生成スクリプト3本に**スコープフラグを必須化**した。無指定実行は
**非0終了・1ファイルも書かず・有効な実行例を表示して拒否**する。typo の era/slug/country は
既知テーブル／registry と照合して拒否し、全生成へ化けない。

| スクリプト | フルリビルド | ターゲット（通常運用） |
|---|---|---|
| `scripts/build_taxonomy_en.py` | `--all` | `--era 2010` / `--slug street-photography`（各複数可） |
| `scripts/generate_country_pages.py`（JA） | `--all` | `--country japan`（複数可。`--only` は旧別名・残置） |
| `scripts/generate_country_pages_en.py`（EN） | `--all` | `--country japan`（対象1ページのみ・複合スタブ非関与） |

- `--all` の出力は**旧（無指定）フルリビルドと同一コードパス＝byte 完全一致**（挙動は変えていない
  ＝invocation のゲートと targeting だけ追加）。**注意: これは「コミット済み HTML との diff がゼロ」を
  意味しない。** 生成器の現在の出力とコミット済み HTML は元から完全一致していない箇所が残っている
  （EN 分類ページは正本 JSON より HTML が本文リッチ等）。だから `--all` を回すと既存差分が顕在化する。
  ガードが保証するのは「`--all` がフラグ追加前と同じものを出す」ことだけ。
- targeted は**対象ページだけ再生成**（変わる**ファイル数**は `git diff --stat` で1件＝巻き込みゼロを確認できる）。
  ただし**その1ファイルの中身には差分が出る**（言語ボタン・`data-country`・lede 等、生成器出力とコミット済み
  HTML のドリフト分）。これは正常。push 前に当該ページの diff を必ず目視し、内容・出典・SEO の消失が
  無いことを確認する。
- `build_archive_en.py` は単一ファイル出力なので対象外（ガード不要）。

### 写真家1人追加時の安全な生成コマンド集

**2026-09-02 以降、下記 1〜3 は `add_photographer.py --apply-surfaces` が自動で実行する**
（`refresh_downstream()`）。手で打つ必要があるのは 4（運動ページ）と 5（検査）だけ。
自動化の理由は「件数表示が誰かが思い出して回すまで古いままになる」事故が実際に起きたため
（年代ページ hero が5枚ズレていた。`docs/importer-run-log.md` 2026-09-02 の項）。

**実行順は固定で、変えてはいけない**：
`build_archive_en.py` → `generate_country_pages(_en).py` → `build_taxonomy_en.py`。
後ろ2つは `en/archive.html` からカードを引くため、先に走らせると新規カードを拾えず
**EN 年代ページに日本語のままのカードが入る**（2026-09-02 に en/eras/1839.html で実際に発生）。

国の解決は `data/country-pages.json` を正本にする（ハードコードしない）。単独国ページを
持たない国（二重国籍の片側にしか出ない国）は `[skip]` と印字して対象外にする。


`add_photographer.py` の末尾ランブックも、この targeted 形を案内する（nationality コードから
該当単国 slug を `data/country-pages.json` で解決して印字。複合国籍は両単国ページ分を印字）。
手で打つ場合の型：

```bash
# 1) EN アーカイブ（card-data.json から・単一ファイル出力）
python3 scripts/build_archive_en.py

# 2) 国ページ（この写真家が載る単国 slug だけ。複合国籍は両方指定）
python3 scripts/generate_country_pages.py    --country <slug> [--country <slug2>]   # JA
python3 scripts/generate_country_pages_en.py --country <slug> [--country <slug2>]   # EN

# 3) 年代ページ（その写真家の era だけ）
python3 scripts/build_taxonomy_en.py --era <YYYY>

# 4) 運動ページ（関係する運動 slug だけ。複数可）
python3 scripts/build_taxonomy_en.py --slug <movement-slug>

# 5) 完成検査 → 決定論チェック
python3 scripts/check_new_photographer.py --slug <id>
python3 scripts/preflight.py
```

**原則：写真家1人の追加で `--all` は不要。** 触るのは「その写真家が載るページ」だけ。
`--all` を使うのは、テンプレ・共通CSS・builder ロジック・正本JSONを横断的に変えて
全ページを意図的に作り直すときに限る（その場合も push 前に `git diff` で巻き込みを精査）。

---

## ChatGPT 素材インポータ（JA 整形 + EN HTML 直接生成）— 2026-06-21 追加・2026-09-15 更新

`scripts/import_chatgpt_photographer.py` — ChatGPT 生成の写真家 HTML 素材を、**機械的に
確定できる整形だけ**自動化し、JA と EN の新規HTMLを作る半自動ツール（v1・独立・
preflight/フック非連動）。前回（森村+小林）で push まで4時間超かかった統合作業のうち、
決定論部分を機械化するのが目的。

```bash
# dry-run（既定・何も書かない。検証結果と差分サマリ・チェックリストを表示）
python3 scripts/import_chatgpt_photographer.py --slug <slug> --ja SRC.html [--en SRCEN.html] [--spec scripts/<slug>-spec.json]
# 実書き込み（既存は --force 必須・自動 backup）
python3 scripts/import_chatgpt_photographer.py --slug <slug> --ja SRC.html --en SRCEN.html --spec scripts/<slug>-spec.json --apply [--force]
```

- **通常モードの書込みは scaffold-inject による JA→EN の順**。spec は明示指定または `scripts/<slug>-spec.json` が必須。EN 素材を渡すと `render_en_page` で
  `en/photographers/<slug>.html` を直接新規生成する。既存 EN への上書きは常に拒否し、JA 用の
  `--force` は EN に波及しない。EN JSON の編集も builder 実行も行わない。
- dry-run で JA ページがまだ無い場合、EN は描画せず「JA ページ作成後に生成」と表示して正常終了する。
- **v2（2026-06-21・Step2.5 Phase1）**: EN 抽出を正本候補フィールドへ拡張（`extract_en_candidate_fields()`
  ＝ `lead_html / thesis_label / thesis_html / keywords_html / view_works_* / sections / sources_html /
  cite_ids / supref_ids / site_directory_html`）。**正本 JSON には依然書かない**（注入は Step3）。
  読み取り専用の**コーパス監査** `--audit-corpus DIR` を追加（既存 EN 素材を一括抽出し正本と diff、
  レポートを `outputs/import-preview/audit-<ts>.{json,md}` へ）。EN 素材は2系統と判明:
  **Family A**（旧テンプレ `lead`/`essay`/`sources`/`site-directory-links`＝正本と同クラス体系・ただし
  内容ドリフトあり）と **Family B**（新 v5.1 `ph-*` テンプレ＝正本へ移植時にクラス変換が要る）。
- **card-data / archive / 年代 / 国 / 運動 / 星マップ / 旧 EN JSON には触れない**（既存の
  `add_photographer.py` と各ビルダーへ委譲＝blast radius を限定）。末尾に follow-up コマンドを印字。
- 決定論変換: ① `<span class="rev2〜6">` の unwrap（ネスト対応）② `edit-red` クラストークン除去
  ③ レビュー用 CSS（`.edit-red`/`.revN` ルール・`/* revision preview */`）除去 ④ hero 眉
  `§ NNN` を card-data の idx（未登録は max+1 提案）へ採番 ⑤ 内部 `.html` リンクの実ファイル
  存在チェックで **dangling を自動 de-link**（`/colophon` 等の拡張子なしルートは対象外＝残す）。
  EN は加えてリンクを `/en/` 化＋運動 slug 変換し、EN 実在しないものを de-link。
- 自己検証: span 開閉バランス・rev/edit-red/レビューCSS の残存ゼロを assert（破れば中断）。
- **自動化しない編集判断**（サイドバー標準化・§MORE→§REF 統合・実在しない人物/運動の項目削除・
  thesis 断定度・JSON-LD 等の実体置換）は**レビューチェックリストとして印字**する。
- fixture 検証は**ゼロ diff 前提ではない**: 出荷済み `yasumasa-morimura`(134)・`kenta-cobayashi`(286)
  で決定論部分の再現を確認済み（残差は上記の編集判断＋些末な記号正規化）。

---

## 旧EN JSON書込経路 — 2026-09-15 撤去済み

EN写真家ページを旧EN JSONへ注入・マージし、builderで再生成するCLI経路はフェーズ1で撤去した。
既存ページは `en/photographers/<slug>.html` を直接編集し、JA/EN とも新規なら importer の通常モード、
JA が既にあり EN だけ新規なら `--render-en` でHTMLを直接生成する。`bundle_to_en_entry()` は renderer の内部変換部品として残るが、
旧EN JSONへの書込みには使わない。旧JSONは読み取り専用アーカイブであり、preflight の凍結ガード対象。

### head fallback（`build_head_meta`）— **現役**。新規EN作成で効く

**旧経路と一緒に消さないこと。** `build_head_meta()` は `build_photographers_en.py:330` の
**エンジン部**にあり、`rebuild_head`（`:462`）経由で **`render_en_page`（= importer の `--render-en`／
`--ja --en` 新規作成）が使う**。撤去したのは CLI 側だけで、この契約は生きている。

`entry` から `title / meta_description / og / twitter / jsonld` を読み、**値が無いフィールドだけ**を
決定論導出する:

- **entry に値があれば最優先**。無いときだけ導出する
- **導出が発動したら WARN**（`head fallback fired`）。**新規作成の実走では0件が正常**
  （出たら head が不完全。`docs/en-html-canon-migration.md` の検証表でも0件を期待値にしている）
- 導出元: `title` = card-data の `nameEn` → slug ／ `meta_description` = EN `lead_html` の
  タグ除去・約155字短縮 ／ `og` `twitter` = 既定画像 `assets/ogp-default.png` ＋ title/description ／
  `jsonld` = 最小 WebPage + Person（years があれば birth/death）+ BreadcrumbList を決定論生成。
  **JA の JSON-LD は英訳しない**

## 機械チェック（地雷の門番）— 文章ルールより優先 — 2026-06-16 追加

CLAUDE.md の多くのルールは過去の事故の再発防止。重要なものは機械チェックへ移管済み：
- **`scripts/preflight.py`** — 決定論的な不変条件を検査（写真家id重複：
  photographers.js と supplement.js への二重登録／card-data.json 重複／GA(googletagmanager)欠落）。
  既存 `check_*.py` は WARN 表示のみ。`python3 scripts/preflight.py`。
- **`.githooks/pre-push`**（`git config core.hooksPath .githooks`）— push 前に preflight を自動実行し
  FAIL ならブロック。緊急回避は `git push --no-verify`。
  **新規クローン・別マシン（Codex 等）では、まず `bash scripts/setup_hooks.sh` を一度実行**して
  フックを有効化すること（core.hooksPath はローカル設定でリポジトリに同梱されないため、これを実行する
  までフックは無効）。これは git 側の仕組みなので、エージェントが CLAUDE.md を読むかに依存しない。
- **`scripts/en_entry.py <slug>` / `scripts/check_en_entry.py <slug>`** — EN 写真家ページの slug 単位の
  読む導線・検査導線（読み取り専用）。slug は通称可（`atget`→`eugene-atget`）。共通解決は
  `scripts/en_content.py`。`check_en_entry.py --all` で全 297 件検査（既存不具合は WARN/FAIL で可視化）。
- **preflight の EN ガード（push 時に実効）** — baseline（`origin/main` 等）と比較し、触れた EN slug
  （`en/photographers/*.html` の差分）について：
  - **本文・出典・thesis・リンクの消失**＝HARD（push ブロック）
  - **keyword chip（`ph-kw` / `ph-side-chip`）のリンク退行**＝HARD。baseline でリンク付きだった chip が
    裸 span になる・href が変わると止める（2026-09-13 追加。`--all` 再生成で 28 ページに起きる事故クラス）
  - **JA と EN の §REL 非対称**（人物・運動の slug 集合）＝今回入れた分は HARD / baseline にも在る分は WARN
  - **JA と EN の本文節ラベル（`ph-section__num`）の非対称**＝同じ判定（2026-09-13 追加）
  - sup/cite・リンクの健全性＝WARN。
  - **JSON closure と「EN HTML 直接編集疑い」は 2026-09-13 に削除した**。EN HTML の直接編集が通常手順に
    なったため（`docs/en-html-canon-migration.md` §2a）。
  既存不具合 10 件は「触った時だけ」可視化され、無関係な push はブロックしない（スコープが baseline）。
- **preflight の EN JSON アーカイブ凍結ガード（`check_en_json_frozen()` / 2026-09-15 フェーズF、フェーズ3で物理移動）** —
  `data/archive/photographers-en-content.json` / `data/archive/photographers-en-stage4.json` は
  読み取り専用アーカイブ。`origin/main` から1バイトでも変化すると HARD FAIL する。EN 写真家ページの正本は
  `en/photographers/*.html`。解除は移行監査・緊急rollback時の `ALLOW_EN_JSON_ARCHIVE_WRITE=1` だけ。
- **preflight の EN 写真家入口ガード（`check_en_entry_point`）** — JA `hreflang="en"` の実ページと `build_archive_en.EN_SLUG_BY_ID`／リダイレクト shim を含むビルダー入口の不整合を全カードで検査し、リンク切れ・入口欠落・実ページ二重化を HARD FAIL にする。
- **preflight の旧ドメイン混入検査（`check_legacy_domain` / 2026-08-27 追加）** — 追跡ファイルに
  `eyescosmos.github.io` が現れたら **HARD FAIL（push ブロック）**。本番URLは `eyescosmos.com`
  （2026-08-27 にドメイン移行済み）。ChatGPT素材や過去ページの引き写しで旧URLが再混入するのを止める。
  - 検出は `git grep --fixed-strings`。未追跡ファイルと `.claude/` は対象外
  - 許可リスト（移行の経緯やガード自体を説明する文書なので除外）: `docs/importer-run-log.md` /
    `docs/generators-and-guards.md`（このファイル）/ `docs/seo-index-drop-handoff.md` /
    `scripts/preflight.py` / `SEO_MIGRATION_NOTES.md` / `README.md`
  - 出力は先頭5件＋残り件数。旧URLを見つけたら新ドメインへ直す（`301` で転送はされるが canonical が濁る）
- **preflight の内部デッドリンク検査（`check_internal_dead_links` / 2026-07-30 追加）** — 公開HTMLの
  `href="/….html"` を**URLデコードしてから**実在判定する。
  - **今回変更したページのデッドリンク＝HARD**（push ブロック）。「この変更が入れた事故」と断定できるため
  - **未変更ページの既存デッドリンク＝WARN**（既存ノイズなのでブロックしない）
  - **`KNOWN_MISSING_HREFS`＝既知WARN**。方針決定待ちの `/colophon`（900ページの標準フッター）と
    `/en/colophon.html` を登録済み。**コロフォンページを作る／リンクを外したらこの辞書から削除する**
  - 追加動機：2026-07-30 の0730バッチで ChatGPT素材の §REL が実在しない slug
    （`bernd-hilla-becher` / `sugimoto` / `helen-van-meene`）を指しており、preflight に
    **ファイル実在判定が1つも無かったため機械が検出できず**、単発スクリプトで初めて7箇所見つかった
  - **注意：`movements/` は日本語ファイル名が正**（`モダニズム.html` 等）なので、href のURLデコードを
    忘れると全件デッドリンクに見える。是正するときも**エンコード済みhrefは正常なので直さない**
  - 素材のslug誤りが出たら、**実ページがあるなら slug を是正**（`bernd-hilla-becher`→`becher`、
    `sugimoto`→`hiroshi-sugimoto`、`helen-van-meene`→`hellen-van-meene`）、
    **無いなら裸テキスト**にする（存在しないページへの href を作らない）
- **preflight の EN ガード（写真家以外・2026-06-19 追加）** — 同じ baseline 比較で、触れた
  国別 / 年代・運動 / アーカイブ EN ページにも軽量保護をかける。**正本 JSON のエントリ内容消失＝HARD**
  （国別=`data/country-pages.json` の lead/nameEn/nameJa/codes、アーカイブ=`card-data.json` のカード数・
  id・nameEn/nameJa/href）、**生成物 EN HTML の直接編集疑い（HTML 変更なのに正本 JSON 不変）＝WARN**。
  closure（再生成漏れ）の HARD は写真家のみ。per-slug リーダは追加していない。
  **★2026-09-15（総ざらい フェーズ6）で年代・運動はこの枠から外れた。** EN タクソノミーHTML が正本へ
  昇格したため直接編集疑い WARN は撤去し、JA↔EN の本文節対称性チェックへ置き換えた。
  `data/archive/taxonomy-en-content.json` は `check_en_json_frozen()` の凍結対象。
- **本文消失ガードをブロック経路へ昇格（2026-06-19 追加）** — `scripts/check_content_loss.py` を
  preflight が共通 baseline・`--strict` で実行し取り込む。**写真家リーフ（JA + EN）の明確な本文消失
  （出典 cite / 本文セクション / FIG / thesis / lead の減少）＝HARD**、**構造不変のまま文面だけ変化した
  「書き換えの疑い」＝WARN（ブロックしない）**。これまで push 手順書の手動実行頼みだった JA 写真家 HTML
  （正本）の本文消失が、pre-push で自動ブロックされるようになった。触ったファイルだけが対象＝無関係な
  push はグリーン。`check_content_loss.py` 単体実行（任意 ref と比較）も従来どおり可能。
- **`scripts/intentional-replacements.json`（意図的URL置換の宣言・2026-07-07 追加）** —
  事実の出典/公式URLを新しいものへ**意図的に**差し替えると、旧URLが「本文消失」ガード（上記）で
  HARD FAIL する。従来の回避策は `git push --no-verify` だが、これは preflight の全ガード（写真家id
  重複・GA欠落・EN closure など無関係なものまで）を丸ごと素通しにする too-blunt な手段だった。
  代わりに、この JSON へ `{"slug": "...", "url": "<消えた旧URL>", "reason": "...", "declared": "YYYY-MM-DD"}`
  を1件足すと、`preflight.py` の `check_content_loss_guard()` が **その (slug, url) に一致する消失項目
  だけ**を除外し、他の消失は従来どおり HARD のまま拾う（スコープを1URLに絞る＝ブランケット回避にしない）。
  - **マッチング方式**：`slug` が「消失を報告した file パス」に部分一致 **かつ** `url` が
    「`check_content_loss.py --strict` が出す `− <detail>` 行の文字列」に部分一致、で判定する
    （`scripts/preflight.py` の `_filter_loss_items_by_declarations()`）。**この判定は detail に
    URL 文字列が実際に出る消失種別だけに効く**。`check_content_loss.py` の `detect_losses()` が出す
    「出典 N 件 [cite-3,cite-7]」「本文セクション N 個」等の消失種別は cite番号/件数しか出さず URL を
    含まないため、宣言してもすり抜けを防げない（＝この仕組みは万能の免罪符ではなく、あくまで
    URL がそのまま文字列として現れる場合のスコープド回避）。
  - **自動失効・使い捨て設計**：宣言を明示的に「消す」処理は作っていない。宣言を使って push すると
    ベースラインが `origin/main` へ進み、次回以降の diff ではその URL は基準側にも既に存在する＝
    もう「消失」として検知されなくなる。すると宣言は誰にもマッチしなくなり、preflight が毎回
    **「stale intentional-replacement 宣言（今回の消失検知に一致せず・削除候補）」**を WARN で出す。
    このWARNを見たら宣言をJSONから削除するのがクリーンアップの合図（=自然な使い捨て。TTLやconsumedフラグ
    のような複雑な状態管理は持たせていない）。
  - 消費された宣言は `── INFO（宣言により処理済み・ブロックしない）──` セクションに毎回明示される
    （サイレントに素通りさせない）。
- **SEO / 不可視必須要素の消失ガード（2026-06-19 追加）** — `check_seo_invisible_loss()` が触った公開 HTML
  （GA と同じ範囲）を baseline 比較し、**baseline にあった canonical / JSON-LD / title / meta description /
  data-nosnippet が消失、または hreflang が減った場合＝HARD**。OGP・Twitter の減少・data-nosnippet の部分減・
  新規ページのコア要素欠落＝WARN。元から無いページ・新規ページはブロックしない（段階導入）。stub / backup /
  google確認ファイルは対象外。「既存の SEO/スニペット対策が作業で消える事故」を止めるのが目的（既存穴の全修正は別案件）。
- **分類ページの本文消失ガード（2026-06-19 追加 / 2026-09-15 に EN へ拡張）** — `check_classification_loss()`
  が触った `archive.html` / `eras/*` / `movements/*` と **`en/archive.html` / `en/eras/*` / `en/movements/*`**
  （いずれも HTML が正本）を baseline 比較し、**`<main>` 領域消失・`<h1>` 消失・`pc-card` 数の減少・
  解説文の半減＝HARD**、section 数・リンク数の大幅減・data-nosnippet 減・解説文の15%以上かつ200文字以上の
  減少＝WARN。国別は JSON 正本（再生成で戻る）のため対象外。軽量 HTML メトリクスで明確な消失だけを拾い、
  文言変更だけでは鳴らない。

  **★EN へ拡張した理由（2026-09-15・実測）**: EN 年代・運動は HTML 自身が正本へ昇格して
  **再生成で復元できなくなった**（`build_taxonomy_en.py` は既存を `🛑 REFUSED`）のに、この検知が
  JA だけに掛かっていた。`en/eras/1930.html` の `<h1>` を消しても preflight が素通りすることを実測で確認した。
  同時に**解説文の文字数**メトリクスを追加した。従来は JA・EN どちらも解説文だけの消失を検知できず、
  これは両者に共通の死角だった。文字数はカードを除いて数える —— `en/eras/1930.html` は `<main>` 全体
  15,814 文字に対し解説文は 1,449 文字しかなく、カード込みで測ると解説文を全部消しても14%減にしかならない。
- **JA 写真家ページの SEO 穴検知 WARN（2026-06-19 追加）** — `check_ja_seo_holes()` が触った
  `photographers/*.html` を baseline 比較し、**canonical / OGP / data-nosnippet / hreflang / meta description /
  JSON-LD が「元から無い（付け忘れ・新規ページ）」場合に WARN**。上の消失ガードは「baseline にあったものが
  消えた」検知だが、こちらは「最初から欠けている」検知で役割が違う。**WARN 専用・push は絶対にブロックしない・
  触ったページだけ対象**（無関係な push は鳴らない）。hreflang は noindex ページと EN 不在ページを除外。
  本文だけ修正する場合は、そのページに既に SEO 一式があれば鳴らない（既存 295 ページは全項目あり）。
  - **新規 JA 写真家ページを作るときの最善手：参照実装 `photographers/ansel-adams.html` を丸ごと
    コピーして名前・本文だけ差し替える**。これで canonical/hreflang/OGP/description/JSON-LD/nosnippet/GA が
    最初から入り、かつ**本文レイアウトの正の型**（ABSTRACT → thesis → § WORKS 作品を見る →
    § 背景と時代 → § 表現の核心 → § 代表作・方法・媒体 → § 批評と写真史上の位置 → § REL → § REF → § SRC）
    も最初から入る。ゼロから組むと GA 欠落＝HARD ブロック、残り6項目＝上記 WARN になる。
    （winogrand.html は本文が「解説」1節だけの薄い型なのでコピー元にしない。）
    **コピー後は本文・cite・FIG・§REL・thesis・JSON-LD の実体値（name/生没年/sameAs）を
    すべて新写真家へ全置換し、Adams 残骸が1つも残っていないことを確認する**（本文混入バグ防止）。
  - **既存 JA ページの SEO 穴の冪等フィクサー：`python3 scripts/fill_seo_tags.py --apply`**
    （無指定は dry-run）。canonical/hreflang/nosnippet/OGP/twitter を本文・出典を触らずサージカルに補う。
    **ただし meta description 本文と JSON-LD は生成しない（捏造回避）**。この2つは完成済みページからの
    コピーか手書きで入れる。実行後は `git diff` で対象外混入を確認。
- **EN 分類ページの言語トグル退行ガード（2026-06-24 追加・②）** — `build_taxonomy_en.py` のトグル置換
  regex が v5.1 の anchor 形（`<button class="is-active">JP</button><a href><button>EN</button></a>`）に
  当たらず、en/eras・en/movements を再生成すると言語トグルが**JA ページ型（EN ページなのに JP が active・
  JP が JA へリンクしない）に退行**していた。regex を anchor 形対応に修正＋全再生成済み（commit `7edf89897`）。
  再発防止に **preflight が「en/ 配下のページの `head__lang` に `<button class="is-active">JP</button>` が
  残っていたら fail」**を検査する。EN 分類ページを手編集・再生成したらこのガードでトグル退行が止まる。
- **`scripts/add_photographer.py` ＋ `scripts/photographer-spec.example.json`** — 新規写真家を
  card-data.json／supplement.js／スターマップ bin へ重複ガード付きで投入し、v5.1 カードの
  貼り付け用 HTML と実行コマンドを出力する半自動ヘルパー。**末尾に「次に手作業で埋めるもの」
  チェックリスト（ページ作成／本文・thesis・§REL・cite／EN HTML生成／リンク後処理）を出す**ので、
  それに従えば 1 パスで作れる。
  - **`--scaffold`（`python3 scripts/add_photographer.py <spec.json> --apply --scaffold`）**：
    参照実装 `ansel-adams.html` をコピーし、**機械的に確定できる項目だけ**（slug / canonical /
    hreflang / og:url / JSON-LD Person.url / title / h1 / hero名 / name / 生没年 / 国 / era）を置換した
    **安全な空骨格ページ**を `photographers/<id>.html` に生成する。本文・thesis・出典・cite・FIG・
    description 本文・JSON-LD description は**生成しない（捏造回避）**。Adams 由来の本文・cite・§REL・
    書誌は残らない（hero+main+aside を空骨格に作り替える）。**既存ページは上書きしない**。生成後に
    `check_new_photographer.py --slug <id>` を自動実行し、未記入箇所を WARN 表示する。手コピー時の
    slug 置換ミス・残骸消し残しを無くすのが目的。あとは要素を流し込むだけ。
    **参照実装に slug 固定値を書くとコピー先で必ず壊れる**ため、共通UIの要素解決は runtime で行う。
    サイドバー検索は `input.ph-side-search__input:not([id*=mobile])` と `aria-controls` から入力欄・候補欄を
    解決し、`preflight.py` の `check_sidebar_search_wiring()` が構文に依存せず、script内の検索IDリテラルが
    ページ内IDへ解決できない状態、入力欄の複数化、`aria-controls` の参照切れを HARD FAIL でブロックする。
- **`preflight.check_generated_surface_drift()`**（2026-09-16 追加）— **EN アーカイブ `en/archive.html` と
  国別 JA/EN は出力HTMLが正本ではない**（正本は `archive.html` と `data/country-pages.json`）。
  この3面には写真家ページのような上書き拒否ガードが無いので、出力を直接直すと次の再生成で黙って戻る。
  そこで3本の生成器を `--dry-run` で回し、**正本から再生成した結果と実ファイルを突き合わせる**。
  **今回触った生成物がずれていれば HARD**（手編集の疑い）、**触っていない分は WARN**（再生成忘れ・既存ドリフト）。
  導入時の実測＝96面すべて一致・preflight は +1.8 秒。既存の「生成物を直接編集した疑い」WARN と違い
  ヒューリスティックではないので偽陽性が出ない。
- **`scripts/check_new_photographer.py --slug <slug>`** — 新規／触った写真家ページの**完成検査**
  （構造健全さ＋決定論 cite 整合＋JSON-LD 実体準拠＝JA は Person を要求＋**本文レイアウトの型**
  ＝背景と時代/表現の核心/代表作・方法・媒体/批評と写真史上の位置 に揃っているかの soft ナッジ）。
  slug は通称可。`--strict-new` で不足を一部 HARD 化、`--all` で全ページ可視化。
  `check_photographer_link_integrity.py` とは非重複（曖昧判定は持ち込まない）。preflight にも
  touched-only で軽量統合済み（明確な破損だけ HARD・完成度不足/本文型は WARN・本文型は preflight
  非表示）。**新規ページを作ったら必ずこれを通す**。
- 旧デザイン生成器2本（写真家・アーカイブ）は実行されると物理ガードで中断する（上記）。

### EN 写真家ページ編集の必須フロー — スキップ禁止

**既存ページの修正（通常）:**
1. `en/photographers/<slug>.html` を直接編集する（JSON も builder も使わない）
2. `python3 scripts/check_en_entry.py <slug>` — 対象 slug を検査
3. `python3 scripts/preflight.py` → push（pre-push でも自動実行）

**新規ページの作成:**
1. `python3 scripts/import_chatgpt_photographer.py --slug <slug> --ja JA.html --en EN.html --spec scripts/<slug>-spec.json --apply`（既定位置なら `--spec` 省略可）。通常モードは JA を scaffold-inject し、spec 不在なら書込なし・非0終了
   - JA が既にあり EN だけ足す場合は `python3 scripts/import_chatgpt_photographer.py --slug <slug> --render-en EN.html --apply`
2. `python3 scripts/check_en_entry.py <slug>` — 対象 slug を検査
3. `python3 scripts/preflight.py` → push（EN 出力先が既存なら常に拒否される）

---

## Content storage — CRITICAL
- JA 写真家ページ `photographers/*.html` は HTML 自身が正本。本文・解説・thesis・§REL・出典は HTML を直接編集する。
- EN 写真家ページ `en/photographers/*.html` も、新規・既存とも HTML 自身が正本。JA と同じく直接編集する。
- 新規 EN は importer の通常モードで `extract_bundle(..., "en")` → `render_en_page` を通して直接生成する。
  EN JSON と builder は通常フローでは使わない。
- EN の事実修正は、必要に応じて `data/photographer-essay-overrides.js` の `textEn` も同じ内容にそろえる。

## 手書き追加が再生成で消えないためのルール — CRITICAL

**どこに手書きすれば消えないか（正本の場所）:**

| ページ種別 | 正本（手書きしてよい場所） | 再生成で消えるか |
|---|---|---|
| JA 写真家ページ `photographers/*.html` | **HTML 自身**（JA ジェネレータは実行禁止＋物理ガード） | 消えない |
| EN 写真家ページ `en/photographers/*.html` | **HTML 自身**（2026-09-13〜。builder は module-only） | 消えない |

- **EN 写真家ページの本文系（thesis「この写真家が変えたこと」/ §REL 関連写真家・運動 など）は
  EN HTML に直接書いてよい**（2026-09-13〜）。既存ページを builder で再生成しない限り消えない。
  JA §REL とそろえるのは手作業で、preflight の日英対称性ガードが取りこぼしを HARD で止める。
- **旧安全装置（2026-06-16〜フェーズ2）:** builder CLI の content-loss guard と、2つの
  escape hatch（`ALLOW_EN_REBUILD` / `ALLOW_HAND_MAINTAINED_REBUILD`）は module-only 化で撤去済み。
- `detect_content_loss()` は意図して残している dead code。同じ堅牢シグナルの参照実装として `check_content_loss.py` が名指している。
- **JA 写真家ページは HTML 直接編集が正**。手書き thesis/関連欄はそのまま永続する
  （旧ジェネレータを `ALLOW_LEGACY_PHOTOGRAPHER_GEN=1` で無理に動かさない限り消えない）。

---

## ページ移行・テンプレート差し替え時の必須要素 — CRITICAL

**過去に発生した問題：** 2026-06-08 の v5.1 全ページ移行（コミット 8ab5c9569）で、
新テンプレートに GA タグが含まれておらず、日本語の写真家285・運動31・年代11・
トップ・アーカイブの計測が約3日間止まった（2026-06-11 のコミット 33353c879 で復旧）。

**ルール：デザイン移行・テンプレート差し替え・ページの新版置き換えを行うときは、
見た目のHTMLだけでなく、以下の「不可視の必須要素」を新ページに引き継ぐこと。**

### 引き継ぎ必須要素チェックリスト

1. **Google Analytics**（gtag、ID: `G-2VRTV8BZEJ`）— 全公開ページに必須
2. **meta description / canonical / hreflang（ja・en・x-default）/ OG / Twitter カード**
3. **`<html lang="...">`** の言語属性
4. **data-nosnippet**（UIクローム：ヘッダー・タブ・ツールバー・フィルター・件数表示・
   フッター、カードの pc-top と pc-body__cta）
5. **構造化データ（JSON-LD）** — 旧ページにあった場合
6. `google739a609ca0f00aca.html`（サイト所有権確認ファイル）は削除・変更しない

### 移行後の検証（push 前に必須）

```bash
# GAカバレッジ一覧（リダイレクトスタブとGoogle確認ファイル以外は全数一致すること）
for d in . photographers movements eras countries en en/photographers en/countries en/movements en/eras; do
  tot=$(ls $d/*.html 2>/dev/null | wc -l); has=$(grep -l googletagmanager $d/*.html 2>/dev/null | wc -l);
  echo "$d: $tot total / $has with-GA"; done

# GA欠落の自動補完（冪等。GA済み・リダイレクトスタブ・バックアップ・en/・new-design/ は自動スキップ）
python3 scripts/insert_ga_tags.py
```

- 旧ページと新ページの `<head>` を diff し、消えるメタタグを一つずつ「消してよい」と
  確認できるまで push しない
- GA が不要なのは：リダイレクトスタブ（`noindex` + `http-equiv="refresh"` を両方持つ
  転送専用ページ）、`*-backup.html`、Google 確認ファイルのみ。
  **noindex だけのフルページ（例: fabian-marti, gabriel-orozco）には GA を入れる**
  （noindex は検索除外であって計測除外ではない）
- アーカイブ英語版は `scripts/build_archive_en.py` が SEO メタの日→英変換を含むため、
  日本語 archive.html に必須要素を入れてから再生成すれば英語側にも引き継がれる

## コロフォンのドリフト検知 — `GENERATED_SURFACE_CMDS` に登録（2026-09-17 追加）

コロフォンは `scripts/build_colophon.py` が正本だが、**ドリフト検知の対象外だった**ため
「出力HTMLを手編集しても気づけない／生成器と公開物がずれても気づけない」状態が続いていた。

2026-09-17 に実害を確認した。`build_colophon.py` を回したら**チリと無関係な footer 差分**が出た
＝公開中のコロフォンと生成器が **2026-08-30 からずれていた**（同じコミット内でコロフォンを建てた後に
テンプレ元 `privacy-policy.html` へ `· コロフォン` が入ったため、コロフォンだけ1手遅れた）。
**どのガードも検知していなかった。**

- `build_colophon.py` に **`--dry-run`** を追加（出力形式は `gen_dry_run.DryRunReport` に統一）
- `preflight.GENERATED_SURFACE_CMDS` に `("コロフォン", ["build_colophon.py", "--dry-run"])` を登録
- 受け入れテスト：コロフォン出力から1リンクを手で削除 → **HARD・EXIT 1**。復元で EXIT 0

### ★コロフォンの chrome は `privacy-policy.html` 由来

`build_colophon.py` は `privacy-policy.html` / `en/privacy-policy.html` の chrome を型として使う。
つまり**コロフォンの国ディレクトリは privacy-policy が正本**で、`data/country-pages.json` を読んでいない。

**国を追加したら privacy-policy JA/EN の site-directory にも手で足してからコロフォンを再生成する。**
`privacy-policy.html` はどのスクリプトも生成しない手管理ページなので、直接編集が正しい。

国を1つ増やすと触る場所は4つ:

1. `data/country-pages.json`（レジストリ＝正本）
2. `scripts/generate_country_pages.py` の `COUNTRIES_SELECT` / `SITE_DIR_COUNTRIES`
   （**JAナビはハードコード定数**。EN は registry 駆動なので不要という非対称がある）
3. `privacy-policy.html` / `en/privacy-policy.html` の site-directory（手編集）
4. `python3 scripts/build_colophon.py`（3を反映させる）

## AI開示ブロック（全ページ末尾）— 2026-08-30 導入

各ページの本文末尾（写真家ページは §SRC の直後、その他は最終セクションの直後）に、
制作体制の3行と短縮版を置いている。

```
出典 — 美術館・アーカイブ・専門資料（このページの §SRC に個別記載）
本文執筆 — AI
構成・編集 — 写真の座標 管理人
```

- **正本は `scripts/ai_disclosure.py`**。文面・見た目を直したらここを直して
  `python3 scripts/inject_ai_disclosure.py --all` で全ページへ再適用する。個別HTMLを
  直接編集しても次の適用で戻る。
- ブロックは `<!-- AI-DISCLOSURE -->` … `<!-- /AI-DISCLOSURE -->` で括ってあり、
  挿入は完全に冪等。`strip_block()` は `_insert()` の厳密な逆操作なので、ブロックを
  外すと元のHTMLへ1バイト残さず戻る。注入スクリプトはこれを毎回自己検査していて、
  ブロック以外に差分が出た時点で ABORT する。
- スタイルはインラインで完結させている。写真家ページはCSSがHTML埋め込み、`index.html` は
  サイトCSSを読まないなど、全ページ共通のstylesheetが無いため。`ai-disclosure` class は
  CSS定義を持たないので `preflight.py` の `PERMANENT_ORPHAN_CLASSES` に登録済み。
- **対象外**（意図的）: リダイレクトシム105枚 / `design/` / `cards-archive.html` /
  Search Console 確認ファイル / コロフォン本体2枚。対象は777ページ。
- **生成スクリプトへ配線済み**（新規ページでも自動で入る）:
  `generate_country_pages.py` / `generate_country_pages_en.py` /
  `build_taxonomy_en.py` / `build_archive_en.py` が書き込み直前に `ensure()` を呼ぶ。
  `build_taxonomy_en.py` と `build_archive_en.py` は JA HTML 由来なので、JA版ブロックを
  EN版へ差し替える動きになる（`ensure()` はマーカーで外して入れ直すため言語を問わない）。
  新規 JA 写真家ページは参照実装 `photographers/ansel-adams.html` のコピーで入る。
- **機械ガード**: `preflight.py` の `check_ai_disclosure()` が、全対象ページについて
  ①ブロックの有無 ②文面が正本と一致するか ③フッターにコロフォンリンクがあるか
  ④コロフォン2枚の実在 を HARD FAIL で検査する。修復コマンドはメッセージに出る。

### コロフォン

`/colophon` · `/en/colophon` の実体は `colophon/index.html` / `en/colophon/index.html`。
ディレクトリ + index.html にしているのは、サイト全ページのフッターが拡張子なしの
`/colophon` を指しているため（ディレクトリindexなら確実に解決する）。生成は
`python3 scripts/build_colophon.py`。`privacy-policy.html` の chrome を型にしていて、
SEO一式・GA・検索・フッターはそこから引き継ぐ。sitemap では
`generate_sitemap.py` の `DIRECTORY_INDEX_URLS` が拡張子なしURLへ変換する。

## カード枚数表示の自動同期（`scripts/sync_card_counts.py`）— 2026-09-01 導入

archive 系ページの枚数表示は**すべてベタ書き**で、写真家を追加するたびに手で打ち直されて
きた。結果、実数が 336（写真家305 + 運動31）なのに **316 / 285 / 283 の3種類が併存**して
いた。枚数は `card-data.json` から機械的に導出できるので、一元化した。

**正本は `card-data.json`**（`photographers` / `movements` の要素数。total は合計）。

```bash
python3 scripts/sync_card_counts.py            # 実書き換え
python3 scripts/sync_card_counts.py --check    # 書き換えず、ズレたら exit 1（--dry-run も同義）
```

### 同期する箇所（9規則・5ファイル）

| ファイル | 箇所 |
|---|---|
| `archive.html` / `en/archive.html` / `cards-archive.html` | hero サブタイトル `N PHOTOGRAPHERS · N MOVEMENTS · N TOTAL` |
| 同上 | 結果バー `表示中 N / M`（EN は `Showing N / M`） |
| `archive.html` | meta description / og:description / twitter:description の「写真史をN枚のカードで整理した…写真家N人とNの写真運動を」 |
| `index.html` | meta 3種の「世界と日本の写真家N人とNの写真運動」 |
| `en/index.html` | meta 3種の「Explore N photographers and N photographic movements」 |

- 置換は**数字ベタ打ちの検索置換ではなく正規表現**（`(\d+) PHOTOGRAPHERS · …` 等）。
  次回以降の枚数変化にも効く。
- 規則ごとに**期待マッチ数**を持つ。文言の形が変わってマッチしなくなったら WARN を出す
  （サイレント no-op を作らない）。
- **検算つき**：`card-data.json` と `archive.html` の実カード数（`data-type="photographer"` /
  `data-type="movement"` の出現数）が食い違ったら**何も書かずに FAIL（exit 2）**する。
  食い違いはカード同期そのものの破損（archive 掲載漏れ等）で、枚数だけ書き換えると
  破損を隠してしまうため。
- 存在しないファイル（ローカル専用の `new-design/` 等）は自動で対象外。

### 結果バーの分母バグも同時に是正した

`archive.html` / `en/archive.html` の絞り込み JS には次の2つのバグがあった。

1. 分母がベタ書き（`... / 316`）で、JS は分子しか更新しない
2. 初期表示時に `applyFilters()` が呼ばれない（呼び出しが全てユーザー操作のイベント内）

このため読み込み直後は「316 / 316」、一度フィルターを押して「すべて」に戻すと分子だけ
実数になり **「336 / 316」という壊れた表示**になっていた。対策として分母を
`<span id="total-count">` に出し（sync の置換対象）、IIFE 末尾で `applyFilters()` を1回
呼ぶようにした。RESULT_BAR 正規表現は**旧形（裸数字の分母）にもマッチして新形へ正規化**する。

### ベタ書きの巻き戻り源を塞いだ — 重要

`en/archive.html` は `scripts/build_archive_en.py` が `archive.html` から生成する。その
`JA_DESC`（description 3ペア）と結果バーの置換ペアに **316 / 285 がベタ書き**されており、
HTML だけ直して再生成すると元に戻る状態だった。両方とも数字非依存の正規表現
（`JA_DESC_RE` / `chrome_re`）へ移した。マッチ数が期待と違えば `SystemExit` で止まる。

### 写真家追加時の配線

`scripts/add_photographer.py` の `--apply-surfaces`（JAカード4面の実書込）が終わった直後に
`sync_card_counts()` を呼ぶ。**カードを挿せば枚数表示は自動で増える**。手貼り運用の場合は
末尾ランブックが `python3 scripts/sync_card_counts.py` を案内する。

### 機械ガード

`preflight.py` の **`check_card_counts()`＝HARD FAIL**。表示値と正本がズレていたら push を
ブロックし、メッセージに復旧コマンド `python3 scripts/sync_card_counts.py` を出す
（`check_ai_disclosure()` と同じ「HARD FAIL ＋ 再生成コマンド提示」の型）。

- 規則は `sync_card_counts.py` を import して共有する（二重管理にしない）。
- `card-data.json` と `archive.html` の実カード数が食い違うときは、正しい表示値を決められない
  ので**枚数検査を WARN でスキップ**する（掲載漏れ自体は `check_archive_presence` が別途 WARN
  で拾う）。文言がマッチしない場合も WARN（規則の更新が必要というシグナル）。

## 年代・国ページの掲載漏れ — `check_taxonomy_presence()`＝HARD FAIL（2026-09-05 追加）

**年代ページと国別ページは必須サーフェス**（Daisuke 決定 2026-09-05）。写真家を追加したのに
どちらかに載っていない状態を `preflight.py` の `check_taxonomy_presence()` が **HARD FAIL** で止める。

- 判定は card-data の全 photographer について
  ①`eras/<era>.html` と `en/eras/<era>.html`
  ②`data/country-pages.json` の各 config で `codes ⊆ nationality` なら、その
  `countries/<slug>.html` と `en/countries/<slug>.html`（**二重国籍は該当する全ページが対象**）
- EN 面の href は `jp-漢字` id をそのまま使う規約があるため、**id と JA ページの
  `hreflang="en"` から引いた EN slug のどちらかで載っていれば可**とする
  （`reference_jp_kanji_id_en_shim_convention`。この吸収が無いと日本人17名が全部誤検知になる）
- どの国別 config にも一致しない `nationality` は WARN（config 追加が要るシグナル）
- メッセージに復旧コマンド `add_photographer.py <spec> --apply-surfaces` を出す
- **導入時の実測ベースライン = 4面すべて 0 件**。発火確認も実施（JA年代・EN国それぞれから
  カードリンクを1本消すと HARD で出て、SHA 一致で復元できることを確認済み）

**運動ページ（`movements/`）は対象外**。運動は「その運動の tag を持つ全員を載せる」ページ
（例 `ピクトリアリズム` = 掲載12 / tag12）と、そうでないページ（例 `コンセプチュアルアート`
= 掲載22 / tag105）が混在し、掲載可否がキュレーション判断だから。機械的にそろえると情報が壊れる
（`reference_era_card_tags_are_not_card_data` と同じ構図）。運動ページは
`--apply-surfaces` でも反映されないので、**必要なら手で入れる**。

## 星マップの登録漏れ — `check_star_presence()`＝HARD FAIL（2026-09-07 追加）

トップの星マップ（`index.html` / `en/index.html` の iframe → `design/toptest-extracted.html`）が読むのは
**`design/toptest-assets/` の bin 3本だけ**で、`data/photographers*.js` は読まない。
そのためサイト側の js にだけ足すと星が出ず、しかも静かに落ちる。
`check_star_presence()` が card-data の全 id を bin 3本と突き合わせ、未登録があれば push をブロックする。

- 対象 bin は `STAR_BINS`（`d369d828`=`const PHOTOGRAPHERS`／`d632c32e`=`PHOTOGRAPHERS.push`／
  `dcf38762`=`PHOTOGRAPHER_MANUAL_ADDITIONS`）。**bin 自体が消えていたら別メッセージで HARD**
- id の表記は `id: 'x'`（土台の JS 形）と `"id": "x"`（push分・新規の JSON 形）が混在するので両方拾う。
  **直前が単語文字なら除外する**（本文中の `said: '…'` を id と誤認する実例が1件あった）
- 抽出規則は **JXA（`osascript -l JavaScript`）で bin を実際に eval した結果と 341/341 で一致**
  することを確認済み。`node` はこの環境に無いので、bin を機械的に検証したいときは JXA を使う
- メッセージに復旧手順（`d369d828` の配列末尾へ追記／**座標は書かない**／末尾の空行パディングを消さない）を出す
- **導入時の実測ベースライン = 0件（341/341）**。発火確認も3分岐で実施
  （新規 JSON 形の欠落・土台 JS 形の欠落・bin 消失。いずれも HARD で出て、SHA 一致で復元できることを確認）


## 出典番号（sup-ref）の位置 — `check_supref_punctuation()`＝HARD FAIL（2026-09-16 追加）

2026-09-16 に公開HTML 621枚の出典番号の位置を統一した（`e90cba443`）。その形を不変条件として固定する。
**素材（ChatGPT 生成物）が間違っていても、公開HTMLに入った時点でここが push を止める。**

### 守る形

| | 正 | 誤 |
|---|---|---|
| 句読点との順序 | `…した。<sup …>*1</sup>` / `…here.<sup …>*1</sup>` | `…した<sup …>*1</sup>。` |
| 次の文との区切り | `。<sup …>*1</sup> 次の文`（**半角スペース1個**） | `。<sup …>*1</sup>次の文` |
| 段落の終わり | `。<sup …>*1</sup></p>`（スペース不要） | — |
| Abstract 欄・thesis 欄 | 出典番号を置かない | 置く |

読点「、」とカンマは対象外（2026-09-16 Daisuke 決定）。CSS は足していない。区切りは本文中の実スペース。

### 検査範囲と分岐
- 対象は `photographers` / `movements` / `eras` と、その `en/` 側の計6ディレクトリ。
- **HARD**：①句読点の後ろに番号が無い ②番号の直後が本文なのに区切りが無い
  ③`ph-abstract` / `ph-thesis` ブロック内に `sup-ref` がある。**導入時の実測はすべて0件**。
- **EN の和文句点「。」+ 出典番号は 2026-09-16 に一掃した**（62件 → 0）。`SUPREF_EN_KUTEN_BASELINE = 0`
  なので、1件でも入れば HARD。EN 本文の CJK 残骸そのものは下の `check_en_prose_hygiene()` が見る。
- 発火確認は3分岐すべてで実施済み（talbot を故意に壊して3本ともHARDになること、復元して0件に戻ることを確認）。

### 素材側での担保
源流は `docs/importer-scaffold-inject-spec.md` §13-0 の ChatGPT 自己チェック（5〜8番）と
§14 A-0 の受け取り時 grep。**受け取ったら着手前にこれを打つ**：

```bash
grep -c -E '</sup>[。.]' <素材ディレクトリ>/*.html
```

0以外なら素材を直してもらう（`feedback_material_marker_check_on_receipt` と同じ運用）。


## EN 本文の体裁 — `check_en_prose_hygiene()`＝HARD FAIL（2026-09-16 追加）

EN 写真家76枚に残っていた「日本語版の名残」を一掃した（`docs/importer-run-log.md` 2026-09-16）。
その状態を不変条件にする。対象は `en/photographers` / `en/movements` / `en/eras` の
**`<main>` 内から、出典欄（`ph-sources`）と写真家カード（`pc-*`）を除いた本文**。
出典欄とカードには日本語の資料名・人名が**正しく**入るので、数えると誤検知になる。

### HARD になる4つ

| 分岐 | 内容 |
|---|---|
| 和文記号 | `《》『』。、（）` 等の全角記号が許容数を超える。**EN の作品名の標準は `<i>…</i>`**（実測1,975件/284ページ） |
| 段落頭の `. ` | 前の文の句点が「。」のまま残り、ピリオドだけ次段落の先頭へ落ちた翻訳事故 |
| `</a>` + 英字 | リンク直後の空白抜け。複数形の `</a>s` は除外（`Vortograph</a>s` の1件） |
| `word.Word` | 文末ピリオドの後の空白抜け（`seen.In` → `seen. In`）。テキストノードのみ見るので属性値は無視 |

### 日本語のまま残すもの
`EN_PROSE_FULLWIDTH_ALLOWED = {"「":2, "」":2, "：":2, "、":2, "。":1, "？":1}` が許容する6字。中身は
**asako-narahashi の展覧会名「距離の不在：写真の現在」**（本文に2回）と
**yurie-nagashima の作品名「縫うこと、着ること、語ること。」および展示名（末尾が `？`）**。
新しく日本語の固有名詞を入れるときはこの定数を増やす。**増やさずに入れると HARD で止まる**（それが仕様）。

発火確認は4分岐すべてで実施済み（talbot の EN を故意に壊して4本ともHARD、復元で0件）。

### 素材側での事前チェック
`python3 scripts/import_chatgpt_photographer.py --precheck --slug <slug> --ja JA.html --en EN.html` の
`[STYLE] 表記チェック` が、**着手前に素材のまま**同じ観点を出す（出典番号の位置 / Abstract・thesis 混入 /
EN の和文記号・段落頭の `. ` / `</a>` の空白抜け / `word.Word`）。
素材側で直してもらうのが正。急ぐときは素材を書き換えず一時コピー上で直してから流す。

## 一括再生成の照合 — `scripts/verify_bulk_regen.py`（2026-09-17 追加）

### なぜ要るか — ドリフト検知は「正本が正しいか」を見ていない

`preflight.check_generated_surface_drift()` が照合しているのは

```
出力HTML == 生成器(正本)      ← これだけ
正本の中身が正しいか           ← 誰も見ていない
```

の1方向だけ。**正本を間違えて再生成すると、出力は正本と完全に整合するので preflight は緑になる。**

2026-09-17 に実証した（作業後は復元済み）:

| 注入した誤り | `check_content_loss` | `preflight` | `verify_bulk_regen` |
|---|---|---|---|
| 出力HTMLを手編集（コロフォンから1リンク削除） | EXIT 0 | **EXIT 1（HARD）** | — |
| **正本 `data/country-pages.json` の `mali.nameJa` を誤記 → 再生成** | EXIT 0 | **EXIT 0（緑）** | **FAIL・該当2枚を名指し** |
| **正本のチリ lead をベネズエラ文面へ → 再生成** | EXIT 0 | **EXIT 0（緑）** | （同型） |

2行目・3行目が穴。**日英で内容が食い違ったまま push 前チェックを素通りする。**
生成物は正本1行が最大66枚へ伝播するので、写真家ページ（間違えても1枚）と爆発半径が桁違い。

### 使う場面

**正本を編集して一括再生成したとき（国の追加・lead 文面の変更・chrome の差し替え等）。**
写真家1名追加のような通常運用では要らない（触る生成物が少なく、差分を直接読める）。

```bash
python3 scripts/verify_bulk_regen.py --since HEAD \
    --expect '<a[^>]*countries/chile\.html[^>]*>[^<]*</a>' \
    --paths countries en/countries
```

各ファイルについて **旧・新の両方から `--expect` 該当箇所を落とした結果が完全一致**すれば OK。
両側から落とすのは、元からあった該当箇所を相殺するため（片側だけだと、既存の該当箇所が
新側でだけ剥がれて誤検知する。2026-09-17 に privacy-policy の footer で実際に踏んだ）。
あわせて該当箇所が**減っていない**ことも見る（削除は「意図した変更」に含めない）。
一致しなければ「意図の外側の変更」＝ FAIL（EXIT 1）で、該当ファイルと差分行を出す。

### ★`--expect` は挿入された要素まるごとを書く

キーワードだけ（`--expect 'chile'`）にすると文字だけが剥がれて
`<a href="/countries/.html">チリ</a>` の殻が残り、**必ず FAIL する**（初回実行で実際に踏んだ）。
**タグの開きから閉じまでを含める。** FAIL したらまず `--expect` が狭すぎないかを疑い、
正したうえでなお FAIL するならそれは本物の差分。

### 実績

チリ追加（`611197549`）の66枚を後から検算 → **意図どおり66 / 新規2 / 意図の外0**。
これは当時 監督が手で書いた照合と同じ結論で、その手作業を置き換えるのが本スクリプト。

## 旧生成器 `generate_taxonomy_pages.py` の上書き防止（2026-12-30）

`main()` は旧デザインで年代・運動・国別の JA/EN を上書きする（複製で実行し258ファイルの変更を実測。
preflight は HARD FAIL で止めるが、未コミットの直しは失われる）。既定で `🛑 REFUSED`・終了コード1。
`link_country_keywords.py` が `COUNTRY_BASE_META` を import しているので削除はしない（import は影響なし）。
