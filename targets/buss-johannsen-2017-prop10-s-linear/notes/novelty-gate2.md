# Gate 2 Novelty Receipt — `targets/buss-johannsen-2017-prop10-s-linear`

- **Checked UTC:** `2026-12-13T01:06Z` – `2026-12-13T01:08Z` (building on freshness receipt `notes/novelty-refresh-2026-12-13.md`, `00:38Z`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing proof that s-linear resolution improves Buss–Johannsen Proposition 10 to $O(n^3)$ on $\Gamma^{*y}$ (or effectively p-simulates general resolution via $\Gamma \mapsto \Gamma^{*y}$; `DOI:10.3233/SAT190112` §2 p. 7) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "prop10-s-linear|proposition 10.*s-linear|s-linear.*effective" RESULTS.md` -> `0`; disjoint from `Lean-checked` sibling `buss-johannsen-2017-s-linear-ord`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 10` across `780` files):** `0` relevant hits for `s-linear`, `Buss Yolcu`, `SAT190112`.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"Buss Yolcu regular resolution"` -> `counts={}`; `"s-linear resolution"` -> unrelated hits.
4. **Live GitHub (`gh search code`):** `'"s-linear" "resolution" "simulate"'` -> `0` hits.
5. **Live arXiv + Full PDF Check (`tools/arxiv_fetch.py` + `pdftotext`):**
   - `Buss & Yolcu` (`arXiv:2402.15871v1` / *IPL* 186:106489, 2024): downloaded & searched PDF directly — proves *regular* resolution effectively simulates resolution; cites `[BJ16]` **only** for unrestricted linear resolution (L63), with **zero** mention of `s-linear`!
6. **OpenCitations (`10.3233/sat190112`, `00:38Z` receipt):** **4/4** citers resolved (`10.1016/j.ipl.2024.106489`, `LIPIcs.CP.2022.12`, `10.1007/s10601-023-09365-0`, `10.1007/s00153-021-00806-2`).
7. **Live Web Search (`google_search`):** `"Buss" "Yolcu" "Regular resolution effectively simulates resolution" "s-linear" OR "linear"` -> zero hits resolving s-linear Prop. 10.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
- **Scope note for `check`/`audit`:** Verify `PROOF.md` matches Buss–Johannsen Definition 9 ($\Gamma^{*y}$) and strict s-linear subsumption ($C_{i+1} \subsetneq C_i$ or $C_{i+1} \subseteq C_i$ — note check/audit both!) for arbitrarily non-regular input derivations and non-empty target clauses $C$ with pure literals $Y \neq \emptyset$.
