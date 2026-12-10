# Unconditional Disproof of Conjecture 6.2 of Alekhnovich, Johannsen, Pitassi, and Urquhart (2001/2007): Shorter Regular Resolution Refutations of $\mathrm{PHP}_n$ for Every $n \ge 4$

## Problem Statement and Source

In Michael Alekhnovich, Jan Johannsen, Toniann Pitassi, and Alasdair Urquhart, *"An Exponential Separation between Regular and General Resolution"*, `ECCC Report TR01-056` (6 Aug 2001); *Proc. 34th ACM STOC* (2002), pp. 448–456, `DOI:10.1145/509907.509974`; journal version *Theory of Computing* **3**(5):81–102 (1 May 2007), `DOI:10.4086/toc.2007.v003a005`, Section 6 (*"Open problems"*, pp. 97–98; `ajpu-toc07.txt` L837–843), the authors pose the following conjecture regarding the exact minimum resolution refutation size of the pigeonhole principle $\mathrm{PHP}_n$:

> *"For the pigeonhole formulas, we can make an even more specific conjecture, derived from Cook [9], who gives the size of the shortest known resolution refutation of $\mathrm{PHP}_n$ – the proof in question is in fact regular.*
>
> ***Conjecture 6.2.*** *Let $\mathrm{PHP}_n$ be the set of clauses asserting that there is an injective mapping from a set of size $n+1$ into a set of size $n$, expressed as in Haken's paper [15]. Then the minimum size of a refutation of $\mathrm{PHP}_n$ is $n(n+3)2^{n-2}$."*

Here the primary references cited by the authors are S. A. Cook, *"A short proof of the pigeon hole principle using extended resolution"*, *ACM SIGACT News* **8**(4):28–32 (1976), `DOI:10.1145/1008335.1008338` ([9]), and A. Haken, *"The intractability of resolution"*, *Theoretical Computer Science* **39**(2–3):297–308 (1985), `DOI:10.1016/0304-3975(85)90144-6` ([15]).

In Section 2 (*"Preliminaries"*, p. 83; `ajpu-toc07.txt` L105–118), Alekhnovich et al. specify the proof system and size measure verbatim:

> *"A literal is a propositional variable $x$ or its negation $\neg x$. A clause is a set of literals. The resolution principle says that if $C$ and $D$ are clauses and $x$ is a variable, then any assignment that satisfies both of the clauses $C \vee x$ and $D \vee \neg x$ also satisfies $C \vee D$. The clause $C \vee D$ is said to be a resolvent of the clauses $C \vee x$ and $D \vee \neg x$ derived by resolving on the variable $x$. A resolution derivation of a clause $C$ from a CNF formula $F$ consists of a sequence of clauses in which each clause is either a clause of $F$, or a resolvent of two previous clauses, and $C$ is the last clause in the sequence; it is a refutation of $F$ if $C$ is the empty clause $\Lambda$. **The size of a refutation is the number of resolvents in it.** ... A resolution refutation is regular if on any path from $\Lambda$ to a clause in $F$ (in the directed acyclic graph associated with the refutation), each variable is resolved on at most once along the path."*

## Main Result and Scope

We **unconditionally disprove Conjecture 6.2** for **every integer $n \ge 4$**.

**Theorem 1 (Main Theorem — Disproof of Conjecture 6.2 for all $n \ge 4$).**
For every integer $n \ge 1$, let $\mathrm{PHP}_n$ be Haken's CNF encoding of the pigeonhole principle for $n+1$ pigeons and $n$ holes. There exists an explicit, **regular**, weakening-free, tautology-free, duplicate-free resolution refutation $\Pi_n$ of $\mathrm{PHP}_n$ whose size (number of resolvents) is
$$
S(n) \;=\; n(n+3)2^{n-2} - \Delta(n),
$$
where
$$
\Delta(n) \;:=\; \sum_{k=2}^{n-2} \sum_{h=1}^{n-k+1} \max\!\left(0,\ \binom{n-h}{k-1} - k\right).
$$
In particular:
1. For every $n \ge 4$,
   $$
   \Delta(n) \;\ge\; \max\!\left(n - 3,\; 2^n - \frac{n^3 + 3n^2 - 10n + 24}{6}\right) \;\ge\; 1,
   $$
   so $S(n) < n(n+3)2^{n-2}$ for **every** $n \ge 4$, with an exponential reduction $\Delta(n) = 2^n - O(n^3)$ relative to Cook's bound $n(n+3)2^{n-2}$.
2. Concrete sizes for small $n$:
   - $n = 4$: $S(4) = 111 < 112 = 4(4+3)2^{2}$ ($\Delta(4) = 1$),
   - $n = 5$: $S(5) = 314 < 320 = 5(5+3)2^{3}$ ($\Delta(5) = 6$),
   - $n = 6$: $S(6) = 842 < 864 = 6(6+3)2^{4}$ ($\Delta(6) = 22$),
   - $n = 7$: $S(7) = 2176 < 2240 = 7(7+3)2^{5}$ ($\Delta(7) = 64$),
   - $n = 8$: $S(8) = 5469 < 5632 = 8(8+3)2^{6}$ ($\Delta(8) = 163$).
3. Because $\mathrm{PHP}_n$ is minimally unsatisfiable (Proposition 1) and all $S(n)$ derived clauses in $\Pi_n$ are pairwise distinct and distinct from all axioms (Lemma 2), $\Pi_n$ also strictly beats Cook's refutation under the alternative "total nodes (used axioms + resolvents)" and "distinct clauses" conventions. Moreover, because $\Pi_n$ is regular and uses only Haken's basic pigeon and hole clauses, it refutes Conjecture 6.2 simultaneously for general resolution, for regular resolution, and for all stronger pigeonhole encodings ($\mathrm{FPHP}_n$, $\mathrm{onto\text{-}PHP}_n$, and $\mathrm{onto\text{-}FPHP}_n = F(K_{n+1, n})$).

**Explicit scope statement (what is not established):**
- **Conjecture 6.1** of Alekhnovich et al. (`ajpu-toc07.txt` L830–831, asking whether there is always a minimal-size regular resolution refutation for every matching principle $F(G)$ and every Tseitin formula $T(G, c)$) is **left open**; our refutation $\Pi_n$ is itself regular and does not separate regular from general resolution.
- For $n = 1$, $S_{\min}(\mathrm{PHP}_1) = 2 = 1(1+3)2^{-1}$ (Proposition 1 + leaf-count bound), and for $n = 2$, $S_{\min}(\mathrm{PHP}_2) = 10 = 2(2+3)2^{0}$ (Remark 2). For $n = 3$, $\Delta(3) = 0$ so $S(3) = 36 = 3(3+3)2^{1}$; whether $\mathrm{PHP}_3$ admits a resolution refutation of size $< 36$ is left open.
- Determining the true minimum size $S_{\min}(\mathrm{PHP}_n)$ for $n \ge 4$ — and in particular whether the leading asymptotic term $\frac{1}{4} n^2 2^n$ can be lowered — remains open.

---

## 1. Preliminaries: Haken's $\mathrm{PHP}_n$, Minimal Unsatisfiability, and Cook's Baseline

Throughout, for any integer $m \ge 1$ we write $[m] := \{1, 2, \dots, m\}$.

### 1.1 Haken's Encoding of $\mathrm{PHP}_n$

Following Haken [15], for each integer $n \ge 1$, the propositional formula $\mathrm{PHP}_n$ is defined over the $n(n+1)$ Boolean variables
$$
\mathcal{V}_n := \{P_{i, j} : i \in [n+1],\ j \in [n]\},
$$
where $P_{i, j}$ asserts that pigeon $i$ is mapped to hole $j$. The initial clauses (axioms) of $\mathrm{PHP}_n$ are:
1. **Pigeon axioms** ($n + 1$ clauses): for each $i \in [n+1]$,
   $$
   A_i := \{P_{i, j} : j \in [n]\}.
   $$
2. **Hole axioms** ($n\binom{n+1}{2}$ clauses): for each $j \in [n]$ and each pair $1 \le i < i' \le n+1$,
   $$
   H_{i, i', j} := \{\neg P_{i, j},\ \neg P_{i', j}\}.
   $$

Thus $\mathrm{PHP}_n$ has exactly $N_{\mathrm{ax}}(n) = (n+1) + n\binom{n+1}{2} = \frac{(n+1)(n^2 + 2)}{2}$ distinct clauses (all non-tautological). Note that in any stronger variant of the pigeonhole principle (adding functionality clauses $\{\neg P_{i,j}, \neg P_{i,j'}\}$ and/or surjectivity clauses $\{P_{i,j} : i \in [n+1]\}$), every axiom of $\mathrm{PHP}_n$ is still present, so any valid resolution refutation of $\mathrm{PHP}_n$ is also a valid refutation of those stronger formulas.

### 1.2 Strict Binary Resolution and Regularity

Given two clauses $C_1, C_2$ and a variable $x \in \mathcal{V}_n$, we say that $R$ is the **strict binary resolvent** of $C_1$ and $C_2$ on **pivot** $x$ (written $(C_1, C_2; x) \vdash R$) if:
1. $x \in C_1$, $\neg x \notin C_1$, $\neg x \in C_2$, and $x \notin C_2$;
2. $R = (C_1 \setminus \{x\}) \cup (C_2 \setminus \{\neg x\})$; and
3. $R$ is non-tautological (there is no variable $y$ with both $y \in R$ and $\neg y \in R$).

No weakening rule is used. A **resolution refutation** $\Pi$ of $\mathrm{PHP}_n$ of **size** $S$ is a sequence of clauses $D_1, \dots, D_S$ (the **resolvents**) together with axioms $D_{-N_{\mathrm{ax}}+1}, \dots, D_0$ enumerating $\mathrm{PHP}_n$, such that each $D_m$ ($1 \le m \le S$) is the strict binary resolvent of two earlier clauses $D_{p_1(m)}, D_{p_2(m)}$ ($p_1(m), p_2(m) < m$) on a pivot $x_m \in \mathcal{V}_n$, and $D_S = \Lambda = \emptyset$.

In the associated directed acyclic graph $G_\Pi$ (whose directed arcs point from each resolvent node $m$ to its two parents $p_1(m)$ and $p_2(m)$), $\Pi$ is **regular** if on every directed path from the root $D_S = \Lambda$ to any axiom leaf, each variable $x \in \mathcal{V}_n$ occurs as the pivot $x_m$ of at most one node along the path. Equivalently, if for every node $u$ of $G_\Pi$ we define its **below-pivot set** recursively by
$$
\mathrm{Piv}(u) :=
\begin{cases}
\emptyset & \text{if } u \text{ is an axiom leaf,}\\
\mathrm{Piv}(p_1(u)) \cup \mathrm{Piv}(p_2(u)) \cup \{x_u\} & \text{if } u \text{ is a resolvent with pivot } x_u,
\end{cases}
$$
then (assuming every node of $\Pi$ is reachable from the root $\Lambda$, which holds for $\Pi_n$ by Lemma 2) $\Pi$ is regular if and only if for every resolvent node $u$,
$$
x_u \notin \mathrm{Piv}(p_1(u)) \cup \mathrm{Piv}(p_2(u)),
$$
and the ($\Leftarrow$) direction holds unconditionally for any resolution DAG.
(Proof: $x_u \in \mathrm{Piv}(p_1(u)) \cup \mathrm{Piv}(p_2(u))$ if and only if there is a directed path from $u$ to some axiom leaf passing through a descendant $w$ of $u$ with $x_w = x_u$.)

### 1.3 Minimal Unsatisfiability of $\mathrm{PHP}_n$

**Proposition 1.** *For every $n \ge 1$, $\mathrm{PHP}_n$ is minimally unsatisfiable: deleting any single clause from $\mathrm{PHP}_n$ leaves a satisfiable formula. Consequently, every resolution refutation of $\mathrm{PHP}_n$ uses all $N_{\mathrm{ax}}(n)$ axioms, and for $n = 1$ the minimum refutation size is $2$.*

*Proof.*
- **Deleting a pigeon axiom $A_{i^*}$ ($i^* \in [n+1]$):** Choose any bijection $\pi : ([n+1] \setminus \{i^*\}) \to [n]$. Set $P_{i, \pi(i)} = 1$ for all $i \neq i^*$, and set all other variables (including $P_{i^*, j}$ for all $j \in [n]$) to $0$. Every pigeon $i \neq i^*$ satisfies $A_i$, and every hole $j \in [n]$ has exactly one pigeon $\pi^{-1}(j)$ with $P_{\pi^{-1}(j), j} = 1$, so all hole axioms $H_{i, i', j}$ are satisfied.
- **Deleting a hole axiom $H_{i_1, i_2, j^*}$ ($1 \le i_1 < i_2 \le n+1$, $j^* \in [n]$):** Choose any bijection $\sigma : ([n+1] \setminus \{i_1, i_2\}) \to ([n] \setminus \{j^*\})$. Set $P_{i_1, j^*} = P_{i_2, j^*} = 1$, set $P_{i, \sigma(i)} = 1$ for all $i \notin \{i_1, i_2\}$, and set all other variables to $0$. Every pigeon axiom $A_i$ is satisfied. Every hole $j \neq j^*$ contains exactly one pigeon $\sigma^{-1}(j)$, so all its hole axioms are satisfied. Hole $j^*$ contains only pigeons $i_1$ and $i_2$, so every hole axiom $H_{i, i', j^*}$ with $\{i, i'\} \neq \{i_1, i_2\}$ has at least one of $P_{i, j^*}, P_{i', j^*}$ equal to $0$ and is satisfied.

If any refutation omitted an axiom $C \in \mathrm{PHP}_n$, it would refute $\mathrm{PHP}_n \setminus \{C\}$, contradicting soundness of resolution. Finally, in any binary DAG with $L$ leaves (each having in-degree $\ge 1$ along the root-to-leaf orientation, i.e., used at least once) and $I$ internal nodes (each of out-degree $2$ toward its parents, and all except the root having in-degree $\ge 1$), summing degrees gives $2I \ge L + (I - 1)$, hence $I \ge L - 1$. For $n = 1$, $L = N_{\mathrm{ax}}(1) = 3$, so $I \ge 2$, matching Cook's 2-step refutation ($A_1 + H_{1,2,1} \to \{\neg P_{2,1}\}$, then $+ A_2 \to \Lambda$). $\square$

### 1.4 Cook's Baseline Regular Refutation

For each $k \in \{0, 1, \dots, n\}$ and each $k$-element subset $H \subseteq [n]$, define the purely positive clause
$$
C(H) \;:=\; \{P_{i, j} : i \in [k+1],\ j \in [n] \setminus H\}.
$$
Observe that $C(\emptyset) = \{P_{1, j} : j \in [n]\} = A_1$ (a pigeon axiom) and $C([n]) = \emptyset = \Lambda$.

**Proposition 2 (Cook's baseline size).** *For every $n \ge 1$, the standard layered regular refutation derives $C(H)$ for every $k = 1, \dots, n$ and every $H \in \binom{[n]}{k}$ using $k(k+1)$ resolvents per subset $H$, yielding total size*
$$
C_{\mathrm{Cook}}(n) \;=\; \sum_{k=1}^{n} \binom{n}{k} k(k+1) \;=\; n(n+3)2^{n-2}.
$$

*Proof.* For $n = 1$, $\binom{1}{1}\cdot 1\cdot 2 = 2 = 1(1+3)2^{-1}$. For every $n \ge 2$, using the standard identities $\sum_{k=0}^n \binom{n}{k} k = n 2^{n-1}$ and $\sum_{k=0}^n \binom{n}{k} k(k-1) = n(n-1)2^{n-2}$, we obtain
$$
\sum_{k=1}^{n} \binom{n}{k} k(k+1) \;=\; \sum_{k=0}^{n} \binom{n}{k} k(k-1) + 2\sum_{k=0}^{n} \binom{n}{k} k \;=\; n(n-1)2^{n-2} + 4n \cdot 2^{n-2} \;=\; n(n+3)2^{n-2}.
$$
(For $n = 1$, the formula $n(n-1)2^{n-2} + 4n \cdot 2^{n-2} = 0 + 2 = 2$ agrees identically.) The derivation of each $C(H)$ in $k(k+1)$ steps is the inactive case of Section 2 below. $\square$

*(Notice that $C_{\mathrm{Cook}}(1) = 2$ confirms that $n(n+3)2^{n-2}$ counts resolvents only, matching `ajpu-toc07.txt` §2 L111 verbatim; counting axioms + resolvents would give $3 + 2 = 5 \neq 2$ at $n = 1$.)*

---

## 2. Construction of the Shorter Regular Refutation $\Pi_n$

Fix any integer $n \ge 1$. We construct $\Pi_n$ inductively by levels $k = 0, 1, \dots, n$, maintaining the invariant that at the end of level $k$, the clause $C(H)$ has been derived for every $k$-element subset $H \subseteq [n]$.

- **Base level ($k = 0$):** $C(\emptyset) = A_1$ is an axiom ($0$ resolvents).

- **Level $k$ ($1 \le k \le n$):** Assume $C(H')$ has been derived for every $H' \subseteq [n]$ with $|H'| = k - 1$. Partition the $\binom{n}{k}$ subsets of size $k$ according to their minimum element $h_1 = \min(H) \in \{1, \dots, n - k + 1\}$:
  $$
  \mathcal{F}_{k, h_1} \;:=\; \left\{H \subseteq [n] : |H| = k,\ \min(H) = h_1\right\}, \qquad m_{k, h_1} := |\mathcal{F}_{k, h_1}| = \binom{n - h_1}{k - 1}.
  $$
  Call the pair $(k, h_1)$ **active** if $m_{k, h_1} > k$, and **inactive** if $m_{k, h_1} \le k$.

  Observe immediately the range of active pairs:
  - For $k = 1$: $m_{1, h_1} = \binom{n - h_1}{0} = 1 \le 1$ for all $h_1$, so no pair is active.
  - For $k = n - 1$: $m_{n-1, 1} = n - 1 \le n - 1$ and $m_{n-1, 2} = 1 \le n - 1$, so no pair is active.
  - For $k = n$: $m_{n, 1} = 1 \le n$, so no pair is active.
  Hence **every active pair $(k, h_1)$ satisfies $2 \le k \le n - 2$** (which requires $n \ge 4$).

  We also define the reusable **hole-clearing chain** for any $H \subseteq [n]$ of size $k$ and any $h \in H$:
  set $B(H, h, 0) := C(H \setminus \{h\})$, and for $r = 1, \dots, k$ define
  $$
  B(H, h, r) \;:=\; \{\neg P_{k+1, h}\} \cup \{P_{i, h} : r + 1 \le i \le k\} \cup \{P_{i, j} : i \in [k],\ j \in [n] \setminus H\},
  $$
  derived by resolving $B(H, h, r - 1)$ with the hole axiom $H_{r, k+1, h} = \{\neg P_{r, h}, \neg P_{k+1, h}\}$ on pivot $P_{r, h}$ (**$k$ resolvents total**). Denote the endpoint by
  $$
  B(H, h) := B(H, h, k) = \{\neg P_{k+1, h}\} \cup \{P_{i, j} : i \in [k],\ j \in [n] \setminus H\}.
  $$

  Now process each star $\mathcal{F}_{k, h_1}$ ($1 \le h_1 \le n - k + 1$) as follows. Write each $H \in \mathcal{F}_{k, h_1}$ in increasing order as $H = \{h_1 < h_2 < \dots < h_k\}$.

  ### Case A: $(k, h_1)$ is inactive ($m_{k, h_1} \le k$) — Standard Cook Steps
  For each $H = \{h_1 < \dots < h_k\} \in \mathcal{F}_{k, h_1}$:
  1. (**Type B:**) For each $t \in \{1, \dots, k\}$, derive $B(H, h_t, 1), \dots, B(H, h_t, k) = B(H, h_t)$ from $C(H \setminus \{h_t\})$ ($k^2$ resolvents).
  2. (**Type E:**) Set $E(H, 0) := A_{k+1} = \{P_{k+1, j} : j \in [n]\}$. For $t = 1, \dots, k$, derive
     $$
     E(H, t) \;:=\; \{P_{k+1, j} : j \in [n] \setminus \{h_1, \dots, h_t\}\} \cup \{P_{i, j} : i \in [k],\ j \in [n] \setminus H\}
     $$
     by resolving $E(H, t - 1)$ with $B(H, h_t)$ on pivot $P_{k+1, h_t}$ ($k$ resolvents). At $t = k$, $E(H, k) = C(H)$.

  **Resolvents in Case A:** $k(k+1)$ per $H \in \mathcal{F}_{k, h_1}$, for a total of $m_{k, h_1} \cdot k(k+1)$.

  ### Case B: $(k, h_1)$ is active ($m_{k, h_1} > k$, so $2 \le k \le n - 2$) — Shared Pre-Resolution on $A_{k+1}$
  1. (**Type Q — Shared pre-resolvents, computed once for the entire star $\mathcal{F}_{k, h_1}$:**)
     For each $i \in \{1, \dots, k\}$, derive
     $$
     Q(k, h_1, i) \;:=\; \{\neg P_{i, h_1}\} \cup \{P_{k+1, j} : j \in [n] \setminus \{h_1\}\}
     $$
     by resolving the pigeon axiom $A_{k+1}$ with the hole axiom $H_{i, k+1, h_1} = \{\neg P_{i, h_1}, \neg P_{k+1, h_1}\}$ on pivot $P_{k+1, h_1}$ (**$k$ shared resolvents**).
  2. For each $H = \{h_1 < h_2 < \dots < h_k\} \in \mathcal{F}_{k, h_1}$:
     - (**Type U — Direct elimination of $h_1$ using $Q$:**)
       Set $U(H, 0) := C(H \setminus \{h_1\}) = \{P_{i, h_1} : i \in [k]\} \cup \{P_{i, j} : i \in [k],\ j \in [n] \setminus H\}$.
       For $r = 1, \dots, k$, derive
       $$
       U(H, r) \;:=\; \{P_{i, h_1} : r + 1 \le i \le k\} \cup \{P_{i, j} : i \in [k],\ j \in [n] \setminus H\} \cup \{P_{k+1, j} : j \in [n] \setminus \{h_1\}\}
       $$
       by resolving $U(H, r - 1)$ with $Q(k, h_1, r)$ on pivot $P_{r, h_1}$ (**$k$ resolvents**). Note that at $r = k$,
       $$
       U(H, k) \;=\; \{P_{k+1, j} : j \in [n] \setminus \{h_1\}\} \cup \{P_{i, j} : i \in [k],\ j \in [n] \setminus H\} \;=\; E(H, 1).
       $$
     - (**Type B — Remaining $k - 1$ holes:**)
       For each $t \in \{2, \dots, k\}$, derive $B(H, h_t, 1), \dots, B(H, h_t, k) = B(H, h_t)$ from $C(H \setminus \{h_t\})$ (**$(k-1)k$ resolvents**).
     - (**Type E — Remaining $k - 1$ spine steps:**)
       Starting from $E(H, 1) = U(H, k)$, for $t = 2, \dots, k$ derive $E(H, t)$ by resolving $E(H, t - 1)$ with $B(H, h_t)$ on pivot $P_{k+1, h_t}$ (**$k - 1$ resolvents**). At $t = k$, $E(H, k) = C(H)$.

  **Resolvents in Case B:** $k$ shared Type Q resolvents plus $k + (k-1)k + (k-1) = k^2 + k - 1$ resolvents per $H \in \mathcal{F}_{k, h_1}$, for a total of
  $$
  k + m_{k, h_1}(k^2 + k - 1) \;=\; m_{k, h_1} \cdot k(k+1) - \big(m_{k, h_1} - k\big).
  $$

After level $k = n$ completes, the final derived clause is $E([n], n) = C([n]) = \emptyset = \Lambda$.

---

## 3. Proofs of Soundness, Pairwise Distinctness, Regularity, and Exact Size

### Lemma 1 (Soundness: Strict Binary Resolution, Zero Weakening, Zero Tautologies)

*Every inference in $\Pi_n$ is a valid strict binary resolution step producing a non-tautological resolvent from two earlier clauses, and $\Pi_n$ ends with the empty clause $\Lambda$.*

*Proof.* We inspect all four inference types at each level $k \in \{1, \dots, n\}$ and verify that every parent was already derived earlier (either an axiom or from level $k-1$ or an earlier step of level $k$):

1. **Type Q ($2 \le k \le n - 2$, $i \in [k]$):**
   Parent 1 is $A_{k+1} = \{P_{k+1, j} : j \in [n]\}$ (contains $+P_{k+1, h_1}$, no negative literals). Parent 2 is $H_{i, k+1, h_1} = \{\neg P_{i, h_1}, \neg P_{k+1, h_1}\}$ (since $i \le k < k+1$, this is a valid hole axiom; it contains $-P_{k+1, h_1}$ and no positive literals). Resolving on $P_{k+1, h_1}$ gives
   $$
   (A_{k+1} \setminus \{P_{k+1, h_1}\}) \cup \{\neg P_{i, h_1}\} \;=\; \{\neg P_{i, h_1}\} \cup \{P_{k+1, j} : j \in [n] \setminus \{h_1\}\} \;=\; Q(k, h_1, i).
   $$
   Since $i \neq k + 1$, the single negative literal $\neg P_{i, h_1}$ cannot complement any positive literal $P_{k+1, j}$; thus $Q(k, h_1, i)$ is non-tautological.

2. **Type U ($2 \le k \le n - 2$, $H \in \mathcal{F}_{k, h_1}$, $r \in [k]$):**
   We check by induction on $r \in \{0, 1, \dots, k\}$ that $U(H, r)$ has the stated formula. At $r = 0$, $U(H, 0) = C(H \setminus \{h_1\})$ was derived at level $k - 1$ (since $k \ge 2$) and equals $\{P_{i, j} : i \in [k],\ j \in ([n] \setminus H) \cup \{h_1\}\} = \{P_{i, h_1} : i \in [k]\} \cup \{P_{i, j} : i \in [k], j \in [n] \setminus H\}$.
   For $1 \le r \le k$:
   - Parent 1 is $U(H, r - 1)$, which is purely positive and contains $+P_{r, h_1}$ (since $r \le r \le k$).
   - Parent 2 is $Q(k, h_1, r) = \{\neg P_{r, h_1}\} \cup \{P_{k+1, j} : j \in [n] \setminus \{h_1\}\}$, whose unique negative literal is $-P_{r, h_1}$ and which does not contain $+P_{r, h_1}$ (as $r \le k < k + 1$).
   - Resolving on $P_{r, h_1}$ removes $+P_{r, h_1}$ from $U(H, r - 1)$ and $-P_{r, h_1}$ from $Q(k, h_1, r)$, and takes the union with $\{P_{k+1, j} : j \in [n] \setminus \{h_1\}\}$ (already present in $U(H, r - 1)$ when $r \ge 2$), yielding the exact formula for $U(H, r)$. Since every literal in $U(H, r)$ is positive, it is non-tautological.

3. **Type B ($1 \le k \le n$, $H \in \binom{[n]}{k}$, $h \in H$, $r \in [k]$):**
   At $r = 0$, $B(H, h, 0) = C(H \setminus \{h\})$ was derived at level $k - 1$ (or is $A_1$ when $k = 1$) and equals $\{P_{i, h} : i \in [k]\} \cup \{P_{i, j} : i \in [k], j \in [n] \setminus H\}$.
   For $1 \le r \le k$:
   - Parent 1 is $B(H, h, r - 1)$, which contains $+P_{r, h}$; its only negative literal (for $r \ge 2$) is $\neg P_{k+1, h}$, and since $r \le k < k + 1$, $-P_{r, h} \notin B(H, h, r - 1)$.
   - Parent 2 is $H_{r, k+1, h} = \{\neg P_{r, h}, \neg P_{k+1, h}\}$ (valid hole axiom since $r < k + 1$).
   - Resolving on $P_{r, h}$ removes $+P_{r, h}$ and $-P_{r, h}$ and adds (or retains, for $r \ge 2$) $\neg P_{k+1, h}$, yielding the exact formula for $B(H, h, r)$. Every positive literal in $B(H, h, r)$ has pigeon index $\le k < k + 1$, so the unique negative literal $\neg P_{k+1, h}$ cannot complement any positive literal; hence $B(H, h, r)$ is non-tautological.

4. **Type E ($1 \le k \le n$, $H = \{h_1 < \dots < h_k\}$, $t \in [k]$ in Case A or $t \in \{2, \dots, k\}$ in Case B):**
   - For $t = 1$ in Case A, Parent 1 is $E(H, 0) = A_{k+1}$; for $t = 2$ in Case B, Parent 1 is $E(H, 1) = U(H, k)$; for all larger $t$, Parent 1 is $E(H, t - 1)$. In all cases Parent 1 is purely positive and contains $+P_{k+1, h_t}$ (since $h_t \notin \{h_1, \dots, h_{t-1}\}$).
   - Parent 2 is $B(H, h_t) = \{\neg P_{k+1, h_t}\} \cup \{P_{i, j} : i \in [k], j \in [n] \setminus H\}$, whose unique negative literal is $-P_{k+1, h_t}$ and which contains no positive literals of pigeon $k + 1$.
   - Resolving on $P_{k+1, h_t}$ removes $+P_{k+1, h_t}$ and $-P_{k+1, h_t}$, and takes the union with $\{P_{i, j} : i \in [k], j \in [n] \setminus H\}$ (already present for $t \ge 2$), giving the exact formula for $E(H, t)$. Every literal in $E(H, t)$ is positive, so $E(H, t)$ is non-tautological. At $t = k$, $E(H, k) = \{P_{i, j} : i \in [k+1], j \in [n] \setminus H\} = C(H)$.

Finally, at $k = n$ with $H = [n]$, $E([n], n) = C([n]) = \emptyset = \Lambda$. $\square$

---

### Lemma 2 (Pairwise Distinctness and Non-Redundancy of All Clauses)

*In $\Pi_n$, all derived clauses are pairwise distinct and disjoint from the axiom set $\mathrm{PHP}_n$. Moreover, every axiom and every derived clause of $\Pi_n$ is reachable from the root $\Lambda$ in $G_{\Pi_n}$.*

*Proof.* We classify every clause $C$ appearing in $\Pi_n$ by the number of its negative literals and its positive-literal structure, showing that the clause type and all indexing parameters are uniquely recoverable from the set of literals $C$:

1. **Clauses with $2$ negative literals:** Only the hole axioms $H_{i, i', j}$. No derived clause has $\ge 2$ negative literals.
2. **Clauses with $1$ negative literal:** Only **Type Q** and **Type B** derived clauses (and no axioms).
   - In Type Q, $Q(k, h_1, i)$ has positive literals on pigeon $k + 1$ (specifically $n - 1 \ge 3$ positive literals, since active pairs exist only for $n \ge 4$) and its unique negative literal $\neg P_{i, h_1}$ has pigeon index $i \le k$, strictly less than the positive pigeon index $k + 1$. Thus the positive literals uniquely determine $k$ and $h_1$, and the negative literal uniquely determines $i$.
   - In Type B, $B(H, h, r)$ ($1 \le r \le k$) has unique negative literal $\neg P_{k+1, h}$ whose pigeon index $k + 1$ is strictly greater than every positive pigeon index ($\le k$). Hence Type B is completely disjoint from Type Q. Furthermore, the negative literal $\neg P_{k+1, h}$ uniquely recovers $k$ and $h$; if $k = n$ then $H = [n]$ and $r = n - |\{i \in [n] : P_{i, h} \in C\}|$; if $k < n$, then since $r \ge 1$ we have $P_{1, h} \notin B(H, h, r)$, so the set of holes appearing positively on pigeon $1$ is precisely $[n] \setminus H$ (uniquely recovering $H$), and $r = k - |\{i \in [k] : P_{i, h} \in C\}|$ (uniquely recovering $r$).
3. **Purely positive clauses (0 negative literals):** Only the pigeon axioms $A_i$, **Type U** clauses ($U(H, r)$ for active $(k, h_1)$, $1 \le r \le k$), and **Type E** clauses ($E(H, t)$, where $1 \le t \le k$ in Case A and $2 \le t \le k$ in Case B — recall that $E(H, 1)$ in Case B is the same node as $U(H, k)$, not a separate resolvent).
   - For $k = n$ (always Case A, $H = [n]$): $E([n], t) = \{P_{n+1, j} : t+1 \le j \le n\}$ ($1 \le t \le n$). At $t = n$ this is the unique empty clause $\Lambda$. For $1 \le t \le n - 1$, it is nonempty, involves only pigeon $n + 1$, and has cardinality $n - t \in \{1, \dots, n - 1\}$ (distinct from $A_{n+1}$, which has cardinality $n$, and distinct from every clause of level $k' \le n - 1$, which involves only pigeons $\le k' + 1 \le n$). Thus $t$ is uniquely recovered.
   - For $1 \le k \le n - 1$: every Type U and Type E clause has $[n] \setminus H \neq \emptyset$ and $[n] \setminus \{h_1, \dots, h_t\} \neq \emptyset$ (resp. $[n] \setminus \{h_1\} \neq \emptyset$), so every pigeon in $[k+1]$ occurs positively in $C$ (hence $\ge 2$ pigeons occur, distinguishing $C$ from every pigeon axiom $A_i$, which involves only $1$ pigeon). Therefore:
     - The maximum pigeon index occurring in $C$ is $k + 1$, uniquely recovering $k$.
     - Because $r \ge 1$ in Type U (removing $P_{1, h_1}$), in **both** Type U and Type E the set of holes missing on pigeon $1$ is precisely $H$, uniquely recovering $H$ (and hence $h_1 = \min(H)$ and whether $(k, h_1)$ is active or inactive!).
     - If $(k, h_1)$ is inactive, $C$ must be Type E, and the set of holes missing on pigeon $k + 1$ is $\{h_1, \dots, h_t\}$, uniquely recovering $t \in [k]$.
     - If $(k, h_1)$ is active, the set of holes missing on pigeon $k + 1$ has size $1$ (namely $\{h_1\}$) for all Type U clauses $U(H, r)$ ($1 \le r \le k$) and size $t \ge 2$ (namely $\{h_1, \dots, h_t\}$) for all Type E clauses $E(H, t)$ ($2 \le t \le k$). Thus Type U and Type E are completely disjoint! Within Type U, $r = k - |\{i \in [k] : P_{i, h_1} \in C\}|$ is uniquely recovered; within Type E, $t$ is uniquely recovered.

Hence all derived clauses are pairwise distinct and distinct from every axiom.

Finally, for reachability from $\Lambda = C([n])$: by backward induction from $k = n$ down to $k = 1$, every $C(H)$ ($|H| = k$) reaches its Type E spine $E(H, k-1), \dots, E(H, 1)$, all its Type B chains $B(H, h, k), \dots, B(H, h, 1)$, and (when active) its Type U chain $U(H, k), \dots, U(H, 1)$ together with all shared Type Q clauses $Q(k, h_1, 1), \dots, Q(k, h_1, k)$ (since $|\mathcal{F}_{k, h_1}| > k \ge 2 > 0$), as well as every level-$(k-1)$ clause $C(H \setminus \{h\})$ for $h \in H$. Since every $(k-1)$-subset $H'$ is contained in at least one $k$-subset $H$, every derived clause of $\Pi_n$ is reachable from $\Lambda$, and by Proposition 1 every axiom is reachable from $\Lambda$ as well. $\square$

---

### Lemma 3 (Full Regularity of $\Pi_n$)

*For every $n \ge 1$, the resolution refutation $\Pi_n$ is regular.*

*Proof.* For every subset $H \subseteq [n]$ of size $k \in \{0, 1, \dots, n\}$, define the variable set
$$
V(H) \;:=\; \{P_{i, j} : i \in [k+1],\ j \in H\}.
$$
We prove by induction on $k = 0, 1, \dots, n$ that:
1. every derived node $u$ created at level $\le k$ satisfies the regularity condition $x_u \notin \mathrm{Piv}(p_1(u)) \cup \mathrm{Piv}(p_2(u))$; and
2. for every $H \subseteq [n]$ of size $k$, the node $C(H)$ satisfies $\mathrm{Piv}(C(H)) \subseteq V(H)$.

**Base case ($k = 0$):** $C(\emptyset) = A_1$ is an axiom leaf, so $\mathrm{Piv}(C(\emptyset)) = \emptyset = V(\emptyset)$, and no resolvents are created at level $0$.

**Inductive step ($1 \le k \le n$):** Assume (1) and (2) hold for all levels $< k$. In particular, for every $H \subseteq [n]$ of size $k$ and every $h \in H$, the inductive hypothesis gives
$$
\mathrm{Piv}\big(C(H \setminus \{h\})\big) \;\subseteq\; V(H \setminus \{h\}) \;=\; \{P_{i, j} : i \in [k],\ j \in H \setminus \{h\}\}.
\tag{$\star$}
$$
Crucially, $V(H \setminus \{h\})$ contains **no variable in hole $h$** and **no variable of pigeon $k + 1$**.

We verify regularity and compute $\mathrm{Piv}(\cdot)$ for every node created at level $k$:

- **Type Q nodes ($Q(k, h_1, i)$ for active $(k, h_1)$, $i \in [k]$):**
  Both parents $A_{k+1}$ and $H_{i, k+1, h_1}$ are axiom leaves, so $\mathrm{Piv}(A_{k+1}) = \mathrm{Piv}(H_{i, k+1, h_1}) = \emptyset$. Thus $P_{k+1, h_1} \notin \emptyset$ (regular!), and
  $$
  \mathrm{Piv}\big(Q(k, h_1, i)\big) \;=\; \{P_{k+1, h_1}\}.
  $$

- **Type U nodes ($U(H, r)$ for active $(k, h_1)$, $H \in \mathcal{F}_{k, h_1}$, $r = 1, \dots, k$):**
  We show by inner induction on $r = 0, 1, \dots, k$ that each step is regular and
  $$
  \mathrm{Piv}\big(U(H, r)\big) \;\subseteq\; V(H \setminus \{h_1\}) \cup \{P_{1, h_1}, \dots, P_{r, h_1}\} \cup (\{P_{k+1, h_1}\} \text{ if } r \ge 1).
  $$
  For $r = 0$, $U(H, 0) = C(H \setminus \{h_1\})$, so this holds by $(\star)$.
  For $r \in \{1, \dots, k\}$, $U(H, r)$ resolves $U(H, r - 1)$ with $Q(k, h_1, r)$ on pivot $P_{r, h_1}$.
  - Does $P_{r, h_1}$ lie in $\mathrm{Piv}(U(H, r - 1))$? No: every variable in $V(H \setminus \{h_1\})$ has hole index $\neq h_1$; every variable in $\{P_{1, h_1}, \dots, P_{r-1, h_1}\}$ has pigeon index $\le r - 1 < r$; and $P_{k+1, h_1}$ has pigeon index $k + 1 > r$.
  - Does $P_{r, h_1}$ lie in $\mathrm{Piv}(Q(k, h_1, r)) = \{P_{k+1, h_1}\}$? No, since $r \le k < k + 1$.
  Thus $P_{r, h_1} \notin \mathrm{Piv}(U(H, r - 1)) \cup \mathrm{Piv}(Q(k, h_1, r))$ (regular!), and taking the union with $\{P_{r, h_1}\}$ preserves the inner invariant. At $r = k$, since $E(H, 1) = U(H, k)$:
  $$
  \mathrm{Piv}\big(E(H, 1)\big) \;\subseteq\; V(H \setminus \{h_1\}) \cup \{P_{1, h_1}, \dots, P_{k, h_1}, P_{k+1, h_1}\} \;=\; \{P_{i, j} : i \in [k],\ j \in H\} \cup \{P_{k+1, h_1}\}.
  \tag{$\dagger$}
  $$

- **Type B nodes ($B(H, h, r)$ for $h \in H$, $r = 1, \dots, k$):**
  We show by inner induction on $r = 0, 1, \dots, k$ that each step is regular and
  $$
  \mathrm{Piv}\big(B(H, h, r)\big) \;\subseteq\; V(H \setminus \{h\}) \cup \{P_{1, h}, \dots, P_{r, h}\}.
  $$
  For $r = 0$, $B(H, h, 0) = C(H \setminus \{h\})$, which holds by $(\star)$.
  For $r \in \{1, \dots, k\}$, $B(H, h, r)$ resolves $B(H, h, r - 1)$ with the axiom leaf $H_{r, k+1, h}$ (having $\mathrm{Piv} = \emptyset$) on pivot $P_{r, h}$. Since every variable in $V(H \setminus \{h\})$ has hole index $\neq h$ and every variable in $\{P_{1, h}, \dots, P_{r-1, h}\}$ has pigeon index $< r$, we have $P_{r, h} \notin \mathrm{Piv}(B(H, h, r - 1)) \cup \emptyset$ (regular!). At $r = k$:
  $$
  \mathrm{Piv}\big(B(H, h)\big) \;\subseteq\; V(H \setminus \{h\}) \cup \{P_{1, h}, \dots, P_{k, h}\} \;=\; \{P_{i, j} : i \in [k],\ j \in H\}.
  \tag{$\ddagger$}
  $$
  Notice that $\mathrm{Piv}(B(H, h))$ contains **no variable of pigeon $k + 1$**.

- **Type E nodes ($E(H, t)$ for $H = \{h_1 < \dots < h_k\}$):**
  We verify by inner induction on $t$ that each Type E inference is regular and
  $$
  \mathrm{Piv}\big(E(H, t)\big) \;\subseteq\; \{P_{i, j} : i \in [k],\ j \in H\} \cup \{P_{k+1, h_1}, \dots, P_{k+1, h_t}\}.
  $$
  - In Case A (inactive): at $t = 0$, $E(H, 0) = A_{k+1}$ is an axiom leaf with $\mathrm{Piv}(A_{k+1}) = \emptyset$, satisfying the bound.
  - In Case B (active): at $t = 1$, $E(H, 1) = U(H, k)$ satisfies the bound by $(\dagger)$.
  - For each subsequent step $t$ ($t = 1, \dots, k$ in Case A; $t = 2, \dots, k$ in Case B), $E(H, t)$ resolves $E(H, t - 1)$ with $B(H, h_t)$ on pivot $P_{k+1, h_t}$.
    - By the inner inductive bound on $E(H, t - 1)$, every variable of pigeon $k + 1$ in $\mathrm{Piv}(E(H, t - 1))$ has hole index in $\{h_1, \dots, h_{t-1}\}$, which does not contain $h_t$.
    - By $(\ddagger)$, $\mathrm{Piv}(B(H, h_t))$ contains no variable of pigeon $k + 1$ at all.
    Hence $P_{k+1, h_t} \notin \mathrm{Piv}(E(H, t - 1)) \cup \mathrm{Piv}(B(H, h_t))$ (regular!), and adding $P_{k+1, h_t}$ maintains the inner invariant.
  At $t = k$, $E(H, k) = C(H)$ satisfies
  $$
  \mathrm{Piv}\big(C(H)\big) \;\subseteq\; \{P_{i, j} : i \in [k],\ j \in H\} \cup \{P_{k+1, h} : h \in H\} \;=\; V(H).
  $$

This completes the induction and proves that $\Pi_n$ is regular. $\square$

---

### Lemma 4 (Exact Size Count and Exponential Savings Bound)

*For every integer $n \ge 1$, the number of resolvents in $\Pi_n$ is*
$$
S(n) \;=\; n(n+3)2^{n-2} - \Delta(n), \qquad \Delta(n) \;:=\; \sum_{k=2}^{n-2} \sum_{h=1}^{n-k+1} \max\!\left(0,\ \binom{n-h}{k-1} - k\right).
$$
*Moreover, for every integer $n \ge 4$:*
1. $\Delta(n) \ge n - 3 \ge 1$; and
2. $\Delta(n) \ge 2^n - \dfrac{n^3 + 3n^2 - 10n + 24}{6}$, and consequently $\Delta(n) = 2^n - O(n^3)$.

*Proof.* By Lemma 2, no resolvent is double-counted across types or levels. For each $k \in \{1, \dots, n\}$ and $h_1 \in \{1, \dots, n - k + 1\}$:
- If $(k, h_1)$ is inactive ($m_{k, h_1} \le k$), Case A uses $m_{k, h_1} \cdot k(k+1)$ resolvents, saving $0 = \max(0, m_{k, h_1} - k)$ relative to Cook's baseline.
- If $(k, h_1)$ is active ($m_{k, h_1} > k$), Case B uses $k + m_{k, h_1}(k^2 + k - 1) = m_{k, h_1} \cdot k(k+1) - (m_{k, h_1} - k)$ resolvents, saving $m_{k, h_1} - k = \max(0, m_{k, h_1} - k)$ relative to Cook's baseline.

Because $\sum_{h_1=1}^{n-k+1} m_{k, h_1} = \sum_{h_1=1}^{n-k+1} \binom{n - h_1}{k - 1} = \binom{n}{k}$, summing over all $k \in \{1, \dots, n\}$ and $h_1 \in \{1, \dots, n - k + 1\}$ and recalling that no pair is active at $k \in \{1, n - 1, n\}$ yields
$$
S(n) \;=\; \sum_{k=1}^{n} \binom{n}{k} k(k+1) - \sum_{k=2}^{n-2} \sum_{h=1}^{n-k+1} \max\!\left(0,\ \binom{n-h}{k-1} - k\right) \;=\; n(n+3)2^{n-2} - \Delta(n)
$$
by Proposition 2.

Now let $n \ge 4$:
1. The single term $(k, h) = (2, 1)$ lies in the range $2 \le k \le n - 2$ and $1 \le h \le n - 1$, and contributes $\max\!\big(0, \binom{n-1}{1} - 2\big) = n - 3 \ge 1$. Since all terms are nonnegative, $\Delta(n) \ge n - 3 \ge 1$.
2. For every $k \in \{2, \dots, n - 2\}$ and $h \in \{1, \dots, n - k + 1\}$, we have $\max\!\big(0, \binom{n-h}{k-1} - k\big) \ge \binom{n-h}{k-1} - k$. Summing first over $h = 1, \dots, n - k + 1$ (using the hockey-stick identity $\sum_{h=1}^{n-k+1} \binom{n-h}{k-1} = \binom{n}{k}$) gives
   $$
   \sum_{h=1}^{n-k+1} \max\!\left(0,\ \binom{n-h}{k-1} - k\right) \;\ge\; \binom{n}{k} - k(n - k + 1).
   $$
   Summing over $k = 2, \dots, n - 2$:
   - $\displaystyle\sum_{k=2}^{n-2} \binom{n}{k} = 2^n - \binom{n}{0} - \binom{n}{1} - \binom{n}{n-1} - \binom{n}{n} = 2^n - 2n - 2$.
   - Using $\sum_{k=1}^{n} k(n + 1 - k) = (n+1)\frac{n(n+1)}{2} - \frac{n(n+1)(2n+1)}{6} = \frac{n(n+1)(n+2)}{6}$ and subtracting the terms $k = 1$ (value $n$), $k = n - 1$ (value $2(n - 1)$), and $k = n$ (value $n$), whose sum is $4n - 2$, we get
     $$
     \sum_{k=2}^{n-2} k(n - k + 1) \;=\; \frac{n(n+1)(n+2)}{6} - (4n - 2).
     $$
   Therefore
   $$
   \Delta(n) \;\ge\; (2^n - 2n - 2) - \left(\frac{n(n+1)(n+2)}{6} - 4n + 2\right) \;=\; 2^n - \frac{n^3 + 3n^2 - 10n + 24}{6}.
   $$
   Since trivially $\Delta(n) \le \sum_{k=2}^{n-2} \sum_{h=1}^{n-k+1} \binom{n-h}{k-1} = 2^n - 2n - 2 < 2^n$, we have $\Delta(n) = 2^n - O(n^3)$. $\square$

---

### Proof of Theorem 1

Combining Lemmas 1, 2, 3, and 4 immediately yields Theorem 1: for every integer $n \ge 4$, $\Pi_n$ is a valid, regular, weakening-free, tautology-free, duplicate-free resolution refutation of Haken's $\mathrm{PHP}_n$ with exact size $S(n) = n(n+3)2^{n-2} - \Delta(n) < n(n+3)2^{n-2}$, contradicting Conjecture 6.2 of Alekhnovich et al. (2001/2007). By Proposition 1, every refutation of $\mathrm{PHP}_n$ uses all $N_{\mathrm{ax}}(n)$ axioms, so $\Pi_n$ also has strictly fewer total nodes ($N_{\mathrm{ax}}(n) + S(n) < N_{\mathrm{ax}}(n) + n(n+3)2^{n-2}$) and strictly fewer distinct clauses than Cook's refutation. $\square$

---

## 4. Explicit Smallest Counterexample ($n = 4$: Size $111 < 112$) and Remarks

### 4.1 Explicit Breakdown for $n = 4$

For $n = 4$ ($5$ pigeons, $4$ holes, $20$ variables, $N_{\mathrm{ax}}(4) = 5 + 4\binom{5}{2} = 45$ axioms), Cook's conjectured minimum size is $C_{\mathrm{Cook}}(4) = 4(4+3)2^{4-2} = 112$.

In $\Pi_4$, the level-by-level counts are:
- **$k = 1$ ($\binom{4}{1} = 4$ subsets):** all $(1, h_1)$ have $m_{1, h_1} = 1 \le 1$ (inactive) $\implies 4 \times 2 = 8$ resolvents.
- **$k = 2$ ($\binom{4}{2} = 6$ subsets):**
  - Star $\mathcal{F}_{2, 1} = \{\{1, 2\}, \{1, 3\}, \{1, 4\}\}$ has $m_{2, 1} = 3 > 2$ (**active**!).
    1. Shared pre-resolvents (**2 resolvents**):
       $$
       Q(2, 1, 1) = \{\neg P_{1,1}, P_{3,2}, P_{3,3}, P_{3,4}\}, \qquad Q(2, 1, 2) = \{\neg P_{2,1}, P_{3,2}, P_{3,3}, P_{3,4}\},
       $$
       obtained by resolving $A_3 = \{P_{3,1}, P_{3,2}, P_{3,3}, P_{3,4}\}$ with $H_{1,3,1} = \{\neg P_{1,1}, \neg P_{3,1}\}$ and $H_{2,3,1} = \{\neg P_{2,1}, \neg P_{3,1}\}$ on pivot $P_{3,1}$.
    2. For each $H = \{1, h_2\} \in \{\{1, 2\}, \{1, 3\}, \{1, 4\}\}$:
       - Resolve $C(\{h_2\})$ successively with $Q(2, 1, 1)$ (pivot $P_{1,1}$) and $Q(2, 1, 2)$ (pivot $P_{2,1}$) to obtain $U(H, 2) = E(H, 1) = \{P_{3,2}, P_{3,3}, P_{3,4}\} \cup \{P_{i, j} : i \in \{1,2\}, j \notin H\}$ (**2 resolvents**).
       - Derive $B(H, h_2)$ from $C(\{1\})$ using $H_{1, 3, h_2}$ and $H_{2, 3, h_2}$ (**2 resolvents**), and resolve $E(H, 1)$ with $B(H, h_2)$ on pivot $P_{3, h_2}$ to obtain $C(H)$ (**1 resolvent**).
       Total for each $H \in \mathcal{F}_{2, 1}$: $2 + 2 + 1 = 5$ resolvents (vs. Cook's $6$).
    Total for $\mathcal{F}_{2, 1}$: $2 + 3 \times 5 = 17$ resolvents (vs. Cook's $3 \times 6 = 18$, saving $1$ resolvent!).
  - Stars $\mathcal{F}_{2, 2} = \{\{2, 3\}, \{2, 4\}\}$ ($m_{2,2} = 2 \le 2$) and $\mathcal{F}_{2, 3} = \{\{3, 4\}\}$ ($m_{2,3} = 1 \le 2$) are inactive $\implies 3 \times 6 = 18$ resolvents.
  Total at $k = 2$: $17 + 18 = 35$ resolvents (vs. Cook's $36$).
- **$k = 3$ ($\binom{4}{3} = 4$ subsets):** $m_{3, 1} = 3 \le 3$, $m_{3, 2} = 1 \le 3$ (inactive) $\implies 4 \times 12 = 48$ resolvents.
- **$k = 4$ ($\binom{4}{4} = 1$ subset):** $m_{4, 1} = 1 \le 4$ (inactive) $\implies 1 \times 20 = 20$ resolvents.

**Total for $\Pi_4$:** $8 + 35 + 48 + 20 = \mathbf{111} < \mathbf{112}$ resolvents (and $45 + 111 = 156 < 157$ total clauses in the DAG).

### 4.2 Remarks

- **Remark 1 (Optimality of the $\min(H)$ star partition for 1-hole pre-resolution).** At any fixed level $k$, if one assigns each $H \in \binom{[n]}{k}$ to at most one hole $h \in H$ and activates a set $S \subseteq [n]$ of $r = |S|$ center holes (each paying $k$ shared pre-resolvents and saving $1$ per assigned $H$), then at most $\binom{n}{k} - \binom{n - r}{k}$ subsets $H \in \binom{[n]}{k}$ intersect $S$ (using the standard convention $\binom{a}{b} = 0$ for $0 \le a < b$), so the total saving is at most $\binom{n}{k} - \binom{n - r}{k} - rk = \sum_{h=1}^{r} \big(\binom{n - h}{k - 1} - k\big)$. Since $\binom{n - h}{k - 1} - k$ is nonincreasing in $h \in [n]$, activating all $h \in [n - k + 1]$ with $\binom{n - h}{k - 1} > k$ achieves the exact maximum possible saving among all 1-hole star partitions.
- **Remark 2 (Exactness at $n = 1$ and $n = 2$).** At $n = 1$, Proposition 1 gives $S_{\min}(\mathrm{PHP}_1) = 2 = C_{\mathrm{Cook}}(1)$. At $n = 2$, $C_{\mathrm{Cook}}(2) = 10$, and in fact $S_{\min}(\mathrm{PHP}_2) = 10$ admits an elementary five-line proof: let $\Pi$ be a minimal-size resolution refutation of $\mathrm{PHP}_2$ with $I$ resolvents (so every non-root node has out-degree $\deg^+(w) \ge 1$ toward resolvents, and by Proposition 1 all $L = 9$ axioms appear as leaves). First, every axiom of $\mathrm{PHP}_2$ has width $2$, and the resolvent of two clauses of width $\le 2$ has width $\le 2$, so every node $w$ in $\Pi$ has $|w^+| \le |w| \le 2$ positive literals. Second, counting parent slots gives $2I = \sum_{w \neq \Lambda} \deg^+(w) = (9 + I - 1) + \sum_{w \neq \Lambda} (\deg^+(w) - 1)$, whence $\sum_{w \neq \Lambda}(\deg^+(w) - 1) = I - 8$. Third, each resolution step $(C_1, C_2; x) \vdash R$ eliminates the positive literal $+x$, so $|C_1^+| + |C_2^+| - |R^+| \ge 1$; summing over all $I$ steps (with $|\Lambda^+| = 0$ and $\sum_{\text{axioms } w} |w^+| = 3 \cdot 2 + 6 \cdot 0 = 6$) yields
  $$
  I \;\le\; \sum_{\text{axioms } w} |w^+| + \sum_{w \neq \Lambda} (\deg^+(w) - 1)|w^+| \;\le\; 6 + 2(I - 8) \;=\; 2I - 10,
  $$
  hence $I \ge 10$. Thus Conjecture 6.2 is exact at $n \in \{1, 2\}$, while $n = 4$ is the smallest dimension at which $\Pi_n$ disproves it (with $S_{\min}(\mathrm{PHP}_3) \le 36$ left open).
- **Remark 3 (Verification).** The accompanying self-contained script `verify.py` (pure Python standard library, exact integer arithmetic only) constructs $\Pi_n$ explicitly for $n = 1, \dots, 7$, runs an independent line-by-line DAG checker verifying every axiom, strict binary resolution step, non-tautology, pairwise distinctness, full reachability from $\Lambda$, and exact DAG regularity, verifies minimal unsatisfiability of $\mathrm{PHP}_n$ for $n = 1, \dots, 7$ (plus exhaustive truth-table UNSAT checks for $n = 1, 2, 3$), and checks the closed-form identity and exponential savings lower bound through $n = 40$ (and star-partition optimality through $n = 20$).
