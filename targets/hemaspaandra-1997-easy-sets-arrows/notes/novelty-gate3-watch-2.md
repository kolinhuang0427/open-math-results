# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/hemaspaandra-1997-easy-sets-arrows/`
- **Primary Source:** Lane A. Hemaspaandra, Jörg Rothe, and Gerd Wechsung, *"Easy Sets and Hard Certificate Schemes"*, `arXiv:cs/9907035v1` (*Acta Informatica* **34**(11):859–879, 1997, DOI `10.1007/s002360050109`), Section 5 (*"Conclusion and Open Questions"*, `main.tex` L2347–2354).
- **Audited Results Checked:**
  - **Open Question 1 (§2–4, Theorems 1–7, §4.6):** Unconditional relativizing collapses of unstarred Figure 2 arrows `(3)`, `(7)`, `(8)` (`N3 = N4 = N5` class `C`, `N6 = N8` class `D`, reducing Figure 2 from 11 nodes to 8 equivalence classes `A..H`), plus 5 self-contained oracles (`O1`, `O3a`, `O3b`, `O2a`, `O2c`) separating `36` of `37` non-entailed ordered pairs (19 of 20 open pairs), leaving the single remaining pair `C ⇏ F` explicitly isolated as open with a four-fold barrier (§4.6).
  - **Open Question 2 (§5, Theorems 8–12):** Complete classification of probabilistic path-finding operators: error-bounded regime (`ZPP`/`RP`/`BPP`/`1/poly`/`1-2^{-poly}` collapse; $\mathrm{EASY}_\forall^\exists(\mathrm{BPP}) = \mathrm{RP}$; $\mathrm{EASY}_{\forall,\mathrm{io}}^\exists(\mathrm{BPP}) = \mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{PromiseRP}_{\mathrm{one\text{-}sided}}\text{-immune})$; probabilistic Figure 2 & oracle $\mathrm{P}^A \neq \mathrm{RP}^A$) and error-unbounded regime (`Pr > 0` collapse to `NP`, `Pr > 1/2` whole-path collapse to `BPP` vs bitwise-majority failure on $\Sigma^*$, and $\mathrm{FP}^{\mathrm{PP}}$ collapse to `NP`).
- **Checked at (UTC):** `2026-11-29T09:32Z`–`2026-11-29T09:37:40Z` (within 10 minutes of Pass-2 `AUDIT.md` `#405`)
- **Verdict:** **PASS** (no prior, concurrent, or competing resolution found)

## Sources Searched & Exact Queries

1. **Local repository & swept snapshots (`tools/novelty_grep.py`, `1,811` files):**
   - Query: `.venv/bin/python tools/novelty_grep.py "9907035" "s002360050109" "Easy Sets and Hard Certificate" "easyforall" "EASY_forall" "Wechsung"`
   - Result: `# 0 lines across 0/1811 files in 4.58s`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `"9907035"`, `"EASY(BPP)"`, `"Wechsung"` -> `counts={}`.
   - `"Easy sets"` -> generic title-substring hits only (`union-closed sets`, `ErdosProblems`, Beal/additive combinatorics); `0` certificate-scheme hits.
   - `"hard certificate"` -> unrelated quantum certified randomness / Hall / Beal / CRT reports; `0` HRW97 hits.
   - `https://lefttosolve.com/api/problems?q=Wechsung` -> `total: 0`.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py --no-cache`):**
   - `abs cs/9907035 --no-cache`: sole version `cs/9907035v1` (`[v1]`).
   - `query 'cat:cs.CC AND (all:"Easy sets and hard" OR all:"cs/9907035" OR all:"EASY(BPP)" OR all:"Wechsung" OR all:"certificate schemes")' --max-results 10 --no-cache`: `total_results: 12` — top recent hits `2607.11811v1` (*Complexity Theory of Randomised Testing*, generable input sets), `2503.12996v1` (*Semi-Streaming Algorithms for Graph Property Certification*), `1606.05626v5` (quantum `P^QMA[log]`), plus 1999–2001 Hemaspaandra–Hempel–Rothe–Wechsung query-order / one-way-permutation papers (`cs/9907040v1`–`cs/0106045v2`). `0` settlements of HRW97 Open Questions 1 or 2.
4. **Live GitHub (`gh search`):**
   - `gh search repos '"9907035"'` -> `[]`
   - `gh search code '"s002360050109"'` -> `[]`
   - `gh search code '"Easy Sets and Hard Certificate"'` -> `[]`
   - `gh search code '"EASY(BPP)"'` -> `[]`
5. **Crossref & OpenCitations (v2):**
   - `10.1007/s002360050109` (*Acta Informatica* 1997): `cr_cited_by: 25`, OpenCitations `count: 25` (same 25 citing DOIs from 1998–2021 verified in Gate 2 `notes/novelty-gate2-watch-1.md`, most recent `10.1016/j.ic.2021.104772` and `10.1016/j.jcss.2021.02.004`; `0` new post-2021 citers).
6. **Live ECCC (`eccc.weizmann.ac.il`), Zenodo, & Web Search (`search_web`):**
   - ECCC `/year/2024/`, `/year/2025/`, `/year/2026/`: `False` for `9907035`, `wechsung`, `certificate scheme`, `easy sets`, `p-bi-immune`.
   - Zenodo (`q=9907035 OR "Easy Sets and Hard Certificate Schemes"`): `0` hits.
   - `search_web` queries for `"cs/9907035" OR "10.1007/s002360050109" ...` and `("Easy Sets and Hard Certificate Schemes" OR "cs/9907035") ("probabilistic" OR "BPP" OR ...)`: returned only `cs/9907035` / Hemaspaandra–Rothe–Wechsung metadata; `0` resolutions of Figure 2 inversions or probabilistic path-finding operators.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Fortnow–Rogers (`CCC 1998` / *JCSS* 2002):** Proved only that the converse of Figure 2 arrow `(5)` ($\Sigma^* \notin \mathrm{EASY}_\forall^\forall \implies \mathrm{P} \neq \mathrm{NP} \cap \mathrm{coNP}$, i.e., `G ⇏ F`) fails relative to an oracle (already cited in HRW97 Remark 4.6(2)). Does not invert unstarred arrows `(3)`, `(7)`, `(8)`, separate `36/37` ideal pairs, or study probabilistic path-finding operators.
- **Rothe–Hemaspaandra (`cs/9907040v1`) & Homan–Thakur (`10.1016/s0022-0000(03)00068-0`, 2003):** Relate `UP`/`FewP` certificate schemes and self-witnessing sets to one-way permutations (`P != UP ∩ coUP`), without inverting Figure 2 arrows `(3)`, `(7)`, `(8)` or characterizing `EASY(BPP/RP/ZPP/PP)`.
- **Pavan–Selman (`10.1137/s0097539701387039`), Glaßer et al. (`10.1137/s009753970444421x`), Hemaspaandra–Narváez (`10.1016/j.ic.2021.104772`), Abascal et al. (`10.1016/j.jcss.2021.02.004`):** Study `NP`-completeness notions, SAT backbone opacity, and compressible/rankable sets; none resolves HRW97 §5 Open Questions 1 or 2.

## What Was Not Covered

- Paywalled *Acta Informatica* / Springer / Elsevier full texts beyond `arXiv:cs/9907035v1` and OpenCitations/Crossref citation metadata.
- ECCC archives prior to 2024 not explicitly crawled year-by-year (covered indirectly via Crossref, OpenCitations, arXiv, and web search).
- Private/unpublished manuscripts.
