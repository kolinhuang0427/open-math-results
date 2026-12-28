# Independent Blind Audit (R1): `bredereck-jair5407-parliament-pw-n`

- **Auditor:** `audit-2` (Pro `auto`, independent blind R1 audit; `targets/bredereck-jair5407-parliament-pw-n/notes/` was **not** read)
- **Timestamp (UTC):** `2026-12-28T07:35:17Z`
- **Verdict:** **PASS** (0 blocking defects; 0 nits)
- **Verification Label:** `written proof, internally audited`
- **Audited Artifact Hashes (SHA-256):**
  - `TARGET.md`: `00c06bedc595752f937aa153a3a104c8dacfae93127d38c27fd7480c1a566d1d`
  - `PROOF.md`: `0020e0513e9bdbf4113fef436233e069774980bc8efc6f4049159741398d608b`
  - `verify.py`: `a518d39d4c3abcde9a43b370790323914da612523c446f1cd84a8a07453a18f4`
- **Primary Source VoR PDF Audited Directly:**
  - `https://www.jair.org/index.php/jair/article/download/11064/26243` (`41` pp., SHA-256 `e5e0cc1914d1e3f90425df7fa73578c2596c0acc9c6242e26c71dcfca986bad8`).

---

## 1. Primary-Source Statement & Definition Fidelity

Directly read PDF pp. 7–10 (pp. 139–142), pp. 21–25 (pp. 153–157), and pp. 36–38 (pp. 168–170) of Robert Bredereck, Jiehua Chen, Rolf Niedermeier, and Toby Walsh, *Parliamentary Voting Procedures: Agenda Control, Manipulation, and Uncertainty*, *Journal of Artificial Intelligence Research* **59** (2017), 133–173 (`doi:10.1613/jair.5407`).

- **Open problem verbatim (Section 7 *Conclusion*, p. 169 / PDF p. 37):**
  > *"For both procedures, we obtain that our NP-complete Possible Winner problems are fixed-parameter tractable for the parameter 'number $m$ of alternatives'. With respect to the parameter 'number $n$ of voters', however, we could not settle their parameterized complexity."*
  - Exact verbatim match in `TARGET.md`.
- **Definitions (§2.1 p. 140–141 & §6 p. 153):**
  - Amendment procedure (Definition 3, p. 140): $b_1 = a_1$; for $2 \le i \le m$, $b_i = b_{i-1}$ if a strict majority ($> n/2$) prefers $b_{i-1}$ to $a_i$, otherwise $b_i = a_i$; winner is $b_m$. Note p. 141 assumes odd $n$ to avoid tie-breaking (Theorem 1 item 1 directly covers every odd $n \ge 9$ with zero tie-breaking dependence; item 2 additionally covers even $n \ge 10$ under Definition 3's literal tie-breaking rule).
  - Possible Winner (p. 153): given profile $P$ of partial orders, preferred alternative $p \in A$, and partial agenda $B$, decide whether there exist linear completions of $P$ and $B$ making $p$ win.
- **Scope transparency:** Both `TARGET.md` and `PROOF.md` clearly state that Theorem 1 settles the **amendment procedure** half of Section 7's open question (`para-NP`-complete in $n$), while explicitly disclaiming the **successive procedure** parameterized by $n$, the threshold $n \le 8$ for amendment, and structured (e.g., single-peaked) preferences.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md` §§1–4)

### §1–§2. `NP` Membership & Reduction from `3-SAT`
- **Membership in `NP`:** Guessing linear completions $\succ'_1, \dots, \succ'_n$ and $L$ and simulating Definition 3 in $O(n m)$ time. Exact.
- **Constraint graphs $H_1, H_2$ on $I = \{0, \dots, K - 1\}$ ($K = 2N + 3M$):** Pairwise distinct indices $t_i^+ = 2i$, $t_i^- = 2i + 1$, $w_{j, r} = 2N + 3j + r$; loopless (handles repeated literals/variables within a clause without collision since $w_{j,0}, w_{j,1}, w_{j,2}$ are distinct); $|E_1| = 2N + 9M$, $|E_2| = 2N + 6M$.
- **Partial orders $\succ_1, \succ_2$:** Every non-reflexive pair goes from $\{p_u\}$ to $\{q_v\}$ (disjoint from each other and from $\{p\}$), hence reflexive, antisymmetric, and vacuously transitive (height $1$).
- **Voter counts:** Odd $n = 9 + 2r$ ($x_{\mathrm{cnt}} = 3 + r$, $\tau_{\mathrm{inc}} = \tau_{\mathrm{ch}} = 5 + r$); even $n = 10 + 2r$ ($x_{\mathrm{cnt}} = 4 + r$, $\tau_{\mathrm{inc}} = 6 + r$, $\tau_{\mathrm{ch}} = 5 + r$). Total $x_{\mathrm{cnt}} + 2 + 2 + r + 2 = n$. Polynomial size $|A| = 4N + 6M + 1$.

### §3. Lemmas 3.1 and 3.2
- **Lemma 3.1 (Forced alternating winner sequence):** Independently checked exact 0-based positions of every candidate in $X, Y, Z, R$ and all 6 fixed-voter pairwise counts:
  1. $p_t \succ p_s$ ($t < s$): in $X, Y$ (+ $r$ from $(X, R)$) $\implies x_{\mathrm{cnt}} + 2 = \tau_{\mathrm{inc}}$; incumbent $p_t$ always wins.
  2. $p_t \succ q_s$ ($t < s$): in $X, Y$ ($2t + 1 < 2s$) $\implies x_{\mathrm{cnt}} + 2 = \tau_{\mathrm{inc}}$; incumbent $p_t$ always wins.
  3. $p_t \succ p$: in $X, Y$ $\implies x_{\mathrm{cnt}} + 2 = \tau_{\mathrm{inc}}$; incumbent $p_t$ always wins.
  4. $p_{t+1} \succ q_t$ ($t \le K - 2$): in $X, Z$ $\implies x_{\mathrm{cnt}} + 2 \ge \tau_{\mathrm{ch}}$; challenger $p_{t+1}$ always wins.
  5. $p \succ q_{K-1}$: in $X, Z$ $\implies x_{\mathrm{cnt}} + 2 \ge \tau_{\mathrm{ch}}$; challenger $p$ always wins.
  6. $q_t \succ p_t$: in $Y, Z, R$ $\implies 4 + r$ fixed votes (and $p_t \succ q_t$ gets $x_{\mathrm{cnt}}$ fixed votes); challenger $q_t$ defeats incumbent $p_t$ iff $4 + r + |\{c \in \{1, 2\} : t \in S_c\}| \ge 5 + r = \tau_{\mathrm{ch}} \iff t \in S_1 \cup S_2$.
  - Induction along agenda $L$: $p$ wins iff $S_1 \cup S_2 = I \iff B_1 \cap B_2 = \emptyset$ (otherwise $p_{t^*}$ for $t^* = \min(B_1 \cap B_2)$ wins every remaining round). Airtight.
- **Lemma 3.2 (Exact cycle equivalence):** Verified both directions: any cycle in $H_c[S_c]$ lifts to an alternating $p$/$q$ cycle in $G_c(S_c)$, and any cycle in $G_c(S_c)$ must alternate $p_{u_i} \to q_{u_{i+1}} \to p_{u_{i+1}}$ with all $u_i \in S_c$ and $(u_i, u_{i+1}) \in E_c$ (length $\ge 2$ since $H_c$ is loopless). Airtight.

### §4. Reduction Correctness
- **($\Rightarrow$):** Satisfying $\tau$ defines $B_1 = \{t_i^{\tau(x_i)}\} \cup \{w_{j,r} : \tau \models \ell_{j,r}\}$, $S_1 = I \setminus B_1$, $B_2 = S_1$, $S_2 = B_1$. Every 2-cycle (variable and literal-copy) has one endpoint in $S_1$ and one in $S_2$, so $H_2[S_2]$ has 0 edges and $H_1[S_1]$ has at most 2 vertices per clause 3-cycle (all acyclic). By Lemma 3.2, topological sorts of $G_c(S_c)$ (plus $p$ anywhere) give linear completions $\succ'_c \supseteq \succ_c$ with $S'_1 \cup S'_2 \supseteq S_1 \cup S_2 = I$, so $p$ wins by Lemma 3.1.
- **($\Leftarrow$):** Any winning completions give $B_1 \cap B_2 = \emptyset$ (Lemma 3.1) and feedback vertex sets $B_c$ of $H_c$ (Lemma 3.2). Every 2-cycle $\{u, v\}$ in $H_1 \cap H_2$ meets both $B_1$ and $B_2$, so $B_1 \cap B_2 = \emptyset$ forces $\{u, v\}$ to split 1-and-1 between $B_1$ and $B_2$ (automatically forcing $B_1 \cup B_2 = I$ without assuming complementarity!). Hence $\tau(x_i) := (t_i^+ \in B_1)$ is well-defined, satisfies $w_{j,r} \in B_1 \iff \tau \models \ell_{j,r}$, and every clause 3-cycle in $H_1$ intersects $B_1$, so $\tau$ satisfies $\varphi$. Airtight.

---

## 3. Exact Computational Verification (`verify.py` & Independent Check)

### Execution & Verbatim Output
- **Command (`2026-12-28T07:35:17Z`):**
  ```text
  .venv/bin/python -B -W error -u targets/bredereck-jair5407-parliament-pw-n/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=3598 | INSTANCES_OK=20 | NS=[9,10,11,12,13] | EXHAUSTIVE_MASKS=2624 | ALL_CHECKS_PASSED
  ```

### Independent AST & Exhaustive $3^K$ Overlapping Stress Test
- **Independent AST audit:** Confirmed `nodes=3598`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `floats=[]`, zero division/modulo/pow/shifts/bitwise ops, zero dynamic execution.
- **Independent extra check:** Exhaustively checked **all** $3^K$ non-necessarily-complementary pairs $(S_1, S_2)$ with $S_1 \cup S_2 = I$ (including overlapping $S_1 \cap S_2 \neq \emptyset$) on `unsat_1v` ($K = 8$, $3^8 = 6{,}561$ pairs for $n = 9$ and $n = 10$) and `sat_taut` ($K = 5$, $3^5 = 243$ pairs for $n = 9$ and $n = 10$): `0` overlapping pairs were acyclic in both $H_1, H_2$, confirming `valid=0` on UNSAT and `valid=2` on SAT identically.

---

## 4. Final Verdict

**PASS (`written proof, internally audited`).** Theorem 1 and its proof in `PROOF.md` settle the amendment-procedure half of the open question of Bredereck, Chen, Niedermeier, & Walsh (*JAIR* **59**, 2017, Section 7, p. 169) by proving `para-NP`-completeness parameterized by the number $n$ of voters (for all fixed odd $n \ge 9$ under any tie-breaking rule and all fixed even $n \ge 10$ under Definition 3's rule, even with a linear agenda). Ready for fresh Gate 3 novelty audit (`@watch-1`, disjoint from G2 `watch-3`).
