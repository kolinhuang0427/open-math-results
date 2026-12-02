# Independent Audit Report — `communication-krw-strict-support-tree-r1`

- **Auditor:** `audit-1` (Pro, independent & blind to author commentary)
- **Audited UTC:** `2026-12-02T18:13:00Z`
- **Target:** `targets/communication-krw-strict-support-tree-r1/TARGET.md`
- **Candidate:** `targets/communication-krw-strict-support-tree-r1/COUNTEREXAMPLE.md` (with `verify.py`)
- **Primary Source:** `watch/snapshots/open-conjectures/conjectures/communication-krw-strict-support-tree-r1/CONJECTURE.md` (git commit `ad26abff7e25f17c9f9562355dfa978254f3c630`)
- **Independent Checker Report:** `targets/communication-krw-strict-support-tree-r1/notes/check-1.md` (with `notes/check-1-verify.py`)
- **Blindness Attestation:** Read **only** the six authorized files (`CONJECTURE.md`, `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/check-1.md`, `notes/check-1-verify.py`). Did **not** read any `notes/attack-*` or `notes/scout-*` files.

---

## VERDICT: PASS

**Recommended Label (per `CHARTER.md`):** **`written proof, internally audited`**
*(Specifically: an internally audited written proof establishing an explicit finite monotone depth-$2$, $5$-variable CNF counterexample $\mathbf{G}$ of fan-in $m = 2^{2^{34}-2}$ at the minimal allowed threshold $t = 2^5 \lceil \log_2(|\mathbf{G}|+2) \rceil = 2^{39}$ — and showing that no size-independent lower bound $\varepsilon(k, d) > 0$ holds at $(k, d) = (5, 2)$ — backed by exact zero-float computation in `verify.py` checking all parameter/exponent inequalities, all $15 + 7$ support tables, all $225 + 49$ split pairs, all $1{,}152$ strict join trees under verbatim Definition 3, exact `Fraction` Bernoulli/series/scaled full-tree union bounds, and small-scale live verbatim $\mathscr{D}_t$ simulations. Because the concrete formula at $N = 2^{2^{34}+37}$ is not materialized directly, `"written proof, internally audited"` is the accurate conservative `CHARTER.md` label rather than `"counterexample, verified by exact computation"`. As required by `CHARTER.md`, this internal audit is neither external peer review nor Lean formalization.)*

---

## 1. Statement Fidelity & Definition Check

Verified programmatically (exact character-for-character equality) and by manual line-by-line inspection against `watch/snapshots/open-conjectures/conjectures/communication-krw-strict-support-tree-r1/CONJECTURE.md` (confirmed snapshot `HEAD` = `ad26abff7e25f17c9f9562355dfa978254f3c630`):

- **Verbatim reproduction:** Both `TARGET.md` (lines 26–66) and `COUNTEREXAMPLE.md` (lines 11–49) reproduce `Definitions and Notation` (items 1–4) and the `Statement` conjecture block verbatim without any drift in quantifiers, constants, or definitions (the only structural omission in `COUNTEREXAMPLE.md` is the `## Statement` subheading between Definitions and Conjecture).
- **Duplicate clauses & $\mathsf{AC}^0$ formula validity:** Definition 1 defines a $k$-variable $\mathsf{AC}^0$ formula as a rooted finite tree with internal $\bigwedge/\bigvee$ gates of arbitrary positive fan-in $m \ge 1$ and leaves labeled by constants or literals; Definition 2 indexes children as $\mathbf{G}_1, \dots, \mathbf{G}_m$ with no distinctness restriction (and Known Regimes #1/#3 explicitly consider skewed/duplicate-weighted formulas). Thus repeating $C_1$ ($A$ times) and $C_2$ ($B$ times) yields a completely valid finite $\mathsf{AC}^0$ formula $\mathbf{G}$.
- **Depth & uniform-depth variant:** Root-to-leaf paths have $2$ gates through $I_1, I_2, I_3$ and $1$ gate through $I_4$, so depth is $2 \le d = 2$. Wrapping $\mathbf{G}_m = x_5$ in fan-in-$1$ $\bigvee(x_5)$ (Remark, line 85) leaves $|\mathbf{G}|$, $m$, $t$, and $\mathscr{D}_t(\mathbf{G}_m) \equiv x_5$ (w.p. $1$) unchanged, yielding a strictly alternating uniform-depth-$2$ monotone CNF.
- **Total leaf count $|\mathbf{G}|$ and threshold $t$:** Definition 1 defines $|\mathbf{G}|$ as the total leaf count: $|\mathbf{G}| = 3A + 2B + 2C + D = 3 \cdot 2^{K_m} - 2^{K_B} - 3$. Since $K_m = 2^{34} - 2 > 2^{32} + 1 = K_B + 1$, $2^{K_m + 1} < |\mathbf{G}| + 2 < 2^{K_m + 2}$ holds strictly, giving $\lceil \log_2(|\mathbf{G}| + 2) \rceil = K_m + 2 = 2^{34}$ exactly and minimal allowed $t = 2^5 \cdot 2^{34} = 2^{39}$ (satisfying the conjecture's universal quantifier over all integers $t \ge 2^k \lceil \log_2(|\mathbf{G}| + 2) \rceil$).
- **Full support $\mathsf{Supp}(\mathbf{G}) = [5]$:** $\mathbf{G} \equiv (x_1 \vee x_3) \wedge (x_2 \vee x_4) \wedge x_5$; all five flip witnesses in Section 2.3 (lines 91–95) were verified directly.
- **Exact definitions:** $\mathrm{Bal}_\star$, $\mathscr{D}_t(\mathbf{G})$, $\llbracket T_1, \dots, T_m \rrbracket$, $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T)$, $\mathscr{T}_G$, $\mathit{strict}(T)$, $\mathsf{Supp}(g)$, $\mathbf{g} \upharpoonright H$, $S(\mathbf{g})$, $\mathbf{g} \equiv \mathbf{G}$, and the target threshold $2^{-2^{3dk}} = 2^{-2^{30}}$ all match `CONJECTURE.md` verbatim.

---

## 2. Adversarial Line-by-Line Mathematical Verification

Every lemma and inequality in `COUNTEREXAMPLE.md` was checked independently from scratch for edge cases, sign/constant errors, hidden assumptions, and restriction/strictification loopholes:

1. **Lemma 1 (Perfect Binary Structure of $\mathrm{Bal}_\wedge$):**
   - $N = t m = 2^{39} \cdot 2^{2^{34}-2} = 2^H$ ($H = 2^{34} + 37$) is an exact power of $2$, so $\mathrm{Bal}_\wedge$ is a perfect binary tree of height $H$ with $N / 2^h = 2^{H - h}$ internal nodes at each height $h \in \{1, \dots, H\}$, each splitting into disjoint contiguous intervals of exact length $s = 2^{h - 1}$. Exact.

2. **Lemma 2 (Restriction Properties & $\Pr[\neg \mathcal{E}_{\text{equiv}}]$):**
   - **Part (1):** Relabeling $x_j \mapsto 0$ and $\overline{x}_j \mapsto 1$ for $j \notin H$ is literal substitution $x_j = 0$ ($j \notin H$), giving $(\mathbf{h} \upharpoonright H)(y) = \mathbf{h}(y|_H)$. Hence $\mathbf{h}_1 \equiv \mathbf{h}_2 \implies \mathbf{h}_1 \upharpoonright H \equiv \mathbf{h}_2 \upharpoonright H$, $(\mathbf{h} \upharpoonright H) \upharpoonright H' = \mathbf{h} \upharpoonright H'$ for $H' \subseteq H$, $\mathbf{h} \upharpoonright \mathsf{Supp}(\mathbf{h}) \equiv \mathbf{h}$, and inductively $S(\mathbf{h})$ has root label $\mathsf{Supp}(\mathbf{h})$ (since every $i \in H = \mathsf{Supp}(\mathbf{h})$ flips $\mathbf{h} \upharpoonright H$, hence flips at least one child $\mathbf{h}_b \upharpoonright H$, while no coordinate outside $H$ occurs in $\mathbf{h}_b \upharpoonright H$).
   - **Part (2):** For $i \in I_4$, $\mathbf{g}_m = x_5$ w.p. $1$ (error $0$); for $i \in I_2 \cup I_3$ (fan-in $2$, $2t$ draws), $\Pr[\mathbf{g}_i \not\equiv \mathbf{G}_i] \le 2 \cdot 2^{-2t}$; for $i \in I_1$ (fan-in $3$, $3t$ draws), $\Pr[\mathbf{g}_i \not\equiv \mathbf{G}_i] \le 3 (2/3)^{3t} = 3 (8/27)^t < 3 \cdot 2^{-t}$ ($16 < 27$). Union bound: $\Pr[\neg \mathcal{E}_{\text{equiv}}] \le 3 A \cdot 2^{-t} + 2(B + C) \cdot 2^{-2t} < 3 m \cdot 2^{-t} < 4 m \cdot 2^{-t} = 2^{2 + K_m - t} = 2^{-31 \cdot 2^{34}} < 2^{-(2^{30} + 2)}$. Exact.

3. **Lemma 3 (Support Table of Clause-Type Subsets):**
   - Verified all $15$ non-empty subsets $M \subseteq \{C_1, C_2, C_3, C_4\}$ and all $7$ non-empty subsets of $\{C_1, C_2, C_4\}$ restricted to $H_2 = \{1, 3, 5\}$ ($C_1 \upharpoonright H_2 = x_1 \vee 0 \vee x_3 \equiv x_1 \vee x_3 = C_2 \upharpoonright H_2$). Every table entry is exact.

4. **Lemma 4 (Deterministic Shape of $\mathit{strict}(S(\mathbf{g}))$ Outside $\mathcal{B}_1 \cup \mathcal{B}_2$):**
   - On $\mathcal{E}_{\text{equiv}}$, every node $w$ of $\mathrm{Bal}_\wedge$ satisfies $\mathbf{f}_w \upharpoonright H \equiv F_{M(w)} \upharpoonright H$ by Lemma 2(1).
   - **Step 1 (Root split at $[5]$):** Since $\mathsf{Supp}(\mathbf{f}_{w_0}) = [5]$, restricting to $[5]$ is the identity, and no leaf of $\mathrm{Bal}_\wedge$ has support $[5]$, $\mathit{strict}$ descends strictly within $\mathrm{Bal}_\wedge$ to a unique internal node $w^* = (w^*_L, w^*_R)$ with $\mathsf{Supp}(\mathbf{f}_{w^*}) = [5]$ and proper child supports. Lemma 3 forces $\{C_3, C_4\} \subseteq M(w^*)$; $\neg \mathcal{B}_1$ forces $\{C_1, C_2\} \subseteq M(w^*_L), M(w^*_R)$; properness of child supports forbids $\{C_3, C_4\}$ in either child, so $\{M(w^*_L), M(w^*_R)\} = \{\{C_1, C_2, C_3\}, \{C_1, C_2, C_4\}\}$, with supports $H_1 = \{1, 2, 3, 4\}$ and $H_2 = \{1, 3, 5\}$.
   - **Step 2 (Inside $u_L$ at $H_1 = \{1, 2, 3, 4\}$):** No leaf in $u_L$ comes from $I_4$, so variable $x_5$ is absent throughout $\mathbf{f}_{u_L}$, hence $\mathbf{f}_v \upharpoonright H_1 = \mathbf{f}_v$ for all $v$ in $u_L$. Since no leaf of $\mathrm{Bal}_\wedge$ in $u_L$ has support $H_1$, $\mathit{strict}$ descends to a unique internal node $v^* = (v^*_L, v^*_R)$ inside $u_L$ with proper child supports unioning to $H_1$. Covering $4 \in H_1$ forces $C_3$ in one child, whose properness by Lemma 3 forces its clause-type set to be **exactly** $\{C_3\}$ (support $\{2, 4\}$, missing $C_1$). Covering $\{1, 3\}$ forces the sibling into $\{\{C_1\}, \{C_2\}, \{C_1, C_2\}\}$; $\neg \mathcal{B}_2$ forbids $C_2$ in that sibling, forcing **exactly** $\{C_1\}$ (support $\{1, 2, 3\}$).
   - **Step 3 (Inside $u_R$ at $H_2 = \{1, 3, 5\}$):** Using $(\mathbf{f}_{z_b} \upharpoonright H_2) \upharpoonright H_2 = \mathbf{f}_{z_b} \upharpoonright H_2$ (Lemma 2(1)), $\mathit{strict}$ descends along nodes $z$ inside $u_R$ with $\mathsf{Supp}(\mathbf{f}_z \upharpoonright H_2) = H_2$ until a unique internal node $z^* = (z^*_L, z^*_R)$ whose children (restricted to $H_2$) have proper supports in $\{\{1, 3\}, \{5\}\}$ unioning to $\{1, 3, 5\}$, hence $\{1, 3\}$ and $\{5\}$. By Definition 3, the unique strict $\{5\}$-join tree is the leaf $E_5$.
   - Completely airtight.

5. **Lemma 5 (Deterministic $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) \ge 3$ Lower Bound):**
   - Assuming $T = \llbracket U_1, \dots, U_m \rrbracket$ ($m \ge 2$) with $\max_j \mathrm{depth}_{\llbracket\cdot\rrbracket}(U_j) \le 1$:
     - $m = 2$: $\{U_1, U_2\} = \{T_L, T_R\} \implies \mathrm{depth}_{\llbracket\cdot\rrbracket}(T_L) = 1 \implies T_L = \llbracket L_1, \dots, L_r \rrbracket$ with leaves $\|L_j\| \le 1$; then each child label $G_1, G_2$ satisfies $G_1 \cup L_r = \{1,2,3,4\} = G_2 \cup L_{r-1} \implies \|G_1\|, \|G_2\| \ge 3$, contradicting child label $\{2, 4\}$ of size $2$.
     - $m = 3$: $T = \langle \langle U_1, U_2 \rangle, \langle U_1, U_3 \rangle \rangle$ forces $T_L$ and $T_R$ to share left child $U_1$, contradicting $\{\{1,2,3\}, \{2,4\}\} \cap \{\{1,3\}, \{5\}\} = \emptyset$.
     - $m \ge 4$: $T_R = \llbracket V_1, \dots, V_{m-1} \rrbracket$ with $m - 1 \ge 3$ has both children formed by $\llbracket \cdot \rrbracket$ of arity $m - 2 \ge 2$ (hence both internal nodes), contradicting that one child of $T_R$ is the leaf $E_5$.
   - Completely airtight.

6. **Lemma 6 (Zero-Approximation Probability Bounds on $\Pr[\mathcal{B}_1]$ and $\Pr[\mathcal{B}_2]$) & Main Theorem:**
   - Bernoulli fact $(1 - 1/M)^{-M} = (1 + 1/(M-1))^M \ge 1 + M/(M-1) > 2 \implies (1 - 1/M)^M < 1/2$ for all $M \ge 2$: exact.
   - **$\Pr[\mathcal{B}_1]$:** Disjointness of $I_1, I_2, I_3, I_4$ implies $u \ne v$ and automatic avoidance of $I_2$ at $\{u, v\}$; $|w_L \setminus \{u, v\}| \ge (s - 2)_+$ (checked edge cases $s = 1, 2$); $2s(2s-1) < 4 s^2$ pairs; $1 - p_1 < 1 - p_2$ covers all $4$ cases giving $16 s^2 p_3 p_4 (1 - p_2)^{(s-2)_+}$. Summing over $N / (2 \cdot 2^j)$ nodes gives $8 N p_3 p_4 \sum_{j=0}^{H-1} 2^j (1 - p_2)^{(2^j - 2)_+}$. Split at $j = R$: $\sum_{j=0}^R 2^j < 2 \cdot 2^R$, and for $j = R + r$ ($r \ge 1$), $2^{R+r} - 2 \ge 2^{r-1} \cdot 2^R$ (since $2^R \ge 4 > 2$), giving $(1 - 2^{-R})^{2^{R+r}-2} < 2^{-2^{r-1}}$ and $\sum_{r=1}^\infty 2^{r - 2^{r-1}} \le 1 + 1 + \sum_{r \ge 3} 2^{-(r-2)} = 3$. Total $< 8 N p_3 p_4 (5/p_2) = 40 t / B < 2^{45 - 2^{32}} < 2^{-(2^{30}+2)}$. Exact.
   - **$\Pr[\mathcal{B}_2]$:** Disjointness of $v_L, v_R$ and $I_3 \cap I_1 = \emptyset$ gives $\Pr[\mathcal{B}_2(v)] \le 2 s^2 p_2 p_3 (1 - p_1)^{s-1}$ (checked $s = 1$); summing over $N / (2 \cdot 2^j)$ nodes gives $N p_2 p_3 \sum_{j=0}^{H-1} 2^j (1 - p_1)^{2^j - 1}$. Using $1 - p_1 = (2^{K_B}+2)/2^{K_m} < 2^{1-R} < 1/4$ and $2^j - 1 \ge j$ ($j \ge 1$), the sum is $< 1 + \sum_{j \ge 1} 2^{-j} = 2$, yielding $\Pr[\mathcal{B}_2] < 2 N p_2 p_3 = 2 t B / m = 2^{42 - 3 \cdot 2^{32}} < 2^{-(2^{30}+2)}$. Exact.
   - **Theorem & Remark 4(1):** Union bound yields $\Pr[\mathbf{g} \equiv \mathbf{G} \wedge \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le 2] < 3 \cdot 2^{-(2^{30}+2)} = \frac{3}{4} \cdot 2^{-2^{30}} < 2^{-2^{3dk}}$. Verified Remark 4(1)'s general $K_B = 2^r$ ($r \ge 8$), $K_m = 4 K_B - 2$, $t = 2^{r+7}$ exponents ($-31 \cdot 2^{r+2}$, $r + 13 - 2^r$, $r + 10 - 3 \cdot 2^r$): all exact.

---

## 3. Audit of Verification Scripts & Independent Computation

1. **Loophole audit of `verify.py`:**
   - Pure Python arbitrary-precision `int` and `Fraction` arithmetic; Suite 6 AST self-audit confirms `0` float literals, `0` `float`/`complex` calls, `0` `math`/`cmath`/`numpy`/`scipy` imports.
   - Top-down `decomps(T)` accurately enumerates all $\llbracket T_1, \dots, T_m \rrbracket = T$ ($m \ge 2$) decompositions; Suite 5 cross-checks `strict_support_tree_direct` against verbatim `strictify(support_tree_raw(g, k))`; `except Exception` prints `FAIL` and exits `1`.
2. **Direct execution observed by `audit-1`:**
   - `.venv/bin/python targets/communication-krw-strict-support-tree-r1/verify.py` → exit `0`, final line `PASS` (all 6 suites).
   - `.venv/bin/python -W error targets/communication-krw-strict-support-tree-r1/notes/check-1-verify.py` → exit `0`, final line `PASS`.
3. **Independent auditor orthogonal cross-checks:**
   - Confirmed exact verbatim string equality of `Definitions and Notation` and `Statement` against `CONJECTURE.md` commit `ad26abff7e25f17c9f9562355dfa978254f3c630`.
   - **Orthogonal bottom-up verification of Lemma 5:** Generated all $5$ strict depth-$0$ and $320$ strict depth-$1$ join trees on nonempty subsets of $[5]$ bottom-up via $\llbracket \cdot \rrbracket$ (and verified brute-force for $r \in \{2, 3, 4\}$ that repeats/empty leaves never yield strict trees), then checked every strict depth-$\le 2$ combination for $m = 2$ and $m = 3$ (with $m \ge 4$ excluded by leaf $E_5$): confirmed `0` hits matching Lemma 4(1)–(2).
   - **Uniform-depth-$2$ $\bigvee(x_5)$ live verbatim check:** Simulated $\mathscr{D}_8(\mathbf{G})$ on $(A,B,C,D) = (110, 16, 1, 1)$ with $\mathbf{G}_m = \bigvee(x_5)$ (Remark line 85) and computed literal full `strictify(raw_S(g))`: `7/7` trials in $\mathcal{E}_{\text{equiv}} \setminus (\mathcal{B}_1 \cup \mathcal{B}_2)$ with $\mathbf{g} \equiv \mathbf{G}$ matched Lemma 4's exact shape (hence $\mathrm{depth}_{\llbracket\cdot\rrbracket} \ge 3$).

---

## 4. Non-Fatal Expository Notes (No Mathematical Gaps)

1. **Omitted subheading (`COUNTEREXAMPLE.md` line 44):** The verbatim blockquote omits only the `## Statement` Markdown subheading between Definitions and the Conjecture text (retained in `TARGET.md`); every word of the definitions and conjecture statement matches `CONJECTURE.md` verbatim.
2. **Label calibration (`COUNTEREXAMPLE.md` line 3):** Under `CHARTER.md`'s standard labels, use **`written proof, internally audited`** in `RESULTS.md` (citing `.venv/bin/python targets/communication-krw-strict-support-tree-r1/verify.py` and noting that the concrete $N = 2^{2^{34}+37}$ formula is proved analytically with exact zero-float verification of all combinatorial/exponent/scaled checks rather than materialized entrywise).
