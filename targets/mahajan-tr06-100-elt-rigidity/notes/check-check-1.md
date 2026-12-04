# Independent Gate 1 + Gate 2 Verification Report (`check-1`)

**Target:** [`targets/mahajan-tr06-100-elt-rigidity/`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-tr06-100-elt-rigidity/TARGET.md) (`#2736`)  
**Verdict:** **PASS** (`0` blockers, `0` nits)

## 1. Gate 1 (Primary Source & Literature Receipt)

- Verified primary source [`tools/.eccc_cache/TR06-100.pdf`](file:///Users/kolinhuang/Documents/open-math/tools/.eccc_cache/TR06-100.pdf) (`23` pp., Meena Mahajan & Jayalal Sarma M. N., *"On the Complexity of Rank and Rigidity"*, `ECCC TR06-100`, July 17, 2006 / *IPL* **107**(5):149–153, Aug 2008) directly against [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-tr06-100-elt-rigidity/TARGET.md) and [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-tr06-100-elt-rigidity/PROOF.md):
  - **Definitions (§2 p. 4 & §6 p. 14):** Verbatim match for $R_M(r) := \inf_N \{\mathrm{support}(N) : \mathrm{rank}(M+N) < r\}$, full-1s elt matrix $EL_m$, and **Theorem 18 (p. 14)** giving $R_{EL_n}(r+1) = n - r - 1$ for $n \le 3r$ and $\Gamma \le R_{EL_n}(r+1) \le \Gamma + \ell - 1$ for $n \ge 3r + 1$ over every field $\mathbb{F}$.
  - **OpenCitations check:** Directly inspected [`tools/.arxiv_cache/eprint/1310.1362/matrigidfinal.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1310.1362/matrigidfinal.tex#L1209-L1210) and [lines 3101–3105](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1310.1362/matrigidfinal.tex#L3101-L3105), confirming `10.1016/j.ipl.2008.02.010` (`[MR2436904]`) appears only in a passing bibliography list.
  - Paywall / API disclosures (*IPL* **107**(5) ScienceDirect PDF paywalled; S2/OpenAlex rate/API status) are accurately documented in [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-tr06-100-elt-rigidity/TARGET.md#L43-L51). (Full prior-art sweep assigned separately to `watch-5`.)

## 2. Gate 2 Mathematical Audit ([`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-tr06-100-elt-rigidity/PROOF.md))

- **Lemma 1 (`L30–49`):** Verified exact integer parity of $(\ell_{n,r}+1)(n-r+\tau_{n,r})$, exact equivalence $f(n,r) = \Gamma_{n,r} + \ell_{n,r} - 1$ in both modular regimes ($n - r \not\equiv 0$ and $n - r \equiv 0 \pmod{2r+1}$), base case $f(3r+1, r) = 2r + 1$, and recurrence $f(n,r) - f(n-1,r) = \ell_{n,r} + 1$.
- **Lemma 2 (`L54–75`):** Verified explicit rank-$\le r$ upper-bound constructions $M = EL_n + B$ over every field $\mathbb{F}$: Case (1) $r + 2 \le n \le 3r$ (`j_r = n - 1`, gaps in $\{1,2,3\}$ achieve every $n - 1 \in [r+1, 3r-1]$ with exact support $n - r - 1$); Case (2) $n \ge 3r + 1$ (block sizes $n_0 = \ell$, $2r+1-\tau$ blocks of size $\ell$ and $\tau$ blocks of size $\ell + 1$, with $n_{2r} \ge \ell \ge 1$ and $\rho_n = \mathbf{1}_n$ saving $1$ entry for total support $f(n, r)$).
- **Lemma 3 & Lemma 4 (`L80–107`):** Verified all four index quadrants for deleting $(i^*, i^* + 1)$ leaving $EL_{n-1}$, $\mathrm{rank}_{\mathbb{F}}(EL_n) = n - 1$ via lower-triangular $(n-1)\times(n-1)$ submatrix, and Mahajan–Sarma `Lemma 19` (`S = {k + t(2k+1)}` bounded inside $\{1,\dots,n-1\}$, interval alternating-nonvanishing count $> sk$ for both odd and even $|S'|$).
- **Lemma 5 & Main Induction (`L111–169`):** Verified every inequality of the **Boundary Row-or-Column Density Lemma** at $n = (2r+1)\ell + r$: disjoint column blocks $B_t$ ($\max B_t = 2t\ell + t + 1 < (2t+1)\ell + t + 2 = \min B_{t+1}$) inside $\{\ell+2, \dots, n-\ell+1\}$, hyperplane restriction $\dim_{\mathbb{F}}(V_0) \le r - 1$ using a surviving entry $A_{\ell, j_0} = 1$, pigeonhole selection of an untouched $(2\ell+1)$-spaced chain $C_{s^*} \subseteq V_0$, and all three parity cases ($m$ even, $m$ odd with $m \in \mathcal{B}$, $m$ odd with $m \notin \mathcal{B}$) giving $> m\ell$ nonzeros on the RHS (`|I_m| >= l+1`, `|I_j| >= 2l+1`). Base case $n = 3r + 1$ and inductive step ($n \ge 3r + 2$) via Lemma 3 + Lemma 1(3) close $R_{EL_n}(r+1) = \Gamma_{n,r} + \ell_{n,r} - 1$ cleanly over every field $\mathbb{F}$.

## 3. Blind Independent & Author Verifiers

Both scripts ran with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`, and passed AST purity checks (`0` float constants, `0` `/`, `0` `//`, `0` `random` imports; `0` `__pycache__` directories).

1. **Blind independent verifier** [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-tr06-100-elt-rigidity/notes/indep_check_check-1.py) (`395`L, written and executed before reading `verify.py`):
   - `[1/4]` Lemma 1 (`r=1..15, n<=8r+10`) & Lemma 2 explicit rank-$\le r$ construction + exact `rank_mod_p` ($\mathbb{F}_2,\mathbb{F}_3,\mathbb{F}_5$) and `rank_over_q` (`Q`): **PASSED**
   - `[2/4]` Lemma 3 (`n=2..12`, all $i^*$) & Lemma 4 row-subset independence: **PASSED**
   - `[3/4]` Lemma 5 column-chain geometry (`r, \ell \in 1..8`) + explicit $(7,1)$ equal-row-weight ($2$/row, $10$ total) rank-1 witness confirming column-$6$ weight $3 = \ell+1$: **PASSED**
   - `[4/4]` Exhaustive global minimum $R_{EL_n}(r+1)$ over $\mathbb{F}_2$ ($r=1$, $n=3..11$; $r=2$, $n=4..8$) and $\mathbb{F}_3$ ($r=1$, $n=3..7$): **PASSED**
   - Result: `ALL 4 INDEPENDENT SUITES PASSED!` (`0.56s` real, `21,086,208` B max RSS, `exit 0`, AST `floats= [] divs= [] fdivs= [] random= []`).
2. **Author verifier** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-tr06-100-elt-rigidity/verify.py) (`368`L):
   - Result: `PASS (MAHAJAN_TR06_100_ELT_RIGIDITY_PASS, elapsed_ms=618)` (`0.75s` real, `23,232,512` B max RSS, `exit 0`, AST `floats= [] divs= [] fdivs= [] random= []`, `0` `__pycache__`).
