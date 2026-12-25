# Proof: Single-Assignment Inhabitation Machines Equal Multiple-Assignment IMs and Are Closed under Intersection

## 1. Exact Definitions (Schubert, Dekkers, Barendregt, CSL 2015, pp. 133–134, 138–139)

From Definition 8 (p. 133):

- A *(multiple-assignment) inhabitation machine* (IM) is a tuple $A = \langle \Sigma, N, Q, q_I, R, \delta \rangle$ where:
  - $\Sigma$ is a finite ranked signature (each symbol $a \in \Sigma$ has arity $\operatorname{arity}(a) \in \mathbb{N}$),
  - $N$ is an infinite set of data elements,
  - $Q$ is a finite set of states with initial state $q_I \in Q$,
  - $R$ is a finite set of register names,
  - $\delta$ is a finite set of rules of the form $a, q, R_0 \to q_0, \dots, q_{n-1}, W_0$ where $a \in \Sigma$, $n = \operatorname{arity}(a)$, $q, q_0, \dots, q_{n-1} \in Q$, and $R_0, W_0 \subseteq R$. (The paper writes $\mathcal{P}_{\mathrm{fin}}(Q)$ for the target state tuple, a minor notational slip for $Q^*$, since the rule text explicitly indexes $q_0, \dots, q_{n-1}$ by $i \in n = \{0, \dots, n-1\}$.)
- $A$ is a **single-assignment** IM iff every rule in $\delta$ satisfies $|R_0| \le 1$ and $|W_0| \le 1$.
- Finite labelled trees have labels in $(\Sigma \times N) \cup \Sigma$, with $\operatorname{arity}(\langle a, x \rangle) = \operatorname{arity}(a)$.
- Configurations are $\langle \pi, q, f \rangle \in \operatorname{dom}(t) \times Q \times \mathrm{Reg}$, where $\mathrm{Reg} = R \to \mathcal{P}_{\mathrm{fin}}(N)$. The initial register assignment is $f_I(r) = \emptyset$ for all $r \in R$.
- A rule $a, q, R_0 \to q_0, \dots, q_{n-1}, W_0$ is applicable at $\langle \pi, q, f \rangle$ in tree $t$ when:
  1. $R_0 = W_0 = \emptyset$ and $t(\pi) = a$, or
  2. $t(\pi) = \langle a, x \rangle$ and $x \in f(r)$ for all $r \in R_0$.
  (Notice our proof below keeps $R_0 = W_0 = \emptyset$ rules unchanged and never introduces new $(R_0', W_0') = (\emptyset, \emptyset)$ rules, so it holds verbatim whether clause 2 is read literally as allowing $R_0 = W_0 = \emptyset$ on $\langle a, x \rangle$ or restricted to $(R_0, W_0) \neq (\emptyset, \emptyset)$.)
- On applying the rule at $\pi$ (with $t(\pi) = a$ or $t(\pi) = \langle a, x \rangle$), for each $i \in \{0, \dots, n-1\}$ the resulting configuration at child $\pi \cdot i$ is $\langle \pi \cdot i, q_i, f_\downarrow^{W_0} \rangle$, where (eq. (2), p. 133):
  - if $W_0 = \emptyset$, then $f_\downarrow^{W_0} = f$;
  - if $W_0 \neq \emptyset$ (so $t(\pi) = \langle a, x \rangle$), then
    $$f_\downarrow^{W_0}(l) = \begin{cases} f(l) & \text{if } l \notin W_0, \\ f(l) \cup \{x\} & \text{if } l \in W_0. \end{cases}$$
- A tree $t$ is in $L(A)$ iff there is a valid run $r : \operatorname{dom}(t) \to \mathrm{Config}$ starting at $r(\varepsilon) = \langle \varepsilon, q_I, f_I \rangle$.

*(Open question, §3.4, p. 139:)* Whether the class of languages recognized by **single-assignment** IMs is closed under intersection.

---

## 2. Main Theorem (Equivalence of Multiple-Assignment and Single-Assignment IMs)

**Theorem 1.** *For every multiple-assignment IM $A = \langle \Sigma, N, Q, q_I, R, \delta \rangle$, there exists a single-assignment IM $A' = \langle \Sigma, N, Q, q_I, R', \delta' \rangle$ with $|R'| = 2^{|R|} - 1$ such that $L(A') = L(A)$.*

*(Intuition.)* Because IM registers store finite *sets* of data elements with monotone union-writes and positive membership tests ($x \in f(r)$), rather than single elements as in Kaminski–Francez finite-memory automata, we can track the *exact* set $S \subseteq R$ of registers containing each element $x$ in a single register named $S \in \mathcal{P}(R) \setminus \{\emptyset\}$. When a rule reads $R_0$ and writes $W_0$ on $\langle a, x \rangle$, the machine nondeterministically guesses a subset $S \supseteq R_0$, verifies $x$ is in the single register $S$ (if $S \neq \emptyset$), and writes $x$ into the single register $S \cup W_0$ (if $W_0 \neq \emptyset$).

### Construction

If $R = \emptyset$, then every rule of $A$ already has $R_0 = W_0 = \emptyset$, so $A$ is single-assignment and we take $A' = A$ (noting $|R'| = 0 = 2^0 - 1$).

Assume now $R \neq \emptyset$. Set:
- $R' := \mathcal{P}(R) \setminus \{\emptyset\}$ (finite, since $R$ is finite; $|R'| = 2^{|R|} - 1$).
- $Q' := Q$ and $q_I' := q_I$.
- Define $\delta'$ as follows. For every rule $\rho = (a, q, R_0 \to q_0, \dots, q_{n-1}, W_0) \in \delta$:
  - **Case 1 ($R_0 = \emptyset$ and $W_0 = \emptyset$):** add $(a, q, \emptyset \to q_0, \dots, q_{n-1}, \emptyset)$ to $\delta'$.
  - **Case 2 ($R_0 \neq \emptyset$ or $W_0 \neq \emptyset$):** for every subset $S \subseteq R$ such that $R_0 \subseteq S$, define
    $$R_S' := \begin{cases} \emptyset & \text{if } S = \emptyset, \\ \{S\} & \text{if } S \neq \emptyset, \end{cases}
    \qquad
    W_S' := \begin{cases} \emptyset & \text{if } W_0 = \emptyset, \\ \{S \cup W_0\} & \text{if } W_0 \neq \emptyset, \end{cases}$$
    and add $\rho_S := (a, q, R_S' \to q_0, \dots, q_{n-1}, W_S')$ to $\delta'$.

**Well-formedness and single-assignment property.**
1. In Case 2, if $S \neq \emptyset$ then $S \in R'$, and if $W_0 \neq \emptyset$ then $S \cup W_0$ is a nonempty subset of $R$, so $S \cup W_0 \in R'$.
2. In Case 2, $(R_S', W_S') \neq (\emptyset, \emptyset)$: if $W_0 \neq \emptyset$ then $W_S' \neq \emptyset$, while if $W_0 = \emptyset$ then $R_0 \neq \emptyset$ (by Case 2), hence $S \supseteq R_0$ is nonempty and $R_S' \neq \emptyset$.
3. Every rule in $\delta'$ has $|R_S'| \le 1$ and $|W_S'| \le 1$ (and arity $n = \operatorname{arity}(a)$ preserved), and $\delta'$ is finite since $\delta$ and $\mathcal{P}(R)$ are finite. Thus $A'$ is a valid single-assignment IM.
4. *(Note on the disjoint reading of Definition 8.)* A rule in $\delta'$ has empty read and write sets iff it came from Case 1, i.e., iff the underlying rule in $\delta$ has $R_0 = W_0 = \emptyset$.

---

### Proof of $L(A') \subseteq L(A)$ (Soundness)

Let $t \in L(A')$ and fix an accepting run $r'$ of $A'$ on $t$, writing $r'(\pi) = \langle \pi, q_\pi, f_\pi' \rangle$ for each $\pi \in \operatorname{dom}(t)$. For each $\pi \in \operatorname{dom}(t)$, define $f_\pi : R \to \mathcal{P}_{\mathrm{fin}}(N)$ by
$$f_\pi(l) := \bigcup_{\substack{T \in R' \\ l \in T}} f_\pi'(T) \qquad (l \in R).$$
Since $R'$ is finite and each $f_\pi'(T)$ is finite, $f_\pi(l) \in \mathcal{P}_{\mathrm{fin}}(N)$. Set $r(\pi) := \langle \pi, q_\pi, f_\pi \rangle$.

- **Root:** $q_\varepsilon = q_I' = q_I$, and for every $l \in R$, $f_\varepsilon(l) = \bigcup_{T \ni l} f_\varepsilon'(T) = \bigcup_{T \ni l} \emptyset = \emptyset = f_I(l)$.
- **Transitions:** Let $\pi \in \operatorname{dom}(t)$ and let $\rho' \in \delta'$ be the rule applied by $r'$ at $\pi$.
  - *If $\rho'$ comes from Case 1* (so $\rho' = (a, q_\pi, \emptyset \to q_0, \dots, q_{n-1}, \emptyset)$ from $\rho = \rho' \in \delta$):
    Applicability of $\rho'$ at $\langle \pi, q_\pi, f_\pi' \rangle$ yields the exact same condition for applicability of $\rho$ at $\langle \pi, q_\pi, f_\pi \rangle$ (since both have empty read and write sets and the same symbol $a$, under either reading of Definition 8). For each child $\pi \cdot i$ ($i \in n$), $q_{\pi \cdot i} = q_i$ and $f_{\pi \cdot i}' = f_\pi'$, so $f_{\pi \cdot i} = f_\pi = (f_\pi)_\downarrow^\emptyset$.
  - *If $\rho'$ comes from Case 2* (so $\rho' = \rho_S = (a, q_\pi, R_S' \to q_0, \dots, q_{n-1}, W_S')$ from $\rho = (a, q_\pi, R_0 \to q_0, \dots, q_{n-1}, W_0) \in \delta$ and some $S \subseteq R$ with $R_0 \subseteq S$):
    Since $(R_S', W_S') \neq (\emptyset, \emptyset)$, applicability of $\rho_S$ at $\langle \pi, q_\pi, f_\pi' \rangle$ forces $t(\pi) = \langle a, x \rangle$ for some $x \in N$, and if $S \neq \emptyset$ then $x \in f_\pi'(S)$.
    - *Applicability of $\rho$:* Take any $l \in R_0$. Then $l \in S$ (so $S \neq \emptyset$), hence $x \in f_\pi'(S) \subseteq \bigcup_{T \ni l} f_\pi'(T) = f_\pi(l)$. (If $R_0 = \emptyset$, this holds vacuously.) Thus $\rho$ is applicable at $\langle \pi, q_\pi, f_\pi \rangle$.
    - *Child configurations:* For each $i \in n$, $q_{\pi \cdot i} = q_i$. We check $f_{\pi \cdot i}(l) = (f_\pi)_\downarrow^{W_0}(l)$ for every $l \in R$:
      - If $W_0 = \emptyset$, then $W_S' = \emptyset$, so $f_{\pi \cdot i}' = f_\pi'$, hence $f_{\pi \cdot i}(l) = f_\pi(l) = (f_\pi)_\downarrow^\emptyset(l)$.
      - If $W_0 \neq \emptyset$, then $W_S' = \{S \cup W_0\}$, so $f_{\pi \cdot i}'(S \cup W_0) = f_\pi'(S \cup W_0) \cup \{x\}$ and $f_{\pi \cdot i}'(T) = f_\pi'(T)$ for all $T \in R' \setminus \{S \cup W_0\}$. There are three subcases for $l \in R$:
        1. $l \in W_0$: then $l \in S \cup W_0$, so $f_{\pi \cdot i}(l) = f_\pi(l) \cup \{x\} = (f_\pi)_\downarrow^{W_0}(l)$.
        2. $l \notin S \cup W_0$: then $S \cup W_0$ does not contribute to $f_{\pi \cdot i}(l)$, so $f_{\pi \cdot i}(l) = f_\pi(l) = (f_\pi)_\downarrow^{W_0}(l)$.
        3. $l \in S \setminus W_0$: then $l \in S$ implies $S \neq \emptyset$, so $x \in f_\pi'(S) \subseteq f_\pi(l)$. Because $l \in S \cup W_0$, we get $f_{\pi \cdot i}(l) = f_\pi(l) \cup \{x\} = f_\pi(l) = (f_\pi)_\downarrow^{W_0}(l)$.

Thus $r$ is a valid accepting run of $A$ on $t$, so $t \in L(A)$.

---

### Proof of $L(A) \subseteq L(A')$ (Completeness)

Let $t \in L(A)$ and fix an accepting run $r$ of $A$ on $t$, writing $r(\pi) = \langle \pi, q_\pi, f_\pi \rangle$. For each node $\pi \in \operatorname{dom}(t)$ and each $y \in N$, denote the register profile of $y$ at $\pi$ by
$$S_\pi(y) := \{l \in R : y \in f_\pi(l)\} \subseteq R.$$

We construct an accepting run $r'(\pi) = \langle \pi, q_\pi, f_\pi' \rangle$ of $A'$ on $t$ inductively top-down (by depth $|\pi|$) so that the following two invariants hold at every $\pi \in \operatorname{dom}(t)$:

- **(I1)** For every $y \in N$ and every $T \in R'$, if $y \in f_\pi'(T)$ then $T \subseteq S_\pi(y)$.
- **(I2)** For every $y \in N$, if $S_\pi(y) \neq \emptyset$ then $y \in f_\pi'(S_\pi(y))$.

- **Base case ($\pi = \varepsilon$):** Set $q_\varepsilon' := q_I = q_\varepsilon$ and $f_\varepsilon'(T) := \emptyset$ for all $T \in R'$. Then $r'(\varepsilon) = \langle \varepsilon, q_I', f_I' \rangle$. Since $f_\varepsilon'(T) = \emptyset$ and $S_\varepsilon(y) = \emptyset$ for all $T, y$, both (I1) and (I2) hold vacuously.
- **Inductive step ($\pi \to \pi \cdot i$):** Assume $r'(\pi) = \langle \pi, q_\pi, f_\pi' \rangle$ is defined and satisfies (I1) and (I2). Let $\rho = (a, q_\pi, R_0 \to q_0, \dots, q_{n-1}, W_0) \in \delta$ be the rule applied by $r$ at $\pi$.
  - *Case 1 ($R_0 = W_0 = \emptyset$):* Apply the corresponding Case 1 rule $\rho' = (a, q_\pi, \emptyset \to q_0, \dots, q_{n-1}, \emptyset) \in \delta'$. It is applicable at $r'(\pi)$ because $\rho$ is applicable at $r(\pi)$ with the same symbol and empty read/write sets (under either reading of Definition 8). For each child $\pi \cdot i$ ($i \in n$), the resulting configuration is $r'(\pi \cdot i) = \langle \pi \cdot i, q_i, f_\pi' \rangle$. Since $q_{\pi \cdot i} = q_i$, $f_{\pi \cdot i} = f_\pi$ (so $S_{\pi \cdot i} = S_\pi$), and $f_{\pi \cdot i}' = f_\pi'$, invariants (I1) and (I2) hold at $\pi \cdot i$.
  - *Case 2 ($R_0 \neq \emptyset$ or $W_0 \neq \emptyset$):* Since $\rho$ is applicable at $r(\pi)$ and $(R_0, W_0) \neq (\emptyset, \emptyset)$, we have $t(\pi) = \langle a, x \rangle$ for some $x \in N$ with $x \in f_\pi(l)$ for all $l \in R_0$. Let $S := S_\pi(x) \subseteq R$. Then $R_0 \subseteq S$, so the rule $\rho_S = (a, q_\pi, R_S' \to q_0, \dots, q_{n-1}, W_S')$ lies in $\delta'$.
    - *Applicability of $\rho_S$:* We have $t(\pi) = \langle a, x \rangle$. If $R_S' = \emptyset$, applicability holds vacuously; if $R_S' = \{S\}$, then $S = S_\pi(x) \neq \emptyset$, so by (I2) at $\pi$ we have $x \in f_\pi'(S)$. Hence $\rho_S$ is applicable at $r'(\pi)$.
    - *Child configurations:* For each child $\pi \cdot i$ ($i \in n$), let $f_{\pi \cdot i}' := (f_\pi')_\downarrow^{W_S'}$ and $r'(\pi \cdot i) := \langle \pi \cdot i, q_i, f_{\pi \cdot i}' \rangle$. Clearly $q_{\pi \cdot i} = q_i$.
      - If $W_0 = \emptyset$, then $W_S' = \emptyset$, so $f_{\pi \cdot i}' = f_\pi'$ and $f_{\pi \cdot i} = f_\pi$ (hence $S_{\pi \cdot i} = S_\pi$). Invariants (I1) and (I2) are preserved.
      - If $W_0 \neq \emptyset$, then $W_S' = \{S \cup W_0\}$. Here $f_{\pi \cdot i}(l) = f_\pi(l) \cup \{x\}$ for $l \in W_0$ and $f_{\pi \cdot i}(l) = f_\pi(l)$ for $l \notin W_0$, so
        $$S_{\pi \cdot i}(x) = S_\pi(x) \cup W_0 = S \cup W_0 \neq \emptyset, \qquad S_{\pi \cdot i}(y) = S_\pi(y) \quad (\forall y \neq x).$$
        Meanwhile $f_{\pi \cdot i}'(S \cup W_0) = f_\pi'(S \cup W_0) \cup \{x\}$ and $f_{\pi \cdot i}'(T) = f_\pi'(T)$ for all $T \neq S \cup W_0$.
        - Check (I1) at $\pi \cdot i$: suppose $y \in f_{\pi \cdot i}'(T)$. If $y \neq x$, then $y \in f_\pi'(T)$, so by (I1) at $\pi$, $T \subseteq S_\pi(y) = S_{\pi \cdot i}(y)$. If $y = x$, then either $x \in f_\pi'(T)$ (giving $T \subseteq S_\pi(x) \subseteq S_{\pi \cdot i}(x)$) or $T = S \cup W_0 = S_{\pi \cdot i}(x)$.
        - Check (I2) at $\pi \cdot i$: let $S_{\pi \cdot i}(y) \neq \emptyset$. If $y \neq x$, then $S_\pi(y) = S_{\pi \cdot i}(y) \neq \emptyset$, so by (I2) at $\pi$, $y \in f_\pi'(S_\pi(y)) \subseteq f_{\pi \cdot i}'(S_{\pi \cdot i}(y))$. If $y = x$, then $S_{\pi \cdot i}(x) = S \cup W_0$, and $x \in f_\pi'(S \cup W_0) \cup \{x\} = f_{\pi \cdot i}'(S \cup W_0)$ by definition.

Since every node $\pi \in \operatorname{dom}(t)$ has finite depth, this defines a valid accepting run $r'$ of $A'$ on $t$ (in fact, even if $t$ were infinite). Thus $t \in L(A')$. $\square$

---

## 3. Corollary (Closure of Single-Assignment IMs under Intersection)

**Corollary 2.** *For any two single-assignment (or even multiple-assignment) IMs $A_1, A_2$ over the same signature $\Sigma$ and data domain $N$, there is a single-assignment IM $A'$ with $L(A') = L(A_1) \cap L(A_2)$, having $|Q'| = |Q_1|\,|Q_2|$ states and $|R'| = 2^{|R_1|+|R_2|} - 1$ registers.*

*Proof.* Without loss of generality rename states and registers so $Q_1 \cap Q_2 = \emptyset$ and $R_1 \cap R_2 = \emptyset$. By Theorem 15(2) (CSL 2015, pp. 138–139; under the literal reading of Definition 8, where $R_0 = W_0 = \emptyset$ is applicable on both $a$ and $\langle a, x \rangle$), the product machine $A_1 \times A_2$ with states $Q_1 \times Q_2$, initial state $q_I' = \langle q_{1,I}, q_{2,I} \rangle$, and registers $R_1 \cup R_2$ is a multiple-assignment IM satisfying $L(A_1 \times A_2) = L(A_1) \cap L(A_2)$. Applying Theorem 1 to $A_1 \times A_2$ yields a single-assignment IM $A'$ with $Q' = Q_1 \times Q_2$, $|R'| = 2^{|R_1|+|R_2|} - 1$, and $L(A') = L(A_1 \times A_2) = L(A_1) \cap L(A_2)$. (Under the disjoint reading of Definition 8—where $R_0 = W_0 = \emptyset$ applies only to plain $a$ and $(R_0, W_0) \neq (\emptyset, \emptyset)$ applies only to $\langle a, x \rangle$—restrict the product rule set $\delta'$ of $A_1 \times A_2$ to pairs whose read/write pairs are either both $(\emptyset, \emptyset)$ or both nonempty; then $L(A_1 \times A_2) = L(A_1) \cap L(A_2)$ still holds with the exact same bounds $|Q'| = |Q_1|\,|Q_2|$ and $|R'| = 2^{|R_1|+|R_2|} - 1$.) $\square$

*(Remark on Curry-style IMs, p. 134, eq. (4).)* The same register set $R' = \mathcal{P}(R) \setminus \{\emptyset\}$ works for Curry-style IMs, where $f_\downarrow^{W_0}(l) = f(l) \setminus \{x\}$ for $l \notin W_0$ and $f(l) \cup \{x\}$ for $l \in W_0$: in Case 2, simply replace $W_S'$ by $\{W_0\}$ (when $W_0 \neq \emptyset$) and $\emptyset$ (when $W_0 = \emptyset$). In a Curry-style step on $\langle a, x \rangle$, $x$ is removed from all registers outside $W_0$ and added to all registers in $W_0$, so $S_{\pi \cdot i}(x) = W_0$ and $(f_\pi')_\downarrow^{W_S'}$ removes $x$ from every $T \neq W_0$ and adds $x$ to $W_0$ (when $W_0 \neq \emptyset$), maintaining both $f_{\pi \cdot i}(l) = (f_\pi)_\downarrow^{W_0}(l)$ and (I1)–(I2) verbatim.
