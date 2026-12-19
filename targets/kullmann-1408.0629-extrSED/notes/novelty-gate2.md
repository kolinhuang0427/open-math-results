# Gate 2 Novelty Receipt — `targets/kullmann-1408.0629-extrSED`

- **Checked UTC:** `2026-12-13T00:54Z` – `2026-12-13T00:56Z` (delta check building on `targets/kullmann-1408.0629-vertdeghyp/notes/novelty-gate2.md`, `2026-12-13T00:38Z`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing refutation of Kullmann–Zhao (`arXiv:1408.0629v5`, Jan 20, 2017, §12 `Question que:extrSED`, L4072–4074) found across any checked source.

## Sources & Exact Queries

1. **Baseline carried over from `kullmann-1408.0629-vertdeghyp/notes/novelty-gate2.md` (`00:38Z`, <18 min prior):** `arXiv:1408.0629v5` latest, `5/5` `SAT'11` OpenCitations citers cleared, `isitsolved` `1408.0629` shows only our own sibling `IIS-C-2777`/`2778`.
2. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "extrSED|exp:consharpness|thm:supminvdegk6|mnM\(6\)" RESULTS.md` -> `0`; 6 sibling `1408.0629` targets are disjoint.
3. **Delta `novelty_grep.py` across snapshots:** `"extrSED"`, `"consharpness"`, `"supminvdegk6"`, `"mnM"` -> `0` relevant hits.
4. **Delta live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"extrSED"`, `"mnM Kullmann"`, `"Kullmann surplus 5"` -> `counts={}`.
5. **Delta live GitHub (`gh search code`):** `"extrSED"` -> 5 unrelated software/OCR hits.
6. **Delta live Web Search (`google_search`, 2 queries):** `"extrSED" OR "consharpness" OR "mnM(6)" ...`, `"Kullmann" "Zhao" "surplus" "deficiency 6" ...` -> `0` relevant hits.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
- **Scope note for `check`/`audit`:** Verify `F_0` matches `arXiv:1408.0629v5`'s exact `def:surp` (multi-clause-set restriction `F[V']`), `UHIT'`, `SMU'`, `MU'_{δ=6}`, `VMU`, and `mnM(6) = 8` (`thm:supminvdegk6` L4447–4449), and check that `s=1..` infinite chain preserves `UHIT/SMU/VMU/μvd=8/surp=5`.
