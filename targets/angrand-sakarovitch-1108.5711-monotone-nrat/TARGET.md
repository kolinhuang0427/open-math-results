# Target: angrand-sakarovitch-1108.5711-monotone-nrat

- **Paper:** Pierre-Yves Angrand and Jacques Sakarovitch, *Enumerating Series of Abstract Numeration Systems* (*Journées Montoises 2010*, version date `100719`), `arXiv:1108.5711v1` (Aug 29, 2011). Age: **15.4 yr** (16.4 yr from version `100719`).
- **Problem:** **Conjecture 7** (Section "Problems and future work"): *"It is decidable whether an $\mathbb{N}$-rational series is a monotone increasing function (for a given order of letters)."*
- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:10:34Z`
- **Owner:** `scout-3`
- **UTC start:** `2026-12-28T19:51:31Z` (candidate ready `2026-12-28T19:53:03Z`)

## Result Summary
**DISPROVED (undecidable, $\Pi^0_1$-complete)** via an explicit computable many-one reduction from Post's Correspondence Problem (PCP) over $\{0,1\}^+$ to monotonicity of a full-support $\mathbb{N}$-rational series $f : \{0,1\}^* \to \mathbb{N}$ in radix (shortlex) order for $0 < 1$:
- Constructive $\mathbb{N}$-WFA of dimension $13k + 34$ (all weights/entries strictly in $\mathbb{N}$, zero subtractions) computing $f(\varepsilon) = 1$, $f(w0) = 1 + g(w) + s(w)$, $f(w1) = 1 + g(w) + t(w)$, where $g(w) = 2 B^{|w|+1}(\mathrm{rad}_2(w)+1)$ ($B = 9^M$), $s(w) = 4UV + \mathbf{1}_L$, $t(w) = 2U^2 + 2V^2 + \mathbf{1}_{L^c}$, and $U, V$ are bijective base-$3$ encodings of PCP concatenations on $L = (\{1^i 0 : 1 \le i \le k\})^+$.
- Every non-solution consecutive radix pair strictly increases ($f(x^+) > f(x)$); every PCP solution $w^* \in L$ produces a strict drop $f(w^*1) = f(w^*0) - 1 < f(w^*0)$. Thus the proof refutes Conjecture 7 simultaneously under both **weak** ($\le$) and **strict** ($<$) monotonicity, over a **binary** alphabet, with **full support** $\mathrm{supp}(f) = \{0,1\}^*$.

## Artifacts & Verification
- `PROOF.md`: SHA-256 `5fe2f8a5595730d40fa0c1923c9ba9ba284e7b8e267d62d8b33b3203c99fc6f2`
- `verify.py`: SHA-256 `36b48c640bc240db712faf908cf5ac24c544add79434475c13ae56c461914073`
- Command: `.venv/bin/python -B -W error -u targets/angrand-sakarovitch-1108.5711-monotone-nrat/verify.py` (exit `0`)
- Output: `ALL_CHECKS_PASSED AST_NODES=3291 YES_K2_DIM=60 YES_K2_WORDS=127 YES_K2_DROPS=1 NO_K2_DIM=60 NO_K2_WORDS=127 NO_K2_DROPS=0 YES_K3_DIM=73 YES_K3_WORDS=127 YES_K3_DROPS=1`

## Gate 1 Novelty Check (`2026-12-28T19:50Z`–`19:52Z`)
- `ls targets/`: no overlap.
- `tools/novelty_grep.py`: 0 relevant hits on `1108.5711` / `Angrand` / `Sakarovitch` / `monotone` `rational series`.
- `tools/arxiv_fetch.py query`: `all:"rational series" AND (all:"monotone" OR all:"monotonic") AND all:"decidable"` returned `0` results.
- Semantic Scholar `ARXIV:1108.5711/citations`: `1` citer only (P.-Y. Angrand 2012 PhD thesis, `doi:10.70675/489e0481z841fz42edzb229z1c5b5cd25269`). `DOI:10.1051/ita/2010003`: not found in S2.
- OCv2 citations of `doi:10.1051/ita/2010003` (*Radix enumeration of rational languages*, 2010): `3` citers (`10.1007/978-3-030-48516-0_7` Fleischer–Shallit 2020, `10.1142/s0129054121420028` Fleischer–Shallit 2021, `10.1007/978-3-642-12200-2_18` Lombardy–Sakarovitch 2010) — none about monotonicity of $\mathbb{N}$-rational series.
- DataCite (`1108.5711`): timed out (15s). Zenodo (`Angrand Sakarovitch 1108.5711`): 0 relevant hits. GitHub (`1108.5711` or `"Angrand" "Sakarovitch"`): 0 repos. OpenAlex: daily budget exhausted until 04:40 UTC.
- `search_web` (5 queries incl. Angrand 2012 thesis & `"undecidable" "monotone" "N-rational"`): no resolution found.
- **Residuals for Gate 2:** DataCite timeout, OA daily budget exhausted, Angrand 2012 PhD thesis PDF & *Journées Montoises 2010* / *TCS* follow-ups unread.
