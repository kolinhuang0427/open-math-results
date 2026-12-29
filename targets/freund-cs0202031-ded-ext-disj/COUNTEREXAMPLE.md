# Counterexample: Deductive Finitary Operations Without Implication Need Not Have Deductive Extensions

This disproves the open question posed by Michael Freund and Daniel Lehmann in *Nonmonotonic inference operations*, `arXiv:cs/0202031v1` (*Logic Journal of IGPL* 1(1):23–68, 1993, `doi:10.1093/jigpal/1.1.23`), Section 7.4 (`subsec:dedext`, `L2423–2426`):

> *"We want here to deal with the question of whether all deductive finitary operations have deductive extensions. We do not know whether this is the case if one assumes only that $\mathcal{L}$ has disjunction."*

**Answer: No.** There exist a compact Tarski consequence logic $\langle \mathcal{L}, \mathcal{C}n \rangle$ with semantics $(\mathcal{U}, \models)$ that has disjunction (as well as contradiction, top, and conjunction, and hence is admissible) and a finitary deductive inference operation $\mathcal{F}$ on $\mathcal{L}$ (in fact consistency-preserving, distributive, non-monotonic, rational, and induced by a well-founded ranked preferential order of order type $\omega + 2$) that admits **no** infinitary deductive extension $\mathcal{C} : 2^{\mathcal{L}} \to 2^{\mathcal{L}}$ whatsoever.

---

## 1. The Logic $\langle \mathcal{L}, \mathcal{C}n \rangle$ and Semantics $(\mathcal{U}, \models)$

Let $\mathbb{N} = \{0, 1, 2, \dots\} = \mathrm{Even} \sqcup \mathrm{Odd}$, where $\mathrm{Even} = \{2k : k \in \mathbb{N}\}$ and $\mathrm{Odd} = \{2k+1 : k \in \mathbb{N}\}$. Let $\infty, v_0, v_1$ be three distinct elements not in $\mathbb{N}$, and define the universe of worlds:
$$\mathcal{U} := \mathbb{N} \cup \{\infty, v_0, v_1\}.$$
Define the family of formulas $\mathcal{L} := \mathcal{L}_{\mathrm{fin}} \cup \mathcal{L}_{\mathrm{cof}} \subseteq 2^{\mathcal{U}}$, where:
- $\mathcal{L}_{\mathrm{fin}} := \{\, S \subseteq \mathbb{N} \cup \{v_0, v_1\} : S \text{ is finite, and } (v_0 \in S \implies v_1 \in S) \,\}$,
- $\mathcal{L}_{\mathrm{cof}} := \{\, S \subseteq \mathcal{U} : \mathbb{N} \setminus S \text{ is finite, and } \infty, v_0, v_1 \in S \,\}$.

(Equivalently, giving $\mathcal{U}$ the compact Hausdorff topology of the one-point compactification $\mathbb{N} \cup \{\infty\}$ disjoint union two isolated points $\{v_0, v_1\}$, $\mathcal{L}$ consists of all clopen subsets $S \subseteq \mathcal{U}$ satisfying $\infty \in S \implies v_0 \in S$ and $v_0 \in S \implies v_1 \in S$.)

Note that $\mathcal{L}$ is non-empty ($\emptyset \in \mathcal{L}_{\mathrm{fin}}$ and $\mathcal{U} \in \mathcal{L}_{\mathrm{cof}}$). Define satisfaction by membership: $w \models S \iff w \in S$ for $w \in \mathcal{U}$ and $S \in \mathcal{L}$. Define the consequence operation $\mathcal{C}n : 2^{\mathcal{L}} \to 2^{\mathcal{L}}$ by:
$$\mathcal{C}n(X) := \left\{\, c \in \mathcal{L} : \bigcap X \subseteq c \,\right\},$$
with the standard convention $\bigcap \emptyset = \mathcal{U}$. Thus $c \in \mathcal{C}n(X)$ iff every world $w \in \mathcal{U}$ satisfying all $x \in X$ also satisfies $c$.

### Lemma 1 (Properties of $\langle \mathcal{L}, \mathcal{C}n \rangle$)
1. **Tarski axioms:** $\mathcal{C}n$ satisfies Inclusion, Monotonicity, Idempotence, and Compactness.
2. **Connectives:** $\mathcal{L}$ has contradiction ($\mathbf{false} = \emptyset$), conjunction ($a \wedge b = a \cap b$), and disjunction ($a \vee b = a \cup b$) in the sense of Appendix A, Definition `def:connectives` (and also top $\mathcal{U}$, hence $\mathcal{L}$ is admissible by Lemma `le:basic`, part 2).
3. **Absence of implication:** $\mathcal{L}$ does not have implication.

**Proof.**
1. *Inclusion, Monotonicity, Idempotence:* For every $x \in X$, $\bigcap X \subseteq x$, so $X \subseteq \mathcal{C}n(X)$. If $X \subseteq Y$, then $\bigcap Y \subseteq \bigcap X$, so $\mathcal{C}n(X) \subseteq \mathcal{C}n(Y)$. Since $X \subseteq \mathcal{C}n(X)$ we have $\bigcap \mathcal{C}n(X) \subseteq \bigcap X$; conversely, every $c \in \mathcal{C}n(X)$ satisfies $\bigcap X \subseteq c$, so $\bigcap X \subseteq \bigcap \mathcal{C}n(X)$. Hence $\bigcap \mathcal{C}n(X) = \bigcap X$ and $\mathcal{C}n(\mathcal{C}n(X)) = \mathcal{C}n(X)$.

   *Compactness:* Suppose $X \subseteq \mathcal{L}$ and $c \in \mathcal{C}n(X)$, so $\bigcap X \subseteq c$.
   - *Case 1:* $X = \emptyset$. Then $\mathcal{U} \subseteq c$, so $c = \mathcal{U}$ and $A = \emptyset \subseteq_f X$ satisfies $c \in \mathcal{C}n(A)$.
   - *Case 2:* There exists $s_0 \in X \cap \mathcal{L}_{\mathrm{fin}}$. Then $s_0$ is finite, hence $s_0 \setminus c$ is finite. For each $w \in s_0 \setminus c$, since $w \notin c \supseteq \bigcap X$, pick $s_w \in X$ with $w \notin s_w$. Set $A := \{s_0\} \cup \{s_w : w \in s_0 \setminus c\} \subseteq_f X$. Then $\bigcap A \subseteq c$, so $c \in \mathcal{C}n(A)$.
   - *Case 3:* $X \neq \emptyset$ and $X \subseteq \mathcal{L}_{\mathrm{cof}}$. Every $s \in X$ contains $\infty$, so $\infty \in \bigcap X \subseteq c$. Hence $c \in \mathcal{L}_{\mathrm{cof}}$, so $\mathcal{U} \setminus c = \mathbb{N} \setminus c$ is finite. For each $w \in \mathcal{U} \setminus c$, pick $s_w \in X$ with $w \notin s_w$. Set $A := \{s_w : w \in \mathcal{U} \setminus c\} \subseteq_f X$. Then $\bigcap A \subseteq c$, so $c \in \mathcal{C}n(A)$.

2. *Contradiction:* $\emptyset \in \mathcal{L}_{\mathrm{fin}}$ and $\mathcal{C}n(\{\emptyset\}) = \{c \in \mathcal{L} : \emptyset \subseteq c\} = \mathcal{L}$.

   *Conjunction:* Let $a, b \in \mathcal{L}$. Both conditions $(\infty \in S \Rightarrow v_0 \in S)$ and $(v_0 \in S \Rightarrow v_1 \in S)$ are preserved by intersection. If both $a, b \in \mathcal{L}_{\mathrm{cof}}$, then $\mathbb{N} \setminus (a \cap b) = (\mathbb{N} \setminus a) \cup (\mathbb{N} \setminus b)$ is finite and $\infty, v_0, v_1 \in a \cap b$, so $a \cap b \in \mathcal{L}_{\mathrm{cof}}$. Otherwise at least one of $a, b$ lies in $\mathcal{L}_{\mathrm{fin}}$, so $a \cap b$ is a finite subset of $\mathbb{N} \cup \{v_0, v_1\}$, hence $a \cap b \in \mathcal{L}_{\mathrm{fin}}$. Moreover, for any $X \subseteq \mathcal{L}$, $\bigcap(X \cup \{a, b\}) = \bigcap(X \cup \{a \cap b\})$, so $\mathcal{C}n(X, a, b) = \mathcal{C}n(X, a \wedge b)$.

   *Disjunction:* Let $a, b \in \mathcal{L}$. Both conditions $(\infty \in S \Rightarrow v_0 \in S)$ and $(v_0 \in S \Rightarrow v_1 \in S)$ are preserved by union. If both $a, b \in \mathcal{L}_{\mathrm{fin}}$, then $a \cup b$ is a finite subset of $\mathbb{N} \cup \{v_0, v_1\}$, so $a \cup b \in \mathcal{L}_{\mathrm{fin}}$. Otherwise at least one of $a, b$ lies in $\mathcal{L}_{\mathrm{cof}}$, so $\mathbb{N} \setminus (a \cup b) \subseteq (\mathbb{N} \setminus a) \cap (\mathbb{N} \setminus b)$ is finite and $\infty, v_0, v_1 \in a \cup b$, so $a \cup b \in \mathcal{L}_{\mathrm{cof}}$. For any $X \subseteq \mathcal{L}$ and $c \in \mathcal{L}$:
   $$\bigcap X \cap (a \cup b) \subseteq c \iff \bigl(\bigcap X \cap a \subseteq c \;\text{ and }\; \bigcap X \cap b \subseteq c\bigr),$$
   hence $\mathcal{C}n(X, a \vee b) = \mathcal{C}n(X, a) \cap \mathcal{C}n(X, b)$.

3. *No implication:* Suppose $a = \{v_0, v_1\} \in \mathcal{L}_{\mathrm{fin}}$ and $b = \emptyset \in \mathcal{L}_{\mathrm{fin}}$ had an implication formula $d = (a \to b) \in \mathcal{L}$. For every $n \in \mathbb{N}$, $\{n\} \in \mathcal{L}_{\mathrm{fin}}$ satisfies $a \cap \{n\} = \emptyset \subseteq b$, so $b \in \mathcal{C}n(\{n\}, a)$, hence $d \in \mathcal{C}n(\{n\})$, i.e. $n \in d$. Thus $\mathbb{N} \subseteq d$. Since $d \in \mathcal{L}$, this forces $d \in \mathcal{L}_{\mathrm{cof}}$, so $v_0 \in d$. Then $v_0 \in d \cap a$, so $b = \emptyset \notin \mathcal{C}n(\{d\}, a)$, contradicting $d \in \mathcal{C}n(\{d\})$. $\square$

*(Remark: $\mathcal{L}$ also fails property `bconimp3` of Lemma `le:basic`: for $A = \{\{v_0, v_1\}\}$ and $Y_n = \{\{n\}\}$ ($n \in \mathbb{N}$), we have $\emptyset \in \bigcap_{n \in \mathbb{N}} \mathcal{C}n(A, Y_n)$, yet $\bigcap_{n \in \mathbb{N}} \mathcal{C}n(Y_n) = \{\mathcal{U}\}$ and $v_0 \in \{v_0, v_1\} \cap \mathcal{U}$, so $\emptyset \notin \mathcal{C}n(A, \bigcap_{n \in \mathbb{N}} \mathcal{C}n(Y_n))$.)*

---

## 2. The Finitary Deductive Operation $\mathcal{F}$

Let $E := \mathrm{Even} \cup \{v_1\}$. For every $s \in \mathcal{L}$, define:
$$f(s) := \begin{cases} \{\min(s \cap \mathrm{Odd})\} & \text{if } s \cap \mathrm{Odd} \neq \emptyset, \\ s \cap E & \text{if } s \cap \mathrm{Odd} = \emptyset. \end{cases}$$

Observe that $f(s)$ is also the set of $\prec$-minimal elements of $s$ under the well-founded ranked (modular) strict partial order $\prec$ on $\mathcal{U}$ given by the rank function $r : \mathcal{U} \to \omega + 2$:
$$r(2k+1) = k \; (k \in \mathbb{N}), \qquad r(x) = \omega \; (x \in E), \qquad r(v_0) = r(\infty) = \omega + 1,$$
with $x \prec y \iff r(x) < r(y)$. Indeed, if $s \cap \mathrm{Odd} \neq \emptyset$, the minimum rank in $s$ is uniquely attained by $\min(s \cap \mathrm{Odd})$; if $s \cap \mathrm{Odd} = \emptyset$ and $s \neq \emptyset$, then $s \in \mathcal{L}_{\mathrm{fin}}$ and $s \subseteq E \cup \{v_0\}$, and the condition $(v_0 \in s \Rightarrow v_1 \in s)$ ensures $s \cap E \neq \emptyset$, so the minimum rank is $\omega$, attained precisely by $s \cap E$.

For every finite subset $A \subseteq_f \mathcal{L}$, since $\mathcal{L}$ is closed under finite intersection and $\bigcap \emptyset = \mathcal{U} \in \mathcal{L}$, we have $\bigcap A \in \mathcal{L}$. Define $\mathcal{F} : \mathcal{P}_f(\mathcal{L}) \to 2^{\mathcal{L}}$ by:
$$\mathcal{F}(A) := \mathcal{C}n(\{f(\bigcap A)\}) = \{\, c \in \mathcal{L} : f(\bigcap A) \subseteq c \,\}.$$

### Lemma 2 (Properties of $\mathcal{F}$)
1. For every $s \in \mathcal{L}$, we have $f(s) \in \mathcal{L}_{\mathrm{fin}} \subseteq \mathcal{L}$, $f(s) \subseteq s$, and $f(s) = \emptyset \iff s = \emptyset$.
2. $\mathcal{F}$ is a consistency-preserving finitary inference operation (left-absorbing, right-absorbing, and satisfying Inclusion).
3. $\mathcal{F}$ is cumulative (satisfies Finitary Cut and Finitary Cautious Monotonicity).
4. $\mathcal{F}$ satisfies Finitary Deductivity, so $\mathcal{F}$ is a **deductive** finitary inference operation.
5. *(Bonus)* $\mathcal{F}$ is also non-monotonic, distributive, and rational (satisfies Finitary Rational Monotonicity).

**Proof.**
1. If $s \cap \mathrm{Odd} \neq \emptyset$, then $f(s) = \{\min(s \cap \mathrm{Odd})\}$ is a singleton in $\mathbb{N}$, so $f(s) \in \mathcal{L}_{\mathrm{fin}}$, $\emptyset \neq f(s) \subseteq s$. If $s \cap \mathrm{Odd} = \emptyset$, then $s \notin \mathcal{L}_{\mathrm{cof}}$ (since every member of $\mathcal{L}_{\mathrm{cof}}$ contains cofinitely many odd numbers), so $s \in \mathcal{L}_{\mathrm{fin}}$. Hence $f(s) = s \cap E$ is a finite subset of $\mathrm{Even} \cup \{v_1\}$ (in particular $v_0 \notin f(s)$), so $f(s) \in \mathcal{L}_{\mathrm{fin}}$ and $f(s) \subseteq s$. If $s \neq \emptyset$, either $s$ contains some even number (which lies in $s \cap E$) or $s \subseteq \{v_0, v_1\}$, in which case $v_0 \in s \Rightarrow v_1 \in s$ forces $v_1 \in s \cap E$. Thus $f(s) = \emptyset \iff s = \emptyset$.

2. By idempotence of $\mathcal{C}n$, each $\mathcal{F}(A) = \mathcal{C}n(\{f(\bigcap A)\})$ is a theory (left-absorbing). For right-absorption, let $A, B \subseteq_f \mathcal{L}$ satisfy $\mathcal{C}n(A) = \mathcal{C}n(B)$; since $s_A := \bigcap A \in \mathcal{L}$ lies in $\mathcal{C}n(A) = \mathcal{C}n(B)$, we have $s_B := \bigcap B \subseteq s_A$, and symmetrically $s_A \subseteq s_B$, so $s_A = s_B$ and $\mathcal{F}(A) = \mathcal{F}(B)$. For Inclusion, every $a \in A$ satisfies $f(\bigcap A) \subseteq \bigcap A \subseteq a$, so $A \subseteq \mathcal{F}(A)$. Consistency-preservation follows from $\mathcal{F}(A) = \mathcal{L} \iff \emptyset \in \mathcal{F}(A) \iff f(\bigcap A) = \emptyset \iff \bigcap A = \emptyset \iff \mathcal{C}n(A) = \mathcal{L}$.

3. Let $A, B \subseteq_f \mathcal{L}$ satisfy $B \subseteq \mathcal{F}(A)$. Put $s := \bigcap A \in \mathcal{L}$ and $t := \bigcap(A \cup B) \in \mathcal{L}$. Then $f(s) \subseteq b$ for all $b \in B$, so $f(s) \subseteq s \cap \bigcap B = t \subseteq s$.
   - If $s \cap \mathrm{Odd} \neq \emptyset$, let $m = \min(s \cap \mathrm{Odd})$. Then $m \in f(s) \subseteq t \subseteq s$, so $m \in t \cap \mathrm{Odd} \subseteq s \cap \mathrm{Odd}$, whence $\min(t \cap \mathrm{Odd}) = m$ and $f(t) = \{m\} = f(s)$.
   - If $s \cap \mathrm{Odd} = \emptyset$, then $t \cap \mathrm{Odd} = \emptyset$, and $s \cap E = f(s) \subseteq t \subseteq s$ gives $t \cap E = s \cap E$, whence $f(t) = f(s)$.

   In both cases $\mathcal{F}(A, B) = \mathcal{C}n(\{f(t)\}) = \mathcal{C}n(\{f(s)\}) = \mathcal{F}(A)$.

4. Let $A, B \subseteq_f \mathcal{L}$, and put $r := \bigcap A \in \mathcal{L}$ and $t := \bigcap B \in \mathcal{L}$, so $\bigcap(A \cup B) = r \cap t$. Since $f(t) \in \mathcal{L}$ lies in $\mathcal{F}(B)$, we have $\bigcap(A \cup \mathcal{F}(B)) = r \cap \bigcap \mathcal{F}(B) = r \cap f(t)$. Hence $\mathcal{F}(A, B) \subseteq \mathcal{C}n(A, \mathcal{F}(B))$ is equivalent to $r \cap f(t) \subseteq f(r \cap t)$.
   - If $t \cap \mathrm{Odd} \neq \emptyset$, let $m = \min(t \cap \mathrm{Odd})$, so $f(t) = \{m\}$. If $m \notin r$, then $r \cap f(t) = \emptyset \subseteq f(r \cap t)$. If $m \in r$, then $m \in (r \cap t) \cap \mathrm{Odd} \subseteq t \cap \mathrm{Odd}$, so $m = \min((r \cap t) \cap \mathrm{Odd})$ and $f(r \cap t) = \{m\} = r \cap f(t)$.
   - If $t \cap \mathrm{Odd} = \emptyset$, then $(r \cap t) \cap \mathrm{Odd} = \emptyset$, so $r \cap f(t) = r \cap (t \cap E) = (r \cap t) \cap E = f(r \cap t)$.

   Thus $\mathcal{F}(A, B) \subseteq \mathcal{C}n(A, \mathcal{F}(B))$ for all $A, B \subseteq_f \mathcal{L}$.

5. *Non-monotonic:* $\{1\} \in \mathcal{F}(\{\{0, 1\}\})$ since $f(\{0, 1\}) = \{1\}$, yet $\{1\} \notin \mathcal{F}(\{\{0, 1\}, \{0\}\})$ since $f(\{0\}) = \{0\}$. *Distributive:* follows from Theorem `the:findeddist` (and directly from $f(s \cup t) \subseteq f(s) \cup f(t)$). *Rational:* if $B \subseteq_f \mathcal{L}$ is consistent with $\mathcal{F}(A)$, then $f(s) \cap t \neq \emptyset$ for $s = \bigcap A$ and $t = \bigcap(A \cup B) \subseteq s$. If $s \cap \mathrm{Odd} \neq \emptyset$, then $f(s) = \{m\} \subseteq t$, so $f(t) = \{m\} = f(s)$; if $s \cap \mathrm{Odd} = \emptyset$, then $t \cap \mathrm{Odd} = \emptyset$, so $f(t) = t \cap E \subseteq s \cap E = f(s)$. In both cases $f(t) \subseteq f(s)$, so $\mathcal{F}(A) \subseteq \mathcal{F}(A, B)$. $\square$

---

## 3. Proof That $\mathcal{F}$ Has No Deductive Extension

### Theorem
There is **no** infinitary deductive inference operation $\mathcal{C} : 2^{\mathcal{L}} \to 2^{\mathcal{L}}$ such that $\mathcal{C}(A) = \mathcal{F}(A)$ for all finite $A \subseteq_f \mathcal{L}$.

**Proof.**
Suppose for contradiction that such a deductive extension $\mathcal{C}$ exists. Define the infinite set of formulas:
$$X := \{\, \mathcal{U} \setminus \{2k+1\} : k \in \mathbb{N} \,\}.$$
For every $k \in \mathbb{N}$, we have $\mathbb{N} \setminus (\mathcal{U} \setminus \{2k+1\}) = \{2k+1\}$ (finite) and $\infty, v_0, v_1 \in \mathcal{U} \setminus \{2k+1\}$, so $X \subseteq \mathcal{L}_{\mathrm{cof}} \subseteq \mathcal{L}$. Moreover:
$$\bigcap X = \mathcal{U} \setminus \mathrm{Odd} = E \cup \{\infty, v_0\}.$$

Let $K := \bigcap \mathcal{C}(X) \subseteq \mathcal{U}$. Since $\mathcal{C}$ is left-absorbing, $\mathcal{C}(X) = \mathcal{C}n(\mathcal{C}(X)) = \{c \in \mathcal{L} : K \subseteq c\}$. By Inclusion ($X \subseteq \mathcal{C}(X)$), we have $K \subseteq \bigcap X = E \cup \{\infty, v_0\}$.

**Step 1: $v_0 \notin K$.**
Let $Z := \{\{v_0, v_1\}\} \subseteq_f \mathcal{L}_{\mathrm{fin}} \subseteq \mathcal{L}$. We compute:
$$\bigcap(Z \cup X) = \{v_0, v_1\} \cap (E \cup \{\infty, v_0\}) = \{v_0, v_1\} = \bigcap Z,$$
so $\mathcal{C}n(Z, X) = \mathcal{C}n(Z)$. Since $\mathcal{C}$ is right-absorbing and extends $\mathcal{F}$:
$$\mathcal{C}(Z, X) = \mathcal{C}(Z) = \mathcal{F}(Z) = \mathcal{C}n(\{f(\{v_0, v_1\})\}) = \mathcal{C}n(\{\{v_1\}\}).$$
In particular, $\{v_1\} \in \mathcal{C}(Z, X)$. By Deductivity of $\mathcal{C}$, we have $\{v_1\} \in \mathcal{C}n(Z, \mathcal{C}(X))$. If $v_0 \in K = \bigcap \mathcal{C}(X)$, then $v_0$ would satisfy both $Z$ (as $v_0 \in \{v_0, v_1\}$) and all of $\mathcal{C}(X)$, forcing $v_0 \in \{v_1\}$, a contradiction. Therefore $v_0 \notin K$.

**Step 2: $K$ is a finite subset of $E$.**
Since $v_0 \notin K = \bigcap \mathcal{C}(X)$, there exists $c \in \mathcal{C}(X)$ with $v_0 \notin c$. Every element of $\mathcal{L}_{\mathrm{cof}}$ contains $v_0$, so $c \in \mathcal{L}_{\mathrm{fin}}$. Hence $c$ is a finite subset of $\mathbb{N} \cup \{v_1\}$. From $K \subseteq c$ and $K \subseteq E \cup \{\infty, v_0\}$, we obtain:
$$K \subseteq (E \cup \{\infty, v_0\}) \cap (\mathbb{N} \cup \{v_1\}) = E,$$
and $K$ is finite (since $c$ is finite).

**Step 3: Contradiction via Cumulativity.**
Because $\mathrm{Even}$ is infinite and $K$ is finite, choose an even integer $2m \in \mathrm{Even} \setminus K$. Set $b := K \cup \{2m\}$ and $B := \{b\}$. Then $b$ is a finite subset of $E \subseteq \mathbb{N} \cup \{v_1\}$ with $v_0 \notin b$, so $b \in \mathcal{L}_{\mathrm{fin}} \subseteq \mathcal{L}$ and $B \subseteq_f \mathcal{L}$.

- Since $K \subseteq b$, we have $b \in \{c \in \mathcal{L} : K \subseteq c\} = \mathcal{C}(X)$, i.e. $B \subseteq \mathcal{C}(X)$. By Cumulativity of $\mathcal{C}$, $\mathcal{C}(X, B) = \mathcal{C}(X)$.
- Since $b \subseteq E \subseteq E \cup \{\infty, v_0\} = \bigcap X$, we have $\bigcap(X \cup B) = b = \bigcap B$, so $\mathcal{C}n(X, B) = \mathcal{C}n(B)$. By right-absorption of $\mathcal{C}$ and since $\mathcal{C}$ extends $\mathcal{F}$, we get $\mathcal{C}(X, B) = \mathcal{C}(B) = \mathcal{F}(B) = \mathcal{C}n(\{f(b)\})$.
- Because $b \subseteq E$, we have $b \cap \mathrm{Odd} = \emptyset$, so $f(b) = b \cap E = b$.

Combining these equalities gives $\mathcal{C}(X) = \mathcal{C}n(\{b\})$, and hence:
$$K = \bigcap \mathcal{C}(X) = \bigcap \mathcal{C}n(\{b\}) = b = K \cup \{2m\},$$
contradicting $2m \notin K$. $\square$

---

## 4. Direct Verification That $\mathcal{C}_{\mathcal{F}}$ Fails Deductivity

For completeness, we note directly that the canonical extension $\mathcal{C}_{\mathcal{F}}$ of `def:CF` (`L726–734`) fails Deductivity on the same pair $(Z, X)$:
- For any $c \in \mathcal{C}_{\mathcal{F}}(X)$, there exists $A \subseteq_f X$ such that $c \in \mathcal{F}(A, B)$ for all $B \subseteq_f \mathcal{C}n(X)$. Let $F_A \subseteq_f \mathrm{Odd}$ be the finite set of odd numbers omitted by $\bigcap A$. For each $k \in \mathbb{N}$ with $2k+1 \notin F_A$, let $B_k := \{\mathcal{U} \setminus \{2j+1 : j < k\}\} \subseteq_f \mathcal{C}n(X)$, which omits all smaller odd integers while keeping $2k+1$, so $\min(\bigcap(A \cup B_k) \cap \mathrm{Odd}) = 2k+1$. Hence $2k+1 \in f(\bigcap(A \cup B_k)) \subseteq c$ for all $2k+1 \in \mathrm{Odd} \setminus F_A$. Therefore $c \cap \mathbb{N}$ is infinite, forcing $c \in \mathcal{L}_{\mathrm{cof}}$ and hence $v_0 \in c$.
- Thus $v_0 \in \bigcap \mathcal{C}_{\mathcal{F}}(X)$, so $v_0 \in \{v_0, v_1\} \cap \bigcap \mathcal{C}_{\mathcal{F}}(X)$ and $\{v_1\} \notin \mathcal{C}n(Z, \mathcal{C}_{\mathcal{F}}(X))$.
- Yet taking $A = \{\{v_0, v_1\}\} \subseteq_f Z \cup X$, for every $B \subseteq_f \mathcal{C}n(Z, X) = \mathcal{C}n(Z)$ we have $\bigcap(A \cup B) = \{v_0, v_1\}$ and $f(\{v_0, v_1\}) = \{v_1\}$, so $\{v_1\} \in \mathcal{C}_{\mathcal{F}}(Z, X)$.

Hence $\mathcal{C}_{\mathcal{F}}(Z, X) \nsubseteq \mathcal{C}n(Z, \mathcal{C}_{\mathcal{F}}(X))$.

## 5. Verification

[verify.py](verify.py) performs an exact, zero-import, zero-float check on the finite truncation $\mathcal{U}_N = \{0, 1, \dots, 2N-1, \infty, v_0, v_1\}$ (for $N = 3$, covering all $2^{2N+2}$ finite subsets filtered by $(v_0 \in S \Rightarrow v_1 \in S)$ plus all cofinite-style sets containing $\infty, v_0, v_1$), exhaustively verifying closure under $\cup, \cap$, absence of implication, `bconimp3` failure, consistency preservation, ranked-order equivalence, Inclusion, Cumulativity, Finitary Deductivity, Distributivity, Finitary Rational Monotonicity, non-monotonicity, and Steps 1–3 of the no-extension obstruction (plus the direct $\mathcal{C}_{\mathcal{F}}$ failure witness).
