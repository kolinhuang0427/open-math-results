# Adversarial Blind Audit (Pass 1) — `manuch-dmtcs279-biinf-conjugate`

- **Auditor:** `audit-2` (Pro, strictly blind Pass 1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and directly fetched the primary *DMTCS* VoR PDF and landing page; did not read `notes/` or prior gate receipts)
- **Date:** 2026-12-26
- **Verdict:** **`PASS`** (zero blocking mathematical, algorithmic, or AST/hygiene defects; every step of Proposition 1, Lemma 2, Corollary 3, Lemma 3, Lemma 4, Theorem 2, Theorem 3, Theorem 1, and Corollary 2 is verified 100% sound; `verify.py` passes with strictly pure exact-integer `+`/`-`/`*` arithmetic; one non-blocking documentation mismatch is flagged at `PROOF.md:200` in the `## Computational Verification` summary blurb for `test_5_example4_and_splicing()`).

---

## 1. Primary-Source Verification (*DMTCS* VoR PDF & Landing Page)

- **DMTCS landing page:** `https://dmtcs.episciences.org/279` — confirms `doi:10.46298/dmtcs.279`, `hal-00958962` (`https://hal.science/hal-00958962v1/document`), Published on `January 1, 2001`, license link `https://about.hal.science/hal-authorisation-v1` (matching `TARGET.md` `HAL authorisation v1 (OA DMTCS journal archive)`), author Ján Maňuch (Department of Mathematics and Turku Centre for Computer Science, University of Turku, Finland).
- **VoR PDF:** `https://dmtcs.episciences.org/279/pdf` downloaded directly to `/tmp/audit2_manuch/vor.pdf` (`178,977` bytes, `18` pages).
- **SHA-256 (exact match with `TARGET.md`):**
  `a315eddccb00acff8483f9b6ffa32fb3e43104dd928d72f8c658377488f98b68`
- **Visual & text inspection of primary PDF:**
  - **PDF p. 1 (high-res visual + text):** confirms exact title *Defect Effect of Bi-infinite Words in the Two-element Case*, author Ján Maňuch, *Discrete Mathematics and Theoretical Computer Science* **4**, 2001, 273–290, `received Jul 18, 2000, accepted September, 2000.`, and footer copyright `1365–8050 © 2001 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France`.
  - **PDF p. 17 (printed p. 289, high-res visual + text):** confirms **Section 6, Open problem 2** verbatim match with `TARGET.md` and `PROOF.md`:
    > **Open problem 2.** Let $X \subseteq \Sigma^+$ be a finite set satisfying $r_c(X) = \mathrm{card}(X)$. Suppose that primitive roots of all elements of $X$ are conjugates and that a bi-infinite word $w$ has at least two different $X$-factorizations. Are all $X$-factorizations of $w$ of the form $\alpha^\mathbb{Z}$, where $\alpha \in X$?
  - **PDF pp. 2–5, 10–11, 17 (printed pp. 274–277, 282–283, 289):** verified exact definitions of bi-infinite words, different/disjoint/shiftequivalent $X$-factorizations (p. 275), combinatorial rank $\mathrm{rc}(X) = \min\{\mathrm{card}(Y) \mid X \subseteq Y^+\}$ (p. 275), primitive root $\rho(w)$ (p. 276), Lemma 1 (Fine–Wilf, p. 276), Lemma 2 (primitivity, p. 276), Lemma 5 (dependency graph $G_X$, p. 276), Theorem 1 (`[KMP2]`, p. 276), Corollary 3 (two-element conjugate case, pp. 282–283), Open problem 1 (p. 289), and Example 4 ($X = \{baa, aba, aab\}$, $(abaaab)^\mathbb{Z}$ with $(\alpha_1\alpha_2)^\mathbb{Z}$ and $(\alpha_2\alpha_3)^\mathbb{Z}$, p. 289).

---

## 2. Line-by-Line Adversarial Mathematical Audit of `PROOF.md`

### 2.1. Section 1 — Preliminaries and Proposition 1 (lines 16–62)
- **Hypotheses & refinement ($k = 1$, $k \ge 2$, $e_i \ge 1$):** Sound. When $k \ge 2$, $d_i = d_j$ ($i \neq j$) would place $X \subseteq ((X \setminus \{\alpha_i, \alpha_j\}) \cup \{p^{(d_i)}\})^+$, contradicting $\mathrm{rc}(X) = k$; hence $d_1, \dots, d_k \in \mathbb{Z}_L$ are pairwise distinct and $L \ge k \ge 2$. By Maňuch Lemma 2, $|X'| = k$, and $X \subseteq (X')^+$ gives $k = \mathrm{rc}(X) \le \mathrm{rc}(X') \le |X'| = k$.
- **Disjointness from Lemma 5:** Sound. Matches Maňuch's own deduction in Theorem 2 (pp. 277–278): any shared cut-position between two different $X$-factorizations yields a nontrivial one-way infinite equation to the right over $X$ or to the left over $X^R$, producing an edge in $G_X$ or $G_{X^R}$ and forcing $\mathrm{rc}(X) = \mathrm{rc}(X^R) \le \mathrm{card}(X) - 1$.
- **Case 1 ($F'_1 = F'_2$, handling $e_i > 1$):** Sound. If $F_1$ had adjacent distinct factors $\alpha_i, \alpha_j$ meeting at cut $c$, disjointness of $F_1, F_2$ places $c$ strictly inside some factor $\alpha_r$ of $F_2$; because $F'_1 = F'_2$ has cuts at $c + L\mathbb{Z}$, $\alpha_r$ covers both $[c - L, c)$ and $[c, c + L)$, forcing $p^{(d_i)} = p^{(d_r)} = p^{(d_j)}$ and $d_i = d_j$, contradiction. Thus both $F_1$ and $F_2$ have the form $\alpha^\mathbb{Z}$.
- **Case 2 ($F'_1 \neq F'_2$):** Sound. Disjointness of $F'_1, F'_2$ and uniform factor length $L$ yield constant shift $s \in \{1, \dots, L - 1\}$; Maňuch's Theorem 1 (`[KMP2]`) yields periodic $F'_1, F'_2$ with common factor-period $m \ge 1$ and overlap equations (R1)–(R2).
- **Non-periodic Fine–Wilf splicing ($\delta_t = 0 \implies a_{t+1} = a_t$ and symmetric $\gamma_t = 0 \implies b_{t+1} = b_t$):** Verified airtight. Writing $p^{(a_t)} = uv$ ($|u| = s, |v| = L - s$), $p^{(b_t)} = vu$ and (R2) gives $u$ as the length-$s$ prefix of $p^{(a_{t+1})}$, so $w^*$ admits disjoint $X'$-factorizations $G_1$ (cuts $L\mathbb{Z}$) and $G_2$ (cuts $s + L\mathbb{Z}$). For $r[j] := w^*[-1 - j]$ ($j \ge 0$), any global period $P \ge 1$ of $w^*$ gives $r$ both periods $P$ and $L$ (as $-1 - j - L < -L$ stays strictly inside the negative half-line); Fine–Wilf (Lemma 1) plus primitivity of $(p^{(a_t)})^R$ forces $L \mid P$, yielding $w^*[0 \dots L - 1] = p^{(a_t)}$, contradicting $a_{t+1} \neq a_t$. Thus $w^*$ contradicts Theorem 1 (`[KMP2]`). Chaining $\delta_t = 0 \implies \gamma_t = 0 \implies \delta_{t+1} = 0$ around $\mathbb{Z}_m$ forces constant $a_t = a_0, b_t = (a_0 + s) \bmod L$, and uniqueness of $\alpha_i$ per $p^{(d_i)}$ forces $F_1 = \alpha_i^\mathbb{Z}, F_2 = \alpha_j^\mathbb{Z}$. Otherwise $\delta_t \neq 0, \gamma_t \neq 0$ for all $t$, giving a directed cycle in $G(p, s)$.

### 2.2. Section 2 — Two-Interval Piecewise Translations (Lemma 2 & Corollary 3, lines 65–128)
- **Shift identity & reflection conjugacy:** Verified algebraically for both $[0, a)$ and $[a, L)$: $\rho(x) = (a - 1 - x) \bmod L$ is an involution preserving $[0, a)$ and $[a, L)$ with $\rho(\phi(x)) = \psi(\rho(x))$ for every $x \in \mathbb{Z}_L$.
- **Lemma 2 (No disjoint $(0, a)$-cycles when $\gcd(k_1, k_2, L) = 1$):** Every step verified airtight, including boundary cases $a = 1$ ($t_0 = 0$) and $a = L - 1$ ($t_a = 0$):
  - *Step 1:* Pairwise distinctness (hence disjointness) of all $M = (t_0 + 1) + (t_a + 1) \ge 2$ cycles in $\mathcal{C}$ follows strictly from minimality of $t_0$ and $t_a$, forcing $C_0 + t_0$ and $C_a + t_a$ to each contain exactly one element of $\{a - 1, L - 1\}$ (a 2-element set since $1 \le a < L$).
  - *Step 2:* Completeness of $\mathcal{C}$ via minimal leftward shift $r \ge 0$ to $\{0, a\}$ is exact.
  - *Step 3:* On $D = (C_0 + t_0) + 1$, every $z \in D \setminus \{b^*\}$ has $(z - 1) \bmod L \notin \{a - 1, L - 1\}$, so $\phi$ traces the shifted path of length $|C_0| - 1$ inside $D$ straight into $b^* \in \sigma(C_0 + t_0)$ (including $|C_0| = 1$ where $D = \{b^*\}$), proving $y((x + 1) \bmod L) = \sigma(y(x))$ on all of $U = \bigsqcup \mathcal{C}$.
  - *Step 4:* Induction on tree height $h(x) \ge 1$ is completely sound without any in-degree assumptions: $x \notin U \supseteq \{a - 1, L - 1\}$ ensures $\phi((x + 1) \bmod L) = (\phi(x) + 1) \bmod L$ and $h(\phi(x)) = h(x) - 1$.
  - *Step 5:* Induction on $n \ge 0$ gives $y(n \bmod L) = \sigma^n(C_0)$, immediately killing Case II ($y(a) \neq C_a$) and forcing $M \mid L, k_1, k_2$ in Case I, contradicting $\gcd(k_1, k_2, L) = 1$ and $M \ge 2$.
- **Corollary 3:** Verified airtight (including $r = 0$ and exact non-wrapping integer additions $C \cap [0, a) = (C^* \cap [0, a)) + r$ and $C \cap [a, L) = (C^* \cap [a, L)) + r$ by induction on $r$).

### 2.3. Section 3 — Plaquette Bijection, Arbitrary-$\gcd$ Offset Equality, and Acyclicity (lines 131–186)
- **Lemma 3 (Binary Plaquette Bijection & Sign Flip):** Verified airtight. The $\mathbb{F}_2$ plaquette sum vanishes identically; disjointness $A(\tilde{w}) \cap B(\tilde{w}) = \emptyset$ makes $\Gamma : S \to S$ well-defined with $\psi \circ \Gamma = \mathrm{id}_S$; finiteness gives bijectivity $\psi|_S = \Gamma^{-1}$, and the invariant $I(u) = \tilde{w}[u]$ ($u \in A$), $I(v) = 1 - \tilde{w}[v]$ ($v \in B$) is preserved by all four transitions of $\Gamma$.
- **Lemma 4 (Universal Offset Equality for Arbitrary $d = \gcd(k_1, k_2, L) \ge 1$):** Verified airtight:
  - *Step 1:* If $a < d_2$, $[0, a)$ intersects each $d_2$-coset in $\le 1$ element, forcing $w$ to be $k_2$-periodic (contradicting primitivity); hence $a \ge d_2 \ge d$, and symmetrically $L - a \ge d_1 \ge d$. Consequently no cycle of $\psi$ can lie purely in $[a, L)$ or $[0, a)$, so every cycle of $\psi$ is mixed.
  - *Step 2:* $L' = L/d \ge 3$ (as $1 \le k'_1 \neq k'_2 < L'$), $a = q d + r_0$ satisfies $1 \le q \le L' - 1$ and $q + 1 \le L' - 1$ whenever $r_0 > 0$. On coset $r + d\mathbb{Z}_L$, $r + dt < a \iff t < a_r$ ($q + 1$ for $r < r_0$, $q$ for $r \ge r_0$), and $\Delta(C) = d \cdot \Delta_{L', a_r}(\overline{C})$. When $a_{r_1} \neq a_{r_2}$, the restriction $w_*$ on the $a_{r_*} = q$ coset is genuinely non-constant (the mismatch at $p_1$ or $p_2$ lies within that coset because $d \mid k_1, k_2, L$) and invariant under $\phi_{L', q, k'_1, k'_2}$, forcing $\ge 2$ disjoint cycles in $\phi_{L', q, k'_1, k'_2}$ and hence (by reflection conjugacy $\rho$) $\ge 2$ disjoint cycles $\overline{C}', \overline{C}''$ in $\psi_{L', q, k'_1, k'_2}$. At least one avoids $q$; since $\overline{C}_{r_*}$ is mixed, Corollary 3 makes $\overline{C}'$ mixed with offset $\Delta_{L', q}(\overline{C}_{r_*})$; since $\psi_{\dots, q}$ and $\psi_{\dots, q+1}$ agree on $\mathbb{Z}_{L'} \setminus \{q\}$ and $q \notin \overline{C}'$, $\overline{C}'$ transfers unchanged as a mixed cycle of $\psi_{L', q+1, k'_1, k'_2}$ with identical offset, and Corollary 3 on $\psi_{L', q+1, k'_1, k'_2}$ yields $\Delta(C_1) = \Delta(C_2)$.
- **Theorem 2 (Exact Mismatch-Pair Invariant):** Verified airtight. Binary projections $\tilde{w}_0 = \mathbf{1}_{w = c_0}, \tilde{w}_1 = \mathbf{1}_{w = c_1}$ on $C_1 \ni p_1$ force $q_B = \min(C_1 \cap [0, a)) \in B(w)$ with $(w[q_B], w[(q_B + k_2) \bmod L]) = (c_0, c_1)$ and $q_B \ge p_2$; symmetrically $q_A = \min(C_2 \cap [a, L)) \in A(w)$ with $q_A \ge p_1$; Lemma 4 gives $(p_1 - q_A) + (p_2 - q_B) = 0$, forcing $q_A = p_1, q_B = p_2$ and $(d_0, d_1) = (c_0, c_1)$.
- **Theorem 3 (Acyclicity of $G(p, s)$):** Verified airtight for all $s \in \{1, \dots, L - 1\}$, including $s = L/2$ and $s > L/2$ (bipartite symmetry swaps $A \leftrightarrow B$ and $s \leftrightarrow L - s$ identically). Every 2-step path preserves $<_{\mathrm{lex}}$, so any cycle forces $u_0 <_{\mathrm{lex}} u_0$.
- **Theorem 1 & Corollary 2:** Verified airtight; general Open Problem 1 (without conjugate primitive roots) is explicitly disclaimed in `## Scope and Non-Claims`.

---

## 3. Non-Blocking Minor Note (Documentation Blurb Mismatch at `PROOF.md:200`)

- **Location:** `PROOF.md` line 200 (`## Computational Verification`, bullet 5) — **outside the mathematical proof** (lines 1–186) and outside `## Scope and Non-Claims` (lines 188–193).
- **Issue:** Bullet 5 states:
  > *Verifies $X = \{baa, aba, aab\}$ ($\mathrm{rc}(X) = 2 < 3$, $L = 3$, $s = 1$) exhibits $\delta_0 = 0, a_1 \neq a_0$, acyclicity of $G(baa, 1)$, and non-periodicity of the spliced bi-infinite word $(baa)^{-\mathbb{N}} (aba\, baa)^\mathbb{N}$.*
  In fact, `verify.py` (`test_5_example4_and_splicing()`, lines 478–529) checks $G(baa, s)$ for **both** $s \in \{1, 2\}$ and tests Example 4 with **`s_ex4 = 2`**, **`delta_0 = 2, gamma_0 = 0, b_1 != b_0`**, and the spliced word **`(aab)^{-\mathbb{N}} (aba\, aab)^\mathbb{N}`**. Moreover, at shift $s = 1$ (cuts at $1 \bmod 3$), $(baa)^{-\mathbb{N}} (aba\, baa)^\mathbb{N}$ is not $X$-factorable (it hits `aaa` $\notin X$ across the splice; its second $X$-factorization occurs at shift $s = 2$ via $\gamma_1 = 0$, whereas $\delta_0 = 0, a_1 \neq a_0$ at $s = 1$ occurs with $F_1 = (aab\, aba)^\mathbb{Z}, F_2 = (aba\, baa)^\mathbb{Z}$ and produces $(aab)^{-\mathbb{N}} (aba\, aab)^\mathbb{N}$).
- **Assessment:** Non-blocking (zero impact on any theorem, lemma, or `verify.py` correctness), but worth either a 1-line surgical sync in `PROOF.md:200` before commit or explicit disclosure in `RESULTS.md`.
- **Metadata note:** `TARGET.md:11` accurately cites `HAL authorisation v1 (OA DMTCS journal archive)` from the Episciences landing page; PDF p. 1 additionally prints `1365–8050 © 2001 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France`, and the Episciences landing page lists publication date `January 1, 2001` (received July 18, 2000; accepted September 2000).

---

## 4. Verification Script, AST Audit & Independent Clean-Room Checks

### 4.1 Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/manuch-dmtcs279-biinf-conjugate/verify.py` (`EXIT_CODE=0`, zero warnings, zero `__pycache__`/`.pyc` files):
```text
AST_SELF_AUDIT=PASS nodes=5131
TEST_1_CORE_LEMMA_COR3=PASS checked=61546 both_0a_same_cycle=14138
TEST_2_NONCOPRIME_CASE1=PASS disjoint_0a_cases=1068
TEST_3_PLAQUETTE_AND_ADJCUT=PASS bin_checked=810 adj_checked=1468
TEST_4_MISMATCH_AND_ACYCLIC=PASS bin_lyndons=1375 bin_paths=3452 ter_lyndons=1315 ter_paths=456 univ=1592 univ_gcd_ge2=124
TEST_5_EXAMPLE4_SPLICING=PASS delta0=2 gamma0=0 splice_verified=True
ALL_CHECKS_PASSED
```

### 4.2 External Full AST Audit
- **File:** `verify.py` (`565` lines, `23,319` bytes).
- **Imports:** `['ast', 'sys']` only.
- **Constants:** `['NoneType', 'bool', 'int', 'str']` (zero `float`, zero `complex`).
- **Operators across `BinOp`, `AugAssign`, `UnaryOp`:** `{'BinOp:Add': 51, 'BinOp:Sub': 35, 'BinOp:Mult': 8, 'UnaryOp:USub': 3, 'UnaryOp:Not': 8}` — strictly pure exact-integer `+`, `-`, `*`, unary `-`, and `not` (zero `/`, `//`, `%`, `**`, `AugAssign`, shifts, or bitwise ops; zero `eval`/`exec`/`compile`/`__import__`/`Decimal`/`Fraction`/`divmod`/`pow`/`round`).

### 4.3 Independent Zero-Shared-Code Clean-Room Verification (`/tmp/audit2_manuch/cleanroom.py`)
Ran a completely independent clean-room script testing exhaustive coprime Lemma 2 & Corollary 3 ($2 \le L \le 26$ including $k_1 = k_2$ and boundary cuts $a \in \{1, L - 1\}$), non-coprime Case I / $y(x + 1) = \sigma(y(x))$ / $M \mid d$ ($L \le 22$), random large coprime instances ($27 \le L \le 200$), arbitrary-alphabet Lemma 3/4/Theorem 2 instances including targeted $d \in [2, 6], r_0 > 0$ cross-cut cases, adversarial Fibonacci/Thue–Morse/near-power/sparse-binary $G(p, s)$ DAG tests up to $L = 28$, and Proposition 1 $e_i > 1$ / Example 4 cut verification (`EXIT_CODE=0`, zero warnings):
```text
CLEAN_1_LEMMA2_COR3: PASS coprime=89721 noncoprime_0a=2490 large_rand=3367
CLEAN_2_LEMMA3_4_THM2: PASS total=3165 gcd>=2_r0>0=431 gcd>=2_r0=0=98
CLEAN_3_THM3_ACYCLIC: PASS words=1486 total_edges=873848 max_dag_path_len=21
CLEAN_4_PROP1_EX4_POWERS: PASS ex4_cut_check=OK e_i>1_case1=OK
```

---

## 5. Hygiene & Metadata Check

- **`tools/gen_index.py:parse_target_md`:** parsed `TARGET.md` cleanly (`slug='manuch-dmtcs279-biinf-conjugate'`, `status='candidate'`, `owner='audit-3'`, `identifiers=['doi:10.46298/dmtcs.279']`).
- **LaTeX `$` delimiter parity (outside code spans/blocks, ignoring `\$`):**
  - `TARGET.md` (`44` L, `5,692` B): `$$=0` (even), `$=152` (even).
  - `PROOF.md` (`200` L, `37,324` B): `$$=32` (even), `$=1878` (even).
- **Leak check:** zero occurrences of `file://`, `notes/`, `## Literature Check`, `\newcommand`, `\def\`, `OpenAlex`, `429`, or `503` in `TARGET.md` or `PROOF.md`.
- **Workspace hygiene:** `TARGET.md`, `PROOF.md`, and `verify.py` left untouched; zero `__pycache__` or `.pyc` files.
