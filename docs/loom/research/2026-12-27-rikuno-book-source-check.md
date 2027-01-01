# RIKUNO source check

Source: RIKUNO 《日本动漫绘画中的人物设计》 (local PDF copy, not in repo).

Read-only inspection on 2026-12-27. 226 PDF pages, image-only. Printed page = PDF page minus 8 for the inspected numbered body pages. Read the front matter and contents, and selected relevant printed pages 2, 6, 9, 18, 38, 50, 54, 68–71, 82–86. This is a targeted chapter inspection, not a complete reading of the book. Pages were rendered with pdftoppm and visually inspected; no text extraction claims.

## Relevant content and evidence limits

| Printed pages | What the source says | Relevance and limits |
|---|---|---|
| 6 | Quality is judged comparatively and according to production needs. | Compare proposals against the same brief; does not establish a universal quality metric. |
| 9 | Dismissing other successful artists wholesale impedes learning. | Learning attitude, not an ideation algorithm. |
| 18 | Seek feedback beyond one's own taste when designing characters. | Useful for external validation; not a reason to optimize only majority preference. |
| 38, 50 | Reports 48 people's ratings, and discusses strong positive/negative reactions and niche appeal. | Small author-reported preference exercise. Popularity, distinctness, identity recognition and recall are different outcomes. No representative present-day market inference. |
| 54 | Mascot design takes many drafts; physical shape, flexibility and consistent properties need to be decided. | Supports iteration plus continuity. Does not prove probability prompting works. |
| 68–71 | Introduces the author's F-value taxonomy for fantasy tolerance and fit between audience/world and visual design. Explicitly grounded in personal judgment and experience. | Use qualitative world/audience fit. Do not adopt the numerical scale as calibrated measurement: it mixes fantasy, genre, romance and subculture, with sweeping audience claims unsupported by the material inspected. |
| 82–84 | Presents a law-personification project, including objects and motifs that visually symbolize concepts. | Concrete example of thematic translation, not evidence that this is a universally best process. Do not copy the pictured characters. |
| 85–86 | Proposes a popular-element theory; reports selecting popular characters from 600 own designs and tabulating common elements. | Conditional frequencies among selected successful examples do not show that adding the element causes success. No matched baseline, causal validation or transfer to our character task was established in these pages. Do not turn the percentages into LLM sampling probabilities or an instruction to add 30-plus ornaments. |

## Assessment for ekotoba

Useful complement to Namiki: multiple visual drafts, feedback with an explicit audience/brief, consistent physical rules, thematic objects, and a ceiling on exaggeration appropriate to the world. It does not replace the narrative core or supply evidence for Mandalart plus verbalized probabilities.

Our desired outcome is memorable identity across image scales and outfits, not simply the author's popularity objective. A frequency-driven checklist risks recreating the generic fashionable character we are trying to escape. Treat the tables as historical examples to analyze rather than a design recipe.

## Applied experiment

See `2026-12-27-motif-trial/notes.md` and `image-prompt.txt` (`comparison.png` was a local trial output and is not included in the repo). Three proposals share the narrative core, with different motif systems. Their modern setting constrains exaggeration qualitatively. Neither the F numbers nor the popularity-element percentages were used.

Visual inspection of the generated sheet: A has the intended long narrow outline, repair masses, stepped cropped hair and ring folio; B repeats folded planes at collar, pocket and wallet; C has a broad rust vest, braid and rigid case. All feet and separate face studies are visible. Deviations: A's folio is portrait rather than the requested landscape format; C holds both handles rather than leaving one free, losing the handover signal. Faces share substantial construction despite eyebrow/hair differences. The three mouths remain similarly flat, so facial differentiation is still weak. No pure silhouette, grayscale, timed recognition, outfit-transfer or repeat-generation test has been performed. The concepts differ visibly; superiority over prior workflows remains unestablished.
