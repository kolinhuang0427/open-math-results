# Counterexample to Bridoux–Guillon–Perrot–Sené–Theyssier (2017) Conjecture 1

## Verdict

**DISPROVED.** Conjecture 1 of Bridoux, Guillon, Perrot, Sené, and Theyssier (`arXiv:1702.03101v1`, *TAMC 2017*) is **false** for $n = 7$ and in fact for **every odd integer $n = 2k + 1 \ge 7$**:

$$\forall k \ge 3,\qquad \kappa_{2k+1} \ge k + 1 > k = \left\lfloor \frac{2k + 1}{2} \right\rfloor.$$

In particular, for $n = 7$ ($k = 3$), we construct an explicit Boolean automata network (BAN) $F : \mathbb{B}^7 \to \mathbb{B}^7$ whose $\mathsf{NECC}$ graph under the canonical sequential update schedule $W = (\{0\}, \{1\}, \{2\}, \{3\}, \{4\}, \{5\}, \{6\})$ (as well as under the $4$-block schedule $(\{0,1,2\}, \{3\}, \{4\}, \{5,6\})$) consists of a **$25$-vertex, $143$-edge, $9$-vertex-critical core** plus $103$ isolated vertices, giving

$$\omega(\mathsf{NECC}_{F, W}) = 8, \qquad \chi(\mathsf{NECC}_{F, W}) = 9 > 8 = 2^{\lfloor 7/2 \rfloor}, \qquad \kappa(F, W) = \lceil \log_2 9 \rceil = 4 > 3 = \lfloor 7/2 \rfloor.$$

For every $k \ge 3$ ($n = 2k + 1$), the same explicit construction yields a $(3 \cdot 2^k + 1)$-vertex active core with $\chi(\mathsf{NECC}_{F, W}) = 2^k + 1$ and $\kappa(F, W) = k + 1$, verified by a purely elementary six-step proof and independently checked computationally in [verify.py](verify.py).

---

## 1. Exact Verbatim Statement and Definitions

From `arXiv:1702.03101v1` (`main.tex`, §`section_necc`, lines 325–329):

> **Conjecture 1.** $\forall n \in \mathbb{N},\ \kappa_n \le \lfloor n/2 \rfloor$.

*Source provenance disclosure.* The conference version of record (*TAMC 2017*, LNCS 10185) and the journal version of Bridoux's follow-up (*Theoretical Computer Science* **898**:92–109, 2022) are paywalled and unread; all verbatim statements, notations, and definitions below were verified directly from the open arXiv sources `arXiv:1702.03101v1` (`main.tex`) and `arXiv:1803.00438v1` (`article.tex`, §8 lines 693–697, which reiterates the conjecture as open).

Recall the definitions from `arXiv:1702.03101v1` (`main.tex`, lines 146–309):

1. Let $V = \{0, 1, \dots, n - 1\}$ and $\mathbb{B} = \{0, 1\}$. A Boolean automata network (BAN) of size $n$ is a global update function $F = (f_0, \dots, f_{n-1}) : \mathbb{B}^n \to \mathbb{B}^n$. For $I \subseteq V$, the $I$-update function $F_I : \mathbb{B}^n \to \mathbb{B}^n$ satisfies $F_I(x)_j = f_j(x)$ if $j \in I$ and $F_I(x)_j = x_j$ if $j \notin I$.
2. A block-sequential update schedule is an ordered partition $W = (W_0, \dots, W_{p-1})$ of $V$, with $F^W = F_{W_{p-1}} \circ \dots \circ F_{W_0}$ and $W_{<i} = \bigcup_{t=0}^{i-1} W_t$ for $i \in \{0, \dots, p\}$ ($W_{<0} = \emptyset$, $W_{<p} = V$). Write $W(j)$ for the unique step index $t$ with $j \in W_t$.
3. For $V' = \{0, \dots, n + k - 1\}$, an injection $h : V \to V'$ defines the projection $\varphi_h(z) = (z_{h(j)})_{j \in V}$ and the class $\mathscr{E}_h(W, V')$ of update schedules $W'$ on $V'$ satisfying $W(j) \le W(j') \iff W'(h(j)) \le W'(h(j'))$ for all $j, j' \in V$. One defines $\kappa(F, W)$ as the smallest $k \ge 0$ for which there exist an injection $h : V \to V'$, a schedule $W' \in \mathscr{E}_h(W, V')$, and a BAN $F' : \mathbb{B}^{n+k} \to \mathbb{B}^{n+k}$ with $\varphi_h \circ F'^{W'} = F \circ \varphi_h$; and $\kappa_n = \max_{F, W} \kappa(F, W)$.
4. The $\mathsf{NECC}$ graph $\mathsf{NECC}_{F, W} = (\mathbb{B}^n, E)$ has vertex set $\mathbb{B}^n$ and undirected edge set
   $$E = \bigl\{ \{x, x'\} \subset \mathbb{B}^n : F(x) \neq F(x') \;\land\; \exists\, i \in \{0, \dots, p\},\; F_{W_{<i}}(x) = F_{W_{<i}}(x') \bigr\}.$$
5. By Theorem 1 (`theorem_chro`, `main.tex` lines 306–309), $\kappa(F, W) = \lceil \log_2 \chi(\mathsf{NECC}_{F, W}) \rceil$. For completeness, we reprove the lower bound directly below.

### Self-Contained Simulation Lower Bound (Lemma 1 of `1702.03101`)

**Lemma 1.** *For every BAN $F : \mathbb{B}^n \to \mathbb{B}^n$ and block-sequential schedule $W$, $\kappa(F, W) \ge \lceil \log_2 \chi(\mathsf{NECC}_{F, W}) \rceil$.*

*Proof.* Suppose $h : V \to V' = \{0, \dots, n + k - 1\}$ is injective, $W' = (W'_0, \dots, W'_{p'-1}) \in \mathscr{E}_h(W, V')$, and $F' : \mathbb{B}^{n+k} \to \mathbb{B}^{n+k}$ satisfies $\varphi_h \circ F'^{W'} = F \circ \varphi_h$. Because $W'$ preserves the weak order of $W$, there is a strictly increasing map $\tilde{h} : \{0, \dots, p - 1\} \to \{0, \dots, p' - 1\}$ with $W'(h(j)) = \tilde{h}(W(j))$ for all $j \in V$; set $\tilde{h}(p) := p'$. For each $x \in \mathbb{B}^n$, let $z(x) \in \mathbb{B}^{n+k}$ be the unique configuration satisfying $\varphi_h(z(x)) = x$ and $z(x)_a = 0$ for all $a \in V' \setminus h(V)$, and define the $2^k$-coloring
$$c(x) := \bigl(F'^{W'}(z(x))_a\bigr)_{a \in V' \setminus h(V)} \in \mathbb{B}^k.$$
We verify that $c$ is a proper coloring of $\mathsf{NECC}_{F, W}$. Let $\{x, x'\}$ be an edge of $\mathsf{NECC}_{F, W}$ with $F(x) \neq F(x')$ and $F_{W_{<i}}(x) = F_{W_{<i}}(x')$ for some $i \in \{0, \dots, p\}$, and suppose for contradiction that $c(x) = c(x')$. Set $Z := F'^{W'^{<\tilde{h}(i)}}(z(x))$ and $Z' := F'^{W'^{<\tilde{h}(i)}}(z(x'))$.
- For each $a \in V' \setminus h(V)$, every automaton is updated exactly once during $W'$; if $W'(a) < \tilde{h}(i)$, then $Z_a = F'^{W'}(z(x))_a = c(x)_a = c(x')_a = F'^{W'}(z(x'))_a = Z'_a$, while if $W'(a) \ge \tilde{h}(i)$, then $Z_a = z(x)_a = 0 = z(x')_a = Z'_a$.
- For each $j \in V$, $W'(h(j)) < \tilde{h}(i) \iff W(j) < i \iff j \in W_{<i}$. Since $h(j)$ is updated once and $\varphi_h \circ F'^{W'} = F \circ \varphi_h$, we obtain $Z_{h(j)} = F(x)_j$ if $j \in W_{<i}$ and $Z_{h(j)} = x_j$ otherwise, i.e. $\varphi_h(Z) = F_{W_{<i}}(x) = F_{W_{<i}}(x') = \varphi_h(Z')$.

Hence $Z = Z'$. Applying the remaining deterministic updates $W'_{\tilde{h}(i)}, \dots, W'_{p'-1}$ yields $F'^{W'}(z(x)) = F'^{W'}(z(x'))$, so $F(x) = \varphi_h(F'^{W'}(z(x))) = \varphi_h(F'^{W'}(z(x'))) = F(x')$, contradicting $F(x) \neq F(x')$. Thus $c$ is a proper $2^k$-coloring of $\mathsf{NECC}_{F, W}$, whence $2^k \ge \chi(\mathsf{NECC}_{F, W})$ and $k \ge \lceil \log_2 \chi(\mathsf{NECC}_{F, W}) \rceil$. $\square$

---

## 2. Explicit Counterexample Family for All Odd $n = 2k + 1 \ge 7$

Fix any integer $k \ge 3$, and set $n := 2k + 1$, $K := 2^k$, and $H := 2^{k-1} \ge 4$. Let
$$W := (\{0\}, \{1\}, \dots, \{2k\})$$
be the canonical sequential update schedule on $V = \{0, 1, \dots, 2k\}$, and let
$$W^{(4)} := \bigl(\{0, \dots, k - 1\},\; \{k\},\; \{k + 1\},\; \{k + 2, \dots, 2k\}\bigr)$$
be the coarsened $4$-block schedule.

Decompose every configuration $x \in \mathbb{B}^{2k+1}$ into four blocks according to $W^{(4)}$:
$$x = (a,\, b_0,\, b_1,\, c) \in \mathbb{B}^k \times \mathbb{B} \times \mathbb{B} \times \mathbb{B}^{k-1},$$
where $a = (x_0, \dots, x_{k-1})$, $b_0 = x_k$, $b_1 = x_{k+1}$, and $c = (x_{k+2}, \dots, x_{2k})$. For $m \in \{0, \dots, H - 1\}$, let $\mathrm{bin}_{k-1}(m) \in \mathbb{B}^{k-1}$ denote the $(k - 1)$-bit little-endian binary expansion of $m$ (so $\mathrm{bin}_{k-1}(0) = 0^{k-1}$ and $\mathrm{bin}_{k-1}(H - 1) = 1^{k-1}$). Because $k \ge 3$, we have $H = 2^{k-1} \ge 4$, so $\mathrm{bin}_{k-1}(0), \mathrm{bin}_{k-1}(1), \mathrm{bin}_{k-1}(2), \mathrm{bin}_{k-1}(3)$ are **four pairwise distinct** elements of $\mathbb{B}^{k-1}$.

Define the set of **active configurations** $A = B_0 \sqcup B_1 \sqcup B_2 \sqcup B_3 \subset \mathbb{B}^{2k+1}$ of size $|A| = 3 \cdot 2^k + 1$ by:
- $B_0 := \{(a, 0, 0, 0^{k-1}) : a \in \mathbb{B}^k\}$ (size $2^k$),
- $B_1 := \{(0^k, 1, 0, 0^{k-1})\}$ (size $1$; denote its unique element by $v_0$),
- $B_2 := \{(a, 0, 1, 0^{k-1}) : a \in \mathbb{B}^k\}$ (size $2^k$),
- $B_3 := \{(a, 1, 1, 0^{k-1}) : a \in \mathbb{B}^k\}$ (size $2^k$).

Define the global update function $F^{(k)} : \mathbb{B}^{2k+1} \to \mathbb{B}^{2k+1}$ as follows:
- For every **inactive** configuration $x \in \mathbb{B}^{2k+1} \setminus A$, set
  $$F^{(k)}(x) := (1, 0^{2k}).$$
- For every **active** configuration $x \in A$, set
  $$F^{(k)}(x) := \bigl(0^k,\; p(x),\; q(x),\; r(x)\bigr) \in \mathbb{B}^k \times \mathbb{B} \times \mathbb{B} \times \mathbb{B}^{k-1},$$
  where the triple $(p(x), q(x), r(x))$ is assigned bijectively on each block as follows (identifying $a \in \mathbb{B}^k$ with the integer $t = \sum_{j=0}^{k-1} a_j 2^j \in \{0, \dots, 2^k - 1\}$):
  1. **On $B_0$ ($2^k$ vertices $u_0, \dots, u_{2^k - 1}$):**
     - $u_0 = (0^k, 0, 0, 0^{k-1}) \longmapsto (0, 0, 0^{k-1})$.
     - For $1 \le t \le H$: $u_t \longmapsto (1, 0, \mathrm{bin}_{k-1}(t - 1))$ ($H$ vertices).
     - For $H + 1 \le t \le 2^k - 1$: $u_t \longmapsto (1, 1, \mathrm{bin}_{k-1}(t - H - 1))$ ($H - 1$ vertices).

     Thus $B_0 \setminus \{u_0\}$ maps bijectively onto $S_1 := (\{1\} \times \mathbb{B} \times \mathbb{B}^{k-1}) \setminus \{(1, 1, 1^{k-1})\}$.
  2. **On $B_1$ ($1$ vertex $v_0$):**
     - $v_0 = (0^k, 1, 0, 0^{k-1}) \longmapsto (1, 1, 1^{k-1})$.
  3. **On $B_2$ ($2^k$ vertices $w_0, \dots, w_{2^k - 1}$):**
     - For $0 \le t \le H - 2$: $w_t \longmapsto (0, 0, \mathrm{bin}_{k-1}(t + 1))$ (all $H - 1$ tuples $(0, 0, r)$ with $r \neq 0^{k-1}$).
     - For $H - 1 \le t \le 2^k - 3$: $w_t \longmapsto (1, 1, \mathrm{bin}_{k-1}(t - H + 1))$ (all $H - 1$ tuples $(1, 1, r)$ with $r \neq 1^{k-1}$).
     - $w_{2^k - 2} \longmapsto (0, 1, \mathrm{bin}_{k-1}(0))$ and $w_{2^k - 1} \longmapsto (0, 1, \mathrm{bin}_{k-1}(1))$ ($2$ vertices).
  4. **On $B_3$ ($2^k$ vertices $z_0, \dots, z_{2^k - 1}$):**
     - For $0 \le t \le H - 2$: $z_t \longmapsto (0, 0, \mathrm{bin}_{k-1}(t + 1))$ (all $H - 1$ tuples $(0, 0, r)$ with $r \neq 0^{k-1}$).
     - For $H - 1 \le t \le 2^k - 3$: $z_t \longmapsto (1, 1, \mathrm{bin}_{k-1}(t - H + 1))$ (all $H - 1$ tuples $(1, 1, r)$ with $r \neq 1^{k-1}$).
     - $z_{2^k - 2} \longmapsto (0, 1, \mathrm{bin}_{k-1}(2))$ and $z_{2^k - 1} \longmapsto (0, 1, \mathrm{bin}_{k-1}(3))$ ($2$ vertices).

In each of $B_0$, $B_2$, and $B_3$, the total number of assigned triples is $(H - 1) + (H - 1) + 2 = 2H = 2^k$ (for $B_0$: $1 + H + (H - 1) = 2^k$), and the triples are pairwise distinct within each block.

### Explicit Table for $n = 7$ ($k = 3$, $25$ Active Configurations)

For $k = 3$ ($n = 7$, $K = 8$, $H = 4$), write configurations as 7-bit strings $x_0 x_1 x_2 x_3 x_4 x_5 x_6$ and images as $f_0 f_1 f_2 f_3 f_4 f_5 f_6$. All $103$ configurations not listed below map to `1000000`.

| Block | Vertex | Input $x = a\,b_0\,b_1\,c$ | Output $F^{(3)}(x) = 000\,p\,q\,r$ | Explicit $9$-color |
| :--- | :--- | :--- | :--- | :--- |
| $B_0$ | $u_0$ | `000 0 0 00` | `000 0 0 00` | `0` |
| $B_0$ | $u_1$ | `100 0 0 00` | `000 1 0 00` | `1` |
| $B_0$ | $u_2$ | `010 0 0 00` | `000 1 0 10` | `2` |
| $B_0$ | $u_3$ | `110 0 0 00` | `000 1 0 01` | `3` |
| $B_0$ | $u_4$ | `001 0 0 00` | `000 1 0 11` | `4` |
| $B_0$ | $u_5$ | `101 0 0 00` | `000 1 1 00` | `5` |
| $B_0$ | $u_6$ | `011 0 0 00` | `000 1 1 10` | `6` |
| $B_0$ | $u_7$ | `111 0 0 00` | `000 1 1 01` | `7` |
| $B_1$ | $v_0$ | `000 1 0 00` | `000 1 1 11` | `8` |
| $B_2$ | $w_0$ | `000 0 1 00` | `000 0 0 10` | `1` |
| $B_2$ | $w_1$ | `100 0 1 00` | `000 0 0 01` | `2` |
| $B_2$ | $w_2$ | `010 0 1 00` | `000 0 0 11` | `3` |
| $B_2$ | $w_3$ | `110 0 1 00` | `000 1 1 00` | `0` |
| $B_2$ | $w_4$ | `001 0 1 00` | `000 1 1 10` | `6` |
| $B_2$ | $w_5$ | `101 0 1 00` | `000 1 1 01` | `7` |
| $B_2$ | $w_6$ | `011 0 1 00` | `000 0 1 00` | `4` |
| $B_2$ | $w_7$ | `111 0 1 00` | `000 0 1 10` | `5` |
| $B_3$ | $z_0$ | `000 1 1 00` | `000 0 0 10` | `1` |
| $B_3$ | $z_1$ | `100 1 1 00` | `000 0 0 01` | `2` |
| $B_3$ | $z_2$ | `010 1 1 00` | `000 0 0 11` | `3` |
| $B_3$ | $z_3$ | `110 1 1 00` | `000 1 1 00` | `4` |
| $B_3$ | $z_4$ | `001 1 1 00` | `000 1 1 10` | `6` |
| $B_3$ | $z_5$ | `101 1 1 00` | `000 1 1 01` | `7` |
| $B_3$ | $z_6$ | `011 1 1 00` | `000 0 1 01` | `0` |
| $B_3$ | $z_7$ | `111 1 1 00` | `000 0 1 11` | `8` |

---

## 3. Complete Proof of the Counterexample

**Theorem.** *For every integer $k \ge 3$ and $n = 2k + 1$, the BAN $F^{(k)} : \mathbb{B}^n \to \mathbb{B}^n$ with either the sequential schedule $W = (\{0\}, \dots, \{2k\})$ or the $4$-block schedule $W^{(4)}$ satisfies*
$$\mathsf{NECC}_{F^{(k)}, W} = \mathsf{NECC}_{F^{(k)}, W^{(4)}}, \qquad \chi\bigl(\mathsf{NECC}_{F^{(k)}, W}\bigr) = 2^k + 1, \qquad \kappa\bigl(F^{(k)}, W\bigr) = k + 1.$$
*Consequently, $\kappa_{2k+1} \ge k + 1 > \lfloor (2k + 1)/2 \rfloor$ for all $k \ge 3$, refuting Conjecture 1 of `arXiv:1702.03101v1`.*

### Step 1: Exact Edge Characterization

Let $F := F^{(k)}$. Under the sequential schedule $W = (\{0\}, \dots, \{n - 1\})$, $F_{W_{<0}}(x) = x$ and $F_{W_{<n}}(x) = F(x)$, neither of which can equalize two distinct configurations with $F(x) \neq F(x')$. Hence $\{x, x'\}$ is an edge of $\mathsf{NECC}_{F, W}$ if and only if $F(x) \neq F(x')$ and $F_{W_{<i}}(x) = F_{W_{<i}}(x')$ for some $i \in \{1, \dots, n - 1\}$.

1. **Inactive vertices are isolated.** For every $i \in \{1, \dots, n - 1\}$, $0 \in W_{<i}$, so $F_{W_{<i}}(x)_0 = f_0(x)$. Every active configuration $x \in A$ has $f_0(x) = 0$, whereas every inactive configuration $x \in \mathbb{B}^n \setminus A$ has $F(x) = (1, 0^{2k})$ (so $f_0(x) = 1$). Therefore no edge joins $A$ to $\mathbb{B}^n \setminus A$, and no edge joins two inactive configurations (since they have equal image). Every vertex outside $A$ is isolated in both $\mathsf{NECC}_{F, W}$ and $\mathsf{NECC}_{F, W^{(4)}}$.

2. **Exact adjacency criterion on $A$.** Let $x = (a, b_0, b_1, 0^{k-1})$ and $x' = (a', b'_0, b'_1, 0^{k-1})$ be two active configurations with $F(x) \neq F(x')$, equivalently $(p, q, r)(x) \neq (p, q, r)(x')$. Evaluate $F_{W_{<i}}(x)$ across all $i \in \{1, \dots, 2k\}$:
   - For $i = k$: $F_{W_{<k}}(x) = (0^k, b_0, b_1, 0^{k-1})$, so $F_{W_{<k}}(x) = F_{W_{<k}}(x') \iff (b_0, b_1) = (b'_0, b'_1)$.
   - For $1 \le i < k$: $F_{W_{<i}}(x) = (0^i, a_i, \dots, a_{k-1}, b_0, b_1, 0^{k-1})$, so equality at step $i$ implies $(b_0, b_1) = (b'_0, b'_1)$ (already captured at $i = k$).
   - For $i = k + 1$: $F_{W_{<k+1}}(x) = (0^k, p(x), b_1, 0^{k-1})$, so $F_{W_{<k+1}}(x) = F_{W_{<k+1}}(x') \iff (p(x), b_1) = (p(x'), b'_1)$.
   - For $i = k + 2$: $F_{W_{<k+2}}(x) = (0^k, p(x), q(x), 0^{k-1})$, so $F_{W_{<k+2}}(x) = F_{W_{<k+2}}(x') \iff (p(x), q(x)) = (p(x'), q(x'))$.
   - For $k + 2 < i \le 2k$: $F_{W_{<i}}(x) = (0^k, p(x), q(x), r_0(x), \dots, r_{i - k - 3}(x), 0^{2k + 1 - i})$, so equality at step $i$ implies $(p(x), q(x)) = (p(x'), q(x'))$ (already captured at $i = k + 2$).

   Since the non-trivial prefix cuts of $W^{(4)}$ are precisely $W_{<k}$, $W_{<k+1}$, and $W_{<k+2}$, we conclude that $\mathsf{NECC}_{F, W} = \mathsf{NECC}_{F, W^{(4)}}$, and two active configurations $x, x' \in A$ are adjacent if and only if $(p, q, r)(x) \neq (p, q, r)(x')$ and at least one of the three equalities holds:
   $$\text{(E1)}\; (b_0, b_1) = (b'_0, b'_1), \qquad \text{(E2)}\; (p, b_1) = (p', b'_1), \qquad \text{(E3)}\; (p, q) = (p', q').$$

### Step 2: Lower Bound $\chi(\mathsf{NECC}_{F, W}) \ge 2^k + 1$

Suppose for the sake of contradiction that $\phi : \mathbb{B}^n \to \{0, 1, \dots, 2^k - 1\}$ is a proper $2^k$-coloring of $\mathsf{NECC}_{F, W}$. Denote $\alpha := \phi(u_0)$.

1. **$B_0$ is a $2^k$-clique.** All $2^k$ configurations in $B_0$ share $(b_0, b_1) = (0, 0)$ and have pairwise distinct triples $(p, q, r)$, so they are pairwise adjacent by (E1). Hence $\phi$ maps $B_0$ bijectively onto $\{0, 1, \dots, 2^k - 1\}$, and therefore
   $$\phi(B_0 \setminus \{u_0\}) = \{0, 1, \dots, 2^k - 1\} \setminus \{\alpha\}.$$

2. **Color forcing $\phi(v_0) = \alpha$.** Every configuration $u \in B_0 \setminus \{u_0\}$ satisfies $(p(u), b_1(u)) = (1, 0) = (p(v_0), b_1(v_0))$ and $(p, q, r)(u) \in S_1$, whereas $(p, q, r)(v_0) = (1, 1, 1^{k-1}) \notin S_1$. By (E2), $v_0$ is adjacent to every $u \in B_0 \setminus \{u_0\}$. Since $\phi(B_0 \setminus \{u_0\}) = \{0, \dots, 2^k - 1\} \setminus \{\alpha\}$, we must have
   $$\phi(v_0) = \alpha.$$

3. **$\alpha$ is forced onto $\{w_{2^k - 2}, w_{2^k - 1}\} \subset B_2$.** All $2^k$ configurations in $B_2$ share $(b_0, b_1) = (0, 1)$ and have pairwise distinct triples $(p, q, r)$, so $B_2$ is a $2^k$-clique by (E1). Thus $\phi(w) = \alpha$ for a unique $w \in B_2$.
   - For $0 \le t \le H - 2$, $(p, q)(w_t) = (0, 0) = (p, q)(u_0)$ and $r(w_t) \neq 0^{k-1} = r(u_0)$, so $\{w_t, u_0\}$ is an edge by (E3), forcing $\phi(w_t) \neq \phi(u_0) = \alpha$.
   - For $H - 1 \le t \le 2^k - 3$, $(p, q)(w_t) = (1, 1) = (p, q)(v_0)$ and $r(w_t) \neq 1^{k-1} = r(v_0)$, so $\{w_t, v_0\}$ is an edge by (E3), forcing $\phi(w_t) \neq \phi(v_0) = \alpha$.

   Therefore $w \in \{w_{2^k - 2}, w_{2^k - 1}\}$.

4. **$\alpha$ is forced onto $\{z_{2^k - 2}, z_{2^k - 1}\} \subset B_3$.** By the exact same argument on the $2^k$-clique $B_3$ (sharing $(b_0, b_1) = (1, 1)$): every $z_t$ with $0 \le t \le H - 2$ is adjacent to $u_0$ by (E3), and every $z_t$ with $H - 1 \le t \le 2^k - 3$ is adjacent to $v_0$ by (E3). Thus $\phi(z) = \alpha$ for some $z \in \{z_{2^k - 2}, z_{2^k - 1}\}$.

5. **Contradiction.** For every $w \in \{w_{2^k - 2}, w_{2^k - 1}\}$ and every $z \in \{z_{2^k - 2}, z_{2^k - 1}\}$, we have $(p, q)(w) = (0, 1) = (p, q)(z)$, whereas $r(w) \in \{\mathrm{bin}_{k-1}(0), \mathrm{bin}_{k-1}(1)\}$ and $r(z) \in \{\mathrm{bin}_{k-1}(2), \mathrm{bin}_{k-1}(3)\}$. Because $k \ge 3$ implies $2^{k-1} \ge 4$, these two sets of $r$-values are disjoint, so $F(w) \neq F(z)$ and $\{w, z\}$ is an edge by (E3) (and also by (E2)). This contradicts $\phi(w) = \alpha = \phi(z)$.

Hence no proper $2^k$-coloring exists, so $\chi(\mathsf{NECC}_{F, W}) \ge 2^k + 1$.

### Step 3: Exact Chromatic Number $\chi(\mathsf{NECC}_{F, W}) = 2^k + 1$

To confirm tightness, color every inactive configuration $x \in \mathbb{B}^n \setminus A$ by $0$ (isolated) and color the $3 \cdot 2^k + 1$ active configurations with $\{0, 1, \dots, 2^k\}$ as follows:
- On $B_0$: $\phi(u_t) := t$ for all $0 \le t \le 2^k - 1$.
- On $B_1$: $\phi(v_0) := 2^k$.
- On $B_2$: $\phi(w_t) := t + 1$ for $0 \le t \le H - 2$; $\phi(w_{H-1}) := 0$; $\phi(w_{H - 1 + j}) := H + 1 + j$ for $1 \le j \le H - 2$; $\phi(w_{2^k - 2}) := H$; $\phi(w_{2^k - 1}) := H + 1$.
- On $B_3$: $\phi(z_t) := t + 1$ for $0 \le t \le H - 2$; $\phi(z_{H-1}) := H$; $\phi(z_{H - 1 + j}) := H + 1 + j$ for $1 \le j \le H - 2$; $\phi(z_{2^k - 2}) := 0$; $\phi(z_{2^k - 1}) := 2^k$.

Checking every color class on $A$ directly against (E1)–(E3):
- **Color $0$:** $\{u_0, w_{H-1}, z_{2^k - 2}\}$ has pairwise distinct $(b_0, b_1) \in \{(0,0), (0,1), (1,1)\}$, pairwise distinct $(p, b_1) \in \{(0,0), (1,1), (0,1)\}$, and pairwise distinct $(p, q) \in \{(0,0), (1,1), (0,1)\}$ — independent.
- **Colors $c \in \{1, \dots, H - 1\}$:** $\{u_c, w_{c-1}, z_{c-1}\}$. Here $w_{c-1}$ and $z_{c-1}$ share the exact same output $(0, 0, \mathrm{bin}_{k-1}(c))$, while $u_c$ has $(b_0, b_1, p, q) = (0, 0, 1, 0)$ vs. $(\ast, 1, 0, 0)$ for $w_{c-1}, z_{c-1}$ — independent.
- **Color $H$:** $\{u_H, w_{2^k - 2}, z_{H-1}\}$ has pairwise distinct $(b_0, b_1) \in \{(0,0), (0,1), (1,1)\}$, pairwise distinct $(p, b_1) \in \{(1,0), (0,1), (1,1)\}$, and pairwise distinct $(p, q) \in \{(1,0), (0,1), (1,1)\}$ — independent.
- **Color $H + 1$:** $\{u_{H+1}, w_{2^k - 1}\}$ has $(b_0, b_1, p, q) = (0, 0, 1, 1)$ vs. $(0, 1, 0, 1)$ — independent.
- **Colors $H + 1 + j$ ($1 \le j \le H - 2$):** $\{u_{H+1+j}, w_{H-1+j}, z_{H-1+j}\}$ all share the exact same output $(1, 1, \mathrm{bin}_{k-1}(j))$ — independent.
- **Color $2^k$:** $\{v_0, z_{2^k - 1}\}$ has $(b_0, b_1, p, q) = (1, 0, 1, 1)$ vs. $(1, 1, 0, 1)$ — independent.

Thus $\chi(\mathsf{NECC}_{F, W}) = 2^k + 1$, and by Lemma 1 and Theorem 1 of `arXiv:1702.03101v1`,
$$\kappa(F^{(k)}, W) = \left\lceil \log_2(2^k + 1) \right\rceil = k + 1 > k = \left\lfloor \frac{2k + 1}{2} \right\rfloor,$$
so $\kappa_{2k+1} \ge k + 1$ for every $k \ge 3$. $\square$

---

## 4. Structural Remarks and Verification Summary

1. **Separation of $\chi$ and $\omega$.** In `arXiv:1702.03101v1` (Theorem `th_clique`), the authors proved $\omega(\mathsf{NECC}_{F, W}) \le 2^{\lfloor n/2 \rfloor}$ and noted that all worst-case graphs they had constructed achieved $\chi = \omega$. Our construction attains $\omega(\mathsf{NECC}_{F^{(k)}, W}) = 2^k$ while separating $\chi = 2^k + 1 > 2^k = \omega$.
2. **Vertex-criticality at $n = 7$.** For $k = 3$ ($n = 7$), the $25$-vertex active subgraph ($143$ edges) is **$9$-vertex-critical**: deleting any single active vertex makes the induced $24$-vertex subgraph $8$-colorable (verified exhaustively in [verify.py](verify.py)).
3. **Small-$n$ status.** For $n = 2$ and $n = 3$, $\kappa_2 = \kappa_3 = 1 = \lfloor n/2 \rfloor$. For $n = 4$, setting $c_2(x) = f_3(x)$ kills all step-$3$ edges and partitions the remaining graph into slices isomorphic to the $n = 3$ reduced graph (bipartite), yielding $\chi \le 4$ and $\kappa_4 = 2 = \lfloor 4/2 \rfloor$. We do not claim $n = 7$ is the smallest Boolean counterexample: the cases $n = 5$ and $n = 6$ (where $\kappa_5 = 2 \implies \kappa_6 = 3$ by the same output-bit slicing argument) are not settled here.
4. **Remark on $q$-ary automata networks (`arXiv:1803.00438`).** Bridoux (`arXiv:1803.00438v1`, §8 lines 693–697) generalized Conjecture 1 to arbitrary alphabet size $q \ge 2$, conjecturing $\kappa_{n, q} = \lfloor n / 2 \rfloor$. For every $q \ge 3$ and every odd $n = 2k + 1 \ge 3$, an even simpler $(2q^k + 1)$-vertex generalized Moser spindle $M_{q^k + 1}$ refutes $\kappa_{2k+1, q} \le k$ already at $n = 3, q = 3$ ($7$ active configurations in $\{0, 1, 2\}^3$ with $\chi = 4 > 3 = 3^{\lfloor 3/2 \rfloor}$, giving $\kappa_{3, 3} \ge 2 > 1$). For $q = 3, n = 3$, the $7$ active inputs $(x_0, x_1, 0)$ map to $(0, y_1, y_2)$ as $(0,0)\mapsto(0,0)$, $(1,0)\mapsto(1,0)$, $(2,0)\mapsto(1,1)$, $(0,1)\mapsto(0,0)$, $(1,1)\mapsto(1,2)$, $(0,2)\mapsto(0,1)$, $(1,2)\mapsto(0,2)$, with all other inputs mapping to $(1, 0, 0)$. This $q = 3, n = 3$ remark is also independently checked in [verify.py](verify.py).

### Independent Verification

Run the pure-stdlib exact integer verifier [verify.py](verify.py) (zero floating-point operations, zero `/` divisions, zero third-party dependencies):

```bash
.venv/bin/python -B -W error -u verify.py
```

It independently checks:
1. Literal full-state-space construction of $\mathsf{NECC}_{F^{(k)}, W}$ and $\mathsf{NECC}_{F^{(k)}, W^{(4)}}$ directly from the definition in `arXiv:1702.03101v1` for all $2^7 = 128$ configurations ($n = 7$) and all $2^9 = 512$ configurations ($n = 9$), plus the active core for $n = 11, 13$.
2. Identity of sequential and $4$-block $\mathsf{NECC}$ graphs, isolation of all inactive configurations, and every edge assertion of Step 2.
3. Unhinted, sound-and-complete pure-stdlib exact $2^k$-coloring search (discovering $2^k$-cliques directly from the adjacency list alone) proving $\chi > 2^k$ for $k = 3, 4, 5, 6$ ($n = 7, 9, 11, 13$).
4. Edge-by-edge verification of the explicit $(2^k + 1)$-coloring for $k = 3, 4, 5, 6$ and exhaustive $9$-vertex-criticality check of all $25$ induced $24$-vertex subgraphs at $n = 7$.
5. Exact verification of the $q = 3, n = 3$ Moser-spindle remark on all $3^3 = 27$ configurations.
