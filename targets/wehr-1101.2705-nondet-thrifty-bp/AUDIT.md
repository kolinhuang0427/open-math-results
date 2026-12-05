# Adversarial Audit — `targets/wehr-1101.2705-nondet-thrifty-bp`

- **Auditor:** `audit-23` (blind Pro auditor, `CHARTER.md` Gate 2/3)
- **Date (UTC):** `2026-12-05`
- **Files audited (strict blindness obeyed; `notes/` unread):**
  - `CHARTER.md`
  - `targets/wehr-1101.2705-nondet-thrifty-bp/TARGET.md`
  - `targets/wehr-1101.2705-nondet-thrifty-bp/PROOF.md`
  - `targets/wehr-1101.2705-nondet-thrifty-bp/verify.py`
  - Primary source `tools/.arxiv_cache/eprint/1101.2705v1.src` (`semantic_incremental_BPs_lowerbound_2011-Jan.tex`, `dustins_essential_macros.sty`, `.bbl`)
- **Cross-checked primary literature definitions:** Wehr `arXiv:1002.4676`, Cook–McKenzie–Wehr–Braverman–Santhanam `arXiv:1005.2642` / *TOCT* 2012, Paul–Tarjan–Celoni (STOC 1976 / *MST* 1977), Gál–Koucký–McKenzie (*TOCS* 2008).

---

## 1. Primary-Source Match & Model Definitions

1. **Verbatim open problem (`semantic_incremental_BPs_lowerbound_2011-Jan.tex`, lines 358–359):**
   `TARGET.md` (line 28) quotes Wehr's §6 `\section{Open problem}` verbatim. Wehr asks for superpolynomial lower bounds for one or both of:
   - *nondeterministic thrifty BPs solving $\mathrm{DE}_G(k)$* (extending `[BCM+09]` / `[Weh10]` from binary trees $\mathrm{BT}^h(k)$ to arbitrary rooted DAGs $G$), and
   - *nondeterministic semantic-incremental BPs solving $\mathrm{GEN}[m]$* (`[GKM08]`).

2. **Nondeterministic thrifty $k$-way BP definition (`PROOF.md`, lines 27–28):**
   Matches `[Weh10]` (`arXiv:1002.4676`) and `[BCM+09]` (`arXiv:1005.2642`, Definition `d:thrifty`) literally: states are labeled with input variables, edges with values in $[k]$, cycles and multi-edges are permitted, size is $S = |Q(B)|$, and on every input $I$, every computation ending in a final (here: accepting) state satisfies that every internal query $f_u(a_1, \dots, a_d)$ queries the actual tuple of child values $(v_1^I, \dots, v_d^I)$. Requiring thriftiness only on accepting computations (rather than all computations ending in any final state, or all consistent paths) is strictly weaker and therefore covers both conventions.

3. **Nondeterministic semantic-incremental $m$-way BP definition (`PROOF.md`, lines 30–34):**
   Matches Wehr `1101.2705v1` (lines 81–85, 97–103) for state-labeled $m$-way BPs, and explicitly establishes the chain:
   $$\text{every-consistent-path semantic-incremental} \;\implies\; \text{accepting-path semantic-incremental} \;\implies\; \text{accepting-path closure-incremental}.$$
   Lemma 4 operates on the weakest class (accepting-path closure-incremental, which even allows white-pebble guessing of any $x, y \in \mathrm{cl}_T(\{1\})$ before generating them), so the lower bounds hold for all three definitions simultaneously.
   - *Remark on edge-labeled BPs (`[GKM08]`):* Even under the edge-labeled switching-and-rectifier variant of `[GKM08]` (where edges carry tests `T(x, y) = z`), pre-guessing the next queried pair $(x, y) \in [m]^2$ into states $(q, x, y)$ converts an edge-labeled NBP of $S_{\mathrm{edge}}$ states (or $E$ edges) into an equivalent state-labeled accepting-path closure-incremental NBP of at most $S_{\mathrm{edge}} \cdot m^2 + 2$ states (or $S_{\mathrm{edge}} + E$ states), changing the size by at most a polynomial factor $m^2$ absorbed by $2^{\Omega(m^{1/7})}$ and $2^{\Omega(m^{1/3} / (\log m)^{2/3})}$.

---

## 2. Hostile Step-by-Step Mathematical Verification

### 2.1 Lemma 1 (Every Node Queried on $E_{\mathrm{const}}(G, k)$, `PROOF.md` lines 48–53) — **VERIFIED**
- For $I_{\vec{v}} \in E_{\mathrm{const}}(G, k)$, every leaf has $l_u^I = v_u$ and every internal node has constant function $f_u^I(\vec{a}) \equiv v_u$, so $u^I = v_u$ for all $u \in V$, $v_{\root} = 1$, and $|E_{\mathrm{const}}(G, k)| = k^{n - 1}$.
- Since $G$ is a finite connected DAG ($n \ge 2$) with unique out-degree-$0$ node $\root$, $\root$ is internal ($\mathrm{indeg}(\root) \ge 1$) and every $u \in V \setminus \{\root\}$ has at least one parent; thus a top-down topological order starts at $\root$.
- **Base case ($u = \root$):** If accepting walk $P$ never queries $\root$, changing $f_{\root}(\cdot) \equiv 2$ ($k \ge 2$) preserves activation of every edge of $P$ and produces a NO-instance accepted by $B$, contradicting correctness.
- **Inductive step ($u \neq \root$):** $u$ has a parent $p$ queried at some state $q$ on $P$ via $f_p(\vec{a})$. If $P$ never queries $u$, changing only node $u$'s constant value to $b \in [k] \setminus \{v_u^I\}$ yields $I' \in E_{\mathrm{const}}(G, k)$ with $u^{I'} = b$ and $w^{I'} = v_w^I$ for all $w \neq u$ (crucially using constant functions at every $w \neq u$, so $\root^{I'} = 1$ and no other node's value changes). Since $P$ never queries $u$, $I'$ activates every edge of $P$, making $P$ an accepting computation on $I'$. Accepting-path thriftiness at $q$ for both $I$ and $I'$ forces the $u$-coordinate of $\vec{a}$ to equal both $v_u^I$ and $b$, contradiction.
- Works with arbitrary nondeterminism, cycles, and arbitrary query ordering (including querying parents before children).

### 2.2 Lemma 2 (Balanced Interval Union-Tree to No-Sliding Black Pebbling, `PROOF.md` lines 57–84) — **VERIFIED**
- **Tree height:** Checked $\mathrm{ht}(\mathcal{T}) = \lceil \log_2 L \rceil$ for all $L \ge 1$ ($L = 1 \implies 0$, $L = 2 \implies 1$, $L \ge 3$ via $2^{h-1} < \lceil L/2 \rceil \le 2^h \iff 2^h < L \le 2^{h+1}$). Also $M \ge |\mathrm{Ch}(\root)| \ge 1$ from any leaf of $\mathcal{T}$ querying $\root$.
- **Inductive Claim $P^*(v)$:** Verified carefully including when $Q(v_L)$ and $Q(v_R)$ overlap (repeated vertices in $\sigma$):
  - *Base case ($\mathrm{ht}(v) = 0$):* $Q(v) = \{x\}$; by acyclicity $\partial Q(v) = \mathrm{Ch}(x) \subseteq \mathrm{Desc}^+(x)$, so $\mathrm{Ch}(x) \subseteq F$, allowing a legal no-sliding placement on $x$ (or empty sequence if $x \in F$) with $|C \setminus F| \le 1$.
  - *Disjointness of interface halves:* Even when $Q(v_L) \cap Q(v_R) \neq \emptyset$, $(\partial Q(v_L) \cap Q(v_R)) \cap (\partial Q(v_R) \cap Q(v_L)) = \emptyset$ because $\partial Q(v_L) \cap Q(v_L) = \emptyset$. Thus each $y_j \in B$ has a unique child $w_j \in \{v_L, v_R\}$ with $y_j \in Q(w_j)$ and $y_j \notin Q(\bar{w}_j)$.
  - *Precondition in Step 1:* For $z \in \partial Q(w_j) \cap \mathrm{Desc}^+(y_j)$, transitivity and acyclicity give $z \in \mathrm{Desc}^+(x)$. If $z \notin F$, then $z \in \mathrm{Ch}(Q(v))$ cannot lie outside $Q(v)$ (else $z \in \partial Q(v) \cap \mathrm{Desc}^+(x) \subseteq F$), so $z \in Q(v) \setminus Q(w_j) \subseteq Q(\bar{w}_j)$, putting $z \in B \cap \mathrm{Desc}^+(y_j)$; bottom-up topological ordering of $B$ forces $z = y_i$ for some $i < j$, hence $z \in F_{j-1}$. Peak check: $|C \setminus F| = (j - 1) + |C \setminus F_{j-1}| \le (2M - 1) + 2M(d - 1) + 1 = 2Md \le 2Md + 1$.
  - *Precondition in Step 2:* Same check gives $\partial Q(v_L) \cap \mathrm{Desc}^+(x) \subseteq F \cup B = F_m$; peak check gives $|C \setminus F| \le m + 2M(d - 1) + 1 \le 2Md + 1$.
  - *Step 3 cleanup:* Since $x \notin B$ (as $B \subseteq \mathrm{Desc}^+(x)$) and $B \cap F = \emptyset$, removing $B$ one by one ends cleanly at $F \cup \{x\}$ with peak $\le m + 1 \le 2M + 1 \le 2Md + 1$.
- Applying $P^*(r_{\mathcal{T}})$ at $(r_{\mathcal{T}}, \root, \emptyset)$ gives $P_{\mathrm{black}}(G) \le P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G) \le 2M \lceil \log_2 L \rceil + 1$. No topological ordering of $\sigma$ is required.

### 2.3 Lemma 3 (Constant-Function Cut-and-Paste Injectivity, `PROOF.md` lines 88–111) — **VERIFIED**
- **Shortest accepting path $C(I)$:** Exists for every $I \in E_{\mathrm{const}}(G, k)$ (YES-instance), is simple (removing any state-repeat loop gives a strictly shorter accepting walk activated by $I$), so $L_I \le S - 1$. By Lemma 1, $L_I \ge n \ge 2$, hence $S \ge n + 1 \ge 3$ and $1 \le \lceil \log_2 L_I \rceil \le D = \lceil \log_2 S \rceil$. Since $2 \le p \le n$, $1 \le R = \lceil (p - 1) / (2D) \rceil \le n - 1$.
- **Boundary witness:** Lemma 2 yields $[a_I, b_I] \in \mathcal{T}_I$ with $|\partial Q_I| \ge \frac{p - 1}{2 \lceil \log_2 L_I \rceil} \ge \frac{p - 1}{2D}$, hence $|\partial Q_I| \ge R$. Since $\root$ has out-degree $0$, $\root \notin \partial Q_I$, so $A_I \subseteq V \setminus \{\root\}$.
- **Critical splicing check (no hybrid input needed; $Q_I$ need not equal $Q_J$):**
  Suppose $U(I) = U(J) = (s_1, s_2, A, \vec{w})$ with $I, J \in E_{\mathrm{const}}(G, k)$. Then $v_u^I = v_u^J$ for all $u \in V \setminus A$ (both on $(V \setminus \{\root\}) \setminus A$ via $\vec{w}$ and at $\root$ via $v_{\root}^I = 1 = v_{\root}^J$). Form
  $$P_{I, J} := (q_1^I, \dots, q_{a_I}^I) \cdot \mathcal{S}_J \cdot (q_{b_I + 1}^I, \dots, q_{L_I + 1}^I).$$
  - *Well-formed walk:* $q_{a_I}^I = s_1 = q_{a_J}^J$ and $q_{b_J + 1}^J = s_2 = q_{b_I + 1}^I$, starting at $q_{\mathrm{start}}$ and ending at `ACCEPT` (`ACCEPT` cannot occur earlier because $C(I), C(J)$ are simple and `ACCEPT` is a sink). Even if $P_{I, J}$ introduces a cycle, it remains a valid finite directed accepting walk in $B$.
  - *Activation by $I$:* Prefix and suffix edges come from $C(I)$, hence are activated by $I$. Every edge $e_t^J$ ($a_J \le t \le b_J$) of $\mathcal{S}_J$ leaves state $q_t^J$ querying a node $u = u_t^J \in Q_J$. Because $A = A_J \subseteq \partial Q_J = \mathrm{Ch}(Q_J) \setminus Q_J$, we have $u \notin A$, hence $v_u^I = v_u^J$. Because $I, J \in E_{\mathrm{const}}(G, k)$, $I$ and $J$ assign the exact same value to EVERY variable of node $u$ — in particular, for internal $u$ and ANY tuple $\vec{a}$ queried by $q_t^J$ (whether or not $\vec{a}$ matches $I$'s children), $f_u^I(\vec{a}) = v_u^I = v_u^J = f_u^J(\vec{a}) = \lambda(e_t^J)$. Thus $I$ activates every edge of $\mathcal{S}_J$, so $P_{I, J}$ is a valid accepting computation of $B$ on $I$.
  - *Thriftiness forces $I = J$:* For every $c \in A = A_J \subseteq \mathrm{Ch}(Q_J)$, some internal node $u \in Q_J$ has $c \in \mathrm{Ch}(u)$, and some state $q_t^J$ on $\mathcal{S}_J$ queries $f_u(\vec{a})$. Since $q_t^J$ lies on accepting computation $C(J)$ of $J$ and on accepting computation $P_{I, J}$ of $I$, accepting-path thriftiness forces the $c$-coordinate of $\vec{a}$ to equal both $v_c^J$ and $v_c^I$. Thus $v_c^I = v_c^J$ for all $c \in A$, hence $I = J$.
- **Counting:** $|E_{\mathrm{const}}(G, k)| = k^{n-1} \le (S - 1) S \binom{n - 1}{R} k^{n - 1 - R} \implies S(S - 1) \ge k^R / \binom{n - 1}{R}$.
- **Consistency with upper bounds:** Checked against Meyer auf der Heide's $P_{\mathrm{bw}}(G) = \Omega(\sqrt{P_{\mathrm{black}}(G)})$ and fractional pebbling: for any fractional pebbling of cost $f$, every $c \in \partial Q([a, b])$ satisfies $b_a(c) + w_b(c) \ge 1$, so $|\partial Q([a, b])| \le 2f$, giving $P_{\mathrm{black}}(G) \le 4f \lceil \log_2 \tau \rceil + 1$ — completely consistent with Theorem 1's $2^{\Omega(\sqrt{P_{\mathrm{black}}(G)})}$ bound.

### 2.4 Theorem 1 (`PROOF.md` lines 115–131) — **VERIFIED**
- Verified $S \ge n + 1 \ge 3 \implies D \ge 2$, $2^{D-1} < S \le 2^D$, $S(S-1) < 2^{2D}$.
- For $T \le 2$: $2D \ge 4 > T$.
- For $T \ge 3$, assuming $2D \le T - 1$: $R = \lceil (p-1)/(2D) \rceil \ge T^2/(2D) > T \implies R \ge T + 1$.
  - Under $k \ge 2n$: $\binom{n-1}{R} < n^R \implies 2^{2D} > (2n)^R / n^R = 2^R \implies 2D > R > T$, contradiction.
  - Under $k \ge \lceil 6n / T \rceil \iff kT \ge 6n$: induction for $3^r \cdot r! > r^r$ ($r \ge 1$) via $(1 + 1/r)^r \le 2 + \sum_{j=2}^r (\frac{1}{j-1} - \frac{1}{j}) = 3 - 1/r < 3$ is completely valid (including $r = 1$ where the empty sum is $0$). Gives $\binom{n-1}{R} < n^R / R! < (3n/R)^R$, hence $2^{2D} > (kR/(3n))^R > 2^R$ since $kR > kT \ge 6n$, contradiction.
- Hence $2D \ge T \implies D \ge \lceil T/2 \rceil \implies S > 2^{\lceil T/2 \rceil - 1}$. Also verified that replacing $P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G)$ by any $2 \le p \le P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G)$ (such as $P_{\mathrm{black}}(G)$) only strengthens the $k$-threshold and weakens the lower bound, so both statements (Summary line 6–9 and Theorem 1 line 116–117) hold.

### 2.5 Lemma 4 (Nondeterministic `GEN[m]` $\to$ `DE_G(k)` Reduction, `PROOF.md` lines 137–170) — **VERIFIED**
- Element count: $(n+1) + nk + 2(n-\ell)k \le 3kn + n + 1 - 2k < m$, with $\langle \root, 1 \rangle \mapsto m$ valid since $m > n + 1$ and $\root$ is internal.
- Disjointness of LHS of (1)–(4): Type i/ii have $x = 1$ and distinct $y$; Type iii has $x = u + 1 \in \{2, \dots, n+1\}$ and distinct children $v_1 \neq v_2$; Type iv has $x = \langle v_1 u, b_1 \rangle \ge n + 2$ uniquely identifying $(v_1, u, b_1)$ (preventing collisions even when two internal nodes share identical children).
- Exact closure $\mathrm{cl}_{T^I}(\{1\}) = \{1, \dots, n+1\} \cup \{\langle u, u^I \rangle\} \cup \{\langle vu, v^I \rangle\}$ verified in both directions, giving $m \in \mathrm{cl}_{T^I}(\{1\}) \iff \root^I = 1$.
- Dummy-cycle bypassing $B \mapsto B'$:
  - Every non-reject $q \in Q_{\mathrm{dummy}}$ queries an unused, Type-i, or Type-iii variable whose value $\ell^*(q) = T^I(x, y)$ is independent of $I$.
  - $\mathrm{Reach}_{\mathrm{dummy}}(r) \subseteq Q_{\mathrm{keep}}$ handles arbitrary dummy cycles, nondeterministic dummy branches, and reject sinks cleanly.
  - Case 1 ($q_{\mathrm{start}} \in Q_{\mathrm{keep}}$): $|Q(B')| = |Q_{\mathrm{keep}}| \le S$.
  - Case 2 ($q_{\mathrm{start}} \in Q_{\mathrm{dummy}}$): $|Q(B')| = |Q_{\mathrm{keep}}| + 1 \le S$; labeling $q_{\mathrm{start}}$ with leaf variable $l_{w_1}$ (always thrifty!) and adding $q_{\mathrm{start}} \xrightarrow{b} q'$ for all $b \in [k], q' \in \mathrm{Reach}_{\mathrm{dummy}}(q_{\mathrm{start}})$ preserves completeness, soundness, and thriftiness; $\mathrm{ACCEPT} \notin \mathrm{Reach}_{\mathrm{dummy}}(q_{\mathrm{start}})$ because $\mathrm{DE}_G(k)$ has NO-instances.
  - Completeness, soundness, and accepting-path thriftiness (via accepting-path closure-incrementality of $B$ forcing $\langle v_1 u, b_1 \rangle, \langle v_2 u, b_2 \rangle \in \mathrm{cl}_{T^I}(\{1\})$, hence $b_1 = v_1^I, b_2 = v_2^I$) are all airtight.

### 2.6 Lemma 5 & Theorems 2–3 (`PROOF.md` lines 178–215) — **VERIFIED**
- **Lemma 5 (Cook 1974):** First closed configuration $C_t$ in any black pebbling (even with sliding) must place a pebble on leaf $(h, c_h)$ of an open root-leaf path $\gamma$; the $h - 1$ off-$\gamma$ constant-column (left) and constant-diagonal (right) paths $\beta_1, \dots, \beta_{h-1}$ are valid and pairwise vertex-disjoint from each other and $\gamma$ (using monotonicity of $c_r$ and $r - c_r$), forcing $|C_t| \ge h$.
- **Theorem 2:**
  - Part 1: $n = h(h+1)/2 = \Theta(h^2)$, $T = \lfloor \sqrt{h-1} \rfloor = \Theta(h^{1/2})$, $k = \lceil 6n/T \rceil = \Theta(h^{3/2})$, $M = \Theta(h^2 k^2 \log k) = \Theta(h^5 \log h)$, $h^{1/2} = \Theta(M^{1/10} / (\log M)^{1/10})$. Exact!
  - Part 2: $3k(h)n(h) + n(h) + 1 = \Theta(h^{7/2})$ gives $h = \Theta(m^{2/7})$ and $T(h) = \Theta(m^{1/7})$ for all sufficiently large $m$ (explicitly $m \ge 166$ gives $h \ge 2$). Exact!
- **Theorem 3:**
  - Paul–Tarjan–Celoni (STOC 1976 / *MST* 1977; cited in Wehr `1101.2705v1` Corollary `c:strong_dag_lb`) gives connected rooted in-degree-$\le 2$ DAGs $\{G_t\}$ with $n_t = \Theta(t)$ and $P_{\mathrm{black}}(G_t) \ge c_0 n_t / \log_2 n_t$ (and $P_{\mathrm{black}}(G_t) = O(n_t / \log n_t)$ by Hopcroft–Paul–Valiant 1977, forcing $\Theta(n_t)$ in-degree-2 vertices so $M_t = \Theta(n_t^2 \log^2 n_t)$).
  - Exponents checked:
    - $T_t = \Theta(\sqrt{n_t / \log n_t})$, $k_t = \Theta(\sqrt{n_t \log n_t})$, $M_t = \Theta(n_t k_t^2 \log k_t) = \Theta(n_t^2 \log^2 n_t)$, $M_t^{1/4} / \log M_t = \Theta(\sqrt{n_t / \log n_t})$. Exact!
    - $m_t = \Theta(n_t^{3/2} \sqrt{\log n_t}) \implies n_t = \Theta(m_t^{2/3} / (\log m_t)^{1/3}) \implies \sqrt{n_t / \log n_t} = \Theta(m_t^{1/3} / (\log m_t)^{2/3})$. Exact!
  - Padding $G_t \mapsto G'_t$ via one fresh leaf $w_{\mathrm{pad}}$ connected to every in-degree-$1$ internal node: $n'_t \le n_t + 1$, every internal node has two distinct children, and deleting $w_{\mathrm{pad}}$ from every configuration of a no-sliding black pebbling of $G'_t$ yields a valid no-sliding black pebbling of $G_t$, so $P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G'_t) \ge P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G_t) \ge P_{\mathrm{black}}(G_t)$. Exact!

---

## 3. Mechanical Verification & Independent Adversarial Stress Tests

1. **Execution of `verify.py`:**
   Ran `.venv/bin/python -u targets/wehr-1101.2705-nondet-thrifty-bp/verify.py`:
   ```
   AST_ZERO_FLOAT_AND_TRUEDIV_OK
   LEMMA_2_CONSTRUCTIVE_PEBBLING_PASS
   LEMMA_1_AND_3_NTBP_INJECTIVITY_PASS
   LEMMA_4_GEN_REDUCTION_AND_DUMMY_BYPASS_PASS
   LEMMA_5_PYRAMID_DISJOINT_PATHS_PASS
   THEOREM_1_2_3_INTEGER_INEQUALITIES_PASS
   ALL WEHR-1101.2705 VERIFICATIONS PASSED
   ```
2. **Independent AST check:** Confirmed zero float literals, zero `float()` calls, zero `ast.Div` (`/` or `/=`), and zero floating-point `math` calls (`log`, `log2`, `sqrt`, `exp`, `pow`).
3. **Independent in-memory adversarial stress tests (all passed, no scratch files left):**
   - Exact $2^n$-state BFS pebbling confirmed $(P_{\mathrm{black}}, P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}) = (2, 3), (3, 4), (4, 5)$ on $\Pi_2, \Pi_3, \Pi_4$.
   - Lemma 2 tested with **per-move** local invariant assertions ($F \subseteq C$ and $|C \setminus F| \le 2M \cdot \mathrm{ht}(v) + 1$ checked on every nested recursive frame at every pebble move) across extremal DAGs (paths $n=2, 10$, star with in-degree $9$, transitive tournament $n=12$) and 100 random DAGs with high-repetition sequences.
   - Lemma 3 explicit splicing $P_{I, J}$ tested on a cyclic non-thrifty BP for $\Pi_2(3)$: every tag collision produced a valid accepting walk $P_{I, J}$ on $I$ catching an explicit thriftiness violation on $\mathcal{S}_J$.
   - Lemma 4 tested on a shared-children diamond DAG (two internal nodes sharing the exact same two children), plus Case 1 ($q_{\mathrm{start}} \in Q_{\mathrm{keep}}$) with multiple accepting sinks, a reject sink, internal dummy cycles, and exhaustive verification of accepting-path closure-incrementality of $B$ and accepting-path thriftiness of $B'$ on all 64 inputs of $\Pi_2(2)$.
   - Theorem 3 $w_{\mathrm{pad}}$ padding monotonicity verified via exact BFS pebbling on random in-degree-$\le 2$ DAGs.
   - Theorem 1 exact integer inequalities verified for all $2 \le p \le n \le 40$ and all $2 \le D \le (T - 1)/2$.

---

## 4. Non-Blocking Observations (Minor Polish Notes Only)

None of the following affects the validity of any theorem or proof:
1. **Merging multiple accepting sinks before Lemma 3 (`PROOF.md` line 27 & line 93):** Merging $r \ge 2$ accepting sinks reduces $S$ to $S' = S - (r-1)$, which for small $k < n$ could change $R(S)$ where $k^R/\binom{n-1}{R}$ is non-monotone. However, Lemma 3's proof works verbatim *without* merging (keeping original $S$, since $L_I \le S - r \le S - 1$, $s_1^I$ is non-accepting, and $P_{I, J}$ terminates at the same accepting sink $q_{L_I + 1}^I$), and Theorem 1's conclusion $S > 2^{\lceil T/2 \rceil - 1}$ is strictly invariant under merging.
2. **Unreachable in-degree-0 states in Lemma 4 (`PROOF.md` line 27 & lines 163–166):** Deleting unused/dummy states and dead edges in $B \mapsto B'$ could leave unreachable non-start states in $Q_{\mathrm{keep}}$ with in-degree $0$ (same as in Wehr's own proof lines 337–343). Pruning unreachable states from $q_{\mathrm{start}}$ trivially restores a unique in-degree-$0$ start state without increasing size, and Lemmas 1–3 / Theorem 1 never rely on uniqueness of in-degree $0$.
3. **Small-$t$ indexing & Hopcroft–Paul–Valiant in Theorem 3 (`PROOF.md` lines 209–214):** As in Wehr's footnote (line 354 of Wehr TeX), $\{G_t\}$ is implicitly taken for $t \ge t_0$ large enough that $P_{\mathrm{black}}(G_t) \ge 2$ (so $T_t \ge 1$ and $k_t$ is defined), and the $\Theta$ bounds on $k_t$ and $M_t$ implicitly use the classical Hopcroft–Paul–Valiant upper bound $P_{\mathrm{black}}(G_t) = O(n_t / \log n_t)$.
4. **Minor `verify.py` docstring discrepancies:** `verify.py`'s docstring mentions "single-segment cut-and-paste splicing" (code checks exact tag injectivity on valid NTBPs, where no collisions exist to splice) and "concrete Pyramid/PTC77 parameter tables" (code checks Pyramid $\Pi_h$ integer contradictions for $h \in \{10, 25, 50, 100, 200\}$, without a PTC77 table). Also `PROOF.md` uses the TeX macro `\root` inherited from Wehr's `.tex`.

---

## Verdict

**PASS**
