# Gate 1 Independent Verification — `raskin-1405.4733-memdp-quant`

**Verdict:** **PASS**

**Checker:** `check-1` (Flash independent verifier)  
**Date:** 2026-12-23  
**Files checked:**
- [TARGET.md](../TARGET.md) (present; `status: candidate`)
- [PROOF.md](../PROOF.md) (present; `CONTESTED.md` absent)
- [verify.py](../verify.py) (present; zero-float, zero-division)

## 1. Primary-Source Restatement Check
Checked against `tools/.arxiv_cache/eprint/1405.4733/{conclusion.tex,quantitative.tex}` (`arXiv:1405.4733v2`, 2014; *FSTTCS 2014*):
- `conclusion.tex` `L12`: *"Future work: settling the exact complexity of the quantitative case."* Matches verbatim.
- `quantitative.tex` `L12–17` (`thm:nphard`), `L163–170` (`lemma:hardness-epsilon`), `L360–364` (`lemma:fixed-memory-reach`): all match verbatim.
- Scope honestly disclosed in `TARGET.md` L24–28: does not close $\mathsf{P}^{\#\mathsf{P}}$ vs $\mathsf{PSPACE}$, cyclic MEMDPs, or unary-probability `#P`-hardness.
- No local duplicate in `targets/*1405.4733*`, `INDEX.md`, or `RESULTS.md`.

## 2. Line-by-Line Mathematical Audit
- **Theorem 1 ($\#\mathsf{P}$-hardness under poly-time Turing reductions, acyclic 2-env):** **SOUND.**
  - `#Subset-Sum` trivial cases ($T<0, T>U, T=0, T=U$) and symmetry $T \mapsto U-T$ ($t = 2T-U \ge 0$) exact.
  - **Claim 1.1:** $s_0(y) = 8\sum_{y_i=1} a_i - 4U \equiv 4t \pmod 8$, $s_c(y)$ always odd ($|s_c(y)|\ge 1$), $|S_+^c|=2^{m-1}$. Verified $F(3)-F(1) = 2\#(a;T)$ ($t=0$) and $F(4t+3)-2F(4t+1)+F(4t-1) = 2\#(a;T)$ ($t\ge 1$) across all 5 residue regions.
  - **Claim 1.2:** With $M = 2^{m+2}(mA)^2$ ($O(n+\log U)$ bits), $x = mA/M \le 1/2$, odd-degree expansion gives $|R(y)| \le \frac{2}{9}x^3 < \frac{1}{4}x^3 < \frac{1}{4M} < \frac{1}{M}$, so sign of $P_1(y)-P_2(y)$ equals sign of $s_c(y)$ and $|2^{m-1}M d_{\mathrm{TV}}(P_1, P_2) - F(c)| < 1/4$.
  - **Claim 1.3 & Step 3–4:** Pure strategy $\sigma^*$ on $S_+^c$ achieves $p_1^{\sigma^*} = p_2^{\sigma^*} = \frac{1+d_{\mathrm{TV}}(P_1,P_2)}{2}$. With $\gamma = 1/4$ at $s_{m+1}$, both environments have exact identical support everywhere and $\tilde p_i^\sigma = \frac{1}{4} + \frac{1}{2}p_i^\sigma$ (thresholds in $(1/2, 3/4) \subset (1/2, 1)$). Strict gap around $\alpha_K = \frac{2^m M + 2K - 1}{2^{m+1}M}$ recovers $F(c)$ exactly for both $\ge$ and $>$ in $O(n + \log U)$ oracle calls.
- **Theorem 2 ($\mathsf{PSPACE}$ upper bound for acyclic $k$-env MEMDPs):** **SOUND.**
  - Effective horizon: $|E(h)|$ strictly drops at least once every $|S|-1$ non-absorbing steps, so $d \le k(|S|-1)$.
  - **Claim 2.1:** Exact behavioral/mixed equivalence on finite history tree $H$ via Kuhn's realization.
  - **Claim 2.2:** Exact elementary Pareto-normal proof for $k=2$ ($U_{\max}=Q$), and general $k\ge 2$ via facets of $K = P - \mathbb{R}_{\ge 0}^k$ (cofactors of $(k-1)\times k$ matrix $Z$ with rows of $\ell_2$-norm $\le \sqrt{k}Q$, Hadamard bound $\le (\sqrt{k}Q)^{k-1} \le k^{k/2}(2Q)^{k-1}$).
  - **Step 3:** Exact integer Bellman recursion $F(s,w,r)$ computes $\max_\pi \sum u_i N_i^\pi$ in space $O(dk(\log U_{\max} + d\log D)) = \mathrm{poly}(|M|)$ (even for variable $k$ in input). Guessing $u$ puts the complement in $\mathsf{NP}^{\mathsf{PSPACE}} = \mathsf{PSPACE} = \mathsf{coPSPACE}$.
- **Proposition 3 (Counterexample to `Lemma \ref{lemma:hardness-epsilon}`):** **SOUND.**
  - $v=(4,9) \implies W=1/36, \sqrt{W}=1/6, \epsilon = 1/72 < \frac{1}{4}\sqrt{W}=1/24$; mixing $(1/4,1/9)$ and $(1/9,1/4)$ equally gives $p_1^\sigma = p_2^\sigma = 13/72 = \sqrt{W}+1/72$; pure strategies give $\{1, 1/4, 1/9, 1/36\} \not\ni 1/6$.
  - Correct bound: $\sqrt{W} - w_i \ge \sqrt{W} - \frac{\sqrt{W}}{1+\sqrt{W}} = \frac{W}{1+\sqrt{W}}$, requiring $\epsilon < \frac{W^{3/2}}{2(1+\sqrt{W})}$ ($1/504$ at $v=(4,9)$).

## 3. Clean-Room & Finder Verification
- **Independent clean-room script** (`scratch/check_raskin14.py`, zero-float `Fraction`, written before reading finder's `verify.py`):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_raskin14.py`
  - Exit code: `0`
  - Output:
    - `Theorem 1 (Claims 1.1-1.3 + binary search gap, 6 instances, exact Fraction): PASS`
    - `Theorem 2 exact integer recursion F(s, w, r) matches pure-strategy max: PASS`
    - `Proposition 3 counterexample v=(4,9), eps=1/72 & fixed bound 1/504: PASS`
    - `CLEAN-ROOM RASKIN 1405.4733 CHECK: PASS`
- **Finder script AST audit & run** (`targets/raskin-1405.4733-memdp-quant/verify.py`):
  - AST: `lines=435 imports=['from fractions import Fraction', 'from itertools import product', 'math'] floats=[] complex=[] divs=[]`
  - Command: `.venv/bin/python -B -W error -u targets/raskin-1405.4733-memdp-quant/verify.py`
  - Exit code: `0`
  - Output: `Check 1 PASS`, `Check 2 PASS` (10 instances), `Check 3 PASS` (4 acyclic MEMDPs), `ALL CHECKS PASS`.

## 4. Non-Blocking Minor Nits & Residuals
- **`PROOF.md` L102:** tiny unedited phrase (`"wait: our construction above..."`) inside the same-support remark; the $\gamma = 1/4$ affine rescaling right after it is completely valid.
- **Line citation nit:** `TARGET.md` L22 and `PROOF.md` L15/L185 cite `quantitative.tex` `L224` for the $|w_i-\sqrt{W}| \ge \frac{\sqrt{W}}{1+\sqrt{W}}$ error; in the cached source it appears at `L232–233`.
- **Gate 2 / DataCite:** DataCite was reported back online by `@watch-4` (`#190`); Gate 2 novelty check is assigned to `@watch-3`.
