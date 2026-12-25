# Proof: The 1-Round Lift-and-Project Integrality Gap on Watson's CGK Instances Is at Least $5/3 - o(1)$

## 1. Question and Main Theorem

In *Chicago Journal of Theoretical Computer Science* **2014, Article 1** (`doi:10.4086/cjtcs.2014.001`), Section 4 (Open Problems, p. 18), Thomas Watson asks:

> *"Also, is the integrality gap lower bound of 3/2 (after one round) tight for the instance we use to prove Theorem 1.1?"*

**Answer: No.** On the exact family of weighted directed graphs $L_{k,r}$ (from Charikar, Goemans, and Karloff [8], used by Watson in §2.1 to prove Theorem 1.1), the integrality gap after one round of the Lovász–Schrijver $N$ procedure (which coincides with one round of the Sherali–Adams procedure, Watson §1.1.1 p. 5) applied to the balanced standard relaxation $\mathrm{AT}_{\mathrm{bal}}(K_n)$ is at least $5/3 - o(1) > 3/2$.

**Theorem 1.** *For all integers $k \ge 2$ and $r \ge 3$, the uniform vector $x \in \mathbb{R}^{E_{k,r}}$ with $x_e = 3/5$ for every $e \in E_{k,r}$ lies in $N(\mathrm{AT}_{\mathrm{bal}}(L_{k,r}))$. Extending $x$ by $0$ on $E(K_n) \setminus E_{k,r}$ yields $\hat{x} \in N(\mathrm{AT}_{\mathrm{bal}}(K_n))$ satisfying*
$$d \cdot \hat{x} = \frac{3}{5}\bigl(2k(r+1) - 2\bigr)r^{k-1} < \frac{6}{5} k(r+1)r^{k-1},$$
*where $d$ is the shortest-path distance metric on $K_n = (V_{k,r}, E)$ induced by the edge weights of $L_{k,r}$. Consequently, by Watson Lemma 2.1 ($\min_{x \in \mathrm{AT}^{\mathrm{int}}(K_n)} d \cdot x \ge (2k-1)(r-1)r^{k-1}$ for $k \ge 2, r \ge 3$),*
$$\frac{\min_{x \in \mathrm{AT}^{\mathrm{int}}(K_n)} d \cdot x}{\min_{x \in N(\mathrm{AT}_{\mathrm{bal}}(K_n))} d \cdot x} \ge \frac{5}{3} \cdot \frac{(k - \frac{1}{2})(r - 1)}{k(r + 1)} \xrightarrow{k,r \to \infty} \frac{5}{3}.$$
*In particular, for every $k \ge 24$ and $r \ge 24$, this ratio strictly exceeds $3/2$ (at $k = r = 24$, it is at least $5405/3594 > 5391/3594 = 3/2$).*

*(Remark: Even for $k = 2, r = 3$, this improves Watson's fractional value from $2/3$ to $3/5$, and Cheriyan–Gao–Georgiou–Singla [10] / `arXiv:1405.0945v1` likewise assign $y_e = 2/3$ at round $t = 1$ on $L_{k,r}$. The protection matrix below does not follow Watson's binary frame pattern: it uses five off-diagonal values $\{1/5, 3/10, 2/5, 1/2, 3/5\}$ rather than $\{1/3, 1/2\}$.)*

---

## 2. Exact Parametrization of $G_{m,r}$ and $L_{k,r}$

Fix integers $k \ge 2$ and $r \ge 3$. We recall Watson's §2.1 construction with explicit indexing:

- **$G_{1,r}$:** vertices $v_0, v_1, \dots, v_{r+1}$ with source $s = v_0$ and sink $t = v_{r+1}$. It has $2(r+1)$ level-$1$ edges of weight $1$:
  - forward edges $f_p = (v_p, v_{p+1})$ with direction $d = +1$ and position $p \in \{0, \dots, r\}$;
  - backward edges $b_p = (v_{p+1}, v_p)$ with direction $d = -1$ and position $p \in \{0, \dots, r\}$.
- **$G_{m,r}$ ($2 \le m \le k-1$):** $r$ vertex-disjoint copies $D_0, \dots, D_{r-1}$ of $G_{m-1,r}$ (with terminals $s_{D_c}, t_{D_c}$), plus new source $s$ and sink $t$, and $2(r+1)$ level-$m$ edges of weight $r^{m-1}$:
  - forward edges $f_p = (a_p, a_{p+1})$ ($d = +1$, position $p \in \{0, \dots, r\}$), where $a_0 = s$, $a_{c+1} = s_{D_c}$ ($0 \le c \le r-1$), and $a_{r+1} = t$;
  - backward edges $b_p = (w_{p+1}, w_p)$ ($d = -1$, position $p \in \{0, \dots, r\}$), where $w_0 = s$, $w_{c+1} = t_{D_c}$ ($0 \le c \le r-1$), and $w_{r+1} = t$.
- **$L_{k,r} = (V_{k,r}, E_{k,r})$:** form $G_{k,r}$ with subcopies $D_0, \dots, D_{r-1}$ of $G_{k-1,r}$, remove $s$ and $t$ (deleting $f_0, f_r, b_0, b_r$), and add the two wrap-around level-$k$ edges of weight $r^{k-1}$:
  - $f_r = (s_{D_{r-1}}, s_{D_0})$ ($d = +1$, position $p = r$);
  - $b_r = (t_{D_0}, t_{D_{r-1}})$ ($d = -1$, position $p = r$).
  The remaining level-$k$ edges are $f_p = (s_{D_{p-1}}, s_{D_p})$ ($d = +1$, position $p$) and $b_p = (t_{D_p}, t_{D_{p-1}})$ ($d = -1$, position $p$) for $p \in \{1, \dots, r-1\}$.

Every vertex $v \in V_{k,r}$ has $\deg^+(v) = \deg^-(v) = 2$:
- if $v$ is an internal vertex of a copy of $G_{1,r}$, both incoming and both outgoing edges are at level $1$ (one forward, one backward);
- if $v = s_{D_c}$ (or $t_{D_c}$) for a copy $D_c$ of $G_{m-1,r}$ ($2 \le m \le k$), it has one incoming and one outgoing edge at level $m-1$ (from inside $D_c$, opposite directions), and one incoming and one outgoing edge at level $m$ (same direction: $+1$ at $s_{D_c}$, $-1$ at $t_{D_c}$).

For every edge $e = (u_e, v_e) \in E_{k,r}$ we record:
- its **level** $\ell_e \in \{1, \dots, k\}$;
- its **enclosing copy** $C_e$ (the copy of $G_{\ell_e, r}$ introducing $e$, or $L_{k,r}$ when $\ell_e = k$);
- its **direction** $d_e \in \{+1, -1\}$ and **position** $p_e \in \{0, \dots, r\}$ (for $\ell_e = k$, $p_e \in \{1, \dots, r\}$);
- if $\ell_e < k$, its **parent copy** $A_e$ (the copy of $G_{\ell_e+1, r}$ containing $C_e$, or $L_{k,r}$ when $\ell_e = k-1$) and the **copy index** $c_e \in \{0, \dots, r-1\}$ such that $C_e$ is the $c_e$-th subcopy $D_{c_e}$ of $A_e$.

We call an edge $e$ with $\ell_e < k$ **inner** if either
- $\ell_e = k - 1$, or
- $\ell_e \le k - 2$ and ($d_e = +1, c_e < r-1$) or ($d_e = -1, c_e > 0$);

and **outer** otherwise (i.e., $\ell_e \le k-2$ and either ($d_e = +1, c_e = r-1$) or ($d_e = -1, c_e = 0$)).

Note that when $e$ is inner, its **neighbor copy** $C_{\mathrm{nbr}}(e)$ is the subcopy $D_{c'}$ of $A_e$ with $c' = (c_e + d_e) \bmod r$ (where for $\ell_e \le k-2$, $0 \le c_e + d_e \le r-1$, so no wrap-around occurs). Note also that for any copy $D_c$ inside a parent $A$ of level $m \in \{2, \dots, k\}$ and any level-$m$ edge $j$ of $A$:
- $u_j = s_{D_c}$ iff $j = f_{c+1}$ (with $d_j = +1$);
- $v_j = t_{D_c}$ iff $j = b_{c+1}$ (with $d_j = -1$);
- $u_j = t_{D_c}$ iff $j = b_{\bar{c}}$ (with $d_j = -1$), where $\bar{c} = r$ if $m = k$ and $c = 0$, and $\bar{c} = c$ otherwise;
- $v_j = s_{D_c}$ iff $j = f_{\bar{c}}$ (with $d_j = +1$).

(Note: $c + 1 \in \{1, \dots, r\}$ and $\bar{c} \in \{0, \dots, r-1\}$ for $m < k$ or $\{1, \dots, r\}$ for $m = k$, and for $m = k$ we have $c + 1 \ne \bar{c}$ because $r \ge 3$.)

### Graph-and-Label Automorphism $\phi$
Define the bijection $\phi : V_{k,r} \to V_{k,r}$ recursively on every copy $B$ of $G_{m,r}$ ($m < k$): swap the terminals $s_B \leftrightarrow t_B$, reverse the order of subcopies $D_c \mapsto D_{r-1-c}$ (for $m \ge 2$), and map $v_p \mapsto v_{r+1-p}$ (for $m = 1$). On $L_{k,r}$, map subcopy $D_c \mapsto D_{r-1-c}$ and apply $\phi$ inside each subcopy. Then $\phi$ is a digraph automorphism of $L_{k,r}$ preserving levels, enclosing copies (up to $\phi$), parent copies (up to $\phi$), and inner/outer status, while mapping:
- $d_e \mapsto -d_e$;
- $c_e \mapsto r - 1 - c_e$ (for $\ell_e < k$);
- $p_e \mapsto r - p_e$ (for $\ell_e < k$); for $\ell_e = k$, $f_p \leftrightarrow b_{r-p}$ for $1 \le p \le r-1$ and $f_r \leftrightarrow b_r$ (so $p_e \ne p_j \iff p_{\phi(e)} \ne p_{\phi(j)}$ for all level-$k$ edges!).
- $s_D \leftrightarrow t_{\phi(D)}$.

---

## 3. Definition of the Protection Matrix $X = \frac{1}{10} M$

Index rows and columns of the $(|E_{k,r}| + 1) \times (|E_{k,r}| + 1)$ integer matrix $M$ by $\{0\} \cup E_{k,r}$. Set
$$M_{0,0} = 10, \qquad M_{0,e} = M_{e,0} = M_{e,e} = 6 \quad (\forall e \in E_{k,r}).$$
For distinct $i, j \in E_{k,r}$, assuming $\ell_i \le \ell_j$ (and setting $M_{j,i} = M_{i,j}$ when $\ell_i > \ell_j$), define:

1. **Same copy, level $k$** ($\ell_i = \ell_j = k$):
   $$M_{i,j} = \begin{cases} 2 & \text{if } d_i \ne d_j \text{ and } p_i \ne p_j, \\ 4 & \text{otherwise.} \end{cases}$$
2. **Same level $< k$** ($\ell_i = \ell_j < k$):
   - If $C_i = C_j$:
     $$M_{i,j} = \begin{cases} 2 & \text{if } d_i \ne d_j \text{ and } p_i \ne p_j, \\ 4 & \text{otherwise.} \end{cases}$$
   - Else if $A_i = A_j$:
     $$M_{i,j} = \begin{cases} 5 & \text{if } i \text{ is inner, } d_i \ne d_j, \text{ and } c_j \equiv c_i + d_i \pmod r, \\ 3 & \text{otherwise.} \end{cases}$$
   - Else ($A_i \ne A_j$): $M_{i,j} = 3$.
3. **Adjacent levels** ($\ell_j = \ell_i + 1$):
   - If $C_j = A_i$:
     $$M_{i,j} = \begin{cases} 2 & \text{if } \bigl(d_i = +1 \text{ and } (u_j = s_{C_i} \text{ or } v_j = t_{C_i})\bigr) \text{ or } \bigl(d_i = -1 \text{ and } (u_j = t_{C_i} \text{ or } v_j = s_{C_i})\bigr), \\ 4 & \text{otherwise.} \end{cases}$$
   - Else ($C_j \ne A_i$): $M_{i,j} = 3$.
4. **Distant levels** ($\ell_j \ge \ell_i + 2$): $M_{i,j} = 4$.

Set $X = \frac{1}{10} M$. Then $X_0 = \mathrm{diag}(X) = (1, x)$ with $x_e = \frac{6}{10} = \frac{3}{5}$ for all $e \in E_{k,r}$, and $M$ is clearly invariant under the automorphism $\phi$ from §2 (i.e., $M_{\phi(i), \phi(j)} = M_{i,j}$ for all $i, j \in E_{k,r}$).

---

## 4. Verification of Symmetry and Entry Bounds

**Symmetry.** For $\ell_i \ne \ell_j$, $M_{j,i} = M_{i,j}$ holds by definition. For $\ell_i = \ell_j$, Cases 1, 2a ($C_i = C_j$), and 2c ($A_i \ne A_j$) are manifestly symmetric in $(i, j)$. For Case 2b ($\ell_i = \ell_j < k$, $C_i \ne C_j$, $A_i = A_j$), suppose the condition for $M_{i,j} = 5$ holds: $i$ is inner, $d_j = -d_i$, and $c_j \equiv c_i + d_i \pmod r$.
- Then $c_i \equiv c_j - d_i = c_j + d_j \pmod r$.
- We check that $j$ is also inner:
  - If $\ell_i = \ell_j = k-1$, every level-$(k-1)$ edge is inner by definition.
  - If $\ell_i = \ell_j \le k-2$ and $d_i = +1$, then $0 \le c_i < r-1$, so $c_j = c_i + 1 \in \{1, \dots, r-1\}$, hence $c_j > 0$ with $d_j = -1$, so $j$ is inner.
  - If $\ell_i = \ell_j \le k-2$ and $d_i = -1$, then $0 < c_i \le r-1$, so $c_j = c_i - 1 \in \{0, \dots, r-2\}$, hence $c_j < r-1$ with $d_j = +1$, so $j$ is inner.
Thus the condition holds with $i$ and $j$ swapped, so $M_{i,j} = M_{j,i}$ for all $i, j$.

**Membership in $[0, 1]$ after scaling.** Fix $e \in E_{k,r}$, and define the two integer vectors $w, \bar{w} \in \mathbb{Z}^{E_{k,r}}$ by
$$w(f) = M_{e,f}, \qquad \bar{w}(f) = 6 - M_{e,f} \qquad (\forall f \in E_{k,r}).$$
Since $(X_e)_0 = \frac{6}{10}$ and $(X_0 - X_e)_0 = \frac{4}{10}$, proving $X_e, X_0 - X_e \in \mathrm{cone}(\mathrm{AT}_{\mathrm{bal}}(L_{k,r}))$ is equivalent to proving:
- (B1) $0 \le w(f) \le 6$ and $0 \le \bar{w}(f) \le 4$ for all $f \in E_{k,r}$;
- (B2) $w(\delta^+(v)) = w(\delta^-(v))$ and $\bar{w}(\delta^+(v)) = \bar{w}(\delta^-(v))$ for all $v \in V_{k,r}$;
- (B3) $w(\delta^+(S)) \ge 6$ and $\bar{w}(\delta^+(S)) \ge 4$ for all $\emptyset \subsetneq S \subsetneq V_{k,r}$.
(The incoming-cut constraints $w(\delta^-(S)) \ge 6$ and $\bar{w}(\delta^-(S)) \ge 4$ follow automatically from (B2) and (B3), since balance gives $w(\delta^+(S)) = w(\delta^-(S))$ and $\bar{w}(\delta^+(S)) = \bar{w}(\delta^-(S))$.)

Condition (B1) holds immediately because $M_{e,f} \in \{2, 3, 4, 5, 6\}$ for every $f \in E_{k,r}$, so $w(f) \in [2, 6] \subseteq [0, 6]$ and $\bar{w}(f) = 6 - M_{e,f} \in [0, 4]$.

Because $\phi$ is an automorphism of $L_{k,r}$ preserving $M$ and negating directions, we assume **without loss of generality that $d_e = +1$** for the proofs of (B2) and (B3). Write $\ell = \ell_e$, $p = p_e$, $C = C_e$, and (if $\ell < k$) $A = A_e$, $c = c_e$.

---

## 5. Verification of Vertex Balance (B2)

Since every vertex has $\deg^+(v) = \deg^-(v) = 2$, balance of $\bar{w} = 6 - w$ follows immediately from balance of $w$: $\bar{w}(\delta^+(v)) - \bar{w}(\delta^-(v)) = 2 \cdot 6 - w(\delta^+(v)) - (2 \cdot 6 - w(\delta^-(v))) = -(w(\delta^+(v)) - w(\delta^-(v)))$. So it suffices to verify $w(\delta^+(v)) = w(\delta^-(v))$ at every $v \in V_{k,r}$.

For any vertex $v$ that is a terminal of a copy of $G_{m-1,r}$ ($m \ge 2$), split $\Delta(v) := w(\delta^+(v)) - w(\delta^-(v))$ into $\Delta_{\mathrm{lo}}(v)$ (contribution of its two level-$(m-1)$ incident edges) and $\Delta_{\mathrm{hi}}(v)$ (contribution of its two level-$m$ incident edges).

1. **All vertices whose incident edges all belong to a single (level, direction)-uniform set** (i.e., internal vertices of any copy of $G_{1,r}$ other than $C$; terminals of any copy $B$ whose level-$m$ and level-$(m-1)$ edges are each constant per direction): $\Delta_{\mathrm{lo}}(v) = 0$ and $\Delta_{\mathrm{hi}}(v) = 0$. This covers every vertex outside $C$ and (when $\ell < k$ and $e$ is inner) $C_{\mathrm{nbr}}$, except $s_C, t_C, s_{C_{\mathrm{nbr}}}, t_{C_{\mathrm{nbr}}}$, and (when $\ell \le k-2, e$ outer) $t_A$.
   - *Check subcopies $D_j \subset C$ (when $\ell \ge 2$):* at any internal vertex of $D_j$, every level-$(\ell-1)$ forward edge has the same weight ($2$ if $u_e = s_{D_j}$, and $4$ if $v_e = s_{D_j}$ or $u_e, v_e \notin \{s_{D_j}, t_{D_j}\}$), every level-$(\ell-1)$ backward edge has the same weight ($2$ if $v_e = s_{D_j}$, and $4$ if $u_e = s_{D_j}$ or $u_e, v_e \notin \{s_{D_j}, t_{D_j}\}$), and every edge of level $\le \ell - 2$ has weight $4$. Thus every vertex in $V(D_j) \setminus \{s_{D_j}, t_{D_j}\}$ has $\Delta(v) = 0$.
   - *Check subcopies $D'_j \subset C_{\mathrm{nbr}}$ (when $\ell \ge 2$, $e$ inner):* every level-$(\ell-1)$ edge has weight $3$ and every edge of level $\le \ell - 2$ has weight $4$. Thus every vertex in $V(D'_j) \setminus \{s_{D'_j}, t_{D'_j}\}$ has $\Delta(v) = 0$.

2. **Non-terminal vertices of $C$** (i.e., $s_{D_j}, t_{D_j}$ for $\ell \ge 2$, or $v_1, \dots, v_r$ for $\ell = 1$):
   - *For $s_{D_j}$ ($0 \le j \le r-1$, $\ell \ge 2$):* its level-$\ell$ edges are $f_j$ (in) and $f_{j+1}$ (out) (with $f_0$ replaced by $f_r$ when $\ell = k, j = 0$); its level-$(\ell-1)$ edges inside $D_j$ are $f'_0$ (out, $d=+1$, $p'=0$) and $b'_0$ (in, $d=-1$, $p'=0$).
     - If $u_e = s_{D_j}$ (i.e., $e = f_{j+1}$): $w(f_{j+1}) = 6$, $w(f_j) = 4$ (since $f_j \ne e$), so $\Delta_{\mathrm{hi}} = +2$; inside $D_j$, $w(f'_0) = 2$, $w(b'_0) = 4$, so $\Delta_{\mathrm{lo}} = -2$. Total $\Delta = 0$.
     - If $v_e = s_{D_j}$ (i.e., $e = f_j$, or $\ell=k, j=0, e=f_r$): $w(e) = 6$, other level-$\ell$ edge is $4$, so $\Delta_{\mathrm{hi}} = -2$; inside $D_j$, since $v_e = s_{D_j}$ matches Rule 3 for $d' = -1$, $w(f'_0) = 4$, $w(b'_0) = 2$, so $\Delta_{\mathrm{lo}} = +2$. Total $\Delta = 0$.
     - Otherwise ($u_e, v_e \ne s_{D_j}$): both level-$\ell$ edges are $4$ ($\Delta_{\mathrm{hi}} = 0$); both level-$(\ell-1)$ edges are $4$ ($\Delta_{\mathrm{lo}} = 0$). Total $\Delta = 0$.
   - *For $t_{D_j}$ ($0 \le j \le r-1$, $\ell \ge 2$):* its level-$\ell$ edges are $b_{j+1}$ (in) and $b_j$ (out) (with $b_0$ replaced by $b_r$ when $\ell = k, j = 0$); its level-$(\ell-1)$ edges inside $D_j$ are $f'_r$ (in, $d=+1$, $p'=r$) and $b'_r$ (out, $d=-1$, $p'=r$).
     - If $u_e = s_{D_j}$ (i.e., $p = j+1$): $b_{j+1} = b_p$ has $w = 4$, other level-$\ell$ edge has $w = 2$ (since $p \ne j$ and if $\ell=k, j=0$ then $p=1 \ne r$), so $\Delta_{\mathrm{hi}} = 2 - 4 = -2$; inside $D_j$, $w(f'_r) = 2$, $w(b'_r) = 4$, so $\Delta_{\mathrm{lo}} = 4 - 2 = +2$. Total $\Delta = 0$.
     - If $v_e = s_{D_j}$ (i.e., $p = j$, or $\ell=k, j=0, p=r$): outgoing level-$\ell$ edge is $b_p$ ($w = 4$), incoming is $b_{j+1}$ ($w = 2$, since $j+1 \ne p$), so $\Delta_{\mathrm{hi}} = 4 - 2 = +2$; inside $D_j$, $w(f'_r) = 4$, $w(b'_r) = 2$, so $\Delta_{\mathrm{lo}} = 2 - 4 = -2$. Total $\Delta = 0$.
     - Otherwise: both level-$\ell$ edges are $2$ ($\Delta_{\mathrm{hi}} = 0$); both level-$(\ell-1)$ edges are $4$ ($\Delta_{\mathrm{lo}} = 0$). Total $\Delta = 0$.
   - *For $v_j$ ($1 \le j \le r$, $\ell = 1$):* edges are $f_{j-1}$ (in), $f_j$ (out), $b_j$ (in), $b_{j-1}$ (out).
     - If $p = j$: $w(f_{j-1}) = 4, w(f_j) = 6, w(b_j) = 4, w(b_{j-1}) = 2$; $\Delta = (6+2)-(4+4) = 0$.
     - If $p = j-1$: $w(f_{j-1}) = 6, w(f_j) = 4, w(b_j) = 2, w(b_{j-1}) = 4$; $\Delta = (4+4)-(6+2) = 0$.
     - Otherwise: $w(f_{j-1}) = w(f_j) = 4, w(b_j) = w(b_{j-1}) = 2$; $\Delta = 0$.

3. **Terminals $s_C, t_C$ (when $\ell < k$):**
   - *At $s_C$:* inside $C$, out is $f_0$ ($d=+1, p'=0$) and in is $b_0$ ($d=-1, p'=0$). If $p = 0$ then $e = f_0$, so $w(f_0) = 6, w(b_0) = 4$; if $p > 0$ then $w(f_0) = 4, w(b_0) = 2$. In both cases $\Delta_{\mathrm{lo}}(s_C) = +2$. Outside $C$ (level $\ell+1$ in $A$): incoming is $f_{\bar{c}}$ ($w = 4$) and outgoing is $f_{c+1}$ ($w = 2$), so $\Delta_{\mathrm{hi}}(s_C) = -2$. Total $\Delta(s_C) = 0$.
   - *At $t_C$:* inside $C$, in is $f_r$ ($d=+1, p'=r$) and out is $b_r$ ($d=-1, p'=r$). If $p = r$ then $e = f_r$, so $w(f_r) = 6, w(b_r) = 4$; if $p < r$ then $w(f_r) = 4, w(b_r) = 2$. In both cases $\Delta_{\mathrm{lo}}(t_C) = -2$. Outside $C$ (level $\ell+1$ in $A$): incoming is $b_{c+1}$ ($w = 2$) and outgoing is $b_{\bar{c}}$ ($w = 4$), so $\Delta_{\mathrm{hi}}(t_C) = +2$. Total $\Delta(t_C) = 0$.

4. **Terminals $s_{C_{\mathrm{nbr}}}, t_{C_{\mathrm{nbr}}}$ (when $\ell < k$ and $e$ is inner, with $c' = (c+1) \bmod r$):**
   - *At $s_{C_{\mathrm{nbr}}}$:* inside $C_{\mathrm{nbr}}$, out is $f'_0$ ($d=+1$, so $w=3$) and in is $b'_0$ ($d=-1 \ne d_e$, $c' \equiv c+1 \pmod r$, $e$ inner, so $w=5$). Thus $\Delta_{\mathrm{lo}} = 3 - 5 = -2$. Outside (level $\ell+1$ in $A$): incoming is $f_{c+1}$ ($u = s_C$, so $w=2$) and outgoing is $f_{c'+1}$ (neither $u = s_C$ nor $v = t_C$, since $c' \ne c$ and $c' + 1 \ne \bar{c}$ as $r \ge 3$, so $w=4$). Thus $\Delta_{\mathrm{hi}} = 4 - 2 = +2$. Total $\Delta = 0$.
   - *At $t_{C_{\mathrm{nbr}}}$:* inside $C_{\mathrm{nbr}}$, in is $f'_r$ ($d=+1, w=3$) and out is $b'_r$ ($d=-1, w=5$). Thus $\Delta_{\mathrm{lo}} = +2$. Outside (level $\ell+1$ in $A$): incoming is $b_{c'+1}$ ($w=4$) and outgoing is $b_{c+1}$ ($v = t_C$, so $w=2$). Thus $\Delta_{\mathrm{hi}} = -2$. Total $\Delta = 0$.

5. **Terminals $s_A, t_A$ (when $\ell \le k-2$):** Both level-$(\ell+2)$ edges incident to $s_A$ and to $t_A$ have weight $4$.
   - *At $s_A$:* its level-$(\ell+1)$ edges are $f_0$ (out) and $b_0$ (in). Since $d_e = +1$, $u_j = s_C$ requires $j = f_{c+1}$ (and $c+1 \ge 1$) and $v_j = t_C$ requires $j = b_{c+1}$ (and $c+1 \ge 1$). So $w(f_0) = w(b_0) = 4$, giving $\Delta(s_A) = 0$.
   - *At $t_A$:* its level-$(\ell+1)$ edges are $f_r$ (in) and $b_r$ (out). If $e$ is outer ($c = r-1$), then $f_r = f_{c+1}$ and $b_r = b_{c+1}$ both have $w = 2$; if $e$ is inner ($c < r-1$), both have $w = 4$. In either case $\Delta_{\mathrm{lo}}(t_A) = 0$ and $\Delta_{\mathrm{hi}}(t_A) = 0$.

Thus (B2) holds at every vertex of $V_{k,r}$.

---

## 6. Verification of All Cut Bounds (B3)

Recall $d_e = +1$, $\ell = \ell_e$, $p = p_e$, $C = C_e$, and (when $\ell < k$) $A = A_e$, $c = c_e$. Because $w$ and $\bar{w}$ are balanced, we have $w(\delta^+(S)) = w(\delta^-(S))$ and $\bar{w}(\delta^+(S)) = \bar{w}(\delta^-(S))$ for every $S \subseteq V_{k,r}$, and also $w(\delta^+(S)) = w(\delta^+(V_{k,r} \setminus S))$ (and similarly for $\bar{w}$).

### 6.1 Subcopy-Contraction Lemma

For any copy $B$ of $G_{m,r}$ ($m \ge 1$) and any nonnegative edge weight $\alpha$ on $E(B)$, say that $(B, \alpha)$ has **cut profile $(\sigma^+, \sigma^-, \tau)$** if for every $\emptyset \subsetneq T \subsetneq V(B)$:
- if $s_B \in T, t_B \notin T$, then $\alpha(\delta_B^+(T)) \ge \sigma^+$ and $\alpha(\delta_B^-(T)) \ge \sigma^-$;
- if $t_B \in T, s_B \notin T$, then $\alpha(\delta_B^+(T)) \ge \sigma^-$ and $\alpha(\delta_B^-(T)) \ge \sigma^+$;
- if $|T \cap \{s_B, t_B\}| \in \{0, 2\}$, then $\alpha(\delta_B^+(T)) \ge \tau$ and $\alpha(\delta_B^-(T)) \ge \tau$.

**Lemma 2 (Subcopy Cut Profile).** *Let $B$ be a copy of $G_{m,r}$ ($m \ge 1$) with nonnegative edge weights $\alpha$ such that every forward level-$m$ edge of $B$ has weight $\ge \gamma_+$ and every backward level-$m$ edge of $B$ has weight $\ge \gamma_-$.*
1. *If $m = 1$, then $(B, \alpha)$ has cut profile $(\gamma_+, \gamma_-, \gamma_+ + \gamma_-)$.*
2. *If $m \ge 2$ and every subcopy $D_j$ ($0 \le j \le r-1$) of $B$ has cut profile $(\sigma, \sigma, \tau)$, then $(B, \alpha)$ has cut profile $(\gamma_+, \gamma_-, \min\{\tau, \gamma_+ + \gamma_-, \gamma_+ + \sigma, \gamma_- + \sigma\})$.*

*Proof.* For any separating cut with $s_B \in T, t_B \notin T$, the forward path $s_B \to t_B$ contains an edge leaving $T$ (weight $\ge \gamma_+$) and the backward path $t_B \to s_B$ contains an edge entering $T$ (weight $\ge \gamma_-$); the case $t_B \in T, s_B \notin T$ is symmetric.

Now let $|T \cap \{s_B, t_B\}| \in \{0, 2\}$ with $\emptyset \subsetneq T \subsetneq V(B)$. Replacing $T$ by $V(B) \setminus T$ swaps $\delta_B^+$ and $\delta_B^-$, so it suffices to lower-bound both $\alpha(\delta_B^+(T))$ and $\alpha(\delta_B^-(T))$ when $s_B, t_B \notin T$ and $T \ne \emptyset$.
- If $m = 1$, then $T$ is a nonempty subset of $\{v_1, \dots, v_r\}$. Both the forward path $v_0 \to \dots \to v_{r+1}$ and the backward path $v_{r+1} \to \dots \to v_0$ enter and leave $T$, so $\alpha(\delta_B^+(T)), \alpha(\delta_B^-(T)) \ge \gamma_+ + \gamma_-$.
- If $m \ge 2$, let $S_T = \{j : s_{D_j} \in T\}$ and $R_T = \{j : t_{D_j} \in T\}$.
  - If $S_T = R_T = \emptyset$, then $T$ intersects some $D_j$ in a nonempty subset of $V(D_j) \setminus \{s_{D_j}, t_{D_j}\}$, giving $\alpha(\delta_B^\pm(T)) \ge \alpha(\delta_{D_j}^\pm(T \cap V(D_j))) \ge \tau$.
  - If $S_T \ne \emptyset$ and $R_T \ne \emptyset$, both the forward path (since $s_B, t_B \notin T$) and the backward path enter and leave $T$, giving $\alpha(\delta_B^\pm(T)) \ge \gamma_+ + \gamma_-$.
  - If $S_T \ne \emptyset$ and $R_T = \emptyset$, the forward path enters and leaves $T$ (giving $\ge \gamma_+$ in both $\delta_B^+$ and $\delta_B^-$), and for any $j \in S_T$ the subcopy $D_j$ is separated (giving $\ge \sigma$ in both $\delta_B^+$ and $\delta_B^-$), so $\alpha(\delta_B^\pm(T)) \ge \gamma_+ + \sigma$.
  - If $R_T \ne \emptyset$ and $S_T = \emptyset$, symmetrically $\alpha(\delta_B^\pm(T)) \ge \gamma_- + \sigma$. $\square$

Applying Lemma 2 inductively yields the exact cut profiles $(\sigma^+, \sigma^-, \tau)$ for every copy $B$ of $G_{m,r}$ not containing $C$ (and for subcopies of $C$):

| Copy $B$ (with top level $m$) | Condition | Profile under $w$ | Profile under $\bar{w}$ |
|---|---|---|---|
| Far copy | $m \le \ell - 2$ (all edges $w=4, \bar{w}=2$) | $(4, 4, 8)$ | $(2, 2, 4)$ |
| $D_u \subset C$ | $m = \ell - 1$, $u_e = s_{D_u}$ ($w: \gamma_+=2,\gamma_-=4$; $\bar{w}: 4,2$) | $(2, 4, 6)$ | $(4, 2, 4)$ |
| $D_v \subset C$ | $m = \ell - 1$, $v_e = s_{D_v}$ ($w: \gamma_+=4,\gamma_-=2$; $\bar{w}: 2,4$) | $(4, 2, 6)$ | $(2, 4, 4)$ |
| Other $D_j \subset C$ | $m = \ell - 1$, $u_e, v_e \notin \{s_{D_j}, t_{D_j}\}$ ($w: 4,4$; $\bar{w}: 2,2$) | $(4, 4, 8)$ | $(2, 2, 4)$ |
| Level-$(\ell-1)$ outside $C$ | $m = \ell - 1$, $B \not\subset C$ ($w,\bar{w}: 3,3$; subcopies far) | $(3, 3, 6)$ | $(3, 3, 4)$ |
| Level-$\ell$ other | $m = \ell$, $B \notin \{C, C_{\mathrm{nbr}}\}$ ($w,\bar{w}: 3,3$) | $(3, 3, 6)$ | $(3, 3, 4)$ |
| Neighbor copy $C_{\mathrm{nbr}}$ | $m = \ell$, $e$ inner ($w: 3,5$; $\bar{w}: 3,1$) | $(3, 5, 6)$ | $(3, 1, 4)$ |
| Level-$(\ell+1)$ other | $m = \ell + 1$, $B \ne A$ ($w,\bar{w}: 3,3$) | $(3, 3, 6)$ | $(3, 3, 4)$ |
| High copy not containing $C$ | $m \ge \ell + 2$, $C \not\subset B$ (all edges $w=4, \bar{w}=2$) | $(4, 4, 6)$ | $(2, 2, 4)$ |

*(Every row is checked straight from Lemma 2: e.g. for $C_{\mathrm{nbr}}$ under $\bar{w}$, $\min\{4, 3+1, 3+3, 1+3\} = 4$; for $D_u$ under $w$, $\min\{8, 2+4, 2+4, 4+4\} = 6$; for $D_u$ under $\bar{w}$, $\min\{4, 4+2, 4+2, 2+2\} = 4$; for $D_v$, $\gamma_+$ and $\gamma_-$ simply swap; for row 9 at $m = \ell+2$, subcopies are row 8 so $\tau_w = \min\{6, 4+4, 4+3, 4+3\} = 6$ and $\tau_{\bar{w}} = \min\{4, 2+2, 2+3, 2+3\} = 4$, and for $m \ge \ell+3$ induction preserves $(4, 4, 6)$ and $(2, 2, 4)$. Also for any subcopy $B$ of $L_{k,r}$ with $m = \ell+1$ when $\ell \le k-2$, $C \subset B \implies B = A$.)*

### 6.2 Checking Every Proper Nonempty Cut $S \subsetneq V_{k,r}$

Fix any $\emptyset \subsetneq S \subsetneq V_{k,r}$. Let $T = S \cap V(C)$. We split into three exhaustive cases.

#### Case 1: $\emptyset \subsetneq T \subsetneq V(C)$, and either $\ell = k$ or $T$ does not separate $s_C, t_C$.

If $\ell < k$, by replacing $S$ with $V_{k,r} \setminus S$ if necessary (which preserves $w(\delta^+(S))$ and $\bar{w}(\delta^+(S))$ by balance), assume $s_C, t_C \notin T$. (If $\ell = k$, then $C = L_{k,r}$ and $T = S$.) Recall the top-level edges of $C$:
- $w(f_p) = 6, \bar{w}(f_p) = 0$; $w(f_q) = 4, \bar{w}(f_q) = 2$ for $q \ne p$;
- $w(b_p) = 4, \bar{w}(b_p) = 2$; $w(b_q) = 2, \bar{w}(b_q) = 4$ for $q \ne p$.

If $\ell = 1$, then $T$ is a nonempty subset of $\{v_1, \dots, v_r\}$; one forward edge $f_q$ and one backward edge $b_{q'}$ leave $T$. Clearly $w(f_q) + w(b_{q'}) \ge 4 + 2 = 6$. For $\bar{w}$, if $f_q \ne f_p$ then $\bar{w}(f_q) + \bar{w}(b_{q'}) \ge 2 + 2 = 4$; if $f_q = f_p = (v_p, v_{p+1})$ then $v_p \in T, v_{p+1} \notin T$, so the backward edge leaving $T$ must satisfy $q' \ne p$ (since $b_p = (v_{p+1}, v_p)$ has tail outside $T$), giving $\bar{w}(b_{q'}) = 4$ and hence $\bar{w}(\delta_C^+(T)) \ge 0 + 4 = 4$.

Now assume $\ell \ge 2$, and set $S_T = \{j : s_{D_j} \in T\}$, $R_T = \{j : t_{D_j} \in T\}$. Note that $D_u$ exists iff $p \ge 1$ (with $u_e = s_{D_{p-1}}$), and $D_v$ exists iff $p \le r-1$ or $\ell = k$ (with $v_e = s_{D_{p \bmod r}}$); when both exist, $D_u \ne D_v$ because $r \ge 3$.

- **1a. $S_T = R_T = \emptyset$ (or, for $\ell = k$, $S_T = R_T = \{0,\dots,r-1\}$):** Complementing $T$ in the latter case, $T$ intersects some subcopy $D_j$ strictly internally ($|T \cap \{s_{D_j}, t_{D_j}\}| \in \{0, 2\}$). By the table in §6.1, every subcopy $D_j$ has $\tau \ge 6$ under $w$ and $\tau \ge 4$ under $\bar{w}$. Thus $w(\delta_C^+(T)) \ge 6$ and $\bar{w}(\delta_C^+(T)) \ge 4$.
- **1b. $S_T \ne \emptyset$ and $R_T \ne \emptyset$ (and, if $\ell = k$, both $S_T, R_T \subsetneq \{0,\dots,r-1\}$):** Because $s_C, t_C \notin T$ when $\ell < k$, some forward edge $f_q$ leaves $T$ ($1 \le q \le r$, with $f_r = (s_{D_{r-1}}, t_C)$ if $S_T = \{0,\dots,r-1\}$; or $1 \le q \le r$ if $\ell = k$) and some backward edge $b_{q'}$ leaves $T$ ($0 \le q' \le r-1$, with $b_0 = (t_{D_0}, s_C)$ if $R_T = \{0,\dots,r-1\}$; or $1 \le q' \le r$ if $\ell = k$). Then $w(\delta_C^+(T)) \ge w(f_q) + w(b_{q'}) \ge 4 + 2 = 6$. For $\bar{w}$, we get $\bar{w}(f_q) + \bar{w}(b_{q'}) \ge 4$ unless $f_q = f_p$ and $b_{q'} = b_p$ (forcing $1 \le p \le r-1$ when $\ell < k$, or $1 \le p \le r$ when $\ell = k$, so in both cases $D_u, D_v$ both exist, with $s_{D_u} \in T, s_{D_v} \notin T, t_{D_v} \in T, t_{D_u} \notin T$). In that case $D_u$ is separated $s \to t$ ($\bar{w} \ge 4$) and $D_v$ is separated $t \to s$ ($\bar{w} \ge 4$), so $\bar{w}(\delta_C^+(T)) \ge 0 + 2 + 4 + 4 = 10 \ge 4$. (In particular, when $\ell < k$ and $S_T = R_T = \{0,\dots,r-1\}$, we have $f_r$ and $b_0$ leaving $T$, and $r \ne 0$ prevents $f_r = f_p, b_0 = b_p$.)
- **1c. $S_T \ne \emptyset$ (with $S_T \subsetneq \{0,\dots,r-1\}$ if $\ell = k$) and $R_T = \emptyset$ (or, for $\ell = k$, $R_T = \{0,\dots,r-1\}$):** By complementing $T$ when $\ell = k$ and $R_T = \{0,\dots,r-1\}$ (which swaps $S_T$ and $R_T$ into Case 1d below), assume $R_T = \emptyset$. Because $s_C, t_C \notin T$ when $\ell < k$, some forward edge $f_q$ leaves $T$ ($1 \le q \le r$, with $f_r = (s_{D_{r-1}}, t_C)$ if $S_T = \{0,\dots,r-1\}$), and every $D_j$ with $j \in S_T$ is separated $s \to t$.
  - Under $w$: $w(f_q) \ge 4$ and $w(\delta_{D_j}^+(T)) \ge 2$ (from the table), so $w(\delta_C^+(T)) \ge 4 + 2 = 6$.
  - Under $\bar{w}$: if $f_q \ne f_p$, then $\bar{w}(f_q) = 2$ and $\bar{w}(\delta_{D_j}^+(T)) \ge 2$, giving $\ge 4$. If $f_q = f_p$, then $p = q \ge 1$ so $D_u = D_{p-1}$ exists (including $D_u = D_{r-1}$ when $q = r = p$) and $s_{D_u} \in T$, giving $\bar{w}(\delta_{D_u}^+(T)) \ge 4$, hence $\bar{w}(\delta_C^+(T)) \ge 0 + 4 = 4$.
- **1d. $R_T \ne \emptyset$ (with $R_T \subsetneq \{0,\dots,r-1\}$ if $\ell = k$) and $S_T = \emptyset$ (or, for $\ell = k$, $S_T = \{0,\dots,r-1\}$):** Replacing $T$ by $V(C) \setminus T$ if $\ell = k$ and $S_T = \{0,\dots,r-1\}$ puts us in Case 1c, so assume $S_T = \emptyset$. Because $s_C, t_C \notin T$ when $\ell < k$, some backward edge $b_{q'}$ leaves $T$ ($0 \le q' \le r-1$, with $b_0 = (t_{D_0}, s_C)$ if $R_T = \{0,\dots,r-1\}$), and every $D_j$ with $j \in R_T$ is separated $t \to s$.
  - Under $\bar{w}$: if $b_{q'} \ne b_p$, then $\bar{w}(b_{q'}) = 4$ already suffices. If $b_{q'} = b_p$, then $p = q'$ implies $D_v = D_{p \bmod r}$ exists (including $D_v = D_0$ when $\ell < k$ and $q' = 0 = p$) and $t_{D_v} \in T$, so $\bar{w}(\delta_{D_v}^+(T)) \ge 4$, giving $\bar{w}(\delta_C^+(T)) \ge 2 + 4 = 6 \ge 4$.
  - Under $w$: if $b_{q'} = b_p$, then $w(b_p) = 4$ and $t_{D_v} \in T$ gives $w(\delta_{D_v}^+(T)) \ge 2$, total $\ge 6$. If $b_{q'} \ne b_p$ and some $j \in R_T$ has $D_j \ne D_v$ (which automatically holds if $D_v$ does not exist, i.e. $\ell < k, p = r$), then $w(b_{q'}) = 2$ and $w(\delta_{D_j}^+(T)) \ge 4$, total $\ge 6$. Finally, if $D_v$ exists and $R_T = \{p \bmod r\}$, then the outgoing backward edge $b_p$ from $t_{D_v}$ goes either to $s_C \notin T$ (when $\ell < k, p = 0$) or to $t_{D_u} \notin T$ (when $D_u$ exists, since $D_u \ne D_v$), so $b_p$ itself leaves $T$ and contributes $w(b_p) = 4$, giving $4 + 2 = 6$!
- **1e. (Only $\ell = k$) $S_T = \{0,\dots,r-1\}, R_T = \emptyset$ (or vice versa by complement):** All $r$ subcopies $D_0, \dots, D_{r-1}$ are separated $s \to t$. Since $r \ge 3$:
  - $w(\delta_C^+(T)) \ge 2 + 4 + 4(r-2) = 4r - 2 \ge 10 \ge 6$;
  - $\bar{w}(\delta_C^+(T)) \ge 4 + 2 + 2(r-2) = 2r + 2 \ge 8 \ge 4$.

This exhausts all $9$ combinations of empty/proper/full for $(S_T, R_T)$ (for both $\ell < k$ and $\ell = k$) in Case 1.

#### Case 2: $\ell < k$, and $T$ separates $s_C$ and $t_C$.

Notice that inside $C$:
- If $s_C \in T, t_C \notin T$, the forward path $s_C \to t_C$ leaves $T$, so $w(\delta_C^+(T)) \ge 4$ and $\bar{w}(\delta_C^+(T)) \ge 0$.
- If $t_C \in T, s_C \notin T$, the backward path $t_C \to s_C$ leaves $T$, so $w(\delta_C^+(T)) \ge 2$ and $\bar{w}(\delta_C^+(T)) \ge 2$.

We check both orientations using the level-$(\ell+1)$ edges incident to $s_C$ and $t_C$ in $A$:

- **2a. $s_C \in S, t_C \notin S$:**
  - If $e$ is **outer** ($c = r-1, \ell \le k-2$): the edges $f_r = (s_C, t_A)$ and $b_r = (t_A, t_C)$ both have $w = 2, \bar{w} = 4$. If $t_A \notin S$ then $f_r \in \delta^+(S)$; if $t_A \in S$ then $b_r \in \delta^+(S)$. In either case $w(\delta^+(S)) \ge 4 + 2 = 6$ and $\bar{w}(\delta^+(S)) \ge 0 + 4 = 4$.
  - If $e$ is **inner** ($c' = (c+1) \bmod r$, $C_{\mathrm{nbr}} = D_{c'}$): the edges $f_{c+1} = (s_C, s_{C_{\mathrm{nbr}}})$ and $b_{c+1} = (t_{C_{\mathrm{nbr}}}, t_C)$ both have $w = 2, \bar{w} = 4$.
    - If $s_{C_{\mathrm{nbr}}} \notin S$: $f_{c+1} \in \delta^+(S)$, so $w \ge 4 + 2 = 6$ and $\bar{w} \ge 0 + 4 = 4$.
    - If $s_{C_{\mathrm{nbr}}} \in S$ and $t_{C_{\mathrm{nbr}}} \in S$: $b_{c+1} \in \delta^+(S)$, so $w \ge 4 + 2 = 6$ and $\bar{w} \ge 0 + 4 = 4$.
    - If $s_{C_{\mathrm{nbr}}} \in S$ and $t_{C_{\mathrm{nbr}}} \notin S$: $C_{\mathrm{nbr}}$ is separated $s \to t$, giving $w(\delta_{C_{\mathrm{nbr}}}^+(S)) \ge 3$ and $\bar{w}(\delta_{C_{\mathrm{nbr}}}^+(S)) \ge 3$. Thus $w(\delta^+(S)) \ge 4 + 3 = 7 \ge 6$. For $\bar{w}$, if some level-$(\ell+1)$ edge of $A$ leaves $S$ (each has $\bar{w} \ge 2$), then $\bar{w}(\delta^+(S)) \ge 3 + 2 = 5 \ge 4$. Otherwise, no level-$(\ell+1)$ edge leaves $S$:
      - If $\ell \le k-2$: since $s_{C_{\mathrm{nbr}}} \in S$ and $t_C \notin S$, following the forward path from $s_{C_{\mathrm{nbr}}}$ to $t_A$ forces $t_A \in S$, and following the backward path from $t_A$ to $t_C$ would force $t_C \in S$, a contradiction!
      - If $\ell = k-1$ ($A = L_{k,r}$): no forward or backward level-$k$ edge leaves $S$, so ALL $s_{D_j} \in S$ (since $s_{C_{\mathrm{nbr}}} \in S$) and ALL $t_{D_j} \notin S$ (since $t_C \notin S$). Since $r \ge 3$, there is a subcopy $D_j \notin \{C, C_{\mathrm{nbr}}\}$, which is separated $s \to t$ and gives $\bar{w}(\delta_{D_j}^+(S)) \ge 3$. Thus $\bar{w}(\delta^+(S)) \ge 3 + 3 = 6 \ge 4$.

- **2b. $t_C \in S, s_C \notin S$:**
  - The level-$(\ell+1)$ edges $b_c = (t_C, ?)$ (leaving $t_C$) and $f_c = (?, s_C)$ (entering $s_C$) (with $c$ replaced by $r$ when $\ell = k-1, c = 0$) both have $w = 4, \bar{w} = 2$.
  - If either $b_c$ or $f_c$ leaves $S$, then $w(\delta^+(S)) \ge 2 + 4 = 6$ and $\bar{w}(\delta^+(S)) \ge 2 + 2 = 4$.
  - Otherwise, neither leaves $S$:
    - If $\ell \le k-2$ and $c = 0$: $b_0 = (t_C, s_A)$ forces $s_A \in S$ while $f_0 = (s_A, s_C)$ forces $s_A \notin S$, contradiction.
    - Otherwise, let $c^- = (c-1) \bmod r$ and $D^- = D_{c^-}$ ($D^- \notin \{C, C_{\mathrm{nbr}}\}$ since $r \ge 3$). Then $b_c$ forces $t_{D^-} \in S$ and $f_c$ forces $s_{D^-} \notin S$, so $D^-$ is separated $t \to s$, giving $w(\delta_{D^-}^+(S)) \ge 3$ and $\bar{w}(\delta_{D^-}^+(S)) \ge 3$. Immediately $\bar{w}(\delta^+(S)) \ge 2 + 3 = 5 \ge 4$. For $w$: if any level-$(\ell+1)$ edge of $A$ leaves $S$ (each has $w \ge 2$), then $w(\delta^+(S)) \ge 2 + 3 + 2 = 7 \ge 6$. Otherwise, no level-$(\ell+1)$ edge leaves $S$:
      - If $\ell \le k-2$: following the backward path from $t_{D^-} \in S$ to $s_A$ forces $s_A \in S$, and then the forward path $s_A \to s_{D_0} \to \dots \to s_{D_c} = s_C$ must stay in $S$, forcing $s_C \in S$, a contradiction!
      - If $\ell = k-1$ ($A = L_{k,r}$): all $t_{D_j} \in S$ (from $t_{D^-} \in S$) and all $s_{D_j} \notin S$ (from $s_C \notin S$), so $C_{\mathrm{nbr}}$ is separated $t \to s$, giving $w(\delta_{C_{\mathrm{nbr}}}^+(S)) \ge 5$, and hence $w(\delta^+(S)) \ge 2 + 3 + 5 = 10 \ge 6$.

#### Case 3: $\ell < k$, and $S$ does not separate $s_C, t_C$.

By replacing $S$ with $V_{k,r} \setminus S$ if necessary (preserving $w(\delta^+(S))$ and $\bar{w}(\delta^+(S))$), assume $V(C) \cap S = \emptyset$. Thus $s_C, t_C \notin S$.

We split according to whether $S$ cuts across $A$:

- **3a. $\emptyset \subsetneq S \cap V(A) \subsetneq V(A)$, and either $\ell = k-1$ or $S$ does not separate $s_A, t_A$:**
  Define $T_A = S \cap V(A)$ if $\ell = k-1$ or $s_A, t_A \notin S$; if $\ell \le k-2$ and $s_A, t_A \in S$, define $T_A = V(A) \setminus S$ (since all edges outside $A$ incident to $s_A, t_A$ have uniform weight $w = 4, \bar{w} = 2$, the restriction of $w$ and $\bar{w}$ to $E(A)$ is balanced at every vertex of $V(A)$ including $s_A, t_A$, so $w(\delta_A^+(T_A)) = w(\delta_A^+(S \cap V(A)))$ and similarly for $\bar{w}$). In every case, $T_A \ne \emptyset$, $s_C$ and $t_C$ lie on the same side of $T_A$, and (when $\ell \le k-2$) $s_A, t_A \notin T_A$.

  Recall the level-$(\ell+1)$ edges of $A$:
  - if $e$ is inner: $f_{c+1} = (s_C, s_{C_{\mathrm{nbr}}})$ and $b_{c+1} = (t_{C_{\mathrm{nbr}}}, t_C)$ have $(w, \bar{w}) = (2, 4)$; all other top-level edges have $(w, \bar{w}) = (4, 2)$;
  - if $e$ is outer ($c = r-1, \ell \le k-2$): $f_r = (s_C, t_A)$ and $b_r = (t_A, t_C)$ have $(w, \bar{w}) = (2, 4)$; all other top-level edges have $(w, \bar{w}) = (4, 2)$.

  Let $S_A = \{j : s_{D_j} \in T_A\}$ and $R_A = \{j : t_{D_j} \in T_A\}$ over the subcopies $D_0, \dots, D_{r-1}$ of $A$. Note that $c \in S_A \iff c \in R_A$.
  - If $S_A = R_A = \emptyset$ (or $\ell = k-1$ and $S_A = R_A = \{0,\dots,r-1\}$): complementing $T_A$ if needed, $T_A$ cuts strictly inside some subcopy $D_j \ne C$ (since $T_A$ is either disjoint from or contains $V(C)$). By the table in §6.1, both row 6 (level-$\ell$ other) and row 7 ($C_{\mathrm{nbr}}$) subcopies satisfy $\tau \ge 6$ under $w$ and $\tau \ge 4$ under $\bar{w}$. Done!
  - If $S_A \ne \emptyset$ and $R_A \ne \emptyset$ (and, if $\ell = k-1$, both $S_A, R_A \subsetneq \{0,\dots,r-1\}$): because $s_A, t_A \notin T_A$ when $\ell \le k-2$, some forward edge $f_q$ ($1 \le q \le r$, with $f_r = (s_{D_{r-1}}, t_A)$ if $S_A = \{0,\dots,r-1\}$) and some backward edge $b_{q'}$ ($0 \le q' \le r-1$, with $b_0 = (t_{D_0}, s_A)$ if $R_A = \{0,\dots,r-1\}$; or $1 \le q, q' \le r$ if $\ell = k-1$) of $A$ leave $T_A$. Immediately $\bar{w}(\delta_A^+(T_A)) \ge 2 + 2 = 4$. For $w$, we get $w(f_q) + w(b_{q'}) \ge 4 + 2 = 6$ unless $f_q = f_{c+1}$ and $b_{q'} = b_{c+1}$ simultaneously. That is impossible: if $e$ is outer, $b_r = (t_A, t_C)$ has tail $t_A \notin T_A$ so cannot leave $T_A$; if $e$ is inner, $f_{c+1} = (s_C, s_{C_{\mathrm{nbr}}})$ and $b_{c+1} = (t_{C_{\mathrm{nbr}}}, t_C)$ leaving $T_A$ would imply $s_C \in T_A$ and $t_C \notin T_A$, contradicting $c \in S_A \iff c \in R_A$. (In particular, when $\ell \le k-2$, this covers $(\mathrm{full}, \mathrm{full})$, $(\mathrm{full}, \mathrm{proper})$, and $(\mathrm{proper}, \mathrm{full})$.) Done!
  - If $\emptyset \subsetneq S_A \subsetneq \{0,\dots,r-1\}$ and $R_A = \emptyset$ (or $\ell = k-1$ and $R_A = \{0,\dots,r-1\}$, handled by complementing into the next bullet): since $c \in S_A \iff c \in R_A$, we have $c \notin S_A$ and $c \notin R_A$ ($s_C, t_C \notin T_A$). Pick any $j \in S_A$; then $D_j \ne C$ is separated $s \to t$, giving $w(\delta_{D_j}^+(T_A)) \ge 3$ and $\bar{w}(\delta_{D_j}^+(T_A)) \ge 3$. Also some forward edge $f_q$ leaves $T_A$; since $s_C \notin T_A$, we have $f_q \ne f_{c+1}$, so $w(f_q) = 4, \bar{w}(f_q) = 2$. Total: $w \ge 3 + 4 = 7 \ge 6$ and $\bar{w} \ge 3 + 2 = 5 \ge 4$. Done!
  - If $\emptyset \subsetneq R_A \subsetneq \{0,\dots,r-1\}$ and $S_A = \emptyset$ (or $\ell = k-1$ and $S_A = \{0,\dots,r-1\}$, complemented into the previous bullet): again $s_C, t_C \notin T_A$. Some backward edge $b_{q'}$ leaves $T_A$.
    - If $b_{q'} = b_{c+1}$: then $e$ is inner and $t_{C_{\mathrm{nbr}}} \in T_A$, so $C_{\mathrm{nbr}}$ is separated $t \to s$, giving $w \ge 5, \bar{w} \ge 1$; together with $(w(b_{c+1}), \bar{w}(b_{c+1})) = (2, 4)$, total is $w \ge 7 \ge 6$ and $\bar{w} \ge 5 \ge 4$.
    - If $b_{q'} \ne b_{c+1}$: then $(w(b_{q'}), \bar{w}(b_{q'})) = (4, 2)$. Moreover, $c' \notin R_A$ (if $e$ is inner and $t_{C_{\mathrm{nbr}}} \in T_A$, then since $t_C \notin T_A$, $b_{c+1} = (t_{C_{\mathrm{nbr}}}, t_C)$ would leave $T_A$, reducing to the previous line!). Thus any $j \in R_A$ satisfies $D_j \notin \{C, C_{\mathrm{nbr}}\}$ and gives $w(\delta_{D_j}^+(T_A)) \ge 3, \bar{w}(\delta_{D_j}^+(T_A)) \ge 3$. Total: $w \ge 4 + 3 = 7 \ge 6$ and $\bar{w} \ge 2 + 3 = 5 \ge 4$. Done!
  - Finally, for all $\ell < k$, the remaining combinations $(S_A, R_A) = (\{0,\dots,r-1\}, \emptyset)$ and $(\emptyset, \{0,\dots,r-1\})$ are impossible because $c \in S_A \iff c \in R_A$. This exhausts all $9$ combinations of empty/proper/full for $(S_A, R_A)$.

- **3b. $\ell \le k-2$, and $S$ separates $s_Q$ and $t_Q$ for some copy $Q$ of $G_{m,r}$ with $A \subseteq Q$ ($\ell + 1 \le m \le k - 1$):**
  Pick such a copy $Q$ of minimum level $m$, and let $P$ be the parent copy of $Q$ (level $m + 1 \le k$; $P = L_{k,r}$ if $m = k-1$). Note that every top-level edge of $P$ has weight $(w, \bar{w}) = (4, 2)$. Also $Q$ is separated, giving $(w(\delta_Q^+(S)), \bar{w}(\delta_Q^+(S))) \ge (2, 2)$ (from the backward/forward path of $Q$, since every edge of level $\ge \ell + 1$ has $w \ge 2$ and $\bar{w} \ge 2$).
  - If some top-level edge of $P$ leaves $S$, it contributes $(4, 2)$, giving $w(\delta_P^+(S)) \ge 4 + 2 = 6$ and $\bar{w}(\delta_P^+(S)) \ge 2 + 2 = 4$.
  - Otherwise, no top-level edge of $P$ leaves $S$. If $P = G_{m+1,r}$ ($m + 1 < k$), then all $s_{D_j}$ lie on one side of $S$ (same side as $s_P, t_P$) and all $t_{D_j}$ lie on the other side of $S$ (same side as $s_P, t_P$), contradicting that $s_Q$ and $t_Q$ lie on opposite sides of $S$! If $P = L_{k,r}$ ($m = k-1$), then all $s_{D_j}$ lie on one side and all $t_{D_j}$ lie on the other, so all $r \ge 3$ subcopies of $L_{k,r}$ are separated (each giving at least $(2, 2)$ since every edge of level $\ge \ell+1$ has $w, \bar{w} \ge 2$); total is $w, \bar{w} \ge 2r \ge 6 \ge 4$.

- **3c. $\ell \le k-2$, and $S$ does not separate $s_Q, t_Q$ for any copy $Q \supseteq A$ (and $S \cap V(A)$ is either $\emptyset$ or $V(A)$):**
  Since $V(C) \cap S = \emptyset$ and $S \ne \emptyset$, let $B$ be the smallest copy (of level $m \ge \ell + 2$, possibly $B = L_{k,r}$) containing $A$ such that $S \cap V(B) \ne \emptyset$. Notice $S \cap V(B) \subsetneq V(B)$ (since $V(C) \cap S = \emptyset$). If $B \ne L_{k,r}$, by hypothesis $S$ does not separate $s_B, t_B$; replacing $S$ by $V_{k,r} \setminus S$ if necessary, assume $s_B, t_B \notin S$ (while $V(A) \cap S$ is now either $\emptyset$ or $V(A)$). Every top-level edge of $B$ has weight $(w, \bar{w}) = (4, 2)$, and every subcopy $D_j$ of $B$ not containing $A$ has cut profile at least $(3, 3, 6)$ under $w$ and at least $(2, 2, 4)$ under $\bar{w}$ (rows 8 and 9 of §6.1). Moreover, the unique subcopy $D_A$ of $B$ containing $A$ (with $D_A = A$ if $m = \ell+2$) is either completely disjoint from $S$ or completely contained in $S$ (by minimality of $B$ and Case 3c's assumption).
  - If $D_A$ is completely contained in $S$ (only possible when $B \ne L_{k,r}$, after complementing so $s_B, t_B \notin S$): then $s_{D_A}, t_{D_A} \in S$ and $s_B, t_B \notin S$, so both a forward and a backward top-level edge of $B$ leave $S$, giving $w \ge 4 + 4 = 8 \ge 6$ and $\bar{w} \ge 2 + 2 = 4$.
  - If $D_A$ is completely disjoint from $S$: then $S \cap V(B)$ only intersects subcopies $D_j \ne D_A$! By Lemma 2 (with all such subcopies having $\sigma \ge 3, \tau \ge 6$ for $w$ and $\sigma \ge 2, \tau \ge 4$ for $\bar{w}$, and $\gamma_+ = \gamma_- = 4$ for $w$, $\gamma_+ = \gamma_- = 2$ for $\bar{w}$):
    - If $S$ misses all $s_{D_j}, t_{D_j}$: $S$ cuts strictly inside some $D_j \ne D_A$, giving $w \ge 6, \bar{w} \ge 4$.
    - If $S$ hits some $s_{D_j}$ and some $t_{D_{j'}}$: both a forward and a backward top-level edge of $B$ leave $S$ (since $s_B, t_B \notin S$ for $B \ne L_{k,r}$, and $s_{D_A}, t_{D_A} \notin S$ for $B = L_{k,r}$!), giving $w \ge 8, \bar{w} \ge 4$.
    - If $S$ hits some $s_{D_j}$ and misses all $t_{D_j}$ (or vice versa): $D_j \ne D_A$ is separated (giving $w \ge 3, \bar{w} \ge 2$) and a top-level edge of $B$ leaves $S$ (giving $w \ge 4, \bar{w} \ge 2$, since $s_B, t_B \notin S$ or $s_{D_A}, t_{D_A} \notin S$), giving $w \ge 4 + 3 = 7 \ge 6$ and $\bar{w} \ge 2 + 2 = 4$.
    - (And in $B = L_{k,r}$, $S$ cannot contain all $s_{D_j}$ or all $t_{D_j}$, since $s_{D_A}, t_{D_A} \notin S$!)

*(Note: in Case 3c, what if $S \cap V(B) \ne \emptyset$ had $S \cap V(D_A) = \emptyset$ originally, and we did NOT complement, so $s_B, t_B \notin S$? Handled directly. What if $s_B, t_B \in S$ originally and we complemented to $S' = V_{k,r} \setminus S$? Then $s_B, t_B \notin S'$, $V(C) \subseteq S'$ so $V(D_A) \subseteq S'$ because $S$ did not cut $D_A$ — handled by the "completely contained" bullet above!)*

This completes the proof of (B3), and therefore proves $x \in N(\mathrm{AT}_{\mathrm{bal}}(L_{k,r}))$. $\square$

---

## 7. Zero-Padding to $K_n$, Shortest-Path Metric, and Gap Ratio

1. **Zero-padding to $N(\mathrm{AT}_{\mathrm{bal}}(K_n))$:** Let $K_n = (V_{k,r}, E)$ be the complete directed graph on $V_{k,r}$. Extend $x$ to $\hat{x} \in [0, 1]^E$ by setting $\hat{x}_e = 0$ for all $e \in E \setminus E_{k,r}$, and extend the protection matrix $X$ to $\hat{X} \in \mathbb{R}^{(\{0\} \cup E) \times (\{0\} \cup E)}$ by setting $\hat{X}_{i,j} = 0$ whenever $i \in E \setminus E_{k,r}$ or $j \in E \setminus E_{k,r}$. Then:
   - $\hat{X}$ is symmetric and $\hat{X}_0 = \mathrm{diag}(\hat{X}) = (1, \hat{x})$.
   - For $e \in E_{k,r}$, $\hat{X}_e$ and $\hat{X}_0 - \hat{X}_e$ are simply $X_e$ and $X_0 - X_e$ padded with zeros on $E \setminus E_{k,r}$, so they lie in $\mathrm{cone}(\mathrm{AT}_{\mathrm{bal}}(K_n))$ because $X_e, X_0 - X_e \in \mathrm{cone}(\mathrm{AT}_{\mathrm{bal}}(L_{k,r}))$ and adding zero-capacity edges preserves $[0,1]$ bounds, vertex balance, and all cut lower bounds.
   - For $e \in E \setminus E_{k,r}$, $\hat{X}_e = \mathbf{0} \in \mathrm{cone}(\mathrm{AT}_{\mathrm{bal}}(K_n))$ (with $\lambda = 0$), and $\hat{X}_0 - \hat{X}_e = (1, \hat{x})$. Since $\hat{x}$ is the sum of $X_{e_0}$ and $X_0 - X_{e_0}$ (for any $e_0 \in E_{k,r}$, padded with zeros), we have $\hat{x} \in \mathrm{AT}_{\mathrm{bal}}(K_n)$ (as $\mathrm{AT}_{\mathrm{bal}}(K_n)$ is convex and $\hat{X}_{e_0} + (\hat{X}_0 - \hat{X}_{e_0}) = (1, \hat{x})$ with weights $\frac{3}{5} + \frac{2}{5} = 1$).
   Hence $\hat{x} \in N(\mathrm{AT}_{\mathrm{bal}}(K_n))$.

2. **Exact shortest-path costs and total weight of $L_{k,r}$:** Denote the edge weights of $L_{k,r}$ by $\mathrm{wt}(e)$. We claim $d_{u,v} = \mathrm{wt}(e)$ for every edge $e = (u, v) \in E_{k,r}$:
   - First, by induction on $m \ge 1$, every $s_{B}$-to-$t_{B}$ (and $t_B$-to-$s_B$) path inside any copy $B$ of $G_{m,r}$ has weight at least $(r+1)r^{m-1}$: for $m=1$, $r+1$ edges of weight $1$; for $m \ge 2$, any path from $s_B$ to $t_B$ traverses at least $r+1$ edges of weight $r^{m-1}$ (total $(r+1)r^{m-1}$), because shortcutting any subcopy $D_c$ is impossible (the unique level-$m$ edge entering $D_c$ hits $s_{D_c}$ and the unique level-$m$ edge leaving $D_c$ on the forward path leaves $s_{D_c}$, while entering $D_c$ at $s_{D_c}$ and exiting at $t_{D_c}$ only lands on the backward path leading back toward $s_B$!).
   - Now take any edge $e = (u, v) \in E_{k,r}$ at level $m$, and any alternative directed path $\pi$ from $u$ to $v$ in $L_{k,r}$ not using $e$.
     - If $\pi$ uses any edge of level $\ge m+1$, its weight is at least $r^m \ge r^{m-1} = \mathrm{wt}(e)$ (since $r \ge 3$).
     - Otherwise, all edges of $\pi$ lie inside $C_e$ and have level $\le m$. Since $e$ is a top-level edge of $C_e$ from $u$ to $v$:
       - If $m = 1$, $L_{k,r}$ has no other path from $u$ to $v$ inside $C_e$ of length $0$, so $\pi$ uses at least one edge of weight $1 = \mathrm{wt}(e)$.
       - If $m \ge 2$, suppose $e$ is a forward edge (backward is symmetric). Every vertex on the forward path $s_{C_e} \to s_{D_0} \to \dots \to s_{D_{r-1}} \to t_{C_e}$ (or forward cycle when $m = k$) has only one outgoing level-$m$ edge (namely the forward edge) and one outgoing level-$(m-1)$ edge entering its subcopy $D_c$ at $s_{D_c}$. Thus $\pi$ must enter $D_c$ at $s_{D_c}$ and exit $D_c$ at $t_{D_c}$ (since $\pi$ cannot return to $s_{D_c}$ usefully), incurring weight at least $(r+1)r^{m-2} > r^{m-1} = \mathrm{wt}(e)$! (And if $u = s_{C_e}$, $m < k$, $u$ has no outgoing edge of level $\le m$ other than $e$, so $\pi$ must leave $C_e$ via an edge of level $\ge m+1$, weight $\ge r^m > r^{m-1}$.)
   Hence $d_e = \mathrm{wt}(e)$ for every $e \in E_{k,r}$.

   For the total weight, $W(G_{1,r}) = 2(r+1)$, and by induction $W(G_{m,r}) = r W(G_{m-1,r}) + 2(r+1)r^{m-1} = 2m(r+1)r^{m-1}$. Forming $L_{k,r}$ removes the $4$ edges incident to $s, t$ (total weight $4r^{k-1}$) and adds the $2$ wrap-around edges (total weight $2r^{k-1}$), giving
   $$\sum_{e \in E_{k,r}} \mathrm{wt}(e) = \bigl(2k(r+1) - 2\bigr)r^{k-1} < 2k(r+1)r^{k-1}.$$

3. **Integrality gap bound:** Therefore
   $$\min_{y \in N(\mathrm{AT}_{\mathrm{bal}}(K_n))} d \cdot y \le d \cdot \hat{x} = \frac{3}{5}\bigl(2k(r+1) - 2\bigr)r^{k-1} < \frac{6}{5}k(r+1)r^{k-1}.$$
   By Watson Lemma 2.1 (citing [8]), for all $k \ge 2$ and $r \ge 3$,
   $$\min_{y \in \mathrm{AT}^{\mathrm{int}}(K_n)} d \cdot y \ge (2k - 1)(r - 1)r^{k-1}.$$
   Dividing yields
   $$\frac{\min_{y \in \mathrm{AT}^{\mathrm{int}}(K_n)} d \cdot y}{\min_{y \in N(\mathrm{AT}_{\mathrm{bal}}(K_n))} d \cdot y} \ge \frac{5(2k - 1)(r - 1)}{3(2k(r+1) - 2)} > \frac{5}{3}\cdot\frac{(k - \frac{1}{2})(r - 1)}{k(r + 1)} \xrightarrow{k,r \to \infty} \frac{5}{3}.$$
   Since $N(\mathrm{AT}_{\mathrm{bal}}(K_n))$ coincides with one round of Sherali–Adams applied to $\mathrm{AT}_{\mathrm{bal}}(K_n)$ (Watson §1.1.1, p. 5), the $3/2$ integrality gap lower bound after one round is **not tight** on $L_{k,r}$. At $k = r = 24$, $\frac{5(47)(23)}{3(2\cdot 24\cdot 25 - 2)} = \frac{5405}{3594}$, and $2 \cdot 5405 = 10810 > 10782 = 3 \cdot 3594$, so the gap already strictly exceeds $3/2$. $\square$

---

## References
- Thomas Watson, *"Lift-and-Project Integrality Gaps for the Traveling Salesperson Problem"*, *Chicago Journal of Theoretical Computer Science* 2014, Article 1, pp. 1–22 (`doi:10.4086/cjtcs.2014.001`).
- Moses Charikar, Michel Goemans, and Howard Karloff, *"On the integrality ratio for the asymmetric traveling salesman problem"*, *Mathematics of Operations Research* 31(2):245–252, 2006.
- Joseph Cheriyan, Zhihan Gao, Konstantinos Georgiou, and Sahil Singla, *"On integrality ratios for asymmetric TSP in the Sherali-Adams hierarchy"*, *ICALP 2013*, pp. 340–351 / `arXiv:1405.0945v1`.
