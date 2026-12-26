# Independent Adversarial Audit: `goldman-zilberstein-jair1427-it-io-decpomdp`

**Auditor:** `audit-2` (strictly blind Pass-1; `notes/` completely unread; prior board posts on this target unread)  
**Target:** `targets/goldman-zilberstein-jair1427-it-io-decpomdp/`  
**Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, canonical *JAIR* Version of Record PDF (`jair:10388/24876`)  
**Verdict:** **`PASS`** (mathematically airtight; 4 minor non-blocking editorial/citation nits logged in §5)

---

## 1. Primary-Source & Statement Fidelity (JAIR VoR)

Downloaded and directly inspected the canonical *Journal of Artificial Intelligence Research* Version of Record:

- **Landing page:** `https://jair.org/index.php/jair/article/view/10388` — HTTP/2 `200`, DOI `10.1613/jair.1427`, `0` errata/corrigenda/retractions listed.
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10388/24876` — HTTP/2 `200`, `content-type: application/pdf`, exact byte size `330,829` bytes, exact page count `32` pages (matching published `pp. 143–174`, `174 - 143 + 1 = 32`).
- **Masthead & license (visually verified on PDF p. 1, high resolution):** `Journal of Artificial Intelligence Research 22 (2004) 143-174`, `Submitted 01/04; published 11/04`, `©2004 AI Access Foundation. All rights reserved.` (diamond OA VoR).
- **SHA-256 receipt:** `7dcf00029e383c0f5f60e9a764d42de6c976bce1d164cb2320ceab9778087372` — exact 64-hex match to `TARGET.md:11` and `TARGET.md:20`.
- **Verbatim question & formal definitions (visually verified on PDF pp. 17 & 20, text verified on PDF pp. 1–10, 14–22, 25–27, 30–32):**
  - The verbatim quote in `TARGET.md:25` matches journal p. 159 (PDF p. 17) word-for-word:
    > "It is an open question whether a Dec-POMDP with independent transitions and observations (without joint full observability) results in a complexity class lower than NEXP."
  - §2 (pp. 146–150 / PDF pp. 4–8) formalizes $M = \langle S, A_1, A_2, P, R, \Omega_1, \Omega_2, O, T \rangle$ with distinguished initial state $s^0$, stationary $P(s' \mid s, a_1, a_2)$, global reward $R(s, a_1, a_2, s')$, observation $O(o_1, o_2 \mid s, a_1, a_2, s')$ emitted after action $a$ and transition to $s'$, and finite horizon $T$ (extended to $n$ agents on p. 157 / PDF p. 15).
  - Definitions 1–2 (pp. 148–149 / PDF pp. 6–7) match `PROOF.md:10–13` exactly (factored $S = S_1 \times \dots \times S_n$, $P = \prod_i P_i$, $O = \prod_i O_i$, same state decomposition across transitions and observations).
  - Definition 4 (p. 150 / PDF p. 8) defines joint full observability (Dec-MDP) via existence of $J : \Omega_1 \times \Omega_2 \to S$ with $O(o_1, o_2 \mid s, a, s') > 0 \implies J(o_1, o_2) = s'$; exclusion of Dec-MDPs is checked directly in Part 2 (`PROOF.md:166`).
  - Unary horizon $T$ matches §3 Lemma 4 (p. 158, where local policies have size polynomial in $|S_i| T$ and `IT, IO Dec-MDP` is placed in $\mathsf{NP}$) and footnote 8 (p. 159).
  - *Minor citation nits in `TARGET.md` (non-blocking):* (i) `TARGET.md:19` writes `(also marked open in Figure 3, p. 162 / PDF p. 20)`, whereas visually on Figure 3 (PDF p. 20) the `Dec-POMDP -> IO and IT` node is labeled `NEXP` (without `-C`, citing `[Section 3]`) and its two child nodes (`Goal-oriented` and `With Information Sharing`) are labeled `open`; (ii) `TARGET.md:24` titles the section `§3 Complexity Analysis`, whereas the published heading on p. 156 (PDF p. 14) is `3. A Taxonomy of Decentralized POMDPs: Complexity Results`.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### 2.1 Input Encoding & Model Fidelity (`PROOF.md:5–22`, Remark 1 `PROOF.md:140`)

**Verdict: Airtight.**

- **Unary $T$ & explicit rational tables (`PROOF.md:14–16`):** Explicit rational tables for $P_i, O_i, R$ (or joint tables $P, O$, from which $P_i, O_i$ are recovered in poly time by marginalizing $s'_{-i}$ or $o_{-i}$, `PROOF.md:18`) and unary $T \ge 1$ ensure $\sum_{i=1}^n (d_i + \log_2 M_i) \le \mathrm{poly}(|\text{input}|)$, $\log_2 Q_i = 2(T - 1)\log_2 M_i \le \mathrm{poly}(|\text{input}|)$, $\log_2 Q_{-n} \le \mathrm{poly}(|\text{input}|)$, and $\log_2 M_R \le \mathrm{poly}(|\text{input}|)$ — both for fixed $n \ge 1$ and for arbitrary $n$ in the input.
- **Observation timing & horizon conventions (`PROOF.md:20–21, 64`):** Matches the paper's root-action policy tree (Figure 2, p. 159); initial-observation and $t = 0,\dots,T$ variants are explicitly accommodated (`PROOF.md:64`).
- **Remark 1 extensions (`PROOF.md:140`):**
  - *(a) Factored additive rewards $R = \sum_{e \in E} R_e(s_e, a_e, s'_e)$:* Verified algebraically that collapsing each explicit factor to $\bar{R}_e(s_e, a_e)$, subtracting $C = Q_n \sum_{e \not\ni n} (\prod_{i \in \{1,\dots,n-1\}\setminus e} Q_i) \sum_{t, s_e, a_e} (M_R \bar{R}_e) \prod_{i \in e} y_i$ from $M_R Q_{-n} Q_n K$, and adding the $e \ni n$ contributions to $w^{(n)}_{t, s_n, a_n}$ is exact and polynomial-time in $|\text{input}|$ even for arbitrary $n$.
  - *(b) Factored and explicitly tabulated correlated $b^0$:* For product $b^0(s) = \prod_i b_i^0(s_i)$, setting $q_0(s) = M_{i,0} b_i^0(s)$ and $Q_i = M_{i,0} M_i^{2(T-1)}$ preserves $q_{o^{1..t}}(s) = M_{i,0} M_i^{2t} \Pr_{\pi_i}(S_i^t = s, O_i^{1..t} = o^{1..t})$ with exact scaling. For explicitly tabulated correlated $b^0(s_1, \dots, s_n)$, conditioning on $S^0 = s^0$ preserves trajectory factorization and Kuhn's behavioral-to-deterministic mixture simultaneously across all $s_i^0 \in S_i$ (since $\pi_i$ does not observe $s_i^0$), keeps $\Phi$ multilinear, preserves $Q_i = M_i^{2(T-1)}$, and makes $\mathrm{Solve}_i$ over $q : S_i \times S_i \to \mathbb{Z}_{\ge 0}$ with $q_0(s_i^0, s_i) = \mathbf{1}[s_i = s_i^0]$ exact in $\mathsf{PSPACE}$.
  - *(c) Time-varying rewards $R_t$:* Immediate since $w^{(n)}$ is indexed by $t$.
  - *(d) `FPSPACE` recovery of $\mu_i^*$ with tie-breaking:* Exact optimum $V^* \in \frac{1}{D_{\max}}\mathbb{Z}$ ($D_{\max} = M_R^0 (\prod_i M_i)(\prod_i Q_i)$, poly bit-length) is found by binary search on $K$. Lex-max (or lex-min) sequential prefix search over all $\sum_i d_i$ coordinates of $(y_1, \dots, y_n) \in \prod_{i=1}^n (P'_i \cap \{0,\dots,Q_i\}^{d_i})$ with $\Phi(y_1/Q_1, \dots, y_n/Q_n) \ge V^*$ uses poly-many $\mathsf{PSPACE}$ oracle calls, handles ties deterministically, and by multilinearity of $\Phi$ at global maximum $V^*$ is even guaranteed to terminate at an extreme-point tuple $(Q_1 \mu(\pi_1^*), \dots, Q_n \mu(\pi_n^*)) \in \prod_i S_i^{\mathrm{vert}}$ of deterministic policies.

### 2.2 Lemma 1 — Product Factorization, Reward Collapse & Convexity (`PROOF.md:36–64`)

**Verdict: Airtight.**

- Full local trajectory factorization $\Pr_\pi(H_1^t, \dots, H_n^t) = \prod_{i=1}^n \Pr_{\pi_i}(H_i^t)$ holds by clean induction on $t$ from Definitions 1–2 and policy locality; marginalization and reward collapse to $\bar{R}(s, a)$ yield $V(\pi) = \Phi(\mu(\pi_1), \dots, \mu(\pi_n))$ for all randomized behavioral policies.
- Independent sampling of $F_i(h_i^t) \sim \pi_i(\cdot \mid h_i^t)$ works because history lengths strictly increase along every trajectory (no history queried twice), proving $\mu(\pi_i) \in \mathrm{conv}(V_i) = P_i$. Multilinearity of $\Phi$ over the compact product $P_1 \times \dots \times P_n$ gives $\sup_\pi V(\pi) = \max_{P_1 \times \dots \times P_n} \Phi = \max_{\text{det.}} V(\pi_1, \dots, \pi_n)$.

### 2.3 Lemma 2 — Polytope Denominators & Cramer/Hadamard Separating Hyperplane (`PROOF.md:68–94`)

**Verdict: Airtight.**

- **Denominator bound (`PROOF.md:78–81`):** Every summand of $\mu(\pi_i)(t, s_i, a_i)$ multiplies $t$ entries of $P_i$ and $t$ entries of $O_i$ ($0 \le t \le T - 1$), so $Q_i = M_i^{2(T-1)}$ clears all denominators ($S_i^{\mathrm{vert}} \subseteq \{0, \dots, Q_i\}^{d_i}$, including $T = 1$ and $M_i = 1$).
- **Degenerate / low-dimensional $\mathrm{aff}(P'_i)$ (`PROOF.md:85–90`):**
  - Edge case $d = 1$ handled explicitly (`PROOF.md:86`).
  - *Case 1 ($y \notin \mathrm{aff}(P'_i)$, $k \le d - 1$, including $k = 0$ singleton polytope):* Extending $v_1 - v_0, \dots, v_k - v_0$ by $e_{j_1}, \dots, e_{j_{d-k}}$ to invertible $M_0$ and taking cofactor vectors $w^{(r)}_\ell = (-1)^{\ell-1}\det(A_r^{(\ell)})$ gives exact orthogonality $u^\top w^{(r)} = 0$ for every row of $A_r$ and exact Laplace sign $e_{j_r}^\top w^{(r)} = (-1)^{k+r+1}\det(M_0) \neq 0$, yielding a basis of the orthogonal complement of $\mathrm{aff}(P'_i) - v_0$.
  - *Case 2 ($y \in \mathrm{aff}(P'_i) \setminus P'_i$, $1 \le k \le d$):* Picking a violated facet $F$ (dim $k - 1$), an affine basis $v_0, \dots, v_{k-1} \in S_i^{\mathrm{vert}} \cap F$, and $v_k \in S_i^{\mathrm{vert}} \setminus F$, extending to invertible $M_0$, deleting row $k$, and forming $w_\ell = (-1)^{\ell-1}\det(A^{(\ell)})$ gives exact Laplace sign $(v_k - v_0)^\top w = (-1)^{k+1}\det(M_0) \neq 0$, so $w^\top z - \beta = \lambda g(z)$ ($\lambda > 0$) on $\mathrm{aff}(P'_i)$ separates $y$ from $P'_i$.
  - *Hadamard bound & bit-length (`PROOF.md:91–94`):* Every row of the $(d-1) \times (d-1)$ minors has Euclidean norm $\le \max(\sqrt{d-1}\, Q, 1) \le d Q$ (valid for all $d \ge 2, Q \ge 1$), yielding $|w_\ell| \le (d Q)^{d-1} \le d^d Q^d = B_{w,i}$ and $|\beta| = |w^\top v_0| \le d^{d+1} Q^{d+1} = B_{\beta,i}$, with bit-length $O(d_i \log(d_i Q_i)) = \mathrm{poly}(|\text{input}|)$.

### 2.4 Lemma 3 & Membership Proof (`PROOF.md:98–138`)

**Verdict: Airtight.**

- Unnormalized belief invariant $q_{o^{1..t}}(s) = M_i^{2t}\Pr_{\pi_i}(S_i^t = s, O_i^{1..t} = o^{1..t})$ and mass conservation $\sum_{o^{1..t}, s} q_{o^{1..t}}(s) = M_i^{2t}$ are exact for all $T \ge 1$ and arbitrary signed integer weight vectors $w$. Recursion depth is $T$ (polynomial in unary), and every intermediate integer is bounded in magnitude by $T Q_i \max |w|$, giving deterministic $\mathsf{PSPACE}$.
- Membership (`PROOF.md:122–138`): $n = 1$ runs $\mathrm{Solve}_1$ directly; $n \ge 2$ guesses $(y_1, \dots, y_{n-1})$ of polynomial bit-length, tests $y_i \in P'_i$ via Lemma 2 + Lemma 3 in $\mathrm{co}\mathsf{NP}^{\mathsf{PSPACE}} = \mathsf{PSPACE}$ (Savitch's theorem + closure under complement), computes $w^{(n)}$ in polynomial time, and checks $\mathrm{OPT}_n(w^{(n)}) \ge M_R Q_{-n} Q_n K$ (valid for all signed $R, K$ since $M_R Q_{-n} Q_n > 0$). Overall complexity is $\mathsf{NP}^{\mathsf{PSPACE}} = \mathsf{NPSPACE} = \mathsf{PSPACE}$.

### 2.5 Part 2 — Self-Contained `TQBF` Reduction (`PROOF.md:144–170`)

**Verdict: Airtight.**

- Padding to alternating $\forall x_1 \exists y_1 \dots \forall x_k \exists y_k \bigwedge_{j=1}^m C_j$ and duplicating $C_1$ when $m = 1$ ($m \ge 2$) produces $|S_1| = 1 + 4mk + 2mk + 1 = 6mk + 2$, $|A_1| = 2$, $|\Omega_1| = 3$, $T = 2k + 1 \le |S_1|$, and explicit joint table size $O(m^2 k^2)$ (polynomial for any fixed $n \ge 2$ or unary $n$).
- At step $t = 2i - 1$ ($1 \le i \le k$), agent 1's observation history is $(x_1, \bot, \dots, x_i)$, completely independent of the clause index $j$ and past actions; at step $t = 2k = T - 1$, transitioning $(Y, j, k, \mathrm{sat}) \to \mathrm{done}$ awards $\mathrm{sat} = \mathbf{1}[(x, f(x)) \models C_j]$ with uniform probability $\frac{1}{m 2^k}$ over $(j, x)$, giving $V(\pi_1) \le 1$ with equality iff $\Psi$ is true.
- Strictly excludes joint full observability (Dec-MDPs): since $m \ge 2$, at $t = 1$ both $(X, 1, 1, b, \mathrm{sat}_1)$ and $(X, 2, 1, b, \mathrm{sat}_2)$ are reached with probability $\frac{1}{2m} > 0$ emitting identical joint observation $(b, \bot, \dots, \bot)$.

---

## 3. Computational Verification & Independent Clean-Room Reproduction

### 3.1 Target Verifier (`verify.py`)

Executed `.venv/bin/python -B -W error -u targets/goldman-zilberstein-jair1427-it-io-decpomdp/verify.py` (exit `0`). Verbatim stdout matches `TARGET.md:47` identically:

```text
AST_SELF_AUDIT=PASS nodes=6952 | FAC_T2_PAIRS=64 SOLVE_T3_POLS=128 | HYP_DIM=8 Q=16 OK=True | TQBF_NS=(14,20,50,26) OK=True | HIST_OPT=32/32 MEMLESS=1/2 | ALL_CHECKS_PASSED
```

### 3.2 Independent AST Audit of `verify.py`

Independently parsed `verify.py` (`762` lines) with Python's `ast`:

- **Total AST nodes:** `6,952` (exact match to `AST_SELF_AUDIT=PASS nodes=6952`).
- **Imports:** `['ast', 'pathlib']` (`0` `ImportFrom`).
- **Operators:** `BinOp`/`UnaryOp` = `[('Add', 34), ('Mult', 63), ('Not', 1), ('Sub', 19), ('USub', 5)]`; `AugAssign` = `[('Add', 20), ('Sub', 1)]`.
- **Forbidden constructs:** `0` floats, `0` complex constants, `0` `/`, `//`, `%`, `**`, `pow`, `divmod`, shifts, or bitwise operations.

### 3.3 Independent Zero-Shared-Code Clean-Room Verification

Wrote and ran an independent exact-rational verifier in `/tmp/audit2_goldman/cleanroom.py` (deleted after running) sharing zero code with `verify.py`:

1. **3-agent ($n = 3$) extensions (`Remark 1`):** Tested all `512` deterministic policy triples plus `5` randomized behavioral policy triples on a non-JFO 3-agent IT, IO Dec-POMDP ($T = 2$) with **correlated initial distribution $b^0$**, **factored additive rewards** ($R_{\{0\}} + R_{\{0,1\}} + R_{\{1,2\}}$), and **time-varying rewards $R_t$**, confirming exact equality between direct joint trajectory simulation and the collapsed multilinear formula $\Phi$, behavioral $\le \max_{\text{det}}$, and exact agreement of correlated-$b^0$ Bellman recursion (`q : S_i x S_i`) with brute-force best response.
2. **Literal Lemma 2 determinant/cofactor construction & `FPSPACE` prefix recovery:** Implemented exact cofactor construction of $w^{(r)}$ (Case 1, including degenerate $k = 0$ singleton polytope and low-dimensional $k = 3 < d = 8$) and facet-separating $w$ (Case 2, $k = 3$), verifying orthogonality, exact Laplace signs $(-1)^{k+r+1}\det(M_0)$ and $(-1)^{k+1}\det(M_0)$, Hadamard bounds $\le (d Q)^{d-1} \le B_{w,i}$ and $|\beta| \le B_{\beta,i}$, and exact Bellman separation. Simulated lex-max sequential prefix recovery on a 2-agent instance with `25` tied optimal integer pairs (including non-vertex integer points in $P'_i$), confirming recovery of an exact deterministic vertex optimum.
3. **Extended `TQBF` reduction suite (`8` formulas):** Verified exact equivalence (`opt == full_scale` iff QBF true), $|S_1| = 6mk + 2$, $T = 2k + 1 \le |S_1|$, stochasticity, and non-JFO across $m = 1$ (duplicated), empty clause, tautology clause, $k = 1, 2, 3$ true/false formulas (including XOR Skolem functions and causality-violating false QBFs), plus degenerate $T = 1, M = 1$ Bellman check.

Verbatim clean-room stdout:
```text
CLEANROOM_GOLDMAN_OK n3_tuples=512 aff_dim=3 fpspace_ties=25 tqbf_cases=8
```

---

## 4. Packaging, Schema & Hygiene Check

- **`parse_target_md` (`tools/gen_index.py`):** Passed cleanly (`slug='goldman-zilberstein-jair1427-it-io-decpomdp'`, `status='candidate'`, `owner='scout-3'`, `updated='2026-12-26T20:54:31Z'`, `identifiers=['doi:10.1613/jair.1427', 'jair:10388/24876']`, `contested=False`).
- **Markdown / MathJax & leak hygiene:**
  - `TARGET.md` (`55` lines): raw `dd=0, sd=120`, stripped `dd=0, sd=120`, `0` odd lines, `## Scope and Non-Claims` present (`TARGET.md:50–55`), `0` body leaks.
  - `PROOF.md` (`179` lines): raw `dd=36, sd=1060`, stripped `dd=36, sd=1060`, `0` odd lines, `## Scope and Non-Claims` present (`PROOF.md:174–179`), `0` body leaks.
- **Sibling / duplicate / contamination check:** `0` sibling targets (fuzzy matches in `targets/` are unrelated Mikael Goldmann $\mathsf{TC}^0$/NOF papers), `0` `CONTESTED.md`, `0` `__pycache__` or `.pyc` files, `/tmp/audit2_goldman` deleted, `TARGET.md`/`PROOF.md`/`verify.py` untouched.

---

## 5. Minor Non-Blocking Editorial / Citation Nits

1. **`TARGET.md:19`:** States `(also marked open in Figure 3, p. 162 / PDF p. 20)`; in Figure 3 (PDF p. 20), the `Dec-POMDP -> IO and IT` node is labeled **`NEXP`** (upper bound only, without `-C`, citing `[Section 3]`), while its two children (`Goal-oriented` and `With Information Sharing`) are labeled **`open`**.
2. **`TARGET.md:24`:** Labels the section `**§3 Complexity Analysis** (p. 159 / PDF p. 17)`; the VoR section heading on p. 156 (PDF p. 14) is `3. A Taxonomy of Decentralized POMDPs: Complexity Results` (the quoted text on p. 159 is verbatim).
3. **`TARGET.md:33` & `verify.py:18, 527`:** Internal cross-reference numbering drift — `TARGET.md:33` refers to `(Lemmas 1–4)` and `verify.py:18, 527` refers to `(Lemma 5)`, whereas `PROOF.md` numbers only `Lemma 1`, `Lemma 2`, and `Lemma 3` (followed by unnumbered `Proof of Membership` and `Part 2: PSPACE-Hardness`).
4. **`TARGET.md:1–15` (and minor notation in `PROOF.md`):** YAML frontmatter omits `title:` (so `parse_target_md` returns `title=''`; harmless for `INDEX.md`, which does not render `title`). In `PROOF.md:88`, `aff(P'_i)^\perp` is standard shorthand for the orthogonal complement of the direction subspace `aff(P'_i) - v_0`; in `PROOF.md:113, 116`, `\log_2 Q_i` means `O(\log_2(Q_i + 1))` when `Q_i = 1`.

---

## 6. Final Verdict

**`PASS`** — The $\mathsf{PSPACE}$-completeness proof for finite-horizon $\mathrm{IT,IO\text{-}Dec\text{-}POMDP}$ (unary $T$, explicit rational tables) is complete, mathematically airtight, faithful to the canonical *JAIR* 2004 VoR, independently verified by both pure-integer and zero-shared-code exact-rational checks (including Remark 1 extensions and literal cofactor/Hadamard separation), and cleanly packaged.
