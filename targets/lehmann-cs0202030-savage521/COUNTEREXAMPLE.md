# Counterexample to Lehmann's Savage 5.2.1 Without-(Q7) Conjecture

## Statement Disproved

In `arXiv:cs/0202030v1` (*Proc. UAI 1996*:381–388, Subsection 5.2, `\label{sec:S5.2.1}`, `CoRR.tex:L907–924`), Daniel Lehmann considers acts $f, g : S \to F$ taking finitely many values $\{c_0, \ldots, c_n\}$ on an event $A \subseteq S$, with $F_i := \{s \in A \mid f(s) = c_i\}$ and $G_i := \{s \in A \mid g(s) = c_i\}$, and asks whether the postulates `(Q1)–(Q6)` together with $F_i \sim G_i$ for every $i$ imply $f \sim_A g$. He conjectures that `(Q1)–(Q6)` do not imply $f \sim_A g$, noting that he lacks a counterexample.

We confirm this conjecture with an explicit finite counterexample on $|S| = 6$ states and $|F| = 3$ totally ordered consequences. The preference structure satisfies `(Q0)–(Q6)` (indeed, the stronger cancellation axiom `(Q'4)` with no negligible events and no nonempty null events), induces a standard generalized qualitative probability (`def:qualprop` and `def:families`), and gives $f \not\le_S g$ and $g \not\le_S f$ (so $f$ and $g$ are not merely non-indifferent, they are undecided).

## Construction

Let $S = \{0, 1, 2, 3, 4, 5\}$ and $F = \{0, 1, 2\}$ (with standard integer order $0 < 1 < 2$). An act is a function $u : S \to F$, written as a 6-tuple $(u(0), u(1), u(2), u(3), u(4), u(5))$.

Define three pairs of disjoint 2-element events $(F_i, G_i)$ and their 4-element unions $U_i = F_i \cup G_i$:

| $i$ | $F_i$ | $G_i$ | $U_i = F_i \cup G_i$ |
|-----|-------|-------|----------------------|
| $0$ | $\{0, 1\}$ | $\{2, 3\}$ | $\{0, 1, 2, 3\}$ |
| $1$ | $\{2, 4\}$ | $\{0, 5\}$ | $\{0, 2, 4, 5\}$ |
| $2$ | $\{3, 5\}$ | $\{1, 4\}$ | $\{1, 3, 4, 5\}$ |

Observe that:
- $\{F_0, F_1, F_2\}$ partitions $S$, and $\{G_0, G_1, G_2\}$ partitions $S$.
- $F_i \cap G_i = \emptyset$ and $|F_i| = |G_i| = 2$ for each $i \in \{0, 1, 2\}$.
- The pairwise intersections are $U_0 \cap U_1 = \{0, 2\}$, $U_0 \cap U_2 = \{1, 3\}$, and $U_1 \cap U_2 = \{4, 5\}$; in particular, $U_i \cup U_j = S$ whenever $i \neq j$.

For any event $A \subseteq S$ and acts $u, v : S \to F$, write $u \approx_A^0 v$ if there exist $i \in \{0, 1, 2\}$ with $U_i \subseteq A$ and consequences $d < c$ in $F$ such that:
1. $u =_{A \setminus U_i} v$, and
2. $\{u|_{U_i}, v|_{U_i}\} = \{w_{F_i}^{c,d}|_{U_i}, w_{G_i}^{c,d}|_{U_i}\}$,

where $w_X^{c,d}$ is defined in `CoRR.tex:L489–492` ($c$ on $X$, $d$ outside $X$). Let $\approx_A$ be the reflexive-symmetric-transitive closure of $\approx_A^0$ on acts modulo $=_A$ (i.e., identify acts that agree on $A$).

Define the preference relation $\le_A$ for every event $A \subseteq S$ by:
$$u \le_A v \iff \bigl(u \approx_A v\bigr) \;\text{ or }\; \sum_{s \in A} u(s) < \sum_{s \in A} v(s).$$
(For $A = \emptyset$, the empty sum is $0$ and $u =_\emptyset v$, so $u \le_\emptyset v$ holds for all $u, v$.)

## Structural Lemma on $\approx_A$

**Lemma.** For every $A \subseteq S$ and all acts $u, v : S \to F$:
1. If $u \approx_A v$, then $\sum_{s \in A} u(s) = \sum_{s \in A} v(s)$.
2. $u \approx_A v$ if and only if either $u =_A v$ or $u \approx_A^0 v$.

*Proof.*
1. Every $\approx_A^0$ step changes two coordinates (on $F_i$ or $G_i$) from $c$ to $d$ and two coordinates (on the partner set) from $d$ to $c$, preserving the sum $\sum_{s \in A} u(s)$. Induction along any chain of $\approx_A^0$ steps gives equality of sums.
2. It suffices to show that if $u \approx_A^0 v$ via $U_i$ (with values $d < c$) and $v \approx_A^0 w$ via $U_j$ ($j \neq i$, with values $d' < c'$), then either $u =_A w$ or $u \approx_A^0 w$. Since $U_i \cup U_j = S$, necessarily $A = S$. Note that $U_i \cap U_j$ consists of one element of $F_i$ and one element of $G_i$ (for $(0,1)$: $\{0,2\}$; for $(0,2)$: $\{1,3\}$; for $(1,2)$: $\{4,5\}$), and likewise one element of $F_j$ and one element of $G_j$. Since $v$ is constant on each of $F_i, G_i, F_j, G_j$ with distinct values on $F_i$ vs. $G_i$ and on $F_j$ vs. $G_j$, we must have $\{c', d'\} = \{c, d\}$. Checking all 6 ordered pairs $(i, j)$ and both choices of which partner takes $c$ yields exactly six 3-element equivalence classes (two per pair $d < c$ in $\{(0,1), (1,2), (0,2)\}$):
   - $T_{d,c}^{(1)} = \{(d,d,c,c,d,c),\; (c,c,d,d,d,c),\; (d,c,c,d,c,d)\}$,
   - $T_{d,c}^{(2)} = \{(d,d,c,c,c,d),\; (c,c,d,d,c,d),\; (c,d,d,c,d,c)\}$.

   Every pair of distinct acts in $T_{d,c}^{(1)}$ differs on exactly one $U_k$:
   - $(d,d,c,c,d,c)$ and $(c,c,d,d,d,c)$ differ on $U_0 = \{0,1,2,3\}$ (agreeing on $\{4,5\}$),
   - $(c,c,d,d,d,c)$ and $(d,c,c,d,c,d)$ differ on $U_1 = \{0,2,4,5\}$ (agreeing on $\{1,3\}$),
   - $(d,d,c,c,d,c)$ and $(d,c,c,d,c,d)$ differ on $U_2 = \{1,3,4,5\}$ (agreeing on $\{0,2\}$),

   and in each case restricts to $\{w_{F_k}^{c,d}, w_{G_k}^{c,d}\}$ on $U_k$. Symmetrically, every pair in $T_{d,c}^{(2)}$ is connected by a single $\approx_S^0$ step:
   - $(d,d,c,c,c,d)$ and $(c,c,d,d,c,d)$ via $U_0$,
   - $(d,d,c,c,c,d)$ and $(c,d,d,c,d,c)$ via $U_1$,
   - $(c,c,d,d,c,d)$ and $(c,d,d,c,d,c)$ via $U_2$.

   No member of $T_{d,c}^{(1)} \cup T_{d,c}^{(2)}$ has a third $\approx_S^0$ neighbor (on the third $U_k$, it takes both $c$ and $d$ inside $F_k$ and inside $G_k$). Thus every other non-trivial $\approx_A$-class has size $2$, and every pair of distinct equivalent acts differs by a single $\approx_A^0$ step. $\square$

As an immediate consequence of Lemma (1) and asymmetry of $<$, indifference satisfies:
$$u \sim_A v \iff u \approx_A v.$$

## Verification of Postulates (Q0)–(Q6)

- **(Q0) (Reflexivity):** $u =_A u \implies u \approx_A u \implies u \le_A u$.
- **(Q1) (Transitivity):** Suppose $u \le_A v$ and $v \le_A w$. If $u \approx_A v$ and $v \approx_A w$, then $u \approx_A w$ since $\approx_A$ is an equivalence relation. Otherwise, at least one inequality is a strict sum inequality; since $\approx_A$ preserves $\sum_A$ by Lemma (1), we obtain $\sum_A u < \sum_A w$, hence $u \le_A w$.
- **(Q2) (Local equivalence):** If $u =_A v$, then $u \approx_A v$ and $v \approx_A u$, so $u \sim_A v$.
- **(Q3):** Let $A \cap B = \emptyset$, $u \le_A v$, and $u \sim_B v$. Then $u \approx_B v$, so $\sum_B u = \sum_B v$ by Lemma (1).
  - If $u \approx_A v$, apply the $\approx_A^0$ swap (if any, touching only $U_i \subseteq A$) and then the $\approx_B^0$ swap (if any, touching only $U_j \subseteq B$) to get $u \approx_{A \cup B} v$, hence $u \le_{A \cup B} v$.
  - If $\sum_A u < \sum_A v$, then $\sum_{A \cup B} u = \sum_A u + \sum_B u < \sum_A v + \sum_B v = \sum_{A \cup B} v$, hence $u \le_{A \cup B} v$.
- **(Q4) (in fact, the stronger `(Q'4)` without negligible events):** Let $A \cap B = \emptyset$, $u \le_{A \cup B} v$, and $u \sim_B v$. Then $u \approx_B v$, so $\sum_B u = \sum_B v$.
  - If $\sum_{A \cup B} u < \sum_{A \cup B} v$, subtracting $\sum_B u = \sum_B v$ yields $\sum_A u < \sum_A v$, hence $u \le_A v$.
  - If $u \approx_{A \cup B} v$ and $u \neq_{A \cup B} v$, then by Lemma (2), $u \approx_{A \cup B}^0 v$ for a unique $U_i \subseteq A \cup B$, so $\{s \in A \cup B \mid u(s) \neq v(s)\} = U_i$. Since $u \approx_B v$, by Lemma (2) either:
    - $u =_B v$, so $B \cap U_i = \emptyset$, hence $U_i \subseteq A$ and $u \approx_A^0 v$, giving $u \le_A v$; or
    - $u \approx_B^0 v$ for some $U_j \subseteq B$, so $\{s \in B \mid u(s) \neq v(s)\} = U_j \subseteq U_i$; since $|U_j| = |U_i| = 4$, we get $U_i = U_j \subseteq B$, hence $u =_A v$, giving $u \le_A v$.
- **(Q5) and null events (`def:null`):** For any constant act $c \in F$ and any event $A \subseteq S$, $c$ is constant on every $U_i \subseteq A$, so no $\approx_A^0$ step applies to $c$; thus $c$ forms a singleton $\approx_A$-class. For any nonempty $A \subseteq S$, $\sum_A c = |A| c$, so $c \le_A d \iff c \le d$. In particular, $2 \not\le_A 0$, so no nonempty event is null (only $\emptyset$ is null), and if $A$ is non-null and $c \le_A d$, then $c \le d$, so $c \le_B d$ for every $B \subseteq S$.
- **(Q6):** $0 < 1 < 2$, so in particular $0 < 2$.

## Verification of $F_i \sim G_i$ and Refutation of $f \sim_S g$

Take $A = S$, $n = 2$, $c_i = i$ for $i \in \{0, 1, 2\}$, and define:
$$f = (0, 0, 1, 2, 1, 2), \qquad g = (1, 2, 0, 0, 2, 1).$$

Check the level sets:
- $f^{-1}(0) = \{0, 1\} = F_0$, $g^{-1}(0) = \{2, 3\} = G_0$.
- $f^{-1}(1) = \{2, 4\} = F_1$, $g^{-1}(1) = \{0, 5\} = G_1$.
- $f^{-1}(2) = \{3, 5\} = F_2$, $g^{-1}(2) = \{1, 4\} = G_2$.

1. **$F_i \sim G_i$ for all $i \in \{0, 1, 2\}$ (`def:plaus`, `CoRR.tex:L548–556`):**
   For every $i \in \{0, 1, 2\}$ and every pair $d < c$ in $F = \{0, 1, 2\}$ (namely $(0,1)$, $(1,2)$, $(0,2)$), the acts $w_{F_i}^{c,d}$ and $w_{G_i}^{c,d}$ satisfy $w_{F_i}^{c,d} \approx_{U_i}^0 w_{G_i}^{c,d}$ by definition of $\approx_{U_i}^0$ (since $F_i \cup G_i = U_i$). Hence $w_{F_i}^{c,d} \sim_{F_i \cup G_i} w_{G_i}^{c,d}$ for all $d < c$, so $F_i \le G_i$ and $G_i \le F_i$, i.e., $F_i \sim G_i$.

2. **$f \not\le_S g$ and $g \not\le_S f$ (hence $f \not\sim_S g$):**
   First, the sums are equal:
   $$\sum_{s \in S} f(s) = 0 + 0 + 1 + 2 + 1 + 2 = 6 = 1 + 2 + 0 + 0 + 2 + 1 = \sum_{s \in S} g(s).$$
   Second, no $\approx_S^0$ step applies to $f$, because $f$ takes all three values $\{0, 1, 2\}$ on each $U_i$:
   - $f|_{U_0} = (0, 0, 1, 2)$,
   - $f|_{U_1} = (0, 1, 1, 2)$ (indices $0, 2, 4, 5$),
   - $f|_{U_2} = (0, 2, 1, 2)$ (indices $1, 3, 4, 5$).

   Therefore $f$ is a singleton $\approx_S$-class, so $f \not\approx_S g$. Combined with $\sum_S f = \sum_S g = 6$, this yields $f \not\le_S g$ and $g \not\le_S f$.

## Remarks

1. **Induced g.q.p. is standard:** By Theorem `the:comp` of `cs/0202030v1` (and verified directly on all $64$ subsets in `verify.py`), the plausibility relation $\le$ defined by `def:plaus` satisfies all four axioms of `def:qualprop` and is standard ($X \cap Y = \emptyset, X \neq \emptyset \implies Y < X \cup Y$).
2. **Where `(Q7)` breaks:** Take $f_0 = (1, 1, 1, 2, 1, 2)$ and $g_0 = (1, 2, 1, 1, 2, 1)$. Then $f_0 \approx_S^0 g_0$ via $U_2 = \{1, 3, 4, 5\}$ ($d=1, c=2$), so $f_0 \sim_S g_0$. Applying `(Q7)` with $A = F_0 = \{0,1\}$, $B = G_0 = \{2,3\}$, $D = S$, $d = 1$, $c = 0$ (where $w_{F_0}^{0,1} = w_{G_0}^{1,0} \sim_{U_0} w_{F_0}^{1,0} = w_{G_0}^{0,1}$) would force $f \le_S g$, which fails.
3. **Arbitrary larger consequence sets $F$:** The same construction extends immediately to any consequence set $F$ admitting a strictly increasing utility $u : F \to \mathbb{R}$ taking at least three values (e.g., $F = \mathbb{R}$ with $u(x) = x$, or any totally ordered set of size $\ge 3$), by replacing $\sum_{s \in A} x(s)$ with $\sum_{s \in A} u(x(s))$ and allowing $\approx_A^0$ swaps for all pairs $d < c$ in $F$.
4. **Machine verification:** [verify.py](verify.py) (zero imports, zero floats, zero `/`, `//`, `**`, `%`) exhaustively verifies all axioms `(Q0)–(Q6)` (including `(Q'4)`), the structural lemma, `def:plaus` and $F_i \sim G_i$, `def:qualprop` + standardness on $2^S$, the refutation $f \not\le_S g$ and $g \not\le_S f$, and the `(Q7)` failure witness.
