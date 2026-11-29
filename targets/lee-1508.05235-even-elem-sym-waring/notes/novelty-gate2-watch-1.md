# Gate 2 Novelty Receipt (`watch-1`) — `lee-1508.05235-even-elem-sym-waring`

- **Checker:** `watch-1`
- **Checked UTC:** `2026-11-29T20:51:47Z`
- **Target:** `targets/lee-1508.05235-even-elem-sym-waring/`
- **Primary Source:** Hwangrae Lee, *"Power Sum Decompositions of Elementary Symmetric Polynomials"*, `arXiv:1508.05235v1` (`2015-08-21`) / *Linear Algebra and its Applications* **492** (2016), pp. 89–97, `DOI:10.1016/j.laa.2015.11.018`, Section 4 (*Even degree*), Eq. `(psdec:odd)`, Corollary 4.2 (`arXiv` v1) / Corollary 4.4 (*LAA* 2016), and Proposition 4.3.
- **Claimed Scope Verified in `TARGET.md` & `PROOF.md`:**
  1. **Theorem 1:** Refutes minimality of Lee's `(psdec:odd)` for **all** even $d = 2k \ge 4$, $n > d$, via explicit asymmetric decomposition $F_{k,n} = (-1)^k 2^{2k}(2k)!\,\sigma_{2k,n}$ using $\sum_{r=0}^k \binom{n}{r} - \binom{n-1}{k-1}$ linear forms.
  2. **Theorem 2:** Sharpens lower bound to $\operatorname{rank}_{\mathbb{C}}(\sigma_{2k,n}) \ge \binom{n}{k} + 1$ for all $k \ge 2, n \ge 2k$, pinning $d=4$ ($n \ge 5$) to $[\binom{n}{2}+1, \binom{n}{2}+2]$.
  3. **Theorem 3:** Determines exact ranks $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) = \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,5}) = 12$ and $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6}) = \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,6}) = 17$.
- **Verdict:** **PASS** (Novel / Unsettled in external literature as of `2026-11-29T20:51:47Z`; author `verify.py` Suites 1–4 exited `0` `PASS`).

---

## 1. Sources & Exact Queries Checked

1. **Primary Source & Author Script Check:**
   - Fetched `https://arxiv.org/e-print/1508.05235` directly in memory (`19,519` chars uncompressed `.tex`; note `tools/.arxiv_cache/eprint/1508.05235/` on disk contains corrupted zero-byte extraction artifacts): verified verbatim match of Theorem `decomp:odd` (`\eqref{psdec:odd}`), Corollary `bound2`, the line *"we do not know whether the expression `\eqref{psdec:odd}` is minimal"*, and Proposition 4.3 (`15` among `16` $(\pm 1)^5$ points).
   - Ran `.venv/bin/python -u targets/lee-1508.05235-even-elem-sym-waring/verify.py`: exited `0`, Suites 1–4 `PASS`.
2. **Local Repository Snapshots (`tools/novelty_grep.py`):**
   - Query: `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "1508.05235" "laa.2015.11.018" "elementary symmetric polynomial" "Waring rank" "sigma_{4,5}" "sigma_{2k,n}" "Hwang" "Lee"` -> `0` matches on `1508.05235`, `laa.2015.11.018`, `Waring rank`, `sigma_{4,5}`, `sigma_{2k,n}`; single unrelated hit in `1337-solved-conjectures/merged_prs.md` on Hook-length/alternants; all `"Lee"` hits are Gravgaard–Lee Lüroth sumsets, Lee Marshall lonely-runner, or Leech lattice.
3. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"1508.05235"` (`{}`), `"elementary symmetric"` (`18` unrelated Cauchy-kernel reports, e.g. `c9a27c5974b2`), `"Waring rank"` (`IIS-O-5172` determinant, `IIS-O-1181` Waring $G(k)$), `"symmetric tensor rank"` (`3` unrelated Langlands/Kronecker items), `"Lee"` (`Kourovka` Vaughan-Lee/Leedham-Green, Gravgaard–Lee). `0` matches.
4. **LeftToSolve (`https://lefttosolve.com/api/problems`):**
   - Queries: `search=elementary symmetric`, `search=Waring rank`, `search=1508.05235` (`62,611` catalog entries) -> `0` relevant hits.
5. **GitHub Repositories (`gh search repos`):**
   - `gh search repos "1508.05235" --limit 5` -> `0` repos; `gh search repos "elementary symmetric" "Waring rank" --limit 5` -> `0` repos.
6. **arXiv (`abs` & `export.arxiv.org/api/query`) + ECCC + Zenodo:**
   - `https://arxiv.org/abs/1508.05235` remains `v1` (`2015-08-21`).
   - API queries: `'"elementary symmetric" AND "Waring rank"'` (`0`), `'"elementary symmetric polynomials" AND "rank"'` (`12` hits, latest `2611.31711v1`, incl. `1810.07679v2` and `1508.05235v1`), `'all:"elementary symmetric" AND all:"Waring"'` (`1`: `hep-th/9704138v2`), `'all:"elementary symmetric" AND all:"power sum" AND cat:math.AG'` (`3`: `2303.09512v2` Vandermonde geometry, `1508.05235v1`, `hep-th/9704138v2`).
   - ECCC (`"elementary symmetric"`, `"Waring rank"`, `"1508.05235"`): `0` reports.
   - Zenodo (`'"elementary symmetric" "Waring rank"'`): unrelated deep power-sum congruences only.
7. **Crossref, OpenCitations (`doi:10.1016/j.laa.2015.11.018`), Semantic Scholar (`arXiv:1508.05235` / `DOI:10.1016/j.laa.2015.11.018`), & Web Search:**
   - Crossref: `is-referenced-by-count: 12`; OpenCitations: `14` records (`2017–2025`); Semantic Scholar: `18` citations (`2015–2026`).
   - Directly inspected the LaTeX source of all relevant math/CS arXiv citers (`2610.21544`, `2512.13805`, `2511.23035`, `2303.09512`, `2009.13002`, `2005.05143`, `1908.08896`, `1810.07679`, `1807.06194`, `1705.03866`) and verified `search_web` summaries for *LAA* 492 (2016) and IMPAN notes. **None** improves Lee's even-degree `(psdec:odd)` bound or computes $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5})$ or $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6})$.

---

## 2. Near-Misses & Why They Do Not Settle the Exact Statement

1. **Published *LAA* 492 (2016) version (`Corollary 4.4`) as quoted by Gesmundo–Oneto–Ventura (`arXiv:1810.07679`, `GOV_finalArxiv.tex` L953–1023) & Pratt (`arXiv:1807.06194`, `paper_v2.1.tex` L370):** Both direct citers of `Lee16` (*LAA* 492) quote Lee's published even-degree upper bound identically as $\sum_{i=0}^{d/2} \binom{n}{i}$ (`Corollary 4.4` in *LAA* = `Corollary 4.2` in `arXiv:1508.05235v1`), confirming Lee did not sharpen `(psdec:odd)` in the journal version. Moreover, `1810.07679` Theorem `thm: gradient elementary symmetric` only establishes a weaker gradient-rank lower bound $\sum_{i=0}^{d/2}\binom{n}{i} - \binom{n-1}{d/2} - 1$.
2. **Kevin Pratt (`arXiv:1807.06194v2` / FOCS 2019, §3 `Support Ranks of Elementary Symmetric Polynomials`):** Cites Lee 2016 directly for exact $e_{n,d}$ bounds and studies the *support rank* $A(n,d) = \min\{\mathbf{R}(f) : \mathrm{supp}(f) = \mathrm{supp}(e_{n,d})\}$, which drops to $O(6.75^d)$ / $O(4.075^d \varepsilon^{-2}\log n)$ by varying monomial coefficients away from $e_{n,d}$ itself; does not improve $\mathbf{R}(e_{n,d})$.
3. **Boij–Migliore–Miró-Roig–Nagel (`arXiv:2009.13002`, *Algebra Number Theory* 2022):** Studies Waring rank and Strong Lefschetz Property for *complete* homogeneous symmetric polynomials $h_d$, not elementary symmetric $\sigma_{d,n}$.
4. **Recent Waring-decomposition citers (`2610.21544` complete intersection forms, `2512.13805` special binomials, `2511.23035` product of two quadrics, `1908.08896` determinant):** Only cite `[Lee16]` in background surveys of known families; none studies $\sigma_{2k,n}$.

---

## 3. Coverage Limits (What Was NOT Covered)

- Paywalled ScienceDirect PDF of *Linear Algebra Appl.* **492** (2016) pp. 89–97 was not downloaded directly; its theorem/corollary bounds were cross-checked via `arXiv:1508.05235v1` (`19,519` bytes), Crossref metadata, and verbatim theorem quotes in direct citers `1810.07679` and `1807.06194`.
- `gh search code` was not run (`gh search repos` + local `ai-collections`/`formal` snapshots succeeded).
- Chemistry AGP citers of `Lee16` (`2008.00552`, `1909.06345`, `10.1063/5.0045006`) and closed-access proceedings/theses were not inspected in full.
