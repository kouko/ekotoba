# ekotoba

[繁体字中国語](README.zh-TW.md) | [English](README.md) | 日本語

中国語・日本語・英語で視覚語彙を検索し、画像生成に使う英語の表現と Danbooru タグを見つけます。見た目だけの説明でも検索できます。会話でキャラクターをデザインして再利用可能な文字設定として保存したり、絵のアイデアひとつを、その一枚の完全な文字設定へ発展させることもできます。

## プロジェクトの目的

ekotoba は、Claude Code、Codex および Antigravity (agy) に対応した視覚語彙プラグインです。提供します：

- 語彙タグの検索（画風、構図、ライティング、髪型など）に多言語名で対応
- キャラクターを多段階の会話でデザイン（人物と魅力 → ラフ案 → 案の選択と発展 → 細部の詰めと検証）。物語なしで、頭部と髪型全体の調和を優先した文字の外見設定も可能。基本表情と代表的なポーズは任意
- キャラクターの衣装をデザイン／修正し、配色設計もサポート
- 絵のアイデアひとつを、物語・構図・光・色を含む一枚の完全な文字設定へ発展
- モチーフを視覚・非視覚の設定で展開
- データセット内容の検索と検証

**データセット**：15,045 語彙（17 カテゴリ）、1,627 キャラクター類型、1,373 クリエイター
- 1,012 種の画風レコード；149 種の定番画風は検証済み；さらに 43 種は特徴のみ検証済み
- 2,614 語の検証済み構図・ライティング・撮影・配色・色名・デザイン・衣装・髪の語彙
- 133 人の検証済みクリエイター
- 1,627 種のキャラクター類型；全 4,765 項目中 71 項目が検証済み

色名（例：朱紅）と配色の組み合わせは、それぞれ中国語・日本語・韓国語・ヨーロッパ・多文化の各グループに分かれています。同じ色名でも文化ごとに一つの項目を持ち、名前の由来、地域、時代、歴史的背景、文化的意味、見た目、参考色コードを記録します。配色の組み合わせは構成する色を列挙します。ソースが説明していない欄は空欄のままです。どちらも今すぐ検索できますが、語彙は収集途中なので見つからない場合もあります。

## インストール

### Claude Code
```sh
claude plugin marketplace add kouko/ekotoba
claude plugin install ekotoba@ekotoba
```

### Codex
```sh
codex plugin marketplace add kouko/ekotoba
codex plugin add ekotoba@ekotoba
```

### Antigravity (agy)
```sh
agy plugin install https://github.com/kouko/ekotoba
```

ローカルコピーが既にある場合、最初の行はフォルダパスでも構いません（例：`claude plugin marketplace add ./ekotoba`）。
インストール後はエージェントを再起動します。

最新版へ更新：

```sh
# Claude Code
claude plugin marketplace update ekotoba
claude plugin update ekotoba@ekotoba

# Codex
codex plugin marketplace update ekotoba
codex plugin add ekotoba@ekotoba

# agy
agy plugin install https://github.com/kouko/ekotoba
```

## 同梱スキル

| スキル | 機能概要 |
|---|---|
| `visual-lexicon` | 語彙タグの検索（画風、構図、ライティング、色名と配色の組み合わせ、デザイン、衣装、髪型）；名前/ID/条件で検索；タグの有無を確認；スタイル、類型、クリエイターをフィルタで一覧、地域と時代で色名を一覧 |
| `character-design` | キャラクターを 4 段階でデザイン：人物と魅力 → ラフ案 → 案の選択と発展 → 細部の詰めと検証；`characters/<名前>.md` に保存；タグ検索に visual-lexicon を使用 |
| `appearance-design` | 物語なしで顔・各パーツ・髪型全体を文字で調和させる；出典・条件・限界つきの構成の手がかりを厳選したカタログを参照；基本表情と代表的なポーズは任意で、通常のキャラクター設定ファイルとして保存可能；画像や画像用プロンプトは生成しない；物語や衣装は character-design か costume-design に任せる |
| `costume-design` | キャラクター用でも独立アイデア用でも衣装をデザイン／修正；新しい衣装、シルエット、ディテール層の追加；visual-lexicon の語彙・タグ検索を使用；character-design から呼び出し可能 |
| `color-design` | 横断的な配色デザインと色替え比較；専門リファレンス 6 モジュール、重ねられる 4 ストラテジー、1〜N 色の柔軟性、4 つのチェック；オフライン パレットコーパス（パレット 1,609 組＋日本・中国伝統色 372 色）；`palettes/<名前>.md` として保存；costume-design、character-design、picture-design から呼び出し可能 |
| `picture-design` | 絵のアイデアひとつを、物語・感情・小物・構図・光・色を含む一枚の文字設定へ発展；AI 補完部分とユーザー決定部分を明示；`scenes/<タイトル>.md` に保存；タグ検索に visual-lexicon を使用 |
| `motif-expansion` | 独立した厳格カプセル化の代替展開レイヤー：視覚要素（第一の参照源は visual-lexicon、ユーザー入力と Web 検索も可）と非視覚の設定（性格、行動原理、習慣）に対応；中核用語を定義；カテゴリごとに既定で 3 方向を提示；appearance-design、costume-design、picture-design から呼び出し可能 |
| `design-flow` | デザイン系スキルが共有する薄い進行役：成功基準つきのブリーフ、判定つきのステージゲート、判断記録、変更の規律；ドメインスキルからも、複数アセットをまたぐプロジェクトで直接も使用可能；アセット自体は設計しない |

---

MIT License。データ出典のライセンスは `plugin/skills/visual-lexicon/NOTICES.md` と `plugin/skills/color-design/NOTICES.md` にあります。
