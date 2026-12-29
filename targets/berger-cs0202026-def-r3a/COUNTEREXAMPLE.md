# Complete Classification of `def:R3a` for Preferred History Semantics (Berger–Lehmann–Schlechta, JLC 1999)

## Problem Statement

In `arXiv:cs/0202026v1` (*Journal of Logic and Computation* 9(6):817–833, Dec 1999, `doi:10.1093/logcom/9.6.817`, `main.tex:L1354–1380`), Shai Berger, Daniel Lehmann, and Karl Schlechta consider a finite non-empty universe $X$, sequence length $n \ge 1$, and non-empty operators $[\;] : \mathcal{P}(X)^n \to \mathcal{P}(X)$ ($\mathcal{P}(X) = 2^X \setminus \{\emptyset\}$). An operator is **representable** (`def:rep`, `L1226–1245`) iff there exist a totally ordered set $(\mathcal{Z}, <)$ and a ranking $r : X^n \to \mathcal{Z}$ such that for all $A_1, \ldots, A_n \in \mathcal{P}(X)$,
$$[A_1 \cdots A_n] = \{a_n \in A_n \mid \exists a_1 \in A_1, \ldots, a_{n-1} \in A_{n-1}\; \forall a'_1 \in A_1, \ldots, a'_n \in A_n,\; r(a_1, \ldots, a_n) \le r(a'_1, \ldots, a'_n)\}.$$

In `def:R3a` (`L1354–1369`, generalized verbatim from $n = 3$ to arbitrary $n \ge 1$), define $R = R_{[\;]}$ on $\mathcal{P}(X)^n$ by:
1. $A_i \supseteq A'_i$ for all $1 \le i \le n \implies (A_1, \ldots, A_n) R (A'_1, \ldots, A'_n)$,
2. $[A_1 \cdots A_{n-1} \cdot (A_n \cup A'_n)] \cap A_n \neq \emptyset \implies (A_1, \ldots, A_n) R (A_1, \ldots, A_{n-1}, A_n \cup A'_n)$,
3. For each $1 \le i \le n-1$: $[A_1 \cdots (A_i \cup A'_i) \cdots A_n] \neq [A_1 \cdots A'_i \cdots A_n] \implies (A_1, \ldots, A_n) R (A_1, \ldots, A_i \cup A'_i, \ldots, A_n)$.

Let $R^\star$ be the reflexive-transitive closure of $R$. Suggested Theorem `sug:char` (with `def:R3a` replacing `def:R3`) asserts that $[\;]$ is representable iff for all $A_1, \ldots, A_n, A'_1, \ldots, A'_n \in \mathcal{P}(X)$:
- (C1) $[A_1 \cdots A_n] \subseteq A_n$ (non-empty),
- (C2) For each $1 \le i \le n-1$: $[A_1 \cdots (A_i \cup A'_i) \cdots A_n] \subseteq [A_1 \cdots A_i \cdots A_n] \cup [A_1 \cdots A'_i \cdots A_n]$,
- (C3) For each $1 \le i \le n$: $(A_1, \ldots, A_n) R^\star (A_1, \ldots, A'_i, \ldots, A_n) \implies [A_1 \cdots A_n] \subseteq [A_1 \cdots (A_i \cup A'_i) \cdots A_n]$.

(Necessity holds for every representable operator and every $n, |X|$.)

## Main Result (Complete Classification)

**Theorem.** For all finite $|X| \ge 1$ and all $n \ge 1$, the characterization via `def:R3a` and (C1)–(C3) is **valid if and only if**:
$$|X| = 1, \quad\text{or}\quad n \le 2, \quad\text{or}\quad (n, |X|) = (3, 2).$$
Equivalently, it **fails if and only if** $(n = 3 \text{ and } |X| \ge 3)$ or $(n \ge 4 \text{ and } |X| \ge 2)$.

---

## Part 1: Positive Cases

- **$|X| = 1$:** Trivial (unique tuple in $X^n$; every non-empty operator is constant and representable).
- **$n = 1$:** Define $a \preceq b \iff a \in [\{a, b\}]$ on $X$.
  - *Totality:* $[\{a, b\}]$ is a non-empty subset of $\{a, b\}$, so $a \preceq b$ or $b \preceq a$.
  - *Transitivity:* Suppose $a \preceq b$ and $b \preceq c$. Pick any $x \in [\{a, b, c\}]$.
    - If $x = c$: since $b \preceq c$, rule (2) gives $\{b\} R \{b, c\}$; since $c \in [\{a,b,c\}] \cap \{b,c\}$, rule (2) gives $\{b,c\} R \{a,b,c\}$; hence $\{b\} R^\star \{a,b,c\}$, and (C3) yields $b \in [\{a,b,c\}]$.
    - If $b \in [\{a,b,c\}]$: similarly, since $a \preceq b$, rule (2) gives $\{a\} R \{a, b\}$; since $b \in [\{a,b,c\}] \cap \{a,b\}$, rule (2) gives $\{a,b\} R \{a,b,c\}$; hence $\{a\} R^\star \{a,b,c\}$, and (C3) yields $a \in [\{a,b,c\}]$.
    - Thus in all cases $a \in [\{a,b,c\}]$. Then $\{a\} R \{a,b,c\}$ (rule 2) and $\{a,b,c\} R \{a,c\}$ (rule 1), so $\{a\} R^\star \{a,c\}$, hence by (C3), $a \in [\{a,c\}]$, i.e., $a \preceq c$.
  - *Representation:* For any $A \in \mathcal{P}(X)$, if $a \in [A]$ and $b \in A$, then $\{a\} R A R \{a, b\}$, so $a \in [\{a,b\}]$ ($a \preceq b$). Conversely, if $a \in A$ satisfies $a \preceq b$ for all $b \in A$, pick any $c \in [A]$; then $\{a\} R \{a, c\}$ (since $a \preceq c$) and $\{a, c\} R A$ (rule 2, since $c \in [A] \cap \{a,c\}$), so $\{a\} R^\star A$, giving $a \in [A]$ by (C3). Thus $\preceq$ is a total preorder representing $[\;]$. $\square$
- **$n = 2$ (all finite $|X| \ge 1$):** Every rule of `def:R2` (`L1153–1167`) is contained in `def:R3a`, and (C1)–(C3) contain all four conditions of Theorem `the:char2` (`L1174–1214`, Proposition 2.5 of Lehmann–Magidor–Schlechta 2001). Hence any operator satisfying `def:R3a` and (C1)–(C3) is representable by Theorem `the:char2`.
- **$(n, |X|) = (3, 2)$:** Exhaustively checked over all $3^9 = 19{,}683$ non-empty operators (with $[A \cdot B \cdot \{0\}] = \{0\}$ and $[A \cdot B \cdot \{1\}] = \{1\}$ forced by (C1)) in [verify.py](verify.py): exactly $1{,}133$ satisfy (C1)–(C3) under `def:R3a`, and every single one admits an explicit ranking $r : \{0,1\}^3 \to \mathbb{N}$ verified against `eq:rep` on all $27$ triples. (This independently confirms the authors' computer enumeration at `L1376–1378`.)

---

## Part 2: Counterexample at $(n, |X|) = (3, 3)$

Let $X = \{0, 1, 2\}$. Encode non-empty subsets as bitmasks $1 = \{0\}, 2 = \{1\}, 3 = \{0,1\}, 4 = \{2\}, 5 = \{0,2\}, 6 = \{1,2\}, 7 = \{0,1,2\}$. Define $[\;] : \mathcal{P}(X)^3 \to \mathcal{P}(X)$ by making element $2$ strictly worse than $\{0, 1\}$ in the last slot:
- If $C = \{2\}$: $[A \cdot B \cdot \{2\}] = \{2\}$.
- If $C \cap \{0, 1\} = \{0\}$: $[A \cdot B \cdot C] = \{0\}$.
- If $C \cap \{0, 1\} = \{1\}$: $[A \cdot B \cdot C] = \{1\}$.
- If $\{0, 1\} \subseteq C$ (i.e., $C \in \{3, 7\}$): define $[A \cdot B \cdot C] = f(A, B) \subseteq \{0, 1\}$ by the following table (mask values: $1 = \{0\}$, $2 = \{1\}$, $3 = \{0,1\}$):

| $A \backslash B$ | $\{0\}$ (1) | $\{1\}$ (2) | $\{0,1\}$ (3) | $\{2\}$ (4) | $\{0,2\}$ (5) | $\{1,2\}$ (6) | $\{0,1,2\}$ (7) |
|---|---|---|---|---|---|---|---|
| $\{0\}$ (1) | `{0}` | `{0}` | `{0}` | `{1}` | `{0,1}` | `{1}` | `{0,1}` |
| $\{1\}$ (2) | `{0,1}` | `{0}` | `{0,1}` | `{0}` | `{0}` | `{0}` | `{0}` |
| $\{0,1\}$ (3) | `{0}` | `{0}` | `{0}` | `{0,1}` | `{0,1}` | `{0,1}` | `{0,1}` |
| $\{2\}$ (4) | `{0,1}` | `{0}` | `{0}` | `{0}` | `{0}` | `{0}` | `{0}` |
| $\{0,2\}$ (5) | `{0}` | `{0}` | `{0}` | `{1}` | `{0,1}` | `{0,1}` | `{0,1}` |
| $\{1,2\}$ (6) | `{0,1}` | `{0}` | `{0,1}` | `{0}` | `{0}` | `{0}` | `{0}` |
| $\{0,1,2\}$ (7) | `{0}` | `{0}` | `{0}` | `{0,1}` | `{0,1}` | `{0,1}` | `{0,1}` |

### Compliance with (C1)–(C3) under `def:R3a`

Verified exhaustively over all $7^3 = 343$ triples (and all pairs/unions for rules 1–4 and closure conditions) in [verify.py](verify.py). In addition, $[\;]$ satisfies OR on the third slot and Sen's $\alpha$ on the third slot ($C \subseteq C' \implies [A \cdot B \cdot C'] \cap C \subseteq [A \cdot B \cdot C]$).

### Proof of Non-Representability (8-line contradiction)

Suppose for contradiction that a ranking $r : \{0,1,2\}^3 \to (\mathcal{Z}, <)$ represents $[\;]$. All triples below use $C = \{0, 1\}$.

1. From $[\{0\} \cdot \{0\} \cdot C] = \{0\}$, we have $r(0,0,0) < r(0,0,1)$. Since $[\{0\} \cdot \{0,2\} \cdot C] = \{0,1\}$, some $c=1$ tuple in $\{0\} \times \{0,2\} \times C$ achieves the minimum; it cannot be $(0,0,1)$, so it is $(0,2,1)$, yielding:
   $$r(0,2,1) \le r(0,0,0).$$
2. From $[\{0\} \cdot \{1\} \cdot C] = \{0\}$, we have $r(0,1,0) < r(0,1,1)$. Since $[\{0\} \cdot \{1,2\} \cdot C] = \{1\}$, the strict minimum $c=1$ tuple in $\{0\} \times \{1,2\} \times C$ cannot be $(0,1,1)$, so it is $(0,2,1)$, yielding:
   $$r(0,2,1) < r(0,1,0) \quad\text{and}\quad r(0,2,1) < r(0,2,0).$$
3. From $[\{2\} \cdot \{2\} \cdot C] = \{0\}$, we have $r(2,2,0) < r(2,2,1)$. Since $[\{0,2\} \cdot \{2\} \cdot C] = \{1\}$, the strict minimum $c=1$ tuple in $\{0,2\} \times \{2\} \times C$ cannot be $(2,2,1)$, so it is $(0,2,1)$, yielding:
   $$r(0,2,1) < r(2,2,0).$$
4. Since $[\{0,2\} \cdot \{1,2\} \cdot C] = \{0,1\}$ and $(0,2,1) \in \{0,2\} \times \{1,2\} \times C$, some $c=0$ tuple in $\{(0,1,0), (0,2,0), (2,1,0), (2,2,0)\}$ has rank $\le r(0,2,1)$. By (2) and (3), the first three are strictly $> r(0,2,1)$, so:
   $$r(2,1,0) \le r(0,2,1).$$
5. From $[\{1\} \cdot \{0\} \cdot C] = \{0,1\}$, we have $r(1,0,0) = r(1,0,1)$. Since $[\{0,1\} \cdot \{0\} \cdot C] = \{0\}$, the strict minimum $c=0$ tuple in $\{0,1\} \times \{0\} \times C$ cannot be $(1,0,0)$, so it is $(0,0,0)$, yielding:
   $$r(0,0,0) < r(1,0,1).$$
6. From $[\{2\} \cdot \{0\} \cdot C] = \{0,1\}$, we have $r(2,0,0) = r(2,0,1)$. Since $[\{0,2\} \cdot \{0\} \cdot C] = \{0\}$, the strict minimum $c=0$ tuple in $\{0,2\} \times \{0\} \times C$ cannot be $(2,0,0)$, so it is $(0,0,0)$, yielding:
   $$r(0,0,0) < r(2,0,1).$$
7. Set $m := \min\{r(1,1,0), r(2,1,0)\}$. From $[\{1,2\} \cdot \{1\} \cdot C] = \{0\}$, we have $m < r(1,1,1)$ and $m < r(2,1,1)$. Since $[\{1,2\} \cdot \{0,1\} \cdot C] = \{0,1\}$, some $c=1$ tuple in $\{(1,0,1), (2,0,1), (1,1,1), (2,1,1)\}$ has rank $\le m$; it cannot be $(1,1,1)$ or $(2,1,1)$, so:
   $$\min\{r(1,0,1), r(2,0,1)\} \le m \le r(2,1,0).$$
8. Chaining (5)+(6), (7), (4), and (1) gives:
   $$r(0,0,0) < \min\{r(1,0,1), r(2,0,1)\} \le r(2,1,0) \le r(0,2,1) \le r(0,0,0),$$
   contradiction! $\square$

---

## Part 3: Counterexample at $(n, |X|) = (4, 2)$

Let $X = \{0, 1\}$, $n = 4$. For $D = \{0\}$ set $[A \cdot B \cdot C \cdot \{0\}] = \{0\}$; for $D = \{1\}$ set $[A \cdot B \cdot C \cdot \{1\}] = \{1\}$; for $D = \{0, 1\}$ define $[A \cdot B \cdot C \cdot D] = f(A, B, C)$ to equal $\{0, 1\}$ on all $19$ triples not listed below, and on the remaining $8$ triples:

| $(A, B, C)$ | $f(A, B, C)$ |
|---|---|
| $(\{0\}, \{1\}, \{1\})$ | $\{0\}$ |
| $(\{0\}, \{1\}, \{0,1\})$ | $\{0\}$ |
| $(\{1\}, \{0\}, \{0\})$ | $\{0\}$ |
| $(\{1\}, \{0\}, \{1\})$ | $\{1\}$ |
| $(\{1\}, \{0,1\}, \{0\})$ | $\{0\}$ |
| $(\{1\}, \{0,1\}, \{1\})$ | $\{1\}$ |
| $(\{0,1\}, \{0\}, \{0\})$ | $\{0\}$ |
| $(\{0,1\}, \{1\}, \{1\})$ | $\{0\}$ |

### Compliance with (C1)–(C3) under `def:R3a`

Verified exhaustively over all $3^4 = 81$ quadruples in [verify.py](verify.py).

### Proof of Non-Representability (6-line contradiction)

Suppose a ranking $r : \{0,1\}^4 \to (\mathcal{Z}, <)$ represents $[\;]$. All quadruples below use $D = \{0,1\}$.

1. From $f(\{0\}, \{0\}, \{0\}) = \{0,1\}$, $r(0,0,0,0) = r(0,0,0,1)$. Since $f(\{0,1\}, \{0\}, \{0\}) = \{0\}$, the strict minimum is $(1,0,0,0)$, so $r(1,0,0,0) < r(0,0,0,1)$ and $r(1,0,0,0) < r(1,0,0,1)$.
2. From $f(\{1\}, \{1\}, \{0\}) = \{0,1\}$, $r(1,1,0,0) = r(1,1,0,1)$. Since $f(\{1\}, \{0,1\}, \{0\}) = \{0\}$, the strict minimum is $(1,0,0,0)$, so $r(1,0,0,0) < r(1,1,0,1)$.
3. From $f(\{0,1\}, \{0,1\}, \{0\}) = \{0,1\}$ and $(1,0,0,0) \in \{0,1\}^2 \times \{0\} \times D$, some $d=1$ tuple in $\{(0,0,0,1), (1,0,0,1), (1,1,0,1), (0,1,0,1)\}$ has rank $\le r(1,0,0,0)$. By (1) and (2), the first three are strictly $> r(1,0,0,0)$, so $r(0,1,0,1) \le r(1,0,0,0)$.
4. From $f(\{0\}, \{1\}, \{0\}) = \{0,1\}$, $r(0,1,0,0) = r(0,1,0,1)$. Since $f(\{0\}, \{1\}, \{0,1\}) = \{0\}$, the strict minimum is $(0,1,1,0)$, so $r(0,1,1,0) < r(0,1,0,1)$ and $r(0,1,1,0) < r(0,1,1,1)$.
5. From $f(\{1\}, \{1\}, \{1\}) = \{0,1\}$, $r(1,1,1,0) = r(1,1,1,1)$. Since $f(\{0,1\}, \{1\}, \{1\}) = \{0\}$, the strict minimum is $(0,1,1,0)$, so $r(0,1,1,0) < r(1,1,1,1)$.
6. Combining (4), (3), (2), and (5): $r(0,1,1,0)$ is strictly less than all four $d=1$ tuples $(0,1,0,1)$, $(0,1,1,1)$, $(1,1,0,1)$, and $(1,1,1,1)$ in $\{0,1\} \times \{1\} \times \{0,1\} \times D$, forcing $1 \notin f(\{0,1\}, \{1\}, \{0,1\})$, contradicting $f(\{0,1\}, \{1\}, \{0,1\}) = \{0,1\}$. $\square$

---

## Part 4: Extension Lemmas to All $(n = 3, |X| \ge 3)$ and All $(n \ge 4, |X| \ge 2)$

**Lemma A (Extending $|X|$).** If $[\;]_0 : \mathcal{P}(X_0)^n \to \mathcal{P}(X_0)$ satisfies (C1)–(C3) under `def:R3a` and is not representable, then for any finite $X \supsetneq X_0$, the operator $[\;] : \mathcal{P}(X)^n \to \mathcal{P}(X)$ defined by
$$[A_1 \cdots A_n] := \begin{cases} [A_1 \cap X_0 \cdots A_n \cap X_0]_0 & \text{if } A_i \cap X_0 \neq \emptyset \text{ for all } i \in \{1, \ldots, n\}, \\ A_n & \text{otherwise,} \end{cases}$$
also satisfies (C1)–(C3) under `def:R3a` and is not representable.

*Proof.*
- **(C1) and (C2):** Immediate by checking whether intersections with $X_0$ are empty (whenever any slot misses $X_0$, $[A_1 \cdots A_n] = A_n$ trivially contains any other output).
- **No $R$-edge from $S_{\mathrm{bad}}$ to $S_{\mathrm{good}}$:** Partition $\mathcal{P}(X)^n = S_{\mathrm{good}} \sqcup S_{\mathrm{bad}}$, where $u \in S_{\mathrm{good}}$ iff $u_i \cap X_0 \neq \emptyset$ for all $i$. Suppose $u \in S_{\mathrm{bad}}$, with $u_j \cap X_0 = \emptyset$.
  - Rule (1) shrinks sets, keeping $v_j \cap X_0 = \emptyset$, so $v \in S_{\mathrm{bad}}$.
  - Rule (2) replaces $u_n$ by $u_n \cup A'_n$: if $v \in S_{\mathrm{good}}$, then necessarily $j = n$ and $v_n \cap X_0 = A'_n \cap X_0 \neq \emptyset$, so $[v] = [v_1 \cap X_0 \cdots v_n \cap X_0]_0 \subseteq X_0$, disjoint from $u_n$; hence $[v] \cap u_n = \emptyset$ and rule (2) does not fire.
  - Rule (3) replaces $u_i$ by $u_i \cup A'_i$ ($i < n$): if $v \in S_{\mathrm{good}}$, then necessarily $j = i$ and $(u_i \cup A'_i) \cap X_0 = A'_i \cap X_0$, so $[v] = [u_1 \cdots A'_i \cdots u_n]$ identically, and rule (3) does not fire.
- **Closure (C3):** Suppose $u R^\star v$ with $u_k = v_k$ for all $k \neq i$, and set $w$ to replace $u_i$ by $u_i \cup v_i$.
  - If $u \in S_{\mathrm{bad}}$: since no edge leaves $S_{\mathrm{bad}}$, $v \in S_{\mathrm{bad}}$ too. If some $j \neq i$ has $u_j \cap X_0 = \emptyset$, then $w \in S_{\mathrm{bad}}$; otherwise $u_i \cap X_0 = \emptyset$ and $v_i \cap X_0 = \emptyset$ (since $u, v \in S_{\mathrm{bad}}$), so $(u_i \cup v_i) \cap X_0 = \emptyset$ and again $w \in S_{\mathrm{bad}}$. In both cases $[u] = u_n \subseteq w_n = [w]$.
  - If $u \in S_{\mathrm{good}}$ and $v \in S_{\mathrm{bad}}$: then $v_i \cap X_0 = \emptyset$, so $(u_i \cup v_i) \cap X_0 = u_i \cap X_0$, giving $[w] = [u]$.
  - If $u, v \in S_{\mathrm{good}}$: since no edge goes from $S_{\mathrm{bad}}$ to $S_{\mathrm{good}}$, the entire $R$-path from $u$ to $v$ stays inside $S_{\mathrm{good}}$. Projecting via $\pi(x) = (x_1 \cap X_0, \ldots, x_n \cap X_0)$ sends every $R$-step in $S_{\mathrm{good}}$ to either equality or an $R_0$-step (for rule 2, $[x_1 \cdots x_n \cup A'_n] \subseteq X_0$, so intersection with $x_n$ equals intersection with $x_n \cap X_0$; for rule 3, if $A'_i \cap X_0 = \emptyset$ then $\pi(x') = \pi(x)$, otherwise it reduces to rule 3 for $[\;]_0$). Thus $\pi(u) R_0^\star \pi(v)$, so $[u] = [\pi(u)]_0 \subseteq [\pi(w)]_0 = [w]$.
- **Non-representability:** Any ranking $r : X^n \to \mathcal{Z}$ representing $[\;]$ restricts to $r|_{X_0^n}$ representing $[\;]_0$, contradiction. $\square$

**Lemma B (Extending $n$).** If $[\;]_0 : \mathcal{P}(X)^{n_0} \to \mathcal{P}(X)$ satisfies (C1)–(C3) under `def:R3a` and is not representable, then $[\;] : \mathcal{P}(X)^{n_0 + 1} \to \mathcal{P}(X)$ defined by $[A_0 \cdot A_1 \cdots A_{n_0}] := [A_1 \cdots A_{n_0}]_0$ also satisfies (C1)–(C3) under `def:R3a` and is not representable.

*Proof.* (C1) and (C2) are immediate (for $i = 0$, $[A_0 \cup A'_0 \cdot A_1 \cdots] = [A_1 \cdots]_0 = [A_0 \cdots] \cup [A'_0 \cdots]$). Rule (3) never fires on slot $0$ because $[A_0 \cup A'_0 \cdot A_1 \cdots] = [A'_0 \cdot A_1 \cdots]$ identically. Every other rule projects to equality or an $R_0$-step under $\mathrm{proj}(A_0, A_1, \ldots, A_{n_0}) = (A_1, \ldots, A_{n_0})$, giving (C3) (for $i = 0$, $[w] = [u]$). Finally, if $r : X^{n_0+1} \to \mathcal{Z}$ represented $[\;]$, fixing any $x_0 \in X$ and setting $r_0(a_1, \ldots, a_{n_0}) := r(x_0, a_1, \ldots, a_{n_0})$ would represent $[\;]_0$ (via $[\{x_0\} \cdot A_1 \cdots A_{n_0}] = [A_1 \cdots A_{n_0}]_0$), contradiction. $\square$

Applying Lemmas A and B to Part 2 covers all $(n \ge 3, |X| \ge 3)$, and applying them to Part 3 covers all $(n \ge 4, |X| \ge 2)$. Together with Part 1, this completely settles every finite pair $(n, |X|) \in \mathbb{N}_{\ge 1} \times \mathbb{N}_{\ge 1}$. $\square$

## Machine Verification

[verify.py](verify.py) (zero imports, zero floats, zero `/`, `//`, `**`, `%`) checks:
- `n = 1, |X| = 3`: all `13` valid operators representable (explicit rankings verified against `eq:rep`).
- `n = 3, |X| = 2`: all `19,683` operators enumerated; all `1,133` valid operators representable (explicit rankings verified against `eq:rep` on all `27` triples).
- `n = 3, |X| = 3`: explicit counterexample satisfies (C1)–(C3) under exact `def:R3a` on all `343` triples (plus OR and Sen's $\alpha$ on slot 3), all `13` proof entries verified, non-representable.
- `n = 4, |X| = 2`: explicit counterexample satisfies (C1)–(C3) under exact `def:R3a` on all `81` quadruples, all `10` proof entries verified, non-representable.
- `n = 5, |X| = 2`: prefix-extension spot check on all `243` quintuples passes exact `def:R3a` and is non-representable.
