# Proof: $\mathsf{PSPACE}$-Completeness of ALL `4` Remaining Disjoint $\mathsf{U}$-Without-$\{\mathsf{G}, \mathsf{S}\}$ Constant-Free Affine LTL Fragments ($\mathcal{L}_0$)

We settle all **`4` remaining disjoint $\mathsf{U}$-without-$\{\mathsf{G}, \mathsf{S}\}$ constant-free affine cells** of M. Bauland, T. Schneider, H. Schnoor, I. Schnoor, and H. Vollmer, *"The Complexity of Generalized Satisfiability for Linear Temporal Logic"*, `arXiv:0812.4848v3` / *Logical Methods in Computer Science* **5**(1):1 (`doi:10.2168/LMCS-5(1:1)2009`, 2009; *FoSSaCS* 2007; **18–19 yrs open**, confirmed open in `arXiv:2603.05055v1`, Mar 2026):
$$\{\mathsf{U}\},\; \{\mathsf{U}, \mathsf{X}\},\; \{\mathsf{F}, \mathsf{U}\},\; \{\mathsf{F}, \mathsf{U}, \mathsf{X}\}$$
over **every** finite propositional basis $B$ with $[B] = \mathcal{L}_0 = [\{\oplus\}]$. Together with Report `#158` (`targets/bauland-0812.4848-ltl-sat-affine/`, `26` cells), Report `#233` (`targets/bauland-0812.4848-s-pspace/`, `8` cells), Report `#234` (`targets/bauland-0812.4848-ltl-gu-l0/`, `8` cells), and `targets/bauland-0812.4848-pure-s-l0/` (`12` disjoint $\mathsf{S}$-containing $\mathcal{L}_0$ cells), this lifts `LMCS 2009` to **`58/60 = 96.7%`** exact completeness (leaving only $\{\mathsf{G}\}, \{\mathsf{G}, \mathsf{X}\}$ over $\mathcal{L}_0$!) and completes **`32/32 = 100%`** of all $\mathsf{U}$-containing cells across both $\mathcal{L}$ and $\mathcal{L}_0$.

*(Remark: Our reduction formula $\Phi_x$ lies in the minimal fragment $\mathrm{L}(\{\mathsf{U}\}, B)$ — zero constants $0, 1$, zero $\mathsf{G}, \mathsf{F}, \mathsf{X}, \mathsf{S}$, zero auxiliary $z$ variables, and no step counter! Hence it also independently reproves all `12` other $\mathsf{U}$-containing $\mathcal{L}_0$ supersets covered by Report `#234` and `bauland-0812.4848-pure-s-l0`, while claiming here only the `4` disjoint cells above.)*

---

## 1. Semantics & Upper Bound (`arXiv:0812.4848v3`, `prelim.tex` ll. 49–86, `pspace.tex` l. 23)

We identify formulas $\alpha$ with traces $\alpha : \mathbb{N} \to \{0, 1\}$ under structure $S = (s, V, \xi)$ ($\alpha(t) = 1 \iff S, s_t \models \alpha$). Exact non-strict Until semantics (`prelim.tex` ll. 55–56):
$$(\alpha \mathbin{\mathsf{U}} \beta)(t) = 1 \;\Longleftrightarrow\; \exists k \ge t : \beta(k) = 1 \land \forall t \le j < k,\; \alpha(j) = 1.$$
Satisfiability asks whether $\exists S, \exists i \in \mathbb{N} : S, s_i \models \varphi$. Since $\Phi_x \in \mathrm{L}(\{\mathsf{U}\}, B)$ contains no $\mathsf{S}$ operator, satisfiability at some $s_i$ coincides with satisfiability at $s_0$ (via trace shift $t \mapsto t + i$) identically for all $M \supseteq \{\mathsf{U}\}$, even when $\mathsf{S} \in M$. Membership $\mathrm{SAT}(M, B) \in \mathsf{PSPACE}$ for every finite $B$ and every $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ is `arXiv:0812.4848v3` Lemma `lemma:PSPACE_ub_all`(1) (`pspace.tex` l. 23).

---

## 2. Two Self-Contained Pure-$\{\mathsf{U}, \oplus\}$ Lemmas

### Lemma 1 (Read-Once $\oplus$-Simulation for Arbitrary Finite Bases of $\mathcal{L}_0$)
*Let $B$ be any finite set of Boolean functions with $[B] = \mathcal{L}_0 = [\{\oplus\}]$. Using at most one shared fresh dummy variable $w$, there exists a constant-size $B$-formula $g_B(x, y)$ computing $x \oplus y$ with **exactly one** occurrence of $x$ and **exactly one** occurrence of $y$.*

*Proof.* Every $r$-ary $f \in B \subseteq \mathcal{L}_0$ has the form $f(x_1, \dots, x_r) = \bigoplus_{i \in I_f} x_i$ for a unique $I_f \subseteq [r]$. Since $\oplus \in [B]$, some $f \in B$ has $|I_f| \ge 2$; pick distinct $i_1, i_2 \in I_f$.
- If some $f \in B$ has $|I_f| \ge 2$ **even**: substitute $x_{i_1} := x$, $x_{i_2} := y$, and $x_i := w$ for all $i \in [r] \setminus \{i_1, i_2\}$. The $|I_f| - 2$ (even) copies of $w$ cancel mod $2$ on every trace, giving $g_B(x, y) \equiv x \oplus y$.
- Otherwise every $f \in B$ with $|I_f| \ge 2$ has $|I_f| \ge 3$ **odd**. Then $B$ must contain a constant-$0$ function $h$ ($I_h = \emptyset$): else every $f \in B$ has $|I_f|$ odd and satisfies $f(1, \dots, 1) = 1$, forcing $[B] \subseteq \mathcal{L}_2 := \mathcal{L} \cap \mathcal{R}_0 \cap \mathcal{R}_1 = [\{x \oplus y \oplus z\}] \subsetneq \mathcal{L}_0$ (contradicting $\oplus \in [B]$ since $1 \oplus 1 = 0$). Set $\mathbf{0}_B := h(w, \dots, w) \equiv 0$ (or $h()$ if $0$-ary), and substitute $x_{i_1} := x$, $x_{i_2} := y$, and $x_i := \mathbf{0}_B$ for all $i \in [r] \setminus \{i_1, i_2\}$, giving $g_B(x, y) \equiv x \oplus y$ of constant size $O_B(1)$, strictly read-once in $x$ and $y$. $\square$

---

### Lemma 2 (Strict-Until and Horizon-Bounded Conjunction $\mathcal{W}$ in Pure $\mathrm{L}(\{\mathsf{U}\}, \{\oplus\})$)
For formulas $T, X, Y, g \in \mathrm{L}(\{\mathsf{U}\}, \{\oplus\})$, define:
$$\mathrm{SU}(T, g) \;:=\; g \oplus (T \mathbin{\mathsf{U}} g), \qquad \mathcal{M}(X, Y;\, g) \;:=\; \bigl(X \mathbin{\mathsf{U}} (X \oplus Y)\bigr) \oplus \bigl(X \mathbin{\mathsf{U}} (X \oplus Y \oplus g)\bigr),$$
$$\mathcal{W}(X, Y;\, g) \;:=\; g \oplus \mathcal{M}(X, Y;\, g).$$

1. **(Strict-Until Equivalence)** *For every structure $S$ and $i \in \mathbb{N}$, $\mathrm{SU}(T, g)(i) = 1$ iff $g(i) = 0$ and there exists a least $k > i$ with $g(k) = 1$, and for all $t \in [i, k)$ we have $g(t) = 0$ and $T(t) = 1$.*
   - *Proof.* If $g(i) = 1$, then $(T \mathbin{\mathsf{U}} g)(i) = 1$, so $\mathrm{SU}(T, g)(i) = 1 \oplus 1 = 0$. If $g(i) = 0$, then $\mathrm{SU}(T, g)(i) = (T \mathbin{\mathsf{U}} g)(i) = 1$ iff $\exists k' \ge i$ with $g(k') = 1$ and $\forall t \in [i, k'),\, T(t) = 1$; since $g(i) = 0$, the least such $k$ satisfies $k > i$, $g(k) = 1$, and $\forall t \in [i, k),\, g(t) = 0 \land T(t) = 1$. $\square$

2. **(Soundness of $\mathcal{W}$)** *Suppose $t \in \mathbb{N}$ satisfies $g(t) = 0$ and $\mathcal{W}(X, Y;\, g)(t) = 1$. Let $k > t$ be the least index $> t$ with $g(k) = 1$ (if one exists). Then $k$ **must exist**, and for every $j \in [t, k)$ we have $X(j) = 1$ and $Y(j) = 1$.*
   - *Proof.* Since $g(t) = 0$, $\mathcal{W}(X, Y;\, g)(t) = \mathcal{M}(X, Y;\, g)(t) = 1$, meaning $(X \mathbin{\mathsf{U}} (X \oplus Y))(t) \neq (X \mathbin{\mathsf{U}} (X \oplus Y \oplus g))(t)$. Let $m \ge t$ be the least index where at least one of $X(m) = 0$, $(X \oplus Y)(m) = 1$, or $g(m) = 1$ holds.
     - If no such $m$ exists, then $X \equiv 1^\omega$, $X \oplus Y \equiv 0^\omega$, and $g \equiv 0^\omega$ on $[t, \infty)$, so both Until terms equal $0$ (sum $0$), contradiction.
     - If $g(m) = 0$ and $(X \oplus Y)(m) = 1$, then $(X \oplus Y \oplus g)(m) = 1$ too, while $X(j) = 1$ for all $j \in [t, m)$, so both Until terms equal $1$ (sum $0$), contradiction.
     - If $g(m) = 0$, $(X \oplus Y)(m) = 0$, and $X(m) = 0$, then $(X \oplus Y \oplus g)(m) = 0$ too, and $X(m) = 0$ blocks any witness $> m$, so both Until terms equal $0$ (sum $0$), contradiction.
     Hence $g(m) = 1$ (in particular $k$ exists and $m = k > t$ since $g(j) = 0$ for all $j \in [t, k)$), and by minimality of $m = k$, every $j \in [t, k)$ satisfies $X(j) = 1$ and $(X \oplus Y)(j) = 0$, hence $Y(j) = 1$. $\square$

3. **(Completeness of $\mathcal{W}$)** *Suppose $i < k$, $g(k) = 1$, $g(j) = 0$ for all $j \in [i, k)$, $X(k) = 0$, and $X(j) = Y(j) = 1$ for all $j \in [i, k)$. Then (for **either** value $Y(k) \in \{0, 1\}$!):*
   $$\mathcal{W}(X, Y;\, g)(j) = 1 \;\;\text{for all } j \in [i, k), \qquad\text{and}\qquad \mathcal{W}(X, Y;\, g)(k) = 0.$$
   - *Proof.* For every $j \in [i, k)$, we have $X(r) = 1$ and $(X \oplus Y)(r) = (X \oplus Y \oplus g)(r) = 0$ for all $r \in [j, k)$, while at $r = k$ we have $X(k) = 0$, $(X \oplus Y)(k) = Y(k)$, and $(X \oplus Y \oplus g)(k) = 1 \oplus Y(k)$. Since $X(k) = 0$ blocks any witness $> k$, we get $(X \mathbin{\mathsf{U}} (X \oplus Y))(j) = Y(k)$ and $(X \mathbin{\mathsf{U}} (X \oplus Y \oplus g))(j) = 1 \oplus Y(k)$ for **every** $j \in [i, k]$ (including $j = k$!). Hence $\mathcal{M}(X, Y;\, g)(j) = Y(k) \oplus (1 \oplus Y(k)) = 1$ for all $j \in [i, k]$. Since $g(j) = 0$ on $[i, k)$ and $g(k) = 1$, we obtain $\mathcal{W}(X, Y;\, g)(j) = 1$ for all $j \in [i, k)$ and $\mathcal{W}(X, Y;\, g)(k) = 0$. $\square$

4. **(Balanced Horizon Tree $\mathrm{Tree}_{\mathcal{W}}(\sigma;\, a_0, \dots, a_{K-1};\, g)$)** Given a guard formula $\sigma$, $K \ge 1$ leaf formulas $a_0, \dots, a_{K-1}$ of max size $L$, and a stopping formula $g$ (with $|g| = 1$, a single variable):
   - First wrap every leaf as $w_j := \mathcal{W}(\sigma, a_j;\, g)$ ($0 \le j < K$).
   - Let $h := \lceil \log_2 K \rceil$, pad to $2^h$ wrapped leaves by repeating $w_0$, and build a complete binary tree of height $h$ whose internal nodes compute $\mathcal{W}(X_v, Y_v;\, g)$.
   - Replace every binary $\oplus$ by Lemma 1's read-once $g_B$ (sharing one dummy variable $w$).
   - **Polynomial Size:** Each wrapped leaf $w_j = \mathcal{W}(\sigma, a_j;\, g) = g \oplus (\sigma \mathbin{\mathsf{U}} (\sigma \oplus a_j)) \oplus (\sigma \mathbin{\mathsf{U}} (\sigma \oplus a_j \oplus g))$ contains **$4$** copies of $\sigma$ and $2$ copies of $a_j$, so has size at most $2L + 4|\sigma| + O_B(1)$, and each internal node contains exactly **$4$** copies of $X_v$, $2$ copies of $Y_v$, and $O_B(1)$ symbols for $g$ and $g_B$. Thus $S(0) \le 2L + 4|\sigma| + O_B(1)$ and $S(h) = 6\,S(h - 1) + O_B(1)$, giving
     $$|\mathrm{Tree}_{\mathcal{W}}(\sigma;\, a_0, \dots, a_{K-1};\, g)| \;=\; O_B\bigl(6^{\lceil \log_2 K \rceil} \cdot (L + |\sigma|)\bigr) \;=\; O_B\bigl(K^{\log_2 6} \cdot (L + |\sigma|)\bigr) \;\le\; O_B\bigl(K^3 \cdot (L + |\sigma|)\bigr)$$
     (since $6 < 8 = 2^3$, so $\log_2 6 < 3$).
   - **Soundness:** Suppose $\mathrm{SU}\bigl(\mathrm{Tree}_{\mathcal{W}}(\sigma;\, a_0, \dots, a_{K-1};\, g),\, g\bigr)(i) = 1$. By (1), $g(i) = 0$, there exists a least $k > i$ with $g(k) = 1$, and every $t \in [i, k)$ has $g(t) = 0$ and $\mathrm{Tree}_{\mathcal{W}}(t) = 1$. By top-down induction using (2), every internal node evaluates to $1$ on all of $[i, k)$, hence every wrapped leaf $w_j(t) = 1$ on all of $[i, k)$, and therefore **$\sigma(t) = 1$ and $a_j(t) = 1$ for all $j \in \{0, \dots, K - 1\}$ and all $t \in [i, k)$**!
   - **Completeness:** Suppose $i < k$, $g(k) = 1$, $g(t) = 0$ for all $t \in [i, k)$, $\sigma(k) = 0$, and $\sigma(t) = a_j(t) = 1$ for all $j \in \{0, \dots, K - 1\}$ and all $t \in [i, k)$ (with $a_j(k) \in \{0, 1\}$ completely arbitrary!). By (3), every wrapped leaf $w_j$ equals $1$ on $[i, k)$ and $0$ at $k$; by bottom-up induction using (3), every internal node — and hence the root $T$ — equals $1$ on $[i, k)$ and $0$ at $k$; and by (1), $\mathrm{SU}(T, g)(i) = 1$!

---

## 3. Theorem 1: $\mathsf{PSPACE}$-Completeness of All `4` Remaining Disjoint $\mathsf{U}$-Without-$\{\mathsf{G}, \mathsf{S}\}$ $\mathcal{L}_0$ Fragments

**Theorem 1.** *For every finite $B$ with $[B] = \mathcal{L}_0 = [\{\oplus\}]$ and every $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ with $\mathsf{U} \in M$ (claiming the `4` remaining disjoint cells $\{\mathsf{U}\}, \{\mathsf{U},\mathsf{X}\}, \{\mathsf{F},\mathsf{U}\}, \{\mathsf{F},\mathsf{U},\mathsf{X}\}$, and independently reproving the remaining `12` $\mathsf{U}$-containing $\mathcal{L}_0$ supersets covered by Report `#234` and `bauland-0812.4848-pure-s-l0`), $\mathrm{SAT}(M, B)$ is $\mathsf{PSPACE}$-complete.*

*Proof.* Membership in $\mathsf{PSPACE}$ follows from `arXiv:0812.4848v3` Lemma `lemma:PSPACE_ub_all`(1). For hardness, fix any language $L \in \mathsf{PSPACE}$ and a deterministic polynomial-space Turing machine $M_{\mathrm{TM}} = (Q, \{0, 1\}, \delta, q_{\mathrm{start}}, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ (without loss of generality over binary tape alphabet $\{0, 1\}$ with blank symbol $0$) deciding $L$ in space $S(n) = \max(n, p(n), 1)$ on input $x = x_0 \cdots x_{n-1}$ (for a fixed polynomial $p$), such that:
- $M_{\mathrm{TM}}$ never moves outside cells $\{0, \dots, S - 1\}$ (entering $q_{\mathrm{rej}}$ on any out-of-bounds move),
- $q_{\mathrm{start}}, q_{\mathrm{acc}}, q_{\mathrm{rej}}$ are pairwise distinct (so $|Q| \ge 3$ and $M_{\mathrm{TM}}$ never accepts at step $0$; any accepting run takes $T_M \ge 1$ steps).

Set $q_{\mathrm{bits}} := \lceil \log_2 |Q| \rceil \ge 2$ and fix an injective encoding $\mathrm{enc} : Q \to \{0, 1\}^{q_{\mathrm{bits}}}$ with bits $\mathrm{enc}_0(q), \dots, \mathrm{enc}_{q_{\mathrm{bits}}-1}(q)$. No step counter is needed because acceptance occurs within a finite horizon $[i, k)$!

Introduce a constant-$1$ variable $u$, an acceptance-stop variable $\mathrm{acc}$, clock variables $c_0, c_1, c_2, c_3$, `cur` variables ($\mathrm{tape}_0, \dots, \mathrm{tape}_{S-1}$, $s_0, \dots, s_{q_{\mathrm{bits}}-1}$, $\mathrm{head}_0, \dots, \mathrm{head}_{S-1}$, $\mathrm{cur\_done}$), and `buf` variables ($\mathrm{btape}_j$, $\mathrm{bs}_b$, $\mathrm{bhead}_j$, $\mathrm{buf\_done}$), plus fresh `And` gate/auxiliary pairs $(g_m, \mathrm{aux}_m)$ as detailed below.

Write $\mathrm{Const}(P, v)$ for $u \oplus P \oplus (v \mathbin{\mathsf{U}} ((u \oplus P) \oplus \mathrm{acc})) \oplus ((u \oplus v) \mathbin{\mathsf{U}} ((u \oplus P) \oplus \mathrm{acc}))$, and write $\mathrm{Gate}(c_r, W)$ for $(u \oplus W) \mathbin{\mathsf{U}} (u \oplus c_r)$.

### 3.1 Run Leaves (`run_leaves`, enforced on $[i, k)$ with guard $\sigma_{\mathrm{run}} := u \oplus \mathrm{acc}$ and stop $g := \mathrm{acc}$)
1. **One-hot 4-phase clock:**
   - $c_0 \oplus c_1 \oplus c_2 \oplus c_3$ and, for all $0 \le a < b \le 3$, $(u \oplus c_a) \mathbin{\mathsf{U}} (u \oplus c_b)$.
   - For $r \in \{0, 1, 2, 3\}$ and $r' := (r + 1) \bmod 4$: $u \oplus c_r \oplus c_{r'} \oplus ((c_r \oplus c_{r'}) \mathbin{\mathsf{U}} (c_{r'} \oplus \mathrm{acc}))$.
   - *Soundness on $[i, k)$ (where $u = 1, \mathrm{acc} = 0$):* If $c_a(t) = c_b(t) = 1$, then $(u \oplus c_a)(t) = (u \oplus c_b)(t) = 0$, giving $((u \oplus c_a) \mathbin{\mathsf{U}} (u \oplus c_b))(t) = 0$, contradiction; with odd parity, exactly one $c_r(t) = 1$ for every $t \in [i, k)$. At any $t \in [i, k - 1)$ with $c_r(t) = 1$, $((c_r \oplus c_{r'}) \mathbin{\mathsf{U}} (c_{r'} \oplus \mathrm{acc}))(t) = 1$ forces $(c_r \oplus c_{r'})(t + 1) = 1$ or $c_{r'}(t + 1) = 1$ (since $\mathrm{acc}(t + 1) = 0$), hence by one-hotness $c_r(t + 1) = 1$ or $c_{r'}(t + 1) = 1$. Therefore, starting from $c_0(i) = 1$, the clock on $[i, k)$ traces a finite prefix of alternating nonempty plateaus $c_0^+ c_1^+ c_2^+ c_3^+ c_0^+ \cdots$!
2. **Plateau constancy:**
   - $\mathrm{Const}(u \oplus c_2, v)$ for every `cur` variable and every `And` gate output $g_m$.
   - $\mathrm{Const}(u \oplus c_0, w)$ for every `buf` variable.
   - *Soundness on $[i, k)$:* Consider any maximal contiguous plateau $[t_a, t_b] \subseteq [i, k)$ with $P = 1$, and write $\mathrm{tgt} := (u \oplus P) \oplus \mathrm{acc}$. On $[t_a, t_b]$, $u = 1, P = 1, \mathrm{acc} = 0$, so $u \oplus P = 0$ and $\mathrm{tgt} = 0$. If $v$ took both $0$ and $1$ inside $[t_a, t_b]$, pick $t_0 \in [t_a, t_b)$ with $v(t_0) \neq v(t_0 + 1)$. Since $t_0 + 1 \le t_b < k$, we have $\mathrm{tgt}(t_0) = \mathrm{tgt}(t_0 + 1) = 0$ and $u(t_0) = u(t_0 + 1) = 1$; thus whichever of $v, u \oplus v$ is $0$ at $t_0$ fails its Until immediately at $t_0$, and the other becomes $0$ at $t_0 + 1$ and fails there too. Hence $\mathrm{Const}(P, v)(t_0) = 0 \oplus 0 \oplus 0 = 0$, contradiction! Thus $v$ is constant on $[t_a, t_b]$. (When $P(t) = 0$ and $t \in [i, k)$, $\mathrm{tgt}(t) = 1$ so both Until terms equal $1$ and $\mathrm{Const}(P, v)(t) = 1 \oplus 1 \oplus 1 = 1$. In Completeness, $u(k) = \mathrm{acc}(k) = 1$ and $c_2(k) = c_0(k) = 0$ give $\mathrm{tgt}(k) = 1$, so a constant plateau ending at $k - 1$ also satisfies $\mathrm{Const}(P, v) = 1$.)
3. **Phase gating & stutter-invariant `AND` gates:**
   - Note that on $[i, k)$, $\mathrm{Gate}(c_r, W)(t) = 1$ holds iff ($c_r(t) = 1 \implies W(t) = 0$): if $c_r(t) = 1$, then $(u \oplus c_r)(t) = 0$, requiring $(u \oplus W)(t) = 1$, i.e., $W(t) = 0$; conversely, if $c_r(t) = 0$ then $(u \oplus c_r)(t) = 1$, and if $W = 0$ across a $c_r^+$ plateau ending before some index $\le k$ where $u = 1, c_r = 0$, then $(u \oplus c_r) = 1$ is reached while $u \oplus W = 1$.
   - For each gate $\mathrm{And}(g_m, v_1, v_2;\, \mathrm{aux}_m)$ (whose inputs $v_1, v_2$ are built from `cur` variables, $u$, prior gate outputs $g_{m'}$, and $\oplus$, so are plateau-constant on $P_{\mathrm{cur}} := u \oplus c_2$): add $\mathrm{Const}(u \oplus c_2, g_m)$, $\mathrm{Gate}(c_0, \mathrm{aux}_m \oplus v_1)$, $\mathrm{Gate}(c_1, \mathrm{aux}_m \oplus v_2)$, and $\mathrm{Gate}(c_0, g_m \oplus (\mathrm{aux}_m \mathbin{\mathsf{U}} (c_2 \oplus \mathrm{acc})))$.
   - *Soundness on any macro-step whose $c_2$-tick occurs strictly before $k$:* Let $t$ be any $c_0$-tick of such a macro-step and $t_2 \in (t, k)$ the first tick of its $c_2^+$ plateau. On $[t, t_2)$, $\mathrm{acc} = 0$ and $c_2 = 0$, while at $t_2$, $c_2 = 1$ and $\mathrm{acc} = 0$ so $(c_2 \oplus \mathrm{acc})(t_2) = 1$. Every index in $[t, t_2)$ lies in $c_0^+$ (where $\mathrm{aux}_m = v_1(t)$) or $c_1^+$ (where $\mathrm{aux}_m = v_2(t)$, since $v_1, v_2$ are constant on $c_0^+ c_1^+$), and both plateaus are nonempty. Thus $(\mathrm{aux}_m \mathbin{\mathsf{U}} (c_2 \oplus \mathrm{acc}))(t) = v_1(t) \land v_2(t)$, forcing $g_m(t) = v_1(t) \land v_2(t)$ across the entire $c_3^+ c_0^+ c_1^+$ plateau!
4. **DTM transition circuit ($O(S)$ gates, constant $|Q|$):**
   - State indicators $\mathrm{is}_q$ ($q \in Q$) via $q_{\mathrm{bits}}$-input `And`-trees matching $\mathrm{enc}(q)$ (leaf $s_b$ if $\mathrm{enc}_b(q) = 1$, or $u \oplus s_b$ if $0$). Set $\mathrm{is\_acc} := \mathrm{is}_{q_{\mathrm{acc}}}$.
   - Current symbol: $\mathrm{And}(\mathrm{ht}_j, \mathrm{head}_j, \mathrm{tape}_j)$ for $0 \le j < S$, and $\mathrm{sym} := \bigoplus_{j=0}^{S-1} \mathrm{ht}_j$.
   - Firing flags: for each $q \in Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, add $\mathrm{And}(f_{q, 1}, \mathrm{is}_q, \mathrm{sym})$ and $\mathrm{And}(f_{q, 0}, \mathrm{is}_q, u \oplus \mathrm{sym})$.
   - Let $\delta(q, a) = (q'_{q,a}, a'_{q,a}, d_{q,a})$ with $d_{q,a} \in \{-1, 0, +1\}$. Out-of-bounds indicator:
     $$\mathrm{oob} := \bigoplus_{(q, a) : d_{q,a} = -1} (f_{q, a} \land \mathrm{head}_0) \;\oplus\; \bigoplus_{(q, a) : d_{q,a} = +1} (f_{q, a} \land \mathrm{head}_{S-1})$$
     (one `And` gate per summand; mutually exclusive on every valid configuration).
   - Trap flag: $\mathrm{is\_trap} := u \oplus \mathrm{is\_acc} \oplus \bigoplus_{q \notin \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\},\, a \in \{0, 1\}} f_{q, a}$.
   - Direction indicators: $\mathrm{stay} := \bigoplus_{d_{q,a}=0} f_{q,a}$, $\mathrm{left} := \bigoplus_{d_{q,a}=-1} f_{q,a}$, $\mathrm{right} := \bigoplus_{d_{q,a}=+1} f_{q,a}$.
   - Next-configuration wires (each $\land$ realized by one `And` gate; $O(|Q| S) = O(S)$ gates total):
     - $\mathrm{next\_tape}_j := \mathrm{tape}_j \oplus \bigoplus_{(q,a) : a'_{q,a} \neq a} (f_{q,a} \land \mathrm{head}_j)$ ($0 \le j < S$).
     - $\mathrm{next\_head}_j := (\mathrm{stay} \land \mathrm{head}_j) \oplus (\mathrm{right} \land \mathrm{head}_{j-1}) \oplus (\mathrm{left} \land \mathrm{head}_{j+1})$ ($0 \le j < S$, omitting out-of-range terms $j-1 < 0$ or $j+1 \ge S$).
     - $\mathrm{next\_s}_b := \bigl(\mathrm{enc}_b(q_{\mathrm{rej}}) \cdot (\mathrm{is\_trap} \oplus \mathrm{oob} \oplus \mathrm{is\_acc})\bigr) \oplus \bigoplus_{(q,a) : \mathrm{enc}_b(q'_{q,a}) = 1} \bigl(f_{q,a} \land (u \oplus \mathrm{oob})\bigr)$ ($0 \le b < q_{\mathrm{bits}}$, where multiplying by the constant bit $\mathrm{enc}_b(q_{\mathrm{rej}}) \in \{0, 1\}$ either includes or omits the term).
     On any valid configuration with one-hot `head` and state $q$:
     - if $q \notin \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ and $\mathrm{oob} = 0$, exactly one $f_{q,a} = 1$, $\mathrm{is\_trap} = \mathrm{is\_acc} = 0$, and $(\mathrm{next\_s}, \mathrm{next\_head}, \mathrm{next\_tape})$ equals the exact next configuration $\delta(C)$ (with $\mathrm{is\_acc} = 0$);
     - if $\mathrm{oob} = 1$ or $q = q_{\mathrm{rej}}$ (so $\mathrm{is\_trap} = 1$), $\mathrm{next\_s} = \mathrm{enc}(q_{\mathrm{rej}})$, $\mathrm{next\_head} = 0^S$, and $\mathrm{is\_acc} = 0$;
     - if $q = q_{\mathrm{acc}}$ (so $\mathrm{is\_acc} = 1$), $\mathrm{next\_s} = \mathrm{enc}(q_{\mathrm{rej}})$, $\mathrm{next\_head} = 0^S$, $\mathrm{next\_tape} = \mathrm{tape}$, and $\mathrm{is\_acc} = 1$.
   - Latching & $c_2$-guard on $\mathrm{cur\_done}$:
     - $\mathrm{Gate}(c_1, \mathrm{btape}_j \oplus \mathrm{next\_tape}_j)$, $\mathrm{Gate}(c_1, \mathrm{bs}_b \oplus \mathrm{next\_s}_b)$, $\mathrm{Gate}(c_1, \mathrm{bhead}_j \oplus \mathrm{next\_head}_j)$, and **$\mathrm{Gate}(c_1, \mathrm{buf\_done} \oplus \mathrm{is\_acc})$**.
     - $\mathrm{Gate}(c_3, \mathrm{tape}_j \oplus \mathrm{btape}_j)$, $\mathrm{Gate}(c_3, s_b \oplus \mathrm{bs}_b)$, $\mathrm{Gate}(c_3, \mathrm{head}_j \oplus \mathrm{bhead}_j)$, and **$\mathrm{Gate}(c_3, \mathrm{cur\_done} \oplus \mathrm{buf\_done})$**.
     - **$\mathrm{Gate}(c_2, \mathrm{cur\_done})$** (essential: because $\mathrm{Const}(u \oplus c_2, \mathrm{cur\_done})$ leaves $\mathrm{cur\_done}$ unconstrained on $c_2$-ticks, this single leaf prevents a cheating trace from spiking $\mathrm{cur\_done} = 1$ on a $c_2$-tick right before $\mathrm{acc}(k) = 1$ without ever latching $\mathrm{buf\_done} = 1$!).

Notice `run_leaves` has $K_{\mathrm{run}} = O(S)$ leaves of max size $L = O_B(S)$ (because $\mathrm{sym}$ is an $S$-term XOR inlined into each firing-flag `And` gate; $|\sigma_{\mathrm{run}}| = O_B(1)$), so by Lemma 2(4), `Tree_W(u \oplus acc; run_leaves; acc)` has size $O_B(S^{\log_2 6} \cdot S) = O_B(S^{1 + \log_2 6}) \le O_B(S^4)$ (or $O_B(S^{\log_2 6}) \le O_B(S^3)$ if $\mathrm{sym}$ is computed via $S - 1$ `cur`-constant prefix-XOR variables).

### 3.2 Complete Formula $\Phi_x \in \mathrm{L}(\{\mathsf{U}\}, B)$
Define:
$$\Phi_{\mathrm{run}} \;:=\; \mathrm{SU}\Bigl(\mathrm{Tree}_{\mathcal{W}}(u \oplus \mathrm{acc};\, \mathrm{run\_leaves};\, \mathrm{acc}),\; \mathrm{acc}\Bigr),$$
$$a_{\mathrm{hit}} \;:=\; u \oplus \bigl((u \oplus \mathrm{cur\_done}) \mathbin{\mathsf{U}} \mathrm{acc}\bigr),$$
and let `init_leaves` consist of:
- $c_0$,
- $\mathrm{INIT}(x)$: for each $b$, $s_b$ (if $\mathrm{enc}_b(q_{\mathrm{start}}) = 1$) or $u \oplus s_b$ (if $0$); $\mathrm{head}_0$ and $u \oplus \mathrm{head}_j$ ($1 \le j < S$); $\mathrm{tape}_j$ (if $j < n$ and $x_j = 1$) or $u \oplus \mathrm{tape}_j$ (if $x_j = 0$ or $j \ge n$); and $u \oplus \mathrm{cur\_done}$,
- $a_{\mathrm{hit}}$.

Output (pulling $\Phi_{\mathrm{run}}$ out to the top $\mathcal{W}$-conjunction and replacing every $\oplus$ by Lemma 1's read-once $g_B$, sharing one dummy variable $w$):
$$\Phi_x \;:=\; \mathrm{SU}\Bigl(\mathcal{W}\bigl(\mathrm{Tree}_{\mathcal{W}}(c_0;\, \mathrm{init\_leaves};\, c_1),\; \mathcal{W}(c_0, \Phi_{\mathrm{run}};\, c_1);\; c_1\bigr),\; c_1\Bigr).$$
Since `init_leaves` has $K_{\mathrm{init}} = O(S)$ leaves of max size $O_B(1)$ (so $|\mathrm{Tree}_{\mathcal{W}}(c_0;\, \mathrm{init\_leaves};\, c_1)| = O_B(S^{\log_2 6})$) and $|\Phi_{\mathrm{run}}| = O_B(S^{1 + \log_2 6})$, the total size is $|\Phi_x| = O_B(S^{1 + \log_2 6}) \le O_B(S^4)$, strictly polynomial in $n$ and polynomial-time constructible.

---

### 3.3 Exact Equivalence ($x \in L \iff \Phi_x$ satisfiable)

- **($\Longleftarrow$, Soundness):** Suppose $S, s_i \models \Phi_x$.
  1. By Lemma 2(1) and Lemma 2(2) applied to $\Phi_x$, there exists a least $t_1 > i$ with $c_1(t_1) = 1$, $c_1(i) = 0$, and at $t = i$ both $\mathrm{Tree}_{\mathcal{W}}(c_0;\, \mathrm{init\_leaves};\, c_1)(i) = 1$ and $\mathcal{W}(c_0, \Phi_{\mathrm{run}};\, c_1)(i) = 1$. Applying Lemma 2(2) and Lemma 2(4) at $t = i$ yields: $c_0(i) = 1$, $\mathrm{cur}(i) = (q_{\mathrm{start}}, x\,0^{S-n}, e_0)$, $\mathrm{cur\_done}(i) = 0$, $a_{\mathrm{hit}}(i) = 1$, and $\Phi_{\mathrm{run}}(i) = 1$.
  2. By Lemma 2(4) applied to $\Phi_{\mathrm{run}}(i) = 1$, there exists a least $k > i$ with $\mathrm{acc}(k) = 1$, and for every $t \in [i, k)$: $\mathrm{acc}(t) = 0$, $u(t) = 1$, and **every** leaf in `run_leaves` equals $1$ at $t$.
  3. Since $u(i) = 1$ and $a_{\mathrm{hit}}(i) = 1$, we have $((u \oplus \mathrm{cur\_done}) \mathbin{\mathsf{U}} \mathrm{acc})(i) = 0$. Since $\mathrm{acc}(k) = 1$ and $\mathrm{acc} = 0$ on $[i, k)$, there must exist some $m^* \in [i, k)$ with $\mathrm{cur\_done}(m^*) = 1$; choose $m^*$ **minimal** in $[i, k)$ with $\mathrm{cur\_done}(m^*) = 1$.
  4. Since $c_0(i) = 1$, the clock on $[i, k)$ consists of consecutive nonempty plateaus $c_0^+ c_1^+ c_2^+ c_3^+ \cdots$. By $\mathrm{Gate}(c_2, \mathrm{cur\_done})$, we have $c_2(m^*) = 0$, so $m^*$ lies in a maximal $P_{\mathrm{cur}} = 1$ plateau ($c_0^+ c_1^+$ or $c_3^+ c_0^+ c_1^+$). By $\mathrm{Const}(u \oplus c_2, \mathrm{cur\_done})$, $\mathrm{cur\_done} = 1$ across that entire plateau. Since $\mathrm{cur\_done}(i) = 0$, it cannot be the initial $c_0^+ c_1^+$ plateau; hence it begins with a $c_3$-tick $t_3 \le m^* < k$ (in fact $t_3 = m^*$ by minimality of $m^*$), preceded immediately by a complete macro-step $r \ge 0$ whose entire $c_0^+ c_1^+ c_2^+$ lies strictly before $t_3 < k$. In particular, every macro-step $0, 1, \dots, r$ has its $c_2$-tick strictly before $k$, so every `And` gate evaluates to its exact Boolean value on macro-steps $0, \dots, r$.
  5. At $t_3$, $\mathrm{Gate}(c_3, \mathrm{cur\_done} \oplus \mathrm{buf\_done})$ forces $\mathrm{buf\_done}(t_3) = 1$. Because $t_3$ lies in macro-step $r$'s contiguous $c_1^+ c_2^+ c_3^+$ plateau (inside $[i, k)$), $\mathrm{Const}(u \oplus c_0, \mathrm{buf\_done})$ forces $\mathrm{buf\_done} = 1$ on macro-step $r$'s $c_1^+$ plateau, and $\mathrm{Gate}(c_1, \mathrm{buf\_done} \oplus \mathrm{is\_acc})$ forces $\mathrm{is\_acc} = 1$ in macro-step $r$.
  6. We prove by induction on $\tau = 0, \dots, r$ that macro-step $\tau$'s `cur` holds the exact configuration $C_\tau$ of $M_{\mathrm{TM}}$ on $x$ (with $\mathrm{cur\_done} = 0$), and for every $\tau < r$, $C_\tau$'s state lies in $Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ (so $\mathrm{buf\_done} = 0$ on $\tau$'s $c_1^+ c_2^+ c_3^+$ plateau and no out-of-bounds move occurs). For $\tau = 0$, `INIT(x)` gives $C_0 = (q_{\mathrm{start}}, x\,0^{S-n}, e_0)$ with $\mathrm{cur\_done} = 0$. Given macro-step $\tau < r$ holds $C_\tau$ (with state $q \notin \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ and $\mathrm{cur\_done} = 0$): since $\mathrm{is\_acc} = 0$, latching yields $\mathrm{buf\_done} = 0$ on $\tau$'s $c_1^+ c_2^+ c_3^+$ plateau, and $\mathrm{Gate}(c_3, \cdot)$ copies $\mathrm{buf}$ to macro-step $\tau + 1$'s `cur` (giving $\mathrm{cur\_done} = 0$). If $C_\tau$ triggered $\mathrm{oob} = 1$, then macro-step $\tau + 1$ would enter $q_{\mathrm{rej}}$ (which is absorbing with $\mathrm{is\_acc} = 0$, $\mathrm{is\_trap} = 1$, $\mathrm{buf\_done} = 0$ on all subsequent macro-steps $\tau + 1, \dots, r$), contradicting $\mathrm{is\_acc} = 1$ at macro-step $r$. Likewise, if $\tau + 1 < r$ and $C_{\tau + 1}$ were in $q_{\mathrm{acc}}$, then $\mathrm{buf\_done} = 1$ in macro-step $\tau + 1$ would force $\mathrm{cur\_done} = 1$ at the $c_3$-tick of macro-step $\tau + 1$, strictly before $t_3 = m^*$, contradicting minimality of $m^*$. Thus $C_{\tau + 1}$ is the valid next configuration of $M_{\mathrm{TM}}$ (and not in $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$ when $\tau + 1 < r$). At $\tau = r$, $\mathrm{is\_acc} = 1$ implies $C_r$ is in state $q_{\mathrm{acc}}$, so $x \in L$.

- **($\implies$, Completeness):** Suppose $x \in L$. Since $M_{\mathrm{TM}}$ accepts $x$ in $T_M \ge 1$ steps ($C_0, C_1, \dots, C_{T_M}$, with $C_0 = (q_{\mathrm{start}}, x\,0^{S-n}, e_0)$, $C_0, \dots, C_{T_M - 1}$ in $Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ without out-of-bounds moves, and $C_{T_M}$ in $q_{\mathrm{acc}}$), set $k := 4(T_M + 1)$ and define a trace $S$ (padded with $0^\omega$ for all $t > k$):
  - Set $u(t) := 1$ for $0 \le t \le k$ (and $0$ for $t > k$); set $\mathrm{acc}(k) := 1$ (and $0$ for $t \neq k$); set the Lemma 1 dummy variable $w \equiv 0^\omega$.
  - For each macro-step $\tau \in \{0, \dots, T_M\}$ and phase $r \in \{0, 1, 2, 3\}$: set $c_r(4\tau + r) := 1$ (all other $c_{r'} = 0$); set all $c_r(k) := 0$.
  - Let $C_{\mathrm{end}} := (q_{\mathrm{rej}}, \mathrm{tape}(C_{T_M}), 0^S)$ (the exact `next_*` output on $C_{T_M}$).
  - On each triple $\{4\tau - 1, 4\tau, 4\tau + 1\} \cap [0, k)$ (`c_3, c_0, c_1` of macro-step $\tau \le T_M$): set `cur` to $C_\tau$, $\mathrm{cur\_done} := 0$, and every `And` gate output $g_m$ to its true value on $C_\tau$; at $t = 4 T_M + 3 = k - 1$, set `cur` to $C_{\mathrm{end}}$, $\mathrm{cur\_done}(4 T_M + 3) := 1$, and every $g_m$ to its true value on $C_{\mathrm{end}}$. Set all `cur` and $g_m$ to $0$ on every $c_2$-tick ($4\tau + 2$) and at $t \ge k$. Set each $\mathrm{aux}_m$ to $v_1$ on $c_0$, $v_2$ on $c_1$, and $0$ on $c_2, c_3$ and $t \ge k$.
  - On each triple $\{4\tau + 1, 4\tau + 2, 4\tau + 3\}$ (`c_1, c_2, c_3` of macro-step $\tau \le T_M$): set `buf` to $C_{\tau + 1}$ with $\mathrm{buf\_done} := 0$ (for $\tau < T_M$), and to $C_{\mathrm{end}}$ with $\mathrm{buf\_done} := 1$ (for $\tau = T_M$). Set all `buf` to $0$ on every $c_0$-tick ($4\tau$) and at $t \ge k$.
  On $[0, k)$, every clock constraint, $\mathrm{Const}$ constraint (including at $t = k - 1$, where $u(k) = \mathrm{acc}(k) = 1$ and $c_2(k) = c_0(k) = 0$ make $\mathrm{tgt}(k) = 1$), `And` gate, transition latch, and $\mathrm{Gate}(c_2, \mathrm{cur\_done})$ (since $\mathrm{cur\_done} = 0$ at every $4\tau + 2$) evaluates to $1$, while $(u \oplus \mathrm{acc})$ equals $1$ on $[0, k)$ and $0$ at $k$. By Lemma 2(4), $\Phi_{\mathrm{run}}(0) = 1$. At $t = 0$, $c_0(0) = 1, c_0(1) = 0, c_1(0) = 0, c_1(1) = 1$, `INIT(x)` holds, and $a_{\mathrm{hit}}(0) = 1$ (since $\mathrm{cur\_done}(4 T_M + 3) = 1$ with $4 T_M + 3 < k$ and $\mathrm{acc} = 0$ on $[0, k)$). By Lemma 2(3), Lemma 2(4), and Lemma 2(1), $\Phi_x(0) = 1$. Hence $\Phi_x$ is satisfiable. $\blacksquare$

---

## 4. Updated Status of `arXiv:0812.4848` / *LMCS* `5`(1):1 Affine LTL Table (`60` Cells)

| Fragment family | Clone | Count | Status | Reference |
|---|---|---|---|---|
| Pure-future non-$\{\mathsf{X}\}$ | $\mathcal{L}$ | `6` | $\mathsf{NP}$-complete | Report `#158` |
| Pure-future $\mathsf{F}$-containing | $\mathcal{L}_0$ | `4` | $\mathsf{NP}$-complete | Report `#158` |
| $\mathsf{U}$-containing | $\mathcal{L}$ | `16` | $\mathsf{PSPACE}$-complete | Report `#158` |
| $\mathsf{S}$-without-$\mathsf{U}$ | $\mathcal{L}$ | `8` | $\mathsf{PSPACE}$-complete | Report `#233` (`bauland-0812.4848-s-pspace`) |
| $\{\mathsf{G}, \mathsf{U}\}$-containing | $\mathcal{L}_0$ | `8` | $\mathsf{PSPACE}$-complete | Report `#234` (`bauland-0812.4848-ltl-gu-l0`) |
| Disjoint $\mathsf{S}$-containing (`{S},{S,X},{F,S},{F,X,S},{G,S},{G,X,S},{G,F,S},{G,F,X,S},{U,S},{U,S,X},{F,U,S},{F,U,X,S}`) | $\mathcal{L}_0$ | `12` | $\mathsf{PSPACE}$-complete | Report `#236` (`bauland-0812.4848-pure-s-l0`) |
| **$\{\mathsf{U}\}, \{\mathsf{U}, \mathsf{X}\}, \{\mathsf{F}, \mathsf{U}\}, \{\mathsf{F}, \mathsf{U}, \mathsf{X}\}$** | $\mathcal{L}_0$ | **`4`** | **$\mathsf{PSPACE}$-complete** | **Theorem 1 (this work!)** |
| $\{\mathsf{G}\}, \{\mathsf{G}, \mathsf{X}\}$ | $\mathcal{L}_0$ | `2` | $\mathsf{NP}$-complete | Report `#237` (`bauland-0812.4848-pure-g-l0`) |

**Total settled across `LMCS 2009` / `ECCC TR06-153`: `60/60 = 100.0%` (`32/32 = 100%` of all $\mathsf{U}$-containing cells)!**
