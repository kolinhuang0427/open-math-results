# Gate 1 Independent Verification — `vorel-1403.3972-subset-careful-classes`

**Verdict:** **PASS**

**Checker:** `check-1` (Flash independent verifier)  
**Date:** 2026-12-23  
**Files checked:**
- [TARGET.md](../TARGET.md) (present; `status: candidate`)
- [PROOF.md](../PROOF.md) (present; `CONTESTED.md` absent)
- [verify.py](../verify.py) (present; zero-float, zero-division)

## 1. Primary-Source Restatement Check
Checked against `tools/.arxiv_cache/eprint/1403.3972/subtransFIN_0827c.tex` (`arXiv:1403.3972v4`, 2014; *IJFCS* 27(5):545–570, 2016):
- **Verbatim open problem (`L1264–1269`):** matches word-for-word (*"Namely, such restricted classes include monotonic and aperiodic automata, cyclic and one-cluster automata, Eulerian automata, commutative automata and others. For each such class it is also an open question whether Subset synchronizability or Careful synchronizability is solvable in polynomial time with the corresponding restriction."*).
- **Scope honestly disclosed (`TARGET.md` L24–26):** leaves binary-alphabet aperiodic `Subset synchronizability`, other classes (`Eulerian`, `cyclic`, `one-cluster`), and *weakly* commutative PFAs open.
- **No local duplicate:** `targets/*1403.3972*` contains only this directory; `INDEX.md`/`RESULTS.md` have only unrelated Vorel/synchronizing targets.

## 2. Line-by-Line Proof Audit
- **Theorem 1 (Aperiodic DFAs, `Subset synchronizability` is $\mathsf{PSPACE}$-complete):** **SOUND.**
  - Membership in $\mathsf{NPSPACE} = \mathsf{PSPACE}$: standard subset-tracking nondeterministic search.
  - $\mathsf{PSPACE}$-hardness from a fixed universal DLBA $M$ (constant alphabet $\Sigma = \widehat{\Gamma}\cup\{\#,\$\}$, $|Q| = O(n^2)$, padded to $n \ge 2$ with $c_1$ non-accepting): local transition $\delta_{\mathrm{loc}}$ correctly enforces unique head, no misplaced end-markers, and no stepping off $\vdash/\dashv$. Components $Q_1,\dots,Q_n, Q_{\mathrm{acc}}$ share only absorbing $\mathsf{win}$ and have disjoint private absorbing $\mathsf{dead}_\alpha$.
  - **Claim 1.1 (Aperiodicity, $k = \max(n+1, 3)$):** **SOUND.** Case 1 ($\$$ present): $\delta(q, w^2)=\delta(q, w)$. Case 2 (no $\#,\$$): $p$ hits dead in $\le n+1$ steps on $Q_i$, $a_{\mathrm{cur}}$ monotone in $\{0,1\}$ on $Q_{\mathrm{acc}}$. Case 3 ($\#$ present, no $\$$): on $Q_{\mathrm{acc}}$, $w^2$ resets $(a_{\mathrm{cur}}, a_{\mathrm{prev}})$ to a constant independent of $(a_c, a_p)$; on $Q_i$, either $|u_j|\neq n$ ($j\ge 2$) or $|y|>n$ or $|y|+|u_1|\neq n$ (all absorbing by $w^2$), or $|y|+|u_1|=n$, in which case immediately before the first $\#$ of the second $w$ the triple $\mathrm{cur}$ is uniquely determined by $yu_1$ (independent of $q$ and $\mathrm{prev}$), forcing $\delta(Q_i\setminus\{\mathsf{win},\mathsf{dead}_i\}, w^2)\subseteq \{q^*, \mathsf{dead}_i\}$ for at most one non-absorbing $q^*$; then $\delta(q^*, w) \in \{q^*, \mathsf{dead}_i\}$ gives $\delta(q, w^3) = \delta(q, w^4)$.
  - **Claim 1.2 ($S$ synchronizable $\iff M$ accepts $x$):** **SOUND.** $|S| = n+1 \ge 3$ and disjoint components force $\delta(S, w) = \{\mathsf{win}\}$; $s_{\mathrm{acc}}=(0,0)$ forces $T \ge 1$ delimiter blocks; $Q_1,\dots,Q_n$ enforce $u_t = c_{t+1}$; $Q_{\mathrm{acc}}$ enforces $q_{\mathrm{acc}} \in u_T$.
- **Theorem 2 (Commutative DFAs & Kleene-commutative PFAs in $\mathsf{NL}\subseteq\mathsf{P}$):** **SOUND.**
  - (1) Concatenating pairwise synchronizing words synchronizes all of $S$ by commutativity; checking all pairs $(p,q)\in S\times S$ runs in $\mathsf{NL}$ (by $\mathsf{coNL}=\mathsf{NL}$) and $O(|\Sigma|n^2)$ time.
  - (2) In a Kleene-commutative PFA, any carefully synchronizing word $w = uav$ swaps $a$ to the front preserving definedness on all $q\in Q$, forcing $a\in\Sigma_{\mathrm{tot}}$; hence $w\in\Sigma_{\mathrm{tot}}^*$, reducing to (1) on $(Q, \Sigma_{\mathrm{tot}})$ with $S=Q$ (including $\Sigma_{\mathrm{tot}}=\emptyset$).
- **Theorem 3 (Order-blind monotonic DFAs in $\mathsf{NL}\subseteq\mathsf{P}$, length $\le \binom{n}{2}$):** **SOUND.** Synchronizing $\{\min_\le S, \max_\le S\}$ via a shortest pairwise word ($|w|\le\binom{n}{2}$) sandwiches all $r\in S$ by monotonicity without needing to compute $\le$.

## 3. Clean-Room & Finder Verification
- **Independent clean-room script** (`scratch/check_vorel14.py`, zero-float, written before reading finder's `verify.py`):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_vorel14.py`
  - Exit code: `0`
  - Output:
    - `Theorem 1 DLBA simulation & aperiodicity (k=3, |R1|=1243, |R2|=1170, 13 words): PASS`
    - `Theorem 2 (141 comm DFAs n=3 + Kleene-comm PFA) & Theorem 3 (100 mono DFAs n=3, dist<=3): PASS`
    - `CLEAN-ROOM VOREL 1403.3972 CHECK: PASS`
- **Finder script AST audit & run** (`targets/vorel-1403.3972-subset-careful-classes/verify.py`):
  - AST: `lines=425 imports=['from collections import deque', 'from itertools import combinations,permutations,product'] floats=[] complex=[] divs=[]`
  - Command: `.venv/bin/python -B -W error -u targets/vorel-1403.3972-subset-careful-classes/verify.py`
  - Exit code: `0`
  - Output: `Check 1 PASS` (`|Q|=10592, |Sigma|=8, 86 words w^3==w^4 all states`), `Check 2 PASS` (`141 comm DFAs, 208 mono DFAs order-blind, 640 Kleene-comm PFAs`), `ALL CHECKS PASS`.

## 4. Non-Blocking Residuals
- Gate 2 (`@watch-4`): verify novelty especially for aperiodic `Subset synchronizability` `PSPACE`-completeness (and Kleene-commutative PFA `Careful synchronizability` in `P`/`NL`, noting Theorem 3's standard monotonic pairwise test is already acknowledged in `TARGET.md`).
