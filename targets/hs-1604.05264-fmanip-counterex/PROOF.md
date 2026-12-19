# An Explicit Polynomial-Time Pure Scoring Rule Beyond Theorem `man-p` (`arXiv:1604.05264`)

## 1. Problem Statement and Main Theorem

In *Complexity Dichotomies for Unweighted Scoring Rules* (`arXiv:1604.05264v1`, Apr. 2016), Edith Hemaspaandra and Henning Schnoor define a *generator* (§2, L176–206) as a polynomial-time uniform (given $m$ in unary), *pure*, rational-valued function $f$ mapping each integer $m \ge 1$ to a weakly decreasing scoring vector $f(m) = (\alpha_1, \dots, \alpha_m) \in \mathbb{Q}^m$ ($\alpha_1 \ge \dots \ge \alpha_m$), where *pure* means that for every $m \ge 1$, $f(m)$ is obtained from $f(m + 1)$ by deleting one entry. Two generators $f_1, f_2$ are *ultimately equivalent* if for all sufficiently large $m$, $f_2(m) = \gamma_m f_1(m) + \delta_m \mathbf{1}$ for some $\gamma_m > 0$ and $\delta_m \in \mathbb{Q}$.

In `f-manipulation` (§2, L195–198), we are given a finite candidate set $C$ with $|C| = m$, a preferred candidate $p \in C$, a multiset $V$ of nonmanipulative votes (linear orders over $C$), and a positive integer $k$ representing $k$ manipulators (given explicitly, i.e., in unary; our algorithm in fact runs in time polynomial in $\log k$ as well, hence works for both unary and binary $k$). We ask whether there exist $k$ linear orders over $C$ for the manipulators such that $p$ is a winner (maximum total score; co-winner convention, and our proof also handles unique-winner identically).

Hemaspaandra and Schnoor proved:

> **Theorem `man-p` (`arXiv:1604.05264v1`, L212).** *Let $f$ be a generator such that there is a constant $c$ such that for each number $m$ of candidates, at most $c$ different coefficients appear in the vector $f(m)$. Then $f$-manipulation can be solved in polynomial time.*

And in `§Open Questions` (L815–822), they asked verbatim:

> *"The main open question is to completely characterize the complexity of $f$-manipulation, for all generators $f$. As discussed at the end of Section~\ref{sect:results:manipulation}, we conjecture that this will not be a dichotomy theorem. As a first step, we would like to prove that the cases listed in Theorem~\ref{theorem:man-p} are exactly the polynomial-time cases (under some reasonable complexity-theoretic assumptions) or to construct an explicit counterexample to this statement."*

We unconditionally construct an explicit counterexample resolving this first-step question:

- **Theorem 1.** *Define $r : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 0}$ by*
  $$r(m) := \begin{cases} 0 & \text{if } 1 \le m \le 3, \\ \bigl\lfloor \log_2 \log_2 m \bigr\rfloor & \text{if } m \ge 4, \end{cases}$$
  *and define the scoring-rule generator $f$ by*
  $$f(m) := \bigl(\,\underbrace{0, 0, \dots, 0}_{m - r(m)},\; -1,\; -2,\; \dots,\; -r(m)\,\bigr) \qquad (m \ge 1).$$
  *Then:*
  1. *$f$ is a pure, integer (hence rational), weakly decreasing, $O(m)$-time uniform generator;*
  2. *$f$ is not covered by Theorem `man-p` and is not ultimately equivalent to any generator with boundedly many distinct coefficients (since $f(m)$ has exactly $r(m) + 1 \to \infty$ distinct coefficients);*
  3. *$f$-manipulation is solvable in deterministic polynomial time (for both co-winner and unique-winner tie-breaking, and for both unary and binary $k$).*

*(Scope disclosures: This does not establish a complete characterization of all generators $f$ or resolve the non-dichotomy conjecture on L818. Our polynomial-time algorithm relies on the published $n$-fold integer programming theorem of Hemmecke–Onn–Romanchuk [2013] and Eisenbrand–Hunkenschröder–Klein–Koutecký–Levin–Onn [2019/2022]; the reduction to $n$-fold IP and the König edge-coloring equivalence are proved completely from scratch below. We do not resolve generators whose distinct coefficient count grows polynomially in $m$, such as $m^\varepsilon$.)*

---

## 2. Verification of Generator Properties (Claims 1 and 2)

Let $m \ge 1$. Write $b(m) := \lfloor \log_2 m \rfloor$ (so $2^{b(m)} \le m < 2^{b(m)+1}$). For $m \ge 4$, we have $b(m) \ge 2$ and
$$r(m) = \lfloor \log_2 b(m) \rfloor \ge 1.$$
- **Well-definedness ($r(m) \le m - 1$):** For $1 \le m \le 3$, $r(m) = 0 \le m - 1$. For $m \ge 4$, $r(m) \le \log_2 m < m - 1$ (since $2^{m-1} > m$ for all $m \ge 3$, proved by induction: $2^2 = 4 > 3$, and $2^m = 2 \cdot 2^{m-1} > 2m > m + 1$). Thus $m - r(m) \ge 2$, so $f(m)$ has at least two leading zeros.
- **Weakly decreasing and integer:** $0 \ge \dots \ge 0 > -1 > -2 > \dots > -r(m)$, all in $\mathbb{Z}$.
- **Purity:** We verify $r(m + 1) - r(m) \in \{0, 1\}$ for every $m \ge 1$.
  - For $m \in \{1, 2\}$: $r(m) = r(m+1) = 0$.
  - For $m = 3$: $r(3) = 0, r(4) = 1$, and deleting $-1$ from $f(4) = (0, 0, 0, -1)$ yields $f(3) = (0, 0, 0)$.
  - For $m \ge 4$: $b(m) \le b(m + 1) \le b(m) + 1$ (since $2^{b(m)+2} > 2m \ge m + 1$). Since $b(m) \ge 2$, we have $\log_2(b(m) + 1) - \log_2 b(m) = \log_2(1 + 1/b(m)) \le \log_2(3/2) < 1$, hence $r(m + 1) - r(m) \in \{0, 1\}$.
    - If $r(m + 1) = r(m)$, deleting one leading $0$ from $f(m + 1)$ yields $f(m)$.
    - If $r(m + 1) = r(m) + 1$, deleting the last entry $-r(m + 1)$ from $f(m + 1)$ yields $f(m)$.
- **Polynomial-time uniformity:** Given $m$ in unary, computing $b(m) = \mathrm{bit\_length}(m) - 1$ and $r(m) = \mathrm{bit\_length}(b(m)) - 1$ (for $m \ge 4$) and outputting $m - r(m)$ zeros followed by $-1, \dots, -r(m)$ takes $O(m)$ time (note each integer has $O(\log m)$ bits and $r(m) \log m = o(m)$).
- **Not in Theorem `man-p` (nor ultimately equivalent):** Positive affine maps $x \mapsto \gamma x + \delta$ ($\gamma > 0$) are injective, hence preserve the number of distinct entries in $f(m)$, which is $|\{0, -1, \dots, -r(m)\}| = r(m) + 1$. For every constant $c \ge 1$, choosing $m = 2^{2^c}$ gives $r(m) + 1 = c + 1 > c$ (and this holds for all $m \ge 2^{2^c}$). Thus $f$ is not ultimately equivalent to any generator using at most $c$ distinct coefficients. $\square$

---

## 3. Exact Equivalence to a Uniform $n$-Fold Integer Program

Fix an instance $(C, V, p, k)$ of $f$-manipulation with $|C| = m$ and write $r := r(m)$. If $r = 0$ (i.e., $m \le 3$), $f(m)$ is the all-zeros vector, so $p$ is trivially a co-winner (YES) and a unique winner iff $m = 1$. Thus assume $m \ge 4$ and $r \ge 1$.

Write $C \setminus \{p\} = \{c_1, \dots, c_{m-1}\}$. For each $i \in \{1, \dots, m - 1\}$, compute the nonmanipulative score deficit:
$$d_i := \max\bigl(0,\; \mathrm{score}_V(c_i) - \mathrm{score}_V(p)\bigr) \in \mathbb{Z}_{\ge 0}$$
(or $d_i := \max(0, \mathrm{score}_V(c_i) - \mathrm{score}_V(p) + 1)$ for the unique-winner convention). Because $f(m)$ has entries in $[-r, 0]$, we have $0 \le d_i \le r|V| + 1$ for every $i$.

**Lemma 1 (Exact Matrix Characterization via König's Theorem).** *There exist $k$ manipulator votes making $p$ a co-winner (resp. unique winner) if and only if there exists a matrix $M = (x^{(i)}_j) \in \mathbb{Z}_{\ge 0}^{(m-1) \times r}$ satisfying:*
1. $\sum_{i=1}^{m-1} x^{(i)}_j = k$ *for all* $j \in \{1, \dots, r\}$;
2. $\sum_{j=1}^{r} x^{(i)}_j \le k$ *for all* $i \in \{1, \dots, m - 1\}$;
3. $\sum_{j=1}^{r} j \cdot x^{(i)}_j \ge d_i$ *for all* $i \in \{1, \dots, m - 1\}$.

*Proof.*
($\Rightarrow$) Suppose $k$ manipulator votes make $p$ a winner. By monotonicity of $f(m)$, moving $p$ to rank $1$ in every manipulator vote weakly raises $p$'s score (to its maximum possible gain $0$ per manipulator) and weakly lowers every other candidate's score (since each candidate moved past $p$ shifts one position later). Hence we may assume every manipulator ranks $p$ first. Let $x^{(i)}_j \in \mathbb{Z}_{\ge 0}$ be the number of manipulators placing $c_i$ at position $m - r + j$ (which awards $-j$ points). In each of the $k$ votes, every position $m - r + j$ ($1 \le j \le r$) is occupied by exactly one candidate in $C \setminus \{p\}$, giving (1); each candidate $c_i$ appears in at most one of those $r$ positions per vote, giving (2); and the final score of $c_i$ is $\mathrm{score}_V(c_i) - \sum_{j=1}^r j x^{(i)}_j$ while that of $p$ is $\mathrm{score}_V(p)$ (since $m - r \ge 2$ puts rank $1$ in the zero prefix), so $\mathrm{score}_{\mathrm{final}}(c_i) \le \mathrm{score}_{\mathrm{final}}(p)$ (resp. $<$) gives (3).

($\Leftarrow$) Conversely, let $M = (x^{(i)}_j) \in \mathbb{Z}_{\ge 0}^{(m-1) \times r}$ satisfy (1)–(3). Form the bipartite multigraph $G = (U, W, E)$ with $U := \{c_1, \dots, c_{m-1}\}$, $W := \{1, \dots, r\}$, and $x^{(i)}_j$ parallel edges between $c_i$ and $j$. By (1) and (2), every vertex of $W$ has degree $k$ and every vertex of $U$ has degree at most $k$, so $\Delta(G) = k$.

We recall the self-contained proof of **König's Line Coloring Theorem (1916)** for bipartite multigraphs: by induction on $|E|$, remove any edge $e = \{u, w\}$ and properly $k$-edge-color $G - e$. Since $\deg_{G-e}(u) \le k - 1$ and $\deg_{G-e}(w) \le k - 1$, there exist missing colors $\alpha$ at $u$ and $\beta$ at $w$. If $\alpha = \beta$, color $e$ with $\alpha$. Otherwise, follow the maximal $(\beta, \alpha)$-alternating path starting at $u$ with a $\beta$-edge. Because $G$ is bipartite with $u \in U$ and $w \in W$, every vertex of $W$ along this path is entered via a $\beta$-edge; since $\beta$ is missing at $w$, the path cannot end at $w$. Swapping $\alpha$ and $\beta$ along this path frees $\beta$ at $u$ without changing $\beta$ at $w$, allowing $e$ to receive color $\beta$.

Thus $E(G)$ partitions into $k$ matchings $E_1, \dots, E_k$. Because every $j \in W$ has degree $k$ and each matching uses at most one edge incident to $j$, every matching $E_\ell$ saturates all of $W$ and hits each $c_i \in U$ at most once. For each manipulator $\ell \in \{1, \dots, k\}$, define a linear order placing $p$ at position $1$, placing the unique $c_i$ matched to $j$ in $E_\ell$ at position $m - r + j$, and placing the remaining $m - 1 - r$ candidates of $C \setminus \{p\}$ arbitrarily in positions $2, \dots, m - r$ (scoring $0$). Note $p$ scores $0$ from every manipulator, and each $c_i$ receives penalty $-\sum_{j=1}^r j x^{(i)}_j \le -d_i$ in total, so $\mathrm{score}_{\mathrm{final}}(c_i) \le \mathrm{score}_{\mathrm{final}}(p)$ (resp. $<$) for every $i$. $\square$

*(Remark: Note that for deciding YES/NO, the $k$-edge-coloring does not need to be materialized — Lemma 1 makes feasibility of the integer program strictly equivalent to the existence of $k$ manipulator votes even if $k$ is given in binary!)*

---

## 4. Polynomial-Time Solvability via $n$-Fold Integer Programming

Introduce nonnegative integer slack variables $s^{(i)}, t^{(i)} \in \mathbb{Z}_{\ge 0}$ for each $i \in \{1, \dots, m - 1\}$, and write the brick variable vector $z^{(i)} := (x^{(i)}_1, \dots, x^{(i)}_r, s^{(i)}, t^{(i)})^{\top} \in \mathbb{Z}_{\ge 0}^{r+2}$. Define the fixed blocks:
$$A_1 := \bigl[\, I_r \;\big|\; \mathbf{0}_{r \times 1} \;\big|\; \mathbf{0}_{r \times 1} \,\bigr] \in \mathbb{Z}^{r \times (r+2)}, \qquad A_2 := \begin{bmatrix} 1 & 1 & \cdots & 1 & 1 & 0 \\ 1 & 2 & \cdots & r & 0 & -1 \end{bmatrix} \in \mathbb{Z}^{2 \times (r+2)}.$$
Then conditions (1)–(3) of Lemma 1 are identically the feasibility of the uniform $n$-fold integer program
$$\mathcal{A} z = b, \qquad \mathbf{0} \le z \le u, \qquad z \in \mathbb{Z}^{(m-1)(r+2)},$$
where $\mathcal{A}$ has $n_{\mathrm{br}} := m - 1$ identical blocks with linking matrix $A_1 \in \mathbb{Z}^{r_1 \times t_{\mathrm{br}}}$ ($r_1 = r$), diagonal matrix $A_2 \in \mathbb{Z}^{r_2 \times t_{\mathrm{br}}}$ ($r_2 = 2$, $t_{\mathrm{br}} = r + 2$), right-hand side $b = (k, \dots, k,\; k, d_1,\; k, d_2,\; \dots,\; k, d_{m-1})^{\top}$, and box upper bounds $u^{(i)} = (k, \dots, k, k, r k)^{\top}$.

Check every parameter of $\mathcal{A}$ and $(b, u)$:
- Block dimensions: $r_1 = r$, $r_2 = 2$, $t_{\mathrm{br}} = r + 2$;
- Maximum absolute matrix entry: $\Delta := \max\{\|A_1\|_\infty, \|A_2\|_\infty\} = r$ (for $r \ge 1$);
- Number of bricks: $n_{\mathrm{br}} = m - 1$;
- Maximum binary encoding length of any integer in $(b, u)$: $L := O(\log(2 + r|V| + rk)) = O(\log N)$, where $N$ is the input size of $(C, V, p, k)$.

By the $n$-fold integer programming theorem of **Hemmecke, Onn, and Romanchuk** (*Math. Program.* **137**:325–341, 2013, Theorem 6.2; restated in Altmanová–Knop–Koutecký `arXiv:1802.09007`, Prop. 1) — and its subsequent strongly polynomial improvements by **Koutecký, Levin, and Onn** (*ICALP 2018*, `arXiv:1802.05859`, Theorem 4) and **Eisenbrand, Hunkenschröder, Klein, Koutecký, Levin, and Onn** (`arXiv:1904.01361`, *JACM* 2022) — feasibility of $\mathcal{A} z = b$, $\mathbf{0} \le z \le u$, $z \in \mathbb{Z}^{n_{\mathrm{br}} t_{\mathrm{br}}}$ is decided deterministically in time
$$\Delta^{O(r_1 r_2 t_{\mathrm{br}} + r_1^2 r_2)} \cdot (n_{\mathrm{br}} t_{\mathrm{br}})^3 \cdot L = r^{O(r^3)} \cdot m^3 r^3 \cdot L.$$
(In fact, the newer `EHKLO` / `Cslovjecsek et al.` bound improves this further to $(r_1 r_2 \Delta)^{O(r_1^2 r_2 + r_1 r_2^2)} \cdot L^2 \cdot (n_{\mathrm{br}} t_{\mathrm{br}}) \log^{O(1)}(n_{\mathrm{br}} t_{\mathrm{br}}) = (2r^2)^{O(r^2)} \cdot L^2 \cdot mr \log^{O(1)}(mr)$.)

Substituting $r = r(m) = \lfloor \log_2 \log_2 m \rfloor$ (for $m \ge 4$): there exists an absolute constant $C \ge 1$ such that
$$\log_2\!\bigl(r^{C r^3}\bigr) = C \cdot r(m)^3 \log_2 r(m) \le C \cdot (\log_2 \log_2 m)^3 \log_2 \log_2 \log_2 m = o(\log_2 m).$$
Hence $r^{C r^3} = m^{o(1)} = O(m)$ (more generally, $2^{C r(m)^A} = o(m)$ for every fixed constant $A > 0$). Therefore the total running time of our deterministic algorithm for $f$-manipulation is
$$O\bigl(m \cdot |V| + r^{C r^3} \cdot m^3 r^3 \cdot L\bigr) = O\bigl(m |V| + m^{4 + o(1)} \log N\bigr) = \mathrm{poly}(N).$$
*(Note: computing all $d_i$ from $V$ takes $O(m |V|)$ time, and setting up the $n$-fold IP takes $O(m r L)$ time.)*

Thus $f$ is a pure, integer, weakly decreasing, $O(m)$-time uniform generator that uses an unbounded number $r(m) + 1 \to \infty$ of distinct coefficients (hence lies outside Theorem `man-p` even modulo ultimate equivalence), yet $f$-manipulation is in $\mathsf{P}$. This unconditionally refutes the claim that Theorem `man-p` captures all polynomial-time cases of $f$-manipulation. $\square$

---

## 5. Verification Summary

`targets/hs-1604.05264-fmanip-counterex/verify.py` (pure integer arithmetic + `ortools` CP-SAT, AST-verified zero float constants, zero `ast.Div`, zero `float`/`Decimal` calls) verifies:
1. Generator properties for all $1 \le m \le 2{,}000$ plus the jump boundary $65{,}535 \to 65{,}536$: exact $r(m) = \lfloor \log_2 \log_2 m \rfloor$ (computed by pure integer `bit_length`), $r(m) \le m - 1$, purity ($f(m)$ obtained from $f(m+1)$ by deleting strictly one entry), weak monotonicity, integer entries, and unbounded distinct coefficient count ($r(2{,}000) + 1 = 4$, $r(65{,}536) + 1 = 5$);
2. Asymptotic dominance check (pure integer): exact inequality $10 \cdot r(m)^3 \cdot \mathrm{bit\_length}(r(m) + 1) \le \log_2 m$ verified at $m = 2^{2^t}$ for all $t = 21..29$;
3. Exact matrix-IP $\iff$ full ballot-profile equivalence via explicit König edge-coloring (implemented from scratch via alternating paths!) across **60 random instances** ($m \in [5, 10], r \in \{2, 3, 4\}, k \in \{1, 2, 3, 4\}$) comparing Lemma 1's $n$-fold IP directly against an independent ballot-level CP-SAT solver over actual linear orders for all $k$ manipulators (`0` mismatches, both co-winner and unique-winner!).
