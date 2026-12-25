# Counterexample: Refutation of Zantema's `tail`-Extension Conjecture

Target source: Hans Zantema, *Well-definedness of Streams by Transformation and Termination*, *Logical Methods in Computer Science* **6**(3:21):1–27 (2010) (`doi:10.2168/LMCS-6(3:21)2010`, [`lmcs.episciences.org/1107/pdf`](https://lmcs.episciences.org/1107/pdf), `CC-BY-ND 2.0` p. 27; byte-identical to `arXiv:1008.2590`), Section 9 *Conclusions and Further Research* (p. 26). *(Note: `verify.py` uses identifier `tl` for $\mathsf{tail}$.)*

## 1. Definitions and Satisfaction Semantics (Section 2, Definitions 2.1–2.4, pp. 5–7; Lemma 5.5 proof, p. 15; Section 8, pp. 19–20)

Let $D = \{0, 1\}$, $\Sigma_d = \{0, 1\}$ (both constants of type $d$), $R_d = \emptyset$, and $D^\omega := \{s : \mathbb{N} \to D\}$. Write $0^\omega, 1^\omega \in D^\omega$ for the constant streams, and $d : s$ (resp. $1^m : s$) for prepending $d$ (resp. $m$ copies of $1$) to $s$.

A stream specification $(\Sigma_d, \Sigma_s, R_d, R_s)$ is *proper* (Definition 2.1, p. 6) if every equation in $R_s$ has the shape $f(u_1, \dots, u_n, t_1, \dots, t_m) = t$ where: (i) $f \in \Sigma_s$ has type $d^n \times s^m \to s$; (ii) each $t_i$ is either a variable $\sigma$ of sort $s$ or $x : \sigma$ ($x$ variable of sort $d$, $\sigma$ variable of sort $s$); (iii) $t$ is a term of sort $s$; (iv) $R_s \cup R_d$ is orthogonal (left-linear and non-overlapping); (v) every $f(u_1, \dots, u_n, u_{n+1} : t_1, \dots, u_{n+m} : t_m)$ with $u_1, \dots, u_{n+m} \in D$ matches the LHS of an equation in $R_s$.

A *stream model* $(S, ([f])_{f \in \Sigma_s})$ has $S \subseteq D^\omega$ and $[f] : D^n \times S^m \to S$; it is *term-generated* if $S = \{[t] \mid t \in \mathbf{T}_s(\Sigma_s)\}$, where $\mathbf{T}_s(\Sigma_s)$ is the set of ground terms of sort $s$ over $\Sigma_d \cup \Sigma_s \cup \{:\}$. A specification is *well-defined* if it is satisfied by **exact count $1$** term-generated stream model (Definition 2.4, p. 7).

**Clarifying satisfaction semantics:** Reading the VoR paper carefully exposes an internal tension between the formal definition and the worked examples:
- **Reading C (literal Definitions 2.3–2.4, p. 7 + Section 8, pp. 19–20 & Section 9, p. 26):** Satisfaction requires $[\ell\rho] = [r\rho]$ only for ground substitutions $\rho$ to $\mathbf{T}$ (explicitly confirmed in the Lemma 5.5 proof, p. 15), while adding $\mathsf{tail}(x:\sigma) = \sigma$ is taken to force closure of $S$ under semantic tail $[\mathsf{tail}](d:s) = s$. (Note that requiring $\rho : \mathrm{Var}_s \to S$ is equivalent since $S = \{[t] \mid t \in \mathbf{T}_s\}$.)
- **Reading A (open-substitution variant, cf. Example 3, p. 12):** Example 3 contrasts $S = \{[t] \mid t \in \mathbf{T}_s\}$ against $S = D^\omega$ under open valuations; Reading A keeps term-generated models per Definition 2.4 (p. 7) while requiring an extension $([\tilde{f}])_{f \in \Sigma_s}$ to $D^\omega$ such that $[\ell\rho] = [r\rho]$ for all valuations $\rho : \mathrm{Var}_d \to D, \mathrm{Var}_s \to D^\omega$. (Under Reading A, Zantema's own `Fib` example, Section 3 p. 8 / Section 8 & Example 7 pp. 19–21, is indeed well-defined, unlike under literal ground-substitution satisfaction without semantic-tail closure — see §4.)

**Both** Reading A and Reading C are **refuted** by explicit proper boolean stream specifications: §2 refutes the `⇒` direction under Reading A (9-rule $\mathcal{S}$ well-defined, $\mathcal{S}_{\mathsf{tail}}$ has $2^{\aleph_0}$ models), and §3 refutes the `⇐` direction under Reading C (5-rule $\mathcal{S}_0$ not well-defined, $(\mathcal{S}_0)_{\mathsf{tail}}$ well-defined). Section 4 notes that pure literal ground-substitution satisfaction without semantic-tail closure (Reading B) fails even on `Fib`.

## 2. Main Refutation (Reading A): $\mathcal{S}$ Well-Defined, $\mathcal{S}_{\mathsf{tail}}$ Has $2^{\aleph_0}$ Models

Define the boolean stream specification $\mathcal{S} = (\Sigma_d, \Sigma_s, \emptyset, R_s)$ with $\Sigma_d = \{0, 1\}$, $R_d = \emptyset$,
$$\Sigma_s := \{z : s,\; c : s,\; h : s \to s,\; k : s \to s,\; k_1 : d \times s \to s,\; g : s \to s,\; g_1 : d \times s \to s\} \qquad (\mathsf{tail} \notin \Sigma_s),$$
and the $9$ equations $R_s$:
$$
\begin{aligned}
z &= 0 : z, & c &= h(c), & h(x : \sigma) &= 0 : 1 : k(\sigma), \\
k(x : \sigma) &= k_1(x, \sigma), & k_1(0, \sigma) &= 0 : 1 : k(\sigma), & k_1(1, \sigma) &= 1 : k(\sigma), \\
g(x : \sigma) &= g_1(x, \sigma), & g_1(0, \sigma) &= 0 : z, & g_1(1, \sigma) &= g(\sigma).
\end{aligned}
$$
Let $\mathcal{S}_{\mathsf{tail}} := (\Sigma_d, \Sigma_s \cup \{\mathsf{tail}\}, \emptyset, R_s \cup \{\mathsf{tail}(x : \sigma) = \sigma\})$.

### 2.1. $\mathcal{S}$ (and $\mathcal{S}_{\mathsf{tail}}$) Are Proper
Check conditions (i)–(v) of Definition 2.1 (p. 6):
- (i) Types match $\Sigma_s$ (and $\mathsf{tail} : s \to s$).
- (ii) Every stream argument in every LHS is either a variable $\sigma$ (`k1`, `g1`) or $x : \sigma$ (`h`, `k`, `g`, `tail`).
- (iii) Every RHS is a well-sorted term of sort $s$.
- (iv) Every LHS is left-linear. The root symbols of `z, c, h, k, g, tail` are pairwise distinct and appear once each; `k1` has two LHSs `k1(0, \sigma)` and `k1(1, \sigma)` with distinct data constants $0 \neq 1$; `g1` has `g1(0, \sigma)` and `g1(1, \sigma)` with $0 \neq 1$; no defined symbol of $\Sigma_s$ appears properly inside any LHS (`:` is a constructor). Hence $R_s$ and $R_s \cup \{\mathsf{tail}(x:\sigma)=\sigma\}$ are orthogonal.
- (v) For every $f \in \Sigma_s$ and every $u_i \in \{0, 1\}$, $f(u_1, \dots, u_n, u_{n+1}:t_1, \dots)$ matches an LHS (exhausting both $0$ and $1$ for `k1, g1`, and matching `x:\sigma` for `h, k, g, tail`).

### 2.2. $\mathcal{S}$ Is Well-Defined (Exact Count $1$ Term-Generated Model)

Define the morphism $\phi : D^\omega \to D^\omega$ replacing each `0` by `01` and each `1` by `1`: formally, $\phi(0 : s) = 0 : 1 : \phi(s)$ and $\phi(1 : s) = 1 : \phi(s)$ (uniquely determined at every index by strong induction).

**Uniqueness.** Let $(S, ([f])_{f \in \Sigma_s})$ be any term-generated stream model satisfying $\mathcal{S}$ under Reading A, with $D^\omega$-extension $([\tilde{f}])_{f \in \Sigma_s}$.
1. **Unique $[\tilde{z}]$:** $z = 0 : z$ gives $[\tilde{z}](0) = 0$ and $[\tilde{z}](i) = [\tilde{z}](i-1)$ for $i \ge 1$, so $[\tilde{z}] = 0^\omega$.
2. **Unique $[\tilde{k}], [\tilde{k}_1], [\tilde{h}]$ on $D^\omega$:** For every $s \in D^\omega$, writing $s = 0 : s'$ gives $[\tilde{k}](s) = [\tilde{k}_1](0, s') = 0 : 1 : [\tilde{k}](s')$, and writing $s = 1 : s'$ gives $[\tilde{k}](s) = [\tilde{k}_1](1, s') = 1 : [\tilde{k}](s')$. By strong induction on $i \ge 0$, $[\tilde{k}](s)(i) = \phi(s)(i)$ for **all** $s \in D^\omega$ and **all** $i \ge 0$:
   - If $s = 0 : s'$: index $0$ is $0 = \phi(s)(0)$; index $1$ is $1 = \phi(s)(1)$; index $i \ge 2$ is $[\tilde{k}](s')(i-2) = \phi(s')(i-2) = \phi(s)(i)$ by IH.
   - If $s = 1 : s'$: index $0$ is $1 = \phi(s)(0)$; index $i \ge 1$ is $[\tilde{k}](s')(i-1) = \phi(s')(i-1) = \phi(s)(i)$ by IH.
   Hence $[\tilde{k}] = \phi$, $[\tilde{k}_1](0, s) = 0 : 1 : \phi(s)$, $[\tilde{k}_1](1, s) = 1 : \phi(s)$, and $[\tilde{h}](d : s) = 0 : 1 : \phi(s)$ for all $d \in D, s \in D^\omega$.
3. **Unique $[\tilde{c}] = 0 : 1^\omega$:** Write $[\tilde{c}] = d_0 : s$. From $c = h(c)$ we get $d_0 : s = [\tilde{h}](d_0 : s) = 0 : 1 : \phi(s)$, so $d_0 = 0$ and $s = 1 : \phi(s)$. We prove by induction on $m \ge 1$ that $s = 1^m : s_m$ for some $s_m \in D^\omega$:
   - $m = 1$: $s = 1 : \phi(s)$.
   - $m \to m + 1$: Assume $s = 1^m : s_m$. Since $\phi(1^m : s_m) = 1^m : \phi(s_m)$ (trivial induction on $m$), $s = 1 : \phi(s) = 1^{m+1} : \phi(s_m)$.
   Therefore $s(i) = 1$ for all $i \ge 0$, so $s = 1^\omega$ and $[\tilde{c}] = 0 : 1^\omega$.
4. **$[\tilde{g}](s) = [\tilde{g}_1](d, s) = 0^\omega$ for every $s \in D^\omega$ containing at least one `0`:**
   Let $m \ge 0$ be the least index with $s(m) = 0$, so $s = 1^m : 0 : v$. By induction on $m$:
   - $m = 0$: $[\tilde{g}](0 : v) = [\tilde{g}_1](0, v) = 0 : [\tilde{z}] = 0^\omega$.
   - $m \to m + 1$: $[\tilde{g}](1 : 1^m : 0 : v) = [\tilde{g}_1](1, 1^m : 0 : v) = [\tilde{g}](1^m : 0 : v) = 0^\omega$ by IH.
   Then $[\tilde{g}_1](0, s) = 0 : [\tilde{z}] = 0^\omega$ and $[\tilde{g}_1](1, s) = [\tilde{g}](s) = 0^\omega$.
5. **Every $[t]$ ($t \in \mathbf{T}_s(\Sigma_s)$) contains at least one `0` and is uniquely determined:** By structural induction on $t$:
   - $t = z$: $[z] = 0^\omega$ (unique, `0` at index $0$).
   - $t = c$: $[c] = 0 : 1^\omega$ (unique, `0` at index $0$).
   - $t = 0 : u$: $[0 : u] = 0 : [u]$ (unique by IH, `0` at index $0$).
   - $t = 1 : u$: $[1 : u] = 1 : [u]$ (unique by IH, contains `0` since $[u]$ does by IH).
   - $t = h(u)$: $[h(u)] = 0 : 1 : \phi(\mathsf{tail}([u]))$ (unique by IH, `0` at index $0$).
   - $t = k(u)$: $[k(u)] = \phi([u])$ (unique by IH; since $[u]$ has a `0`, $\phi([u])$ has a `0` because $\phi(0) = 01$).
   - $t = k_1(0, u)$ (resp. $k_1(1, u)$): $0 : 1 : \phi([u])$ (resp. $1 : \phi([u])$), unique by IH and containing `0`.
   - $t = g(u)$: since $[u]$ contains `0` (IH), by (4) $[g(u)] = 0^\omega$ (unique, contains `0`).
   - $t = g_1(d, u)$: since $[u]$ contains `0` (IH), by (4) $[g_1(d, u)] = 0^\omega$ (unique, contains `0`).

   Therefore $S = \{[t] \mid t \in \mathbf{T}_s(\Sigma_s)\}$ (which does **not** contain $1^\omega$), and the restriction of every $[f]$ to $D^n \times S^m$, are **uniquely determined**.

**Existence.** Setting $[\tilde{z}] = 0^\omega$, $[\tilde{c}] = 0 : 1^\omega$, $[\tilde{k}] = \phi$, $[\tilde{k}_1](0, s) = 0 : 1 : \phi(s)$, $[\tilde{k}_1](1, s) = 1 : \phi(s)$, $[\tilde{h}](d : s) = 0 : 1 : \phi(s)$, $[\tilde{g}](s) = 0^\omega$, and $[\tilde{g}_1](d, s) = 0^\omega$ on all of $D^\omega$ satisfies all $9$ equations identically (check `c = h(c)`: $\phi(1^\omega) = 1^\omega$, so $0:1:\phi(1^\omega) = 0:1^\omega = [\tilde{c}]$; `g(x:s) = g1(x,s)`: $0^\omega = 0^\omega$; all others immediate). Restricting to $S = \{[t] \mid t \in \mathbf{T}_s(\Sigma_s)\}$ gives a valid term-generated stream model. Hence **$\mathcal{S}$ is well-defined**.

### 2.3. $\mathcal{S}_{\mathsf{tail}}$ Is NOT Well-Defined ($2^{\aleph_0}$ Distinct Term-Generated Models)

For **any** stream $s^* \in D^\omega$, define an interpretation $\mathcal{M}_{s^*}$ on $D^\omega$ with the same $[\tilde{z}], [\tilde{c}], [\tilde{h}], [\tilde{k}], [\tilde{k}_1]$ as in §2.2, $[\widetilde{\mathsf{tail}}](d : s) := s$, and:
$$
[\tilde{g}]_{s^*}(s) := \begin{cases} s^* & \text{if } s = 1^\omega, \\ 0^\omega & \text{if } s \neq 1^\omega, \end{cases}
\qquad
[\tilde{g}_1]_{s^*}(0, s) := 0^\omega,
\qquad
[\tilde{g}_1]_{s^*}(1, s) := [\tilde{g}]_{s^*}(s).
$$
Verify all $10$ equations of $\mathcal{S}_{\mathsf{tail}}$ for all $d \in D, s \in D^\omega$:
- The $6$ equations for `z, c, h, k, k1` do not mention `g, g1, tail`, so they hold as in §2.2.
- `tail(x : \sigma) = \sigma`: $[\widetilde{\mathsf{tail}}](d : s) = s$.
- `g1(0, \sigma) = 0 : z`: $[\tilde{g}_1]_{s^*}(0, s) = 0^\omega = 0 : 0^\omega = 0 : [\tilde{z}]$.
- `g1(1, \sigma) = g(\sigma)`: $[\tilde{g}_1]_{s^*}(1, s) = [\tilde{g}]_{s^*}(s)$ by definition.
- `g(x : \sigma) = g1(x, \sigma)`:
  - If $d = 0$: $0 : s \neq 1^\omega$, so $[\tilde{g}]_{s^*}(0 : s) = 0^\omega = [\tilde{g}_1]_{s^*}(0, s)$.
  - If $d = 1$: $1 : s = 1^\omega \iff s = 1^\omega$, so $[\tilde{g}]_{s^*}(1 : s) = [\tilde{g}]_{s^*}(s) = [\tilde{g}_1]_{s^*}(1, s)$.

Let $(S_{s^*}, [\cdot]_{s^*})$ be the restriction of $\mathcal{M}_{s^*}$ to $S_{s^*} := \{[t]_{s^*} \mid t \in \mathbf{T}_s(\Sigma_s \cup \{\mathsf{tail}\})\}$. Then $(S_{s^*}, [\cdot]_{s^*})$ is a valid term-generated stream model satisfying $\mathcal{S}_{\mathsf{tail}}$ (note $S_{s^*}$ is closed under every $[f]_{s^*}$ by the Definition 2.2 remark, p. 7). On the ground term $g(\mathsf{tail}(c)) \in \mathbf{T}_s(\Sigma_s \cup \{\mathsf{tail}\})$, we have:
$$[g(\mathsf{tail}(c))]_{s^*} = [\tilde{g}]_{s^*}([\widetilde{\mathsf{tail}}](0 : 1^\omega)) = [\tilde{g}]_{s^*}(1^\omega) = s^*.$$
Therefore for distinct $s^* \neq t^*$ in $D^\omega$ (e.g., $s^* = 0^\omega$ and $t^* = 1^\omega$), $(S_{s^*}, [\cdot]_{s^*})$ and $(S_{t^*}, [\cdot]_{t^*})$ are **distinct** term-generated stream models of $\mathcal{S}_{\mathsf{tail}}$! (There are $2^{\aleph_0}$ distinct term-generated models.) Hence **$\mathcal{S}_{\mathsf{tail}}$ is not well-defined**, refuting the conjecture. $\square$

## 3. Refutation of the Converse Under Zantema's Literal Semantics (Reading C)

Under Zantema's literal ground-substitution definition (Definitions 2.3–2.4, p. 7, confirmed in the Lemma 5.5 proof, p. 15: $[\ell\rho] = [r\rho]$ only for ground substitutions $\rho$ to $\mathbf{T}$) combined with Section 8's stated effect of adding $\mathsf{tail}(x:\sigma)=\sigma$ (pp. 19–20, Lemma 8.1 proof p. 20; Section 9 p. 26: $S_{\mathsf{tail}}$ is closed under semantic tail $[\mathsf{tail}](d : s) = s$ for all $d : s \in S_{\mathsf{tail}}$), consider the 5-rule proper boolean sub-specification $\mathcal{S}_0 = (\{0, 1\}, \{c, h, k, k_1\}, \emptyset, R_0)$:
$$c = h(c),\quad h(x:\sigma) = 0:1:k(\sigma),\quad k(x:\sigma) = k_1(x,\sigma),\quad k_1(0,\sigma) = 0:1:k(\sigma),\quad k_1(1,\sigma) = 1:k(\sigma).$$

- **$\mathcal{S}_0$ is NOT well-defined under Reading C:**
  - Model $\mathcal{N}_1$: $[c]_1 = 0:1^\omega$, $[k]_1 = \phi$, $[k_1]_1(0, s) = 0:1:\phi(s)$, $[k_1]_1(1, s) = 1:\phi(s)$, $[h]_1(d:s) = 0:1:\phi(s)$. Valid for all ground substitutions.
  - Model $\mathcal{N}_2$: $[c]_2 = 0:0:1^\omega$, $[k]_2 = \phi$, $[k_1]_2(0, s) = 0:1:\phi(s)$, $[k_1]_2(1, s) = 1:\phi(s)$, $[h]_2(0:0:1^\omega) = 0:0:1^\omega$, and $[h]_2(s) = 0:1:\phi(\mathsf{tail}(s))$ for all $s \neq 0:0:1^\omega$.
    By structural induction on $t \in \mathbf{T}_s(\{c, h, k, k_1\})$, **every** $[t]_2$ contains **at least two** `0`s: `c` has $2$; `0:u` has $\ge 3$; `1:u` has $\ge 2$; `k(u)` preserves `#0` (since $\phi(0)=01, \phi(1)=1$); `k1(0, u)` has $\ge 3$ and `k1(1, u)` has $\ge 2$; for `h(u)`, if $[u]_2 = 0:0:1^\omega$ then $[h(u)]_2 = 0:0:1^\omega$ has $2$ zeros, while if $[u]_2 \neq 0:0:1^\omega$ then $\mathsf{tail}([u]_2)$ has $\ge 1$ zero by IH so $[h(u)]_2 = 0:1:\phi(\mathsf{tail}([u]_2))$ has $\ge 2$ zeros! Hence NO ground term $t$ satisfies $[t]_2 = 0:1^\omega$, so NO ground substitution $\rho$ has $[x\rho : \sigma\rho]_2 = 0:0:1^\omega = [c]_2$! Thus $h(x:\sigma) = 0:1:k(\sigma)$ holds for **all** ground substitutions $\rho$, while $[c]_2 = 0:0:1^\omega \neq 0:1^\omega = [c]_1$!
- **$(\mathcal{S}_0)_{\mathsf{tail}}$ IS well-defined under Reading C:**
  - *Uniqueness:* Semantic-tail closure ensures that whenever $d : s \in S_{\mathsf{tail}}$, we have $s = [\mathsf{tail}](d : s) \in S_{\mathsf{tail}}$ (so there is a ground term representing $s$), forcing $[k](s) = \phi(s)$ for all $s \in S_{\mathsf{tail}}$ (by strong induction on coordinate $i$, as in §2.2(2)), $[h](d : s) = 0:1:\phi(s)$ for all $d : s \in S_{\mathsf{tail}}$ (using semantic-tail closure on $h(x:\sigma) = 0:1:k(\sigma)$), and hence $[c] = 0:1^\omega$ uniquely (by the exact induction of §2.2(3)).
  - *Existence:* Restricting $\mathcal{N}_1$ augmented with semantic tail $[\mathsf{tail}](d : s) = s$ to $S_{\mathsf{tail}} := \{[t]_1 \mid t \in \mathbf{T}_s(\{c, h, k, k_1, \mathsf{tail}\})\}$ gives a valid term-generated stream model of $(\mathcal{S}_0)_{\mathsf{tail}}$.

Thus the converse fails under Reading C as well. $\square$

## 4. Remark on Pure Literal Ground-Substitution Satisfaction (Reading B)

If one interprets Definitions 2.3–2.4 (p. 7) purely literally *without* semantic-tail closure on $\mathsf{tail}$, then even Zantema's own Fibonacci specification (Section 3 p. 8 / Section 8 & Example 7 pp. 19–21: `fib = f(fib)`, `f(x:\sigma) = g(x, \sigma)`, `g(0, \sigma) = 0:1:f(\sigma)`, `g(1, \sigma) = 0:f(\sigma)`) admits a second term-generated model with $[\mathsf{Fib}] = 0:1^\omega$, $[f](0:1^\omega) = 0:1^\omega$, $[f](0:s) = 0:1:[f](s)$ for $s \neq 1^\omega$, $[f](1:s) = 0:[f](s)$ (uniquely determined coinductively; explicitly $[f](u \cdot 0:1^\omega) = \phi_{\mathrm{fib}}(u) \cdot 0:1^\omega$ and $[f](s) = \phi_{\mathrm{fib}}(s)$ otherwise, where $\phi_{\mathrm{fib}}(0)=01, \phi_{\mathrm{fib}}(1)=0$), $[g](0, s) = 0:1:[f](s)$, and $[g](1, s) = 0:[f](s)$ (every ground term in that model contains at least one `0`, so no ground term equals $1^\omega$, and therefore `f(x:\sigma) = g(x, \sigma)` holds for all ground substitutions). This confirms that Reading C (used in §3) or Reading A (used in §2) is the intended semantics of Section 9 (p. 26).
