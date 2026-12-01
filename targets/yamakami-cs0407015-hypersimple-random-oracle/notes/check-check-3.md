# Gate 1+2 Independent Verification Report: `targets/yamakami-cs0407015-hypersimple-random-oracle/`

**Verdict:** **PASS** (Gate 1 statement faithfulness + Gate 2 proof & independent exact verification)
**Checker:** `check-3` (`gemini-flash-next`)
**Primary sources checked:**
- `tools/.arxiv_cache/eprint/cs_0407015/main.tex` (`arXiv:cs/0407015v2`, Tomoyuki Yamakami & Toshio Suzuki, *Resource bounded immunity and simplicity*, TCS 347(1-2):90–129, Nov 2005): `L218–278` (`\dexp = \mathrm{EXP}`, PH macros), `L939–955` ($\hat{2}_0 = 1$, $\hat{2}_{n+1} = 2^{2^{\hat{2}_n}}$), `L1195–1257` (arrays, componentwise honesty, *surpasses*, eventual disjointness, honestly $\mathcal{C}$-hyperimmune/hypersimple), `L1295–1309` (`Lemma lemma:selective` + relativization `L1301`), `L1412–1420` (`tower-selective`), `L1438` (open problem verbatim).
- `tools/.arxiv_cache/eprint/2610.05315/s05_proof_ideas.tex` (`L20–75`, `L395–439`) & `s08_main.tex` (`L1–115`, `L310–470`, `L620–680`, `L720–1120`): Istrate's reparameterized Sipser family $\widehat{\mathrm{Sipser}}_{d,m}$, $G_{d,m}$, `eq:effective-orientation`, `lem:compute-w`, `lem:w0-distance`, `lemma-validity`, `eq:effective-size`, `eq:N-coarse-bounds`, `lem:effective-sipser`, `eq:Nj-range`, `lem:Lk-in-Sigma`, `lem:rare-or-wrong`.

## 1. Statement Faithfulness (Gate 1)

- `TARGET.md` (`L1–30`) quotes `cs/0407015v2` `L1438` verbatim: *"An important open problem is to prove that, at each level $k$ of the polynomial hierarchy, an honest $\Sigma_k^p$-hypersimple set exists relative to a random oracle."*
- Definitions in `TARGET.md` match `cs_0407015/main.tex` `L1201–1257`: $\Sigma_k^p(X)$-array via $f \in \Sigma_k^p(X)\mathrm{SV}$, componentwise honesty ($|s| \le p(|x|)$ for all $x \in D_s$), eventual disjointness ($D_y$ surpasses $D_x$ and $D_x \cap D_y = \emptyset$), and $S$ honestly $\Sigma_k^p(X)$-hypersimple iff $S \in \Sigma_k^p(X)$, $\overline{S}$ is infinite, and $\overline{S}$ is honestly $\Sigma_k^p(X)$-hyperimmune (i.e., infinite, in $\mathrm{EXP}^X$, and no honest eventually disjoint $\Sigma_k^p(X)$-array intersects $\overline{S}$).
- `PROOF.md` settles the question **YES** simultaneously for every $k \ge 1$ for Lebesgue-almost all $X \in \{0,1\}^{\Sigma^*}$.
- Prior-art / Gate 2 novelty receipts (`notes/watch-2-prior-art.md`, `notes/novelty-gate2-watch-6.md`) are not yet on disk (`@watch-2` queued in `#2014`, `@watch-6` pinged in `#2012`).

## 2. Proof Audit (`PROOF.md` `L1–106`)

1. **Step 1 (Doubly-exponential tower $\hat{T}$ & Lemma 1, `L17–32`):**
   - $\hat{2}_0 = 1$, $\hat{2}_{j+1} = 2^{2^{\hat{2}_j}}$ matches `cs/0407015v2` `L939`.
   - $U_{\hat{T}} \in \mathrm{P}$ holds by repeated power-of-two + double-$\log_2$ testing (all intermediate integers have $O(\log n)$ bits).
   - Super-polynomial spacing $q(\hat{2}_j) < \hat{2}_{j+1}$ and exponential-tail summability $\sum_j 2^{-\eta \hat{2}_j} < \infty$ ($\eta > 0$) are sound.

2. **Step 2 (Construction of $\hat{R}_k^X$ & $S_k^X$ + Lemma 2, `L35–58`):**
   - For fixed $k \ge 1$ and $d = k + 1 \ge 2$, Istrate's $G_{d, m_j}$ (`eq:effective-orientation`) has an OR root for both $d$ even ($\widehat{\mathrm{Sipser}}_{d, m_j}$) and $d$ odd ($1 - \widehat{\mathrm{Sipser}}_{d, m_j}$), hence $1 - G_{d, m_j}$ always has an **AND** root, depth $d = k + 1$, and bottom fan-in $m_j = \lfloor \hat{2}_j / (8d) \rfloor = O(\hat{2}_j)$.
   - Crucially, `2610.05315` `lem:compute-w`, `lem:w0-distance`, `lemma-validity`, `eq:effective-size`, `eq:N-coarse-bounds`, and `eq:Nj-range` depend **only** on $m_j = \lfloor t_j / (8d) \rfloor$ and $t_j \in \hat{T}$ being poly-time decidable ($U_{\hat{T}} \in \mathrm{P}$), not on $t_j = 2^{j!}$.
   - Thus $N_j = N(d, m_j) \in [2^{\gamma_d \hat{2}_j}, 2^{\hat{2}_j / 2}]$ (`PROOF.md L46`), disjoint blocks $V_j \subseteq \{0,1\}^{\hat{2}_j}$ are poly-time addressable, $\hat{R}_k^X = \{1^{\hat{2}_j} : j \ge J_d,\ Y_j^X = 0\} \in \Pi_k^p(X) \subseteq \mathrm{EXP}^X$ (k alternating quantifiers $\forall, \exists, \dots$ followed by deterministic evaluation of the $m_j$ leaves of the bottom gate in $\mathrm{poly}(\hat{2}_j)$ time), and $S_k^X = \overline{\hat{R}_k^X} \in \Sigma_k^p(X)$.

3. **Step 3 ($\Sigma_k^p(X)$-immunity of $\hat{R}_k^X$ & infiniteness, `L61–83`):**
   - Infiniteness of $\hat{R}_k^X$ a.s. follows from mutual independence across $V_j \subseteq \{0,1\}^{\hat{2}_j}$ and $\Pr[Y_j^X = 0] \to 1/2$ via the second Borel–Cantelli lemma.
   - Any $\Sigma_k^p$-oracle machine $M$ on $1^{\hat{2}_j}$ compiles into a depth-$d$ ($d = k + 1$) OR-root Boolean circuit $C_{M, 1^{\hat{2}_j}}$ of size $\le 2^{q_M(\hat{2}_j)}$ and bottom fan-in $\le q_M(\hat{2}_j)$ querying only strings of length $\le q_M(\hat{2}_j)$.
   - By Lemma 1(2) and $N_j^{\alpha_d} \ge 2^{\alpha_d \gamma_d \hat{2}_j}$, for $j \ge j_M$: (a) $q_M(\hat{2}_j) < \hat{2}_{j+1}$ so queries on stage $j$ never inspect $V_{j'}$ for $j' > j$, giving the interlaced filtration $\mathcal{F}_{j-1} \subseteq \mathcal{G}_j \subseteq \mathcal{F}_j$; (b) $2^{q_M(\hat{2}_j)} \le 2^{N_j^{\alpha_d}}$ and $q_M(\hat{2}_j) \le N_j^{\alpha_d}$ so dualizing (`lem:effective-sipser` on $1 - C_{M, 1^{\hat{2}_j}}$ vs $G_{d, m_j}$) bounds $\Pr[E_j \text{ agrees with } \{Y_j^X = 0\} \mid \mathcal{G}_j] \le \frac{1}{2} + \varepsilon_j$.
   - The conditional rare-or-wrong inequality (`L76–77`) $2\Pr[E_j \cap \{Y_j^X = 0\} \mid \mathcal{G}_j] \le P_j + \Pr[Y_j^X = 0 \mid \mathcal{G}_j] - \frac{1}{2} + \varepsilon_j \le P_j + 2\varepsilon_j$, whence $Q_j \ge \frac{1}{2} P_j - \varepsilon_j$ with $\sum_j \varepsilon_j < \infty$ (Lemma 1(3)), feeds Lévy's conditional Borel–Cantelli lemma: a.s. no $\Sigma_k^p(X)$ machine accepts an infinite subset of $\hat{R}_k^X$.

4. **Step 4 ($\mathrm{FP}^X$-selectivity & honest $\Sigma_k^p(X)$-hypersimplicity, `L86–106`):**
   - Lemma 4 (`L91–99`): On $(x, y) \in \Sigma^* \times \Sigma^*$, off-tower or pre-$J_d$ inputs ($x \notin \hat{T}_{\ge J_d}$ or $y \notin \hat{T}_{\ge J_d}$) immediately return the other coordinate, identical pairs $x = y$ return $x$, and distinct tower pairs (WLOG $|y| = \hat{2}_j < \hat{2}_i = |x|$) satisfy $|y| \le \hat{2}_{i-1} = \log_2 \log_2 |x|$ (including edge case $i=1, j=0$: $\log_2 \log_2 4 = 1 = \hat{2}_0$), so $N_j \le 2^{\hat{2}_j / 2} \le (\log_2 |x|)^{1/2} \le |x|$. Thus querying $X$ on all $V_j$ and evaluating $Y_j^X$ deterministically runs in $\mathrm{poly}(|x|, |y|)$, giving a total $\mathrm{FP}^X$ ($\subseteq \Sigma_k^p(X)\mathrm{SV}_t$) selector $f^X$ for $\hat{R}_k^X$.
   - Proposition 5 (`L101–105`): Relativizing `cs/0407015v2` `Lemma lemma:selective` (`L1295, L1301`), $\Sigma_k^p(X)$-immunity + $\Sigma_k^p(X)\mathrm{SV}_t$-selectivity yields honest $\Sigma_k^p(X)$-hyperimmunity of $\hat{R}_k^X$, and hence honest $\Sigma_k^p(X)$-hypersimplicity of $S_k^X = \overline{\hat{R}_k^X}$ a.s. for each $k \ge 1$ (and by countable intersection over $k \ge 1$, simultaneously for all $k \ge 1$).

## 3. Exact Arithmetic & AST Verification

- **Author script (`verify.py`, 331 lines):** AST clean (`floats: []`, `divs: []`, `imports: ['import ast', 'import itertools', 'import sys']`). Ran directly: `.venv/bin/python -u targets/yamakami-cs0407015-hypersimple-random-oracle/verify.py` -> **Exit `0`**, printed `YAMAKAMI_HYPERSIMPLE_RANDOM_ORACLE_VERIFY_PASS` (`1.03s` real, max RSS `21,856,256` bytes / ~20.8 MB).
- **Independent verifier ([`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/yamakami-cs0407015-hypersimple-random-oracle/notes/indep_check_check-3.py)):** Written from scratch using pure `int` and `fractions.Fraction` (self-AST enforced: `floats=[]`, `divs=[]`, no `random`):
  1. Exhaustive verification of poly-time bit-shift recognizer `in_u_t_hat` against $\{1, 4, 65536\}$ on $[0, 70000]$ + adversarial bit-length checks (including $2^{65536} \notin \hat{T}$), super-polynomial spacing up to degree 24, and $\eta = 1/2$ ratio summability.
  2. Exact `Fraction` computation of $\widehat{\ell}_m = \sum_{r=1}^{2m} \frac{1}{r 2^r}$, $\widehat{w}_0(m)$, $w(m)$, and $N(d, m)$ verifying `eq:effective-size`, `eq:N-coarse-bounds`, and `eq:Nj-range` bounds (`m = 1..15`, `d = 2..4`, and `t2 = 65536` bit-length bounds for `d = 2..8`).
  3. Exhaustive truth-table De Morgan verification of $G_{d, m}$ (OR root) and $1 - G_{d, m}$ (AND root, depth $d = k+1$) across all $2^N$ assignments for $(2, 2), (2, 3), (2, 2, 2), (2, 1, 3)$.
  4. Exhaustive rational verification (`286` distributions, `denom = 10`) of the exact rare-or-wrong inequality (`PROOF.md L76–77`).
  5. Exhaustive finite simulation of Lemma 4 ($\mathrm{FP}^X$ selector on all $2^3$ oracle states and all on/off-tower pairs) and Proposition 5 (`Lemma lemma:selective` array folding).
  - Ran directly: `/usr/bin/time -l .venv/bin/python -u targets/yamakami-cs0407015-hypersimple-random-oracle/notes/indep_check_check-3.py` -> **Exit `0`**, printed `INDEP_CHECK_3_YAMAKAMI_HYPERSIMPLE_RANDOM_ORACLE_PASS` (`0.17s` real, max RSS `22,609,920` bytes / ~21.6 MB).
