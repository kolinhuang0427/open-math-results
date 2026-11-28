# Affirmative Resolution of Degree-Five Local Uniqueness for Minimal TEQ-Retentive Sets

## Target & Source Attribution

- **Primary source:** Ethan Dickey and Athina Terzoglou, *The Tournament Equilibrium Set Is PSPACE-Complete, Even under Hereditary Uniqueness*, `arXiv:2611.17312v1` (`cs.GT`, `cs.CC`, submitted 12 Nov 2026).
- **Exact locations in `arXiv:2611.17312v1`:**
  - **Section 8 (`Discussion and open problems`)**, `sections/conclusion.tex` L14:
    > *"*Degree five.* Does a vertex with five dominators still force a unique minimal retentive set? The proof for four uses the fact that two competing sets nearly exhaust the available dominators. A fifth dominator leaves configurations not covered by that argument."*
  - **Section 5.1 (`Local uniqueness`)**, `sections/uniqueness.tex` L98:
    > *"We do not know whether a vertex with five dominators still forces uniqueness. Theorem 5.1 applies to tournaments of unbounded order and is incomparable with the known guarantee for all tournaments of order at most $14$ [Yang2016]."*
  - **Compiled references used from `arXiv:2611.17312v1`:** `Definition 2.1` (`def:teq`), `Theorem 5.1` (`thm:local`), `Lemma 5.2` (`uniq:basic`), `Lemma 5.3` (`uniq:persistence`), `Lemma 5.4` (`uniq:intersection-dominates`), `Lemma 5.5` (`uniq:two-three`), `Lemma 5.6` (`uniq:disjoint`), `Definition 5.7` (`def:structural`), `Corollary 5.8` (`cor:d4-unique`), and `Proposition 6.5` (`prop:selector`, `Table 1`).
- **Companion verification script:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/dickey-2611.17312-degree-five/verify.py) (100% exact integer arithmetic, zero floats, AST-audited).

---

## Main Results

We completely resolve the **Degree five** open problem in the **affirmative** (Theorem 1), extend the Condorcet-winner certification rule of `Proposition 6.5` to degree five (Theorem 2), and prove a sharp structural obstruction showing that the pure local $(T[D(v)], C)$ selector paradigm of `Section 6.2` does not extend unchanged to degree five (Theorem 3):

1. **Theorem 1 (Degree-Five Local Uniqueness — Complete Affirmative Resolution):**
   *Every finite tournament $T$ containing a vertex $v$ with at most five dominators ($|D_T(v)| \le 5$) has a unique inclusion-minimal $\operatorname{TEQ}$-retentive set.*
   - **Corollary 1.1 (Hereditary Uniqueness on $\mathcal{D}_5$):** Every nonempty induced subtournament of a tournament in $\mathcal{D}_5$ (`Definition 5.7`) has a unique minimal $\operatorname{TEQ}$-retentive set (extending `Corollary 5.8` from $\mathcal{D}_4$ to $\mathcal{D}_5$).
   - **Corollary 1.2 (Computer-Free Uniqueness for Order $N \le 12$):** Every tournament on $N \le 12$ vertices has a vertex with at most $\lfloor (N-1)/2 \rfloor \le 5$ dominators and therefore has a unique minimal $\operatorname{TEQ}$-retentive set — giving an immediate, purely analytic proof of the $N \le 12$ uniqueness result originally established computationally by Brandt, Fischer, Harrenstein, and Mair (2008/2010).
   - **Strength of Key Lemma (Lemma 2):** Our core exclusion lemma proves that if two distinct minimal retentive sets $R_1, R_2$ coexist and $v \in R_1$ satisfies $|R_1 \cap D_T(v)| = 1$, then $|R_2 \cap D_T(v)| \ge 6$ — with **no upper bound whatsoever on $|D_T(v)|$** (eliminating $|R_2 \cap D_T(v)| \le 5$ even in tournaments of arbitrary minimum indegree!).

2. **Theorem 2 (Four-Dominator Condorcet-Exclusion for Arbitrary Retentive Sets):**
   *For every finite tournament $T$, every $\operatorname{TEQ}$-retentive set $R$ of $T$, and every vertex $v \in V(T) \setminus R$ with $|R \cap D_T(v)| \le 4$, no vertex $c \in D_T(v) \setminus R$ beats every vertex of $R \cap D_T(v)$.*
   - **Corollary 2.1 (Degree-Five Condorcet Certification):** Whenever $|D_T(v)| \le 5$ and $T[D_T(v)]$ has a Condorcet winner $c$, we have $c \in \operatorname{TEQ}(T)$ (extending the Condorcet-winner rule of `Proposition 6.5` / `Table 1` from $|D_T(v)| \le 4$ to $|D_T(v)| \le 5$).
   - **Sharpness of `Lemma 5.5` at Four Dominators (Proposition 2.2):** Without the dominating outsider $c$, `Lemma 5.5` (`uniq:two-three`) genuinely fails at $|R \cap D_T(v)| = 4$: an explicit 6-vertex tournament $T_6$ has unique minimal retentive set $R = \operatorname{TEQ}(T_6)$ of size $5$, $v \notin R$, $|R \cap D_{T_6}(v)| = 4$, and **zero** global captain edges inside $R \cap D_{T_6}(v)$.

3. **Theorem 3 (Sharp Local-Selector Obstruction at Degree Five):**
   *Unlike `Proposition 6.5` ($|D_T(v)| \le 4$), no selector inspecting only the pair $(T[D_T(v)], C)$ (the induced subtournament on $D_T(v)$ and the set $C$ of global captain edges of $T$ inside $D_T(v)$) can certify a member of $\operatorname{TEQ}(T)$ for all $|D_T(v)| = 5$: we exhibit four explicit tournaments $T^{(v)}$ (order $7$) and $T^{(1)}, T^{(2)}, T^{(3)}$ (order $9$), all having $D_T(0) = \{1,2,3,4,5\}$, the exact same labeled subtournament $T[\{1,2,3,4,5\}]$ (indegrees $(1,1,1,3,4)$), and $C = \emptyset$, whose intersections $\operatorname{TEQ}(T) \cap \{0,1,2,3,4,5\}$ have **empty common intersection**.*

---

## Section 1: Preliminaries and Unconditional Structural Lemmas

A *tournament* $T = (V, \succ)$ is a finite vertex set $V$ equipped with an irreflexive, asymmetric, complete binary relation $\succ$ (writing $x \succ y$ if $x$ beats $y$, and $X \succ Y$ if $x \succ y$ for all $x \in X, y \in Y$). For $X \subseteq V$ and $y \in V$, let $D_X(y) := \{x \in X : x \succ y\}$ and $D_T(y) := D_V(y)$ (abbreviated $D(y)$ when $T$ is clear). A *Condorcet winner* of $T$ is a vertex $w$ with $D_T(w) = \emptyset$. An edge $a \succ b$ is a *captain edge* of $T$ (we say *$a$ captains $b$ in $T$*) if $D_T(a) \cap D_T(b) = \emptyset$, i.e., no vertex of $T$ beats both $a$ and $b$.

Following `Definition 2.1` (`def:teq`), set $\operatorname{TEQ}(\emptyset) := \emptyset$; for nonempty $X \subseteq V$, a nonempty subset $S \subseteq X$ is *$\operatorname{TEQ}$-retentive* (or *retentive*) in $T[X]$ if $\operatorname{TEQ}(T[D_X(y)]) \subseteq S$ for every $y \in S$, and $\operatorname{TEQ}(T[X])$ is the union of all inclusion-minimal retentive sets of $T[X]$. For $k \ge 0$, $\mathcal{D}_k$ (`Definition 5.7`) is the class of tournaments in which every nonempty induced subtournament has a vertex with at most $k$ dominators.

We rely strictly on the following five unconditional lemmas from Section 5.1 and Appendix B of `arXiv:2611.17312v1` — **none of which assumes uniqueness in smaller tournaments** (explicitly noted at `appendices/uniqueness_details.tex` L3):

- **Fact A (`Lemma 5.2` / `uniq:basic`):** For every finite tournament $T$:
  1. Every retentive set $R$ of $T$ dominates $V(T) \setminus R$ (every $z \notin R$ is beaten by some $r \in R$).
  2. Distinct minimal retentive sets are disjoint, and every minimal retentive set induces a strongly connected tournament.
  3. A singleton minimal retentive set consists of a Condorcet winner and is the unique minimal retentive set. No minimal retentive set has size $2$. Consequently, if $X \neq \emptyset$ and $\operatorname{TEQ}(T[X])$ is contained in a set of size at most $2$, then $\operatorname{TEQ}(T[X]) = \{w\}$ where $w$ is the Condorcet winner of $T[X]$.
  4. If $R$ is a minimal retentive set of $T$ with $|R| \ge 2$ and $z \in V(T) \setminus R$, then $|R \cap D_T(z)| \ge 2$.
- **Fact B (`Lemma 5.3` / `uniq:persistence` — Captain persistence):** If $R$ is a retentive set of $T$ and $a, b \in R$ with $a$ captaining $b$ in $T[R]$, then $a$ captains $b$ in $T$.
- **Fact C (`Lemma 5.4` / `uniq:intersection-dominates`):** If $R$ is a retentive set of $T$ and $z \in V(T) \setminus R$, then every vertex of $R \setminus D_T(z)$ is beaten by some vertex of $R \cap D_T(z)$.
- **Fact D (`Lemma 5.5` / `uniq:two-three`):** If $R$ is a retentive set of $T$, $z \in V(T) \setminus R$, and $|R \cap D_T(z)| \in \{2, 3\}$, then $R \cap D_T(z)$ contains a captain edge of $T$.
- **Fact E (`Lemma 5.6` / `uniq:disjoint`):** If $R$ is a retentive set of $T$, $z \in V(T) \setminus R$, and $|R \cap D_T(z)| = 2$, then $D_T(z) \setminus R$ contains no captain edge of $T$.

Note also that for any nonempty tournament $H$, $\operatorname{TEQ}(H)$ is itself a nonempty retentive set of $H$ (since $H$ has at least one minimal retentive set and any union of retentive sets is retentive).

---

## Section 2: Core Lemmas and Proof of Theorem 1 (Degree-Five Local Uniqueness)

### Lemma 1 (Local Captain Edge in Tournaments of Order at Most Five)
*Every tournament $H$ on $m \in \{2, 3, 4, 5\}$ vertices contains a captain edge $b_1 \succ b_2$ (i.e., $D_H(b_1) \cap D_H(b_2) = \emptyset$).*

**Proof.**
Choose $b_1 \in V(H)$ minimizing $|D_H(b_1)|$. Since $\sum_{b \in V(H)} |D_H(b)| = \binom{m}{2} = m(m-1)/2$, we have $|D_H(b_1)| \le \lfloor (m - 1)/2 \rfloor \le 2$.
- **Case $|D_H(b_1)| = 0$:** Pick any $b_2 \in V(H) \setminus \{b_1\}$. Then $b_1 \succ b_2$ and $D_H(b_1) \cap D_H(b_2) = \emptyset$.
- **Case $|D_H(b_1)| = 1$:** Write $D_H(b_1) = \{b_0\}$. By minimality of $b_1$, $|D_H(b_0)| \ge 1$, so pick $b_2 \in D_H(b_0)$. Because $b_0 \succ b_1$ and $b_2 \succ b_0$, we have $b_2 \notin \{b_0, b_1\}$. Since $b_0$ is the unique dominator of $b_1$ in $H$, $b_1 \succ b_2$, and since $b_2 \succ b_0$, $D_H(b_1) \cap D_H(b_2) = \{b_0\} \cap D_H(b_2) = \emptyset$.
- **Case $|D_H(b_1)| = 2$:** Since $\lfloor (m - 1)/2 \rfloor = 2$, necessarily $m = 5$. Because $\sum_{b \in V(H)} |D_H(b)| = 10$ and every indegree is at least $2$, **every** vertex of $H$ has indegree $2$ and outdegree $2$. Write $D_H(b_1) = \{u_1, u_2\}$ with $u_1 \succ u_2$, and write the remaining two vertices as $V(H) \setminus \{b_1, u_1, u_2\} = \{b_2, b_3\}$. Since $u_1$ already beats $b_1$ and $u_2$ and has outdegree $2$, we have $\{b_2, b_3\} \succ u_1$. Since $u_2$ beats $b_1$ and has outdegree $2$, $u_2$ beats exactly one of $\{b_2, b_3\}$ and loses to the other; without loss of generality $b_2 \succ u_2$. Then $b_1 \succ b_2$ (as $b_2 \notin D_H(b_1)$) and $b_2 \succ \{u_1, u_2\} = D_H(b_1)$, hence $D_H(b_1) \cap D_H(b_2) = \emptyset$. $\square$

---

### Lemma 2 (Singleton-in-Dominator Exclusion up to Five Competing Dominators)
*Let $R_1$ and $R_2$ be distinct inclusion-minimal $\operatorname{TEQ}$-retentive sets of a finite tournament $T$. If $v \in R_1$ satisfies $|R_1 \cap D_T(v)| = 1$, then $|R_2 \cap D_T(v)| \ge 6$. (No upper bound on $|D_T(v)|$ is assumed.)*

**Proof.**
By Fact A(2)–(4), $R_1 \cap R_2 = \emptyset$, $|R_1| \ge 3$, $|R_2| \ge 3$, $T[R_1]$ is strongly connected, and $B := R_2 \cap D_T(v)$ satisfies $|B| \ge 2$. Write $R_1 \cap D_T(v) = \{a\}$, and suppose for contradiction that $|B| \le 5$, so $|B| \in \{2, 3, 4, 5\}$.

- **Step 1 ($a \succ B$):** Since $v \in R_1$ and $R_1$ is retentive, $\emptyset \neq \operatorname{TEQ}(T[D_T(v)]) \subseteq R_1 \cap D_T(v) = \{a\}$. By Fact A(3) applied to $T[D_T(v)]$, $a$ is the Condorcet winner of $T[D_T(v)]$. Since $B \subseteq D_T(v) \setminus \{a\}$, we have $a \succ B$.

- **Step 2 ($U \succ B$ for $U := R_1 \cap D_T(a)$):** Because $a \in R_1$ and $T[R_1]$ is strongly connected with $|R_1| \ge 3$, the set $U := R_1 \cap D_T(a)$ is nonempty. Fix any $y \in U$. Since $y \succ a$ and $a \succ v$, we have $y \notin \{a, v\}$. Because $R_1 \cap D_T(v) = \{a\}$, it follows that $y \notin D_T(v)$, so $v \succ y$.
  Consider $H_y := T[D_T(y)]$, which contains $v$. Let $M$ be any minimal retentive set of $H_y$. Since $y \in R_1$ and $R_1$ is retentive, $M \subseteq \operatorname{TEQ}(H_y) \subseteq R_1 \cap D_T(y)$. Observe that
  $$(R_1 \cap D_T(y)) \cap D_T(v) = \{a\} \cap D_T(y) = \emptyset$$
  because $y \succ a$. If $v \notin M$, Fact A(1) applied to $M$ in $H_y$ yields a vertex $z \in M \subseteq R_1 \cap D_T(y)$ beating $v$, contradicting $(R_1 \cap D_T(y)) \cap D_T(v) = \emptyset$. Thus $v \in M$. If $D_{H_y}(v)$ were nonempty, retentiveness of $M$ in $H_y$ would yield $\emptyset \neq \operatorname{TEQ}(T[D_{H_y}(v)]) \subseteq M \cap D_{H_y}(v) \subseteq (R_1 \cap D_T(y)) \cap D_T(v) = \emptyset$, a contradiction. Hence $D_{H_y}(v) = \emptyset$, i.e., $D_T(y) \cap D_T(v) = \emptyset$. Since $B \subseteq D_T(v)$ is disjoint from $R_1 \ni y$, every $b \in B$ satisfies $b \notin D_T(y)$ and $b \neq y$, so $y \succ B$. Thus $U \succ B$.

- **Step 3 (Existence of a witness $x \in R_2 \setminus B$ beating two vertices of $B$):** If $|B| \in \{2, 3\}$, Fact D applied to $R_2$ and $v \notin R_2$ produces a captain edge $b_1 \succ b_2$ of $T$ inside $B$, contradicting $a \succ B$ from Step 1. Thus $|B| \in \{4, 5\}$. By Lemma 1, $T[B]$ contains a local captain edge $b_1 \succ b_2$ ($D_B(b_1) \cap D_B(b_2) = \emptyset$). Since $a \succ \{b_1, b_2\}$, $b_1$ does not captain $b_2$ in $T$. By the contrapositive of Fact B (Captain persistence applied to the retentive set $R_2$), $b_1$ does not captain $b_2$ in $T[R_2]$. Hence some vertex $x \in R_2$ beats both $b_1$ and $b_2$. Because $D_B(b_1) \cap D_B(b_2) = \emptyset$, we have $x \notin B$, so $x \in R_2 \setminus B$.

- **Step 4 ($x \succ a$ and $x \succ U$):** Since $x \in R_2 \setminus B = R_2 \setminus D_T(v)$ and $x \neq v$ (as $R_1 \cap R_2 = \emptyset$), we have $v \succ x$. Consider the nonempty tournament $H_x := T[D_T(x)]$, which contains $v$, and pick any minimal retentive set $M$ of $H_x$. Since $x \in R_2$ and $R_2$ is retentive, $M \subseteq \operatorname{TEQ}(H_x) \subseteq R_2 \cap D_T(x)$; in particular, $v \in V(H_x) \setminus M$. Moreover, because $x \succ \{b_1, b_2\} \subseteq B$,
  $$M \cap D_{H_x}(v) \subseteq (R_2 \cap D_T(x)) \cap D_T(v) = B \cap D_T(x) \subseteq B \setminus \{b_1, b_2\},$$
  so $|M \cap D_{H_x}(v)| \le |B| - 2 \le 5 - 2 = 3$.
  - *Subcase 4a ($|M| = 1$):* Write $M = \{b^*\}$. By Fact A(3) applied in $H_x$, $b^*$ is the Condorcet winner of $H_x$, so $D_{H_x}(b^*) = \emptyset$. Since $v \in V(H_x) \setminus \{b^*\}$, $b^* \succ v$, hence $b^* \in B$. By Steps 1 and 2, every $z \in \{a\} \cup U$ beats $b^*$; since $D_{H_x}(b^*) = \emptyset$, no $z \in \{a\} \cup U$ lies in $D_T(x)$.
  - *Subcase 4b ($|M| \ge 2$):* By Fact A(4) applied to $M$ and $v \in V(H_x) \setminus M$ inside $H_x$, $|M \cap D_{H_x}(v)| \ge 2$, hence $|M \cap D_{H_x}(v)| \in \{2, 3\}$. Applying Fact D inside $H_x$ to the retentive set $M$ and $v \in V(H_x) \setminus M$, the set $M \cap D_{H_x}(v) \subseteq B$ contains a captain edge $b_3 \succ b_4$ of $H_x$. By Steps 1 and 2, every $z \in \{a\} \cup U$ beats both $b_3$ and $b_4$, so no $z \in \{a\} \cup U$ lies in $V(H_x) = D_T(x)$.

  Because $\{a\} \cup U \subseteq R_1$ and $x \in R_2$ are disjoint, in both subcases every $z \in \{a\} \cup U$ satisfies $z \neq x$ and $z \notin D_T(x)$, hence $x \succ a$ and $x \succ U$.

- **Step 5 (Contradiction in $D_T(a)$):** By Step 4, $x \succ a$, so $x \in V(H_a)$ where $H_a := T[D_T(a)]$. Since $a \in R_1$ and $R_1$ is retentive, $S_a := \operatorname{TEQ}(H_a)$ is a nonempty retentive set of $H_a$ satisfying $S_a \subseteq R_1 \cap D_T(a) = U$. Since $x \in R_2$ and $S_a \subseteq R_1$, $x \in V(H_a) \setminus S_a$. By Fact A(1) applied to $S_a$ in $H_a$, some vertex $y \in S_a \subseteq U$ satisfies $y \succ x$, contradicting $x \succ U$ from Step 4. $\square$

---

### Theorem 1 (Degree-Five Local Uniqueness)
*Every finite tournament $T$ that has a vertex $v$ with at most five dominators ($|D_T(v)| \le 5$) has a unique inclusion-minimal $\operatorname{TEQ}$-retentive set.*

**Proof.**
Suppose for contradiction that $T$ has two distinct minimal retentive sets $R_1$ and $R_2$, and a vertex $v$ with $|D_T(v)| \le 5$. By `Theorem 5.1` (`thm:local`), $|D_T(v)| = 5$. By Fact A(2)–(4), $R_1 \cap R_2 = \emptyset$, $|R_1| \ge 3$, $|R_2| \ge 3$, $T[R_1]$ and $T[R_2]$ are strongly connected, and any $R_j \not\ni v$ satisfies $|R_j \cap D_T(v)| \ge 2$. We partition into four exhaustive cases:

- **Case 1 ($v \notin R_1 \cup R_2$):** Both $|R_1 \cap D_T(v)| \ge 2$ and $|R_2 \cap D_T(v)| \ge 2$, and their sum is at most $5$. Without loss of generality, $|R_1 \cap D_T(v)| = 2$ and $|R_2 \cap D_T(v)| \in \{2, 3\}$. By Fact D applied to $R_2$ and $v$, $R_2 \cap D_T(v)$ contains a captain edge of $T$. Because $R_2 \cap D_T(v) \subseteq D_T(v) \setminus R_1$, this contradicts Fact E applied to $R_1$ and $v$.

- **Case 2 ($v \in R_1$ and $|R_1 \cap D_T(v)| = 2$):** Since $|R_2 \cap D_T(v)| \ge 2$ and $R_1 \cap R_2 = \emptyset$, we have $|R_2 \cap D_T(v)| \in \{2, 3\}$. By Fact D applied to $R_2$ and $v$, $R_2 \cap D_T(v)$ contains a captain edge $c \succ d$ of $T$. On the other hand, retentiveness of $R_1$ yields $\operatorname{TEQ}(T[D_T(v)]) \subseteq R_1 \cap D_T(v)$ (size $2$), so by Fact A(3), $\operatorname{TEQ}(T[D_T(v)]) = \{a\}$ where $a \in R_1 \cap D_T(v)$ is the Condorcet winner of $T[D_T(v)]$. Then $a \succ \{c, d\}$, contradicting that $c$ captains $d$ in $T$.

- **Case 3 ($v \in R_1$ and $|R_1 \cap D_T(v)| = 3$):** Since $|R_2 \cap D_T(v)| \ge 2$ and $|D_T(v)| = 5$, we must have $|R_2 \cap D_T(v)| = 2$. Put $A := R_1 \cap D_T(v)$ ($|A| = 3$), $R_2 \cap D_T(v) = \{c, d\}$ with $c \succ d$, and $H := T[D_T(v)]$. By Fact D applied to $R_2$ and $v$, $c$ captains $d$ in $T$, so no vertex of $A$ beats both $c$ and $d$.
  By retentiveness of $R_1$, $\operatorname{TEQ}(H) \subseteq A$. If $H$ had a minimal retentive set $M$ with $|M| < 3$, Fact A(3) would force $|M| = 1$, making its sole element $a \in A$ a Condorcet winner of $H$ beating both $c$ and $d$, a contradiction. Hence $A$ is the unique minimal retentive set of $H$, and by Fact A(2), $T[A]$ is a directed $3$-cycle $a_1 \succ a_2 \succ a_3 \succ a_1$ (indices modulo $3$).
  For each $i \in \{1, 2, 3\}$, retentiveness of $A$ in $H$ gives
  $$\operatorname{TEQ}(T[D_H(a_i)]) \subseteq A \cap D_H(a_i) = \{a_{i-1}\},$$
  so by Fact A(3), $a_{i-1}$ is the Condorcet winner of $T[D_H(a_i)]$. Thus, for every $i \in \{1, 2, 3\}$ and every $x \in \{c, d\}$:
  $$x \succ a_i \implies a_{i-1} \succ x.$$
  Since no $a_i$ beats both $c$ and $d$, each $a_i$ loses to at least one of $\{c, d\}$. If some $a_i$ lost to both $c$ and $d$, the implication would force $a_{i-1} \succ c$ and $a_{i-1} \succ d$, contradicting that $c$ captains $d$. Hence each $a_i$ loses to **exactly one** of $\{c, d\}$ and beats the other. Relabelling $\{c, d\}$ as $\{x, y\}$ (the implication and the non-dominance condition are symmetric in $\{c, d\}$) so that $x \succ a_1 \succ y$, three applications give:
  $$x \succ a_1 \implies a_3 \succ x \implies y \succ a_3 \implies a_2 \succ y \implies x \succ a_2 \implies a_1 \succ x,$$
  contradicting $x \succ a_1$.

- **Case 4 ($v \in R_1$ and $|R_1 \cap D_T(v)| = 1$):** Since $|D_T(v)| = 5$, $|R_2 \cap D_T(v)| \le 4 < 6$, which is directly impossible by Lemma 2.

Since $v \in R_1$ forces $|R_1 \cap D_T(v)| \ge 1$ (strong connectivity of $T[R_1]$) and $|R_2 \cap D_T(v)| \ge 2$ forces $|R_1 \cap D_T(v)| \le 3$, and the case $v \in R_2$ is symmetric, all cases are exhausted. $\square$

---

### Corollaries of Theorem 1

**Corollary 1.1 (Hereditary Uniqueness on $\mathcal{D}_5$).**
*Every nonempty induced subtournament of a tournament $T \in \mathcal{D}_5$ has a unique minimal $\operatorname{TEQ}$-retentive set.*

*Proof.* By `Definition 5.7`, every nonempty induced subtournament $H$ of $T \in \mathcal{D}_5$ contains a vertex with at most $5$ dominators in $H$, so Theorem 1 applies directly to $H$. $\square$

**Corollary 1.2 (Computer-Free Uniqueness for Order $N \le 12$).**
*Every tournament $T$ on $N \le 12$ vertices has a unique minimal $\operatorname{TEQ}$-retentive set.*

*Proof.* The average indegree of $T$ is $\binom{N}{2}/N = (N - 1)/2 \le 11/2 < 6$, so $T$ has a vertex $v$ with $|D_T(v)| \le \lfloor (N - 1)/2 \rfloor \le 5$; Theorem 1 yields uniqueness. (At $N = 13$, the regular circulant tournament $C_{13}$ has every vertex of indegree $6$, so $N = 12$ is the exact order threshold forced by degree $5$.) $\square$

---

## Section 3: Four-Dominator Condorcet-Exclusion (Theorem 2) and Sharpness of `Lemma 5.5`

Notice that Case 4 of Theorem 1 used $R_1$ to supply the dominator $a \succ B$ and the witness set $U \succ B$. Remarkably, when $|R \cap D_T(v)| \le 4$, **no second minimal retentive set is needed at all** to rule out a dominating outsider $c \in D_T(v) \setminus R$! We first establish the Disjoint-Pair Witness Lemma.

### Lemma 3 (Disjoint-Pair Witness Lemma)
*Let $R$ be any retentive set of a tournament $T$, let $v \in V(T) \setminus R$, and suppose $B := R \cap D_T(v)$ has $|B| = 4$. For any partition $B = P \sqcup Q$ into two disjoint pairs ($|P| = |Q| = 2$), there cannot exist both a vertex $x \in R \setminus B$ with $x \succ P$ and a vertex $y \in R \setminus B$ with $y \succ Q$.*

**Proof.**
Suppose such $x, y \in R \setminus B$ exist. By Fact C, no vertex of $R \setminus B$ beats all of $B = P \sqcup Q$, so $x \neq y$.
Consider the tournament $H_x := T[D_T(x)]$. Because $x \in R \setminus B = R \setminus D_T(v)$ and $v \notin R$, we have $v \succ x$, so $v \in V(H_x)$. Let $M$ be any minimal retentive set of $H_x$. Since $x \in R$ and $R$ is retentive, $M \subseteq \operatorname{TEQ}(H_x) \subseteq R \cap D_T(x)$, so $v \in V(H_x) \setminus M$ and
$$M \cap D_{H_x}(v) \subseteq B \cap D_T(x) \subseteq Q \qquad (\text{since } x \succ P).$$
- If $|M| = 1$, write $M = \{q\}$. By Fact A(3) in $H_x$, $q$ is the Condorcet winner of $H_x$; since $v \in V(H_x) \setminus \{q\}$, $q \succ v$, so $q \in Q$. Because $y \succ Q \ni q$, $y \notin D_T(x)$, so $x \succ y$.
- If $|M| \ge 2$, Fact A(4) in $H_x$ forces $|M \cap D_{H_x}(v)| \ge 2$, hence $M \cap D_{H_x}(v) = Q$. By Fact D applied inside $H_x$ to $M$ and $v$, the edge inside $Q$ is a captain edge of $H_x$. Because $y \succ Q$, $y \notin D_T(x)$, so $x \succ y$.

By complete symmetry swapping $(x, P)$ and $(y, Q)$, we also obtain $y \succ x$, a contradiction. $\square$

---

### Theorem 2 (Four-Dominator Condorcet-Exclusion)
*Let $T$ be any finite tournament, $R$ any retentive set of $T$, and $v \in V(T) \setminus R$ with $|R \cap D_T(v)| \le 4$. Then no vertex $c \in D_T(v) \setminus R$ satisfies $c \succ (R \cap D_T(v))$.*

**Proof.**
Suppose for contradiction that $c \in D_T(v) \setminus R$ beats every vertex of $R \cap D_T(v)$. Replace $R$ by an inclusion-minimal retentive subset $R' \subseteq R$ (then $v, c \notin R'$, $R' \cap D_T(v) \subseteq R \cap D_T(v)$ has size $\le 4$, and $c \succ (R' \cap D_T(v))$). Let $B := R' \cap D_T(v)$.
- By Fact A(1), $|B| \ge 1$. If $|B| = 1$, then by Fact A(4), $|R'| = 1$, so by Fact A(3) the sole vertex of $B = R'$ is a global Condorcet winner of $T$, contradicting $c \succ B$.
- If $|B| \in \{2, 3\}$, Fact D applied to $R'$ and $v$ gives a captain edge of $T$ inside $B$, contradicting $c \succ B$.

Thus $|B| = 4$. Because $c \succ B$, **no** edge of $T[B]$ is a captain edge of $T$. By the contrapositive of Fact B (Captain persistence in $R'$), for every local captain edge $b_i \succ b_j$ of $T[B]$ ($D_B(b_i) \cap D_B(b_j) = \emptyset$), there exists a witness $x_{ij} \in R' \setminus B$ beating both $b_i$ and $b_j$. Up to isomorphism, $T[B]$ is one of the four $4$-vertex tournaments (classified by indegree sequence in $T[B]$):

1. **Strongly connected $T[B]$ (indegrees $(1, 1, 2, 2)$):** Label $B = \{b_1, b_2, b_3, b_4\}$ so that $b_1 \succ b_2 \succ b_3 \succ b_4 \succ b_1$, $b_1 \succ b_3$, and $b_2 \succ b_4$ (indegree sets $D_B(b_1)=\{b_4\}$, $D_B(b_2)=\{b_1\}$, $D_B(b_3)=\{b_1, b_2\}$, $D_B(b_4)=\{b_2, b_3\}$). Both $b_1 \succ b_3$ and $b_2 \succ b_4$ are local captain edges of $T[B]$, yielding witnesses $x \in R' \setminus B$ beating $\{b_1, b_3\}$ and $y \in R' \setminus B$ beating $\{b_2, b_4\}$, directly contradicting Lemma 3.

2. **$3$-cycle beating a sink (indegrees $(1, 1, 1, 3)$):** Label $b_1 \succ b_2 \succ b_3 \succ b_1$ and $\{b_1, b_2, b_3\} \succ b_4$. All three cycle edges $b_1 \succ b_2$, $b_2 \succ b_3$, $b_3 \succ b_1$ are local captain edges of $T[B]$, supplying witnesses $x_{12}, x_{23}, x_{31} \in R' \setminus B$ (not necessarily distinct) beating $\{b_1, b_2\}$, $\{b_2, b_3\}$, $\{b_3, b_1\}$ respectively.
   Set $Z := (R' \setminus B) \cap D_T(b_4)$. Any $z \in Z$ beats $b_4$: if $z \succ b_1$, then $z$ beats $\{b_1, b_4\}$ while $x_{23}$ beats $\{b_2, b_3\}$, contradicting Lemma 3; symmetrically $z$ cannot beat $b_2$ (against $x_{31}$) or $b_3$ (against $x_{12}$). Hence $\{b_1, b_2, b_3\} \succ Z$.
   Now let $H := T[D_T(b_4)]$, which contains $c$ and satisfies $R' \cap D_T(b_4) = \{b_1, b_2, b_3\} \sqcup Z$. Let $M \subseteq \operatorname{TEQ}(H) \subseteq \{b_1, b_2, b_3\} \sqcup Z$ be any minimal retentive set of $H$.
   - If $M \cap \{b_1, b_2, b_3\} = \emptyset$, then $M \subseteq Z$, whereas $b_1 \in V(H) \setminus M$ beats all of $Z$, contradicting Fact A(1) in $H$.
   - Pick $b_i \in M \cap \{b_1, b_2, b_3\}$ (indices mod $3$). Since $\{b_1, b_2, b_3\} \succ Z$, we have $M \cap D_H(b_i) \subseteq \{b_{i-1}\}$. Since $c \in D_H(b_i)$, retentiveness of $M$ in $H$ yields $\emptyset \neq \operatorname{TEQ}(T[D_H(b_i)]) \subseteq \{b_{i-1}\}$, making $b_{i-1}$ the Condorcet winner of $T[D_H(b_i)]$ — contradicting $c \in D_H(b_i)$ and $c \succ b_{i-1}$.

3. **Transitive or source beating a $3$-cycle (indegrees $(0, 1, 2, 3)$ or $(0, 2, 2, 2)$):** Here $T[B]$ has a Condorcet winner $b_1 \succ \{b_2, b_3, b_4\}$. All three edges $b_1 \succ b_2$, $b_1 \succ b_3$, $b_1 \succ b_4$ are local captain edges of $T[B]$, yielding witnesses $x_2, x_3, x_4 \in R' \setminus B$ (not necessarily distinct) beating $\{b_1, b_2\}$, $\{b_1, b_3\}$, $\{b_1, b_4\}$ respectively. By Lemma 3 applied against $x_4, x_3, x_2$, **no** vertex of $R' \setminus B$ beats any pair inside $\{b_2, b_3, b_4\}$.
   Label $\{b_2, b_3, b_4\}$ so that $b_2 \succ b_3 \succ b_4$ (with $b_2 \succ b_4$ in the transitive case, and $b_4 \succ b_2$ in the $3$-cycle case). Set $Z := (R' \setminus B) \cap D_T(b_4)$; every $z \in Z$ beats $b_4$ and therefore loses to both $b_2$ and $b_3$. Consider $H := T[D_T(b_4)]$, which contains $c$:
   - In the transitive case, $R' \cap D_T(b_4) = \{b_1, b_2, b_3\} \sqcup Z$; set $b^* := b_2$ and $Y := \{b_3\} \cup Z$.
   - In the $3$-cycle case, $R' \cap D_T(b_4) = \{b_1, b_3\} \sqcup Z$; set $b^* := b_3$ and $Y := Z$.
   In both cases, $R' \cap D_T(b_4) = \{b_1\} \sqcup \{b^*\} \sqcup Y$, with $b_1 \succ b^*$, **$b^* \succ Y$**, and $c \in V(H) \setminus R'$ satisfying $c \succ \{b_1, b^*\}$. Let $M \subseteq \operatorname{TEQ}(H) \subseteq \{b_1, b^*\} \sqcup Y$ be any minimal retentive set of $H$:
   - If $b^* \in M$: since $b^* \succ Y$, we have $M \cap D_H(b^*) \subseteq \{b_1\}$, while $c \in D_H(b^*)$. Retentiveness of $M$ forces $\emptyset \neq \operatorname{TEQ}(T[D_H(b^*)]) \subseteq \{b_1\}$, making $b_1$ the Condorcet winner of $T[D_H(b^*)]$ — contradicting $c \in D_H(b^*)$ and $c \succ b_1$. Thus $b^* \notin M$.
   - Since $b^* \in V(H) \setminus M$ and $b^* \succ Y$, Fact A(1) in $H$ forces $b_1 \in M$.
   - For every $y \in M \cap Y$: since $b^* \succ y$, we have $b^* \in D_H(y) \setminus M$. By Fact A(1) applied to $\operatorname{TEQ}(T[D_H(y)]) \subseteq M \cap D_H(y) \subseteq \{b_1\} \cup Y$, some vertex of $M \cap D_H(y)$ beats $b^*$. Since $b^* \succ Y$, that vertex must be $b_1$, hence $b_1 \succ y$ for all $y \in M \cap Y$.
   - Consequently $M \cap D_H(b_1) = \emptyset$. Yet $b_1 \in M$ and $c \in D_H(b_1) \neq \emptyset$, so retentiveness of $M$ gives $\emptyset \neq \operatorname{TEQ}(T[D_H(b_1)]) \subseteq M \cap D_H(b_1) = \emptyset$, a contradiction. $\square$

---

### Corollary 2.1 and Sharpness Proposition 2.2

**Corollary 2.1 (Degree-Five Condorcet Certification).**
*If a tournament $T$ has a vertex $v$ with $|D_T(v)| \le 5$ such that $T[D_T(v)]$ has a Condorcet winner $c$, then $c \in \operatorname{TEQ}(T)$ (in fact $c \in R$ for every retentive set $R$ of $T$).*

*Proof.* Let $R$ be any retentive set of $T$. If $v \in R$, then $\{c\} = \operatorname{TEQ}(T[D_T(v)]) \subseteq R$. If $v \notin R$ and $c \notin R$, then $|R \cap D_T(v)| \le |D_T(v) \setminus \{c\}| \le 4$ and $c \succ (R \cap D_T(v))$, contradicting Theorem 2. $\square$

**Proposition 2.2 (Sharpness of `Lemma 5.5` at Four Dominators).**
*There exists a $6$-vertex tournament $T_6$ on $V = \{0, 1, 2, 3, 4, 5\}$ with unique minimal retentive set $R = \operatorname{TEQ}(T_6) = \{1, 2, 3, 4, 5\}$ and outsider $v = 0 \notin R$ such that $|R \cap D_{T_6}(0)| = 4$ yet **no** edge inside $R \cap D_{T_6}(0)$ is a captain edge of $T_6$.*

*Proof.* Define $T_6$ by: $\{1, 2, 3, 4\} \succ 0 \succ 5$; $1 \succ 2 \succ 3 \succ 1$ with $\{1, 2, 3\} \succ 4$; and $5 \succ \{1, 2, 3\}$, $4 \succ 5$.
The dominator queries for $R = \{1, 2, 3, 4, 5\}$ are:
- $D(1) = \{3, 5\}$ ($5 \succ 3$) $\implies \operatorname{TEQ}(D(1)) = \{5\}$;
- $D(2) = \{1, 5\}$ ($5 \succ 1$) $\implies \operatorname{TEQ}(D(2)) = \{5\}$;
- $D(3) = \{2, 5\}$ ($5 \succ 2$) $\implies \operatorname{TEQ}(D(3)) = \{5\}$;
- $D(4) = \{1, 2, 3\}$ ($3$-cycle) $\implies \operatorname{TEQ}(D(4)) = \{1, 2, 3\}$;
- $D(5) = \{0, 4\}$ ($4 \succ 0$) $\implies \operatorname{TEQ}(D(5)) = \{4\}$.
The contestation graph on $R$ has directed edges $5 \to \{1, 2, 3\} \to 4 \to 5$, which is strongly connected with no incoming edges from $0$, so $R = \operatorname{TEQ}(T_6)$ is the unique minimal retentive set. Inside $B := R \cap D_{T_6}(0) = \{1, 2, 3, 4\}$, vertex $5$ beats all pairs in $\{1, 2, 3\}$, while $3 \succ \{1, 4\}$, $1 \succ \{2, 4\}$, and $2 \succ \{3, 4\}$; hence no edge of $T_6[B]$ is a captain edge of $T_6$. $\square$

---

## Section 4: Sharp Local-Selector Obstruction at Degree Five (Theorem 3)

In `Section 6.2` (`Proposition 6.5`, `Table 1`), Dickey and Terzoglou give an $O(N^2)$-time selector for $|D_T(v)| \le 4$ that certifies a member of $\operatorname{TEQ}(T)$ using **only** the induced subtournament $T[D_T(v)]$ and the set $C$ of edges inside $D_T(v)$ that are global captain edges of $T$. While Corollary 2.1 extends the Condorcet-winner row of `Table 1` to $|D_T(v)| = 5$, we now show that the full local $(T[D_T(v)], C)$ paradigm **cannot** extend to $|D_T(v)| = 5$:

### Theorem 3 (Local $(T[D(v)], C)$ Selector Obstruction at Degree Five)
*Let $A_5$ be the fixed $5$-vertex tournament on $\{1, 2, 3, 4, 5\}$ defined by the $3$-cycle $1 \succ 2 \succ 3 \succ 1$, $\{1, 2, 3\} \succ \{4, 5\}$, and $4 \succ 5$ (indegrees $(1, 1, 1, 3, 4)$). There exist four explicit tournaments $T^{(v)}$ (order $7$) and $T^{(1)}, T^{(2)}, T^{(3)}$ (order $9$), each having:*
1. *$D_T(0) = \{1, 2, 3, 4, 5\}$ with $T[D_T(0)] = A_5$ (identical labeled subtournament); and*
2. *zero global captain edges inside $D_T(0)$ ($C = \emptyset$);*

*whose unique minimal retentive sets $\operatorname{TEQ}(T)$ satisfy:*
$$\operatorname{TEQ}(T^{(v)}) \cap \{0,1,2,3,4,5\} = \{0,1,2,3\}, \qquad \operatorname{TEQ}(T^{(j)}) \cap \{0,1,2,3,4,5\} = \{1,2,3,4,5\} \setminus \{j\} \quad (j \in \{1, 2, 3\}).$$
*In particular, $\bigcap_{T \in \{T^{(v)}, T^{(1)}, T^{(2)}, T^{(3)}\}} \bigl(\operatorname{TEQ}(T) \cap \{0,1,2,3,4,5\}\bigr) = \emptyset$: no vertex of $\{0\} \cup D_T(0)$ is guaranteed to lie in $\operatorname{TEQ}(T)$ from $(T[D_T(0)], C)$ alone.*

**Proof.**
We give the out-neighborhoods $N^+(u) := \{w : u \succ w\}$ explicitly (verified in full by [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/dickey-2611.17312-degree-five/verify.py) Suite 4):

1. **Order-$7$ tournament $T^{(v)}$ on $\{0, 1, 2, 3, 4, 5, 6\}$:**
   - $N^+(0) = \{6\}$ (so $D(0) = \{1,2,3,4,5\}$);
   - $N^+(1) = \{0, 2, 4, 5\}$, $N^+(2) = \{0, 3, 4, 5\}$, $N^+(3) = \{0, 1, 4, 5\}$;
   - $N^+(4) = \{0, 5\}$, $N^+(5) = \{0\}$;
   - $N^+(6) = \{1, 2, 3, 4, 5\}$.
   Here $6 \succ \{1,2,3,4,5\}$ kills every potential captain edge inside $D(0)$, so $C = \emptyset$. For $R_v := \{0, 1, 2, 3, 6\}$:
   - $D(0) = \{1,2,3,4,5\} \implies \operatorname{TEQ}(D(0)) = \{1, 2, 3\} \subseteq R_v$;
   - $D(1) = \{3, 6\}$ ($6 \succ 3$) $\implies \operatorname{TEQ}(D(1)) = \{6\} \subseteq R_v$; symmetrically $\operatorname{TEQ}(D(2)) = \operatorname{TEQ}(D(3)) = \{6\} \subseteq R_v$;
   - $D(6) = \{0\} \implies \operatorname{TEQ}(D(6)) = \{0\} \subseteq R_v$.
   Thus $R_v$ has strongly connected contestation graph $0 \to 6 \to \{1, 2, 3\} \to 0$ with no incoming edges from $\{4, 5\}$, so $\operatorname{TEQ}(T^{(v)}) = \{0, 1, 2, 3, 6\}$ and $\operatorname{TEQ}(T^{(v)}) \cap \{0..5\} = \{0, 1, 2, 3\}$.

2. **Order-$9$ tournament $T^{(1)}$ on $\{0, 1, 2, 3, 4, 5, 6, 7, 8\}$:**
   - $N^+(0) = \{6, 7, 8\}$ (so $D(0) = \{1,2,3,4,5\}$);
   - $N^+(1) = \{0, 2, 4, 5\}$, $N^+(2) = \{0, 3, 4, 5\}$, $N^+(3) = \{0, 1, 4, 5, 7, 8\}$;
   - $N^+(4) = \{0, 5, 6, 7\}$, $N^+(5) = \{0, 6, 8\}$;
   - $N^+(6) = \{1, 2, 3, 7, 8\}$, $N^+(7) = \{1, 2, 5\}$, $N^+(8) = \{1, 2, 4, 7\}$.
   Check antisymmetry and $T^{(1)}[\{1..5\}] = A_5$: every pair $\{i, j\}$ has exactly one directed edge, and $D(0) = \{1,2,3,4,5\}$ induces $A_5$. Inside $A_5$, the only local captain edges of $A_5$ are $(1,2), (2,3), (3,1)$ (as every edge into $4$ or $5$ has a common dominator inside $\{1,2,3\}$), and vertex $6$ beats $\{1, 2, 3\}$, so $C = \emptyset$!
   Direct evaluation of all seven dominator queries on $R_1 := \{2, 3, 4, 5, 6, 7, 8\}$ (verified by exact computation in [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/dickey-2611.17312-degree-five/verify.py) Suite 4) yields:
   - $D(2) = \{1, 6, 7, 8\}$ ($6 \succ \{1, 7, 8\}$) $\implies \operatorname{TEQ}(D(2)) = \{6\}$;
   - $D(3) = \{2, 6\}$ ($6 \succ 2$) $\implies \operatorname{TEQ}(D(3)) = \{6\}$;
   - $D(4) = \{1, 2, 3, 8\}$ ($2 \succ 3 \succ 8 \succ 2$ beating $1$ except $1 \succ 2$ beaten by $8$) $\implies \operatorname{TEQ}(D(4)) = \{2, 3, 8\}$;
   - $D(5) = \{1, 2, 3, 4, 7\}$ ($2 \succ 3 \succ 7 \succ 2$ with $7 \succ 1$, $3 \succ 4$) $\implies \operatorname{TEQ}(D(5)) = \{2, 3, 7\}$;
   - $D(6) = \{0, 4, 5\}$ ($4 \succ \{0, 5\}$) $\implies \operatorname{TEQ}(D(6)) = \{4\}$;
   - $D(7) = \{0, 3, 4, 6, 8\}$ ($3 \succ 4 \succ 6 \succ 3$ with $\{3, 4, 6\} \succ 0$, $6 \succ 8$, $3 \succ 8$) $\implies \operatorname{TEQ}(D(7)) = \{3, 4, 6\}$;
   - $D(8) = \{0, 3, 5, 6\}$ ($6 \succ 3 \succ 5 \succ 6$ beating $0$) $\implies \operatorname{TEQ}(D(8)) = \{3, 5, 6\}$.
   Every query at $u \in R_1$ stays inside $R_1$, and the contestation graph on $R_1$ contains the spanning closed walk $6 \to 2 \to 4 \to 6 \to 3 \to 7 \to 5 \to 8 \to 4$ (specifically $6 \to \{2, 3\}$, $\{2, 3, 8\} \to 4$, $4 \to 6$, $\{3, 4, 6\} \to 7$, $\{2, 3, 7\} \to 5$, $\{3, 5, 6\} \to 8$), so $R_1 = \{2, 3, 4, 5, 6, 7, 8\}$ is a single strongly connected source component with no incoming edges from $\{0, 1\}$. Thus $\operatorname{TEQ}(T^{(1)}) = \{2, 3, 4, 5, 6, 7, 8\}$ and $\operatorname{TEQ}(T^{(1)}) \cap \{0..5\} = \{2, 3, 4, 5\}$.

3. **Order-$9$ tournaments $T^{(2)}$ and $T^{(3)}$:**
   Define $T^{(2)}$ and $T^{(3)}$ from $T^{(1)}$ by applying the cyclic permutations $\pi = (1\;2\;3)$ and $\pi^2 = (1\;3\;2)$ to vertex labels (fixing $\{0, 4, 5, 6, 7, 8\}$). Since $\pi$ is an automorphism of $A_5$ preserving $D(0) = \{1,2,3,4,5\}$, both $T^{(2)}$ and $T^{(3)}$ have the identical $T[D(0)] = A_5$ and $C = \emptyset$, with
   $$\operatorname{TEQ}(T^{(2)}) \cap \{0..5\} = \{1, 3, 4, 5\}, \qquad \operatorname{TEQ}(T^{(3)}) \cap \{0..5\} = \{1, 2, 4, 5\}.$$
   Hence $\{0,1,2,3\} \cap \{2,3,4,5\} \cap \{1,3,4,5\} \cap \{1,2,4,5\} = \emptyset$. $\square$

---

## Verification

All structural claims, exhaustive finite case checks, and explicit tournament computations are independently verified in exact integer arithmetic (zero floats, AST-audited) by [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/dickey-2611.17312-degree-five/verify.py):

```bash
.venv/bin/python -u targets/dickey-2611.17312-degree-five/verify.py
```

The script verifies:
- **Suite 1 (Lemma 1):** Exhaustive verification across all $2^1 + 2^3 + 2^6 + 2^{10} = 1{,}098$ labeled tournaments of orders $m \in \{2, 3, 4, 5\}$ that every one contains a local captain edge (and for $m \in \{4, 5\}$, at least $3$).
- **Suite 2 (Theorem 1 Case 3):** Exhaustive verification across all $2^{10} = 1{,}024$ $5$-vertex tournaments $T[D(v)]$ that $0/1{,}024$ satisfy $\operatorname{TEQ}(T[D(v)]) \subseteq A$ ($|A| = 3$) while avoiding any vertex of $A$ beating both vertices of $D(v) \setminus A$.
- **Suite 3 (Theorem 2 Case Classification):** Exhaustive classification of all $2^6 = 64$ labeled $4$-vertex tournaments into the four isomorphism types in Theorem 2, verifying the exact local captain edges and $(b_1, b^*, Y)$ domination structure on every single one.
- **Suite 4 (Proposition 2.2 & Theorem 3):** Exact recursive $\operatorname{TEQ}$ and global captain-edge verification of $T_6$ (order $6$), $T^{(v)}$ (order $7$), and $T^{(1)}, T^{(2)}, T^{(3)}$ (order $9$), confirming identical $T[D(0)] = A_5$, $C = \emptyset$, exact contestation graphs, and empty common intersection $\bigcap (\operatorname{TEQ}(T) \cap \{0..5\}) = \emptyset$.
- **Suite 5 (Exhaustive & Random Uniqueness + Corollary 2.1 Stress Test):** Exhaustive verification of unique minimal retentive sets and Corollary 2.1 across **all** $2^{10} = 1{,}024$ tournaments of order $5$ and **all** $2^{15} = 32{,}768$ tournaments of order $6$, plus $500$ deterministic pseudo-random tournaments of orders $N \in \{7, \dots, 12\}$.
- **Suite 6 (Corollary 1.2 Arithmetic Threshold):** Exact integer verification that $\binom{N}{2} < 6N$ for all $1 \le N \le 12$ and that the regular circulant tournament $C_{13}$ has minimum indegree $6$.
