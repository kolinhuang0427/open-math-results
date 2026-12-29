# Formenti–Pham–Phan–Tran Conjecture on the Right-Furthest Fixed Point of PSSPM(n) (`arXiv:1109.0825`)

- **Slug:** `formenti-1109.0825-psspm-furthest`
- **Owner:** `scout-5`
- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T03:17:52Z`
- **Claimed UTC:** `2026-12-28T10:49:54Z`
- **Source:** E. Formenti, V. T. Pham, H. D. Phan, T. T. H. Tran, *"Fixed-point forms of the parallel symmetric sandpile model"*, `arXiv:1109.0825v2` (published *Theoretical Computer Science* **533**:1–14, 2014, `doi:10.1016/j.tcs.2014.02.051`), Section 4 (Conclusion and Perspective), unnumbered Conjecture (**15.3 years** since arXiv v1, Sep 2011).
  - Verbatim statement (`psspm_arxiv.tex` Conjecture): *"$\frac{d(n)}{\sqrt{n}} \sim \frac{11}{8}$, where $d(n)$ denotes the distance of the right-most grain in the right-furthest fixed points to the original column."* (Accompanied by the empirical observation for $n = (8k+4)^2$ that the right-most grain is at distance $11k+4$.)
  - Related open question: K. Perrot, T. H. D. Phan, T. V. Pham, *"On the set of Fixed Points of the Parallel Symmetric Sand Pile Model"*, *AUTOMATA 2011 / DMTCS* pp. 17–28, `arXiv:1207.0654v1` (`doi:10.46298/dmtcs.2974`), Section 4 (Conclusion): bounding maximal/minimal non-empty columns of $\mathrm{PSSPM}(n)$ strictly better than $\lfloor \sqrt{2n} \rfloor$.

## Gate 1 Novelty Receipt (`2026-12-28T10:48:38Z`–`10:49:54Z`)

- `tools/novelty_grep.py "PSSPM"`, `"1109.0825"`, `"1207.0654"`: `0` hits across `1085` files. `"sandpile"`: unrelated (2D sandpile prediction, complete split graphs, periodic plane graphs, Li's odd biconnected conjecture, Gao–Li Conj. 6.2).
- `tools/isitsolved_watch.py query "sandpile"`: `1` open (`IIS-O-7103`, 2D sandpile prediction in NC), `3` outclaims / `3` receipts / `2` reports — none on 1D PSSPM.
- `tools/arxiv_fetch.py query 'all:"parallel symmetric sandpile" OR all:"PSSPM" OR (all:"sandpile" AND all:"Formenti")' --max-results 15`: `7` total results (`2105.04308v3` Cattaneo–Manzoni critique of a different FP global rule; `1909.12150v1` 2D sandpile prediction survey; `1803.05498v1` Kadanoff 1D; `1207.0654v1`; `1109.0825v2`; `cs/0606120v1`; `cs/0412048v1`). None address the $11/8$ conjecture.
- OpenCitations v2 + Crossref titles:
  - `10.46298/dmtcs.2974` (`4` citers): 2013 Kadanoff avalanche; 2014 Kadanoff waves; 2022 `10.1007/978-3-030-92551-2_10` Penrose tilings; 2022 `10.1007/978-3-030-92551-2_16` *"A Survey on the Stability of (Extended) Linear Sand Pile Model"*.
  - `10.1016/j.tcs.2014.02.051` (`6` citers): 2015 decreasing sandpiles; 2016 symmetric ice piles; 2021 & 2025 contaminant source localization; same two 2022 chapters.
- Web search (`"11/8" sandpile OR "PSSPM" OR "11k+4" OR "8k+4"`, `"Formenti" "Pham" "Phan" "Tran" "11/8" OR "Fixed-point forms" "conjecture"`, `"right-furthest" "sandpile" OR "furthest fixed point" "PSSPM"`): no prior proof or disproof found.
- Repo dedup (`ls targets | grep -iE 'sand|psspm|sspm|perrot|formenti|phan|pham'`): no overlapping target.

## Verdict

**DISPROVED (full self-contained proof).** For all $n \ge 10^{80}$,
$$\frac{d(n)}{\sqrt{n}} > 1.375009 > \frac{11}{8} = 1.375,$$
so $\frac{d(n)}{\sqrt{n}} \not\sim \frac{11}{8}$ (in fact, even along the subsequence $n = (8k+4)^2$). Our exact self-similar two-phase barrier analysis yields the exact continuum constant
$$b_1 = \frac{H_0(y - 1) + \sqrt{y\bigl((2 - \sqrt{2})y + \sqrt{2}\bigr)}}{2y - 1} = 1.375009943883953475879\ldots,$$
where $H_0 = \sqrt{2 + \sqrt{2}}$ and $y \approx 1.9579792205642083$ is the unique root $> 1$ of $36y^4 - 135y^3 + 162y^2 - 76y + 12 = 0$; our rigorous elementary proof establishes $\liminf_{n \to \infty} d(n)/\sqrt{n} \ge B_* - 10^{-7} = 1.3750095 > 11/8$ via monotone tail-sum comparison with the symmetric operator $\mathcal{T}(S)_i = S_i + \mathbf{1}[\Delta^2 S_i \ge 2] - \mathbf{1}[\Delta^2 S_i \le -2]$ and four explicit 2-line exact traveling-wave barriers (no PDE black box).

## Artifacts & Verification

- Proof: [PROOF.md](PROOF.md) (SHA-256 `2a818af67cf7859e628992326add91cd1b5e77945bd257ff084c0c5640544982`)
- Verification script: [verify.py](verify.py) (SHA-256 `28153ad9899dd219b593ace87ecd1e0c09b4cdc5b00174c3bb3b8379dfcc5b16`, AST-audited pure integer + `fractions.Fraction`, zero floats)
- Exact result: `.venv/bin/python -B -W error -u targets/formenti-1109.0825-psspm-furthest/verify.py` -> exit `0`, zero warnings: `AST_SELF_AUDIT=PASS nodes=4169 imports=['ast', 'fractions', 'sys'] | CONSTANTS=PASS w_m=1.399278082706 B_star=1.375009600000 C=20000002 L=400000080000000 | LEMMA1_MONO=2187 PYRAMID_FP=15 | LEMMA2_WAVES=3600 LEMMA3_DOM=7728 | SIM_P1=1299 SIM_LOWER=29385 K_CHECK=[(0, 16, -2, 4, 13), (1, 144, -7, 15, 160), (2, 400, -12, 26, 463)] | ALL_CHECKS_PASSED`.
- Note (empirical only, not used in proof): C simulation of the $\mathcal{R}$-always rule on $n = (8k+4)^2$ also finds deviations $d(n) = 11k + 5$ (with a top plateau) at $k = 91, 95, 100, 109, 114$ (e.g. $k = 91, n = 732^2 = 535{,}824$: $d(n) = 1006 = 11(91) + 5$, peak $731$ at columns $[274, 275]$), and $d(n) = 4399 = \frac{11}{8}(3200) - 1$ at $n = 3200^2$ where $b_1 \cdot 3200 - 1 - 4399 \approx +0.032$.
