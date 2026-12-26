# Proof of Conjecture 43: Strict Hierarchy for Vertical XPath Equivalence $\equiv^{\downarrow\uparrow}_{r,s,k}$

> **Disclaimer:** This proof has not been externally peer-reviewed and has not been formalized in Lean 4. It is a self-contained model-theoretic proof submitted for internal audit.

## Statement (Conjecture 43, p. 310)

Following Figueira, Figueira, and Areces (*JAIR* **53**, 2015, pp. 271–314, §2, p. 275, and §3.2, p. 285), let $\mathbb{A}$ be any nonempty finite label alphabet (we use a single label $a \in \mathbb{A}$) and $\mathbb{D} = \mathbb{N} = \{1, 2, 3, \dots\}$ be the infinite data domain. For vertical depth $(r, s) \in \mathbb{N}_0^2$ and nesting depth $k \in \mathbb{N}_0$ (where $\mathbb{N}_0 = \{0, 1, 2, \dots\}$), two pointed data trees $(\mathcal{T}, x)$ and $(\mathcal{T}', x')$ satisfy $\mathcal{T}, x \equiv^{\downarrow\uparrow}_{r, s, k} \mathcal{T}', x'$ iff they satisfy the same $\mathrm{XPath}_=(\uparrow\downarrow)$ node expressions $\phi$ with $\mathrm{vd}(\phi) \le (r, s)$ and $\mathrm{nd}(\phi) \le k$ (under the recursive definitions of $\mathrm{vd}$ and $\mathrm{nd}$ on p. 285, with componentwise order $\le$).

**Theorem (Conjecture 43).** *Over both finite data trees and arbitrary data trees (even over a singleton label alphabet $|\mathbb{A}| = 1$), for all $r, s, k, r', s', k' \in \mathbb{N}_0$ with $r + s \ge 2$ and $(r, s, k) < (r', s', k')$,*
$$\equiv^{\downarrow\uparrow}_{r, s, k} \;\supsetneq\; \equiv^{\downarrow\uparrow}_{r', s', k'}.$$
*(Note: p. 310 line 1 contains a minor direction typo writing $\equiv^{\downarrow\uparrow}_{r,s,k} \subseteq \equiv^{\downarrow\uparrow}_{r',s',k'}$; the intended inclusion is $\supseteq$, since enlarging $(r, s, k)$ enlarges the formula set and refines the equivalence relation.)*

Since $\equiv^{\downarrow\uparrow}_{r, s, k} \supseteq \equiv^{\downarrow\uparrow}_{r', s', k'}$ holds whenever $(r, s, k) \le (r', s', k')$, it suffices to prove the three one-step strict inclusions:
1. $\equiv^{\downarrow\uparrow}_{r, s, k} \supsetneq \equiv^{\downarrow\uparrow}_{r, s, k+1}$ for all $r, s, k \in \mathbb{N}_0$ with $r + s \ge 2$;
2. $\equiv^{\downarrow\uparrow}_{r, s, k} \supsetneq \equiv^{\downarrow\uparrow}_{r+1, s, k}$ for all $r, s, k \in \mathbb{N}_0$;
3. $\equiv^{\downarrow\uparrow}_{r, s, k} \supsetneq \equiv^{\downarrow\uparrow}_{r, s+1, k}$ for all $r, s, k \in \mathbb{N}_0$.

---

## Part 1: Model Family $\mathcal{T}_n$ and Strict Nesting-Depth Separation

For each integer $n \ge 1$, define the finite data tree $\mathcal{T}_n$ over $\{a\} \times \mathbb{N}$ by:
- node set $T_n := \{r\} \cup \{u_0, \dots, u_n\} \cup \{v_0, \dots, v_n\}$ ($2n + 3$ nodes), all labeled $a$;
- child edges $r \to u_i$ and $u_i \to v_i$ for every $i \in \{0, \dots, n\}$;
- data values $\mathrm{data}(r) := 1$, $\mathrm{data}(u_i) := i + 2$, and $\mathrm{data}(v_i) := i + 3$ for every $i \in \{0, \dots, n\}$.

Note that $\mathrm{data}(r) = 1$ is unique in $\mathcal{T}_n$, all $u_i$ have distinct data values in $[2, n + 2]$, all $v_i$ have distinct data values in $[3, n + 3]$, and $\mathrm{data}(u_i) = \mathrm{data}(v_j) \iff i = j + 1$.

For each integer $t \ge 0$, define the finite tag alphabet
$$\Sigma_t := \{\mathsf{R}\} \cup \{\mathsf{L}_j^u, \mathsf{L}_j^v, \mathsf{R}_j^u, \mathsf{R}_j^v : 0 \le j \le t\} \cup \{\mathsf{M}^u, \mathsf{M}^v\},$$
and for $t = -1$ set $\Sigma_{-1} := \{\mathsf{R}, \mathsf{ALL}^u, \mathsf{ALL}^v\}$. For any $n \ge 2t + 1$ (any $n \ge 1$ if $t = -1$), assign each node $x \in T_n$ a unique tag $\tau_t(n, x) \in \Sigma_t$:
- $\tau_t(n, r) := \mathsf{R}$;
- for $t = -1$: $\tau_{-1}(n, u_i) := \mathsf{ALL}^u$ and $\tau_{-1}(n, v_i) := \mathsf{ALL}^v$;
- for $t \ge 0$ and $\kappa \in \{u, v\}$ (writing $w_i = u_i$ or $v_i$):
  $$\tau_t(n, w_i) := \begin{cases} \mathsf{L}_i^\kappa & \text{if } 0 \le i \le t, \\ \mathsf{R}_{n - i}^\kappa & \text{if } n - t \le i \le n, \\ \mathsf{M}^\kappa & \text{if } t + 1 \le i \le n - t - 1. \end{cases}$$

Because $n \ge 2t + 1$ implies $t < n - t$, the left and right ranges are strictly disjoint, so $\tau_t(n, x)$ is well-defined; moreover, for every $t \ge 0$ and $n \ge 2t + 1$, every tag in $\Sigma_{t-1}$ is **nonempty** in $\mathcal{T}_n$ (when $t \ge 1$, the middle range $[t, n - t]$ of $\tau_{t-1}$ has cardinality $n - 2t + 1 \ge 2$; when $t = 0$, $\mathsf{ALL}^u$ and $\mathsf{ALL}^v$ each have cardinality $n + 1 \ge 2$). Note also that for $t \ge 0$, $\tau_{t-1}(n, x)$ is a fixed function $\pi_t(\tau_t(n, x))$ independent of $n$ (mapping $\mathsf{L}_t^\kappa, \mathsf{R}_t^\kappa, \mathsf{M}^\kappa \mapsto \mathsf{M}^\kappa$ and keeping all other tags when $t \ge 1$, and mapping all $u$-tags to $\mathsf{ALL}^u$ and all $v$-tags to $\mathsf{ALL}^v$ when $t = 0$).

### Lemma A ($\tau_t$ Refines Unrestricted-Depth $\equiv^{\downarrow\uparrow}_{\infty, \infty, t}$)

*Let $t \in \mathbb{N}_0$, and let $n, n' \ge 2t + 1$. For all $x \in T_n$ and $x' \in T_{n'}$, if $\tau_t(n, x) = \tau_t(n', x')$, then $(\mathcal{T}_n, x)$ and $(\mathcal{T}_{n'}, x')$ satisfy the exact same $\mathrm{XPath}_=(\uparrow\downarrow)$ node expressions $\phi$ of nesting depth $\mathrm{nd}(\phi) \le t$ (with arbitrary vertical depth).*

**Proof.** We proceed by induction on $t \ge 0$. Assume the statement holds for $t - 1$ when $t \ge 1$ (note that $n, n' \ge 2t + 1 \ge 2(t - 1) + 1$). Then for every node expression $\psi$ with $\mathrm{nd}(\psi) \le t - 1$, there exists a subset $S_\psi \subseteq \Sigma_{t-1}$ (independent of whether we evaluate in $\mathcal{T}_n$ or $\mathcal{T}_{n'}$) such that for all $m \in \{n, n'\}$ and $z \in T_m$,
$$\mathcal{T}_m, z \models \psi \iff \tau_{t-1}(m, z) \in S_\psi.$$

Introduce the finite symbolic state set
$$\Gamma_t := \{\mathsf{self}_r, \mathsf{self}_u, \mathsf{self}_v\} \cup \{\mathsf{glob}(\sigma) : \sigma \in \Sigma_{t-1} \setminus \{\mathsf{R}\}\}.$$
For $m \in \{n, n'\}$, $x \in T_m$, and $\gamma \in \Gamma_t$, define $\mathrm{Set}_m(\gamma, x) \subseteq T_m$ by:
- $\mathrm{Set}_m(\mathsf{self}_r, x) := \{r\}$;
- $\mathrm{Set}_m(\mathsf{self}_\kappa, x) := \{\kappa_i\}$ if $x \in \{u_i, v_i\}$ ($\kappa \in \{u, v\}$), and $\emptyset$ if $x = r$;
- $\mathrm{Set}_m(\mathsf{glob}(\sigma), x) := \{z \in T_m : \tau_{t-1}(m, z) = \sigma\}$.

Every $\mathrm{Set}_m(\mathsf{glob}(\sigma), x)$ is nonempty because every tag of $\Sigma_{t-1}$ is realized in $\mathcal{T}_m$, and $\mathrm{Set}_m(\mathsf{self}_\kappa, x)$ is a singleton whenever $x \ne r$.

**Claim A1 (Symbolic path evaluation).** *For every path expression $\alpha$ with $\mathrm{nd}(\alpha) \le t$ and every tag $\tau \in \Sigma_t$, there exists a subset $\Delta_t(\alpha, \tau) \subseteq \Gamma_t$ (depending only on $\alpha, \tau, t$, not on $m$) such that for all $m \in \{n, n'\}$ and all $x \in T_m$ with $\tau_t(m, x) = \tau$,*
$$\llbracket \alpha \rrbracket^{\mathcal{T}_m}(x) = \bigcup_{\gamma \in \Delta_t(\alpha, \tau)} \mathrm{Set}_m(\gamma, x),$$
*and every $\gamma \in \Delta_t(\alpha, \tau)$ satisfies $\mathrm{Set}_m(\gamma, x) \ne \emptyset$.*

*Proof of Claim A1.* Note that for any single generator $g \in \{\varepsilon, \downarrow, \uparrow\} \cup \{[\psi] : \mathrm{nd}(\psi) \le t - 1\}$ (with no tests when $t = 0$) and any nonempty $\mathrm{Set}_m(\gamma, x)$, the image $g(\mathrm{Set}_m(\gamma, x)) := \{y : \exists z \in \mathrm{Set}_m(\gamma, x),\; (z, y) \in \llbracket g \rrbracket^{\mathcal{T}_m}\}$ equals $\bigcup_{\gamma' \in \delta_t(g, \tau, \gamma)} \mathrm{Set}_m(\gamma', x)$ for an $m$-independent set $\delta_t(g, \tau, \gamma) \subseteq \Gamma_t$ of nonempty sets:
- $\lambda$, $\varepsilon$, $\downarrow$, $\uparrow$:
  - $g = \varepsilon$: $\delta_t(\varepsilon, \tau, \gamma) = \{\gamma\}$.
  - $g = \downarrow$:
    - $\gamma = \mathsf{self}_r \mapsto \{\mathsf{glob}(\sigma) : \sigma \in \Sigma_{t-1} \text{ is a } u\text{-tag}\}$ (all children of $r$ partition into these nonempty tags);
    - $\gamma = \mathsf{self}_u \mapsto \{\mathsf{self}_v\}$; $\gamma = \mathsf{self}_v \mapsto \emptyset$;
    - $\gamma = \mathsf{glob}(\sigma)$ for a $u$-tag $\sigma \mapsto \{\mathsf{glob}(\sigma^v)\}$, where $\sigma^v$ replaces $u$ by $v$ in $\sigma$ (since each $u_i$ has unique child $v_i$, with identical tag index $i$ / $m - i$ / middle);
    - $\gamma = \mathsf{glob}(\sigma)$ for a $v$-tag $\sigma \mapsto \emptyset$.
  - $g = \uparrow$:
    - $\gamma = \mathsf{self}_r \mapsto \emptyset$; $\gamma = \mathsf{self}_u \mapsto \{\mathsf{self}_r\}$; $\gamma = \mathsf{self}_v \mapsto \{\mathsf{self}_u\}$;
    - $\gamma = \mathsf{glob}(\sigma)$ for a $u$-tag $\sigma \mapsto \{\mathsf{self}_r\}$ (every $u_i$ has parent $r$);
    - $\gamma = \mathsf{glob}(\sigma)$ for a $v$-tag $\sigma \mapsto \{\mathsf{glob}(\sigma^u)\}$, where $\sigma^u$ replaces $v$ by $u$ in $\sigma$ (every $v_i$ has parent $u_i$).
  - $g = [\psi]$ (only possible when $t \ge 1$, $\mathrm{nd}(\psi) \le t - 1$): every node in $\mathrm{Set}_m(\gamma, x)$ shares a single $\tau_{t-1}$-tag $\sigma(\tau, \gamma)$ independent of $m$ (namely $\mathsf{R}$ for $\mathsf{self}_r$; $\pi_t(\tau)$ with its $\kappa$-component replaced by $u$ or $v$ for $\mathsf{self}_u, \mathsf{self}_v$; and $\sigma$ for $\mathsf{glob}(\sigma)$). Thus $\delta_t([\psi], \tau, \gamma)$ is $\{\gamma\}$ if $\sigma(\tau, \gamma) \in S_\psi$, and $\emptyset$ otherwise.

Following the paper's convention (p. 276), path expressions are taken $\cup$-free (and $\vee$ is definable from $\neg, \wedge$). By associativity of path composition, we flatten $\cup$-free path expressions into right- or left-associated sequences of generators. By structural induction on $\alpha$ — starting from $\Delta_t(\lambda, \tau) = \{\mathsf{self}_r\}$ if $\tau = \mathsf{R}$ and $\{\mathsf{self}_\kappa\}$ if $\tau$ is a $\kappa$-tag, setting $\Delta_t(\alpha g, \tau) := \bigcup_{\gamma \in \Delta_t(\alpha, \tau)} \delta_t(g, \tau, \gamma)$, and (even if $\cup$ is kept directly) $\Delta_t(\alpha \cup \beta, \tau) := \Delta_t(\alpha, \tau) \cup \Delta_t(\beta, \tau)$ — Claim A1 follows immediately. $\square_{\text{Claim A1}}$

**Claim A2 (Data-comparison invariance).** *Fix any $\tau \in \Sigma_t$ realized in both $\mathcal{T}_n$ and $\mathcal{T}_{n'}$, and any $\gamma_1, \gamma_2 \in \Gamma_t$ nonempty for $\tau$. Write $D_m(\gamma, x) := \{\mathrm{data}(y) : y \in \mathrm{Set}_m(\gamma, x)\}$. For any $x \in T_n$ and $x' \in T_{n'}$ with $\tau_t(n, x) = \tau_t(n', x') = \tau$:*
1. $D_n(\gamma_1, x) \cap D_n(\gamma_2, x) \ne \emptyset \iff D_{n'}(\gamma_1, x') \cap D_{n'}(\gamma_2, x') \ne \emptyset$;
2. $\bigl(\exists d_1 \in D_n(\gamma_1, x),\, \exists d_2 \in D_n(\gamma_2, x) : d_1 \ne d_2\bigr) \iff \bigl(\exists d_1 \in D_{n'}(\gamma_1, x'),\, \exists d_2 \in D_{n'}(\gamma_2, x') : d_1 \ne d_2\bigr)$.

*Proof of Claim A2.* Notice (2) holds iff $|D_m(\gamma_1, x)| \ge 2$, $|D_m(\gamma_2, x)| \ge 2$, or $D_m(\gamma_1, x) \ne D_m(\gamma_2, x)$.

- *Case $t = 0$ ($n, n' \ge 1$):* The data sets are $\mathrm{self}_r \mapsto \{1\}$, $\mathrm{glob}(\mathsf{ALL}^u) \mapsto [2, m + 2]$ (size $\ge 2$), and $\mathrm{glob}(\mathsf{ALL}^v) \mapsto [3, m + 3]$ (size $\ge 2$), whose intersection is $[3, m + 2]$ (size $m \ge 1$, giving (T, T) for both (1) and (2)). For $\tau \ne \mathsf{R}$, the self sets $\{i + 2\}$ and $\{i + 3\}$ satisfy: if $\tau \in \{\mathsf{L}_0^u, \mathsf{L}_0^v\}$ ($i = 0$), $\{2\} \in [2, m+2] \setminus [3, m+3]$ and $\{3\} \in [3, m+2]$; if $\tau \in \{\mathsf{R}_0^u, \mathsf{R}_0^v\}$ ($i = m$), $\{m+2\} \in [3, m+2]$ and $\{m+3\} \in [3, m+3] \setminus [2, m+2]$; if $\tau \in \{\mathsf{M}^u, \mathsf{M}^v\}$ ($1 \le i \le m - 1$), both $\{i+2\}, \{i+3\} \subseteq [3, m+2]$. In every case, $\{1\}$ is disjoint from all others, and all comparisons (1)–(2) are independent of $m \ge 1$.

- *Case $t \ge 1$ ($n, n' \ge 2t + 1$):* List all data sets $D_m(\gamma, x)$:
  - *Left block* (values in $[1, t + 3]$): $\mathsf{self}_r \mapsto \{1\}$; $\mathsf{glob}(\mathsf{L}_j^u) \mapsto \{j + 2\}$ and $\mathsf{glob}(\mathsf{L}_j^v) \mapsto \{j + 3\}$ ($0 \le j \le t - 1$, max $t + 2$); and, if $\tau \in \{\mathsf{L}_j^u, \mathsf{L}_j^v\}$ ($0 \le j \le t$), $\mathsf{self}_u \mapsto \{j + 2\}$ and $\mathsf{self}_v \mapsto \{j + 3\}$ (max $t + 3$).
  - *Right block* (values in $[m - t + 2, m + 3]$): $\mathsf{glob}(\mathsf{R}_j^u) \mapsto \{m - j + 2\}$ and $\mathsf{glob}(\mathsf{R}_j^v) \mapsto \{m - j + 3\}$ ($0 \le j \le t - 1$, min $m - t + 3$); and, if $\tau \in \{\mathsf{R}_j^u, \mathsf{R}_j^v\}$ ($0 \le j \le t$), $\mathsf{self}_u \mapsto \{m - j + 2\}$ and $\mathsf{self}_v \mapsto \{m - j + 3\}$ (min $m - t + 2$).
  - *Middle intervals:* $\mathsf{glob}(\mathsf{M}^u) \mapsto I_u(m) := [t + 2, m - t + 2]$ and $\mathsf{glob}(\mathsf{M}^v) \mapsto I_v(m) := [t + 3, m - t + 3]$ (each of cardinality $m - 2t + 1 \ge 2$).
  - *Middle self singletons:* if $\tau \in \{\mathsf{M}^u, \mathsf{M}^v\}$, then $\mathsf{self}_u \mapsto \{i + 2\}$ and $\mathsf{self}_v \mapsto \{i + 3\}$ for some $t + 1 \le i \le m - t - 1$, so both lie in $[t + 3, m - t + 2] = I_u(m) \cap I_v(m)$.

  Verify every pair $(\gamma_1, \gamma_2)$ using only $m \ge 2t + 1$ (equivalently $m - 2t \ge 1$):
  1. *Left vs. Left:* fixed integers independent of $m$.
  2. *Right vs. Right:* fixed offsets from $m$, so equality/inequality depends only on the offsets, not on $m$.
  3. *Left vs. Right (both present for a single $\tau$):* $\tau$ cannot be both an $\mathsf{L}$-tag and an $\mathsf{R}$-tag. If $\tau$ is an $\mathsf{L}$-tag (or $\mathsf{R}$), every Left value is $\le t + 3$ and every Right value (from $\mathsf{glob}$) is $\ge m - t + 3 \ge t + 4 > t + 3$. If $\tau$ is an $\mathsf{R}$-tag, every Left value (from $\mathsf{glob}$) is $\le t + 2$ and every Right value is $\ge m - t + 2 \ge t + 3 > t + 2$. Hence strictly disjoint: (1) false, (2) true.
  4. *Left singleton $\{d\}$ vs. $I_u(m), I_v(m)$:* since $|I_u|, |I_v| \ge 2$, (2) is always true. For (1): if $d \le t + 1$, disjoint from both; if $d = t + 2$, in $I_u(m)$ only; if $d = t + 3$, then $t + 3 \le m - t + 2$ (as $m - 2t \ge 1$), so in both $I_u(m)$ and $I_v(m)$. Independent of $m$.
  5. *Right singleton $\{d\}$ vs. $I_u(m), I_v(m)$:* symmetrically, (2) is always true; for (1): if $d \ge m - t + 4$, disjoint from both; if $d = m - t + 3$, in $I_v(m)$ only; if $d = m - t + 2$, then $m - t + 2 \ge t + 3$, so in both $I_u(m)$ and $I_v(m)$. Independent of $m$.
  6. *$I_u(m), I_v(m)$ vs. $I_u(m), I_v(m)$:* both have size $\ge 2$, and $I_u(m) \cap I_v(m) = [t + 3, m - t + 2]$ has size $m - 2t \ge 1$, so (1) and (2) are both true for all four pairs.
  7. *Middle self singleton $\{d\}$ ($\tau \in \{\mathsf{M}^u, \mathsf{M}^v\}$):* $d \in [t + 3, m - t + 2]$, so $\{d\}$ is disjoint from all $\mathsf{glob}$ Left singletons (max $t + 2$) and all $\mathsf{glob}$ Right singletons (min $m - t + 3$) and from $\{1\}$ ((1) false, (2) true), belongs to both $I_u(m)$ and $I_v(m)$ of size $\ge 2$ ((1) and (2) true), and compares identically against $\mathsf{self}_r, \mathsf{self}_u, \mathsf{self}_v$. $\square_{\text{Claim A2}}$

Finally, verify Lemma A for all node expressions $\phi$ with $\mathrm{nd}(\phi) \le t$ by structural induction on $\phi$:
- Atomic label $a$: true at all nodes of both trees.
- Boolean connectives $\neg, \wedge, \vee$: immediate by structural induction.
- $\langle \alpha \rangle$ ($\mathrm{nd}(\alpha) \le t$): by Claim A1, $\mathcal{T}_m, x \models \langle \alpha \rangle \iff \Delta_t(\alpha, \tau) \ne \emptyset$, independent of $m$.
- $\langle \alpha \odot \beta \rangle$ ($\odot \in \{=, \neq\}$, $\mathrm{nd}(\alpha), \mathrm{nd}(\beta) \le t$): by Claim A1,
  $$\mathcal{T}_m, x \models \langle \alpha \odot \beta \rangle \iff \exists \gamma_1 \in \Delta_t(\alpha, \tau),\, \exists \gamma_2 \in \Delta_t(\beta, \tau),\; \exists d_1 \in D_m(\gamma_1, x),\, \exists d_2 \in D_m(\gamma_2, x) : d_1 \odot d_2,$$
  which is identical for $m = n$ and $m = n'$ by Claim A2. $\square_{\text{Lemma A}}$

---

### Lemma B (Exact Separation at Nesting Depth $k + 1$)

Define recursively the node expressions $\theta_t, \eta_t$ ($t \ge 0$):
$$\theta_0 := \langle \uparrow \rangle \wedge \langle \downarrow \rangle \wedge \neg \langle \varepsilon = \uparrow\downarrow\downarrow \rangle, \qquad \eta_0 := \langle \uparrow \rangle \wedge \langle \downarrow \rangle \wedge \neg \langle \downarrow = \uparrow\downarrow \rangle,$$
$$\theta_{t+1} := \langle \varepsilon = \uparrow\downarrow[\theta_t]\downarrow \rangle, \qquad \eta_{t+1} := \langle \downarrow = \uparrow\downarrow[\eta_t] \rangle.$$
For every $k \in \mathbb{N}_0$, define
$$\Phi^{(2, 0)}_{k+1} := \langle \downarrow[\theta_k]\downarrow = \downarrow[\eta_k] \rangle, \quad \Phi^{(1, 1)}_{k+1} := \langle \uparrow\downarrow[\theta_k]\downarrow = \uparrow\downarrow[\eta_k] \rangle, \quad \Phi^{(0, 2)}_{k+1} := \langle \uparrow\uparrow\downarrow[\theta_k]\downarrow = \uparrow\uparrow\downarrow[\eta_k] \rangle,$$
and set $x_{2,0} := r$, $x_{1,1} := u_n$, $x_{0,2} := v_n$ in $\mathcal{T}_n$.

Then for every $k \in \mathbb{N}_0$:
1. $\mathrm{vd}(\theta_t) = \mathrm{vd}(\eta_t) = (1, 1)$ and $\mathrm{nd}(\theta_t) = \mathrm{nd}(\eta_t) = t$ for all $t \ge 0$.
2. For each $(r_0, s_0) \in \{(2, 0), (1, 1), (0, 2)\}$, $\mathrm{vd}(\Phi^{(r_0, s_0)}_{k+1}) = (r_0, s_0)$ and $\mathrm{nd}(\Phi^{(r_0, s_0)}_{k+1}) = k + 1$.
3. For every $n \ge 2k + 1$ and $0 \le t \le k$, $\llbracket \theta_t \rrbracket^{\mathcal{T}_n} = \{u_t\}$ and $\llbracket \eta_t \rrbracket^{\mathcal{T}_n} = \{u_{n - t}\}$.
4. For each $(r_0, s_0) \in \{(2, 0), (1, 1), (0, 2)\}$, $\mathcal{T}_{2k+1}, x_{r_0, s_0} \models \Phi^{(r_0, s_0)}_{k+1}$ whereas $\mathcal{T}_{2k+2}, x_{r_0, s_0} \not\models \Phi^{(r_0, s_0)}_{k+1}$.

**Proof.**
1. Direct calculation using the rules on p. 285:
   - $\mathrm{vd}(\theta_0) = \max\{(0, 1), (1, 0), (1, 1)\} = (1, 1)$, $\mathrm{nd}(\theta_0) = 0$; similarly for $\eta_0$.
   - Given $\mathrm{vd}(\theta_t) = (1, 1)$ and $\mathrm{nd}(\theta_t) = t$: $\mathrm{vd}([\theta_t]\downarrow) = \max\{(1, 1), (1, 0)\} = (1, 1)$, $\mathrm{vd}(\downarrow[\theta_t]\downarrow) = \max\{(0, 0), (2, 0)\} = (2, 0)$, $\mathrm{vd}(\uparrow\downarrow[\theta_t]\downarrow) = \max\{(0, 0), (1, 1)\} = (1, 1)$, so $\mathrm{vd}(\theta_{t+1}) = (1, 1)$ and $\mathrm{nd}(\theta_{t+1}) = 1 + t = t + 1$.
   - Given $\mathrm{vd}(\eta_t) = (1, 1)$ and $\mathrm{nd}(\eta_t) = t$: $\mathrm{vd}(\downarrow[\eta_t]) = (2, 0)$, $\mathrm{vd}(\uparrow\downarrow[\eta_t]) = (1, 1)$, so $\mathrm{vd}(\eta_{t+1}) = \max\{(1, 0), (1, 1)\} = (1, 1)$ and $\mathrm{nd}(\eta_{t+1}) = t + 1$.
2. From (1), $\mathrm{vd}(\downarrow[\theta_k]\downarrow) = \mathrm{vd}(\downarrow[\eta_k]) = (2, 0)$, $\mathrm{vd}(\uparrow\downarrow[\theta_k]\downarrow) = \mathrm{vd}(\uparrow\downarrow[\eta_k]) = (1, 1)$, and $\mathrm{vd}(\uparrow\uparrow\downarrow[\theta_k]\downarrow) = \mathrm{vd}(\uparrow\uparrow\downarrow[\eta_k]) = (0, 2)$, each with nesting depth $1 + k = k + 1$.
3. By induction on $t$:
   - *Base ($t = 0$):* $\langle \uparrow \rangle \wedge \langle \downarrow \rangle$ selects precisely $\{u_0, \dots, u_n\}$. For $u_i$, $\uparrow\downarrow\downarrow$ reaches $\{v_0, \dots, v_n\}$ with data values $[3, n + 3]$, so $\mathrm{data}(u_i) = i + 2 \notin [3, n + 3] \iff i = 0$. Similarly, $\downarrow$ reaches $\{v_i\}$ (data $i + 3$) and $\uparrow\downarrow$ reaches $\{u_0, \dots, u_n\}$ (data $[2, n + 2]$), so $i + 3 \notin [2, n + 2] \iff i = n$.
   - *Step ($t \to t + 1$):* By IH, $\theta_t$ holds uniquely at $u_t$ and $\eta_t$ holds uniquely at $u_{n - t}$. For $\theta_{t+1}$ to hold at $w$, $w$ must have a parent (so $w \ne r$) and a sibling matching $\theta_t$ (hence $w$'s parent is $r$, so $w = u_i$), and $\mathrm{data}(u_i) = \mathrm{data}(v_t)$, i.e., $i + 2 = t + 3$, i.e., $i = t + 1$. For $\eta_{t+1}$ to hold at $w$, $w$ must have a child (so $w \ne v_i$) and a parent matching the parent of $u_{n-t}$ (so $w = u_i$), and $\mathrm{data}(v_i) = \mathrm{data}(u_{n-t})$, i.e., $i + 3 = n - t + 2$, i.e., $i = n - t - 1$.
4. From $x_{2,0} = r$, $x_{1,1} = u_n$, and $x_{0,2} = v_n$, the prefixes $\lambda$, $\uparrow$, and $\uparrow\uparrow$ reach precisely $\{r\}$; then by (3), $\downarrow[\theta_k]\downarrow$ reaches $\{v_k\}$ (data $k + 3$) and $\downarrow[\eta_k]$ reaches $\{u_{n-k}\}$ (data $n - k + 2$). Hence $\mathcal{T}_n, x_{r_0, s_0} \models \Phi^{(r_0, s_0)}_{k+1} \iff k + 3 = n - k + 2 \iff n = 2k + 1$. $\square_{\text{Lemma B}}$

**Proof of inclusion (1) ($\equiv^{\downarrow\uparrow}_{r, s, k} \supsetneq \equiv^{\downarrow\uparrow}_{r, s, k+1}$ for $r + s \ge 2$):**
Choose $(r_0, s_0) \in \{(2, 0), (1, 1), (0, 2)\}$ with $(r_0, s_0) \le (r, s)$: take $(2, 0)$ if $r \ge 2$, $(0, 2)$ if $s \ge 2$, and $(1, 1)$ if $r = s = 1$. Since $\tau_k(2k+1, x_{r_0, s_0}) = \tau_k(2k+2, x_{r_0, s_0})$ (equal to $\mathsf{R}$, $\mathsf{R}_0^u$, or $\mathsf{R}_0^v$, respectively), Lemma A gives $(\mathcal{T}_{2k+1}, x_{r_0, s_0}) \equiv^{\downarrow\uparrow}_{r, s, k} (\mathcal{T}_{2k+2}, x_{r_0, s_0})$. By Lemma B(2, 4), $\Phi^{(r_0, s_0)}_{k+1}$ has $\mathrm{vd} = (r_0, s_0) \le (r, s)$ and $\mathrm{nd} = k + 1$ and separates the two pointed trees. $\square$

---

## Part 2: Strict Vertical-Depth Separations (Inclusions (2) and (3))

### Lemma C (Vertical Depth Window Locality)

*Let $\mathcal{T}, \mathcal{T}'$ be data trees, let $x \in T$ and $x' \in T'$, and let $r, s \in \mathbb{N}_0$. Denote the depth of a node $z$ from the root by $d(z)$, and let $\mathcal{T}|^s_r x$ denote the induced sub-data-tree on the connected component of $x$ within $\{z \in T : d(x) - s \le d(z) \le d(x) + r\}$ (cf. p. 292). If there is a data-tree isomorphism $f : \mathcal{T}|^s_r x \to \mathcal{T}'|^s_r x'$ with $f(x) = x'$ (preserving labels, child edges, and data equalities/inequalities), then $\mathcal{T}, x \equiv^{\downarrow\uparrow}_{r, s, k} \mathcal{T}', x'$ for every $k \in \mathbb{N}_0$.*

**Proof.** Let $W$ and $W'$ be the domains of $\mathcal{T}|^s_r x$ and $\mathcal{T}'|^s_r x'$, respectively. Because $f$ is a rooted-tree isomorphism mapping the root of $W$ to the root of $W'$ and $x$ to $x'$, we have $\min(d(x), s) = \min(d(x'), s)$, and hence $d(y) - d(x) = d(f(y)) - d(x')$ for all $y \in W$. There are two cases:
- If $d(x) < s$, then the root of $\mathcal{T}$ lies in $W$ at distance $d(x)$ above $x$, so $d(x') = d(x)$ and $d(y) = d(f(y))$ for all $y \in W$ (in particular, $d(y) = 0 \iff d(f(y)) = 0$, preserving parent absence at the root).
- If $d(x) \ge s$, then the root of $W$ lies at distance exactly $s$ above $x$, so $d(x') \ge s$ as well; thus whenever $y \in W$ satisfies $d(y) - b \ge d(x) - s$ for some $b \ge 1$, both $d(y) \ge d(x) - s + b \ge 1$ and $d(f(y)) = d(x') + (d(y) - d(x)) \ge s + (b - s) = b \ge 1$, so both $y$ and $f(y)$ have parents lying inside $W$ and $W'$, respectively, with $f(\mathrm{parent}(y)) = \mathrm{parent}(f(y))$.

Flattening path composition by associativity to match p. 285's right-associated $\mathrm{vd}$ recursion, prove by simultaneous structural induction on node expressions $\phi$ and path expressions $\alpha$ that for every $y \in W$:
- if $\mathrm{vd}(\phi) = (a, b)$ satisfies $d(x) - s \le d(y) - b$ and $d(y) + a \le d(x) + r$, then $\mathcal{T}, y \models \phi \iff \mathcal{T}', f(y) \models \phi$;
- if $\mathrm{vd}(\alpha) = (a, b)$ satisfies $d(x) - s \le d(y) - b$ and $d(y) + a \le d(x) + r$, then $\llbracket \alpha \rrbracket^{\mathcal{T}}(y) \subseteq W$ and $\llbracket \alpha \rrbracket^{\mathcal{T}'}(f(y)) = f(\llbracket \alpha \rrbracket^{\mathcal{T}}(y))$.

Check each constructor using the rules on p. 285:
- $c \in \mathbb{A}$, $\lambda$, $\varepsilon$, $\neg$, $\wedge$, $\vee$, $\alpha \cup \beta$, $\langle \alpha \rangle$, $\langle \alpha \odot \beta \rangle$: immediate since $f$ preserves labels and data equalities/inequalities, and $\max$ bounds keep subformulas within the same depth window (taking $\mathrm{vd}(\alpha \cup \beta) = \max\{\mathrm{vd}(\alpha), \mathrm{vd}(\beta)\}$, consistent with p. 276's union elimination).
- $[\psi]\beta$: $\mathrm{vd}([\psi]\beta) = \max\{\mathrm{vd}(\psi), \mathrm{vd}(\beta)\}$, so both $\psi$ and $\beta$ satisfy the window inequality at $y$.
- $\downarrow\beta$: $\mathrm{vd}(\downarrow\beta) = (a, b)$ has $a = a_\beta + 1 \ge 1$ and $b = \max\{0, b_\beta - 1\} \ge 0$. Thus $d(y) + 1 \le d(y) + a \le d(x) + r$, so every child $z$ of $y$ in $\mathcal{T}$ lies in $W$ (and similarly every child of $f(y)$ in $\mathcal{T}'$ lies in $W'$), and $f$ maps children of $y$ bijectively to children of $f(y)$. Moreover, at $z$ ($d(z) = d(y) + 1$), $d(z) + a_\beta = d(y) + a \le d(x) + r$ and $d(z) - b_\beta = d(y) - (b_\beta - 1) \ge d(y) - b \ge d(x) - s$, so the IH applies to $\beta$ at $z$. (Base $\downarrow = \downarrow\lambda$ is included.)
- $\uparrow\beta$: symmetrically, $b = b_\beta + 1 \ge 1$ and $a = \max\{0, a_\beta - 1\} \ge 0$. Thus $d(y) - 1 \ge d(y) - b \ge d(x) - s$, so by the two-case analysis above, $y$ has a parent $z$ in $\mathcal{T}$ iff $f(y)$ has a parent $z'$ in $\mathcal{T}'$, and when they exist we have $z \in W$, $z' = f(z) \in W'$, and $d(z) = d(y) - 1$, where the IH applies to $\beta$ (since $d(z) - b_\beta = d(y) - b \ge d(x) - s$ and $d(z) + a_\beta = d(y) + (a_\beta - 1) \le d(y) + a \le d(x) + r$).

Setting $y := x$ gives the claim for all $\phi$ with $\mathrm{vd}(\phi) \le (r, s)$ (and arbitrary $\mathrm{nd}(\phi)$). $\square_{\text{Lemma C}}$

- **Proof of inclusion (2) ($\equiv^{\downarrow\uparrow}_{r, s, k} \supsetneq \equiv^{\downarrow\uparrow}_{r+1, s, k}$):** For any $r, s, k \in \mathbb{N}_0$, let $P_\ell$ be the finite single-path data tree on nodes $0 \to 1 \to \dots \to \ell$, all labeled $a$, with $\mathrm{data}(i) := i + 1$. Pointed at root $0$, the depth-$[0, r]$ windows of $(P_r, 0)$ and $(P_{r+1}, 0)$ are isomorphic via $i \mapsto i$, so $(P_r, 0) \equiv^{\downarrow\uparrow}_{r, s, k} (P_{r+1}, 0)$ by Lemma C. Meanwhile $\langle \downarrow^{r+1} \rangle$ has $\mathrm{vd} = (r + 1, 0) \le (r + 1, s)$ and $\mathrm{nd} = 0 \le k$, is true at $(P_{r+1}, 0)$, and is false at $(P_r, 0)$.

- **Proof of inclusion (3) ($\equiv^{\downarrow\uparrow}_{r, s, k} \supsetneq \equiv^{\downarrow\uparrow}_{r, s+1, k}$):** For any $r, s, k \in \mathbb{N}_0$, let $P'_\ell$ be the finite single-path data tree on nodes $0 \to 1 \to \dots \to \ell$, all labeled $a$, with $\mathrm{data}(i) := \ell - i + 1$. Pointed at the bottom leaf $\ell$, the windows of upward distance $\le s$ (i.e., $\{0, \dots, s\}$ in $P'_s$ and $\{1, \dots, s + 1\}$ in $P'_{s+1}$) are isomorphic via $i \mapsto i + 1$, so $(P'_s, s) \equiv^{\downarrow\uparrow}_{r, s, k} (P'_{s+1}, s + 1)$ by Lemma C. Meanwhile $\langle \uparrow^{s+1} \rangle$ has $\mathrm{vd} = (0, s + 1) \le (r, s + 1)$ and $\mathrm{nd} = 0 \le k$, is true at $(P'_{s+1}, s + 1)$, and is false at $(P'_s, s)$. $\square$

Combining inclusions (1)–(3) yields Conjecture 43 for every $(r, s, k) < (r', s', k')$ with $r + s \ge 2$ (and since all witnessing trees $\mathcal{T}_n, P_\ell, P'_\ell$ are finite, the result holds over both finite and arbitrary data trees). $\square$

---

## Scope and Non-Claims

- This proof settles Conjecture 43 (p. 310) of Figueira, Figueira, and Areces (*JAIR* **53**, 2015) over both **finite** and **arbitrary** data trees, for all $r, s, k, r', s', k' \in \mathbb{N}_0$ with $r + s \ge 2$ and $(r, s, k) < (r', s', k')$ (and for any nonempty finite label alphabet $\mathbb{A}$).
- Note that the authors' inline sketch on p. 310 proposed separating $\mathcal{T}_k$ from $\mathcal{T}_{k+1}$; our proof instead uses $\mathcal{T}_{2k+1}$ vs. $\mathcal{T}_{2k+2}$ (with data values shifted into $\mathbb{N} = \{1, 2, \dots\}$), because at $n = k$ the two trees are already distinguishable at smaller nesting depth (e.g., $\mathcal{T}_1$ vs. $\mathcal{T}_2$ at $k = 1$ fails already at $\mathrm{nd} = 1$, and $\mathcal{T}_2$ vs. $\mathcal{T}_3$ fails at $\mathrm{nd} = 1$ too).
- It does **not** treat $r + s \le 1$ (where no path expression combines both $\downarrow$ and $\uparrow$ axes, so the nesting-depth hierarchy collapses to a finite depth bound) or the horizontal axes $\rightarrow, \leftarrow$ discussed in §6.
- Nothing in this document has been externally peer-reviewed or formalized in Lean 4.
