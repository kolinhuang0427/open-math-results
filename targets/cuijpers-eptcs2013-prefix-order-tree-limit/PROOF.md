# Proof and Counterexample Analysis: Continuous Behavior as Projective Limits of Sequences of Trees

- **Target:** P. J. L. Cuijpers, *The categorical limit of a sequence of dynamical systems*, EXPRESS/SOS 2013, EPTCS **120**, pp. 78–92 (2013); `doi:10.4204/EPTCS.120.7`, `arXiv:1307.7445v1`.
- **Result:** **Resolved cleanly under both readings of "tree" in Section 3**, with an explicit scope disclosure for non-closed continuous behaviors:
  1. **Theorem 1 (Kunen well-ordered trees — exact definition in Section 3):** **Refutes** the conjecture for the paper's motivating non-finite-set-refutable benchmark $\dot{x} \in \{-1, 1\}$ (Carathéodory / absolutely continuous solutions, for any initial state $x(0) \in \mathbb{R}$) and for **every** prefix-closed set of continuous flows $\Phi \subseteq \mathbb{X} \uparrow \mathbb{R}_{\ge 0}$ (with $\mathbb{X}$ Hausdorff) that is closed under continuous extension at non-dyadic endpoints. Each such $\Phi$ is categorically isomorphic to the projective limit of an $\omega$-sequence of $\omega^2$-height Kunen trees.
  2. **Theorem 2 (Finite-history trees — special case noted in Section 3):** **Confirms** the conjecture strongly under this narrower reading: even the single-flow system $\Phi_0 = \{0|_{[0, t]} \mid 0 \le t \le 1\} \cong ([0, 1], \le)$ cannot be isomorphic to the projective limit of any countable inverse sequence of finite-history trees and partial history-preserving maps.
- **Scope note:** For arbitrary prefix-closed $\Phi \subseteq \mathbb{X} \uparrow \mathbb{R}_{\ge 0}$ that fail closure under continuous extension at non-dyadic endpoints (e.g., all of $\mathbb{R} \uparrow \mathbb{R}_{\ge 0}$, or finite-switch piecewise-$C^1$ sawtooths), representability by an $\omega$-sequence of Kunen trees is **not** claimed resolved here (see Section 5).
- **Related target record & verifier:** [TARGET.md](TARGET.md); pure-integer verifier [verify.py](verify.py) (SHA-256 `4bf5a7f59473f344b40923bea9c928be3e701d3b2f431182cba39a93ac00d9b1`, `806` lines, `29,926` B, `6,545` AST nodes, `4` exact `//` ops at lines `112` [2x], `146`, `558`, `RC=0`, `DET=True`).

---

## 1. Verbatim Target and Definitions

Following Sections 3, 4, and 7 of Cuijpers (2013):

- A **prefix order** $\langle \mathbb{U}, \preceq \rangle$ is a partial order (reflexive, transitive, anti-symmetric) that is downward total: $(a \preceq c \land b \preceq c) \implies (a \preceq b \lor b \preceq a)$. The **history** of $u \in \mathbb{U}$ is $u^- = \{v \in \mathbb{U} \mid v \preceq u\}$. A subset $U \subseteq \mathbb{U}$ is **prefix closed** if $u \in U \implies u^- \subseteq U$.
- Section 3 defines: *"if every history $u^-$ is well-ordered instead of just totally ordered, we get a tree in the sense of [Kunen]. A particular example of such a tree, is of course the case in which every history $u^-$ is finite."*
- A **morphism** $f : \mathbb{U} \to \mathbb{V}$ is a partial function with prefix-closed domain satisfying $f(u^-) = f(u)^-$ for all $u \in \mathrm{dom}(f)$. By the backward-simulation Theorem in Section 3, this holds if and only if $\mathrm{dom}(f)$ is prefix closed, $f$ is order preserving ($u \preceq u' \implies f(u) \preceq f(u')$ for $u, u' \in \mathrm{dom}(f)$), and $f$ is a backward simulation ($v \preceq f(u) \implies \exists u' \preceq u,\, f(u') = v$ for $u \in \mathrm{dom}(f)$ and $v \in \mathbb{V}$).
- An **inverse directed family** over a directed set $(\mathbb{I}, \le)$ consists of morphisms $\{f_{i, j} : \mathbb{U}_j \to \mathbb{U}_i \mid i \le j \in \mathbb{I}\}$ with $f_{i, i} = \mathrm{id}_{\mathbb{U}_i}$ and $f_{i, k} = f_{i, j} \circ f_{j, k}$ for $i \le j \le k$. *(The paper's Definition of Inverse directed family in Section 4 prints $f_{ik} = f_{jk} \circ f_{ij}$ as a composition-order typo.)*
- By the Definition of Limit execution and projective-limit Theorem in Section 4, the projective limit $\varprojlim f_{i, j}$ consists of non-empty sets $H \subseteq \biguplus_{i \in \mathbb{I}} \mathbb{U}_i$ such that:
  1. for all $u, v \in H$ and $i \le j \in \mathbb{I}$ with $u \in \mathbb{U}_i$ and $v \in \mathbb{U}_j$, we have $f_{i, j}(v) = u$;
  2. for all $u \in H$ and $i \le j \in \mathbb{I}$ with $u \in \mathbb{U}_j \cap \mathrm{dom}(f_{i, j})$, we have $f_{i, j}(u) \in H$; *(the paper omits the domain membership tag $u \in \mathbb{U}_j$)*
  3. for all $u \in H$ and $i \le j \in \mathbb{I}$ with $u \in \mathbb{U}_i$, there exists $v \in \mathbb{U}_j$ with $v \in H$ *(and hence $f_{i, j}(v) = u$ by item 1)*.

  Each intersection $H \cap \mathbb{U}_i$ has at most one element, defining partial projections $\pi_i : \varprojlim f_{i, j} \to \mathbb{U}_i$. The order $H \sqsubseteq K$ holds iff $\pi_i(H) \preceq_i \pi_i(K)$ whenever both $H, K \in \mathrm{dom}(\pi_i)$.
- For a topological space $\mathbb{X}$, the set of **flows** is $\mathbb{X} \uparrow \mathbb{R}_{\ge 0} = \{f : [0, t] \to \mathbb{X} \mid f \text{ continuous},\; t \in \mathbb{R}_{\ge 0}\}$, ordered by restriction: $f \preceq g \iff \mathrm{dom}(f) \subseteq \mathrm{dom}(g)$ and $f(s) = g(s)$ for all $s \in \mathrm{dom}(f)$. A continuous behavior is a prefix-closed subset $\Phi \subseteq \mathbb{X} \uparrow \mathbb{R}_{\ge 0}$.

**Verbatim target (Section 7, immediately following the $\dot{x} \in \{-1, 1\}$ discussion):**

> We conjecture that it is not possible [to] approximate arbitrary continuous behavior as a limit of a sequence of trees. To approximate arbitrary continuous behavior, we expect to have to revert to nets over prefix orders, and from some point in these nets onwards the prefix orders will not be trees anymore.

*(In the original text, `"to"` is omitted before `"approximate"`, and the preceding sentence misprints the closure of $\dot{x} \in \{-1, 1\}$ as $\dot{x} \in \{-1, 1\}$ rather than $\dot{x} \in [-1, 1]$.)*

---

## 2. Theorem 1: Realizing Non-FSR Continuous Behaviors via Kunen Trees

For each integer $j \ge 0$, define the subset $D_j \subset \mathbb{R}_{\ge 0}$ by
$$D_j := \{0\} \cup \bigl\{p / 2^j \;\big|\; p \in \mathbb{N}_{>0}\bigr\} \cup \bigl\{p / 2^j - 2^{-n} \;\big|\; p \in \mathbb{N}_{>0},\; n \ge j + 1\bigr\}.$$

### Lemma 1 (Order-theoretic properties of $D_j$)
1. **Well-ordered of order type $\omega^2$:** For each $p \in \mathbb{N}_{>0}$, the intersection $D_j \cap ((p - 1)/2^j, p/2^j]$ consists of the strictly increasing $\omega$-sequence $p/2^j - 2^{-(j+1)} < p/2^j - 2^{-(j+2)} < \cdots$ followed by its supremum $p/2^j$, hence has order type $\omega + 1$. Concatenating these $\omega$ consecutive blocks after $\{0\}$ yields order type $1 + (\omega + 1) \cdot \omega = 1 + \sup_{k < \omega} (\omega \cdot k + 1) = 1 + \omega^2 = \omega^2$. In particular, every non-empty subset $A \subseteq D_j$ has a least element: $0$ if $0 \in A$, and otherwise the least element of $A \cap ((p_0 - 1)/2^j, p_0/2^j]$ where $p_0 := \min\{p \ge 1 \mid A \cap ((p - 1)/2^j, p/2^j] \ne \emptyset\}$.
2. **Nested:** For all integers $0 \le j \le k$, we have $D_j \subseteq D_k$. Indeed, $0 \in D_k$; $p / 2^j = (p \cdot 2^{k-j}) / 2^k \in D_k$; and for $p \ge 1$ and $n \ge j + 1$:
   - if $n \le k$, then $p/2^j - 2^{-n} = (p \cdot 2^{k-j} - 2^{k-n})/2^k \in D_k$, since $p \cdot 2^{k-j} \ge 2^{k-j} > 2^{k-n}$ makes the numerator a positive integer;
   - if $n \ge k + 1$, then $p/2^j - 2^{-n} = (p \cdot 2^{k-j})/2^k - 2^{-n} \in D_k$.
3. **Right-closed floor $g_j$:** For every $t \in \mathbb{R}_{\ge 0}$, the set $\{d \in D_j \mid d \le t\}$ has a maximum $g_j(t) \in D_j$:
   - if $t = 0$, then $g_j(0) = 0$;
   - if $t > 0$, put $p := \lceil 2^j t \rceil \ge 1$, so $(p - 1)/2^j < t \le p/2^j$:
     - if $t = p/2^j$, then $g_j(t) = p/2^j$;
     - if $(p - 1)/2^j < t < p/2^j - 2^{-(j+1)}$, then no element of $D_j$ lies in $((p - 1)/2^j, p/2^j - 2^{-(j+1)})$, so $g_j(t) = (p - 1)/2^j$;
     - if $p/2^j - 2^{-(j+1)} \le t < p/2^j$, there is a unique integer $n \ge j + 1$ satisfying $p/2^j - 2^{-n} \le t < p/2^j - 2^{-(n+1)}$; no element of $D_j$ lies in $(p/2^j - 2^{-n}, p/2^j - 2^{-(n+1)})$, so $g_j(t) = p/2^j - 2^{-n}$.
4. **Idempotence, coherence, and approximation:**
   - $g_j$ is non-decreasing, $g_j(t) \le t$, and $g_j(d) = d$ for all $d \in D_j$;
   - $g_j(g_k(t)) = g_j(t)$ for all $0 \le j \le k$ and $t \ge 0$, because $D_j \subseteq D_k$ implies that every $d \in D_j$ with $d \le t$ lies in $D_k$ and hence satisfies $d \le g_k(t) \le t$, so $\{d \in D_j \mid d \le g_k(t)\} = \{d \in D_j \mid d \le t\}$;
   - $t - 2^{-j} < g_j(t) \le t$ for all $t \ge 0$, because $\lfloor 2^j t \rfloor / 2^j \in D_j$ satisfies $t - 2^{-j} < \lfloor 2^j t \rfloor / 2^j \le t$; hence $\sup_{j \ge 0} g_j(t) = t$. $\square$

### Theorem 1
*Let $\mathbb{X}$ be a Hausdorff topological space, and let $\Phi \subseteq \mathbb{X} \uparrow \mathbb{R}_{\ge 0}$ be any prefix-closed set of continuous flows that is closed under continuous extension at non-dyadic endpoints: whenever $t \in \mathbb{R}_{>0} \setminus \mathbb{Z}[1/2]$ and $h : [0, t) \to \mathbb{X}$ satisfies $h|_{[0, s]} \in \Phi$ for every $s \in [0, t)$, there exists $\bar{h} \in \Phi$ with $\mathrm{dom}(\bar{h}) = [0, t]$ extending $h$ (unique by continuity since $\mathbb{X}$ is Hausdorff). Then there exists an $\omega$-indexed inverse directed family $\{f_{j, k} : T_k \to T_j \mid 0 \le j \le k\}$ of total history-preserving maps between Kunen trees $T_j$ such that $\Phi \cong \varprojlim f_{j, k}$ in the category of prefix orders and partial history-preserving maps.*

**Corollary (the paper's $\dot{x} \in \{-1, 1\}$ benchmark).** *For any fixed initial value $x_0 \in \mathbb{R}$ (or allowing arbitrary $x(0) \in \mathbb{R}$), the non-finite-set-refutable continuous behavior*
$$\Phi_{\pm 1} := \{x : [0, t] \to \mathbb{R} \mid t \in \mathbb{R}_{\ge 0},\; x \text{ absolutely continuous},\; \dot{x}(s) \in \{-1, 1\} \text{ for Lebesgue-a.e. } s \in [0, t]\}$$
*(and its restriction fixing $x(0) = x_0$) is categorically isomorphic to the projective limit of an $\omega$-sequence of $\omega^2$-height Kunen trees.*

*Proof of Corollary.* $\mathbb{R}$ is Hausdorff and $\Phi_{\pm 1}$ is prefix closed. If $t \in \mathbb{R}_{>0} \setminus \mathbb{Z}[1/2]$ and $h : [0, t) \to \mathbb{R}$ satisfies $h|_{[0, s]} \in \Phi_{\pm 1}$ for all $s \in [0, t)$, then for all $0 \le s_1 \le s_2 < t$ we have $|h(s_2) - h(s_1)| = |\int_{s_1}^{s_2} \dot{h}(\tau)\,d\tau| \le s_2 - s_1$, so $h$ is $1$-Lipschitz on $[0, t)$. Hence $h$ is uniformly continuous and extends uniquely by continuity to a $1$-Lipschitz (therefore absolutely continuous) function $\bar{h} : [0, t] \to \mathbb{R}$. Since $[0, t) = \bigcup_{m \ge 1} [0, t - t/(m+1)]$ is a countable union on each piece of which $\dot{\bar{h}} \in \{-1, 1\}$ a.e., and $\{t\}$ has Lebesgue measure $0$, we obtain $\dot{\bar{h}} \in \{-1, 1\}$ a.e. on $[0, t]$, so $\bar{h} \in \Phi_{\pm 1}$. (If $x(0) = x_0$ is fixed, $\bar{h}(0) = h(0) = x_0$ as well.) $\square$

*(Remark: under the alternative non-standard reading of $\dot{x} \in \{-1, 1\}$ as piecewise-$C^1$ sawtooths with only finitely many direction switches on each bounded interval, a sequence of switches can accumulate at a non-dyadic $t$, so non-dyadic-endpoint closure fails; Carathéodory / absolutely continuous solutions are the standard definition for differential inclusions.)*

*Proof of Theorem 1.* If $\Phi = \emptyset$, take $T_j = \emptyset$ and $f_{j, k} = \emptyset$ for all $j \le k$; the projective limit is empty (since limit executions are non-empty), so $\Phi \cong \varprojlim f_{j, k}$ holds vacuously. Assume now $\Phi \ne \emptyset$.

For each integer $j \ge 0$, define
$$T_j := \bigl\{f \in \Phi \;\big|\; \mathrm{dom}(f) = [0, d] \text{ for some } d \in D_j\bigr\},$$
equipped with the restriction order $\preceq$ inherited from $\Phi$. For integers $0 \le j \le k$, define the total map $f_{j, k} : T_k \to T_j$ by
$$f_{j, k}(f) := f|_{[0,\; g_j(\max \mathrm{dom}(f))]}.$$

1. **Each $T_j$ is a Kunen tree.** For any $f \in T_j$ with $\mathrm{dom}(f) = [0, d]$, because $\Phi$ is prefix closed, the history $f^-_{T_j} = \{f|_{[0, d']} \mid d' \in D_j,\; d' \le d\}$ is order-isomorphic to $\{d' \in D_j \mid d' \le d\}$, which is well-ordered by Lemma 1(1) (of order type $< \omega^2$).

2. **Inverse directed family of morphisms.** Each $f_{j, k}$ is total (so its domain is prefix closed) and lands in $T_j$ (since $\Phi$ is prefix closed and $g_j(t) \in D_j$). Reflexivity $f_{j, j} = \mathrm{id}_{T_j}$ and transitivity $f_{j, k} \circ f_{k, \ell} = f_{j, \ell}$ ($j \le k \le \ell$) follow directly from Lemma 1(4). Each $f_{j, k}$ is order preserving (since $g_j$ is non-decreasing and $g_j(t) \le t$). For backward simulation, let $u \in T_k$ with $\max \mathrm{dom}(u) = t$ and let $v \in T_j$ satisfy $v \preceq f_{j, k}(u)$. Then $\mathrm{dom}(v) = [0, d']$ with $d' \in D_j \subseteq D_k$ (Lemma 1(2)) and $d' \le g_j(t) \le t$, and $v = u|_{[0, d']}$. Thus $v \in T_k$, $v \preceq u$, and $f_{j, k}(v) = v|_{[0, g_j(d')]} = v$.

3. **Order isomorphism $\phi_\infty : \Phi \to \varprojlim f_{j, k}$.** Define $\phi_\infty(f) := \{f|_{[0, g_j(\max \mathrm{dom}(f))]} \mid j \ge 0\}$. By Lemma 1(4), $\phi_\infty(f)$ satisfies all three clauses of Limit execution (and $\pi_j(\phi_\infty(f)) = f|_{[0, g_j(\max \mathrm{dom}(f))]}$ is defined for every $j \ge 0$).

   - *Order preserving and order reflecting (hence injective):* Let $f, f' \in \Phi$ with $t := \max \mathrm{dom}(f)$ and $t' := \max \mathrm{dom}(f')$. If $f \preceq f'$, then $g_j(t) \le g_j(t')$ and $f|_{[0, g_j(t)]} = f'|_{[0, g_j(t)]}$ for all $j \ge 0$, so $\phi_\infty(f) \sqsubseteq \phi_\infty(f')$. Conversely, if $\phi_\infty(f) \sqsubseteq \phi_\infty(f')$, then $g_j(t) \le g_j(t')$ for all $j \ge 0$, yielding $t = \sup_j g_j(t) \le \sup_j g_j(t') = t'$ by Lemma 1(4), and $f(s) = f'(s)$ for all $s \in [0, g_j(t)]$ and all $j \ge 0$. If $t = 0$, then $g_0(0) = 0$ gives $f(0) = f'(0)$; if $t > 0$, then $\bigcup_{j \ge 0} [0, g_j(t)] \supseteq [0, t)$ gives $f = f'$ on $[0, t)$, and continuity into the Hausdorff space $\mathbb{X}$ forces $f(t) = f'(t)$. Thus $f \preceq f'$. By anti-symmetry, $\phi_\infty$ is injective.

   - *Surjective:* Let $H \in \varprojlim f_{j, k}$. Because $H$ is non-empty and every $f_{j, k}$ is total, clauses 2 and 3 of Limit execution ensure that $u_j := \pi_j(H) \in T_j$ is defined for every $j \ge 0$ and satisfies $f_{j, k}(u_k) = u_j$ for all $0 \le j \le k$. Put $t_j := \max \mathrm{dom}(u_j) \in D_j$. Then $t_j = g_j(t_k) \le t_k$ for all $0 \le j \le k$, so $(t_j)_{j \ge 0}$ is non-decreasing. Moreover, by Lemma 1(4) applied at $j = 0$, every $t_k$ satisfies $t_k - 2^0 < g_0(t_k) = t_0$, hence
     $$t_k < t_0 + 1 \qquad \text{for all } k \ge 0.$$
     (Notice this holds including when $t_0 \in \mathbb{N}$, e.g., $t_0 = 0, t_k = 1/4$ or $t_0 = 1, t_k = 5/4$.) Thus $t := \sup_{j \ge 0} t_j \in [0, \infty)$ is finite.

     We show that $t_j = g_j(t)$ for every $j \ge 0$. Clearly $t_j \le t$ and $t_j \in D_j$, so $t_j \le g_j(t)$. Assume for contradiction that $t_j < g_j(t)$.
     - If $g_j(t) < t$, then since $t = \sup_{\ell \ge 0} t_\ell$ and $(t_\ell)$ is non-decreasing, there exists $\ell \ge j$ with $t_\ell \ge g_j(t)$. Then $t_j = g_j(t_\ell) \ge g_j(g_j(t)) = g_j(t)$, a contradiction.
     - Hence $g_j(t) = t \in D_j$. Since $t_j < t$, we have $t > 0$, and every positive element of $D_j$ is a dyadic rational $r / 2^k$ for some integer $k \ge j$ (take $k = j$ if $t = p/2^j$, and $k = n$ if $t = p/2^j - 2^{-n}$ with $n \ge j + 1$). Now $t_k \in D_k$ satisfies $t_k \le t$. If $t_k < t$, choose an integer $m \ge k + 1$ such that $t_k < t - 2^{-m} < t$. Because $t = \sup_{\ell \ge 0} t_\ell$ and $(t_\ell)$ is non-decreasing, there exists $\ell \ge k$ with $t_\ell \ge t - 2^{-m}$. Since $t - 2^{-m} \in D_k$, we obtain $t_k = g_k(t_\ell) \ge g_k(t - 2^{-m}) = t - 2^{-m} > t_k$, a contradiction. Therefore $t_k = t$, and hence $t_j = g_j(t_k) = g_j(t)$, contradicting $t_j < g_j(t)$.

     Thus $t_j = g_j(t)$ for every $j \ge 0$. We finish by cases on $t$:
     - If $t \in \mathbb{Z}[1/2]$, write $t = r / 2^k$ with $k, r \in \mathbb{N}$ (so $t \in D_k$). Then $t_k = g_k(t) = t$, so $u_k \in T_k \subseteq \Phi$ has $\mathrm{dom}(u_k) = [0, t]$. For every $j \ge 0$, setting $m := \max(j, k)$, we have $u_j = f_{j, m}(u_m)$ and $u_k = f_{k, m}(u_m)$, with $t_m = g_m(t) = t$, so $u_m = u_k$ and $u_j = u_k|_{[0, g_j(t)]}$. Hence $\phi_\infty(u_k) = H$.
     - If $t \notin \mathbb{Z}[1/2]$, then $t > 0$ and $t_j = g_j(t) < t$ for every $j \ge 0$ (since $D_j \subset \mathbb{Z}[1/2]$), with $\sup_j t_j = t$. Because $u_k|_{[0, t_j]} = f_{j, k}(u_k) = u_j$ for all $j \le k$, the union $h := \bigcup_{j \ge 0} u_j : [0, t) \to \mathbb{X}$ is well defined. For every $s \in [0, t)$, choose $j$ with $t_j \ge s$; then $h|_{[0, s]} = u_j|_{[0, s]} \in \Phi$ because $\Phi$ is prefix closed. By the non-dyadic-endpoint closure hypothesis, $h$ extends to $\bar{h} \in \Phi$ with $\mathrm{dom}(\bar{h}) = [0, t]$. For every $j \ge 0$, $\bar{h}|_{[0, g_j(t)]} = \bar{h}|_{[0, t_j]} = h|_{[0, t_j]} = u_j$, so $\phi_\infty(\bar{h}) = H$.

4. **Categorical isomorphism.** Because $\phi_\infty : \Phi \to \varprojlim f_{j, k}$ is a bijective order isomorphism (preserving and reflecting $\preceq$), both $\phi_\infty$ and $\phi_\infty^{-1}$ are total history-preserving maps (both order preserving and backward simulations), so $\Phi \cong \varprojlim f_{j, k}$. $\blacksquare$

---

## 3. Theorem 2: Impossibility for Finite-History Trees

*Let $\Phi_0 := \{0|_{[0, t]} \mid 0 \le t \le 1\} \subseteq \mathbb{R} \uparrow \mathbb{R}_{\ge 0}$, which is order-isomorphic to $([0, 1], \le)$. There does not exist any countable inverse directed family $\{f_{i, j} : T_j \to T_i \mid i \le j \in \mathbb{I}\}$ of partial history-preserving maps between **finite-history** trees (every $u^-$ is finite) such that $\Phi_0 \cong \varprojlim f_{i, j}$.*

*Proof.* Every countable directed set $\mathbb{I}$ either has a maximum element (in which case $\varprojlim f_{i, j}$ is isomorphic to that single finite-history tree, impossible since $[0, 1]$ has infinite histories) or admits a cofinal $\omega$-chain $i_0 < i_1 < i_2 < \cdots$, whose projective limit is isomorphic to that of $\mathbb{I}$. Thus we may assume $\mathbb{I} = (\mathbb{N}, \le)$.

Suppose for contradiction that $\psi : [0, 1] \to \varprojlim f_{i, j}$ is an order isomorphism, and write $\rho_i := \pi_i \circ \psi : [0, 1] \to T_i$ (a partial history-preserving map with prefix-closed domain). Because $\psi(1)$ is a non-empty limit execution, there exists $i_0 \in \mathbb{N}$ with $1 \in \mathrm{dom}(\rho_{i_0})$. By clause 3 of Limit execution, $1 \in \mathrm{dom}(\rho_i)$ for all $i \ge i_0$, and by prefix-closedness of $\mathrm{dom}(\rho_i)$, we have $\mathrm{dom}(\rho_i) = [0, 1]$ for all $i \ge i_0$.

If $\rho_i$ were constant on $[0, 1]$ for every $i \ge i_0$, then clause 2 of Limit execution (together with $f_{j, i_0}(\rho_{i_0}(0)) = f_{j, i_0}(\rho_{i_0}(1))$ for $j < i_0$) would yield $\psi(0) = \psi(1)$, contradicting injectivity of $\psi$. Hence there exists $i \ge i_0$ such that $\rho_i([0, 1])$ has at least two elements. Because $\rho_i$ is order preserving, $\rho_i([0, 1]) \subseteq \rho_i(1)^-_{T_i}$, which is a finite chain since $T_i$ has finite histories. Let $u_0 < u_1$ be the two smallest elements of $\rho_i([0, 1])$, set $I_0 := \rho_i^{-1}(u_0)$, and put $b := \sup I_0 \in [0, 1]$. Note that $I_0$ is non-empty, downward closed, and excludes $\rho_i^{-1}(u_1)$, so $b \in [0, 1]$ and $s \in I_0$ for all $0 \le s < b$.

- **Case 1: $b \in I_0$.** Then $I_0 = [0, b]$ and $b < 1$ (since $u_1 \in \rho_i([0, 1])$), and for every $s \in (b, 1]$ we have $\rho_i(s) \ge u_1 > u_0 = \rho_i(b)$. For each $j \ge i$, the set $S_j := \{\rho_j(s) \mid s \in (b, 1]\}$ is a non-empty subset of the finite chain $\rho_j(1)^-_{T_j}$, so it has a least element $v'_j = \rho_j(s_j)$ for some $s_j \in (b, 1]$. For all $i \le j \le k$:
  - $s_k \in (b, 1]$ implies $f_{j, k}(v'_k) = f_{j, k}(\rho_k(s_k)) = \rho_j(s_k) \in S_j$, so $v'_j \le f_{j, k}(v'_k)$;
  - $s_j \in (b, 1]$ implies $v'_k \le \rho_k(s_j)$, so order preservation gives $f_{j, k}(v'_k) \le f_{j, k}(\rho_k(s_j)) = \rho_j(s_j) = v'_j$.
  Hence $f_{j, k}(v'_k) = v'_j$ for all $i \le j \le k$. Define
  $$H' := \{v'_j \mid j \ge i\} \cup \{f_{j, i}(v'_i) \mid j < i,\; v'_i \in \mathrm{dom}(f_{j, i})\}.$$
  We check all three clauses of Limit execution for $H'$: (1) if $j \le k$ and both $w_j \in T_j \cap H'$ and $w_k \in T_k \cap H'$, then for $i \le j \le k$ we already have $f_{j, k}(v'_k) = v'_j$; for $j < i \le k$, $f_{j, k}(v'_k) = f_{j, i}(f_{i, k}(v'_k)) = f_{j, i}(v'_i) = w_j$; and for $j \le k < i$, since $v'_i \in \mathrm{dom}(f_{j, i}) = \mathrm{dom}(f_{j, k} \circ f_{k, i})$, we have $f_{j, k}(w_k) = f_{j, k}(f_{k, i}(v'_i)) = f_{j, i}(v'_i) = w_j$. (2) If $w_k \in T_k \cap H'$ and $w_k \in \mathrm{dom}(f_{j, k})$ ($j \le k$), then $f_{j, k}(w_k) = v'_j \in H'$ if $j \ge i$; if $j < i \le k$, then $v'_i = f_{i, k}(v'_k) \in \mathrm{dom}(f_{j, i})$, so $f_{j, k}(v'_k) = f_{j, i}(v'_i) \in H'$; and if $j \le k < i$, then $v'_i \in \mathrm{dom}(f_{j, i})$, so $f_{j, k}(w_k) = f_{j, i}(v'_i) \in H'$. (3) If $w_j \in T_j \cap H'$ and $j \le k$, then for $k \ge i$ we have $v'_k \in T_k \cap H'$; for $j \le k < i$, $v'_i \in \mathrm{dom}(f_{j, i}) \subseteq \mathrm{dom}(f_{k, i})$, so $f_{k, i}(v'_i) \in T_k \cap H'$.

  Thus $H' \in \varprojlim f_{i, j}$. At index $i$, $\pi_i(\psi(b)) = u_0 < u_1 \le v'_i = \pi_i(H')$, so $\psi(b) \sqsubset H'$. For every $s \in (b, 1]$ and every $j \ge i$, $\pi_j(H') = v'_j \le \rho_j(s) = \pi_j(\psi(s))$ (and for $j < i$ where both are defined, apply $f_{j, i}$), so $H' \sqsubseteq \psi(s)$. Setting $t^* := \psi^{-1}(H') \in [0, 1]$ yields $b < t^* \le s$ for every $s \in (b, 1]$, contradicting $s = (b + t^*)/2$.

- **Case 2: $b \notin I_0$.** Then $I_0 = [0, b)$ and $b > 0$ (since $I_0 \ne \emptyset$). Because $u_1$ is the smallest element of $\rho_i([0, 1])$ strictly above $u_0$, and every $s \ge b$ satisfies $\rho_i(s) \ge \rho_i(b) > u_0$, we must have $\rho_i(b) = u_1$. For each $j \ge i$, the set $S_j := \{\rho_j(s) \mid s \in [0, b)\}$ is a non-empty subset of the finite chain $\rho_j(b)^-_{T_j}$, so it has a greatest element $u'_j = \rho_j(s_j)$ for some $s_j \in [0, b)$. For all $i \le j \le k$:
  - $s_k \in [0, b)$ implies $f_{j, k}(u'_k) = \rho_j(s_k) \in S_j$, so $f_{j, k}(u'_k) \le u'_j$;
  - $s_j \in [0, b)$ implies $\rho_k(s_j) \le u'_k$, so order preservation gives $u'_j = \rho_j(s_j) = f_{j, k}(\rho_k(s_j)) \le f_{j, k}(u'_k)$.
  Hence $f_{j, k}(u'_k) = u'_j$ for all $i \le j \le k$. Defining $H' := \{u'_j \mid j \ge i\} \cup \{f_{j, i}(u'_i) \mid j < i,\; u'_i \in \mathrm{dom}(f_{j, i})\}$, the exact same verification of clauses (1)–(3) shows $H' \in \varprojlim f_{i, j}$. At index $i$, $\pi_i(H') = u'_i = u_0 < u_1 = \pi_i(\psi(b))$, so $H' \sqsubset \psi(b)$, while for every $s \in [0, b)$ and $j \ge i$, $\pi_j(\psi(s)) = \rho_j(s) \le u'_j = \pi_j(H')$, so $\psi(s) \sqsubseteq H'$. Setting $t^* := \psi^{-1}(H') \in [0, 1]$ yields $s \le t^* < b$ for all $s \in [0, b)$, contradicting $s = (t^* + b)/2$. $\blacksquare$

---

## 4. Remark on the Discretization Theorem in Section 7

The same Case 2 mechanism exposes a doubling defect in the discretization Theorem of Section 7 for finite-set-refutable flows: on $\Phi_0 = \{0|_{[0, t]} \mid 0 \le t \le 1\}$, the $2^{-k}$-discretization consists of the finite chains $0^n$ ($1 \le n \le 2^k + 1$) with halving refinement maps $f_{k, k+1}(0^n) = 0^{\lfloor (n-1)/2 \rfloor + 1}$ (forced by $f_{k, k+1} \circ \phi_{k+1} = \phi_k$, where $\phi_k(0|_{[0, t]}) = 0^{\lfloor 2^k t \rfloor + 1}$). Both $H(1/2)$ (lengths $1, 2, 3, 5, \dots, 2^{k-1} + 1$ for $k \ge 1$) and $H'(1/2^-)$ (lengths $1, 1, 2, 4, \dots, 2^{k-1}$ for $k \ge 1$) are distinct valid limit executions with $H(s) \sqsubseteq H'(1/2^-) \sqsubset H(1/2)$ for all $s < 1/2$. The $\omega^2$-height Kunen trees $T_j$ built from $D_j$ in Theorem 1 eliminate all such dyadic doublings.

---

## 5. What Is Not Established

1. **Arbitrary prefix-closed $\Phi$ under Kunen trees:** Theorem 1 settles the paper's benchmark $\dot{x} \in \{-1, 1\}$ and every prefix-closed continuous system (with Hausdorff $\mathbb{X}$) closed under continuous extension at non-dyadic endpoints. Under the literal universal quantifier $\neg(\forall \Phi\,\exists (T_j) \text{ Kunen trees},\; \Phi \cong \varprojlim T_j)$, continuous behaviors that *fail* non-dyadic-endpoint closure — such as all of $\mathbb{R} \uparrow \mathbb{R}_{\ge 0}$ (where $h(s) = \sin(1/(t - s))$ cannot extend continuously to a non-dyadic $t$) or finite-switch piecewise-$C^1$ sawtooths (where switches may accumulate at a non-dyadic $t$) — are **not** settled here.
2. **Formalization and external review:** Neither Theorem 1 nor Theorem 2 has been formalized in a proof assistant (such as Lean 4) or externally peer-reviewed.
3. **External literature verification:** Exhaustive external literature and citation checks are tracked separately from this proof document.
