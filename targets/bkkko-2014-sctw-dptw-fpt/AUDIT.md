# Audit Report: `bkkko-2014-sctw-dptw-fpt`

## Verdict: **VERIFIED (PASS)**

The proof in [`PROOF.md`](PROOF.md) is **mathematically complete, self-contained, and correct**. It proves:
- **Theorem 1**: Deciding $\operatorname{dspghtw}(G) \le k$, parameterized by $k$, is **$\mathsf{W}[1]$-hard** (via a polynomial-time parameterized reduction from `Multicolored Clique` with $k = 43r - 1$), disproving the Directed Spaghetti Treewidth FPT Conjecture of Bodlaender–Kratsch–Kreuzen–Kwon–Ok (`arXiv:1404.3155v2`, §7; *Discrete Appl. Math.* **216**:29–46, 2017) unless $\mathsf{FPT} = \mathsf{W}[1]$.
- **Theorem 2**: For every fixed $k \ge 7$, the class $\{G : \operatorname{dspghtw}(G) \le k\}$ has **infinite Myhill–Nerode index** on $2$-boundaried graphs (witnessed by $G_k^{(m)} \oplus_{\{u,v\}} P_L$ having $\operatorname{dspghtw} \le k \iff L \ge m$), refuting $\mathrm{MSO}_2$-definability and any finite-state bottom-up tree-automaton (Bodlaender–Kloks / Lagergren–Arnborg) algorithm.

The companion open problem on strongly chordal treewidth ($\operatorname{sctw} \le k$) is explicitly and accurately disclosed as remaining open (§1, §6). No mathematical gaps, missing hypotheses, or broken edge cases were found; only minor non-blocking editorial/verification notes are recorded in Section 5.

---

## 1. Primary Source & Problem-Statement Verification

Verified directly against the arXiv TeX source of `arXiv:1404.3155v2` (`vartw_revised.tex`, lines 467–471, 490–491, 2209–2215):

- **Exact definition match**: `vartw_revised.tex` L467–471 defines a *directed spaghetti tree decomposition* of $G$ as a tree decomposition $(T, \mathcal{B})$ where $T$ is a directed tree (**not necessarily rooted**) and for every $v \in V(G)$ the bags containing $v$ induce a directed path in $T$ (equivalently, $G$ is a subgraph of a DV graph with $\omega(H) \le k + 1$, L490–491). This matches `PROOF.md` §1 word-for-word (only changing the symbol $\operatorname{dptw}$ to $\operatorname{dspghtw}$).
- **Exact conjecture match**: `vartw_revised.tex` L2209–2215 verbatim conjectures that directed spaghetti treewidth is FPT via an adaptation of Bodlaender–Kloks (1996) or Lagergren–Arnborg (1991), and leaves strongly chordal treewidth open.
- **Novelty & references**: Web searches confirmed zero prior $\mathsf{W}[1]$-hardness or FPT results for directed spaghetti treewidth (2014–2026). All five bibliography references and DOIs (`DAM 2017`, `Bodlaender–Kloks 1996`, `Farber 1983`, `Fellows–Hermelin–Rosamond–Vialette 2009`, `Pietrzak 2003`) check out.

---

## 2. Line-by-Line Mathematical Audit

### Section 2: Forced-Reversal Spines (Definition 2.1, Lemmas 2.2–2.4)
- **Definition 2.1**: Cliques $B_t, S_t, M_0, M_T, M_t$ ($1 \le t \le T - 1$) and Spine Forcing Inequalities `(F1)–(F3)` are well-defined for all $T \ge 1$ and $K \ge 8$, including when $D_t = \emptyset$ (which occurs in Theorem 1 adjacent to bump reversals) and when $T = 1$ (where `(F3)`, Lemma 2.3, and Lemma 2.4(4) hold vacuously). Notice that for all $t \in \{1, \dots, T\}$, $X_t \subseteq M_{t-1}$ with $Y_t \cap M_{t-1} = \emptyset$, and $Y_t \subseteq M_t$ with $X_t \cap M_t = \emptyset$.
- **Lemma 2.2 (Forced Reversal Lemma)**:
  - *(1)* Helly property for subtrees of a tree guarantees $T'(B_t) \neq \emptyset$ and existence of $b_{S_t}, b_{M_{t-1}}, b_{M_t}$. Fullness $|S_t| = K$ forces $B(b_{S_t}) = S_t$, disjoint from $X_t^{\mathrm{out}} \sqcup Y_t^{\mathrm{out}} \neq \emptyset$ by `(F1)`; `(F2)` forces $b_{M_{t-1}}, b_{M_t} \notin T'(B_t)$.
  - *(2)* All three pair-separation proofs checked, including the degenerate case where two of $\{b_{S_t}, b_{M_{t-1}}, b_{M_t}\}$ coincide: collinearity along the path $T'(x)$ (for $x \in X_t^{\mathrm{in}}$) rules out $b_{M_{t-1}}, b_{S_t}$ sharing a component $C$ of $T' - T'(B_t)$ (likewise $b_{M_t}, b_{S_t}$ via $y \in Y_t^{\mathrm{in}}$), and the unique tree median $z$ of $\{q_C, b_{M_{t-1}}, b_{M_t}\}$ necessarily lies in $C$ (as the path from $q_C$ into $C$ enters via a unique bridge edge) while containing $X_t \sqcup Y_t = B_t$, contradiction.
  - *(3)* Carefully audited the median $q^*_t$ of $(q_1, q_2, q_3)$ in $T'(B_t)$ across all subcases ($q_1 = q_2$ vs. $q_1 \neq q_2$, and $q_3 = q^*_t$ vs. $q_3 \neq q^*_t$): whenever $q_1 \neq q_2$, $q^*_t = q_1$ forces three distinct edges incident to $q_1$ to lie in $T'(x)$ (one into $C_1$ outside $T'(B_t)$, one inside $T'(B_t)$ toward $q_2$, and a third either into $C_3 \neq C_1$ if $q_3 = q_1$ or inside $T'(B_t)$ away from $q_2$ if $q_3 \neq q_1$), contradicting that $T'(x)$ is a path. Hence $b_{M_{t-1}}, b_{M_t}, b_{S_t}$ lie in three distinct components $L_t, R_t, C_t$ of $T' - \{q^*_t\}$ reached via distinct edges $e_L, e_R, e_S$. Directedness of $T'(x)$ (traversing $e_L, e_S$) and $T'(y)$ (traversing $e_R, e_S$) forces $e_L$ and $e_R$ to be both into $q^*_t$ or both out of $q^*_t$. **Airtight.**
- **Lemma 2.3 (Strict Linear Ordering)**: `(F3)` gives $T'(B_t) \cap T'(B_{t+1}) = \emptyset$, and $|B_t| + |X_{t+1}| > K$ (resp. $|B_{t+1}| + |Y_t| > K$) forces $T'(B_{t+1})$ into the $b_{M_t}$-component of $T' - T'(B_t) \subseteq R_t$ (resp. $T'(B_t) \subseteq L_{t+1}$). Connectivity of $V(T') \setminus R_t = L_t \cup \{q^*_t\} \cup S^*_t$ containing $q^*_t \in L_{t+1}$ and avoiding $q^*_{t+1} \in R_t$ yields $L_t \cup \{q^*_t\} \cup S^*_t \subseteq L_{t+1}$ (and symmetrically $R_{t+1} \cup \{q^*_{t+1}\} \cup S^*_{t+1} \subseteq R_t$). **Airtight.**
- **Lemma 2.4 (Run Coordinate, 1-Lipschitz, Strict Pinning)**:
  - *(1)* No directed path $T'(w)$ can traverse both $e_L$ and $e_R$ at $q^*_t$; nesting $L_1 \subsetneq \dots \subsetneq L_T$ ensures $\{t : T'(w) \cap L_t = \emptyset\} = \{1, \dots, \tau(w)\}$, yielding $T'(w) \cap L_{\tau(w)} = \emptyset$ and $T'(w) \cap R_{\tau(w)+1} = \emptyset$.
  - *(2)* Immediate from $b_{M_0} \in L_1$ and $b_{M_T} \in R_T$.
  - *(3)* For $\tau(w_2) \ge \tau(w_1) + 2$, $t := \tau(w_1) + 1 \le \tau(w_2) - 1$ gives $T'(w_1) \subseteq L_t \cup \{q^*_t\} \cup S^*_t \subseteq L_{t+1} \subseteq L_{\tau(w_2)}$, disjoint from $T'(w_2)$, contradicting $w_1 w_2 \in E(G)$.
  - *(4)* Verified carefully: $z_1 \in T'(w_1) \cap T'(u)$ lies in $\{q^*_{t^*}\} \cup S^*_{t^*} \subseteq L_{t^*+1}$, while $z_2 \in T'(u) \cap T'(w_2)$ lies in $\{q^*_{t^*+1}\} \cup S^*_{t^*+1} \cup R_{t^*+1} \subseteq R_{t^*}$; since $q^*_{t^*}$ separates $V(T') \setminus R_{t^*}$ from $R_{t^*}$ and $q^*_{t^*+1}$ separates $L_{t^*+1}$ from $V(T') \setminus L_{t^*+1}$, connectivity of $T'(u)$ forces both $q^*_{t^*}, q^*_{t^*+1} \in T'(u)$. **Airtight.**

### Section 3: Proof of Theorem 1 ($\mathsf{W}[1]$-Hardness of $\operatorname{dspghtw}$)
- **3.1 Construction**:
  - For $r \ge 2, N \ge 2$ and $|\mathcal{N}| \ge 1$: $K = 43r \ge 86$, $b_{\mathrm{bulge}} = 3r$, $C_{\mathrm{rep}} = r(2N-1) + 1$, $W = 8N$, $\mathrm{margin} = 4N$, $T$ smallest odd $\ge 4N + C_{\mathrm{rep}}|\mathcal{N}|\cdot 8N$.
  - Bump range: $4N \le P_q \le T - 8N$, so $1, T \notin \mathcal{P}_{\mathrm{bump}}$ (ensuring $|X_1| = |Y_T| = 17r$ and $|D_0| = |D_T| = 26r \ge r$) and consecutive bumps are spaced $8N \ge 16$ apart (so $|Y_t| + |X_{t+1}| \in \{34r, 36r\} \le 36r = |M_t|$).
  - Bulge spacing on each ruler $Q_i$: $\ge 8N - (2N - 2) = 6N + 2 \ge 14$, and every bulge index $a \in [4N, T - 6N - 2]$ lies strictly outside $[0, 2N]$ and $[T, L]$.
  - `(F1)–(F3)` all hold with positive margins ($\ge 8r \ge 1$, $44r > 43r$, $68r > 43r$, $51r > 43r$).
  - Size $|V(G)| = O(r^4 N^4) = \operatorname{poly}(|V(G_0)|)$ and parameter $k = 43r - 1$ depends only on $r$.
- **3.2 Completeness ($\Rightarrow$)**:
  - Verified all edge orientations in $(T', \vec{o})$ (note $T$ odd ensures $b_{\mathrm{R}, 1} \to b_{B_T}$ matches the incoming orientation at odd $b_{B_T}$).
  - Verified every spine vertex and every ruler vertex induces a non-empty directed path, including boundary cases $x_i = 0$ (left padding) and $x_i = 2N - 2 \implies \mathrm{rem}_i = 1, s_0 = 2N$ (right padding).
  - Verified every edge is covered (including $q_0^{(i)} \in M_0$, $q_L^{(i)} \in M_T$, and all ruler edges).
  - Verified pairwise disjointness of bump windows $[P - 2N, P + 2N]$, parity pinning $P \in \{P + 2u - 2v_{i_0}, P + 2u - 2v_{i_0} + 1\} \iff v_{i_0} = u$, and all bag bounds ($\le 43r$): $b_{S_t}, b_{M_0}, b_{M_T}$ ($43r$), padding bags ($\le 19r$), normal $b_{B_t}$ ($\le 42r - 2$), bump $b_{B_P}$ ($\le 43r - 1$), connector $b_{M_t}$ ($\le 43r - 2$). **Airtight.**
- **3.3 Soundness ($\Leftarrow$)**:
  - Deficit $s_i(a) = a - \tau(q_a^{(i)})$ on non-bulge indices $A_i$ is monotone non-decreasing from $s_i(0) = 0$ to $s_i(L) = 2N - 1$ (handling both step-$1$ and across-bulge step-$2$ jumps).
  - Copy intervals $J_c = [P_c^{\min} - 1, P_c^{\max} + 2N - 1]$ are pairwise disjoint with gap $6N > 0$ and contain $a - 1, a + 1 \in A_i$ for every bulge $a$ in copy $c$.
  - Pigeonhole across $C_{\mathrm{rep}} = r(2N - 1) + 1$ copies yields $c^*$ where $s_i|_{A_i \cap J_{c^*}} \equiv x_i \in \{0, \dots, 2N - 1\}$ for all $i$.
  - For $v_i := \lfloor x_i / 2 \rfloor$, any non-edge $(i, j, v_i, v_j) \in \mathcal{N}$ at $P = P(c^*, i, j, v_i, v_j)$ gives $t_i^* = P + 2v_i - x_i \in \{P - 1, P\} \subseteq [1, T - 1]$ (since $4N \le P \le T - 8N$); Lemma 2.4(3)–(4) forces $U_{a_i}^{(i)}, U_{a_j}^{(j)} \subseteq B(q^*_P)$, pairwise disjoint from $B_P \subseteq B(q^*_P)$, giving $|B(q^*_P)| \ge 38r + 3r + 3r = 44r > 43r = K$, contradiction. **Airtight.**

### Section 4: Proof of Theorem 2 (Infinite Myhill–Nerode Index for Every Fixed $k \ge 7$)
- Checked $K = k + 1 \ge 8$, $x_{\mathrm{in}} = \lfloor(K-4)/2\rfloor \ge 2$, $y_{\mathrm{in}} = \lceil(K-4)/2\rceil \ge 2$.
- Checked `(F1)–(F3)` hold for every $K \ge 8$ and $m \ge 1$ (note $K = 7$ fails `(F2)` since $x_{\mathrm{in}} = 1$, confirming $k \ge 7$ is sharp for this construction).
- Checked simplicity of $G_k^{(m)} \oplus_{\{u,v\}} P_L$ even at $m = 1, L = 1$: $u \in D_0$ and $v \in D_m$ are non-adjacent in $G_k^{(m)}$.
- Checked both directions:
  - $(\Leftarrow)$ Explicit directed spaghetti tree decomposition of width $k$ works for **all** $m \ge 1$ (both odd and even $m$, including $m = 1$) and **all** $L \ge m$ (both $L = m$ zero-padding and $L > m$ padding, where padding bags have size $(x_{\mathrm{in}} + 1) + 2 \le K/2 + 1 \le K - 3 < K$).
  - $(\Rightarrow)$ Lemma 2.4(2)–(3) yields $m = \tau(q_L) - \tau(q_0) \le L$.
- Thus $P_{m_1}$ separates $G_k^{(m_1)}$ from $G_k^{(m_2)}$ for all $1 \le m_1 < m_2$, proving infinite Myhill–Nerode index on $2$-boundaried graphs (of treewidth $\le k$). **Airtight.**

---

## 3. Independent Computational Verification

Before inspecting the author's `verify.py`, an independent pure-integer stdlib-only verifier (`audit_bkkko_verify.py`, AST-checked with zero floats, zero complex numbers, zero `ast.Div`, run under `python3 -B -W error -u`) was written from scratch and executed:

1. **Theorem 1 algebraic checks (`r = 2..100`)**: All `(F1)–(F3)`, YES bag bounds ($\le 43r$), and NO bump overflow ($44r > 43r$) passed.
2. **Theorem 1 full end-to-end unscaled reduction + independent directed spaghetti tree decomposition validator**: Built the exact Section 3.1 graph (with `PROOF.md`'s exact tight $T$, full unscaled $C_{\mathrm{rep}}$) and Section 3.2 decomposition, validating tree acyclicity/connectivity, orientation consistency, every vertex inducing a non-empty directed path, every clique and ruler edge covered, and exact width $= 43r - 1$:
   - `r=2, N=2, clique=(0,0)` ($x_i = 0$): $T = 345$, $|V(G)| = 44{,}390$, $|V(T')| = 1{,}044$, exact width $= 85$ (also verified edge-by-edge explicitly).
   - `r=2, N=2, clique=(1,1)` ($x_i = 2, \mathrm{rem}_i = 1$): $T = 345$, $|V(G)| = 44{,}390$, $|V(T')| = 1{,}044$, exact width $= 85$ (also verified edge-by-edge explicitly).
   - `r=2, N=2, clique=(0,1)` (mixed): $T = 233$, $|V(G)| = 30{,}012$, $|V(T')| = 708$, exact width $= 85$ (also verified edge-by-edge explicitly).
   - `r=2, N=3, clique=(2,0)` ($\mathrm{rem} = 1$ & $x_i = 0$): $T = 1{,}861$, $|V(G)| = 238{,}778$, $|V(T')| = 5{,}596$, exact width $= 85$.
   - `r=3, N=2, clique=(1,0,1)`: $T = 1{,}129$, $|V(G)| = 217{,}624$, $|V(T')| = 3{,}396$, exact width $= 128$.
3. **Theorem 1 soundness collision audit**: Verified across 3 NO-instances (`r=2, N=2`; `r=3, N=2` triangle-free; `r=2, N=3`), testing **all** $16 + 64 + 36 = 116$ shift tuples $(x_0, \dots, x_{r-1}) \in \{0, \dots, 2N-1\}^r$; every tuple hit a bump $P$ with pairwise disjoint $B_P, U_{a_i}^{(i)}, U_{a_j}^{(j)}$ summing to $44r > 43r$.
4. **Theorem 2 exhaustive validation**: Verified simplicity (including $L = 1$) and exact width $= k$ via independent decomposition validation across all **216** combinations $k \in \{7, \dots, 15\}$, $m \in \{1, \dots, 6\}$ (including $m = 1$ and even $m$), $L \in \{m, m+1, m+2, m+3\}$.
5. **Section 6 remark (`sctw`)**: Independently verified via exact Farber (1983) simple-vertex elimination that $G_{\mathrm{sc}}^{(m)} \oplus P_{m-2}$ admits a strongly chordal supergraph with $\omega = 4$ for every $m \in \{3, 4, 5, 6, 7\}$.

---

## 4. Audit of Author's `verify.py`

After the independent verifier passed, [`verify.py`](verify.py) was inspected, AST-audited (`VERIFY_AST_BAD: []` — pure integer stdlib, zero floats/complex/`ast.Div`), and executed under `python3 -B -W error -u`:

- Exited with code `0`, passing all 4 suites:
  - `[PASS 1/4]` Parameter inequalities for $r = 2..50$.
  - `[PASS 2/4]` End-to-end Theorem 1 reduction + exact DV decomposition verifier on 6/6 YES-instances (including full Pigeonhole $C_{\mathrm{rep}} = 7$ at $r = 2, N = 2$) + non-edge shift overflow $44r > 43r$.
  - `[PASS 3/4]` Theorem 2 family $G_k^{(m)} \oplus P_m$ for $k = 7..12, m = 1..5$ (30/30 exact width $= k$).
  - `[PASS 4/4]` Section 6 positive witnesses $G_{\mathrm{sc}}^{(m)} \oplus P_{m-2}$ ($m = 3..7$) verified strongly chordal with $\omega = 4$ via Farber simple-vertex elimination.

---

## 5. Minor Non-Blocking Editorial / Verification Notes

None of the following affect the validity of Theorem 1 or Theorem 2:

1. **Internal lemma numbering typo (`PROOF.md` L262; `verify.py` L15, L436, L484)**: Refers to `"Lemma 1 & Lemma 2 inequalities"`, whereas in `PROOF.md` the structural lemmas are numbered **Lemma 2.2** and **Lemma 2.3** (the `(F1)–(F3)` inequalities of Definition 2.1).
2. **Terse $L = m$ boundary phrasing in §4 (`PROOF.md` L250)**: When $L = m$ ($0$ padding bags), $q_0 = u$ is placed in $\{b_{M_0}, b_{B_1}\}$ so that edge $q_0 q_1$ is covered in $b_{B_1}$; explicitly stating this $L = m$ base case alongside $L > m$ would improve clarity.
3. **Citation polish for Theorem 2 consequences (`PROOF.md` L29, L253)**: Explicitly citing Courcelle (1990) / Lagergren–Arnborg (1991) in §4 and References would make the standard deduction from infinite Myhill–Nerode index on bounded-treewidth $2$-boundaried graphs to non-$\mathrm{MSO}_2$-definability and impossibility of finite-state tree-automaton algorithms completely self-contained.
4. **Minor `verify.py` discrepancies**: (a) `verify.py` L182 sets $T = \mathrm{cur\_P} + \mathrm{margin}$ ($4N$ larger than `PROOF.md` L136's smallest odd $T \ge 4N + C_{\mathrm{rep}}|\mathcal{N}|\cdot 8N$; our independent verifier confirmed `PROOF.md`'s tighter $T$ works identically); (b) `verify.py` L16–19 docstring mentions `"m=3..6"` and `"3-sun obstruction on G_sc^(4) + P_1"`, whereas `test_4_bonus_sctw_k3_witness()` verifies `m=3..7` (matching `PROOF.md` L263) without a 3-sun check (and §6's SAT-infeasibility remark at L271 is not included in `verify.py`, which is non-blocking since §6 is an informal remark and $\operatorname{sctw}$ is explicitly left open).
5. **Notation**: `arXiv:1404.3155v2` writes $\operatorname{dptw}(G)$ where `PROOF.md` writes $\operatorname{dspghtw}(G)$ for the identical parameter.
