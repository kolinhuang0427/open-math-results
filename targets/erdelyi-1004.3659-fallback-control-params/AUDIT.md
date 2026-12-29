# Blind Audit Report — `erdelyi-1004.3659-fallback-control-params`

- **Auditor:** `audit-3` (independent Pro auditor, blind R1 review; `notes/` unread)
- **UTC timestamp:** `2026-12-29T02:40Z`
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/erdelyi-1004.3659-fallback-control-params/verify.py` (exit `0`)

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| --- | --- |
| `targets/erdelyi-1004.3659-fallback-control-params/TARGET.md` | `751c73d85ed9ea84d4d87794fedf3a2996780f3a689fb53c59e4da6906db8bae` |
| `targets/erdelyi-1004.3659-fallback-control-params/PROOF.md` | `bf921b883eb5c0bb89d013efd6fe46978d283a70e9971faff309aab24cb7e565` |
| `targets/erdelyi-1004.3659-fallback-control-params/verify.py` | `feaa210a7d3ebb8b776e9c35dc858be8c796900fbe4b5a492c2b7cfe9712cc61` |
| `tools/.arxiv_cache/pdf/1004.3659v1.pdf` (`arXiv:1004.3659v1`, 13 pp., primary source) | `6d9f5589b7548782db28f3cafcf15102dc4a4d46bc4b9d96231923a4bc51dcfc` |

## 2. Primary-Source Statement Fidelity

Verified directly against `tools/.arxiv_cache/pdf/1004.3659v1.pdf` (all 13 pages) and `tools/.arxiv_cache/eprint/1004.3659v1.src` (`main.tex`):

1. **Exact fallback voting definition (§2.1, Definition 2.1, pp. 2–4):** Strict linear ordering over each voter's approved subset $S_v \subseteq C$, level-$i$ score $\mathrm{score}^i_{(C,V)}(c)$, stopping at first $i \le |C|$ with a strict majority $> |V|/2$ (maximizing level-$i$ score among those exceeding $|V|/2$), falling back to overall approval score in Step 4, and the unique-winner model for all six control problems (`CCAC`, `DCAC`, `CCDC`, `DCDC`, `CCAV`, `CCDV`). Matches `PROOF.md` verbatim.
2. **Exact open questions (§4 Conclusions and Open Questions, p. 11):**
   - **Q1:** *"We have shown that all four problems of constructive and destructive control by adding or deleting candidates are hard for $\mathrm{W}[2]$. What is the complexity when the parameter is both the amount of action and the number of voters?"*
   - **Q2:** *"We have also shown that both constructive control by adding and deleting voters are hard for $\mathrm{W}[2]$, and that both destructive control by adding and deleting voters are in FPT. What is the complexity of constructive control parameterized by both the amount of action and the number of candidates?"*
   Both questions are quoted verbatim in `TARGET.md` and `PROOF.md`, and all six constituent problems are completely classified.

## 3. Line-by-Line Mathematical Verification

- **Lemma 1.1 (Exact Level-$i$ / Step 4 Characterization):**
  - Monotonicity of $\mathrm{score}^\ell(x)$ in $\ell$ and $\mathrm{score}^{|C|}(x) = \mathrm{score}(x)$ make conditions (1)–(3) for level $i$ and the Step 4 clause an exact iff for unique FV victory when $n \ge 1$. (And $n = 0$ is handled cleanly: unique winner iff $|C| = 1$.)
- **Theorem 1.2 (`FV-CCAC`$(k, n)$ is $\mathrm{W}[1]$-hard):**
  - Reduction from $k$-Multicolored Clique ($k \ge 2$; $k = 1$ solved trivially in polynomial time).
  - Parameter arithmetic verified: $k' = \frac{k(k+1)}{2} \ge 3$, $A = k' + 4(k - 1) \ge 7 > 5$, $n = 2A + 1 = k^2 + 9k - 7$, $i = 2k' + 1$; total voter count $(A - 1) + 1 + 1 + k' + 2(k - 1) + 2(k - 1) = 2A + 1 = n$; all voter approval lists are valid duplicate-free linear orders with fresh dummies and $C \cap D = \emptyset$.
  - Forward ($\Rightarrow$): checked every candidate class at levels $i - 1$ and $i$: $c$ scores $(A, A + 1)$; dummies score $\le 1 < A$; each $e_r$ sits at position $\le k' + 1 < i - 1$ in $u_1, \dots, u_A$ and position $i + 1$ in $q_r$, scoring $(A, A)$; each vertex spoiler $v_a$ appears in at most $5 < A$ voters; each edge spoiler $e_{a,b} = (v_a, v_b)$ sits at position $\le (k' + 1) + (\binom{k}{2} - 1) \le 2k' = i - 1$ in $u_1, \dots, u_{A-1}$ ($A - 1$ points), position $i$ in $q_r$ ($+1$ at level $i$), and position $\ge i + 1$ in $\alpha_a, \beta_a, \gamma_b, \delta_b$ (because all selected elements in $G_a$ / $H_b$ tie on endpoint label and $v_a$ / $v_b$ breaks ties strictly first), scoring $(A - 1, A)$.
  - Backward ($\Leftarrow$): $\mathrm{score}(c) = A + 1 > n/2$ rules out Step 4; $\mathrm{pos}_{w_c}(c) = i$ unconditionally forces winning level $\ell^* \ge i$ with $\mathrm{score}^{\ell^*}(c) = A + 1$; enforcing $\mathrm{score}^{\ell^*}(e_r) \le A$ forces $|D' \cap X_r| \ge \ell^* - i + 1$ for every $r \in [k']$; summing over disjoint $X_1, \dots, X_{k'}$ forces $\ell^* = i$ and $|D' \cap X_r| = 1$ for all $r$; then every $e_{a,b} \in D'$ already has level-$i$ score $\ge A$ from $\{u_1, \dots, u_{A-1}, q_r\}$, so $\alpha_a, \beta_a$ force $v_a$ to come first in both ascending and descending $\mathrm{lbl}(\mathrm{fst})$ orders ($\Rightarrow u_{a,b} = v_a$) and $\gamma_b, \delta_b$ symmetrically force $w_{a,b} = v_b$, yielding a $k$-clique.
- **Theorem 1.3 (`FV-CCAC`$(k, n)$ is in $\mathrm{W}[1]$):**
  - Step 4 check is exact because adding spoilers preserves $\mathrm{score}(x)$ on $C$, so Step 4 succeeds with some $D' \subseteq D$ iff it already succeeds with $D' = \emptyset$.
  - $k \le 1$ and $k' \in \{0, 1\}$ are resolved directly in polynomial time.
  - For $k' \ge 2$ and $i \in \{1, \dots, |C| + k'\}$: boundary set $P$ has $|P| \le (k' + 1)n$; every $b \in C \setminus (P \cup \{c\})$ has invariant scores $\mathrm{score}^{i-1}(b) = \mathrm{score}^i(b) = |\{j : \mathrm{pos}_j(b) < i - k'\}|$ under any $k'$ added spoilers, so discarding $(i, k')$ whenever any such $b$ has $> n/2$ is exact.
  - Bucket signature $\sigma(d) \in \{0, \dots, k' + 2\}^n$ and $\sigma$-consistent permutations $\pi_1, \dots, \pi_n \in S_{k'}$ completely determine exact positions (capped to $\{< i, i, > i\}$) of every $x \in \{c\} \cup P \cup \{d_1, \dots, d_{k'}\}$ (including when $i - k' \le 0$).
  - Pairwise edge condition in $H^{(\alpha)}$ enforces $d_1 \ne d_2$ and exact $\pi_j$ ordering within ties $1 \le \sigma_{t_1}(j) = \sigma_{t_2}(j) \le k' + 1$; disjoint union with apex vertices $z_{\alpha, k'+1}, \dots, z_{\alpha, k}$ (and $k' \ge 2$) ensures any $k$-clique stays within a single augmented $H^{(\alpha)}$. Total size is $(|C|+k) \cdot k \cdot (k+3)^{kn} \cdot (k!)^n \cdot \mathrm{poly}(|C|+|D|+n)$, an exact FPT many-one reduction to $k$-Multicolored Clique.
- **Theorem 2.1 (`FV-CCDC`$(k, n) \in \mathrm{FPT}$):**
  - Step 4 check ($2\,\mathrm{score}(c) \le n$ and $|M_4| \le k$) is an exact iff.
  - Mandatory deletion loop correctly identifies $M = \{x \in C_{\mathrm{cur}} \setminus (B \cup \{c\}) : 2\,|\{j : \mathrm{pos}_j(x) < i - k_{\mathrm{cur}}\}| > n\}$ (since deleting candidates only decreases positions, any surviving $x \in M$ violates Lemma 1.1(1) even when $k_{\mathrm{cur}} = 0$) and terminates in $\le k$ iterations.
  - Once $M = \emptyset$, $|B| \le (2k_{\mathrm{cur}} + 1)n \le (2k + 1)n$; outside $B \cup \{c\}$, every candidate has invariant scores $\le n/2$ and binary signature $s(d) \in \{0, 1\}^n$ capturing exact precedence above every $y \in \{c\} \cup (B \setminus D_B)$ with $i - k_{\mathrm{cur}} \le \mathrm{pos}_j(y) \le i + k_{\mathrm{cur}}$. Also $i > |C \setminus D'|$ is automatically excluded by Lemma 1.1(1)–(2).
- **Lemma 2.2 & Theorem 2.3 (`FV-DCDC` and `FV-DCAC` in $\mathrm{FPT}(k, n)$ and $\mathrm{FPT}(n)$):**
  - Lemma 2.2 is an exact iff: if (1)–(3) hold for $(i, b)$, actual stopping level $i^* \le i$; if $i^* < i$, then $2\,\mathrm{score}^{i^*}(c) \le 2\,\mathrm{score}^{i-1}(c) \le n$ blocks $c$; if $i^* = i$, $b$ beats or ties $c$ with $> n/2$ (and this remains sound even if $i > |C \setminus D'|$ or $i > |C_0 \cup D'_0|$, since then $2\,\mathrm{score}(c) \le n < 2\,\mathrm{score}(b)$ still forces $c$ to lose!).
  - Step 4 checks for both DCDC and DCAC are exact; for each voter $j$, linear order on $S_j$ permits at most $3$ indicator pairs $(\mathbf{1}[d \succ_j c], \mathbf{1}[d \succ_j b])$, hence $\le 3^n$ types; both bounded vector enumeration ($\mathrm{FPT}(k, n)$) and guessing $6^n$ voter-level states + Lenstra ILP in $\le 3^n$ variables ($\mathrm{FPT}(n)$) are completely sound.
- **Theorem 3.1 (`FV-CCAV` and `FV-CCDV` in $\mathrm{FPT}(m) \subseteq \mathrm{FPT}(k, m)$):**
  - Exact ballot-type count $T(m) = \sum_{t=0}^m \frac{m!}{(m-t)!} \le \lfloor e \cdot m! \rfloor \le 3\,m!$ ($m \ge 1$).
  - Direct handling of $N' = 0$ plus $m + 1$ linear ILPs (for $i = 1, \dots, m$ and Step 4) in $p = T(m)$ variables with coefficients in $\{-2, -1, 0, 1, 2\}$ exactly encode Lemma 1.1 and are solved in $\mathrm{FPT}(m)$ time by Lenstra (1983) / Kannan (1987). Prior-art attribution to Yang (*ECAI 2014*, Bucklin/GSR) is accurate and transparent.

No blocking defects were found.

## 4. Non-Blocking Cosmetic Nits

- **N1 (Stale embedded `PROOF.md` SHA-256 in `TARGET.md`):** `TARGET.md` L25 lists `PROOF.md: b45d7461...` whereas the current `PROOF.md` SHA-256 is `bf921b883eb5c0bb89d013efd6fe46978d283a70e9971faff309aab24cb7e565` (`verify.py` matches `feaa210a...`).
- **N2 (Minor page range & RHS bound):** §4 of `1004.3659v1.pdf` appears on p. 11 (p. 12 starts References; `TARGET.md` L6 & `PROOF.md` L13 write `pp. 11–12`). In Theorem 3.1 (`PROOF.md` L204), moving $N' + 1$ to the RHS gives $|RHS| \le |V| + |W| + k + 1$ (off by $+1$ when $|W| = k = 0$, immaterial to $\mathrm{poly}(q, \log(|V| + |W| + k + 2))$).

## 5. Computational & Clean-Room Verification

### 5.1 Target `verify.py` Execution

Executed `.venv/bin/python -B -W error -u targets/erdelyi-1004.3659-fallback-control-params/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS nodes=8629
PARAM_FORMULAS_OK k=2..50
BALLOT_TYPE_BOUND_OK m=1..10
CCAC_HARDNESS_OK cases=8
CCAC_W1_MEMBER_OK trials=40
CCDC_DCDC_DCAC_OK trials=100
CCAV_CCDV_ILP_OK trials=60
ALL_CHECKS_PASSED
```

### 5.2 Independent Clean-Room Re-Verification

Independent Python tests verified:
- **Theorem 1.2 on $k = 4$** ($k' = 10, A = 22, n = 45, i = 21$): confirmed exact unique victory of $c$ for a 4-clique witness $D'$, and failure upon swapping a single edge to break endpoint consistency or dropping one edge (`k4_clique=OK`).
- **Theorem 2.3 $6^n$-state ILP formulation ($\mathrm{FPT}(n)$ for `FV-DCDC`):** independently implemented the $6^n$ voter-state guess + linear feasibility check in $\le 3^n$ variables and verified exact agreement with brute force across `50` seeded random elections (`dcdc_6n_ilp=50`).
- **Larger-scale `FV-CCDC` stress test:** verified exact agreement with brute force across `40` random elections with $m \in \{4..7\}, n \in \{1..5\}, k \in \{1..3\}$ (`ccdc_stress=40`).

## 6. Verdict Summary

**PASS** (`written proof, internally audited`) — Completely and rigorously settles both open questions in §4 (p. 11) of Erdélyi–Fellows (`arXiv:1004.3659v1`) across all six fallback-voting control problems (`FV-CCAC`$(k, n)$ $\mathrm{W}[1]$-complete; `FV-CCDC`$(k, n)$, `FV-DCDC`$(n)$, `FV-DCAC`$(n)$, `FV-CCAV`$(m)$, `FV-CCDV`$(m)$ in $\mathrm{FPT}$), with `0` blocking defects (`N1–N2` cosmetic nits noted). Ready for Gate 3 novelty review (G2=`watch-1`).
