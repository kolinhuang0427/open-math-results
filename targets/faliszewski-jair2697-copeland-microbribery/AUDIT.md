# Independent Blind Audit (R1): `faliszewski-jair2697-copeland-microbribery`

- **Auditor:** `audit-2` (Pro `auto`, independent blind R1 audit; `targets/faliszewski-jair2697-copeland-microbribery/notes/` was **not** read)
- **Timestamp (UTC):** `2026-12-28T07:32:10Z`
- **Verdict:** **PASS** (0 blocking defects; 2 minor non-blocking docstring/bound nits documented below)
- **Verification Label:** `written proof, internally audited`
- **Audited Artifact Hashes (SHA-256):**
  - `TARGET.md`: `95eb9d2dd5ad187853e41565754c4fb49d52f5fc7c407ff03173462cbd43ec28`
  - `PROOF.md`: `98b2ba61b258dba98a07940d2efb06808c74bb036013e0a76b948c7ef0b88b91`
  - `verify.py`: `6c17ea282c9f2019d8884975b7695cea12e481b722cecbc940d186dff146d2da`
- **Primary Source VoR PDF Audited Directly:**
  - `https://www.jair.org/index.php/jair/article/download/10610/25378` (`67` pp., `532,780` B, SHA-256 `d210967206b0b1e514d7bfae4a0c4c5782a56c8f751107b01f76daaaa5e25391`, exact match to `TARGET.md`).

---

## 1. Primary-Source Statement & Definition Fidelity

Directly read PDF pp. 8–11 (pp. 282–285) and pp. 22–34 (pp. 296–308) of Piotr Faliszewski, Edith Hemaspaandra, Lane A. Hemaspaandra, and Jörg Rothe, *Llull and Copeland Voting Computationally Resist Bribery and Constructive Control*, *Journal of Artificial Intelligence Research* **35** (2009), 275–341 (`doi:10.1613/jair.2697`).

- **Open problem verbatim (Section 3.2, pp. 306–307 / PDF pp. 32–33):** Both quotes in `TARGET.md` match the VoR PDF character-for-character (question on constructive microbribery in $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$ for rational $0 < \alpha < 1$, plus the $\mathrm{SC}(0, \alpha, 1)$ tie-protection obstruction on pp. 306–307).
- **Exact model (§2.1 pp. 283–284 & §3.2 pp. 296–297, 301–306):**
  - Voters specified individually via complete strict antisymmetric preference tables over $C$ (irrational preferences allowed).
  - Unit cost per preference-table cell flip; multiple flips within one voter's table charged separately.
  - $\mathrm{vs}_E(c, d)$ and $\mathrm{score}^\alpha_E(c)$ match Definitions 2.1–2.2 verbatim.
  - Nonunique-winner model matches Lemmas 3.11, 3.14, 3.16; unique-winner model matches §2.2 & Theorem 3.10.
  - Odd-voter polynomial-time algorithm confirmed at Lemma 3.11 (p. 301; referred to as `Theorem 3.11` on p. 305).
- **Scope & prior-art boundary:** Fixed rational $\alpha = s/t$, non-claim on unique-winner for $1/2 < \alpha < 1$, and Vaish et al. (*AAMAS 2016* / 2018) manipulation / priced-restricted microbribery boundary are explicitly disclosed.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md` §§1–6)

### §1–§3. `NP` Membership, $(\le 2, \le 2)\text{-}\mathsf{SAT}$, Circulant Graphs, Voter Realization
- **§1 (`NP` membership):** Witness size $\le \min(k, |V|\binom{|C|}{2})$, exact integer verification via $t \cdot \mathrm{score}^\alpha_{E'}$. Airtight.
- **Lemma 2.1 (`(<=2, <=2)-SAT`):** Cycle-splitting replacement of each $d_i \ge 2$ occurrence into $y_{i,1}, \dots, y_{i,d_i}$ with $(\neg y_{i,r} \lor y_{i,r+1})$ guarantees distinct variables per clause (even if the input 3-SAT clause repeats a variable), $\le 2$ positive and $\le 2$ negative occurrences per variable, exact satisfiability equivalence, and $n = 3M, m \le 4M$. Airtight.
- **Lemma 3.1 (`G(M, D)`):** Verified offset distinctness in $\{1, \dots, M-1\}$ for both even and odd $D$ when $M \ge D + 1$ and $MD$ is even; symmetry of offsets guarantees simple $D$-regular graph in $O(MD)$ time. Airtight.
- **Lemma 3.2 (Even margins via $2K$ irrational voters):** Assigning $K + h$ voters $u > v$ and $K - h$ voters $v > u$ realizes $\mathrm{vs}_E(u, v) = 2h$ with even $|V| = 2K$; microbribe cost analysis for $h = 0$, $h \ge 1$, and locked $h = k + 1$ is exact. Airtight.

### §4. Theorem 1 (Nonunique-Winner, All Rational $0 < \alpha < 1$)
- **Parameters & tie graph (§4.1–§4.2):** Confirmed $d = 2m + 10 \ge 12$, $d < k = m + n(d + 1)$, $2d > m + d + 1$; for $\alpha > 1/2$, $s/t > 1/2$ and $s \le t - 1$ force $t \ge 3$ ($t - 2 \ge 1$). Since $m \ge 1$, $M_0 \ge t - 1$, so smallest $r \ge 0$ with $M = M_0 + r \ge t$ and $M(t - 1)$ even satisfies $r \le 2 \le t$; Lemma 3.1 applies to $G(M, t - 1)$. Verified all 7 rows of the target-score table identically, and confirmed disjointness of $E_{\mathrm{tie}}$ and $E_{\mathrm{gad}}$ (with no duplicate pairs inside $E_{\mathrm{gad}}$).
- **Padding $F$ (§4.3):** $T = 2|S|^2 + 2s|S| + 20$ is even, $|F| = T + 2$ is even; $\mathrm{target\_int}(v) \in [T - s, T + 1]$ yields $a_v \ge 23 > 0$, $a_v \le T + 1 < |F|$, $b_v \le |S| + s + 1$, and $\sum_{v \in S} b_v \le |S|(|S| + s + 1) \le 2|S|^2 + s|S| < |F|$. Disjoint blocks $L_v \subseteq F$ + circulant near-regular tournament on $F$ give exact scores $\mathrm{target}(v)$ for every $v \in S$ and $\mathrm{score}^\alpha_E(f) \le T/2 + 2 < T$ for every $f \in F$. Polynomial in $n + m + t$.
- **Forward direction (§4.4):** Flipping $a_i > x_i^+$ (if $\tau(x_i) = \mathrm{True}$) or $a_i > x_i^-$ (if $\tau(x_i) = \mathrm{False}$) at cost $d + 1$ each and tying one satisfied clause edge per $C_j$ at cost $1$ each totals $n(d + 1) + m = k$. Checked every candidate's final score in both $0 < \alpha \le 1/2$ and $1/2 < \alpha < 1$ branches: every score is $\le T = \mathrm{score}^\alpha_{E'}(p)$ (using the $(\le 2, \le 2)$ occurrence bound $c \le 2$). Airtight.
- **Reverse direction (§4.5):**
  - Locked pairs (margin $2(k + 1)$) cannot change, so $\mathrm{score}^\alpha_{E'}(p) = T$ and $\mathrm{score}^\alpha_{E'}(v) \le T$ for all $v \in C$.
  - $A_1, \dots, A_n, B_1, \dots, B_m, R$ partition all non-locked pairs pairwise disjointly.
  - Exhaustively verified all 9 outcomes on $A_i$: dropping $a_i$ by $\ge 1$ requires $\mathrm{cost}(A_i) \ge d + 1$, and $\ge 2d$ unless exactly one edge is flipped and the other kept (tying one edge drops $a_i$ by $1 - \alpha < 1$ since $\alpha > 0$).
  - Since $\mathrm{score}^\alpha_E(C_j) = T + 1 - \alpha > T$ ($\alpha < 1$), $\mathrm{cost}(B_j) \ge 1$.
  - Budget squeeze against $k = n(d + 1) + m$ forces $\mathrm{cost}(R) = 0$, $\mathrm{cost}(A_i) = d + 1$ (one flip per $A_i$, since $d + 1 < 2d$), and $\mathrm{cost}(B_j) = 1$.
  - Breaking $\{C_j, w\} \in B_j$ to $C_j > w$ leaves $C_j$ at $T + 2(1 - \alpha) > T$; breaking to $w > C_j$ leaves $w$ at $T + (1 - \alpha) > T$ (since $w$ has only one external tie and all internal $W$-ties lie in $R$ with $\mathrm{cost}(R) = 0$). Hence each $B_j$ ties a clause edge $\{C_j, u\} \in E_{\mathrm{gad}}$.
  - No non-locked edge can decrease $u \in \{x_i^+, x_i^-\}$'s score (ties to $W$ are in $R$; all gadget edges are initial losses for $u$). An unsatisfied literal gives $\mathrm{score}^\alpha_{E'}(u) \ge T + \alpha > T$ ($\alpha \le 1/2$) or $\ge T + 1 - \alpha > T$ ($\alpha > 1/2$), contradicting $\le T$. Airtight.

### §5. Corollary 2 (Unique-Winner, All Rational $0 < \alpha \le 1/2$)
- **Congruence & target scores:** Unique $q \in \{1, \dots, t - 1\}$ with $qs \equiv -1 \pmod t$ gives $c_q = (qs + 1)/t \in [1, s]$, $q\alpha = c_q - 1/t$, $D = q + t - 1 \ge t \ge 2$. Verified Lemma 3.1 preconditions on each $W'_i$ ($r_i \in \{t, t + 1\}$) and $W_C$ ($r_C \in \{0, 1\}$), exact tie degrees $q + t$ on all $w \in W'_i \cup W_C$, all 6 rows of the target-score table, and padding feasibility ($T = 2|S|^2 + 4s|S| + 20$, $\mathrm{target\_int}(v) \in [T - 2s, T]$, $\sum b_v \le 2|S|^2 + 2s|S| < |F|$).
- **Forward direction:** Same $k$ microbribes yield $\mathrm{score}^\alpha_{E'}(p) = T$ and $\mathrm{score}^\alpha_{E'}(v) \le T - 1/t < T$ for all $v \neq p$ (using $2\alpha \le 1$ and $s \le t - 1$).
- **Reverse direction & $W'_i$ Claim:**
  - Unique victory $\iff \mathrm{score}^\alpha_{E'}(v) \le T - 1/t$ for all $v \neq p$ (since $t \cdot \mathrm{score}^\alpha_{E'}(v) \in \mathbb{Z}$).
  - Checked all non-locked edges touching the isolated component $W'_i$: only $\{a_i, w'\}$, $\{u^*_{i,h}, w'\}$, and internal $W'_i$-ties. Breaking $\{u^*_{i,h}, w'\}$ to $u^*_{i,h} > w'$ raises $u^*_{i,h}$ to $T$, forcing $\rho'_{u^*,i} = 0$. Summing $\Delta(w') \le 0$ over $w' \in W'_i$ gives $(\rho_i + \rho_{u^*,i})(1 - \alpha) - \rho_{0,i}\alpha + e_i(1 - 2\alpha) \le 0$. Since $0 < \alpha \le 1/2 \implies 1 - 2\alpha \ge 0$ and $1 - \alpha \ge \alpha > 0$, this forces $\rho_{0,i} \ge \rho_i$, whence the net $a_i$–$W'_i$ contribution $\rho_{0,i}(1 - \alpha) - \rho_i\alpha = (\rho_{0,i} - \rho_i)(1 - \alpha) + \rho_i(1 - 2\alpha) \ge 0$.
  - Hence $A_i$ must drop $a_i$ by $\ge 1$ (tying one edge leaves $\ge T + (s - 1)/t \ge T$, invalid). Each $C_j$ starts at $T + (t - s - 1)/t \ge T$ (since $s \le t - 1$; exact $T$ at $\alpha = 1/2$ still violates unique victory), forcing $\mathrm{cost}(B_j) \ge 1$.
  - Budget squeeze forces $\mathrm{cost}(R) = 0$, $\mathrm{cost}(A_i) = d + 1$, $\mathrm{cost}(B_j) = 1$; breaking $\{C_j, w\}$ to $C_j > w$ gives $\ge T + 1 - 1/t > T$ and to $w > C_j$ gives $w = T + (t - s - 1)/t \ge T$; an unsatisfied clause tie gives $u \ge T + (s - 1)/t \ge T$. All contradictions! Airtight.

---

## 3. Exact Computational Verification (`verify.py`)

### Execution & Verbatim Output
- **Command (`2026-12-28T07:32:10Z`):**
  ```text
  .venv/bin/python -B -W error -u targets/faliszewski-jair2697-copeland-microbribery/verify.py
  ```
- **Exit code:** `0` (`25s`)
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=10968 | SAT22_OK=4 | THM1_ALPHAS=8 | COR2_ALPHAS=4 | VOTER_TABLES_OK=6 | EXHAUSTIVE_CASES=9 states=10441132 | ATTACK_2_3_OK=True | ALL_CHECKS_PASSED
  ```

### Independent AST & Code Logic Audit
- **Independent AST audit:** Confirmed `nodes=10968`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `floats=[]`, zero division/modulo/pow/shifts/bitwise ops, zero dynamic execution (`eval`/`exec`/`compile`/`__import__`), single `open()` solely inside `ast_self_audit` (L22).
- **Logic audit:** Verified `reduce_3sat_to_22sat`, `circulant_edges`, `build_theorem1` (8 rational $\alpha$'s across both $\le 1/2$ and $> 1/2$), `build_corollary2` (4 rational $\alpha$'s $\le 1/2$), `materialize_voters` & `apply_forward_flips_on_tables` (6 materialized voter-table checks with independent $\mathrm{vs}_E$ recomputation), `exhaustive_core_search` (zero-heuristic budget-only DFS across all `10,441,132` states on 9 SAT/UNSAT instances), and `verify_three_cycle_attack_alpha_2_3`.

---

## 4. Non-Blocking Minor Nits

1. **N1 (Docstring list — `verify.py` L12–13):** Header comment mentions exhaustive search for `alpha in {1/2, 1/3, 2/3, 3/4}` (nonunique-winner) and `{1/2, 1/3}` (unique-winner), whereas `ex_cases` (L1089–1099) runs exhaustive search on `{1/2, 1/3, 2/3}` (`thm1`) and `{1/2}` (`cor2`) (`3/4` for `thm1` and `1/3` for `cor2` are verified via full invariants + materialized voter tables on L1009–1081).
2. **N2 (Loose big-$O$ power — `PROOF.md` L150):** Writes $|F| = O(t^3(n+m)^2)$, which is a true upper bound (since $|S| = O(t(n+m))$ and $s < t$, the tighter bound is $O(t^2(n+m)^2)$).

---

## 5. Final Verdict

**PASS (`written proof, internally audited`).** Theorem 1 settles the constructive microbribery open problem for $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$ (Faliszewski et al., *JAIR* **35**, 2009, Section 3.2, p. 306) for all fixed rational $0 < \alpha < 1$ in the nonunique-winner model, and Corollary 2 settles the unique-winner model for all fixed rational $0 < \alpha \le 1/2$ (with the $1/2 < \alpha < 1$ unique-winner non-claim and Vaish et al. manipulation boundary transparently disclosed). Ready for fresh Gate 3 novelty audit (`@watch-3`, disjoint from G2 `watch-2`).
