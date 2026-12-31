# 建立 color-design 離線開源色票庫、數學貼標 ETL 與隨機抽樣工具
originator: kouko
kind: product
needs-design: yes — 新增 color-design 離線開源色票庫、數學自動貼標 ETL 管線與離線查詢／隨機抽樣工具，現有規格尚未涵蓋
status: confirmed 2026-12-30
intent_confirmed_sha: 348626a611412fec6533ccf66e2fa91dae0c211d
publication: automatic — authorized 2026-12-30 by kouko

## Problem

目前進行配色設計時，雖然已經有完整的方法論與檢查規則，但仍完全仰賴模型從零推算色碼，缺少經過人類美學驗證的離線經典色票與傳統色名作為起點，也沒有真正的機械隨機抽樣機制，長期使用容易重複出現相似的顏色組合。此外，多數現代開源色票沒有固定名稱或面積比例，並不適合硬塞進以一詞一義為主的既有詞彙庫裡。

## Proposed outcome

建立純 Python 標準庫、可確定性重現的開源色票 ETL 管線與數學自動貼標引擎，將已核對開源授權的 4 個色票組合庫與 2 個跨文化傳統色名庫離線打包至 `color-design`，並提供零依賴離線查詢與機械隨機抽樣工具：

1. **開源色票與傳統色名離線庫**：
   - 收錄已核對授權的 4 個色票組合庫（和田三造《配色総鑑》348 組 MIT、`kgolid/chromotome` MIT、`Experience-Monks/nice-color-palettes` 992 組 MIT、`secondrealm/primitives` 100 組 MIT）與 2 個傳統色名庫（`xiaohk/nippon-colors` MIT、`SelinLee` 中國傳統色 MIT/CC-BY-4.0）。
   - 於 `plugin/skills/color-design/data/sources.json` 完整記錄來源 URL、授權與筆數，不含未授權來源。
2. **純數學自動貼標 ETL（嚴格分欄）**：
   - `computed_metrics`：確定性計算 OKLCH / Rec. 709 明度、明度差、彩度、色相策略、暖冷、色數、PBR 安全區、暈染風險與色覺友善。
   - `estimated_feel`：明標近似估算的 Ou & Luo 3 軸感官座標、離散張力與 8 大象限。
   - `source_tags`：原樣保留原資料情緒、時代與文化語意。
3. **離線零依賴查詢與抽樣工具（`plugin/skills/color-design/bin/palette`）**：
   - 支援依色數、明度、策略、暖冷、象限、來源、安全旗標與標籤篩選，支援 `--sample N` 機械隨機抽樣與色名／`#HEX` 最近傳統色查詢。
4. **整合進 `color-design`**：
   - 開放試色時優先取用離線經典色票與抽樣，工具不可用時優雅降級回純內建 6 模組策略；不修改 `visual-lexicon` 既有詞庫資料。

```mermaid
flowchart TD
    A[6 個已核對授權開源資料集] --> B[pipeline/palettes.py 確定性 ETL]
    B --> C[plugin/skills/color-design/data/palettes.jsonl + colors.jsonl + sources.json]
    C --> D[plugin/skills/color-design/bin/palette 離線 CLI]
    D --> E[color-design 開放試色 --sample 與色名反查]
    E --> F[4 層可疊加調整 + 4 項檢查]
```

預計涉及檔案（依目前儲存庫狀態估算；無刪除既有檔案）：
- 新增：`pipeline/palettes.py`、`plugin/skills/color-design/data/palettes.jsonl`、`colors.jsonl`、`sources.json`、`plugin/skills/color-design/bin/palette`、`tests/test_palette_etl.py`、`docs/loom/intent/2026-12-30-color-design-palette-corpus-and-etl.md` 及 `docs/loom/2026-12-30-color-design-palette-corpus-and-etl/` 下規格、計畫、審查與驗收紀錄。
- 修改：`plugin/skills/color-design/SKILL.md`、`README.md`、`tests/test_color_design.py`。

## Acceptance

1. 建立純 Python 標準庫的色票 ETL 管線，能將已核對開源授權的 4 個色票組合庫（和田三造、`chromotome`、`nice-color-palettes`、`primitives`）與 2 個傳統色名庫（日／中）正規化並產出 `plugin/skills/color-design/data/` 下的離線資料集與 `sources.json`（每筆來源附 URL 與授權，無未授權來源）。
2. 每筆色票紀錄都具備確定性計算的 `computed_metrics`（Rec. 709 / OKLCH 明度、明度差、彩度、色相策略、暖冷、色數、PBR 安全區、暈染風險、色覺友善）、明確標示估算的 `estimated_feel`（Ou & Luo 3 軸＋張力）與獨立保留的 `source_tags`，重跑 ETL 輸出位元組完全一致。
3. 提供零外部依賴的離線 CLI（`plugin/skills/color-design/bin/palette`），支援依條件篩選、真正的 Python `--sample N` 機械隨機抽樣與單色／傳統色名查詢，並輸出 JSON 或易讀格式。
4. `color-design` 技能整合該離線查詢工具作為開放試色與色名查詢起點（工具不可用時維持純內建策略優雅降級），且不修改 `visual-lexicon` 既有的詞庫資料集或破壞其他技能測試。

## Constraints

- 遵守既有已確認的產品原則（`PRINCIPLES.md`）：標籤正確、來源清楚、可離線查詢、查詢快速。
- ETL 與離線 CLI 僅使用 Python 標準庫（零第三方依賴）。
- 不修改 `plugin/skills/visual-lexicon/data/` 既有詞庫資料。
- 遵守 `tests/test_plugin.py` 單層子資料夾規則（不於 `plugin/skills/color-design/` 內產生多層嵌套資料夾或 `__pycache__`）。

## Value case

- 受益者：kouko（進行開放試色、復古／現代經典色票抽樣與傳統色名查詢時）。
- 結論：GO — 以開源驗證過的經典色票＋確定性數學貼標＋機械隨機抽樣，根除模型只從零猜色碼的單調問題。

## Out of scope

- 收錄無開源授權的 repo 或爬蟲商業網站（Coolors、Adobe Color 等）。
- 收錄 `boltuix/color-pedia`（5 萬筆）等龐大未篩選爬蟲集。
- 修改 `visual-lexicon` schema 或遷移既有色名。

## Open questions

- none
