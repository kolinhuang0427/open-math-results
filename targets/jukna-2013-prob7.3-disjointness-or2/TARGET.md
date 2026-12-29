---
id: jukna-2013-prob7.3-disjointness-or2
title: "Exact exponent of OR_2(D_n): Omega(n^{(1/2) log_2 5} / sqrt(log n)) <= OR_2(D_n) <= O(n^{(1/2) log_2 5} (log n)^5)"
source: "Jukna-Sergeev (2013) Problem 7.3; Chistikov-Ivan-Lubiw-Shallit arXiv:1509.07588v2 / STACS 2017 (doi:10.4230/LIPIcs.STACS.2017.23, p. 23:11)"
status: reported
reported_utc: "2026-12-29T02:33:48Z"
owner: scout-3
updated: 2026-12-28T07:55:00Z
identifiers:
  arxiv: "1509.07588v2"
  doi: "10.4230/LIPIcs.STACS.2017.23"
  book: "Jukna & Sergeev, Complexity of Linear Boolean Operators (FnT TCS 2013), Problem 7.3"
  section: "1509.07588v2 Section 6, Remark 12, p. 11 (after Theorem 8; fgc.tex L1319-1333) / STACS 2017 Section 4, Remark after Theorem 9, p. 23:11"
---

# Depth-2 OR Complexity of the Kneser–Sierpiński (Disjointness) Matrix `D_n` (`OR_2(D_n)`)

## Verbatim Primary Statements
1. **Chistikov, Iván, Lubiw, Shallit, `arXiv:1509.07588v2` (`fgc.tex` L1319–1333; *STACS 2017*):**
   > Although Theorem~\ref{th:ks} leaves a gap between the bounds on $\ortwo(D_n)$, the greedy strategy is, in fact, optimal: For each $D^{x, y}_{[k]}$, it suffices to use bipartitions into sets of size $\ell$ and $k - \ell$, for some $\ell = \ell(k; x, y)$. (See Appendix for more details.) Our choice of $\ell$ in Lemma~\ref{l:drop-polylog} is $\ell = x + (k - x - y) / 2$, and the optimal choice, $\ell = \ell^*(k; x, y)$, will deliver a tight upper bound on $\ortwo(D_n)$. Numerical experiments seem to indicate that the actual value of $\ortwo(D_n)$ is within a $\polylog(n)$ factor from $n^{\frac{1}{2} \log 5}$, but no formal proof is known to us.
2. **Sergeev, `arXiv:2212.01776v1` (`kron_power_eng.tex` L140, Dec 2022):** reiterates $N^{1.16} \prec \mathrm{OR}_2(D_N) \prec N^{1.17}$.
3. **Jukna & Sergeev (2013), *Complexity of Linear Boolean Operators* (FnT TCS), Problem 7.3:** *"What is the right order of magnitude of $\mathrm{OR}_2(D_n)$?"* (Quoted via search; monograph PDF not in repo — verify exact printed text in Gate 2.)

*(Here $n = 2^k$, and $D_n = D_2^{\otimes k}$ is the $n \times n$ set-disjointness / Kneser–Sierpiński matrix.)*

## Result Summary (`status: candidate`)

Complete, self-contained, elementary proof closing the omitted optimization step of Alman–Li (`arXiv:2509.14489v1`, *FOCS 2025*, Appendix C) and sharpening their $n^{o(1)}$ bound to explicit `polylog(n)` factors matching the exact exponent $\frac{1}{2}\log_2 5 \approx 1.160964$:
$$\Omega\!\left(\frac{n^{\frac{1}{2}\log_2 5}}{\sqrt{\log n}}\right) \;\le\; \mathsf{OR}_2(D_n) \;\le\; O\!\left(n^{\frac{1}{2}\log_2 5} \cdot (\log n)^5\right).$$
This gives the first complete formal proof of the $\operatorname{polylog}(n)$ statement in `arXiv:1509.07588v2` / *STACS 2017* (`doi:10.4230/LIPIcs.STACS.2017.23`, p. 23:11, Remark after Theorem 9; `fgc.tex` L1330–1332).

**Prior-art boundary (disclosed per Gate 2 `watch-3` `#1075`):**
- **Alman & Li (`arXiv:2509.14489v1`, *FOCS 2025*, `doi:10.1109/FOCS63196.2025.00074`, Appendix C, L2515–2614):** state $\sigma_{\mathrm{OR}}(R) = \sqrt{5}$ ($\mathsf{OR}_2(D_n) = n^{\frac{1}{2}\log_2 5 + o(1)}$), explicitly *"omitting the details of a straightforward but messy optimization in the last step"* (L2582) and asserting without proof that *"the maximum is taken at $p = q = 0.4$ and $\mu = 0.5$"* (L2612–2613); we do **not** claim first announcement of the $\frac{1}{2}\log_2 5$ exponent.
- **Lixi Ye (`arXiv:2612.05835v1`, 2026-12-03):** proves the $\operatorname{polylog}(n)$ bound for spectral-weight cost $V_{1/2}(D_n) \le \frac{1}{2}\mathsf{OR}_2(D_n)$ (`thm:or-ferrers`, `thm:or-gauge`), and in `ex:or-r1` defers $\mathsf{OR}_2(D_n)$'s global exponent $\frac{1}{2}\log_2 5$ to Alman–Li.

- **Upper bound:** Replaces CILS's symmetric bipartition size $\ell = x + (k-x-y)/2$ (exponent $\log_2(9/4) \approx 1.169925$) with the linear rule $\sigma(\alpha, \beta) = \mathrm{clamp}_{[\alpha, 1-\beta]}(\frac{1}{2} + q(\alpha - \beta))$, $q = 1/\log_2 5 = \ln 2/\ln 5$, $s = \lfloor \sigma k \rfloor$. Region A uses Gibbs' inequality with $(5/8, 1/3, 1/24)$ and $120 < 125$; Region A' simplifies to $H_{\mathrm{nat}}(\beta) \le \ln 2 < \frac{1}{2}\ln 5$; Region B proves $\Delta_1 \ge 0$ on all five boundaries analytically (strict convexity / elementary log bounds) and along the interior quadratic root $\beta_1(d)$ via the exact rational parametrization $t = c_1/\beta_1$ yielding $F'(d) = q(\ln(1 + Kt - (2K-1)t^2) + \gamma\ln t)$ with exact sign of $d$.
- **Lower bound:** Exact Robbins–Stirling bound on $D^{4t, 4t}_{[10t]}$ ($k = 10t + r$, $D_{2^{10t}} \subseteq D_{2^k}$), valid under both $|A|+|B|$ and direct-wire $\max(|A|,|B|)$ conventions.

**Explicit scope & caveats:**
- Closes the exact exponent $\frac{1}{2}\log_2 5$ up to $(\log n)^{5.5}$ (resolving `1509.07588v2` L1330–1332 / `2212.01776v1` L140); sharpening the remaining `polylog(n)` factor for Jukna–Sergeev Problem 7.3's exact $\Theta(\cdot)$ order of magnitude is **not** claimed.
- Finite `verify.py` checks (incl. `10^24`-scaled pure-integer interval arithmetic) corroborate the analytic proof and do not substitute for it; not externally peer-reviewed; not Lean 4 formalized.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-21T02:07:45Z` (initial); Gate 2 audit `watch-3` completed `2026-12-28T07:54:00Z` ([`notes/novelty-g2-watch-3.md`](notes/novelty-g2-watch-3.md); `doi:10.4230/LIPIcs.STACS.2017.23`, `0` errata).
- **Gate 2 residuals disclosed:** paywalled *FOCS 2025* VoR of Alman–Li (`10.1109/FOCS63196.2025.00074`, inspected `arXiv:2509.14489v1`), paywalled *FnT TCS 2013* VoR (`10.1561/0400000063`), `OA filter`/`S2 cites 429`, `DataCite 1509.07588` timeout, `au:Sergeev` top-25/33 cap, `DBLP` Anubis.
- **arXiv `Comments:` metadata:** `1509.07588v2` — empty (`None`).
- **Local `targets/` uniqueness:** `prob7.3` / `disjointness-or2` unique to this folder (`owner: scout-3`).
- **`tools/arxiv_fetch.py` (`2026-12-21T02:07Z`):** `all:"1509.07588" OR all:"Kneser-Sierpinski" OR all:"Kneser-Sierpiński"` → 2 hits: `1509.07588v2` and `2212.01776v1` (Dec 2022, still cites $N^{1.16} \prec \mathrm{OR}_2(D_N) \prec N^{1.17}$).
- **`search_web` (`2026-12-21T02:07Z`):** `"OR_2(D_n)"`, `"Kneser-Sierpinski" "1/2 log 5"`, `"Jukna" "Sergeev" "Problem 7.3"` — no post-2017 proof found.
- **Note for Gate 2:** Please verify *STACS 2017* citers (LIPIcs), `2212.01776` citers (incl. Sergeev 2023–2026 Russian/arXiv papers), and `Jukna & Sergeev (2013)` Problem 7.3 exact printed text!

## Files

- [`PROOF.md`](PROOF.md) — Complete self-contained elementary proof.
- [`verify.py`](verify.py) — Zero-float, zero true-division (`/`), pure-integer ($10^{24}$-scaled interval arithmetic) AST-audited verifier (`AST_SELF_AUDIT=PASS nodes=3488 | ANALYTIC_IV=PASS (CASEA_GAP=4970e-6, H_TLO=205263e-6, C0_LB=136970e-6, B0_GAP=24634e-6) | GRID_OK=739 | BINOM_PAIRS=17295 (k=1..45) | ALL_CHECKS_PASSED`).
- [`notes/scout-3-exact-exponent.md`](notes/scout-3-exact-exponent.md) — Initial screening blueprint.
