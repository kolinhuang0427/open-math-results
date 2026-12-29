# Refutation of Equational Completeness of (3.5)–(3.10) for $\operatorname{Var}(\mathfrak{Cm}\,\mathbb{N}^+)$

**Target:** `duntsch-pratt-hartmann-0911.5246-cmnplus-axioms`  
**Source:** Ivo Düntsch and Ian Pratt-Hartmann, *Complex algebras of arithmetic*, `arXiv:0911.5246v2 [cs.LO]` (1 Dec 2009; *Fundamenta Informaticae* 97(4):347–367, 2009, `doi:10.3233/FI-2009-206`), Section 3.1, p. 10: *"We do not know whether (3.5)–(3.10) are sufficient to axiomatize $\mathbf{V}$."*  
**Verdict:** **DISPROVED** (negative answer: the commutative Boolean monoid axioms `(2.6)–(2.9)` together with `(3.5)–(3.10)` do **not** axiomatize $\mathbf{V} = \operatorname{Var}(\mathfrak{Cm}\,\mathbb{N}^+)$).

---

## 1. Exact Definitions and Axioms

In the signature $\mathcal{L} = \langle \vee, \wedge, -, \bot, \top, \circ, e \rangle$ (writing $\overline{x}$ for $-x$), a **commutative Boolean monoid (CBM)** (`0911.5246v2`, §2.4, p. 5) satisfies:

- `(2.6)` $\langle A, \vee, \wedge, -, \bot, \top \rangle$ is a Boolean algebra;
- `(2.7)` $\langle A, \circ, e \rangle$ is a commutative monoid (associativity, commutativity, identity $x \circ e = x$);
- `(2.8)` $x \circ \bot = \bot$ (normality);
- `(2.9)` $x \circ (y \vee z) = (x \circ y) \vee (x \circ z)$ (additivity).

By commutativity, $\circ$ is also normal and additive (hence isotone) in its first argument. Define the abbreviations (`0911.5246v2`, pp. 5, 9):
$$c(x) := x \circ \top, \qquad g := \overline{\overline{e} \circ \overline{e}} \wedge \overline{e}, \qquad g^0 := e, \qquad g^{n+1} := g^n \circ g \quad (n \in \omega).$$
Here $\omega = \{0, 1, 2, \dots\}$. The candidate identities `(3.5)–(3.10)` (`0911.5246v2`, p. 9) are:

- `(3.5)` $e \wedge (x \circ y) = e \wedge x \wedge y$,
- `(3.6)` $c(g^{n+1}) = \overline{g^0 \vee \dots \vee g^n}$ for all $n \in \omega$,
- `(3.7)` $c[c(x) \wedge \overline{c(y)}] \wedge c[c(y) \wedge \overline{c(x)}] = \bot$,
- `(3.8)` $g \wedge (x \circ y) = [(e \wedge x) \circ (g \wedge y)] \vee [(g \wedge x) \circ (e \wedge y)]$,
- `(3.9)` $(x \wedge g^n) \circ (\overline{x} \wedge g^n) = \bot$ for all $n \in \omega$,
- `(3.10)` $c(x) = c(x \wedge \overline{x \circ \overline{e}})$.

(We also recall from `0911.5246v2`, §3.1, pp. 7–9, that $\mathbb{N}^+ = \langle \omega, +, 0 \rangle$, $\mathfrak{Cm}\,\mathbb{N}^+ = \langle 2^\omega, \cup, \cap, -, \emptyset, \omega, +, \{0\} \rangle$ with complex addition $X + Y = \{a + b : a \in X, b \in Y\}$, and $\mathbf{V} = \operatorname{Var}(\mathfrak{Cm}\,\mathbb{N}^+) = \operatorname{HSP}(\{\mathfrak{Cm}\,\mathbb{N}^+\})$.)

---

## 2. Theorem

**Theorem.** There exists a countably infinite, subdirectly irreducible commutative Boolean monoid $\mathfrak{A}$ (in fact, a subalgebra of the full complex algebra of a countable commutative, associative, unital relational structure $\langle M, R, 0 \rangle$, and without any nonzero annihilator) such that:
1. $\mathfrak{A}$ satisfies all CBM axioms `(2.6)–(2.9)` and all identities `(3.5)–(3.10)` (for every $n \in \omega$);
2. $\mathfrak{A}$ violates the $\mathcal{L}$-identity
   $$\varphi:\qquad (x \circ g) \wedge (y \circ g) = (x \wedge y) \circ g,$$
   whereas $\mathfrak{Cm}\,\mathbb{N}^+ \models \varphi$ and hence $\mathbf{V} \models \varphi$.

Consequently, $\mathfrak{A} \notin \mathbf{V}$, so `(2.6)–(2.9)` together with `(3.5)–(3.10)` do **not** axiomatize $\mathbf{V}$.

*(Remark: By Theorem 3.12(iii) of `0911.5246v2`, every finite subdirectly irreducible CBM satisfying `(3.5)–(3.10)` is isomorphic to some $\mathfrak{B}_n \in \mathbf{V}$, so any counterexample must be infinite; $\mathfrak{A}$ is a minimal-style infinite subdirectly irreducible counterexample whose Boolean reduct is isomorphic to $\mathrm{FC}(\omega) \times \mathcal{P}(\{0,1,2\})$.)*

---

## 3. Construction

### 3.1. The relational structure $\langle M, R, 0 \rangle$

Let $Z := \{k' : k \in \mathbb{Z},\, k \le 2\}$ be a disjoint copy of the integers $\le 2$, and set $M := \omega \sqcup Z$. Define a set-valued binary operation $\star : M \times M \to \mathcal{P}(M)$ (equivalently, the ternary relation $R(z, u, v) \iff z \in u \star v$) by:
1. For $a, b \in \omega$: $a \star b := \{a + b\}$.
2. For $a \in \omega$ and $k' \in Z$:
   $$a \star k' = k' \star a := \begin{cases} \{k'\}, & \text{if } a = 0, \\ \{m' \in Z : k + a \le m \le 2\}, & \text{if } a \ge 1 \end{cases}$$
   (which is $\emptyset$ when $a \ge 1$ and $k + a > 2$).
3. For $j', k' \in Z$: $j' \star k' := \emptyset$.

For subsets $X, Y \subseteq M$, define the complex operation $X \circ Y := \bigcup_{u \in X,\, v \in Y} (u \star v) = \{z \in M : \exists u \in X\, \exists v \in Y\, R(z, u, v)\}$, with constant $e := \{0\}$.

**Lemma 1.** The full complex algebra $\mathfrak{C} := \mathfrak{Cm}\langle M, R, 0 \rangle = \langle 2^M, \cup, \cap, -, \emptyset, M, \circ, \{0\} \rangle$ is a commutative Boolean monoid satisfying `(2.6)–(2.9)`, `(3.5)`, and `(3.8)`.

*Proof.* Clearly $\langle 2^M, \cup, \cap, -, \emptyset, M \rangle$ is a Boolean algebra (`(2.6)`). Normality $X \circ \emptyset = \emptyset$ (`(2.8)`) and additivity $X \circ (Y \cup Z) = (X \circ Y) \cup (X \circ Z)$ (`(2.9)`) hold directly from the existential definition of $\circ$. Commutativity $X \circ Y = Y \circ X$ holds because $u \star v = v \star u$ for all $u, v \in M$. The identity law $X \circ \{0\} = X$ holds because $u \star 0 = \{u\}$ for all $u \in M$ (both for $u \in \omega$ and for $u = k' \in Z$).

For associativity $(X \circ Y) \circ W = X \circ (Y \circ W)$, by complete additivity of $\circ$ in both arguments it suffices to verify $(\{u\} \circ \{v\}) \circ \{w\} = \{u\} \circ (\{v\} \circ \{w\})$ for all triples $(u, v, w) \in M^3$:
- *All three in $\omega$:* Both sides equal $\{u + v + w\}$.
- *Exactly two in $\omega$ and one in $Z$:* First consider $(a, b, k')$ with $a, b \in \omega$ and $k' \in Z$. The left-hand side is $\{a + b\} \circ \{k'\} = (a + b) \star k'$, while the right-hand side is $\{a\} \circ (b \star k')$.
  - If $a = 0$, both sides equal $b \star k'$ (since $0 \star z = \{z\}$ for all $z \in M$).
  - If $b = 0$, both sides equal $a \star k'$ (since $0 \star k' = \{k'\}$).
  - If $a \ge 1$ and $b \ge 1$, then $a + b \ge 2 \ge 1$, so the left-hand side is $\{r' \in Z : k + a + b \le r \le 2\}$. For the right-hand side, $r' \in \{a\} \circ (b \star k')$ holds iff there exists $m \in \mathbb{Z}$ with $k + b \le m \le 2$ and $m + a \le r \le 2$ (and no element of $\omega$ lies in either side). If such $m$ exists, then $k + a + b \le m + a \le r \le 2$. Conversely, if $k + a + b \le r \le 2$, set $m := k + b$; since $a \ge 1$, we have $k + b \le m \le r - a < r \le 2$ and $m + a = k + a + b \le r \le 2$, so $m' \in b \star k'$ and $r' \in a \star m'$. Thus both sides agree (including when both are $\emptyset$, i.e. $k + a + b > 2$).
  - For $(a, k', b)$ with $a, b \in \omega$, $k' \in Z$: by commutativity and the preceding case, $(\{a\} \circ \{k'\}) \circ \{b\} = \{b\} \circ (\{a\} \circ \{k'\}) = (a + b) \star k' = \{a\} \circ (\{b\} \circ \{k'\}) = \{a\} \circ (\{k'\} \circ \{b\})$.
  - For $(k', a, b)$: by commutativity and the first case, $(\{k'\} \circ \{a\}) \circ \{b\} = (\{a\} \circ \{k'\}) \circ \{b\} = (a + b) \star k' = \{k'\} \circ \{a + b\} = \{k'\} \circ (\{a\} \circ \{b\})$.
- *At least two elements in $Z$:* Note that $Z \star Z = \emptyset$ and $\omega \star Z \subseteq Z$. In $(\{u\} \circ \{v\}) \circ \{w\}$, either $u, v \in Z$ (so $\{u\} \circ \{v\} = \emptyset$, yielding $\emptyset$) or $w \in Z$ and one of $u, v$ is in $Z$ (so $\{u\} \circ \{v\} \subseteq Z$, hence $(\{u\} \circ \{v\}) \circ \{w\} \subseteq Z \circ Z = \emptyset$). Symmetrically, $\{u\} \circ (\{v\} \circ \{w\}) = \emptyset$.

Thus $\mathfrak{C}$ satisfies `(2.7)` and is a CBM.

For `(3.5)`, observe from rules 1–3 that $0 \in u \star v \iff (u = 0 \text{ and } v = 0)$ (since $Z \star M \subseteq Z$ and $a + b = 0$ in $\omega$ iff $a = b = 0$). Hence for all $X, Y \subseteq M$, $0 \in X \circ Y \iff (0 \in X \text{ and } 0 \in Y)$, which is $e \wedge (X \circ Y) = e \wedge X \wedge Y$.

For `(3.8)`, we first identify $g$ and $g^n$ in $\mathfrak{C}$:
- $\overline{e} = \omega_{\ge 1} \cup Z$, where $\omega_{\ge n} := \{k \in \omega : k \ge n\}$.
- Compute $\overline{e} \circ \overline{e}$: its intersection with $\omega$ is $\omega_{\ge 1} + \omega_{\ge 1} = \omega_{\ge 2}$. For any $m' \in Z$, setting $k := m - 1 \le 1 < 2$ gives $k' \in Z \subseteq \overline{e}$ and $1 \in \omega_{\ge 1} \subseteq \overline{e}$ with $m' \in 1 \star k'$, so $Z \subseteq \overline{e} \circ \overline{e}$. Thus $\overline{e} \circ \overline{e} = \omega_{\ge 2} \cup Z$.
- Therefore $\overline{\overline{e} \circ \overline{e}} = \{0, 1\}$, and $g = \overline{\overline{e} \circ \overline{e}} \wedge \overline{e} = \{1\}$.
- By induction on $n \in \omega$, $g^n = \{n\}$ (base: $g^0 = e = \{0\}$; step: $g^{n+1} = \{n\} \circ \{1\} = \{n + 1\}$).

Now from rules 1–3, $1 \in u \star v \iff (u, v) \in \{(0, 1), (1, 0)\}$ (since $Z \star M \subseteq Z$ and $a + b = 1$ in $\omega$ iff $\{a, b\} = \{0, 1\}$). Thus for all $X, Y \subseteq M$,
$$\{1\} \cap (X \circ Y) = [(\{0\} \cap X) \circ (\{1\} \cap Y)] \cup [(\{1\} \cap X) \circ (\{0\} \cap Y)],$$
which is `(3.8)`. $\square$

### 3.2. The subalgebra $\mathfrak{A} \le \mathfrak{C}$

Let $\mathrm{FC}(\omega)$ denote the Boolean algebra of all finite or cofinite subsets of $\omega$, and let $Z_{<0} := \{k' \in Z : k < 0\}$ and $Z_{\ge 0} := \{0', 1', 2'\}$, so $M = \omega \sqcup Z_{<0} \sqcup Z_{\ge 0}$. Define the injective map $\iota : \mathrm{FC}(\omega) \times \mathcal{P}(\{0, 1, 2\}) \to 2^M$ by
$$\iota(A, B) := A \cup \{k' : k \in B\} \cup \begin{cases} Z_{<0}, & \text{if } A \text{ is cofinite in } \omega, \\ \emptyset, & \text{if } A \text{ is finite in } \omega, \end{cases}$$
and let $A_{\mathrm{univ}} := \operatorname{im}(\iota) \subseteq 2^M$.

**Lemma 2.** $A_{\mathrm{univ}}$ is the universe of a subalgebra $\mathfrak{A}$ of $\mathfrak{C}$ (hence $\mathfrak{A}$ is a CBM satisfying `(2.6)–(2.9)`, `(3.5)`, and `(3.8)`).

*Proof.*
- *Constants:* $\emptyset = \iota(\emptyset, \emptyset)$, $M = \iota(\omega, \{0, 1, 2\})$, and $e = \{0\} = \iota(\{0\}, \emptyset)$ all lie in $A_{\mathrm{univ}}$.
- *Complement:* For any $(A, B) \in \mathrm{FC}(\omega) \times \mathcal{P}(\{0, 1, 2\})$, the set $\omega \setminus A$ belongs to $\mathrm{FC}(\omega)$ and is cofinite iff $A$ is finite. Since $\omega, Z_{\ge 0}, Z_{<0}$ partition $M$, we have $M \setminus \iota(A, B) = \iota(\omega \setminus A, \{0, 1, 2\} \setminus B) \in A_{\mathrm{univ}}$.
- *Union and intersection:* For $(A_1, B_1), (A_2, B_2)$, the union $A_1 \cup A_2$ belongs to $\mathrm{FC}(\omega)$ and is cofinite iff at least one of $A_1, A_2$ is cofinite. Hence $\iota(A_1, B_1) \cup \iota(A_2, B_2) = \iota(A_1 \cup A_2, B_1 \cup B_2) \in A_{\mathrm{univ}}$. Closure under $\cap$ follows by De Morgan's law (equivalently, $\iota(A_1, B_1) \cap \iota(A_2, B_2) = \iota(A_1 \cap A_2, B_1 \cap B_2)$).
- *Closure under $\circ$:* Let $X = \iota(A_1, B_1) = A_1 \cup P_1 \cup T_1$ and $Y = \iota(A_2, B_2) = A_2 \cup P_2 \cup T_2$, where $P_i := \{k' : k \in B_i\} \subseteq Z_{\ge 0}$ and $T_i := Z_{<0}$ if $A_i$ is cofinite, else $\emptyset$. Expanding $X \circ Y$ by distributivity, all products $P_1 \circ P_2, P_1 \circ T_2, T_1 \circ P_2, T_1 \circ T_2$ are $\emptyset$ (rule 3), leaving
  $$X \circ Y = (A_1 \circ A_2) \cup (P_1 \circ A_2) \cup (A_1 \circ P_2) \cup (T_1 \circ A_2) \cup (A_1 \circ T_2).$$
  Let $A_{\mathrm{out}} := A_1 + A_2 = A_1 \circ A_2 \subseteq \omega$. Check membership in $\mathrm{FC}(\omega)$: if either $A_i = \emptyset$, then $A_{\mathrm{out}} = \emptyset$ (finite); if both are finite, then $A_{\mathrm{out}}$ is finite; if at least one is cofinite and both are nonempty—say $A_1 \supseteq \omega_{\ge N}$ and $a_2 \in A_2$—then $A_{\mathrm{out}} \supseteq \omega_{\ge N + a_2}$ (cofinite). Thus $A_{\mathrm{out}} \in \mathrm{FC}(\omega)$, and $A_{\mathrm{out}}$ is cofinite iff $(A_1 \text{ cofinite} \land A_2 \neq \emptyset) \lor (A_2 \text{ cofinite} \land A_1 \neq \emptyset)$.

  Next, inspect each remaining term:
  - For any $B \subseteq \{0, 1, 2\}$ and $A \subseteq \omega$, $\{k' : k \in B\} \circ A \subseteq Z_{\ge 0}$: specifically, $\{k' : k \in B\} \circ A = \{m' : m \in \operatorname{sh}(B, A)\}$, where $\operatorname{sh}(B, A) := \emptyset$ if $B = \emptyset$ or $A = \emptyset$, and otherwise
    $$\operatorname{sh}(B, A) := \bigl(B \text{ if } 0 \in A \text{ else } \emptyset\bigr) \cup \bigl(\{m \in \{0,1,2\} : m \ge \min B + \min(A \setminus \{0\})\} \text{ if } A \setminus \{0\} \neq \emptyset \text{ else } \emptyset\bigr).$$
    Indeed, for $k \in B$ and $a \in A \setminus \{0\}$, $m' \in k' \star a \iff k + a \le m \le 2$; if such $k, a$ exist then $m \ge \min B + \min(A \setminus \{0\})$, and conversely taking $k = \min B$ and $a = \min(A \setminus \{0\})$ realizes every $m \in \{0, 1, 2\}$ with $m \ge \min B + \min(A \setminus \{0\})$.
  - For $T_1 \circ A_2$: if $A_1$ is finite or $A_2 = \emptyset$, then $T_1 \circ A_2 = \emptyset$. If $A_1$ is cofinite and $A_2 = \{0\}$, then $T_1 \circ A_2 = Z_{<0}$. If $A_1$ is cofinite and $A_2 \setminus \{0\} \neq \emptyset$, pick $p \in A_2 \setminus \{0\}$ ($p \ge 1$); then for every $m \le 2$, taking $k := \min(-1, m - p) \le -1$ gives $k' \in Z_{<0} = T_1$ and $k + p \le m \le 2$, so $m' \in k' \star p$. Hence $T_1 \circ A_2 = Z = Z_{<0} \cup Z_{\ge 0}$. The term $A_1 \circ T_2$ is symmetric.

  Setting $B_{\mathrm{tail}} := \{0, 1, 2\}$ if $(A_1 \text{ cofinite} \land A_2 \setminus \{0\} \neq \emptyset) \lor (A_2 \text{ cofinite} \land A_1 \setminus \{0\} \neq \emptyset)$, and $\emptyset$ otherwise, and $B_{\mathrm{out}} := \operatorname{sh}(B_1, A_2) \cup \operatorname{sh}(B_2, A_1) \cup B_{\mathrm{tail}} \subseteq \{0, 1, 2\}$, we see:
  - $(X \circ Y) \cap \omega = A_{\mathrm{out}}$;
  - $(X \circ Y) \cap Z_{\ge 0} = \{k' : k \in B_{\mathrm{out}}\}$;
  - $(X \circ Y) \cap Z_{<0} = Z_{<0}$ iff $(A_1 \text{ cofinite} \land A_2 \neq \emptyset) \lor (A_2 \text{ cofinite} \land A_1 \neq \emptyset)$, which is iff $A_{\mathrm{out}}$ is cofinite (and otherwise $\emptyset$).

  Therefore $X \circ Y = \iota(A_{\mathrm{out}}, B_{\mathrm{out}}) \in A_{\mathrm{univ}}$.

Since $\mathfrak{A}$ is a subalgebra of $\mathfrak{C}$, it inherits the identities `(2.6)–(2.9)`, `(3.5)`, and `(3.8)`, as well as the values $g = \{1\} = \iota(\{1\}, \emptyset)$ and $g^n = \{n\} = \iota(\{n\}, \emptyset)$ for all $n \in \omega$. $\square$

---

## 4. Verification of `(3.6)`, `(3.7)`, `(3.9)`, `(3.10)`, and Subdirect Irreducibility

**Lemma 3 (Closed form of $c$ and subdirect irreducibility).** For every $X = \iota(A, B) \in \mathfrak{A}$:
$$c(X) = X \circ M = \begin{cases} \iota(\emptyset, \emptyset) = \emptyset, & \text{if } A = \emptyset \text{ and } B = \emptyset, \\ \iota(\emptyset, \{m, \dots, 2\}) = \{r' \in Z : m \le r \le 2\}, & \text{if } A = \emptyset \text{ and } B \neq \emptyset,\ m = \min B, \\ \iota(\omega_{\ge n}, \{0, 1, 2\}) = \omega_{\ge n} \cup Z, & \text{if } A \neq \emptyset,\ n = \min A. \end{cases}$$
In particular, $\mathfrak{A}$ is subdirectly irreducible with smallest nonzero congruence element $d := \iota(\emptyset, \{2\}) = \{2'\}$, and $\mathfrak{A}$ has no nonzero annihilator.

*Proof.* Apply the formula for $\iota(A, B) \circ \iota(\omega, \{0, 1, 2\})$ from Lemma 2 (noting $\omega$ is cofinite and $\omega \setminus \{0\} \neq \emptyset$):
- If $A = \emptyset, B = \emptyset$: $c(\emptyset) = \emptyset$.
- If $A = \emptyset, B \neq \emptyset$ with $m = \min B \in \{0, 1, 2\}$: $A_{\mathrm{out}} = \emptyset + \omega = \emptyset$ (finite), $B_{\mathrm{tail}} = \emptyset$ (since $A = \emptyset$ and $A$ is finite), $\operatorname{sh}(\{0,1,2\}, \emptyset) = \emptyset$, and $\operatorname{sh}(B, \omega) = B \cup \{r \in \{0,1,2\} : r \ge m + 1\} = \{m, \dots, 2\}$. Thus $c(X) = \iota(\emptyset, \{m, \dots, 2\}) = \{r' \in Z : m \le r \le 2\}$.
- If $A \neq \emptyset$ with $n = \min A \in \omega$: $A_{\mathrm{out}} = A + \omega = \omega_{\ge n}$ (cofinite), and since $\omega$ is cofinite and $A \neq \emptyset$, check $B_{\mathrm{out}}$: if $A \setminus \{0\} \neq \emptyset$ then $B_{\mathrm{tail}} = \{0, 1, 2\}$; if $A = \{0\}$ then $0 \in A$ so $\operatorname{sh}(\{0, 1, 2\}, A) = \{0, 1, 2\}$. In either case $B_{\mathrm{out}} = \{0, 1, 2\}$, so $c(X) = \iota(\omega_{\ge n}, \{0, 1, 2\}) = \omega_{\ge n} \cup Z$.

For every nonzero $X \in \mathfrak{A}$, $c(X)$ is either $\{r' \in Z : m \le r \le 2\}$ (for some $m \le 2$) or $\omega_{\ge n} \cup Z$ (for some $n \in \omega$), so $d = \{2'\} \subseteq c(X)$. Also $c(d) = d$. By Lemma 2.1 of `0911.5246v2`, every nontrivial congruence ideal of $\mathfrak{A}$ contains $c(X)$ for some $X \neq \bot$, hence contains $d$; thus $\{\bot, d\}$ is the smallest nontrivial congruence ideal, so $\mathfrak{A}$ is subdirectly irreducible. Finally, $\mathfrak{A}$ has no nonzero annihilator: if $z \in \mathfrak{A} \setminus \{\bot\}$ satisfied $x \circ z = z$ for all $x \neq \bot$, then in particular $g \circ z = z$, so $z \subseteq z \circ \overline{e}$, whence $z \wedge \overline{z \circ \overline{e}} = \bot$ and `(3.10)` (proved below) gives $c(z) = \bot$, forcing $z = \bot$ (since $z = z \circ e \subseteq z \circ \top = c(z)$), a contradiction. (Specifically, $g \circ d = \{1\} \circ \{2'\} = \emptyset \neq d$.) $\square$

**Lemma 4.** $\mathfrak{A}$ satisfies `(3.6)`, `(3.7)`, `(3.9)`, and `(3.10)`.

*Proof.*
- **`(3.6)`:** For any $n \in \omega$, we have $g^k = \{k\}$ for all $k \in \omega$, so $g^0 \vee \dots \vee g^n = \{0, \dots, n\}$ and $\overline{g^0 \vee \dots \vee g^n} = M \setminus \{0, \dots, n\} = \omega_{\ge n+1} \cup Z$. By Lemma 3 applied to $g^{n+1} = \iota(\{n+1\}, \emptyset)$, $c(g^{n+1}) = \omega_{\ge n+1} \cup Z = \overline{g^0 \vee \dots \vee g^n}$.
- **`(3.7)`:** By Lemma 3, the image $\{c(X) : X \in \mathfrak{A}\}$ is totally ordered by inclusion:
  $$\emptyset \subsetneq \{2'\} \subsetneq \{1', 2'\} \subsetneq \{0', 1', 2'\} \subsetneq \dots \subsetneq \omega_{\ge 2} \cup Z \subsetneq \omega_{\ge 1} \cup Z \subsetneq \omega_{\ge 0} \cup Z = M.$$
  Hence for all $X, Y \in \mathfrak{A}$, either $c(X) \subseteq c(Y)$ (giving $c(X) \wedge \overline{c(Y)} = \emptyset$) or $c(Y) \subseteq c(X)$ (giving $c(Y) \wedge \overline{c(X)} = \emptyset$). Since $c(\emptyset) = \emptyset$, we get $c[c(X) \wedge \overline{c(Y)}] \wedge c[c(Y) \wedge \overline{c(X)}] = \emptyset = \bot$.
- **`(3.9)`:** For every $n \in \omega$, $g^n = \{n\}$ is a singleton subset of $M$. Thus for any $X \in \mathfrak{A}$, either $n \notin X$ (so $X \wedge g^n = \emptyset$) or $n \in X$ (so $\overline{X} \wedge g^n = \emptyset$). By normality (`(2.8)`), $(X \wedge g^n) \circ (\overline{X} \wedge g^n) = \emptyset = \bot$.
- **`(3.10)`:** Let $X = \iota(A, B) \in \mathfrak{A}$. Since $X \wedge \overline{X \circ \overline{e}} \subseteq X$, monotonicity of $c$ gives $c(X \wedge \overline{X \circ \overline{e}}) \subseteq c(X)$. For the reverse inclusion:
  - *Case 1: $A = \emptyset$ and $B = \emptyset$.* Then $X = \emptyset$ and both sides are $\emptyset$.
  - *Case 2: $A = \emptyset$ and $B \neq \emptyset$.* Let $m := \min B \in \{0, 1, 2\}$. Then $X = \{k' : k \in B\}$ and $\overline{e} = \omega_{\ge 1} \cup Z$. By rules 2–3, for any $k \in B$ and $u \in \overline{e}$, if $u \in Z$ then $k' \star u = \emptyset$, and if $u \in \omega_{\ge 1}$ then $k' \star u = \{r' \in Z : k + u \le r \le 2\} \subseteq \{r' \in Z : m + 1 \le r \le 2\}$. Therefore $m' \notin X \circ \overline{e}$. Since $m' \in X$, we have $\{m'\} \subseteq X \wedge \overline{X \circ \overline{e}}$. By Lemma 3 (applied to $\{m'\} = \iota(\emptyset, \{m\})$ and to $X$), $c(X) = \{r' \in Z : m \le r \le 2\} = c(\{m'\}) \subseteq c(X \wedge \overline{X \circ \overline{e}})$.
  - *Case 3: $A \neq \emptyset$.* Let $n := \min A \in \omega$. By rules 1–3, an element of $\omega$ lies in $u \star v$ only if both $u, v \in \omega$ and $u + v$ equals that element. Hence $(X \circ \overline{e}) \cap \omega = A + \omega_{\ge 1} \subseteq \omega_{\ge n+1}$, so $n \notin X \circ \overline{e}$. Since $n \in A \subseteq X$, we have $\{n\} \subseteq X \wedge \overline{X \circ \overline{e}}$. By Lemma 3 (applied to $\{n\} = \iota(\{n\}, \emptyset)$ and to $X$), $c(X) = \omega_{\ge n} \cup Z = c(\{n\}) \subseteq c(X \wedge \overline{X \circ \overline{e}})$.

  In all three cases, $c(X) = c(X \wedge \overline{X \circ \overline{e}})$. $\square$

*(Remark: Note that $\mathfrak{A}$ is countably infinite, has $e = \{0\}$ as an atom, and has linearly ordered congruence elements of order type $1 + 3 + \omega^*$, so conclusions (i) and (ii) of Theorem 3.12 and Theorem 3.14 of `0911.5246v2` also hold in $\mathfrak{A}$; only the finiteness hypothesis of Theorem 3.12(iii) fails.)*

---

## 5. Separation from $\mathbf{V} = \operatorname{Var}(\mathfrak{Cm}\,\mathbb{N}^+)$

Consider the $\mathcal{L}$-identity
$$\varphi:\qquad (x \circ g) \wedge (y \circ g) = (x \wedge y) \circ g,$$
where $g = \overline{\overline{e} \circ \overline{e}} \wedge \overline{e}$.

1. **$\varphi$ holds in $\mathbf{V}$:** In $\mathfrak{Cm}\,\mathbb{N}^+$, $g$ evaluates to $\{1\}$. For any $X, Y \subseteq \omega$ and any $m \in \omega$,
   $$m \in (X + \{1\}) \cap (Y + \{1\}) \iff (m \ge 1 \text{ and } m - 1 \in X \text{ and } m - 1 \in Y) \iff m \in (X \cap Y) + \{1\}.$$
   Hence $\mathfrak{Cm}\,\mathbb{N}^+ \models \varphi$. Since $\mathbf{V} = \operatorname{Var}(\mathfrak{Cm}\,\mathbb{N}^+)$ is the class of all algebras satisfying the equational theory of $\mathfrak{Cm}\,\mathbb{N}^+$, every member of $\mathbf{V}$ satisfies $\varphi$.

2. **$\varphi$ fails in $\mathfrak{A}$:** Choose $x := \iota(\emptyset, \{0\}) = \{0'\} \in \mathfrak{A}$ and $y := \iota(\emptyset, \{1\}) = \{1'\} \in \mathfrak{A}$. Then:
   - $x \wedge y = \iota(\emptyset, \emptyset) = \emptyset$, so $(x \wedge y) \circ g = \emptyset \circ \{1\} = \emptyset$;
   - $x \circ g = \{0'\} \circ \{1\} = 0' \star 1 = \{1', 2'\} = \iota(\emptyset, \{1, 2\})$;
   - $y \circ g = \{1'\} \circ \{1\} = 1' \star 1 = \{2'\} = \iota(\emptyset, \{2\})$;
   - $(x \circ g) \wedge (y \circ g) = \{1', 2'\} \cap \{2'\} = \{2'\} = \iota(\emptyset, \{2\}) \neq \emptyset = (x \wedge y) \circ g$.

Therefore $\mathfrak{A} \not\models \varphi$, hence $\mathfrak{A} \notin \mathbf{V}$. Combined with Lemmas 1–4, this proves that the CBM axioms `(2.6)–(2.9)` together with `(3.5)–(3.10)` are **not** sufficient to axiomatize $\mathbf{V} = \operatorname{Var}(\mathfrak{Cm}\,\mathbb{N}^+)$. $\blacksquare$

---

## 6. Computational Verification

[verify.py](file:///Users/kolin/Documents/open-math/targets/duntsch-pratt-hartmann-0911.5246-cmnplus-axioms/verify.py) (pure-integer, zero-float, AST-audited with `imports == {'ast', 'sys'}`, no `/`, `//`, `%`, `**`, shifts, or bitwise operators) independently checks:
1. Exact symbolic arithmetic of $\mathfrak{A} = \iota(\mathrm{FC}(\omega) \times \mathcal{P}(\{0, 1, 2\}))$ across a 104-element pool spanning empty, finite, gap, and cofinite regimes (all 10,816 pairs for Boolean laws, commutativity, `(3.5)`, `(3.7)`, `(3.8)`; all 5,832 triples of an 18-element diverse slice for Boolean associativity/distributivity, monoid associativity, and additivity; $g^n = \iota(\{n\}, \emptyset)$ for $0 \le n \le 8$; `(3.6)` for $0 \le n \le 7$; `(3.9)` for $0 \le n \le 8$; `(3.10)` and closed form of $c$ on all 104 elements; subdirect irreducibility bound $d \le c(x)$ and $g \circ d = \bot \neq d$; exact witness refuting $\varphi$).
2. The ternary relation $R$ directly on the bounded window $M_5 = \{0, \dots, 5\} \sqcup \{(-5)', \dots, 2'\}$ (14 elements, 2,224 exact associativity triples, commutativity, unit, `(3.5)` and `(3.8)` atom conditions, window agreement of $\iota(x) \circ \iota(y)$ with the symbolic product, and direct witness check for $\varphi$).
3. Exhaustive verification of `(3.5)–(3.10)` and $\varphi$ on all pairs in $\mathfrak{B}_n$ for $n = 0, 1, 2, 3, 4$ ($4 + 16 + 64 + 256 + 1024 = 1364$ pairs).

Execution under `.venv/bin/python -B -W error -u targets/duntsch-pratt-hartmann-0911.5246-cmnplus-axioms/verify.py` exits `0` with:
```text
A_POOL=104 TRI_POOL=18 M_WIN=14 R_TRI=2224 BN=[(0, 2, 4), (1, 4, 16), (2, 8, 64), (3, 16, 256), (4, 32, 1024)]
ALL_CHECKS_PASSED
```
