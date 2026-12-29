# Counterexample to Lehmann's Intersection-of-Total-g.q.p.s Conjecture (UAI 1996)

## Statement of Result

**Theorem (Disproof).** On the $4$-element set $S = \{a, b, c, d\}$, there exists a **standard**, antisymmetric (partial-order) generalized qualitative probability $\le$ on $2^S$ (satisfying all four axioms of Definition `def:qualprop` in `arXiv:cs/0202030v1`, `CoRR.tex:L741–761`, all properties of Lemmas `le:all1` and `le:all2`, inducing a valid `(Q1)–(Q6)` preference structure via Theorem `the:comp`, having $\emptyset$ as its sole null event, and admitting multiple strictly positive additive probability extensions) such that:
1. $\{b\} \not\le \{d\}$, yet
2. for **every** total g.q.p. $\le_T$ on $2^S$ extending $\le$ (i.e., $X \le Y \implies X \le_T Y$), we have $\{b\} \le_T \{d\}$.

In particular, $\le$ is **strictly** contained in the intersection of all total g.q.p.s extending it (whether restricted to non-trivial total g.q.p.s, standard total g.q.p.s, or all total g.q.p.s including the trivial one with $S \le_T \emptyset$). This disproves the Conjecture of `CoRR.tex:L895–896` (UAI 1996, pp. 381–388).

*(Note: in `CoRR.tex:L895–896`, "generalized qualitative plausibility structure" refers to a generalized qualitative probability, as confirmed by the sentence itself: *"the intersection of all the total g.q.p. that extend it."*; note also that our counterexample is in fact a **standard** g.q.p., so restricting to standard g.q.p.s does not rescue the conjecture.)*

---

## Explicit Construction of $\le$ on $S = \{a, b, c, d\}$

We define $\le$ as the closure of the four generating comparisons
$$
\{a\} \le \{b\}, \qquad \{c\} \le \{b\}, \qquad \{a, b\} \le \{c, d\}, \qquad \{b, c\} \le \{a, d\}
$$
under reflexivity, subset inclusion (`p-inc` + `p-big`), transitivity, `p-big`, and `p-small`. (Note the complete symmetry under exchanging $a \leftrightarrow c$.)

Explicitly, encoding subsets of $S$ by bitmasks $a = 1, b = 2, c = 4, d = 8$, the relation $\le$ consists of the $119$ ordered pairs $(X, Y)$ given by the following table (each row lists all non-superset $Y$ with $X \le Y$; all supersets $Y \supseteq X$ are also included):

| $X$ | Bitmask | Row mask (`cl[X]`) | Non-superset $Y$ with $X \le Y$ |
|---|---:|---:|---|
| $\emptyset$ | `0` | `65535` | *(none)* |
| $\{a\}$ | `1` | `65518` | $\{b\}, \{b,c\}, \{d\}, \{b,d\}, \{c,d\}, \{b,c,d\}$ |
| $\{b\}$ | `2` | `65228` | $\{a,d\}, \{c,d\}, \{a,c,d\}$ |
| $\{a,b\}$ | `3` | `64648` | $\{b,d\}, \{c,d\}, \{a,c,d\}, \{b,c,d\}$ |
| $\{c\}$ | `4` | `65532` | $\{b\}, \{a,b\}, \{d\}, \{a,d\}, \{b,d\}, \{a,b,d\}$ |
| $\{a,c\}$ | `5` | `65256` | $\{a,b\}, \{b,c\}, \{a,d\}, \{b,d\}, \{a,b,d\}, \{c,d\}, \{b,c,d\}$ |
| $\{b,c\}$ | `6` | `61120` | $\{a,d\}, \{b,d\}, \{a,b,d\}, \{a,c,d\}$ |
| $\{a,b,c\}$ | `7` | `51328` | $\{a,b,d\}, \{b,c,d\}$ |
| $\{d\}$ | `8` | `65280` | *(none)* |
| $\{a,d\}$ | `9` | `60928` | $\{b,d\}, \{b,c,d\}$ |
| $\{b,d\}$ | `10` | `52224` | *(none)* |
| $\{a,b,d\}$ | `11` | `34816` | *(none)* |
| $\{c,d\}$ | `12` | `64512` | $\{b,d\}, \{a,b,d\}$ |
| $\{a,c,d\}$ | `13` | `59392` | $\{a,b,d\}, \{b,c,d\}$ |
| $\{b,c,d\}$ | `14` | `49152` | *(none)* |
| $\{a,b,c,d\}$ | `15` | `32768` | *(none)* |

Notice immediately from row `2` ($\{b\}$), bit `8` ($\{d\}$):
- `65228` in binary is `1111111011001100`, whose bit `8` (`256`) is `0`. Thus **$\{b\} \not\le \{d\}$**.
- The relation contains all four generators, plus $\{a\} \le \{d\}$ (bit `8` of `65518` is `1`), $\{c\} \le \{d\}$ (bit `8` of `65532` is `1`), and $\{b, c\} \le \{a, d\}$ (bit `9` of `61120` is `1`).
- *(How $\{a\} \le \{d\}$ and $\{c\} \le \{d\}$ arise in the closure: $\{c\} \le \{b\}$ implies $\{c, d\} \le \{b, d\}$ by `p-big`; combining with $\{a, b\} \le \{c, d\}$ gives $\{a, b\} \le \{b, d\}$; since $\{b, d\} \not\le \{b\}$, `p-small` with $D = \{b\}$ yields $\{a\} \le \{d\}$. Symmetrically, $\{c\} \le \{d\}$.)*

*(Exact properties verified exhaustively in `verify.py`:)*
1. $\le$ is reflexive, transitive, and antisymmetric (in fact a partial order, not just a preorder).
2. $\le$ satisfies all four axioms of `def:qualprop`: `p-big`, `p-small`, `p-sum`, and `p-inc`.
3. $\le$ is a **standard** g.q.p. ($A \cap B = \emptyset, A \neq \emptyset \implies B < A \cup B$); in particular, its sole null event is $\emptyset$ (i.e., $A \le \emptyset \iff A = \emptyset$), and $\emptyset < S$.
4. $\le$ satisfies all items of Lemma `le:all1` (items 2–6; item 1 is the typo $\emptyset \le A$ for $A \le \emptyset$ of `co:nontriv`) and all 13 items of Lemma `le:all2`.
5. The 2-consequence preference structure $w_A \le_D w_B \iff (D \cap A) \ll D \text{ or } A \cap D \le B \cap D$ of Theorem `the:comp` (`L854–857`) satisfies `(Q1)–(Q6)` and generates $\le$.
6. $\le$ is non-vacuously extended by multiple strictly positive additive probability measures (e.g., weights $(1, 1, 1, 1)$ giving $P(\{b\}) = P(\{d\}) = 1/4$, and weights $(1, 2, 2, 3)$ giving $P(\{b\}) = 2/8 < 3/8 = P(\{d\})$).

---

## Proof that $\{b\} \le_T \{d\}$ in Every Total g.q.p. $\le_T$ Extending $\le$

Let $\le_T$ be **any** total g.q.p. on $2^S$ (satisfying reflexivity, transitivity, `p-big`, `p-small`, `p-sum`, `p-inc`, and totality) such that $X \le Y \implies X \le_T Y$ for all $X, Y \subseteq S$.

Since $\le_T$ is total, either $\{a\} \le_T \{c\}$ or $\{c\} \le_T \{a\}$. Because $\le$ is symmetric under swapping $a \leftrightarrow c$ (which fixes both $\{b\}$ and $\{d\}$), assume without loss of generality that $\{a\} \le_T \{c\}$.

1. Applying `p-big` with $D = \{d\}$ (since $\{a\} \cap \{d\} = \{c\} \cap \{d\} = \emptyset$) gives
   $$\{a, d\} \le_T \{c, d\}.$$
2. Since $\{b, c\} \le \{a, d\}$ holds in $\le$ (hence $\{b, c\} \le_T \{a, d\}$), transitivity gives
   $$\{b, c\} \le_T \{c, d\}.$$
3. Applying `p-small` to $A = \{b\}$, $B = \{d\}$, $D = \{c\}$ (all pairwise disjoint) yields two cases:
   - **Case 1:** $\{c, d\} \not\le_T \{c\}$. Then `p-small` immediately concludes **$\{b\} \le_T \{d\}$**.
   - **Case 2:** $\{c, d\} \le_T \{c\}$. Since $\{c\} \le \{d\}$ holds in $\le$ (hence $\{c\} \le_T \{d\}$) and $\{c\} \cap \{d\} = \emptyset$, applying `p-sum` to $A = \{c\}, B = \{d\}$ yields $\{d\} \le_T \emptyset$. Applying `p-big` with $D = \{a\}$ yields $\{a, d\} \le_T \{a\}$. Since $\{a\} \le \{d\}$ holds in $\le$ (hence $\{a\} \le_T \{d\} \le_T \emptyset$), transitivity gives $\{a, d\} \le_T \emptyset$. Since $\{b, c\} \le \{a, d\}$ (hence $\{b, c\} \le_T \{a, d\} \le_T \emptyset$) and $\emptyset \le_T \{b\}$ (`p-inc`), $\{b\} \subseteq \{b, c\}$ (hence $\{b\} \le_T \{b, c\}$ by `p-inc` + `p-big`) gives
     $$\{b\} \le_T \{b, c\} \le_T \{a, d\} \le_T \emptyset \le_T \{d\},$$
     so again **$\{b\} \le_T \{d\}$**.

*(Remark: Case 2 only occurs for the trivial total g.q.p. where $S \le_T \emptyset$, because $\{b, c\} \le_T \emptyset$ together with $\{a\}, \{d\} \le_T \emptyset$ forces $S \le_T \emptyset$! So even for every **non-trivial** total g.q.p. extending $\le$, Case 1 applies directly.)*

Therefore $\{b\} \le_T \{d\}$ holds in every total g.q.p. $\le_T$ extending $\le$, whereas $\{b\} \not\le \{d\}$. Hence
$$
\le \;\subsetneq\; \bigcap \bigl\{\le_T \::\: \le_T \text{ is a total g.q.p. extending } \le\bigr\}. \qquad \square
$$

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/lehmann-cs0202030-gqp-total-inter/verify.py
```
`verify.py` (zero imports, pure integer arithmetic, zero floats, zero `/`, `//`, `**`, `%`) independently checks:
1. Exact 16-row table `CL` equals the closure of the 4 generators, has 119 pairs, is symmetric under $a \leftrightarrow c$, and satisfies $\{b\} \not\le \{d\}$;
2. `CL` is reflexive, transitive, antisymmetric, satisfies all 4 axioms of `def:qualprop` (`p-big`, `p-small`, `p-sum`, `p-inc`), is a **standard** g.q.p. with unique null event $\emptyset$, satisfies `le:all1` (items 2–6) and `le:all2` (all 13 items), and its Theorem `the:comp` preference structure satisfies `(Q1)–(Q6)`;
3. Strictly positive additive probability weights `(1, 1, 1, 1)` and `(1, 2, 2, 3)` induce distinct non-trivial standard total g.q.p.s extending `CL` (both satisfying `{b} <= {d}`, plus one with `{b} < {d}` and one with `{b} ~ {d}`);
4. Explicitly checks all 4 steps of the proof of $\{b\} \le_T \{d\}$ (verifying generator memberships $\{a\} \le \{d\}$, $\{c\} \le \{d\}$, $\{b, c\} \le \{a, d\}$ in `CL` and checking disjointness conditions).
