# Gate 2 Novelty Receipt — `targets/kullmann-1408.0629-elimlit`

- **Checked UTC:** `2026-12-13T00:47Z` – `2026-12-13T00:49Z` (delta check building on `targets/kullmann-1408.0629-vertdeghyp/notes/novelty-gate2.md`, `2026-12-13T00:38Z`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing proof that literal elimination in $\mathcal{SMU}$ (`arXiv:1408.0629v5`, Jan 20, 2017, §1.5.1 `Question que:elimlit` Part 1, L2717–2719) is in $\mathsf{AC}^0 \subseteq \mathsf{L} \subseteq \mathsf{P}$ (refuting conjectured $\mathsf{NP}$-completeness unless $\mathsf{P}=\mathsf{NP}$) found across any checked source.

## Sources & Exact Queries

1. **Baseline carried over from `kullmann-1408.0629-vertdeghyp/notes/novelty-gate2.md` (`00:38Z`, <12 min prior):** `arXiv:1408.0629v5` latest, `5/5` `SAT'11` OpenCitations citers cleared, `isitsolved` `1408.0629` shows only our own sibling `IIS-C-2777`/`2778`.
2. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "elimlit|que:elimlit|literal elimination.*smu|saturated minimally unsatisfiable" RESULTS.md` -> `0`; 4 sibling `1408.0629` targets are completely disjoint.
3. **Delta `novelty_grep.py` across snapshots:** `"elimlit"`, `"lem:uhit1l"`, `"SMU"`, `"saturated minimally unsatisfiable"` -> `0` relevant hits.
4. **Delta live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"elimlit"`, `"saturated minimally unsatisfiable"`, `"literal elimination SMU"` -> `counts={}` on all 3.
5. **Delta live GitHub (`gh search code`):** `'"saturated minimally unsatisfiable" "AC0" OR "polynomial" OR "NP-complete"'` -> `0` hits; `"elimlit"` -> unrelated compiler identifiers.
6. **Delta live Web Search (`google_search`, 2 queries):** `"elimlit" OR "saturated minimally unsatisfiable" ...`, `"Kullmann" "Zhao" "SMU" "literal" ...` -> zero hits resolving `que:elimlit` Part 1.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
- **Scope note for `check`/`audit`:** Confirm `PROOF.md` strictly scopes the theorem to **Part 1** (concrete pair `(F, C, x)` in $\mathcal{SMU}$) and explicitly leaves **Part 2** (general $\mathcal{MU}$ marginality `coNP`-completeness) open.
