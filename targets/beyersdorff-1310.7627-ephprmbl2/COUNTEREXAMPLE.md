# Settlement of Beyersdorff–Kullmann `1310.7627v2` Question `que:ephprmbl2` (Items 1 and 2)

## Verdict Summary

For Cook's extended pigeonhole formulas $\mathrm{EPHP}_n$ (`arXiv:1310.7627v2`, `main.tex` §8.3 Definition 8.10 / `def:ephp` L3058–3072, Remark 1 L3075–3080; *SAT 2014* LNCS 8561:170–187 omits §8.3 and `que:ephprmbl2`) and the clause-set $\mathrm{EPHP}_n'$ obtained by iteratively removing all blocked $2$-clauses (Question 8.13 / `que:ephprmbl2`, L3099–3107): *(note `main.tex` L3069 has a minor index slip, flagged by the authors' `XXX` at L3067; the actual new variables appearing in L3065 and Remark 1 are $q^m_{i,j}$ for $2 \le m \le n$, $1 \le i \le m$, $1 \le j \le m - 1$.)*

1. **Item (1) — PROVED (for all $n \ge 1$; note $n = 0$ gives $0$, not $-1$):** Removal of blocked $2$-clauses is confluent, so $\mathrm{EPHP}_n'$ is uniquely defined. For every $n \ge 2$, the exact set of removed clauses is
   $$\mathcal{R}_n = \bigl\{ C_1(l, i, m(i)) = \{q^{l-1}_{i, m(i)}, \neg q^l_{i, m(i)}\} : 3 \le l \le n+1,\; 1 \le i \le l-1 \bigr\}, \qquad m(i) := \max(1, i - 1),$$
   of cardinality $c(\mathrm{EPHP}_n) - c(\mathrm{EPHP}_n') = \sum_{l=3}^{n+1} (l - 1) = \frac{n(n+1)}{2} - 1$. (For $n = 1$, $\mathrm{EPHP}_1 = \mathrm{PHP}^2_1$ has $0 = \frac{1 \cdot 2}{2} - 1$ blocked $2$-clauses.)
2. **Item (2) — DISPROVED (NO):** $\mathrm{EPHP}_n'$ does **not** require exponential-size resolution refutations. For every $n \ge 2$, $\mathrm{EPHP}_n'$ admits an explicit, constructive **polynomial-size resolution refutation of $O(n^4)$ steps** (and $2$ steps for $n = 1$, $0$ steps for $n = 0$).
3. **Item (3) — Context note:** Item (3) explains the motivation behind item (2) — attempting to separate resolution augmented with blocked-clause additions from plain resolution via $\mathrm{EPHP}_n'$ vs. $\mathrm{EPHP}_n$. Because $\mathrm{EPHP}_n'$ already has an $O(n^4)$ resolution refutation, it does **not** yield such a separation (for blocked $2$-clause additions without new variables, $\mathrm{BC}_2^-$). (Independently, $\mathrm{BC}$ with new variables simulates $\mathrm{ER}$ by Lemma 7.3 / `lem:erviablcl` in `1310.7627v2` L2911–2917, referencing `Ku96c` = Oliver Kullmann, *"On a generalization of extended resolution"*, *Discrete Applied Mathematics* 96–97:149–176, 1999; this same *DAM* 1999 paper is cited as `Kul99b` in `arXiv:2211.12456v2` L285–287 for $\mathrm{GER}^-$ — not to be confused with `1310.7627v2`'s `Ku99b`, which is ECCC `TR99-041`. Moreover, for unrestricted-width $\mathrm{BC}^-$ without new variables or deletions, Buss & Thapen, `arXiv:1909.00520v6` / *LMCS* 17(2:12), 2021, Lemma `lem:ER_to_BC` & Corollary `cor:PHP_X` — cited as `[BT21]` in `arXiv:2211.12456v2` L468–479 — already proved that adding blocked clauses of width $\le 3$ without new variables is exponentially stronger than resolution and constant-depth Frege on $\mathrm{PHP}_n \cup X^{m(n)}$.)

---

## Notation

For $3 \le l \le n + 1$, $1 \le i \le l - 1$, $1 \le j \le l - 2$, denote the four extension clauses of `def:ephp` Remark 1 by:
- $C_1(l, i, j) = \{q^{l-1}_{i,j}, \neg q^l_{i,j}\}$,
- $C_2(l, i, j) = \{q^{l-1}_{i,j}, \neg q^l_{i,l-1}, \neg q^l_{l,j}\}$,
- $C_3(l, i, j) = \{\neg q^{l-1}_{i,j}, q^l_{i,j}, q^l_{i,l-1}\}$,
- $C_4(l, i, j) = \{\neg q^{l-1}_{i,j}, q^l_{i,j}, q^l_{l,j}\}$.

The base formula $\mathrm{PHP}^{n+1}_n$ consists of:
- pigeon clauses $A_i = \{q^{n+1}_{i,1}, \dots, q^{n+1}_{i,n}\}$ for $1 \le i \le n + 1$,
- hole clauses $H(j, i_1, i_2) = \{\neg q^{n+1}_{i_1, j}, \neg q^{n+1}_{i_2, j}\}$ for $1 \le j \le n$ and $1 \le i_1 < i_2 \le n + 1$.

Recall Definition 7.1 (`def:blockKl`, `main.tex` L2859–2861): $C$ is *blocked for $x \in C$ w.r.t. $F$* iff every $D \in F$ with $\bar{x} \in D$ satisfies $|C \cap \bar{D}| \ge 2$.

---

## 1. Proof of Item (1): Exact Characterization and Confluence

**Confluence.** If $C$ is blocked for $x \in C$ w.r.t. $F$, then $C$ remains blocked for $x$ w.r.t. every subset $F' \subseteq F$ containing $C$ (the universal quantifier ranges over fewer clauses $D$). Let $F_1, F_2$ be two terminal clause-sets obtained from $\mathrm{EPHP}_n$ by iteratively removing blocked $2$-clauses. If $F_2 \not\subseteq F_1$, let $C$ be the first clause in the removal sequence producing $F_1$ such that $C \in F_2$, and let $G$ be the clause-set immediately before $C$ is removed. By choice of $C$, we have $F_2 \subseteq G$; since $C$ is blocked w.r.t. $G$, it is blocked w.r.t. $F_2$, contradicting that $F_2$ contains no blocked $2$-clauses. Thus $F_2 \subseteq F_1$, and symmetrically $F_1 \subseteq F_2$.

**Exact set $\mathcal{R}_n$ ($n \ge 2$).** Define $m(i) := \max(1, i - 1)$. For $3 \le l \le n+1$ and $1 \le i \le l-1$, we have $1 \le m(i) \le l-2$ (if $i = 1$, $m(1) = 1 \le l-2$; if $2 \le i \le l-1$, $1 \le i-1 \le l-2$). Hence
$$|\mathcal{R}_n| = \sum_{l=3}^{n+1} (l - 1) = \sum_{t=2}^n t = \frac{n(n+1)}{2} - 1.$$

*(a) Every clause in $\mathcal{R}_n$ can be removed.* Remove the clauses of $\mathcal{R}_n$ in increasing order of level $l = 3, 4, \dots, n+1$. When removing $C_1(l, i, m(i))$, consider its positive literal $q^{l-1}_{i, m(i)}$. Which clauses in the current formula contain $\neg q^{l-1}_{i, m(i)}$?
- From level $l$: only $C_3(l, i, m(i))$ and $C_4(l, i, m(i))$. Both contain $q^l_{i, m(i)}$, which clashes with $\neg q^l_{i, m(i)} \in C_1(l, i, m(i))$, so $|C_1 \cap \bar{D}| \ge 2$.
- From level $l - 1$ (only when $l \ge 4$):
  - $C_1(l-1, i, m(i))$ (present only when $i \le l-2$ and $m(i) \le l-3$) belongs to $\mathcal{R}_n$ at level $l - 1$ and has already been removed.
  - A clause $C_2(l-1, i', j') = \{q^{l-2}_{i',j'}, \neg q^{l-1}_{i', l-2}, \neg q^{l-1}_{l-1, j'}\}$ ($1 \le i' \le l-2$, $1 \le j' \le l-3$) contains $\neg q^{l-1}_{i, m(i)}$ iff either $(i, m(i)) = (i', l-2)$ or $(i, m(i)) = (l-1, j')$. The first forces $m(i') = l - 2$, so $i' \ge l - 1$, impossible; the second forces $j' = m(l-1) = l - 2$, impossible since $j' \le l - 3$.
- No clause of $\mathrm{PHP}^{n+1}_n$ (since $l - 1 \le n$) and no clause of any other level contains $q^{l-1}_{i, m(i)}$.

Thus $C_1(l, i, m(i))$ is blocked on $q^{l-1}_{i, m(i)}$ and can be removed.

*(b) No $2$-clause in $F' := \mathrm{EPHP}_n \setminus \mathcal{R}_n$ is blocked.* The $2$-clauses in $F'$ are:
1. Hole clauses $H(j, i_1, i_2) = \{\neg q^{n+1}_{i_1, j}, \neg q^{n+1}_{i_2, j}\}$: for $\neg q^{n+1}_{i_1, j}$, the pigeon clause $A_{i_1} \in F'$ contains $q^{n+1}_{i_1, j}$ and no negative literals, so $|H \cap \bar{A}_{i_1}| = 1$; symmetrically for $\neg q^{n+1}_{i_2, j}$ using $A_{i_2}$.
2. Surviving $C_1(l, i, j) = \{q^{l-1}_{i, j}, \neg q^l_{i, j}\}$ with $j \neq m(i)$ ($3 \le l \le n+1$, $1 \le i \le l-1$, $1 \le j \le l-2$):
   - *On $\neg q^l_{i, j}$:* If $l = n+1$, $A_i \in F'$ contains $q^{n+1}_{i, j}$ and no level-$n$ variables, so $|C_1 \cap \bar{A}_i| = 1$. If $3 \le l \le n$, then $C_2(l+1, i, j) \in F'$ (since $l+1 \le n+1$, $i \le l-1 < l$, $j \le l-2 < l-1$, and $C_2$ has length $3$) contains $q^l_{i, j}$ and no level-$(l-1)$ variables, so $|C_1 \cap \overline{C_2(l+1, i, j)}| = 1$.
   - *On $q^{l-1}_{i, j}$:* Since $j \neq m(i)$, we must have $l \ge 4$ (at $l = 3$, $j = 1 = m(1) = m(2)$) and $(i, j) \neq (l-1, l-2)$ (since $m(l-1) = l-2$).
     - If $i = l-1$ (so $1 \le j \le l-3$), then $C_2(l-1, 1, j) \in F'$ contains $\neg q^{l-1}_{l-1, j}$ and no level-$l$ variables.
     - If $j = l-2$ (so $1 \le i \le l-2$), then $C_2(l-1, i, 1) \in F'$ contains $\neg q^{l-1}_{i, l-2}$ and no level-$l$ variables.
     - If $1 \le i \le l-2$ and $1 \le j \le l-3$ (with $j \neq m(i)$), then $C_1(l-1, i, j) \in F'$ (as $j \neq m(i)$) contains $\neg q^{l-1}_{i, j}$ and no level-$l$ variables.
     In all three cases $|C_1 \cap \bar{D}| = 1$.
3. When $n = 2$, the three pigeon clauses $A_i = \{q^3_{i, 1}, q^3_{i, 2}\}$ ($i \in \{1, 2, 3\}$) also have length $2$ and lie in $F'$ (so $|F'| = 15$ with $3$ pigeon, $6$ hole, and $6$ remaining level-$3$ clauses; for $n \ge 3$ all $A_i$ have length $n \ge 3$). For each literal $q^3_{i, j} \in A_i$ ($j \in \{1, 2\}$), pick any $i' \in \{1, 2, 3\} \setminus \{i\}$; then $H(j, \min(i, i'), \max(i, i')) \in F'$ contains $\neg q^3_{i, j}$ and satisfies $|A_i \cap \bar{H}| = 1$ (since $H$'s other literal belongs to pigeon $i' \neq i$). Thus none of the $A_i$ is blocked.

Hence $F' = \mathrm{EPHP}_n'$, proving $c(\mathrm{EPHP}_n) - c(\mathrm{EPHP}_n') = n(n+1)/2 - 1$. For $n = 1$, $\mathrm{EPHP}_1 = \mathrm{PHP}^2_1$ has only one $2$-clause $\{\neg q^2_{1,1}, \neg q^2_{2,1}\}$, blocked on neither literal (by the unit clauses $\{q^2_{1,1}\}, \{q^2_{2,1}\}$), so $c(\mathrm{EPHP}_1) - c(\mathrm{EPHP}_1') = 0 = 1 \cdot 2 / 2 - 1$. $\square$

---

## 2. Proof of Item (2): $O(n^4)$-Step Resolution Refutation of $\mathrm{EPHP}_n'$

Let $n \ge 2$. The key observation is that Cook's level-by-level reduction from $\mathrm{PHP}^l_{l-1}$ to $\mathrm{PHP}^{l-1}_{l-2}$ still works with **only polynomial blowup** if each missing implication $q^l_{i, m(i)} \Rightarrow q^{l-1}_{i, m(i)}$ is compensated by carrying the "escape" variables $q^t_{i, m(i)}$ ($t \ge l$) as disjuncts.

For every $2 \le l \le n + 1$, $1 \le i \le l$, and $1 \le j \le l - 1$, define the set of positive variables
$$S(l, i, j) := \begin{cases} \{q^t_{i, j} : l \le t \le n + 1\} & \text{if } j = m(i) = \max(1, i - 1), \\ \{q^l_{i, j}\} & \text{if } j \neq m(i). \end{cases}$$
Every variable in $S(l, i, j)$ exists because $1 \le i \le l \le t$ and $1 \le j \le l - 1 \le t - 1$. Also $q^l_{i, j} \in S(l, i, j)$ always holds, and for any fixed $l$, the sets $S(l, i, j)$ are pairwise disjoint over distinct pairs $(i, j)$.

We prove by downward induction on $l = n + 1, n, \dots, 2$ that the following clause family $\mathcal{I}(l)$ is derivable by resolution from $\mathrm{EPHP}_n'$:
- **$\mathrm{ALO}(l, i)$** for $1 \le i \le l$: the positive clause $\bigcup_{j=1}^{l-1} S(l, i, j)$.
- **$\mathrm{AMO}(l, h, v_1, v_2)$** for $1 \le h \le l - 1$, $1 \le i_1 < i_2 \le l$, $v_1 \in S(l, i_1, h)$, $v_2 \in S(l, i_2, h)$: the binary clause $\{\neg v_1, \neg v_2\}$.

**Base case ($l = n + 1$).** $S(n+1, i, j) = \{q^{n+1}_{i, j}\}$, so $\mathcal{I}(n+1) = \mathrm{PHP}^{n+1}_n \subseteq \mathrm{EPHP}_n'$ ($0$ steps).

**Inductive step ($\mathcal{I}(l) \implies \mathcal{I}(l - 1)$, for $3 \le l \le n + 1$).**

*(i) Deriving $\mathrm{ALO}(l - 1, i)$ for each $1 \le i \le l - 1$.*
- Start with $\mathrm{ALO}(l, i)$. For each $1 \le j \le l - 2$ with $j \neq m(i)$, we have $S(l, i, j) = \{q^l_{i, j}\}$ and $C_1(l, i, j) = \{q^{l-1}_{i, j}, \neg q^l_{i, j}\} \in \mathrm{EPHP}_n'$. Resolve successively with these $C_1(l, i, j)$ on $q^l_{i, j}$. Since $i \le l - 1$ implies $m(i) \le l - 2 < l - 1$ (as $l \ge 3$), we have $S(l, i, l-1) = \{q^l_{i, l-1}\}$. This produces the purely positive clause
  $$D_1 = \{q^l_{i, l-1}\} \cup \bigl(S(l - 1, i, m(i)) \setminus \{q^{l-1}_{i, m(i)}\}\bigr) \cup \bigcup_{\substack{1 \le j \le l-2 \\ j \neq m(i)}} \{q^{l-1}_{i, j}\}.$$
- Start with $\mathrm{ALO}(l, l) = \bigl(\bigcup_{j=1}^{l-2} S(l, l, j)\bigr) \cup S(l, l, l-1)$. Since $m(l) = \max(1, l-1) = l-1$ (as $l \ge 3$), we have $S(l, l, j) = \{q^l_{l, j}\}$ for every $1 \le j \le l - 2$.
  - For each $v \in S(l, l, l-1)$, resolve with $\mathrm{AMO}(l, l-1, q^l_{i, l-1}, v) = \{\neg q^l_{i, l-1}, \neg v\} \in \mathcal{I}(l)$ on $v$.
  - For each $1 \le j \le l - 2$, resolve with $C_2(l, i, j) = \{q^{l-1}_{i, j}, \neg q^l_{i, l-1}, \neg q^l_{l, j}\} \in \mathrm{EPHP}_n'$ on $q^l_{l, j}$.
  This produces $D_2 = \{\neg q^l_{i, l-1}\} \cup \{q^{l-1}_{i, j} : 1 \le j \le l - 2\}$.
- Resolve $D_1$ and $D_2$ on $q^l_{i, l-1}$. No tautology can arise because every literal of $D_1$ and every literal of $D_2 \setminus \{\neg q^l_{i, l-1}\}$ is positive. The resolvent is identically $\mathrm{ALO}(l - 1, i)$.

Number of steps for all $1 \le i \le l - 1$: at most $(l - 1) \cdot ((l - 2) + (n + 2 - l) + (l - 2) + 1) \le 2n^2$ per level, hence $O(n^3)$ overall.

*(ii) Deriving $\mathrm{AMO}(l - 1, h, v_1, v_2)$ for $1 \le h \le l - 2$, $1 \le i_1 < i_2 \le l - 1$, $v_1 \in S(l - 1, i_1, h)$, $v_2 \in S(l - 1, i_2, h)$.*
Every $v \in S(l - 1, i, h)$ satisfies either $v = q^{l-1}_{i, h}$ or $v \in S(l, i, h)$. Recall $q^l_{i_1, h} \in S(l, i_1, h)$, $q^l_{i_2, h} \in S(l, i_2, h)$, $q^l_{l, h} \in S(l, l, h)$, $q^l_{i_1, l-1} \in S(l, i_1, l-1)$, and $q^l_{i_2, l-1} \in S(l, i_2, l-1)$.
- **Case A** ($v_1 \in S(l, i_1, h)$ and $v_2 \in S(l, i_2, h)$): $\{\neg v_1, \neg v_2\} \in \mathcal{I}(l)$ already ($0$ steps).
- **Case B** ($v_1 = q^{l-1}_{i_1, h}$ and $v_2 \in S(l, i_2, h)$): resolve $C_4(l, i_1, h) = \{\neg v_1, q^l_{i_1, h}, q^l_{l, h}\} \in \mathrm{EPHP}_n'$ with $\{\neg q^l_{l, h}, \neg v_2\} \in \mathcal{I}(l)$ on $q^l_{l, h}$ to get $\{\neg v_1, q^l_{i_1, h}, \neg v_2\}$, then resolve with $\{\neg q^l_{i_1, h}, \neg v_2\} \in \mathcal{I}(l)$ on $q^l_{i_1, h}$ to get $\{\neg v_1, \neg v_2\}$ ($2$ steps).
- **Case C** ($v_1 \in S(l, i_1, h)$ and $v_2 = q^{l-1}_{i_2, h}$): symmetric to Case B using $C_4(l, i_2, h)$, $\{\neg q^l_{l, h}, \neg v_1\}$, and $\{\neg q^l_{i_2, h}, \neg v_1\}$ ($2$ steps).
- **Case D** ($v_1 = q^{l-1}_{i_1, h}$ and $v_2 = q^{l-1}_{i_2, h}$): using Case B with $q^l_{i_2, h}$ and Case C with $q^l_{i_1, h}$, derive $x_1 = \{\neg v_1, \neg q^l_{i_2, h}\}$ and $y_1 = \{\neg v_2, \neg q^l_{i_1, h}\}$ ($4$ steps). Then:
  - resolve $C_3(l, i_2, h) = \{\neg v_2, q^l_{i_2, h}, q^l_{i_2, l-1}\}$ with $x_1$ on $q^l_{i_2, h}$ to get $z_1 = \{\neg v_1, \neg v_2, q^l_{i_2, l-1}\}$;
  - resolve $C_3(l, i_1, h) = \{\neg v_1, q^l_{i_1, h}, q^l_{i_1, l-1}\}$ with $y_1$ on $q^l_{i_1, h}$ to get $z_2 = \{\neg v_1, \neg v_2, q^l_{i_1, l-1}\}$;
  - resolve $z_1$ with $\{\neg q^l_{i_1, l-1}, \neg q^l_{i_2, l-1}\} \in \mathcal{I}(l)$ on $q^l_{i_2, l-1}$ to get $z_3 = \{\neg v_1, \neg v_2, \neg q^l_{i_1, l-1}\}$;
  - resolve $z_2$ with $z_3$ on $q^l_{i_1, l-1}$ to get $\{\neg v_1, \neg v_2\}$ ($4$ more steps; $8$ total).

Number of steps at level $l$: Case D runs $\binom{l-1}{2}(l-2) = O(l^3)$ times; for each $h \in [1, l-2]$, at most two pigeons $i \in [1, l-1]$ satisfy $m(i) = h$ (namely $i \in \{1, 2\}$ if $h = 1$, and $i = h + 1$ if $h \ge 2$), each with $|S(l, i, h)| = n + 2 - l \le n$, so Cases B and C run at most $2(l-2) \cdot 2(l-2) n = O(l^2 n)$ times. Summing over $l = 3, \dots, n + 1$ gives $O(n^4)$ resolution steps total.

**Final step (from $\mathcal{I}(2)$).** Set $S_1 := S(2, 1, 1)$ and $S_2 := S(2, 2, 1)$ (disjoint sets of size $n$). We have $\mathrm{ALO}(2, 1) = S_1$, $\mathrm{ALO}(2, 2) = S_2$, and $\{\neg v_1, \neg v_2\}$ for all $v_1 \in S_1, v_2 \in S_2$.
- For each $v_1 \in S_1$, resolve $S_2$ with $\{\neg v_1, \neg v_2\}$ for all $v_2 \in S_2$ to obtain the unit clause $\{\neg v_1\}$ ($n^2$ steps).
- Resolve $S_1$ with $\{\neg v_1\}$ for all $v_1 \in S_1$ to derive $\bot$ ($n$ steps).

Total resolution proof size: $O(n^4)$ (exact verified counts in `verify.py`: $n=1$: $2$, $n=2$: $24$, $n=5$: $800$, $n=10$: $12{,}200$, $n=12$: $25{,}104$). Thus $\mathrm{EPHP}_n'$ has polynomial-size resolution refutations, refuting an exponential resolution lower bound in item (2). $\square$
