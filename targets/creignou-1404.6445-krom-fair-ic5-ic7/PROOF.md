# Proof Refuting the Extension of `prop:IC567_violated_for_fair_inHorn` to $\mathcal{L}_{\mathrm{Krom}}$

## Statement Settled

In Nadia Creignou, Odile Papini, Stefan Rümmele, and Stefan Woltran, *"Belief Merging within Fragments of Propositional Logic"*, arXiv:1404.6445 (§*"IC Postulates"*, `merging.tex` L1254–1315), Proposition `prop:IC567_violated_for_fair_inHorn` states:

> **Proposition (`prop:IC567_violated_for_fair_inHorn`).** Let $\Delta$ be a merging operator with $\Delta \in \{\Delta^{d,\Sigma}, \Delta^{d,\mathrm{GMax}}\}$, where $d$ is an arbitrary counting distance. Then any fair refined operator $\Delta^*$ violates postulates `(IC5)` and `(IC7)` in $\mathcal{L}_{\mathrm{Horn}}$.

Immediately after its proof (`merging.tex` L1314), the paper asks:

> "We leave it as an open question whether this proposition can be extended to Krom."

**Theorem (Negative answer).** Let $U$ be any finite set of propositional variables, and let $\Delta$ be any model-based merging operator satisfying `(IC7)` and `(IC8)` (in particular, any $\Delta \in \{\Delta^{d,\Sigma}, \Delta^{d,\mathrm{GMax}}\}$ for any counting distance $d$). Then there exists a fair $\Delta$-refinement $\Delta^* = \Delta^{f^*}$ for $\mathcal{L}_{\mathrm{Krom}}$ that **satisfies `(IC7)`** (and, since it is fair, also satisfies `(IC4)` whenever $\Delta$ does). Hence Proposition `prop:IC567_violated_for_fair_inHorn` does **not** extend to $\mathcal{L}_{\mathrm{Krom}}$.

*(Honest scope note: this disproves the extension to $\mathcal{L}_{\mathrm{Krom}}$ of the proposition's joint claim — and specifically its `(IC7)` claim. Whether every fair $\Delta$-refinement violates `(IC5)` in $\mathcal{L}_{\mathrm{Krom}}$ is left open here; as recorded in `verify.py`, $f^*$ itself fails `(IC5)` under drastic distance with $\Sigma$.)*

---

## Construction of $f^*$

Recall that $\mathcal{L}_{\mathrm{Krom}}$ (2-CNF) is the $\mathrm{maj}_3$-fragment of propositional logic, where $\mathrm{maj}_3 : \{0,1\}^3 \to \{0,1\}$ is the ternary majority function applied componentwise. For a multiset $\mathcal{X}$ of subsets of $2^U$ and any $S \subseteq 2^U$, write
$$
\mathrm{card}_\cap(S, \mathcal{X}) := |\{i : S \cap X_i \neq \emptyset\}|
$$
where $\mathcal{X} = \{X_1, \dots, X_n\}$ (matching `merging.tex` L221).

Fix an arbitrary strict total order $<$ on the finite set of interpretations $2^U$. Define $f^*(M, \mathcal{X})$ for every $M \subseteq 2^U$ and every multiset $\mathcal{X}$ of subsets of $2^U$ as follows:

- If $M = \emptyset$ or $\mathrm{cl}_{\mathrm{maj}_3}(M) = M$, set $f^*(M, \mathcal{X}) := M$.
- Otherwise, $\mathrm{cl}_{\mathrm{maj}_3}(M) \neq M$, which implies $|M| \ge 3$ (since every set of size $\le 2$ is closed under $\mathrm{maj}_3$: among any three arguments from a set of size $\le 2$, at least two coincide, so their majority lies in the set). Let $P(M, \mathcal{X}) := \{w \in M : \mathrm{card}_\cap(\{w\}, \mathcal{X}) \ge 1\}$.
  1. **Case 1** ($\mathrm{card}_\cap(M, \mathcal{X}) = 0$, equivalently $P(M, \mathcal{X}) = \emptyset$): set $f^*(M, \mathcal{X}) := \{\min_< M\}$.
  2. **Case 2** ($\mathrm{card}_\cap(M, \mathcal{X}) = 1$): set $f^*(M, \mathcal{X}) := \{\min_< P(M, \mathcal{X})\}$.
  3. **Case 3** ($\mathrm{card}_\cap(M, \mathcal{X}) \ge 2$): let $u := \min_< P(M, \mathcal{X})$.
     - **Case 3a** ($\mathrm{card}_\cap(\{u\}, \mathcal{X}) \ge 2$): let
       $$
       v := \begin{cases}
       \min_< (P(M, \mathcal{X}) \setminus \{u\}) & \text{if } P(M, \mathcal{X}) \setminus \{u\} \neq \emptyset, \\
       \min_< (M \setminus \{u\}) & \text{otherwise,}
       \end{cases}
       $$
       and set $f^*(M, \mathcal{X}) := \{u, v\}$.
     - **Case 3b** ($\mathrm{card}_\cap(\{u\}, \mathcal{X}) = 1$): let
       $$
       v := \min_< \{w \in M : \mathrm{card}_\cap(\{u, w\}, \mathcal{X}) \ge 2\},
       $$
       and set $f^*(M, \mathcal{X}) := \{u, v\}$.

---

## Proof

### Step 1: $f^*$ is well-defined and a fair $\mathrm{maj}_3$-mapping

- **Well-definedness:** In Case 1, $|M| \ge 3$ so $\min_< M$ exists. In Case 2, $\mathrm{card}_\cap(M, \mathcal{X}) = 1$ implies $P(M, \mathcal{X}) \neq \emptyset$. In Case 3, $\mathrm{card}_\cap(M, \mathcal{X}) \ge 2$ implies $P(M, \mathcal{X}) \neq \emptyset$, so $u$ exists. In Case 3a, $|M| \ge 3$ guarantees $M \setminus \{u\} \neq \emptyset$, so $v$ exists and $v \neq u$. In Case 3b, since $\mathrm{card}_\cap(M, \mathcal{X}) \ge 2$ and $\mathrm{card}_\cap(\{u\}, \mathcal{X}) = 1$, there exists an index $i$ with $M \cap X_i \neq \emptyset$ and $u \notin X_i$; choosing any $w \in M \cap X_i$ yields $\mathrm{card}_\cap(\{u, w\}, \mathcal{X}) \ge 2$, so the set in Case 3b is nonempty, $v$ exists, and $v \neq u$.
- **Property 1 (closure under $\mathrm{maj}_3$):** Either $f^*(M, \mathcal{X}) = M$ (already $\mathrm{maj}_3$-closed), or $|f^*(M, \mathcal{X})| \in \{1, 2\}$, which is trivially $\mathrm{maj}_3$-closed.
- **Property 2 (inclusion):** In every case, $f^*(M, \mathcal{X}) \subseteq M \subseteq \mathrm{cl}_{\mathrm{maj}_3}(M)$.
- **Property 3 (invariance):** If $\mathrm{cl}_{\mathrm{maj}_3}(M) = M$, then $f^*(M, \mathcal{X}) = M$ by definition.
- **Property 4 (nonemptiness):** If $M \neq \emptyset$, every branch returns a set of size $\ge 1$.
- **Fairness (Definition `def:fair-ref`):** By Proposition `prop:characterization`, $\Delta^{f^*}$ is a $\Delta$-refinement for $\mathcal{L}_{\mathrm{Krom}}$. Suppose $\mathrm{card}_\cap(M, \mathcal{X}) \neq 1$.
  - If $\mathrm{cl}_{\mathrm{maj}_3}(M) = M$, then $f^*(M, \mathcal{X}) = M$, so $\mathrm{card}_\cap(f^*(M, \mathcal{X}), \mathcal{X}) = \mathrm{card}_\cap(M, \mathcal{X}) \neq 1$.
  - If $\mathrm{card}_\cap(M, \mathcal{X}) = 0$, then $f^*(M, \mathcal{X}) \subseteq M$ gives $\mathrm{card}_\cap(f^*(M, \mathcal{X}), \mathcal{X}) = 0 \neq 1$.
  - If $\mathrm{card}_\cap(M, \mathcal{X}) \ge 2$, then in Case 3a we have $\mathrm{card}_\cap(\{u, v\}, \mathcal{X}) \ge \mathrm{card}_\cap(\{u\}, \mathcal{X}) \ge 2 \neq 1$, and in Case 3b we have $\mathrm{card}_\cap(\{u, v\}, \mathcal{X}) \ge 2 \neq 1$ by choice of $v$.

*(Note: $\Delta^{f^*}$ also satisfies `(IC0)`–`(IC3)` and, since it is fair, `(IC4)` whenever $\Delta$ does, by the paper's propositions in §"IC Postulates".)*

### Step 2: $\Delta^{f^*}$ satisfies `(IC7)`

Let $E \in \mathcal{E}_{\mathrm{Krom}}$ with $\mathcal{X} = \mathrm{mmod}(E)$, and let $\mu_1, \mu_2 \in \mathcal{L}_{\mathrm{Krom}}$. Write $M_1 := \mathrm{mod}(\Delta_{\mu_1}(E))$, $S_1 := f^*(M_1, \mathcal{X})$, $M_2 := \mathrm{mod}(\Delta_{\mu_1 \wedge \mu_2}(E))$, and $S_2 := f^*(M_2, \mathcal{X})$. We must show $S_1 \cap \mathrm{mod}(\mu_2) \subseteq S_2$.

If $S_1 \cap \mathrm{mod}(\mu_2) = \emptyset$, the inclusion holds trivially. Otherwise, since $S_1 \subseteq M_1$, we have $M_1 \cap \mathrm{mod}(\mu_2) \neq \emptyset$ (in particular, $\Delta_{\mu_1}(E) \wedge \mu_2$ is consistent). Because $\Delta$ is a model-based merging operator satisfying `(IC1)`, `(IC7)`, and `(IC8)` (in particular, $\mathrm{mod}(\Delta_\mu(E)) = \min(\mathrm{mod}(\mu), \le_E)$ for a total preorder $\le_E$), we have
$$
M_2 = M_1 \cap \mathrm{mod}(\mu_2) \subseteq M_1.
$$
Hence also $P_2 := P(M_2, \mathcal{X}) = P_1 \cap M_2 \subseteq P_1 := P(M_1, \mathcal{X})$, and $\mathrm{card}_\cap(M_2, \mathcal{X}) \le \mathrm{card}_\cap(M_1, \mathcal{X})$.

- If $\mathrm{cl}_{\mathrm{maj}_3}(M_1) = M_1$: since $\mu_2 \in \mathcal{L}_{\mathrm{Krom}}$, $\mathrm{mod}(\mu_2)$ is $\mathrm{maj}_3$-closed, and the intersection of two $\mathrm{maj}_3$-closed sets is $\mathrm{maj}_3$-closed. Thus $M_2$ is $\mathrm{maj}_3$-closed, so $S_1 \cap \mathrm{mod}(\mu_2) = M_1 \cap \mathrm{mod}(\mu_2) = M_2 = S_2$.
- If $\mathrm{cl}_{\mathrm{maj}_3}(M_1) \neq M_1$ and $\mathrm{cl}_{\mathrm{maj}_3}(M_2) = M_2$: then $S_2 = M_2 = M_1 \cap \mathrm{mod}(\mu_2) \supseteq S_1 \cap \mathrm{mod}(\mu_2)$.
- Otherwise, both $M_1$ and $M_2$ are **not** $\mathrm{maj}_3$-closed (so $f^*$ takes one of Cases 1–3 on both $M_1$ and $M_2$). We check $S_1 \cap M_2 \subseteq S_2$ in each case for $M_1$:

  1. **Case 1 on $M_1$** ($\mathrm{card}_\cap(M_1, \mathcal{X}) = 0$, $S_1 = \{u\}$ with $u = \min_< M_1$):
     Since $S_1 \cap M_2 \neq \emptyset$, we have $u \in M_2$. As $M_2 \subseteq M_1$, $u = \min_< M_2$ and $\mathrm{card}_\cap(M_2, \mathcal{X}) = 0$, so $M_2$ is in Case 1 and $S_2 = \{u\} = S_1 \cap M_2$.

  2. **Case 2 on $M_1$** ($\mathrm{card}_\cap(M_1, \mathcal{X}) = 1$, $S_1 = \{u\}$ with $u = \min_< P_1$):
     Then $u \in M_2$, so $u \in P_2 \subseteq P_1$, hence $u = \min_< P_2$ and $1 \le \mathrm{card}_\cap(\{u\}, \mathcal{X}) \le \mathrm{card}_\cap(M_2, \mathcal{X}) \le \mathrm{card}_\cap(M_1, \mathcal{X}) = 1$. Thus $M_2$ is in Case 2 and $S_2 = \{u\} = S_1 \cap M_2$.

  3. **Case 3a on $M_1$** ($\mathrm{card}_\cap(M_1, \mathcal{X}) \ge 2$, $u = \min_< P_1$, $\mathrm{card}_\cap(\{u\}, \mathcal{X}) \ge 2$, $S_1 = \{u, v\}$):
     - If $u \in M_2$: then $u \in P_2 \subseteq P_1$, so $u = \min_< P_2$, and $\mathrm{card}_\cap(M_2, \mathcal{X}) \ge \mathrm{card}_\cap(\{u\}, \mathcal{X}) \ge 2$. Thus $M_2$ is in Case 3a with first element $u$, so $u \in S_2$. If also $v \in M_2$:
       - If $P_1 \setminus \{u\} \neq \emptyset$, then $v = \min_< (P_1 \setminus \{u\}) \in P_2 \setminus \{u\} \subseteq P_1 \setminus \{u\}$, so $P_2 \setminus \{u\} \neq \emptyset$ and $v = \min_< (P_2 \setminus \{u\}) \in S_2$.
       - If $P_1 \setminus \{u\} = \emptyset$, then $P_2 \setminus \{u\} = \emptyset$, and $v = \min_< (M_1 \setminus \{u\}) \in M_2 \setminus \{u\} \subseteq M_1 \setminus \{u\}$, so $v = \min_< (M_2 \setminus \{u\}) \in S_2$.
     - If $u \notin M_2$ and $v \in M_2$:
       - If $P_1 \setminus \{u\} \neq \emptyset$, then $v = \min_< (P_1 \setminus \{u\}) \in P_2 \subseteq P_1 \setminus \{u\}$ (as $u \notin M_2$), so $v = \min_< P_2$. Since every branch of Cases 2, 3a, and 3b includes $\min_< P_2$ in $S_2$ (and $P_2 \neq \emptyset$ rules out Case 1), we have $v \in S_2$.
       - If $P_1 \setminus \{u\} = \emptyset$, then $P_2 = \emptyset$ (as $u \notin M_2$), so $\mathrm{card}_\cap(M_2, \mathcal{X}) = 0$, and $v = \min_< (M_1 \setminus \{u\}) \in M_2 \subseteq M_1 \setminus \{u\}$, so $v = \min_< M_2$. Thus $M_2$ is in Case 1 and $S_2 = \{v\} \ni v$.

  4. **Case 3b on $M_1$** ($\mathrm{card}_\cap(M_1, \mathcal{X}) \ge 2$, $u = \min_< P_1$, $\mathrm{card}_\cap(\{u\}, \mathcal{X}) = 1$, $v = \min_< \{w \in M_1 : \mathrm{card}_\cap(\{u, w\}, \mathcal{X}) \ge 2\}$, $S_1 = \{u, v\}$):
     - If $u \in M_2$: then $u = \min_< P_2$ and $\mathrm{card}_\cap(\{u\}, \mathcal{X}) = 1$, so $M_2$ is in Case 2 or Case 3b with first element $u$, hence $u \in S_2$. If also $v \in M_2$, then $\mathrm{card}_\cap(M_2, \mathcal{X}) \ge \mathrm{card}_\cap(\{u, v\}, \mathcal{X}) \ge 2$, so $M_2$ is in Case 3b, and since $v \in \{w \in M_2 : \mathrm{card}_\cap(\{u, w\}, \mathcal{X}) \ge 2\} \subseteq \{w \in M_1 : \mathrm{card}_\cap(\{u, w\}, \mathcal{X}) \ge 2\}$, $v$ is the minimum in $M_2$ as well; hence $S_2 = \{u, v\}$.
     - If $u \notin M_2$ and $v \in M_2$: since $\mathrm{card}_\cap(\{u, v\}, \mathcal{X}) \ge 2$ and $\mathrm{card}_\cap(\{u\}, \mathcal{X}) = 1$, we have $\mathrm{card}_\cap(\{v\}, \mathcal{X}) \ge 1$, so $v \in P_2$. Let $z^* := \min_< P_2 \le v$.
       - If $z^* = v$: since $P_2 \neq \emptyset$, $M_2$ is in Case 2, 3a, or 3b, and all three include $z^* = v$ in $S_2$.
       - If $z^* < v$: let $i_0$ be the unique index such that $u \in X_{i_0}$ (unique because $\mathrm{card}_\cap(\{u\}, \mathcal{X}) = 1$). Since $z^* \in M_2 \subseteq M_1$ and $z^* < v$, the minimality of $v$ implies $\mathrm{card}_\cap(\{u, z^*\}, \mathcal{X}) < 2$. Because $z^* \in P_2$ (so $z^*$ belongs to at least one $X_i$) and $u \in X_{i_0}$, it follows that $\{i : z^* \in X_i\} = \{i_0\} = \{i : u \in X_i\}$. Consequently, $\mathrm{card}_\cap(\{z^*\}, \mathcal{X}) = 1$ and for every $w \in M_2$,
         $$
         \mathrm{card}_\cap(\{z^*, w\}, \mathcal{X}) = \mathrm{card}_\cap(\{u, w\}, \mathcal{X}).
         $$
         In particular, $\mathrm{card}_\cap(\{z^*, v\}, \mathcal{X}) = \mathrm{card}_\cap(\{u, v\}, \mathcal{X}) \ge 2$, so $\mathrm{card}_\cap(M_2, \mathcal{X}) \ge 2$ and $M_2$ is in Case 3b with first element $z^*$. Moreover, $\{w \in M_2 : \mathrm{card}_\cap(\{z^*, w\}, \mathcal{X}) \ge 2\} = \{w \in M_2 : \mathrm{card}_\cap(\{u, w\}, \mathcal{X}) \ge 2\} \subseteq \{w \in M_1 : \mathrm{card}_\cap(\{u, w\}, \mathcal{X}) \ge 2\}$, whose minimum is $v$. Hence $S_2 = \{z^*, v\} \ni v$.

In all cases, $S_1 \cap \mathrm{mod}(\mu_2) \subseteq S_2$, completing the proof. $\square$

---

## Note on the Paper's Specific `(IC7)` Counterexample (`merging.tex` L1229–1240)

On $E = \{K_1, \dots, K_5\}$ with $\mathrm{mod}(K_1)=\{\{a\}\}$, $\mathrm{mod}(K_2)=\{\{b\}\}$, $\mathrm{mod}(K_3)=\{\{c\}\}$, $\mathrm{mod}(K_4)=\{\{a,b\},\{a,c\}\}$, $\mathrm{mod}(K_5)=\{\{a,b\},\{b,c\}\}$, $\mathrm{mod}(\mu_1) = \{\emptyset, \{a\}, \{b\}, \{c\}\}$, $\mathrm{mod}(\mu_2) = \{\emptyset, \{a\}\}$:
- $\mathrm{mod}(\Delta_{\mu_1}(E)) = \{\{a\}, \{b\}, \{c\}\}$ has $\mathrm{card}_\cap = 3$ and is not $\mathrm{maj}_3$-closed.
- Under the order $\emptyset < \{a\} < \{b\} < \{c\} < \dots$, $f^*$ selects $S_1 = \{\{a\}, \{b\}\}$ (Case 3b: $u = \{a\} \in K_1$, $v = \{b\} \in K_2$, $\mathrm{card}_\cap(S_1, E) = 2 \neq 1$).
- Then $S_1 \cap \mathrm{mod}(\mu_2) = \{\{a\}\} \subseteq \{\{a\}\} = f^*(\{\{a\}\}, E) = \mathrm{mod}(\Delta^{f^*}_{\mu_1 \wedge \mu_2}(E))$, satisfying `(IC7)`.

## Verification

Run:
```bash
.venv/bin/python targets/creignou-1404.6445-krom-fair-ic5-ic7/verify.py
```
Uses exact integer arithmetic (zero floats) and verifies:
- the paper's exact example across $4$ counting distances $\times$ $\{\Sigma, \mathrm{GMax}\}$,
- exhaustively on $m=3$ all $14$ diverse profiles $\times$ all $255$ nonempty $M_1$ $\times$ all $165$ nonempty Krom $\mu_2$,
- $12{,}000$ random instances of actual $\Delta^{d,\Sigma}$ and $\Delta^{d,\mathrm{GMax}}$ on $m=3$, and
- $30{,}000$ random $(M_1, \mu_2, \mathcal{X})$ trials on $m=4$.
Exits `0` and prints `PASS`.
