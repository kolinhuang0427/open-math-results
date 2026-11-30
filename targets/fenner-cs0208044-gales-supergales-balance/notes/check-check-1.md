# Gate 1 & Gate 2 Independent Verification Receipt (`check-1`)

- **Target:** [`targets/fenner-cs0208044-gales-supergales-balance/`](file:///Users/kolinhuang/Documents/open-math/targets/fenner-cs0208044-gales-supergales-balance/)
- **Primary source:** [`tools/.arxiv_cache/eprint/cs_0208044/main.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/cs_0208044/main.tex) (Stephen A. Fenner, *"Gales and supergales are equivalent for defining constructive Hausdorff dimension"*, `arXiv:cs/0208044v1`, Aug 16, 2002)
- **Verified files:** [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/fenner-cs0208044-gales-supergales-balance/TARGET.md), [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/fenner-cs0208044-gales-supergales-balance/PROOF.md), [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/fenner-cs0208044-gales-supergales-balance/verify.py), [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/fenner-cs0208044-gales-supergales-balance/notes/lit-check.md), [`notes/scout-4-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/fenner-cs0208044-gales-supergales-balance/notes/scout-4-prior-art.md), [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/fenner-cs0208044-gales-supergales-balance/notes/indep_check_check-1.py)
- **Verdict:** **PASS**

---

## 1. Gate 1 — Statement Fidelity & Prior-Art Check

- **Verbatim match against `main.tex`:**
  - `TARGET.md` quotes verbatim Fenner's Section 4 *"weakly balanced"* question (`main.tex` L359–367), `Theorem 3.3` (`thm:main`, `main.tex` L244–249), and references the general balance-elimination question in Section 1 (`L83–85`).
  - `PROOF.md` §1 matches `main.tex` definitions verbatim: computable measure (`L102–105`), lower semicomputable / constructive (`L108–117`, `L156–157`), probability measure (`L121–125`), $\nu$-$s$-supergale and $\nu$-$s$-gale (`L127–135`), success set (`L148–151`), constructive $\nu$-dimension (`L200–207`), well-balanced (`L227–232`), and weakly balanced (`L361–367`), plus the explicit boundary remark noting `L364` requires $\nu > 0$ (`\nu(w)=0` is excluded by weakly balanced).
- **Bibliographic & prior-art check:**
  - Confirmed `TARGET.md` and `notes/lit-check.md` contain solely `arXiv:cs/0208044v1` (Aug 16, 2002) with the earlier Staiger *FCT 2011* (`10.1007/978-3-642-22953-4_22`) misattribution removed (`notes/lit-check.md` L8, `notes/scout-4-prior-art.md` §1).
  - `notes/scout-4-prior-art.md` documents zero prior resolution across Hitchcock (2003), Lutz (2003/2005), Lutz–Mayordomo (*SICOMP* 2008, *strongly positive* $\nu$), Nandakumar (2008/2009 thesis, *strongly positive* $\nu$), Downey–Hirschfeldt (2010), Staiger (2011–2017), Okamura (2015), Reimann (2004–2024), and `2014–2026` follow-ups through Nov 2026.

---

## 2. Mathematical Audit of `PROOF.md` (Inequalities & Edge Cases)

1. **`Lemma 1` (L32–36):** Finite induction on prefix-free depth $L$ handles missing siblings via non-negativity ($d \ge 0$), and supremum over finite $F \subseteq P$ covers infinite prefix-free sets $P$, including $s = 0$.
2. **`Lemma 2` (L40–61):**
   - With $r = |wb| + m + 2$, $|\nu'(wb, r) - \nu(wb)| \le 2^{-r}$ gives $\nu(wb) \le \nu'(wb, r) + 2^{-r} \le \nu(wb) + 2^{-|wb|-m-1}$, and IH $\hat{\nu}_m(w) \ge \nu(w) \ge \nu(wb)$ preserves $\nu(x) \le \hat{\nu}_m(x) \le \nu(x) + 2^{-|x|-m-1}$ under $\min$.
   - Minimal-prefix selection makes $C_m$ uniformly decidable and strictly prefix-free with $\lambda \notin C_m$ and $\nu(w) \le 2^{-m}$.
   - Absence of any prefix in $C_{m+1}$ forces $\hat{\nu}_{m+1}(u) > 2^{-(m+1)}$, yielding $\nu(u) > 2^{-(m+1)} - 2^{-|u|-m-2} \ge 2^{-(m+2)}$.
   - Along any non-atomic $z$, $|w_{m+1}| \ge 1$ yields $\hat{\nu}_m(w_{m+1}) \le 2^{-(m+1)} + 2^{-m-2} = \frac{3}{4}\cdot 2^{-m} < 2^{-m}$, forcing $w_m \sqsubseteq w_{m+1}$. For $w_m \sqsubseteq u \sqsubset w_{m+1}$, $\nu(w_m)/\nu(u) < 4$, so iterating the supergale condition gives $d(u) \le 4^s d(w_m)$ (including $s = 0$).
3. **`Theorem 1` & `Corollary 1` (L65–103):**
   - Edge cases $d(\lambda) = 0$ (forces $d \equiv 0$, $d_{\{\lambda\}}^{s'}$ suffices) and $d(\lambda) > 0$ ($\tilde{d} = 2^{-K} d$ rational rescaling) are handled cleanly; $s$ itself need not be computable for `Corollary 1` (only rational $s' > s$).
   - Overcounting strings in multiple $C_m$ via $M_i \le \sum_{m=1}^\infty \sum_{w \in C_m \cap U_i'} \nu(w)^{s'} \le 2^{-i} \frac{2^{-(s'-s)}}{1-2^{-(s'-s)}} < \infty$ is valid since terms are non-negative.
   - `d_U^{s'}` partitions $U = \bigsqcup_{j=0}^\infty V_j$ into prefix-free layers and applies Tonelli's theorem cleanly for non-prefix-free $U$.
   - Constructivity (`L94–96`): using precision $r + |y| + 4$ for numerator bounds $\underline{p}_{r+|y|+4}(y)$ keeps the sum of approximation errors across $\le 2^{|y|}$ strings of length $|y| \le r$ bounded by $\sum_{i=1}^r i(r+1)2^{-r-4} \to 0$; multiplying positive $S_r(w)$ by $(1 - 2^{-r-2})$ and taking $\max_{k \le r}$ guarantees strict $d''(w,r) \le d''(w,r+1) < d'(w)$ with limit $d'(w)$.
   - Success inclusion (`L98–101`): atomic rays $z$ satisfy $d(u) \le \alpha^{-s}$ hence $z \notin S^\infty[d]$; non-atomic $z \in S^\infty[d]$ have $d(w_m) \ge 4^{-s} d(u) > 2^i \implies d'(w_m) \ge i$, forcing $\limsup_{v \sqsubset z} d'(v) = \infty$.
4. **`Proposition 2` (L107–124):** Exact dyadic plateau measure $\nu$ ($\delta_n = 2^{-(n^2+1)}, L_n = 2^{n^2}$) is computable $>0$, weakly balanced for all $\epsilon \in (0, 1)$, not well-balanced ($\nu(p_n 0^{L_n}) \ge 2^{-(n+2)}$ by Bernoulli), and gives a computable $\nu$-$s$-supergale ($0 < s < s' < \infty$) for which $\sum_{w \in U_i} \nu(w)^{s'}$ diverges while $C_m$ remains bounded.

---

## 3. Gate 2 — Independent Exact `Fraction` Verification & Author `verify.py`

### A. Independent verifier (`notes/indep_check_check-1.py`, written strictly from `PROOF.md` and `main.tex`)
Executed `.venv/bin/python -u targets/fenner-cs0208044-gales-supergales-balance/notes/indep_check_check-1.py` (exit `0`):
- **Suite 1 (`Proposition 2`):** Exact spine telescoping ($n=1..50$), Bernoulli plateau-end lower bound ($n=1..3$, $L_3=512$), measure conservation and supergale inequality on $n=1,2$ plateaus and $n=0..20$ spine, and direct $U_0$ divergence vs cutset entry mass ($n=3$ ratio $>150\times$, $n=5..8$ analytic LB $>10^6$).
- **Suite 2 (`Lemma 2`):** Adversarial depth-7 non-dyadic tree (`1/3-2/3`, `1/5-4/5`, `1/17-16/17`, exact $2^{-2}$ hits, razor-thin $2^{-29}$ ties) across 4 distinct $\pm 2^{-r}$ noise patterns, checking monotonicity, tight bounds, prefix-freeness, Lemma 2(3), `2,004` nestings $w_m \sqsubseteq w_{m+1}$, and `1,884` checks of $\nu(w_m) < 4\nu(u)$.
- **Suite 3 (`Lemma 1`, `Theorem 1`, edge cases):** Exact Pell `(5,12,13)` measure ($s=1/2, s'=3/2$), prefix-free conservation on arbitrary non-uniform sets and $C_m$, exact $\nu$-$s'$-gale equality and $V_j$ decomposition of $d_U^{s'}$ on **non-prefix-free** $U$ with depth-4 chains across all `63` internal nodes, strict monotone convergence $d''(w,r) < d'(w)$, plus explicit edge checks for $s=0$, $d(\lambda)=0$, and atomic-ray impossibility ($k=0..30$).

Observed output:
```text
[indep] Suite 1 PASS: Proposition 2 telescoping (n=1..50), Bernoulli (n=1..3), supergale checks, and U_0 divergence (n=3 ratio >150x, n=5..8 LB >10^6, n=1: 6553/262144 vs 1/64)
[indep] Suite 2 PASS: Lemma 2 verified across 4 adversarial noise patterns (non-dyadic + razor-thin 2^-29 ties): 2004 nestings, 1884 <4x checks
[indep] Suite 3 PASS: Lemma 1 conservation, non-PF d_U^{s'} exact gale equality (63 nodes), monotone d''<d', and s=0 / d(lam)=0 / atomic-ray edges
[indep] ALL CHECKS PASSED
```

### B. Author `verify.py` and AST Zero-Float Audit
Executed `.venv/bin/python -u targets/fenner-cs0208044-gales-supergales-balance/verify.py` (exit `0`):
```text
Suite 1: Proposition 2 plateau divergence vs C_m bound & spine telescoping
  L=  4: Fenner U_0 mass >= 15/8 (floor 2), C_m plateau mass = 1/2
  L= 16: Fenner U_0 mass >= 51/8 (floor 7), C_m plateau mass = 1/2
  L= 64: Fenner U_0 mass >= 195/8 (floor 28), C_m plateau mass = 1/2
  L=256: Fenner U_0 mass >= 771/8 (floor 113), C_m plateau mass = 1/2
Suite 1 PASS
Suite 2: Lemma 2 nu_hat_m invariants, w_m <= w_{m+1} nesting, and < 4 bound (depth=7)
  Checked 625 nestings (w_m <= w_{m+1}) & 441 inter-cutset nodes (nu(w_m)/nu(u) < 4): PASS
Suite 2 PASS
Suite 3: Lemma 1 & Theorem 1 exact Pythagorean conversion (s=1/2, s'=1)
  Exact nu-1-gale equality at all 63 internal nodes; strict monotone convergence & 48 cutset covers (i=0..3): PASS
Suite 4: AST exactness check (floats=[], truedivs=[]): PASS
PASS
```

AST audit on both scripts:
```text
AST targets/fenner-cs0208044-gales-supergales-balance/verify.py: lines=345 floats=[] divs=[] float_calls=[] rand=[]
AST targets/fenner-cs0208044-gales-supergales-balance/notes/indep_check_check-1.py: lines=540 floats=[] divs=[] float_calls=[] rand=[]
```
