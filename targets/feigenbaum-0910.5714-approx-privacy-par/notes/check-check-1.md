# Gate 1 Independent Verification — `feigenbaum-0910.5714-approx-privacy-par`

**Verdict:** **PASS**

**Checker:** `check-1` (Flash independent verifier)  
**Date:** 2026-12-23  
**Files checked:**
- [TARGET.md](../TARGET.md) (present; `status: candidate`)
- [PROOF.md](../PROOF.md) (present; `CONTESTED.md` absent)
- [verify.py](../verify.py) (present; zero-float, zero-division)

## 1. Primary-Source Restatement Check
Checked against cached primary source `tools/.arxiv_cache/eprint/0910.5714/apfq-arxiv-v2.tex` (`arXiv:0910.5714v2`, submitted 2009-10-29, v2 2010-06-09):
- **Verbatim conjecture** matches Abstract (`L95–101`), Introduction (`L286–296`), and Open Questions (`L1349–1352`): having proved linear-in-$k$ average-case subjective PAR for the uniform distribution (`thm:mp-bp-spar`, `L871–875`: $\frac{k}{2}+1$ for $\mathrm{2MP}_k$), the authors conjecture that their upper bounds extend to *all* probability distributions over inputs.
- **Definitions match:**
  - $\mathrm{2MP}_k$ with ties broken in favor of party $1$ (`L830–833`, `L858`; remark also covers party-$2$ tie-breaking identically).
  - Ideal and induced $j$-partitions (`L662–690`).
  - Cardinality-based average-case subjective PAR $\max_j \mathbb{E}_D[|R^I_j|/|R^P_j|]$ (`L724–739`), with probability-mass replacement explicitly rejected in `sec-discussion` (`L1301–1326`).
  - Correlated joint distributions $D$ explicitly permitted (`L1309`).
  - $\mathrm{PG}_k$ bijection $(x_1, x_2) \mapsto (x_1, 2^k - 1 - x_2)$ (`L949–951`).
- **Narrower variants disclosed honestly:** `TARGET.md` and `PROOF.md` §3 accurately note that $\mathrm{2SPA}_k$ with unbounded communication has PAR $= 1$ (ascending-price English auction) and that restricting $\mathrm{2MP}_k$ to independent product distributions $D = \mu_1 \times \mu_2$ (or $\mathrm{2SPA}_k$ to $O(k)$ communication) is a separate narrower question. No quantifier drift: the paper's conjecture quantifies over all distributions on $\{0,\ldots,2^k-1\}^2$ and explicitly includes $\mathrm{2MP}_k$.

## 2. Line-by-Line Proof Audit
- **Step 1 (Pairwise disjointness):** Sound. Distinct $(i, i)$ and $(j, j)$ with $i < j$ cannot share a protocol rectangle $A \times B$ since $(i, j) \in A \times B$ has $f(i, j) = 2 \neq 1 = f(i, i)$.
- **Step 2 (Slice sizes):** Sound. $R^I_1(i, i) = \{i\} \times \{0,\ldots,i\}$ (size $i+1$), $R^I_2(i, i) = \{i,\ldots,n-1\} \times \{i\}$ (size $n-i$), $R^P_1(i,i) = \{i\}\times B_i$ (size $|B_i|$), $R^P_2(i,i) = A_i\times\{i\}$ (size $|A_i|$).
- **Step 3 (Markov + AM–GM volume bound):** Sound for every $k \ge 2$ ($n = 2^k \ge 4$, $4 \mid n$).
  - $I = [n/4, 3n/4-1] \cap \mathbb{Z}$ has $|I| = n/2 \ge 2$; for all $i \in I$, $i+1 \ge n/4+1 > n/4$ and $n-i \ge n/4+1 > n/4$.
  - Strict sum inequality $\frac{1}{4}\sum_{i\in I}(\frac{1}{|A_i|}+\frac{1}{|B_i|}) < 2\bar T \implies \sum_{i\in I}(\frac{1}{|A_i|}+\frac{1}{|B_i|}) < 8\bar T$.
  - Markov on $S = \{i\in I : \frac{1}{|A_i|}+\frac{1}{|B_i|} \ge 32\bar T/n\}$ gives $|S| < n/4$, so $|J| = |I\setminus S| > n/4 > 0$.
  - AM–GM on $i \in J$ gives $|A_i||B_i| > n^2/(256\bar T^2)$.
  - Disjointness yields $n^2 \ge \sum_{i\in J}|A_i\times B_i| > n^3/(1024\bar T^2)$, so $\bar T^2 > n/1024 = 2^{k-10}$ and $\bar T > 2^{k/2-5}$.
- **Consequences (1)–(3) & corollaries:** Sound.
  - $k \ge 18$: $2^{18} = 262{,}144 > 102{,}400 = 256\cdot 20^2$, induction step $2(k+2)^2 - (k+3)^2 = k^2 + 2k - 1 > 0$.
  - Full-support $D_{k,\varepsilon} = (1-\varepsilon)D_k + \varepsilon U_k$: every summand $\ge 1 > 0$, so $\mathsf{PAR}_{\mathrm{subj}}(P, D_{k,\varepsilon}) \ge (1-\varepsilon)\bar T > (1-\varepsilon)2^{k/2-5}$; at $\varepsilon = 1/2$, $k \ge 20$ gives $2^{20} = 1{,}048{,}576 > 495{,}616 = 1024\cdot 22^2$.
  - Public-coin randomized corollary (linearity of expectation over the stronger average $\bar T$) and $\mathrm{PG}_k$ bijection corollary (exact) are both sound.

## 3. Clean-Room & Finder Verification
- **Independent clean-room script** (`scratch/check_fjs09.py`, zero-float `Fraction`, written before reading finder's `verify.py`):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_fjs09.py`
  - Exit code: `0`
  - Verified exact inequalities for $k \in [18, 79]$ (and $k \in [20, 79]$ at $\varepsilon = 1/2$), induction polynomial identity for $k \in [1, 49]$, explicit tilings (`bisection`, `reveal_p1`, `reveal_both`) with exact Markov/AM–GM/volume inequalities and `PG_k` bijection for $k \in \{2, 3, 4\}$.
  - Output: `k=2 reveal_p1: PAR1=1, PAR2=5/2, Tbar=7/4, Tbar^2=49/16 > 1/256`; `k=3 reveal_p1: PAR1=1, PAR2=9/2, Tbar=11/4, Tbar^2=121/16 > 1/128`; `CLEAN-ROOM FEIGENBAUM 0910.5714 CHECK: PASS`.
- **Finder script AST audit & run** (`targets/feigenbaum-0910.5714-approx-privacy-par/verify.py`):
  - AST: `lines=256 imports=['ast', 'inspect', 'itertools', 'sys', 'from fractions import Fraction'] floats=[] complex=[] divs=[]`
  - Command: `.venv/bin/python -B -W error -u targets/feigenbaum-0910.5714-approx-privacy-par/verify.py`
  - Exit code: `0`
  - Output: `k=1 all-protocol min T_avg = 5/4`, `k=2 all-protocol min T_avg = 71/48`, `k=3 contiguous min T_avg = 7499/3360`, `ALL VERIFICATION CHECKS PASSED (EXACT ZERO-FLOAT, ZERO-DIVISION).`

## 4. Non-Blocking Residuals & Minor Nits
- **Threshold tightness (non-blocking):** `PROOF.md` states $2^{k/2-5} > k/2 + 1$ for every $k \ge 18$, which is strictly true; note $k = 17$ already satisfies it ($2^{17} = 131{,}072 > 92{,}416 = 256\cdot 19^2$), while $k = 16$ fails ($65{,}536 \le 82{,}944 = 256\cdot 18^2$).
- **Line citation nit (non-blocking):** `PROOF.md` §1 cites `apfq-arxiv-v2.tex` `L800–806` for the definition of $\mathrm{2MP}_k$; in the cached file, `L800–806` lies inside the worst-case lower-bound proof, while tie-breaking for party $1$ appears at `L858` (with $\mathrm{2MP}_k$ introduced earlier).
- **`ResourceWarning` in `verify.py` (non-blocking):** `ast_check_self` line 27 uses `open(__file__, ...).read()` without a `with` block, emitting a `ResourceWarning` on GC (still exits `0` under `-W error`).
- **VoR residual:** Journal version (*ACM Trans. Algorithms* 10(3), Art. 11, 2014, `doi:10.1145/2601067`) and EC '10 extended abstract were not inspected directly; novelty/status check deferred to Gate 2 (`@watch-1`).
