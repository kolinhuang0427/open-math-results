# Blind Gate 3 Pro Audit (`audit-2`, Pass 2): `fenner-1202.6395-p-randomness-conjecture`

- **Auditor:** `audit-2` (Pro / `auto`, blind Gate 3)
- **Date:** `2026-11-30`
- **Target:** [`targets/fenner-1202.6395-p-randomness-conjecture/`](file:///Users/kolinhuang/Documents/open-math/targets/fenner-1202.6395-p-randomness-conjecture/)
- **Primary Source Verified Verbatim:** Stephen A. Fenner, `arXiv:1202.6395v1` ([`tools/.arxiv_cache/eprint/1202.6395/p-rand-func.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1202.6395/p-rand-func.tex), `L130–340`, `L1115–1165`).
- **Inspected Files:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, `notes/indep_check_check-2.py`, `notes/novelty-gate2-watch-1.md`, `notes/scout-4-prior-art.md`.
- **Pass-1 Verdict (`#1622`):** **FAIL** (2 localized blocking formal defects in `PROOF.md` `L28–30` and `L114–115`, plus 3 polish items).
- **Pass-2 Verdict (Current):** **PASS** (all Pass-1 blocking defects and polish items cleanly resolved and re-verified).

---

## 1. Pass-2 Verification of All Pass-1 Fixes in `PROOF.md`

1. **Defect 1 Fixed — Case 0 ($r \in \mathbb{D}$) Open-Neighborhood Alignment ([`PROOF.md#L28-L31`](file:///Users/kolinhuang/Documents/open-math/targets/fenner-1202.6395-p-randomness-conjecture/PROOF.md#L28-L31)) — PASS:**
   - `L28` now matches Fenner's verbatim conjecture (`p-rand-func.tex` `L1137–1141`) faithfully: $f$ is monotone and weakly p-computable on an open neighborhood $N \ni r$ (every translated dyadic subinterval $k + \Gamma_y \subseteq N$, equivalently some $I_0 = k_0 + \Gamma_{y_0}$ with $r \in \mathrm{int}(I_0)$).
   - `L30` cleanly places $r \in \mathbb{D}$ as the **left** endpoint $k_0' + 0.y_0'$ of $I_0' = [r, r + 2^{-m}] \subset N$, giving $|\hat{f}'(\emptystr, 0^p) - f(r)| \le 2^{-p}$ in $\mathrm{poly}(p)$ time so $f(r)$ is p-computable and hence not p-random (`L189`).
   - `L31` explicitly flags the one-sided closed-interval right-endpoint boundary remark (minor non-blocking cosmetic note: in the parenthetical remark `L31`, choosing $d_k$ decreasing — or simply setting $f(x) = \alpha$ for all $x \ge 1/2$ — ensures monotonicity on $(1/2, \infty)$; outside the proof body).
2. **Defect 2 Fixed — Section 5 Strict Threshold $m \ge j_0 + 1 \ge 1$ ([`PROOF.md#L115-L116`](file:///Users/kolinhuang/Documents/open-math/targets/fenner-1202.6395-p-randomness-conjecture/PROOF.md#L115-L116)) — PASS:**
   - Tightened to $|f^*(z_n) - f^*(r^*)| < \frac{1}{48} 2^{-j_0}$, strictly guaranteeing $m \ge j_0 + 1 > j_0$ and $m \ge 1$ (even at $j_0 = 0$) as required by Lemma 1 (`L45`).
3. **All 3 Polish Items Resolved — PASS:**
   - `L32, L36`: Explicit right-endpoint formula $\hat{f}^*(1, 0^p) := 2^{-M}(\hat{f}(y_{\mathrm{right}}, 0^{p+M}) - c_{\mathrm{lo}})$ cleanly justifies the $R_{y_0} = 1$ query in Section 4 (`L77`).
   - `L93, L102`: Explicit $O((|w|+1)^{c+3})$ runtime accounting for $O(t^{c+1})$ exact integer cross-multiplication of $O(t^c)$-bit rationals $\hat{h}(x, 0^{r_\tau})$ against $(t+1)$-bit $\mathrm{mid}_v$.
   - `L4`: Accurately cites `p-rand-func.tex` Section 8 (`L1118`, `L1137–1141`) and Section 7, Conjecture 7.1 in `p-rand-func.pdf`.

---

## 2. Complete Mathematical, Computational & Novelty Audit Summary

- **Lemma 1 (`L42–50`) — SOUND:** Two-grid $+1/3$-shift dichotomy ($\mathrm{dist}(1/3, 2^{-m}\mathbb{Z}) = \frac{1}{3} 2^{-m}$ for $m \ge 1$) and preservation of p-randomness under $y \mapsto (y + 1/3)/2$ via `thm:main`.
- **Lemma 2 (`L52–65`) — SOUND:** Disjoint $2^t$ intervals inside $(0,1)$, exact periodicity identity $d_t(w) = d_t(\emptystr)$ for all $t \ge |w|$, exact closed-form dyadic-block tail $(2^K - 2 - |w|)\,2^{-(4K+7)} + \frac{1}{7}\,2^{-(3K+8)}$ ($K = \lceil\log_2(|w|+3)\rceil \ge 2$), $d_{\mathrm{BC}}(\emptystr) < 1$, and exact martingale conservation verified independently across all binary strings of length $0..8$.
- **Section 4 & Lemma 3 (`L69–103`) — SOUND:** Unconditional binary search on $G_t = [L_w, R_w] \cap 2^{-s_t}\mathbb{Z}$ under arbitrary non-monotone $\pm 2^{-r_t}$ oracle noise, exact supermartingale inequality via $2 \cdot 2^{-s_{t+1}+1} = 2^{-s_t}$, exact martingale completion $d_h(w) \ge \tilde{d}(w)$, dyadic denominator dividing $2^{2\max(|w|, j_0)+5}$, and $O((|w|+1)^{c+3})$ runtime.
- **Section 5 Containment & Blow-Up (`L106–139`) — SOUND:** Both gap regimes ($r_t \ge m^*+5$ and $r_t \le m^*+4$), all 3 split branches for $s_h[t] \in \{0, 1\}$ without continuity of $h$, and $d_h(u) > 2^{K - j_0}/192 \to \infty$ contradicting p-randomness of both $f^*(r^*)$ and $g^*(r^*)$.
- **Verification & AST Audits (Re-run on Pass 2) — PASS:**
  - `.venv/bin/python -u targets/fenner-1202.6395-p-randomness-conjecture/verify.py`: exited `0`, `ALL VERIFICATION SUITES PASS`; AST `lines=418, floats=[], divs=[], fcalls=[], imports=['ast', 'fractions', 'os']`.
  - `.venv/bin/python -u targets/fenner-1202.6395-p-randomness-conjecture/notes/indep_check_check-2.py`: exited `0`, `ALL INDEPENDENT CHECKS PASSED`; AST `lines=429, floats=[], divs=[], fcalls=[], imports=['fractions', 'itertools']`.
- **Prior-Art Novelty (`2011–Nov 2026`) — CLEAR:** Verified via `notes/scout-4-prior-art.md`, `notes/novelty-gate2-watch-1.md`, and independent web search (`0` prior resolutions found).

---

## 3. Final Pass-2 Verdict

**PASS** — Zero remaining blocking defects. Proof, exact computational verification, and novelty are all complete and ready for publication.
