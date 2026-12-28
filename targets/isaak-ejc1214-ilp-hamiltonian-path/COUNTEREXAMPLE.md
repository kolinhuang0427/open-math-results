# Counterexample to Isaak (1995) §5 p. 18 — `ILP(D)` Exactness for Hamiltonian-Path DAGs

- **Result:** Disproved (**exact counterexample** $D_6$ on $6$ vertices and $13$ arcs; under **both** the literal RHS $nd$ and the tightened segment-reversal RHS $nd - nn$).
- **Primary Source:** Garth Isaak, *"Tournaments as Feedback Arc Sets"*, *The Electronic Journal of Combinatorics* **2**(1), #R20, pp. 1–19 (1995), `doi:10.37236/1214`, `ejc:v2i1r20`, `Zbl 0829.68100`.
- **Verifier:** `verify.py` (pure integer Python, zero floating-point/complex constants, exit `0`, runtime `0.14s`).
- **Disclaimer:** This disproof is not externally peer-reviewed and not formalized in Lean 4.

---

## 1. Exact Statement Refuted and Conventions

Isaak (1995, §5, p. 18) writes verbatim:

> "If $D$ is any digraph containing a Hamiltonian path, a similar table to the $C_n$ in Section 4 can be constructed (with blocks corresponding to missing arcs in $D$ left blank) to get tournaments with $D$ as a minimum feedback arc set. Any tournament with $D$ as a minimum feedback arc set will have a structure similar to $T(\vec{x}, n)$; it is completely determined by the sizes $x_i$. Then, lower bounds on the smallest size of such a tournament can be obtained by the analogue of ILP with the right hand sides of the inequalities replaced with the number of arcs of $D$ in the segment. **We do not know if this ILP gives the exact value of the size of the tournament.**"

Let $D$ be an acyclic digraph on $n$ vertices $v_1, \dots, v_n$ with no isolated vertices, containing the directed Hamiltonian path $v_n \to v_{n-1} \to \dots \to v_1$, and labeled so that every arc $(v_j, v_i) \in A(D)$ satisfies $j > i$ (and $(v_{i+1}, v_i) \in A(D)$ for $1 \le i \le n - 1$). Note that any such $D$ is acyclic and has the **unique** Hamiltonian path $v_n \to v_{n-1} \to \dots \to v_1$ (since no arc goes from a smaller index to a larger index, so a path cannot revisit a skipped vertex).

- **Reversing number and minimum tournament size:** Let $s(D)$ be the minimum number of vertices in a tournament $T$ containing an isomorphic copy of $D$ whose arc set is a minimum feedback arc set (FAS) of $T$, and let $r(D) = s(D) - |V(D)|$ be the reversing number of $D$.
- **Canonical tournament $T(\vec{x}, D)$:** For $\vec{x} = (x_1, \dots, x_{n-1}) \in \mathbb{Z}_{\ge 0}^{n-1}$, let $U = \bigsqcup_{a=1}^{n-1} U_a$ with $|U_a| = x_a$, and write $U = \{u_1, \dots, u_M\}$ ($M = \sum_{a=1}^{n-1} x_a$) ordered by increasing block index $a$ (and arbitrarily within each $U_a$). Define $T(\vec{x}, D)$ on vertex set $V(D) \cup U$ relative to the *defining ordering*
  $$v_1, U_1, v_2, U_2, \dots, v_{n-1}, U_{n-1}, v_n$$
  by orienting every arc $(v_j, v_i) \in A(D)$ **backward** ($v_j \to v_i$, $j > i$) and orienting every other pair of vertices **forward** along the defining ordering (in particular, $v_i \to v_j$ for $i < j$ with $(v_j, v_i) \notin A(D)$, $v_i \to u$ for $u \in U_a$ with $i \le a$, $u \to v_j$ for $u \in U_a$ with $a < j$, and $u_p \to u_q$ for $p < q$).
- **Segment inequalities and both ILPs (Isaak 1995, §2 pp. 4–5, eqs. (1)–(2), and §5 p. 18):** For every $1 \le j < h \le n$, set
  $$L_{j,h}(\vec{x}) = \sum_{i=1}^{h-j} \min(i, h - j - i + 1)\, x_{j+i-1},$$
  equivalently $\sum_{i=1}^k i(x_{j+i-1} + x_{h-i})$ if $h - j = 2k$, and $\sum_{i=1}^{k-1} i(x_{j+i-1} + x_{h-i}) + k x_{j+k-1}$ if $h - j = 2k - 1$. Let
  $$nd(j, h) = \bigl|\{(v_b, v_a) \in A(D) : j \le a < b \le h\}\bigr|, \qquad nn(j, h) = \binom{h - j + 1}{2} - nd(j, h).$$
  - $\mathrm{ILP}_{\mathrm{nd}}(D)$: minimize $\sum_{i=1}^{n-1} x_i$ over $\vec{x} \in \mathbb{Z}^{n-1}$ subject to $L_{j,h}(\vec{x}) \ge nd(j, h)$ for all $1 \le j < h \le n$ (Isaak's literal wording).
  - $\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}(D)$: minimize $\sum_{i=1}^{n-1} x_i$ over $\vec{x} \in \mathbb{Z}^{n-1}$ subject to $L_{j,h}(\vec{x}) \ge nd(j, h) - nn(j, h)$ for all $1 \le j < h \le n$ (the tightened segment-reversal inequality obtained by reversing $v_j, \dots, v_h$ and placing the intervening $U$-blocks at the median).

  For every $1 \le i \le n - 1$, the segment $[i, i + 1]$ has $nd(i, i+1) = 1$ and $nn(i, i+1) = 0$, so the constraint $L_{i,i+1}(\vec{x}) = x_i \ge 1$ is automatically enforced for all $\vec{x} \in \mathbb{Z}^{n-1}$ in **both** ILPs. Moreover, $nd(j,h) - nn(j,h) \le nd(j,h)$ implies $\mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}(D)) \le \mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}}(D))$. Both ILPs claim lower bound $n + \mathrm{opt}$ on $s(D)$ (equivalently $\mathrm{opt}$ on $r(D)$).

*(Note on scope: this document refutes only the §5 p. 18 `ILP(D)` exactness question. The other §5 pp. 17–18 problems — Conjectures 1, 2, and 3 and the complexity of computing $r(D)$ — are not claimed here. The separate p. 18 question on $\tau(T) = \nu(T)$ for Hamiltonian-path DAGs, Bang–Jensen & Gutin Problem 15.4.2, was disproved by Jan Florek, `arXiv:1206.5467v1` / *J. Graph Theory* **75**(4):315–334, 2014.)*

---

## 2. Structural Lemmas

**Lemma 1 (Completeness and uniqueness of $T(\vec{x}, D)$).** *Let $D$ be an acyclic digraph on $n$ vertices with no isolated vertices and Hamiltonian path $v_n \to \dots \to v_1$. Every vertex-minimal tournament $T$ having an isomorphic copy of $D$ whose arc set $F$ is a minimum feedback arc set of $T$ satisfies $T \cong T(\vec{x}, D)$ for some $\vec{x} \in \mathbb{Z}_{\ge 1}^{n-1}$.*

*Proof.* Identify $V(D)$ with the endpoints of $F$ (no vertex of $D$ is isolated), labeled $v_1, \dots, v_n$ along the Hamiltonian path $v_n \to \dots \to v_1$. Because $F$ is a minimum FAS of $T$, the digraph $T \setminus F$ is acyclic; fix a topological ordering $\sigma$ of $T \setminus F$. Every arc $e \in F$ must be directed backward in $\sigma$: otherwise the set of backward arcs of $T$ in $\sigma$ would be a proper subset of $F$ that is still a feedback arc set of $T$, contradicting minimality of $F$. Since $(v_{i+1}, v_i) \in F$ for $1 \le i \le n - 1$, it follows that $\sigma(v_1) < \sigma(v_2) < \dots < \sigma(v_n)$. Furthermore, every pair $\{y, z\} \subseteq V(T)$ not joined by an arc of $F$ has its unique tournament arc in $T \setminus F$, hence oriented forward in $\sigma$. Thus the orientation of every pair of vertices in $T$ — within $V(D)$, between $V(D)$ and $V(T) \setminus V(D)$, and within $V(T) \setminus V(D)$ — is completely determined by the sets $U_i$ ($0 \le i \le n$) of vertices of $V(T) \setminus V(D)$ lying in the $i$-th gap of $v_1, \dots, v_n$ in $\sigma$, with sizes $x_i = |U_i|$.

If $x_0 > 0$, pick $u \in U_0$. Then $u$ is a source in $T$, so $u$ lies on no directed cycle of $T$. In the smaller tournament $T' = T - u$, the arc set $F$ (which avoids $u$) remains a FAS, and any FAS $F'$ of $T'$ is also a FAS of $T$ (reinserting a source creates no directed cycles), so $F$ remains a minimum FAS of $T'$, contradicting vertex-minimality of $T$. Symmetrically, $x_n = 0$ (any $u \in U_n$ is a sink). Finally, if $x_i = 0$ for some $1 \le i \le n - 1$, then $v_i$ and $v_{i+1}$ are consecutive in $\sigma$; swapping them reverses only the single arc $(v_{i+1}, v_i) \in F$ (making it forward) and leaves all other pairs unchanged relative to $\sigma$, yielding a FAS of size $|F| - 1$, a contradiction. Therefore $x_i \ge 1$ for all $1 \le i \le n - 1$, and $T \cong T(\vec{x}, D)$. $\square$

**Lemma 2 ($U$-order Exchange Lemma and Breakpoint DP).** *Let $\vec{x} \in \mathbb{Z}_{\ge 1}^{n-1}$, $M = \sum_{a=1}^{n-1} x_a$, and $\mathrm{pref}[i] = \sum_{a=1}^i x_a$ ($\mathrm{pref}[0] = 0$, $\mathrm{pref}[n-1] = M$). Any linear ordering $\sigma$ of $V(T(\vec{x}, D))$ minimizing the number of backward arcs preserves the defining order $u_1, \dots, u_M$ of $U$. Consequently, the minimum number of backward arcs of $T(\vec{x}, D)$ equals*
$$\min_{\pi \in S_n} \left( |A(D)| + \sum_{\substack{1 \le p < q \le n \\ \pi_p > \pi_q}} \bigl(1 - 2 \cdot \mathbf{1}_{(\pi_p, \pi_q) \in A(D)}\bigr) + \min_{0 \le s_1 \le \dots \le s_n \le n - 1} \sum_{t=1}^n \bigl|\mathrm{pref}[s_t] - \mathrm{pref}[\pi_t - 1]\bigr| \right).$$

*Proof.* Let $\pi = (\pi_1, \dots, \pi_n)$ record the order of $V(D)$ induced by $\sigma$ (meaning $v_{\pi_1}, \dots, v_{\pi_n}$ appear in that order in $\sigma$). For $u_p \in U_a$, let $k_p \in \{0, \dots, n\}$ be the number of vertices of $V(D)$ preceding $u_p$ in $\sigma$. The number of backward arcs between $u_p$ and $V(D)$ is
$$f_p(k_p) = |\{t \le k_p : \pi_t > a\}| + |\{t > k_p : \pi_t \le a\}|,$$
whose forward difference for $0 \le k \le n - 1$ is $\Delta f_p(k) = f_p(k+1) - f_p(k) = 1 - 2 \cdot \mathbf{1}_{\pi_{k+1} \le a}$. For any $p < q$ with $u_p \in U_a$ and $u_q \in U_b$, we have $a \le b$, so $\mathbf{1}_{\pi_{k+1} \le b} \ge \mathbf{1}_{\pi_{k+1} \le a}$ and hence
$$\Delta f_q(k) - \Delta f_p(k) = -2\bigl(\mathbf{1}_{\pi_{k+1} \le b} - \mathbf{1}_{\pi_{k+1} \le a}\bigr) \in \{0, -2\}.$$
Suppose $\sigma$ does not preserve $u_1, \dots, u_M$. Then there exist two vertices $u_p, u_q$ that are **consecutive among $U$** in $\sigma$ with $u_q$ preceding $u_p$ and $p < q$ (so $k_q \le k_p$). Swapping $u_p$ and $u_q$ in $\sigma$ leaves $(V(D), V(D))$ unchanged, turns the single arc $(u_p, u_q)$ from backward to forward while leaving all other $(U, U)$ pairs unchanged (change $-1$, since no $u_r$ lies between them), and changes the $(V(D), U)$ backward-arc count by
$$(f_q(k_p) - f_p(k_p)) - (f_q(k_q) - f_p(k_q)) = \sum_{k=k_q}^{k_p - 1} \bigl(\Delta f_q(k) - \Delta f_p(k)\bigr) \le 0.$$
Thus the swap strictly decreases the total backward-arc count by at least $1$, contradicting minimality of $\sigma$.

Hence $u_1, \dots, u_M$ appear in increasing order in $\sigma$, giving $0$ backward arcs inside $U$. Each $v_{\pi_t}$ lies after exactly $c_t$ vertices of $U$, for integers $0 \le c_1 \le \dots \le c_n \le M$. In $T(\vec{x}, D)$, the arcs between $v_{\pi_t}$ and $U$ are oriented $u_r \to v_{\pi_t}$ for $r \le \mathrm{pref}[\pi_t - 1]$ and $v_{\pi_t} \to u_r$ for $r > \mathrm{pref}[\pi_t - 1]$; since $u_1, \dots, u_{c_t}$ precede $v_{\pi_t}$ and $u_{c_t + 1}, \dots, u_M$ follow $v_{\pi_t}$ in $\sigma$, the vertex $v_{\pi_t}$ creates exactly $|c_t - \mathrm{pref}[\pi_t - 1]|$ backward arcs with $U$. Let $B = \{\mathrm{pref}[0], \dots, \mathrm{pref}[n-1]\}$ (note $0, M \in B$). Among all integer tuples $0 \le c_1 \le \dots \le c_n \le M$ minimizing $C(c) = \sum_{t=1}^n |c_t - \mathrm{pref}[\pi_t - 1]|$, choose one minimizing the lexicographic pair $(|\{t : c_t \notin B\}|,\; \beta(c))$, where $\beta(c)$ is the number of maximal constant blocks of $c$. If some $c_t \notin B$, choose a maximal constant block $c_l = \dots = c_r = w \notin B$. Since $0, M \in B$, we have $0 < w < M$, so both $\{b \in B : b < w\}$ and $\{b \in B : b > w\}$ are nonempty. Set
$$L = \max\bigl(\{b \in B : b < w\} \cup (\{c_{l-1}\} \text{ if } l > 1 \text{ else } \emptyset)\bigr), \qquad R = \min\bigl(\{b \in B : b > w\} \cup (\{c_{r+1}\} \text{ if } r < n \text{ else } \emptyset)\bigr).$$
By maximality of the block, $L < w < R$, and no element of $B$ lies in $(L, R)$. Therefore $g(z) = \sum_{t=l}^r |z - \mathrm{pref}[\pi_t - 1]|$ is affine linear on $[L, R]$ and achieves its minimum on $[L, R]$ at $L$ or $R$. Replacing $c_l, \dots, c_r$ by that minimizing endpoint preserves $0 \le c_1 \le \dots \le c_n \le M$ and does not increase $C(c)$: if the endpoint belongs to $B$, then $|\{t : c_t \notin B\}|$ decreases by $r - l + 1 \ge 1$; otherwise it equals $c_{l-1} \notin B$ (with $l > 1$) or $c_{r+1} \notin B$ (with $r < n$), leaving $|\{t : c_t \notin B\}|$ unchanged while decreasing $\beta(c)$ by $1$ (merging with the adjacent block without splitting any block). Contradiction. Thus every $c_t$ equals $\mathrm{pref}[s_t]$ for some $0 \le s_1 \le \dots \le s_n \le n - 1$, yielding the stated formula. $\square$

*(Equivalence note: for any $(\pi, s_1, \dots, s_n)$ with $0 \le s_1 \le \dots \le s_n \le n - 1$, inserting each block $U_a$ immediately before the first $v_{\pi_t}$ with $s_t \ge a$ — and placing remaining blocks after $v_{\pi_n}$ — realizes $c_t = \mathrm{pref}[s_t]$ exactly.)*

---

## 3. Explicit Counterexample: $D_6 = T_6 \setminus \{(v_4, v_2), (v_5, v_2)\}$

Define $D_6$ on $V(D_6) = \{v_1, \dots, v_6\}$ by
$$A(D_6) = \{(v_j, v_i) : 1 \le i < j \le 6\} \setminus \{(v_4, v_2), (v_5, v_2)\}.$$
Then $|A(D_6)| = 15 - 2 = 13$, $D_6$ has no isolated vertices, every arc satisfies $j > i$ (so $D_6$ is acyclic), and every consecutive arc $(v_{i+1}, v_i)$ lies in $A(D_6)$ (so $v_6 \to v_5 \to v_4 \to v_3 \to v_2 \to v_1$ is its unique Hamiltonian path).

### 3.1 Exact Optimal Value of Both ILPs Is $7$

Take $\vec{x}^* = (1, 2, 1, 2, 1)$, so $\sum_{i=1}^5 x_i^* = 7$. Every one of the $\binom{6}{2} = 15$ segment inequalities holds under **both** $\mathrm{ILP}_{\mathrm{nd}}(D_6)$ and $\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}(D_6)$:

| Segment $[j, h]$ | $L_{j,h}(\vec{x})$ | $L_{j,h}(\vec{x}^*)$ | $nd(j,h)$ | $nn(j,h)$ | $nd - nn$ | Tight for `nd`? |
|---|---|---:|---:|---:|---:|---|
| $[1,2]$ | $x_1$ | $1$ | $1$ | $0$ | $1$ | yes |
| $[1,3]$ | $x_1 + x_2$ | $3$ | $3$ | $0$ | $3$ | yes |
| $[1,4]$ | $x_1 + 2x_2 + x_3$ | $6$ | $5$ | $1$ | $4$ | no |
| $[1,5]$ | $x_1 + 2x_2 + 2x_3 + x_4$ | $9$ | $8$ | $2$ | $6$ | no |
| $[1,6]$ | $x_1 + 2x_2 + 3x_3 + 2x_4 + x_5$ | $13$ | $13$ | $2$ | $11$ | yes |
| $[2,3]$ | $x_2$ | $2$ | $1$ | $0$ | $1$ | no |
| $[2,4]$ | $x_2 + x_3$ | $3$ | $2$ | $1$ | $1$ | no |
| $[2,5]$ | $x_2 + 2x_3 + x_4$ | $6$ | $4$ | $2$ | $2$ | no |
| $[2,6]$ | $x_2 + 2x_3 + 2x_4 + x_5$ | $9$ | $8$ | $2$ | $6$ | no |
| $[3,4]$ | $x_3$ | $1$ | $1$ | $0$ | $1$ | yes |
| $[3,5]$ | $x_3 + x_4$ | $3$ | $3$ | $0$ | $3$ | yes |
| $[3,6]$ | $x_3 + 2x_4 + x_5$ | $6$ | $6$ | $0$ | $6$ | yes |
| $[4,5]$ | $x_4$ | $2$ | $1$ | $0$ | $1$ | no |
| $[4,6]$ | $x_4 + x_5$ | $3$ | $3$ | $0$ | $3$ | yes |
| $[5,6]$ | $x_5$ | $1$ | $1$ | $0$ | $1$ | yes |

Conversely, $[i, i+1]$ forces $x_i \ge 1$ for all $1 \le i \le 5$ in both ILPs, and all $6$ vectors $\vec{x} \in \mathbb{Z}_{\ge 1}^5$ with $\sum x_i \le 6$ violate at least one segment inequality in **both** ILPs:

| $\vec{x}$ | $\sum x_i$ | Violated in $\mathrm{ILP}_{\mathrm{nd}}$ (`lhs < rhs`) | Violated in $\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}$ (`lhs < rhs`) |
|---|---:|---|---|
| $(1,1,1,1,1)$ | $5$ | $[1,3]$ (`2 < 3`) | $[1,3]$ (`2 < 3`) |
| $(1,1,1,1,2)$ | $6$ | $[1,3]$ (`2 < 3`) | $[1,3]$ (`2 < 3`) |
| $(1,1,1,2,1)$ | $6$ | $[1,3]$ (`2 < 3`) | $[1,3]$ (`2 < 3`) |
| $(1,1,2,1,1)$ | $6$ | $[1,3]$ (`2 < 3`) | $[1,3]$ (`2 < 3`) |
| $(1,2,1,1,1)$ | $6$ | $[1,6]$ (`11 < 13`) | $[3,5]$ (`2 < 3`) |
| $(2,1,1,1,1)$ | $6$ | $[1,5]$ (`7 < 8`) | $[1,6]$ (`10 < 11`) |

Hence $\mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}}(D_6)) = \mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}(D_6)) = 7$ (predicted minimum tournament size $6 + 7 = 13$).

### 3.2 Explicit $13$-Vertex Witness on $T(\vec{x}^*, D_6)$ with $12 < 13$ Backward Arcs

On $T(\vec{x}^*, D_6)$ with $\vec{x}^* = (1, 2, 1, 2, 1)$ ($13$ vertices), consider the ordering
$$U_1,\; v_2,\; U_2,\; U_3,\; v_6,\; v_5,\; v_4,\; v_3,\; v_1,\; U_4,\; U_5$$
(each $U_a$ kept in defining order). Checking all $\binom{13}{2} = 78$ pairs:

- **Backward arcs inside $V(D_6)$ (`2`):** $(v_6, v_2)$ and $(v_3, v_2)$. (Note $(v_2, v_5)$, $(v_2, v_4)$, and $(v_2, v_1)$ all go forward, and $v_6, v_5, v_4, v_3, v_1$ is in descending index order so all $10$ arcs among them are in $A(D_6)$ and go forward.)
- **Backward arcs between $V(D_6)$ and $U$ (`10`):** $(U_5, v_6)$ [`1`], $(U_4, v_6)$ [`2`], $(U_4, v_5)$ [`2`], $(v_3, U_3)$ [`1`], $(v_1, U_1)$ [`1`], $(v_1, U_2)$ [`2`], and $(v_1, U_3)$ [`1`].
- **Backward arcs inside $U$ (`0`):** $U_1, U_2, U_3, U_4, U_5$ appear in defining order.
- **Total backward arcs:** $2 + 10 + 0 = \mathbf{12 < 13} = |A(D_6)|$.

Thus $A(D_6)$ is **not** a minimum feedback arc set of $T(\vec{x}^*, D_6)$.

### 3.3 Exact Reversing Number: $r(D_6) = 8 > 7$ and $s(D_6) = 14 > 13$

By Lemma 1, ruling out all tournaments on at most $13$ vertices having $D_6$ as a minimum FAS reduces to checking all $\binom{4}{4} + \binom{5}{4} + \binom{6}{4} = 1 + 5 + 15 = 21$ compositions $\vec{x} \in \mathbb{Z}_{\ge 1}^5$ with $\sum x_i \le 7$. Using Lemma 2 (and checking every resulting explicit ordering edge-by-edge on $T(\vec{x}, D_6)$ in `verify.py`), **every one of the $21$ vectors admits an ordering with strictly fewer than $13$ backward arcs**:

| $\sum x_i$ | $\vec{x}$ | Min backward | Witness $\pi$ | Witness slots $(s_1,\dots,s_6)$ |
|---:|---|---:|---|---|
| $5$ | $(1,1,1,1,1)$ | $9$ | $(2,6,5,4,3,1)$ | $(1,3,3,3,3,3)$ |
| $6$ | $(1,1,1,1,2)$ | $10$ | $(2,6,5,4,3,1)$ | $(1,3,3,3,3,3)$ |
| $6$ | $(1,1,1,2,1)$ | $11$ | $(2,6,5,4,3,1)$ | $(1,3,3,3,3,3)$ |
| $6$ | $(1,1,2,1,1)$ | $11$ | $(2,6,5,4,3,1)$ | $(1,3,3,3,3,3)$ |
| $6$ | $(1,2,1,1,1)$ | $10$ | $(2,6,5,4,3,1)$ | $(1,3,3,3,3,3)$ |
| $6$ | $(2,1,1,1,1)$ | $10$ | $(2,6,5,4,3,1)$ | $(1,3,3,3,3,3)$ |
| $7$ | $(1,1,1,1,3)$ | $11$ | $(2,5,4,3,1,6)$ | $(1,2,2,2,2,5)$ |
| $7$ | $(1,1,1,2,2)$ | $12$ | $(2,4,3,1,5,6)$ | $(1,2,2,2,4,5)$ |
| $7$ | $(1,1,1,3,1)$ | $12$ | $(2,4,3,1,5,6)$ | $(1,2,2,2,4,5)$ |
| $7$ | $(1,1,2,1,2)$ | $12$ | $(2,6,5,4,3,1)$ | $(1,3,3,3,3,3)$ |
| $7$ | $(1,1,2,2,1)$ | $12$ | $(3,2,1,4,5,6)$ | $(1,1,1,3,4,5)$ |
| $7$ | $(1,1,3,1,1)$ | $11$ | $(3,2,1,6,5,4)$ | $(1,1,1,4,4,4)$ |
| $7$ | $(1,2,1,1,2)$ | $11$ | $(2,6,5,4,3,1)$ | $(1,3,3,3,3,3)$ |
| $7$ | $(1,2,1,2,1)$ | $12$ | $(2,6,5,4,3,1)$ | $(1,3,3,3,3,3)$ |
| $7$ | $(1,2,2,1,1)$ | $12$ | $(1,2,3,6,5,4)$ | $(0,1,2,4,4,4)$ |
| $7$ | $(1,3,1,1,1)$ | $11$ | $(1,2,6,5,4,3)$ | $(0,1,3,3,3,3)$ |
| $7$ | $(2,1,1,1,2)$ | $11$ | $(2,6,5,4,3,1)$ | $(1,3,3,3,3,3)$ |
| $7$ | $(2,1,1,2,1)$ | $12$ | $(2,6,5,4,3,1)$ | $(1,3,3,3,3,3)$ |
| $7$ | $(2,1,2,1,1)$ | $12$ | $(1,2,3,6,5,4)$ | $(0,1,2,4,4,4)$ |
| $7$ | $(2,2,1,1,1)$ | $11$ | $(1,2,6,5,4,3)$ | $(0,1,3,3,3,3)$ |
| $7$ | $(3,1,1,1,1)$ | $11$ | $(1,2,6,5,4,3)$ | $(0,1,3,3,3,3)$ |

Conversely, for $\vec{x}_{\mathrm{ok}} = (1, 2, 1, 2, 2)$ ($\sum x_i = 8$, $14$ vertices), checking all $6! = 720$ permutations via Lemma 2 shows the minimum backward-arc count of $T(\vec{x}_{\mathrm{ok}}, D_6)$ is exactly $13 = |A(D_6)|$ (attained at the defining ordering), so $A(D_6)$ is a minimum FAS of $T(\vec{x}_{\mathrm{ok}}, D_6)$. (Also $\vec{x}_{\mathrm{ok}}$ satisfies both ILPs.)

Therefore:
$$r(D_6) = 8 > 7 = \mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}}(D_6)) = \mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}(D_6)), \qquad s(D_6) = 14 > 13.$$

This directly refutes Isaak's (1995, §5, p. 18) question under both interpretations of the segment RHS.

---

## 4. Additional Cross-Checks (`D_4` Brute Force and `D_10` Backward-Arc Deficit)

- **Unpruned brute-force check of Lemma 2 DP:** On $D_4 = T_4 \setminus \{(v_4, v_2)\}$ with $\vec{x} = (1, 2, 1)$ ($8$ vertices), unpruned enumeration of all $8! = 40{,}320$ linear orderings of $T(\vec{x}, D_4)$ confirms minimum backward-arc count $5$, matching Lemma 2's DP.
- **Backward-arc deficit of $2$ on $n = 10$:** Let $D_{10} = T_{10} \setminus \{(v_j, v_2) : 4 \le j \le 9\}$ ($39$ arcs, unique Hamiltonian path $v_{10} \to \dots \to v_1$). The vector $\vec{x} = (1, 2, 1, 2, 1, 3, 1, 2, 1)$ ($\sum x_i = 14$) satisfies all $\binom{10}{2} = 45$ segment inequalities of **both** $\mathrm{ILP}_{\mathrm{nd}}(D_{10})$ and $\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}(D_{10})$, yet the $24$-vertex ordering given by $\pi = (2, 10, 9, 8, 7, 6, 5, 4, 3, 1)$ and slots $(1, 5, 5, 5, 5, 5, 5, 5, 5, 5)$ has exactly **$37 < 39$** backward arcs — a **backward-arc deficit of $2$** at a feasible vector of both ILPs (in particular, $r(D_{10}) > 14$; this does *not* claim $r(D_{10}) - \mathrm{opt}(\mathrm{ILP}) \ge 2$).

---

## 5. Verification Command and Output

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u verify.py` (exit `0`, runtime `real 0.14`, `user 0.13`, `sys 0.00`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 nodes=3980 | EJC1214_VERIFY_OK d6_arcs=13 ilp_nd_opt=7 ilp_ndnn_opt=7 witness_back=12 tested_sum6=6 tested_sum7=21 r_d6=8 s_d6=14 d4_bf=5/40320 d10_feas_sum=14 d10_bad_nd=0 d10_bad_ndnn=0 d10_witness_back=37 d10_arc_deficit=2
```
