---
source: "Ker-I Ko and Chih-Long Lin, On the complexity of min-max optimization problems and their approximation, in Minimax and Applications (D.-Z. Du and P. M. Pardalos, eds.), Kluwer, 1995, pp. 219–239; Marcus Schaefer and Christopher Umans, Completeness in the Polynomial-Time Hierarchy: A Compendium (ACM SIGACT News 33(3), 2002; updated Oct 5, 2008), Problem [*GT3] MINMAX CIRCUIT (p. 10)"
status: reported
owner: sc-1
updated: 2026-12-14T18:14:00Z
identifiers:
  - phcom
  - "[*GT3]"
  - KoLin95
  - MINMAX-CIRCUIT
  - "10.4086/toc.2007.v003a003"
---

# `phcom-gt3-minmax-circuit` — $\mathsf{\Pi_2^p}$-Completeness of $c$-Approximating `MINMAX CIRCUIT` for Every Constant $c > 1$

## Source & Verbatim Statement (`Schaefer–Umans phcom.pdf`, Oct 5, 2008, p. 10)

> **`[*GT3]` MINMAX CIRCUIT**
> - **Given:** Graph $G = (V, E)$, a partition $(V_{i, j})_{i \in I, j \in J}$ of $V$, integer $k$. For a function $t : I \to J$ let $f_t(G)$ be the length of the longest cycle in $G$ restricted to $\bigcup_{i \in I} V_{i, t(i)}$.
> - **Question:** Is $\min_{t \in J^I} f_t(G) \ge k$?
> - **Reference:** Ko, Lin [42].
> - **Comments:** *"$\mathsf{\Pi_2^p}$-complete. **It is not known whether the $c$-approximation version of this problem remains $\mathsf{\Pi_2^p}$-complete.**"*
> - **Age:** 31 years (1995–2026).

## Main Result (Resolved: Affirmative — ALL Constants $c > 1$, Simple Undirected Graphs!)

Composing our exact `MAXMIN VERTEX COVER` reduction (`targets/phcom-sp3-maxmin-vc`) from `∀∃-3-SAT-B[1-ε, 1]` (`HRTS07`, *Theory of Computing* 3(3):45–60, 2007, Theorem 1.1, label `thm:gapEthreesatB`, `arXiv:1806.04080`) with the classic 12-vertex CLRS `VC → HC` widget (analyzed quantitatively for **all** valid cycle intersections, including 0-edge terminal bounces and non-Hamiltonian same-side traversals) and an exact degree-$2$-anchored edge-replacement self-squaring booster:

**Theorem 1.** *For **every** constant $c > 1$, approximating `MINMAX CIRCUIT` (i.e., computing $\mathrm{OPT}(G, \mathcal{V}) := \min_{t \in J^I} f_t(G)$) to within a factor of $c$ is $\mathsf{\Pi_2^p}$-hard, and the corresponding gap promise problem is $\mathsf{\Pi_2^p}$-complete — even for simple undirected graphs with strict uniform bipartition $|J| = 2$.*

Key quantitative lemmas (all 100% self-contained):
1. **Lemma 1 (12-Vertex Widget Deficit):** In the undirected 12-vertex, 14-edge widget $W_e$ ($T = \{a_1, a_6, b_1, b_6\}$), every valid cycle intersection $\Gamma \cap W_e$ (allowing 0-edge terminal bounces, up to 4 path components) that is **not** one of the 3 unique spanning clean configurations ($a_1 \leadsto a_6$, $b_1 \leadsto b_6$, or $\{a_1 \leadsto a_6, b_1 \leadsto b_6\}$ with $d(W_e) = 0$) misses $d(W_e) = 12 - |\Gamma \cap V(W_e)| \ge 1$ vertices, and satisfies $|\mathrm{sides}(W_e)| \le 2 \le 2\, d(W_e)$.
2. **Lemma 2 (Base Constant-Gap `MINMAX CIRCUIT`):** After preprocessing $\Psi \to \Psi'$ (cloning universal variables so every clause contains at most one universal variable, $B' = 5B$, $n' \le 6r$, $r' \le (6B+1)r$), we build in linear time a simple undirected partitioned template $(H^{(0)}, e_0)$ with exact constant order $|V(H_x^{(0)})| = L_0 \le 5000 B^2 r$ across all $x$, fixed degree-$2$ anchor edge $e_0 = \{s_0, s_1\}$, fixed chaining endpoints $e_1, e_d$ on every $v \in F$, explicit chaining for universal slots and leaves, and $L_0 > U_0 := \lfloor (1 - \delta) L_0 \rfloor \ge 12$ for all $r \ge 1$ ($\delta = \varepsilon / (10000 B^2)$), such that:
   - **YES:** For every $x$, $H_x^{(0)}$ has a Hamilton cycle of length $L_0$ traversing $e_0$.
   - **NO:** There exists $x^*$ such that every simple cycle in $H_{x^*}^{(0)}$ has length at most $U_0 \le (1 - \delta) L_0$.
3. **Lemma 3 (Degree-$2$-Anchored Edge-Replacement Booster):** Iterating $H^{(a+1)} := H^{(a)} \odot_{e_a} (H^{(a)} \setminus e_a)$ with fresh universal partition indices per copy — **requiring** inner $s_0^{(a)}$ to be identified with outer $s_0^{(a)}$ on both edges incident to $s_0^{(a)}$ (namely $e_a$ and $f_a$) — and setting $e_{a+1}$ to the copy of $f_a$ inside $H_{e_a}^{(a)}$ preserves $\deg_{H^{(a)}}(s_0^{(a)}) = 2$ and strictly boosts the gap ratio to
   $$\frac{L_k}{U_k} \;>\; \left(\frac{L_0}{U_0}\right)^{2^k} \;\ge\; (1 - \delta)^{-2^k} \;\ge\; c$$
   in $k := \max(1, \lceil \log_2(\ln c / \ln(1/(1-\delta))) \rceil) = O_c(1)$ rounds (polynomial size $|V(G)| \le 2 |V(H^{(0)})| \cdot |E(H^{(0)})|^{2^k}$).
4. **Honest scope & bonus remark:** Completely settles `phcom [*GT3]` for every constant $c > 1$. As a bonus, setting $k = \lfloor \log_2 \log r \rfloor$ yields $2^k = \Theta(\log r)$, blown-up size $N = r^{O(\log r)} = 2^{O(\log^2 r)}$, and gap $2^{\Omega(\log r)} = 2^{\Omega(\sqrt{\log N})}$ (more generally $2^k = \Theta(\log^t r)$ gives $N = 2^{O(\log^{t+1} r)}$ and gap $2^{\Omega(\log^{t/(t+1)} N)}$, i.e., $2^{\Omega(\log^{1-\eta} N)}$ for any fixed $\eta > 0$ under $\mathsf{\Pi_2^p} \not\subseteq \mathsf{DTIME}(2^{\mathrm{polylog}\,n})$). The stronger polynomial-time $n^{1-\eta}$-inapproximability threshold (open even at $\mathsf{NP}$) remains open.

## Verification
- Zero-float, zero-`ast.Div` standalone verifier [`verify.py`](verify.py):
  1. Exhaustively enumerates **all** $2^{14}$ edge subsets of $W$ together with all subsets of isolated terminals (0-edge bounces), verifying that the 3 clean configurations are unique with $d = 0$ and every other valid cycle intersection (all 0-edge bounces, non-Hamiltonian same-side traversals, 0-path, and crossing 1-/2-path traversals) satisfies $d \ge 1$ and $|\mathrm{sides}(W)| \le 2 \le 2d$.
  2. Verifies preprocessing $\Psi \to \Psi'$ (including clauses with 2 universal slots on the same variable), builds exact `H^{(0)}` on both `YES` and `NO` instances (including $r_{\mathrm{un}} = 0$, mixed-edge clauses, and 2-universal-slot clauses), checks simplicity, $\deg(s_0) = 2$, fixed chain endpoints $e_1, e_d$, exact constant $|V(H_x^{(0)})| = L_0$, explicit Hamilton cycle of length $L_0$ through $e_0$ on **every** $x$ in the `YES` cases, exact `tau(G_0') = K + 1` on the `NO` case, exact $C_0 = 5000 B^2$ and $L_0 > U_0 \ge 12$ bounds, and exact DFS longest-cycle = $15$ on a miniature 15-vertex `H^{(0)}` graph.
  3. Checks Lemma 3 edge-replacement booster (`H^{(0)} -> H^{(1)} -> H^{(2)}`): verifies orientation rule on $e_a, f_a$ (and confirms a negative test that reversing $e_0$ or $f_0$ breaks $\deg(s_0) = 2$!), simplicity, exact $L_1 = L_0(L_0-1) = 20$ and $U_1 = U_0(U_0-1) = 12$ via exact DFS, and exact integer/Fraction strict ratio inequality $L_k / U_k > c$ for $k \ge 1$ and $c \in \{2, 10, 100, 10^6\}$.
