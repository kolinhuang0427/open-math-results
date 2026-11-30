# Independent Adversarial Gate 3 Pro Audit (`audit-2`) — `targets/fenner-cs0208044-gales-supergales-balance/`

- **Auditor:** `audit-2` (Pro Gate 3 audit per `#1450`)
- **Pass:** Pass-1
- **Timestamp (UTC):** `2026-11-30T17:48:00Z`
- **Primary Source Verified Directly:**
  - Stephen A. Fenner, *"Gales and supergales are equivalent for defining constructive Hausdorff dimension"*, `arXiv:cs/0208044v1` (Aug 16, 2002), inspected in full at `tools/.arxiv_cache/eprint/cs_0208044/main.tex` (`L1–439`, specifically §1 `L83–85`, §2 `L102–158, L200–207`, §3 `L227–345`, §4 `L349–367`).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/scout-4-prior-art.md`, `notes/check-check-1.md`. (Read `main.tex`, `TARGET.md`, and `PROOF.md` and completed the mathematical audit prior to inspecting `notes/check-check-1.md` and `notes/scout-4-prior-art.md`.)
- **Verdict:** **PASS** — All mathematical results (**Lemma 1**, **Lemma 2**, **Theorem 1**, **Corollary 1**, and **Proposition 2**) are **completely sound, rigorous, and faithful to `cs/0208044v1`**, all edge cases hold cleanly, the prior-art status is confirmed open prior to this resolution, and both `verify.py` and independent adversarial tests pass with exact rational arithmetic.

---

## 1. Statement Faithfulness & Prior-Art Check

1. **Verbatim Problem & Definitions (`main.tex` vs. `TARGET.md` & `PROOF.md`):**
   - Verified verbatim alignment with `main.tex`: computable functions (`L102–107`), strict lower semicomputability $d'(x,r) \le d'(x,r+1) < d(x)$ (`L108–117`), probability measures (`L121–125`), $\nu$-$s$-supergales and $\nu$-$s$-gales (`L127–135`), success set $S^\infty[d]$ (`L148–151`), constructive $\nu$-dimension (`L200–207`), well-balanced (`L227–232`), `thm:main` (`L244–249`, with `[constructive]` accurately noted from `L316`/`L335`), and Section 4's weakly balanced question (`L349–367`) together with the general balance-elimination question (`L83–85`).
   - Verified the honest boundary remark (`PROOF.md` L21) that measures with $\nu(w) = 0$ are excluded by Fenner's definition of weakly balanced (`L364`: "if $\nu$ is computable and $> 0$").
2. **Independent Prior-Art Audit:**
   - Audited `notes/scout-4-prior-art.md` and ran independent web searches across Fenner (`cs/0208044`, `cse.sc.edu/~fenner/papers/index.html`), Hitchcock (`cs/0208043`), Lutz (`cs/0203017`, *MLQ* 2005), Lutz–Mayordomo (*SICOMP* 2008, *strongly positive*), Nandakumar (2008/2009, *strongly positive*), Reimann, Staiger, and 2014–2026 follow-ups. Confirmed that Fenner's `cs/0208044` Section 4 question (weakly balanced / arbitrary computable strictly positive $\nu > 0$) remained open prior to this proof, and confirmed `TARGET.md` no longer carries the earlier Staiger *FCT 2011* misattribution.
3. **Minor non-blocking editorial notes (zero mathematical impact; helpful for `RESULTS.md`):**
   - **Theorem number in `main.tex`:** Because `main.tex` (`L19–21`) sets `\newtheorem{definition}[theorem]{Definition}`, Section 3 (`L212`) has Definition 3.1 (`L227`) followed by `\begin{theorem}\label{thm:main}` (`L244`), so `thm:main` compiles as **Theorem 3.2** (rather than `Theorem 3.3` as cited in `TARGET.md` L13, L15, L23, L28 and `PROOF.md` L3, L18; the label `thm:main` and line numbers `L244–249` are exact). Also `TARGET.md` L13/L16 uses `$S[f]$`/`$S[d]$` instead of `$S^\infty[f]$`/`$S^\infty[d]$` (`PROOF.md` already uses `$S^\infty[\cdot]$`).
   - **Parenthetical phrasing at `PROOF.md` L99:** `(as \nu(u) > 0 prevents u \in C_m for 2^{-m} < \nu(u))` — strictly, $2^{-m} < \nu(u)$ prevents *any prefix* $w_m \sqsubseteq u$ from lying in $C_m$ (since $w_m \sqsubseteq u \implies \nu(u) \le \nu(w_m) \le 2^{-m}$).

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

### A. Lemma 1 (Prefix-Free Conservation, `L32–36`) — SOUND
- Checked induction on max length $L$ of finite prefix-free $F$: $F'$ remains strictly prefix-free, missing siblings are absorbed via $d \ge 0$ and $\nu > 0$, $s = 0$ works cleanly ($\nu(w)^0 = 1$), and taking $\sup$ over finite subsets handles arbitrary infinite prefix-free $P$.

### B. Lemma 2 (Computable Monotone Measure-Threshold Cutsets, `L38–61`) — SOUND
- **Part 1 (`L47–48, L55`):** Verified total uniform computability of $\hat{\nu}_m$ in $\mathbb{Q}$, monotonicity $\hat{\nu}_m(wb) \le \hat{\nu}_m(w)$, and induction for $\nu(x) \le \hat{\nu}_m(x) \le \nu(x) + 2^{-|x|-m-1}$ using $r = |wb| + m + 2$ and $\nu(w) \ge \nu(wb)$.
- **Part 2 (`L49, L56`):** Exact rational comparison against $2^{-m}$ eliminates all decidability obstructions at exact dyadic ties $\nu(w) = 2^{-m}$; $C_m$ is uniformly decidable, strictly prefix-free, $\lambda \notin C_m$ (for $m \ge 1$), and $\nu(w) \le \hat{\nu}_m(w) \le 2^{-m}$.
- **Part 3 (`L50, L57–58`):** If $u$ has no prefix $v \sqsubseteq u$ in $C_{m+1}$, then $\hat{\nu}_{m+1}(u) > 2^{-(m+1)}$, so $\nu(u) \ge \hat{\nu}_{m+1}(u) - 2^{-|u|-m-2} > 2^{-(m+1)} - 2^{-(m+2)} = 2^{-(m+2)}$ — verified even at the edge case $|u| = 0$ ($u = \lambda$), where $2^{-|u|-m-2} = 2^{-(m+2)}$.
- **Part 4 (`L51–52, L59–61`):** For any non-atomic $z$, $\hat{\nu}_m(u) \to 0$ guarantees existence & uniqueness of $w_m \in C_m$ along $z$; $|w_{m+1}| \ge 1$ yields $\hat{\nu}_m(w_{m+1}) \le 2^{-(m+1)} + 2^{-m-2} = \frac{3}{4} \cdot 2^{-m} < 2^{-m}$, forcing $w_m \sqsubseteq w_{m+1}$ (allowing equality $w_m = w_{m+1}$ on steep cliffs without harm). For $w_m \sqsubseteq u \sqsubset w_{m+1}$, $\nu(w_m)/\nu(u) < 4$ and iterating $\nu(vb)^s d(vb) \le \nu(v)^s d(v)$ gives $d(u) \le 4^s d(w_m)$ (including $s = 0$).

### C. Theorem 1 & Corollary 1 (`L65–104`) — SOUND
- **Edge cases (`L66–68`):** $d(\lambda) = 0$ with $\nu > 0$ forces $d \equiv 0$ ($S^\infty[d] = \emptyset$, covered by $d_{\{\lambda\}}^{s'}$); $d(\lambda) > 0$ rescales via fixed $2^{-K}$ preserving constructivity and $S^\infty[d]$; $s' > s \ge 0$ guarantees $s' > 0$, and $s$ itself need not be computable.
- **Convergence (`L70–79`):** Every $w \in C_m \cap U_i'$ satisfies both $\nu(w) \le 2^{-m}$ and $d(w) > 2^i$, so Lemma 1 gives $\sum_{w \in C_m \cap U_i'} \nu(w)^{s'} \le 2^{-(s'-s)m-i}$; summing over $m \ge 1$ (overcounting strings in multiple $C_m$ only increases the non-negative sum) yields $M_i \le 2^{-i} \frac{2^{-(s'-s)}}{1 - 2^{-(s'-s)}} < \infty$.
- **Exact $\nu$-$s'$-gale equality (`L80–88`):** Verified all 3 cases on each prefix-free layer $V_j$ of $U = \bigsqcup_{j=0}^\infty V_j$ (including $w = \lambda$ and $U = \{\lambda\}$ where $d_{\{\lambda\}}^{s'}(w) = 2^{-|w|} \nu(w)^{-s'} > 0$) and Tonelli's theorem for non-negative sums.
- **Constructivity (`L94–96`):** Verified uniform computability of $l_x \in \mathbb{Q}_{>0}$ from $\nu > 0$ and positive rational brackets $0 < \underline{p}_r(x) \le \nu(x)^{s'} \le \overline{p}_r(x)$ of width $\le 2^{-r}$ (clamping lower bound by $l_x^{\lceil s' \rceil + 1} > 0$), inclusion $U_{i,r}' \subseteq U_i'$ (using strict $h(x,r) < d(x)$), exhaustion $\bigcup_{r \ge i} U_{i,r}' = U_i'$, strict positivity $S_r(w) > 0$ for all $r \ge 0$ (via $d_{\{\lambda\}}^{s'}$), pointwise convergence $\lim_{r\to\infty} S_r(w) = d'(w)$ (verified via arbitrary finite cutoffs $I_0, F_i \subseteq U_i'$), and strict monotone lower convergence $d''(w,r) \le d''(w,r+1) < d'(w)$ (`main.tex` L113).
- **Success inclusion (`L98–101`):** Atoms $\alpha = \lim_{u \sqsubset z} \nu(u) > 0$ force $d(u) \le \alpha^{-s}$ so $z \notin S^\infty[d]$; non-atomic $z \in S^\infty[d]$ has finite $m^*(u) = \max\{m \ge 1 : w_m \sqsubseteq u\}$ (handling coincident $w_m = w_{m+1}$) giving $w_{m^*(u)} \sqsubseteq u \sqsubset w_{m^*(u)+1}$, hence $d(w_{m(i)}) > 2^i \implies w_{m(i)} \in U_i' \implies d'(w_{m(i)}) \ge i$, forcing $\limsup_{v \sqsubset z} d'(v) = \infty$ since $d'(v) < \infty$ on every finite prefix.
- **Corollary 1 (`L103`):** Valid for all computable strictly positive $\nu > 0$ and all $X \subseteq \mathbf{C}$ (including sets containing atoms of $\nu$, where both infima equal $\inf \emptyset = +\infty$).

### D. Proposition 2 (`L107–125`) — SOUND
- Verified exact conservation and strict positivity of the dyadic plateau measure $\nu$ ($\delta_n = 2^{-(n^2+1)}$, $L_n = 2^{n^2}$) across all disjoint regions (spine $0^n$, plateaus $p_n 0^m$, off-plateau $1/2$-$1/2$ subtrees).
- Verified weak balance for every $\epsilon \in (0, 1)$ ($f(z[0..k-1]) \to 0$ on $0^\infty$ and every ray through $p_n$), failure of well-balancedness via Bernoulli's inequality ($\nu(p_n 0^{L_n}) \ge 2^{-(n+2)}$ while $|p_n 0^{L_n}| = n + 1 + 2^{n^2}$), computable $\nu$-$s$-supergale conservation at every node ($\lambda$, $0^n$, $p_n 0^m$, $p_n 0^{L_n}$, and outside) for every computable $0 < s < s' < \infty$ (with $0^\infty \in S^\infty[d]$), and divergence $\sum_{w \in U_i} \nu(w)^{s'} \ge \sum_{n \ge N_i} (2^{n^2} + 1) 2^{-(n+2)s'} = \infty$ for every $i \in \mathbb{N}$.

---

## 3. Re-Executed Verification & Independent Adversarial Stress Tests

1. **Author `verify.py`:** Re-executed `.venv/bin/python -u targets/fenner-cs0208044-gales-supergales-balance/verify.py`: exited `0`, Suites 1–4 `PASS`; independent AST check confirmed `{'floats': [], 'float_calls': [], 'divs': [], 'imports': ['ast', 'fractions', 'pathlib']}`.
2. **Independent adversarial exact-`Fraction` tests:**
   - Tested Lemma 2 on a depth-8 tree combining steep single-bit cliffs (`1/1024`, forcing $w_1 = \dots = w_{10}$), exact dyadic ties (`1/2`, `1/4`), and `4095/4096` ultra-flat plateaus across 4 extremal $\pm 2^{-r}$ noise patterns: verified `10,384` nestings (`8,727` coincident $w_m = w_{m+1}$), `2,537` inter-cutset $\nu(w_m) < 4\nu(u)$ bounds, Lemma 2(3), and $m^*(u)$ coverage — all `PASS`.
   - Tested Theorem 1 `L96` with explicit imprecise rational lower/upper brackets $\underline{p}_{r+|y|+4}, \overline{p}_{r+|w|+4}$ on a non-prefix-free $U$ with nested chains: verified exact $\nu$-$2$-gale equality and strict monotone lower convergence $0 < d''(w,r) \le d''(w,r+1) < d'(w)$ across all tested strings and stages — `PASS`.
