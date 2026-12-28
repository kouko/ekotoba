# 新增 motif-expansion skill 並以嚴格封裝串接角色與場景設計
originator: kouko
kind: product
needs-design: no — new skill documentation and cross-skill delegation; no CLI or dataset schema changes.
status: confirmed 2026-12-28
intent_confirmed_sha: f52e28e2ec87263800fca929bdad94cc7f8102a5
publication: automatic — authorized 2026-12-28 by kouko

## Problem
目前在進行角色或場景設計時，雖然已經有離線詞庫查詢工具可以找單詞與具體設計款，但缺少一套獨立、可共用的「從抽象情境展開成具體備選清單」的方法論。這導致 AI 容易只挑選最保守、最符合考據的單一款式，而讓設計過於合理化而缺乏記憶點；同時，大型角色設計若直接跨讀其他 skill 的內部檔案，會造成高耦合與主對話上下文膨脹。

## Proposed outcome
新增獨立的 `motif-expansion`（モチーフ展開）skill，採嚴格封裝設計，作為角色設計、場景設計與未來其他 skill 的共用展開層：

1. **先名詞定義（附日文原文），再敘述流程**：在展開方法論前明確定義 `記号化`、`掛け合わせ／ギャップ`、`ケレン味・嘘`、`リアリティ vs リアリズム`、`引き算`，並區分「流派 A：角色／演出優先」與「流派 B：世界觀／考據優先」。
2. **支援視覺與非視覺雙軌展開**：
   - 視覺元素（家具、道具、服裝、髮型、光色等）：以 `visual-lexicon` 為第一參考來源（搭配使用者輸入或網路搜尋補充，並明確標示來源），產出「① 考據合理款／② 符號印象款／③ 反差混搭款」三方向備選清單。
   - 非視覺設定（性格、行動原理、習慣、口癖等）：沿用同一套三方向框架展開，必要時對應回可見的行為或外觀線索。
3. **防破綻護欄與大規模分流**：反差款限單維度破格並必填說服力理由（`リアリティ`）；使用者已明確指定寫實或特定款式時不強制反刻板；3 個以上類別的大型任務可交由平行子代理執行，只回傳精簡的三方向備選清單。
4. **嚴格封裝串接**：`character-design`（流派 A）與 `concept-design`（流派 B）改為透過呼叫 `motif-expansion` 取得備選清單，不跨讀其內部規則檔案。

預期異動檔案：
- `plugin/skills/motif-expansion/SKILL.md`
- `plugin/skills/character-design/SKILL.md`
- `plugin/skills/concept-design/SKILL.md`
- `plugin/.claude-plugin/plugin.json`
- `README.md`
- `tests/test_motif_expansion.py`
- `docs/loom/intent/2026-12-28-motif-expansion-skill.md`

## Acceptance
1. `plugin/skills/motif-expansion/SKILL.md` 存在，章節順序為「名詞定義（附日文原文）→ 展開流程 → 護欄與輸出格式」，且同時涵蓋視覺元素與非視覺設定。
2. `motif-expansion` 明確以 `visual-lexicon` 為第一參考來源，並允許使用者輸入與網路搜尋作為補充來源（標註來源）。
3. `character-design` 與 `concept-design` 皆以名稱委派 `motif-expansion`，分別標明流派 A（角色優先＋剪影／3 色減法）與流派 B（場景優先＋全場 1–2 焦點破格），不跨讀內部檔案路徑。
4. 新增內容統一使用「Danbooru 標籤」，不使用「動漫標籤」。

## Constraints
- 不修改詞庫資料集或 `ekotoba` CLI 程式碼。
- 不在此變更中批次改名既有 CLI 輸出的「動漫標籤」。

## Out of scope
- 批次將全 repo 既有檔案與測試的「動漫標籤」改名為「Danbooru 標籤」（另開變更處理）。

## Open questions
- none
