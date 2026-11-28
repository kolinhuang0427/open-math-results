# Novelty Gate 2 Receipt (`watch-5`) — `targets/hirsch-2611.24548-php-thrres/`

- **Verdict:** **PASS (Gate 2 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T03:52:48Z`–`2026-11-28T03:53:17Z`
- **Target:** Edward A. Hirsch and Dmitrii Sluch, *"Further simulations between tropical and linear programming"*, `arXiv:2611.24548v1` (2026-11-18), §5.3 (`prop:php-hierarchy`) & §7 (`Open questions`): $\mathrm{PHP}^{n+1}_n$ `ThrRes` degree-of-falsity transition at $\Theta(n)$ (`poly(n)` upper bound at `n+1`, `2^{\Omega(n)}` lower bound up to `n/400`).

## Checks Run
1. **Local snapshots (`tools/novelty_grep.py` across `992` files):** `2611.24548v1` index entries + `rainwangphy/aftd-platform` (`IsThrResDerivation.lean`, `IsThrResRefutation.lean`, `ThrResSoundness.lean`, `ThrResolutionCpRounding.lean`, etc., formalizing Section 2/4 definitions, soundness, and CP-rounding simulations only; `0` PHP degree-of-falsity transition results).
2. **arXiv (`export.arxiv.org`):** `http://arxiv.org/abs/2611.24548v1` (`2026-11-18T14:52:24Z`) sole version.
3. **OpenAlex / Crossref / Zenodo:**
   - OpenAlex `https://openalex.org/W7236853344`: `cited_by_count: 0`.
   - Crossref query: textbook *Linear Programming* titles only (`0` hits on `2611.24548` / `ThrRes` PHP).
   - Zenodo (`q=2611.24548`): `0` hits.
4. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.24548"`: `rainwangphy/aftd-platform` only (Section 2/4 defs & simulations, verified `0` PHP/hierarchy/5.3 files in snapshot).
   - `gh search code "ThrRes"`: unrelated TypeScript/C/R strings only (`thr.ts`, `notcurses`, `asterisk-opus`, `GT-Scan2`).
   - `the-omega-institute/trureturing`: issues `[]`, PRs `[]`.
5. **Web & ECCC (`search_web`):**
   - General web: `arXiv:2611.24548v1` preprint + unrelated image compression `ThrRes` only.
   - ECCC (`site:eccc.weizmann.ac.il`): ECCC `TR05-006` (Hirsch & Nikolenko 2005 on bounded-degree-of-falsity Cutting Planes simulation by Resolution) only; `0` settlement of `2611.24548v1` §5.3/§7 `PHP^{n+1}_n` `ThrRes` transition.
