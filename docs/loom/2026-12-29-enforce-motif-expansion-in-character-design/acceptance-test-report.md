# 讓角色設計在探索外觀時確實啟動母題展開與詞庫抽樣 — what I tried and what happened

Tried on 2026-12-30, in a clean copy of the project at a56a02e. How I tried each line and what came back: `docs/loom/2026-12-29-enforce-motif-expansion-in-character-design/evidence/acceptance-test-evidence.md`.

## What you asked for, one line at a time

| # | What you asked for | Verdict | What happened | Re-run |
|---|---|---|---|---|
| 1 | 針對非刻意普通、且外觀尚未定案的角色設計請求（包含已有明確時代與職業的一句話點子），在進入外觀造型探索時，角色設計會明確啟動母題展開，不再略過。 | works | 技能規則與階段說明已改為明確啟動整體角色模式的母題展開，不再侷限於模糊敘述；相關自動化測試 51 項全數通過。 | — |
| 2 | 母題展開在整體角色提案模式下，對未定型外觀探索會基於典型做變化（不禁用典型底座，但避免照搬單一常見標準套組），並實際運用本地詞庫查詢與隨機抽樣產生具差異的整合造型提案，同時保留「不拼裝雜亂部位、不強制反差、提案與已確認標籤分離」的原則。 | works | 整體角色模式已移除「僅在有用時才查詞庫」的豁免，明確要求以典型為底座做變化、執行記錄查詢與隨機抽樣、避免拼裝與強制反差，並把提案與已確認標籤分開；相關自動化測試全數通過。 | — |
| 3 | 刻意普通角色、外觀已由使用者完整定案、以及既有角色的局部修改，仍維持原有簡化或局部路徑，不額外強制啟動整體抽樣。 | works | 技能規則明確保留這三類情境的豁免，維持原本簡化或局部修改路徑；相關自動化測試全數通過。 | — |
| 4 | 當本地詞庫無法使用時，流程仍可完成候選提案，並明確告知未執行詞庫查詢與抽樣、不虛構任何標籤。 | works | 角色設計與母題展開兩端皆有離線失敗時的退回規則，會繼續提出變化候選、明說未執行查詢與抽樣，且不虛構標籤；相關自動化測試全數通過。 | — |
| 5 | 既有的 `concept-design` 或單一分類母題展開呼叫行為維持不受破壞。 | works | 預設的單一分類三軌流程與 `concept-design` 呼叫方式未被修改，技能間的封裝邊界也保持完整；相關自動化測試全數通過。 | — |

## 對你既有的資料做了什麼 (what this did to data you already had)

Nothing — it only touched files this change created. 本次只修改角色設計與母題展開的技能規則文件、對應測試與本次變更文件，未更動詞庫資料、產圖流程或任何已保存的角色檔案。

## I decided for you

Nothing — every choice was either yours or forced.

## Problems that were there before this change

Nothing — no older problem was found.

## Changed code that no test runs

Nothing — an automated test runs every program that changed.

## Steps you told me to skip

Nothing — no step was skipped.

## Things I am not sure you want

Nothing.
