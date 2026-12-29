# Counterexample to Lehmann's Theorem 7 (`the:conser`) and Section 11 Open Problem

## Statement of Result

**Theorem (Disproof).** Let $P = \{p_0, p_1, p_2\} \sqcup R$ be **any** set of atomic propositions with $R \neq \emptyset$ (in particular, finite $|P| = 4$ with $R = \{p_3\}$, as well as any infinite $P$ with $R$ infinite). Let $\mathcal{L}$ be the propositional calculus over $P$ (or even just the closure of $P$ under binary $\vee$).

Define $\mathcal{C} : 2^P \to 2^P$ by:
$$
\mathcal{C}(A) = \begin{cases}
R & \text{if } A \subseteq R \text{ (including } A = \emptyset\text{)}, \\
\{p_0, p_1\} & \text{if } A = \{p_0\} \text{ or } A = \{p_0, p_1\}, \\
\{p_1, p_2\} & \text{if } A = \{p_1\} \text{ or } A = \{p_1, p_2\}, \\
\{p_0, p_2\} & \text{if } A = \{p_2\} \text{ or } A = \{p_0, p_2\}, \\
P & \text{otherwise (i.e., either } (A \cap \{p_0,p_1,p_2\} \neq \emptyset \text{ and } A \cap R \neq \emptyset) \text{ or } \{p_0,p_1,p_2\} \subseteq A\text{)}.
\end{cases}
$$

Then:
1. $\mathcal{C}$ satisfies **Inclusion**, **Idempotence**, **Cautious Monotonicity**, **Conditional Monotonicity**, and **Threshold Monotonicity**.
2. $\mathcal{C}$ satisfies **Weak Compactness** ($\mathcal{C}(A) = P \implies \exists$ finite $B \subseteq A$ with $\mathcal{C}(B) = P$), with finite witness size at most $3$. Moreover, $\mathcal{C}(\emptyset) = R \neq P$ and $\mathcal{C}(\{x\}) \neq P$ for every $x \in P$.
3. There exists **no** operation $\mathcal{C}' : 2^{\mathcal{L}} \to 2^{\mathcal{L}}$ satisfying Inclusion, Idempotence, Cautious Monotonicity, `eq:orleftintro` ($\mathcal{C}'(A,a) \cap \mathcal{C}'(A,b) \subseteq \mathcal{C}'(A, a \vee b)$), and `eq:orrightintro` ($a \in \mathcal{C}'(A) \implies a \vee b \in \mathcal{C}'(A)$ and $b \in \mathcal{C}'(A) \implies a \vee b \in \mathcal{C}'(A)$) such that $\mathcal{C}(A) = P \cap \mathcal{C}'(A)$ for all $A \subseteq P$.

Hence:
- **Theorem 7 (`the:conser`, `cs_0202018.src:L2032–2047`) is FALSE** (take $R = \{p_3\}$, so $|P| = 4$ is finite).
- **Part 1 of the Section 11 open problem (`L2417–2420`) is answered NO** (take any infinite $R$).
- **Part 2 of the Section 11 open problem (`L2418–2420`, assuming Weak Compactness) is answered NO** (since $\mathcal{C}$ is already weakly compact for every infinite $R$).

---

## Proof of (1): Choice-Function Representation (and Direct Verification)

Let $\mathcal{M} = \{a, b, c, d\}$ be a 4-element set of models with satisfaction relation $\models \subseteq \mathcal{M} \times P$ defined by the sets of satisfied atoms:
$$
\overline{\{a\}} = \{p_0, p_2\}, \qquad
\overline{\{b\}} = \{p_0, p_1\}, \qquad
\overline{\{c\}} = \{p_1, p_2\}, \qquad
\overline{\{d\}} = R.
$$

For every $A \subseteq P$, compute $\widehat{A} = \{m \in \mathcal{M} : A \subseteq \overline{\{m\}}\}$:
- If $A \subseteq R$: since $R \neq \emptyset$, if $A = \emptyset$ then $\widehat{A} = \mathcal{M}$; if $A \neq \emptyset$ then no $a,b,c$ satisfies any atom of $R$, so $\widehat{A} = \{d\}$.
- If $A = \{p_0\}$ or $\{p_0, p_1\}$: $\widehat{\{p_0\}} = \{a, b\}$ and $\widehat{\{p_0, p_1\}} = \{b\}$.
- If $A = \{p_1\}$ or $\{p_1, p_2\}$: $\widehat{\{p_1\}} = \{b, c\}$ and $\widehat{\{p_1, p_2\}} = \{c\}$.
- If $A = \{p_2\}$ or $\{p_0, p_2\}$: $\widehat{\{p_2\}} = \{a, c\}$ and $\widehat{\{p_0, p_2\}} = \{a\}$.
- Otherwise: either $A$ contains an atom of $\{p_0, p_1, p_2\}$ and an atom of $R$ (no model satisfies both), or $\{p_0, p_1, p_2\} \subseteq A$ (no model satisfies all three), so $\widehat{A} = \emptyset$.

Thus the family of definable sets is independent of $|R|$ and has exactly 9 members:
$$
D_{\mathcal{M}} = \{\emptyset, \{a\}, \{b\}, \{c\}, \{d\}, \{a, b\}, \{b, c\}, \{a, c\}, \mathcal{M}\}.
$$

Define $f_0 : D_{\mathcal{M}} \to D_{\mathcal{M}}$ by:
$$
f_0(\mathcal{M}) = \{d\}, \quad
f_0(\{a, b\}) = \{b\}, \quad
f_0(\{b, c\}) = \{c\}, \quad
f_0(\{a, c\}) = \{a\}, \quad
f_0(X) = X \text{ for } X \in \{\emptyset, \{a\}, \{b\}, \{c\}, \{d\}\}.
$$

We verify all four conditions of Theorem 4 (`the:main`, `L1224–1241`):
- **Definability Preservation:** Every value $f_0(X)$ belongs to $\{\emptyset, \{a\}, \{b\}, \{c\}, \{d\}\} \subseteq D_{\mathcal{M}}$.
- **Contraction ($f_0(X) \subseteq X$):** Immediate for every $X \in D_{\mathcal{M}}$.
- **Coherence ($X \subseteq Y \implies X \cap f_0(Y) \subseteq f_0(X)$):** Automatic if $X = Y$; if $f_0(Y) = Y$, then $Y$ is $\emptyset$ or a singleton, so any proper subset $X \subsetneq Y$ is $\emptyset$, giving $X \cap Y = \emptyset \subseteq f_0(\emptyset)$. For the four remaining sets $Y$, $f_0(Y) = \{m_Y\}$ is a singleton:
  - $Y = \mathcal{M}$: $f_0(\mathcal{M}) = \{d\}$. The only $X \in D_{\mathcal{M}}$ with $d \in X$ and $X \subsetneq \mathcal{M}$ is $X = \{d\}$, and $f_0(\{d\}) = \{d\}$.
  - $Y = \{a, b\}$: $f_0(Y) = \{b\}$. The only proper $X \in D_{\mathcal{M}}$ containing $b$ is $\{b\}$, and $f_0(\{b\}) = \{b\}$.
  - $Y = \{b, c\}$: $f_0(Y) = \{c\}$. The only proper $X \in D_{\mathcal{M}}$ containing $c$ is $\{c\}$, and $f_0(\{c\}) = \{c\}$.
  - $Y = \{a, c\}$: $f_0(Y) = \{a\}$. The only proper $X \in D_{\mathcal{M}}$ containing $a$ is $\{a\}$, and $f_0(\{a\}) = \{a\}$.
- **Local Monotonicity ($f_0(X) \subseteq Y \subseteq X \implies f_0(Y) \subseteq f_0(X)$):** Automatic if $Y = X$, or if $f_0(X) = X$ (forces $Y = X$). For the four remaining sets $X$, $f_0(X) = \{m_X\}$ is a singleton, and in every case the only $Y \in D_{\mathcal{M}}$ with $\{m_X\} \subseteq Y \subsetneq X$ is $Y = \{m_X\}$ (note $\{a,b,c\} \notin D_{\mathcal{M}}$, and no pair containing $d$ belongs to $D_{\mathcal{M}}$), for which $f_0(Y) = \{m_X\} = f_0(X)$.

Finally, $\overline{f_0(\widehat{A})}$ (with $\overline{\emptyset} = P$) agrees with $\mathcal{C}(A)$ in all five cases:
- $A \subseteq R \implies f_0(\widehat{A}) = \{d\} \implies \overline{\{d\}} = R$.
- $A \in \{\{p_0\}, \{p_0, p_1\}\} \implies f_0(\widehat{A}) = \{b\} \implies \overline{\{b\}} = \{p_0, p_1\}$.
- $A \in \{\{p_1\}, \{p_1, p_2\}\} \implies f_0(\widehat{A}) = \{c\} \implies \overline{\{c\}} = \{p_1, p_2\}$.
- $A \in \{\{p_2\}, \{p_0, p_2\}\} \implies f_0(\widehat{A}) = \{a\} \implies \overline{\{a\}} = \{p_0, p_2\}$.
- Otherwise $\implies f_0(\widehat{A}) = \emptyset \implies \overline{\emptyset} = P$.

By soundness in Theorem 4 (`the:main`, `L1244–1335`), $\mathcal{C}$ satisfies Inclusion, Idempotence, Cautious Monotonicity, Conditional Monotonicity, and Threshold Monotonicity.

*(Self-contained direct axiom check for arbitrary $R \neq \emptyset$:* Note that every $\mathcal{C}(A)$ is one of the 5 closed sets $R, \{p_0,p_1\}, \{p_1,p_2\}, \{p_0,p_2\}, P$, giving Inclusion and Idempotence immediately. Note that $\mathcal{C}(A)$ is monotonic on the 4-element region $\{A \subseteq P : A \subseteq R\}$ (constant $= R$), and on every set $A$ with $A \cap \{p_0,p_1,p_2\} \neq \emptyset$ we have:
- **CM:** $A \subseteq B \subseteq \mathcal{C}(A)$ forces $B$ to fall in the same case as $A$, so $\mathcal{C}(B) = \mathcal{C}(A)$.
- **CondM:** $\mathcal{C}(A \cup B) \subseteq \mathcal{C}(\mathcal{C}(A) \cup B)$: if $\mathcal{C}(A) = P$, RHS is $P$. If $A \subseteq R$, then $\mathcal{C}(A) = R$: if $B \subseteq R$, both sides are $R$; if $B \cap \{p_0,p_1,p_2\} \neq \emptyset$, then $\mathcal{C}(A) \cup B$ intersects both $R$ and $\{p_0,p_1,p_2\}$ (since $R \neq \emptyset$), so RHS $= P$. If $A \in \{\{p_0\},\{p_0,p_1\}\}$, then $\mathcal{C}(A) = \{p_0,p_1\}$; for any $B$, either $A \cup B \subseteq \{p_0,p_1\}$ (both sides $\{p_0,p_1\}$), or $B$ adds $p_2$ or an element of $R$ (so $\mathcal{C}(A) \cup B$ contains $\{p_0,p_1,p_2\}$ or hits both $\{p_0,p_1,p_2\}$ and $R$, making RHS $= P$). Cases $p_1, p_2$ are symmetric.
- **TM:** $\mathcal{C}(A) \subseteq B \subseteq D \implies \mathcal{C}(B) \subseteq \mathcal{C}(D)$: since $\mathcal{C}(A) \in \{R, \{p_0,p_1\}, \{p_1,p_2\}, \{p_0,p_2\}, P\}$, if $B = \mathcal{C}(A)$ and $D \supsetneq B$, then either $B = R$ (so $D$ hits $\{p_0,p_1,p_2\}$ and $R \neq \emptyset$, hence $\mathcal{C}(D) = P$), or $B = \{p_i, p_{i+1 \bmod 3}\}$ (so $D$ hits either $p_{i+2 \bmod 3}$ or $R$, hence $\mathcal{C}(D) = P$), or $B = P$ (so $D = P$). If $B \supsetneq \mathcal{C}(A)$, then already $\mathcal{C}(B) = P$ and hence $\mathcal{C}(D) = P$.*)*

---

## Proof of (2): Weak Compactness and Singleton Consistency

Suppose $\mathcal{C}(A) = P$. By definition of $\mathcal{C}$, either:
- there exist $x \in A \cap \{p_0, p_1, p_2\}$ and $r \in A \cap R$, in which case $B = \{x, r\} \subseteq A$ is finite ($|B| = 2$) and $\mathcal{C}(B) = P$; or
- $\{p_0, p_1, p_2\} \subseteq A$, in which case $B = \{p_0, p_1, p_2\} \subseteq A$ is finite ($|B| = 3$) and $\mathcal{C}(B) = P$.

Hence $\mathcal{C}$ is Weakly Compact. Moreover, $\mathcal{C}(\emptyset) = R \neq P$, $\mathcal{C}(\{r\}) = R \neq P$ for every $r \in R$, and $\mathcal{C}(\{p_i\}) = \{p_i, p_{i+1 \bmod 3}\} \neq P$ for each $i \in \{0, 1, 2\}$.

---

## Proof of (3): Non-existence of Any Conservative Extension $\mathcal{C}'$

Suppose for contradiction that $\mathcal{C}' : 2^{\mathcal{L}} \to 2^{\mathcal{L}}$ satisfies Inclusion, Idempotence, Cautious Monotonicity, `eq:orleftintro`, `eq:orrightintro`, and $\mathcal{C}(A) = P \cap \mathcal{C}'(A)$ for all $A \subseteq P$.

First recall **Cumulativity** (`Lemma le:cum`, `L484–503`), which uses only Idempotence and Cautious Monotonicity:
$$
X \subseteq Y \subseteq \mathcal{C}'(X) \implies \mathcal{C}'(Y) = \mathcal{C}'(X).
$$
In particular, for any two formulas $\alpha, \beta \in \mathcal{L}$:
$$
\bigl(\beta \in \mathcal{C}'(\{\alpha\}) \text{ and } \alpha \in \mathcal{C}'(\{\beta\})\bigr) \implies \mathcal{C}'(\{\alpha\}) = \mathcal{C}'(\{\alpha, \beta\}) = \mathcal{C}'(\{\beta\}). \tag{$\star$}
$$
*(Proof: $\{\alpha\} \subseteq \{\alpha, \beta\} \subseteq \mathcal{C}'(\{\alpha\})$ by Inclusion and $\beta \in \mathcal{C}'(\{\alpha\})$, so $\mathcal{C}'(\{\alpha\}) = \mathcal{C}'(\{\alpha, \beta\})$; symmetrically $\mathcal{C}'(\{\beta\}) = \mathcal{C}'(\{\alpha, \beta\})$.)*

By conservativity $\mathcal{C}(\{p_i\}) = P \cap \mathcal{C}'(\{p_i\})$, we have:
- $p_1 \in \mathcal{C}'(\{p_0\})$,
- $p_2 \in \mathcal{C}'(\{p_1\})$,
- $p_0 \in \mathcal{C}'(\{p_2\})$.

Also, by Inclusion, $p_i \in \mathcal{C}'(\{p_i\})$ for $i \in \{0, 1, 2\}$, and $p_1 \vee p_2 \in \mathcal{C}'(\{p_1 \vee p_2\})$.

Write $\varphi := p_0 \vee (p_1 \vee p_2)$. We apply `eq:orleftintro` (always with $A = \emptyset$: $\mathcal{C}'(\{a\}) \cap \mathcal{C}'(\{b\}) \subseteq \mathcal{C}'(\{a \vee b\})$) and `eq:orrightintro` (always on singletons):

1. **$p_1 \in \mathcal{C}'(\{p_0 \vee p_1\})$:** from $p_1 \in \mathcal{C}'(\{p_0\})$ and $p_1 \in \mathcal{C}'(\{p_1\})$ by `eq:orleftintro`.
2. **$p_2 \in \mathcal{C}'(\{p_1 \vee p_2\})$:** from $p_2 \in \mathcal{C}'(\{p_1\})$ and $p_2 \in \mathcal{C}'(\{p_2\})$ by `eq:orleftintro`.
3. **$p_0 \in \mathcal{C}'(\{p_0 \vee p_2\})$:** from $p_0 \in \mathcal{C}'(\{p_0\})$ and $p_0 \in \mathcal{C}'(\{p_2\})$ by `eq:orleftintro`.
4. **$\mathcal{C}'(\{\varphi\}) = \mathcal{C}'(\{p_1 \vee p_2\})$, hence $p_2 \in \mathcal{C}'(\{\varphi\})$:**
   - $p_1 \in \mathcal{C}'(\{p_0\}) \xrightarrow{\text{or-R}} p_1 \vee p_2 \in \mathcal{C}'(\{p_0\})$; together with $p_1 \vee p_2 \in \mathcal{C}'(\{p_1 \vee p_2\})$ (Inclusion), `eq:orleftintro` gives $p_1 \vee p_2 \in \mathcal{C}'(\{p_0 \vee (p_1 \vee p_2)\}) = \mathcal{C}'(\{\varphi\})$.
   - $p_1 \vee p_2 \in \mathcal{C}'(\{p_1 \vee p_2\}) \xrightarrow{\text{or-R}} p_0 \vee (p_1 \vee p_2) = \varphi \in \mathcal{C}'(\{p_1 \vee p_2\})$.
   - Apply $(\star)$ to $(\varphi, p_1 \vee p_2)$ to obtain $\mathcal{C}'(\{\varphi\}) = \mathcal{C}'(\{p_1 \vee p_2\})$. By Step 2, $p_2 \in \mathcal{C}'(\{\varphi\})$.
5. **$\mathcal{C}'(\{\varphi\}) = \mathcal{C}'(\{p_0 \vee p_2\})$, hence $p_0 \in \mathcal{C}'(\{\varphi\})$:**
   - $p_0 \in \mathcal{C}'(\{p_0\}) \xrightarrow{\text{or-R}} p_0 \vee p_2 \in \mathcal{C}'(\{p_0\})$.
   - $p_2 \in \mathcal{C}'(\{p_1\}) \xrightarrow{\text{or-R}} p_0 \vee p_2 \in \mathcal{C}'(\{p_1\})$, and $p_2 \in \mathcal{C}'(\{p_2\}) \xrightarrow{\text{or-R}} p_0 \vee p_2 \in \mathcal{C}'(\{p_2\})$; by `eq:orleftintro`, $p_0 \vee p_2 \in \mathcal{C}'(\{p_1 \vee p_2\})$.
   - By `eq:orleftintro` on $p_0$ and $p_1 \vee p_2$, $p_0 \vee p_2 \in \mathcal{C}'(\{\varphi\})$.
   - Conversely, $p_0 \in \mathcal{C}'(\{p_0\}) \xrightarrow{\text{or-R}} p_0 \vee (p_1 \vee p_2) = \varphi \in \mathcal{C}'(\{p_0\})$, and $p_2 \in \mathcal{C}'(\{p_2\}) \xrightarrow{\text{or-R}} p_1 \vee p_2 \in \mathcal{C}'(\{p_2\}) \xrightarrow{\text{or-R}} \varphi \in \mathcal{C}'(\{p_2\})$; by `eq:orleftintro`, $\varphi \in \mathcal{C}'(\{p_0 \vee p_2\})$.
   - Apply $(\star)$ to $(\varphi, p_0 \vee p_2)$ to obtain $\mathcal{C}'(\{\varphi\}) = \mathcal{C}'(\{p_0 \vee p_2\})$. By Step 3, $p_0 \in \mathcal{C}'(\{\varphi\})$.
6. **$p_2 \in \mathcal{C}(\{p_0\})$ — Contradiction:**
   - We have $\varphi \in \mathcal{C}'(\{p_0\})$ (from $p_0 \in \mathcal{C}'(\{p_0\})$ by `eq:orrightintro`) and $p_0 \in \mathcal{C}'(\{\varphi\})$ (Step 5).
   - Apply $(\star)$ to $(p_0, \varphi)$ to obtain $\mathcal{C}'(\{p_0\}) = \mathcal{C}'(\{\varphi\})$.
   - By Step 4, $p_2 \in \mathcal{C}'(\{\varphi\}) = \mathcal{C}'(\{p_0\})$.
   - By conservativity, $p_2 \in P \cap \mathcal{C}'(\{p_0\}) = \mathcal{C}(\{p_0\}) = \{p_0, p_1\}$, a contradiction! $\square$

*(Remark: Note that Step 1 and the symmetric equality $\mathcal{C}'(\{\varphi\}) = \mathcal{C}'(\{p_0 \vee p_1\})$ are not even needed for the contradiction — Steps 2–6 alone suffice! Equivalently, for finite $P$ or weakly compact $\mathcal{C}'$, Lehmann's Theorem 8 (`the:pref1`, `L2079–2083`) says $a \mathrel{|\!\sim} b \iff b \in \mathcal{C}'(\{a\})$ is preferential, and $p_0 \mathrel{|\!\sim} p_1 \mathrel{|\!\sim} p_2 \mathrel{|\!\sim} p_0$ violates the KLM Loop rule because $p_2 \notin \mathcal{C}(\{p_0\})$. Our proof above is strictly stronger because it avoids Weak Compactness, negation, conjunction, implication, Conditional Monotonicity, and Threshold Monotonicity for $\mathcal{C}'$.)*

---

## Diagnosis of the Error in Lehmann (2001)

In the proof of Theorem 7 (`the:conser`, `cs_0202018.src:L2049–2053`), Lehmann writes:
> *"Since $P$ is finite, $\mathcal{C}$ is trivially weakly compact, the assumptions of Theorem~\ref{the:propcalc} hold and $\mathcal{C}$ is therefore generated by some $\mathcal{M}, \models$ and $f$. All subsets of $M$ are definable and $f$ is therefore defined on all subsets of $M$."*

However, Theorem 5 (`the:propcalc`, `L1862–1877`) explicitly assumes: *"Assume that $\mathcal{L}$ is closed under some of the propositional connectives, including negation..."* That hypothesis does not hold for the bare set of atomic propositions $P$. Only Theorem 4 (`the:main`) applies to $P$, producing a choice function $f_0$ defined solely on $D_{\mathcal{M}}$. In our 4-model example, $\{a, b, c\} \notin D_{\mathcal{M}}$, and indeed $f_0$ admits **no** valid extension to $\{a, b, c\}$:
- Coherence on $\{b, c\} \subseteq \{a, b, c\}$ rules out $b$ (since $f_0(\{b, c\}) = \{c\}$);
- Coherence on $\{a, c\} \subseteq \{a, b, c\}$ rules out $c$ (since $f_0(\{a, c\}) = \{a\}$);
- Coherence on $\{a, b\} \subseteq \{a, b, c\}$ rules out $a$ (since $f_0(\{a, b\}) = \{b\}$);
- Thus $f_0(\{a, b, c\})$ would have to be $\emptyset$, violating Local Monotonicity for $\emptyset \subseteq \{a\} \subseteq \{a, b, c\}$ because $f_0(\{a\}) = \{a\} \neq \emptyset$.

*(Moreover, Step (3) shows the obstruction is intrinsic to $\mathcal{C}$ itself, not merely to extending the particular choice function $f_0$ on $\mathcal{M}$.)*

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/lehmann-cs0202018-conser-ext/verify.py
```
`verify.py` (zero imports, pure integer arithmetic, zero floats, zero `/`, `//`, `**`, `%`) independently checks:
1. `f_0` on the 9-element `D_M` satisfies DP, Contraction, Coherence, and Local Monotonicity;
2. `C_4` (4 atoms, `R = {p_3}`) and `C_6` (6 atoms, `R = {p_3, q_1, q_2}`) match the exact 5-case formula and satisfy Inclusion, Idempotence, CM, CondM, full 3-quantifier TM, Weak Compactness (witness size $\le 3$), and singleton consistency;
3. `f_0` has zero valid extensions to `{a, b, c}` on `M`;
4. `C_4` violates KLM 3-Loop at `({p_0}, {p_1}, {p_2})`;
5. A formal proof-rule checker verifies every step of the derivation of `p_2 ∈ C'({p_0})` from `Inclusion`, `Idempotence`, `CM` (via Cumulativity `(*)`), `eq:orleftintro`, `eq:orrightintro`, and `p_1 ∈ C'({p_0})`, `p_2 ∈ C'({p_1})`, `p_0 ∈ C'({p_2})`, confirming the contradiction `p_2 ∉ C_4({p_0}) = {p_0, p_1}`.
