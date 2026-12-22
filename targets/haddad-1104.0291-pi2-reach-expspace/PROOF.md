# Reachability for $\Pi^2$-Nets Is $\mathrm{EXPSPACE}$-Complete

**Target:** `targets/haddad-1104.0291-pi2-reach-expspace/` (`arXiv:1104.0291v2`, `sect3_qanalysis.tex` L512–513 & `sect6_conclusion.tex` L24–25; *Petri Nets 2011*, LNCS **6709**, pp. 288–307; *Fund. Inf.* **122**(1–2):147–172, 2013, `doi:10.3233/FI-2013-786` [1]).

## Main Theorem

**Theorem 1.** *The reachability problem for general (unbounded) $\Pi^2$-nets (weakly reversible Petri nets of deficiency $0$) is **$\mathrm{EXPSPACE}$-complete**, confirming the conjecture of Haddad, Mairesse, and Nguyen [1, §§4 & 6].*

---

## 1. Preliminaries

Following [1, §2] (`sect2_pi2nets.tex`):
- A Petri net is $\mathcal{N} = (P, T, W^-, W^+)$ with finite sets of places $P$ and transitions $T$ ($P \cap T = \emptyset$) and matrices $W^-, W^+ \in \mathbb{N}^{P \times T}$. Write ${}^\bullet t := W^-(\cdot, t)$, $t^\bullet := W^+(\cdot, t)$, and incidence matrix $W := W^+ - W^-$. (As in [1, §2.1], ${}^\bullet t \neq t^\bullet$ and $({}^\bullet t_1, t_1^\bullet) \neq ({}^\bullet t_2, t_2^\bullet)$ for $t_1 \neq t_2$.)
- Transition $t$ is enabled at marking $m \in \mathbb{N}^P$ iff $m \ge {}^\bullet t$, firing to $m' = m - {}^\bullet t + t^\bullet$ (written $m \xrightarrow{t} m'$). Let $\mathcal{R}_{\mathcal{N}}(m_0)$ be the set of markings reachable from $m_0$ via finite firing sequences $\sigma \in T^*$.
- $\mathcal{N}$ is **symmetric** if for every $t \in T$ there exists $t^- \in T$ with ${}^\bullet(t^-) = t^\bullet$ and $(t^-)^\bullet = {}^\bullet t$.
- The set of **complexes** is $\mathcal{C} := \{{}^\bullet t \mid t \in T\} \cup \{t^\bullet \mid t \in T\}$. The **reaction graph** has vertex set $\mathcal{C}$ and directed edges $\{({}^\bullet t, t^\bullet) \mid t \in T\}$; let $\ell$ be its number of (weakly) connected components.
- $\mathcal{N}$ is **weakly reversible (WR)** (a **$\Pi$-net**, [1, Def. 2.5]) if every connected component of its reaction graph is strongly connected. (Every symmetric net is WR.)
- The **deficiency** of $\mathcal{N}$ is $\delta(\mathcal{N}) := |\mathcal{C}| - \ell - \mathrm{rank}_{\mathbb{Q}}(W)$.
- A **witness** of a complex $c \in \mathcal{C}$ is a vector $\mathrm{wit}(c) \in \mathbb{Q}^P$ such that for every $t \in T$:
  $$\mathrm{wit}(c) \cdot W(t) = \begin{cases} -1 & \text{if } {}^\bullet t = c, \\ +1 & \text{if } t^\bullet = c, \\ 0 & \text{otherwise.} \end{cases}$$
  By [1, Proposition 2.8] (Mairesse–Nguyen [5]), $\delta(\mathcal{N}) = 0$ iff every complex admits a witness.
- A **$\Pi^2$-net** is a Petri net that is both WR and has deficiency $0$.

---

## 2. Upper Bound: $\Pi^2$-Net Reachability Is in $\mathrm{EXPSPACE}$

**Lemma 1 (WR Reachability $\equiv$ Commutative Semigroup Word Problem).** *Let $\mathcal{N} = (P, T, W^-, W^+)$ be any WR ($\Pi$-)net. Add a fresh generator $e \notin P$, and let $\mathcal{S}(\mathcal{N})$ be the commutative semigroup presentation on generators $P \sqcup \{e\}$ with defining relations $\{{}^\bullet t + e = t^\bullet + e : t \in T\}$ (written additively in $\mathbb{N}^{P \sqcup \{e\}} \setminus \{\mathbf{0}\}$). Then for all $m_0, m_1 \in \mathbb{N}^P$:*
$$m_1 \in \mathcal{R}_{\mathcal{N}}(m_0) \iff m_0 + e \equiv_{\mathcal{S}(\mathcal{N})} m_1 + e.$$

*Proof.* Every defining relation preserves the coefficient of $e$ and uses strictly nonempty words on both sides.
- ($\Rightarrow$) If $m \xrightarrow{t} m'$ with $m \ge {}^\bullet t$, then $m + e = (m - {}^\bullet t) + ({}^\bullet t + e) \equiv_{\mathcal{S}(\mathcal{N})} (m - {}^\bullet t) + (t^\bullet + e) = m' + e$. By induction on sequence length, $m_1 \in \mathcal{R}_{\mathcal{N}}(m_0) \implies m_0 + e \equiv_{\mathcal{S}(\mathcal{N})} m_1 + e$.
- ($\Leftarrow$) By induction on the number of congruence steps, consider a single step $x + e \to y + e$ ($x, y \in \mathbb{N}^P$).
  - Forward rule: $x \ge {}^\bullet t$ and $y = x - {}^\bullet t + t^\bullet$. Then $x \xrightarrow{t} y$.
  - Reverse rule: $x \ge t^\bullet$ and $y = x - t^\bullet + {}^\bullet t$. Because $\mathcal{N}$ is WR, the connected component of the reaction graph containing the arc $({}^\bullet t, t^\bullet)$ is strongly connected, so there exists a directed path of transitions $t_1, \dots, t_r \in T$ ($r \ge 1$) with ${}^\bullet t_1 = t^\bullet$, ${}^\bullet t_{j+1} = t_j^\bullet$ for $1 \le j < r$, and $t_r^\bullet = {}^\bullet t$. Define $x_0 := x$ and $x_j := x - t^\bullet + t_j^\bullet$ for $1 \le j \le r$. Since $x \ge t^\bullet$, every $x_j \in \mathbb{N}^P$; setting $t_0^\bullet := t^\bullet$, for each $j \in \{1, \dots, r\}$ we have $x_{j-1} = (x - t^\bullet) + t_{j-1}^\bullet = (x - t^\bullet) + {}^\bullet t_j \ge {}^\bullet t_j$, so $t_j$ is enabled at $x_{j-1}$ and yields $x_{j-1} - {}^\bullet t_j + t_j^\bullet = x_j$. At $j = r$, $x_r = x - t^\bullet + {}^\bullet t = y$. Thus $x \xrightarrow{t_1 \cdots t_r} y$. $\square$

**Corollary 1.** *Reachability for $\Pi^2$-nets belongs to $\mathrm{EXPSPACE}$.*

*Proof.* Every $\Pi^2$-net is WR. The presentation $\mathcal{S}(\mathcal{N})$ has linear size in $|\mathcal{N}|$, and by Mayr and Meyer [2] (see also Cardoza–Lipton–Meyer [3] and [1, §4] citing Haddad–Moreaux–Sereno–Silva [4]), the uniform word problem for commutative semigroups is decidable in $\mathrm{EXPSPACE}$. Lemma 1 transfers this bound to all $\Pi$-nets and hence all $\Pi^2$-nets. $\square$

---

## 3. Lower Bound: $\Pi^2$-Net Reachability Is $\mathrm{EXPSPACE}$-Hard

The core step is a completely self-contained reduction from single-place coverability to reachability that preserves symmetry, weak reversibility, and deficiency $0$ (with zero self-loops and unit arc weights).

**Lemma 2 (Symmetric $\Pi^2$-Net Coverability $\le_{\mathrm{log}}$ Reachability).** *Given a symmetric $\Pi^2$-net $\mathcal{N} = (P, T, W^-, W^+)$, an initial marking $m_0 \in \mathbb{N}^P$, and a target place $q_f \in P$, let $\mathcal{N}' = (P', T', (W')^-, (W')^+)$ be obtained by adding three fresh places $\mathrm{flag}_0, \mathrm{mid}, \mathrm{flag}_1 \notin P$ ($P' := P \sqcup \{\mathrm{flag}_0, \mathrm{mid}, \mathrm{flag}_1\}$) and two fresh inverse transition pairs $t_1, t_1^-, t_2, t_2^-$:*
$$t_1 : q_f + \mathrm{flag}_0 \to \mathrm{mid}, \quad t_1^- : \mathrm{mid} \to q_f + \mathrm{flag}_0, \qquad t_2 : \mathrm{mid} \to q_f + \mathrm{flag}_1, \quad t_2^- : q_f + \mathrm{flag}_1 \to \mathrm{mid}.$$
*(All old transitions $t \in T$ remain zero on $\{\mathrm{flag}_0, \mathrm{mid}, \mathrm{flag}_1\}$.) Set $m_0' := m_0 + \mathrm{flag}_0$ and $m_1' := m_0 + \mathrm{flag}_1$ (with $m_0$ zero-extended to $P'$). Then:*
1. *$\mathcal{N}'$ is a symmetric $\Pi^2$-net (with zero self-loops on the added transitions, distinct transition pairs, and ${}^\bullet t \neq t^\bullet$).*
2. *$m_1' \in \mathcal{R}_{\mathcal{N}'}(m_0') \iff \exists m \in \mathcal{R}_{\mathcal{N}}(m_0)$ such that $m(q_f) \ge 1$.*

*Proof.*
**(1) $\mathcal{N}'$ is a symmetric $\Pi^2$-net.**
- *Symmetry & WR:* Every $t \in T$ retains its inverse $t^- \in T$, and $t_1, t_1^-$ and $t_2, t_2^-$ are mutual inverses. Hence $\mathcal{N}'$ is symmetric and therefore WR.
- *Complexes & components:* The three new complexes $c_0 := q_f + \mathrm{flag}_0$, $c_{\mathrm{mid}} := \mathrm{mid}$, and $c_1 := q_f + \mathrm{flag}_1$ are pairwise distinct and disjoint from $\mathcal{C}$ (each has support hitting $\{\mathrm{flag}_0, \mathrm{mid}, \mathrm{flag}_1\}$, on which every old complex vanishes). Clearly ${}^\bullet t_i \neq t_i^\bullet$ and the four pairs $({}^\bullet t, t^\bullet)$ are distinct and contain no self-loops. The reaction graph of $\mathcal{N}'$ is the disjoint union of the reaction graph of $\mathcal{N}$ and the new strongly connected component $c_0 \leftrightarrow c_{\mathrm{mid}} \leftrightarrow c_1$. Thus $|\mathcal{C}'| = |\mathcal{C}| + 3$ and $\ell' = \ell + 1$.
- *Deficiency $0$:* The incidence matrix $W'$ adds columns $W'(t_1) = e_{\mathrm{mid}} - e_{q_f} - e_{\mathrm{flag}_0}$, $W'(t_2) = e_{q_f} + e_{\mathrm{flag}_1} - e_{\mathrm{mid}}$, and their negatives $W'(t_1^-) = -W'(t_1)$, $W'(t_2^-) = -W'(t_2)$. Since rows $\mathrm{flag}_0$ and $\mathrm{flag}_1$ vanish on all columns of $T$ and carry the $2 \times 2$ diagonal block $\mathrm{diag}(-1, +1)$ on columns $(t_1, t_2)$, we have $\mathrm{rank}_{\mathbb{Q}}(W') = \mathrm{rank}_{\mathbb{Q}}(W) + 2$. Therefore:
  $$\delta(\mathcal{N}') = |\mathcal{C}'| - \ell' - \mathrm{rank}_{\mathbb{Q}}(W') = (|\mathcal{C}| + 3) - (\ell + 1) - (\mathrm{rank}_{\mathbb{Q}}(W) + 2) = \delta(\mathcal{N}) = 0.$$
  *(Explicit witness check: $\mathrm{wit}'(c_0) = e_{\mathrm{flag}_0}$, $\mathrm{wit}'(c_{\mathrm{mid}}) = e_{\mathrm{mid}}$, $\mathrm{wit}'(c_1) = e_{\mathrm{flag}_1}$, and for each old complex $c \in \mathcal{C}$ with witness $\mathrm{wit}(c) \in \mathbb{Q}^P$, set $\mathrm{wit}'(c) := \mathrm{wit}(c) - \mathrm{wit}(c)_{q_f}\,(e_{\mathrm{flag}_0} + e_{\mathrm{flag}_1})$. One checks directly that $\mathrm{wit}'(c) \cdot W'(t_1) = -\mathrm{wit}(c)_{q_f} + \mathrm{wit}(c)_{q_f} = 0$, $\mathrm{wit}'(c) \cdot W'(t_2) = \mathrm{wit}(c)_{q_f} - \mathrm{wit}(c)_{q_f} = 0$, and $\mathrm{wit}'(c) \cdot W'(t) = \mathrm{wit}(c) \cdot W(t)$ for all $t \in T$.)*

**(2) Exact equivalence.**
- ($\Leftarrow$) Suppose $m_0 \xrightarrow{\sigma} m$ in $\mathcal{N}$ with $m(q_f) \ge 1$, where $\sigma = s_1 \cdots s_L \in T^*$. Because $\mathcal{N}$ is symmetric, every step $u \xrightarrow{s} v$ satisfies $v = u - {}^\bullet s + s^\bullet \ge s^\bullet = {}^\bullet(s^-)$ and $v \xrightarrow{s^-} u$; thus $\sigma^- := s_L^- \cdots s_1^- \in T^*$ satisfies $m \xrightarrow{\sigma^-} m_0$ in $\mathcal{N}$. Since transitions in $T$ leave $\{\mathrm{flag}_0, \mathrm{mid}, \mathrm{flag}_1\}$ untouched, the following firing sequence is valid in $\mathcal{N}'$:
  $$m_0 + \mathrm{flag}_0 \xrightarrow{\;\sigma\;} m + \mathrm{flag}_0 \xrightarrow{\;t_1\;} (m - q_f) + \mathrm{mid} \xrightarrow{\;t_2\;} m + \mathrm{flag}_1 \xrightarrow{\;\sigma^-\;} m_0 + \mathrm{flag}_1.$$
  (Here $t_1$ is enabled because $m(q_f) \ge 1$ and $\mathrm{flag}_0 = 1$; $t_2$ is enabled because $\mathrm{mid} = 1$.)
- ($\Rightarrow$) Suppose $m_0' = u_0 \xrightarrow{\tau_1} u_1 \xrightarrow{\tau_2} \cdots \xrightarrow{\tau_L} u_L = m_1'$ is a valid firing sequence in $\mathcal{N}'$. Since $u_0(\mathrm{flag}_1) = 0$, $u_L(\mathrm{flag}_1) = 1$, and $t_2$ is the **unique** transition in $T'$ that increases $\mathrm{flag}_1$, there exists a least index $k \in \{1, \dots, L\}$ such that $\tau_k = t_2$.
  For all $0 \le i < k$, we have $u_i(\mathrm{flag}_1) = 0$, so $t_2^-$ cannot occur among $\tau_1, \dots, \tau_{k-1}$. Since $t_2$ is enabled at $u_{k-1}$, we have $u_{k-1}(\mathrm{mid}) \ge 1$, whereas $u_0(\mathrm{mid}) = 0$. Because $t_1$ and $t_2^-$ are the only transitions in $T'$ that increase $\mathrm{mid}$ (and $t_2^-$ does not occur before $k$), there exists a least index $j \in \{1, \dots, k - 1\}$ such that $\tau_j = t_1$.
  For all $0 \le i < j$, neither $t_1$ nor $t_2$ occurs among $\tau_1, \dots, \tau_i$, so $u_i(\mathrm{mid}) = u_i(\mathrm{flag}_1) = 0$, which in turn prevents both $t_1^-$ and $t_2^-$ from firing at step $i + 1$. Therefore $\tau_1, \dots, \tau_{j-1} \in T$. Restricting to $P$ gives a valid firing sequence $m_0 \xrightarrow{\tau_1 \cdots \tau_{j-1}} u_{j-1}|_P$ in $\mathcal{N}$. Because $\tau_j = t_1$ is enabled at $u_{j-1}$, we have $u_{j-1}(q_f) \ge 1$, so $q_f$ is coverable in $(\mathcal{N}, m_0)$. $\square$

*(Remark: The reduction adds $3$ places and $4$ transitions of unit weight, so it runs in logarithmic space and works even for binary-weighted or unary-weighted Petri nets.)*

**Corollary 2 ($\mathrm{EXPSPACE}$-hardness).** *Reachability for $\Pi^2$-nets is $\mathrm{EXPSPACE}$-hard.*

*Proof.* By Haddad–Mairesse–Nguyen [1, Proposition 4.3], deciding whether a single target place $q_f$ is coverable in a symmetric $\Pi^2$-net $(\mathcal{N}, m_0)$ is $\mathrm{EXPSPACE}$-hard (via the Mayr–Meyer [2] simulation of a $2^{2^n}$-bounded 4-counter machine, where for each transition pair $(t, t^-)$ a fresh witness place $p_t$ is attached as output of $t$ and input of $t^-$ for external transitions, level-$n$ transitions, and level-$k < n$ transitions with $i \in \{1, 2\}$, and reversed for $k < n$ with $i \in \{3, 4\}$).

*(Independent verification of the $p_t$-place balance in [1, Proposition 4.3]: for each level $1 \le k \le n$ and $i \in \{1,2,3,4\}$, the recursive macro $\sigma_{i,k}$ consists of $t_{a,i}$, $\sigma_{1,k-1}$, $t_{b,i}$, $e_{k-1}-1$ iterations of $(\sigma_{2,k-1}, t_{c,i}^{e_{k-1}}, t_{d,i}, \sigma_{3,k-1}^-, t_{e,i})$, one final $(\sigma_{2,k-1}, t_{c,i}^{e_{k-1}}, t_{d,i}, \sigma_{3,k-1}^-)$, $t_{f,i}$, $\sigma_{4,k-1}^-$, and $t_{g,i}$ (with $e_k = e_{k-1}^2$). Writing $\Delta(t) := \#t - \#t^-$, executing $\sigma_{i,k}$ yields exact net counts $(m_a, m_b, m_c, m_d, m_e, m_f, m_g) = (1, 1, e_k, e_{k-1}, e_{k-1}-1, 1, 1)$ for $t_{u,i}$ (with every intermediate count remaining in $[0, m_u]$), while counting macro-invocations of $\sigma_{j,k-1}$ at level $k-1$ gives net vector $(+1, +e_{k-1}, -e_{k-1}, -1)$ — i.e., $m_u$ times that vector for each transition $t_{u,j}$ when $k - 1 \ge 1$, and single transition $t_{0,j}$ with $m_{t_0} = 1$ for the base level $k - 1 = 0$ ($\mathcal{N}_0$). By induction on $k$, starting from $\Delta_{<k} = 0$, $\sigma_{i,k}$ leaves $\Delta_{l,j} = 0$ for all $l < k-1$, leaves level $k-1$ macro-invocation counts $(+1, +e_{k-1}, -e_{k-1}, -1)$, and maintains $\Delta_{l,j} \ge 0$ for $j \in \{1,2\}$ and $\Delta_{l,j} \le 0$ for $j \in \{3,4\}$ at every intermediate step — and symmetrically for $\sigma_{i,k}^-$ starting from level $k-1$ macro-invocation counts $(+1, +e_{k-1}, -e_{k-1}, -1)$ and $\Delta_{<k-1} = 0$. In particular, at level $k-2$ inside $\sigma_{i,k}$: $\sigma_{1,k-1}$ takes the macro-invocation counts from $0$ to $(+1, +e_{k-2}, -e_{k-2}, -1)$ with $\Delta_{<k-2} = 0$; each $\sigma_{2,k-1}$ adds $(+1, +e_{k-2}, -e_{k-2}, -1)$ (preserving the signs on all coordinates) and each $\sigma_{3,k-1}^-$ subtracts it back to $(+1, +e_{k-2}, -e_{k-2}, -1)$ without crossing $0$; finally $\sigma_{4,k-1}^-$ returns them to $(0,0,0,0)$. At the top level $k = n$, initialization (`mmfill`) invokes $\sigma_{1,n}, \sigma_{2,n}, \sigma_{3,n}, \sigma_{4,n}$ (leaving $B_{i,n} = e_n$, $p_t = +m_u$ for every level-$n$ transition, and level $n - 1$ at $4 \times (+1, +e_{n-1}, -e_{n-1}, -1)$), and every subsequent zero-test invokes $\sigma_{i,n}^-\sigma_{i,n}$ (draining $B_{i,n}$ and level-$n$ $p_t$ to $0$, stepping level $n - 1$ from $4\times$ down to $3\times$ without crossing $0$, and restoring both), preserving $p_t \ge 0$ for every transition pair throughout.)*

Applying Lemma 2 to $(\mathcal{N}, m_0, q_f)$ yields an $\mathrm{EXPSPACE}$-hard instance $(\mathcal{N}', m_0 + \mathrm{flag}_0, m_0 + \mathrm{flag}_1)$ of reachability for symmetric $\Pi^2$-nets. $\square$

Combining Corollaries 1 and 2 completes the proof of Theorem 1. $\blacksquare$

---

## References

1. S. Haddad, J. Mairesse, and H.-T. Nguyen, *Synthesis and Analysis of Product-form Petri Nets*, Fundamenta Informaticae **122**(1–2), pp. 147–172, 2013, `doi:10.3233/FI-2013-786` (preliminary version: *Petri Nets 2011*, LNCS **6709**, pp. 288–307, `doi:10.1007/978-3-642-21834-7_16`; `arXiv:1104.0291v2`).
2. E. W. Mayr and A. R. Meyer, *The complexity of the word problems for commutative semigroups and polynomial ideals*, Advances in Mathematics **46**(3), pp. 305–329, 1982, `doi:10.1016/0001-8708(82)90048-2`.
3. E. Cardoza, R. Lipton, and A. R. Meyer, *Exponential space complete problems for Petri nets and commutative semigroups (Preliminary Report)*, STOC 1976, pp. 50–54, `doi:10.1145/800113.803630`.
4. S. Haddad, P. Moreaux, M. Sereno, and M. Silva, *Product-form and stochastic Petri nets: a structural approach*, Performance Evaluation **59**(4), pp. 313–336, 2005, `doi:10.1016/j.peva.2004.08.004`.
5. J. Mairesse and H.-T. Nguyen, *Deficiency Zero Petri Nets and Product Form*, *Petri Nets 2009*, LNCS **5606**, pp. 103–122, `doi:10.1007/978-3-642-02424-5_8` (journal version: Fundamenta Informaticae **105**(3), pp. 237–261, 2010, `doi:10.3233/FI-2010-366`; `arXiv:0905.3158v3`).
