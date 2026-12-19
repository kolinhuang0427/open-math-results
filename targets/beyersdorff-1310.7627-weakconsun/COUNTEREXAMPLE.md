# Counterexample to Question `que:weakconsun`: Weakly $k$-Consistent Sets Are Not Closed Under Union

- **Target:** Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (2014-02-17), §4.4, Question `que:weakconsun` (L2485–2487; `def:minconsis` L2466–2468; `def:weak-consistency` L2471–2473).
- **Answer:** **NO** — for **every** $k \in \mathbb{N}_0$, there exists $F \in \mathcal{USAT}$ and two weakly $k$-consistent sets $\mathcal{P}_1, \mathcal{P}_2$ for $F$ such that $\mathcal{P}_1 \cup \mathcal{P}_2$ is **not** weakly $k$-consistent for $F$.

*(Note: in `def:minconsis` L2467, the clause `for all \vp \in \Pass holds \bot \notin \vp * F` clearly means `for all \vp \in \PP`.)*

---

## 1. Smallest Explicit Counterexample ($k = 1$, $F = A_3$)

Let $V = \{a, b, c\}$ and let $F = A_3$ be the unsatisfiable full clause-set containing all $2^3 = 8$ clauses of length $3$ over $V$. Note that a partial assignment $\varphi$ with $\mathrm{var}(\varphi) \subseteq V$ satisfies $\bot \notin \varphi * A_3$ if and only if $n(\varphi) \le 2$.

Define:
$$\mathcal{P}_1 := \{\emptyset,\; \langle a \mapsto 0 \rangle,\; \langle a \mapsto 1 \rangle,\; \langle b \mapsto 0 \rangle,\; \langle b \mapsto 1 \rangle,\; \langle c \mapsto 0 \rangle,\; \langle c \mapsto 1 \rangle\},$$
$$\mathcal{P}_2 := \{\emptyset,\; \langle a \mapsto 0, b \mapsto 0 \rangle,\; \langle a \mapsto 0, b \mapsto 1 \rangle,\; \langle a \mapsto 1 \rangle,\; \langle c \mapsto 0 \rangle,\; \langle c \mapsto 1 \rangle\}.$$

**Verification that $\mathcal{P}_1$ is weakly $1$-consistent for $A_3$:**
1. Nonempty, $\mathrm{var}(\mathcal{P}_1) = \{a, b, c\} \subseteq \mathrm{var}(A_3)$, and every $\varphi \in \mathcal{P}_1$ has $n(\varphi) \le 1 < 3$, so $\bot \notin \varphi * A_3$.
2. The 6 nonempty elements are pairwise incomparable, so every maximal chain has the form $\emptyset \subsetneq \varphi$ and has length $2 - 1 = 1 \ge 1$.
3. The only non-maximal element is $\emptyset$, and for every $v \in \{a, b, c\}$ and $\varepsilon \in \{0, 1\}$, $\langle v \mapsto \varepsilon \rangle \in \mathcal{P}_1$.

**Verification that $\mathcal{P}_2$ is weakly $1$-consistent for $A_3$:**
1. Nonempty, $\mathrm{var}(\mathcal{P}_2) = \{a, b, c\} \subseteq \mathrm{var}(A_3)$, and every $\varphi \in \mathcal{P}_2$ has $n(\varphi) \le 2 < 3$, so $\bot \notin \varphi * A_3$.
2. The 5 nonempty elements form an antichain ($\langle a \mapsto 0, b \mapsto 0 \rangle$ and $\langle a \mapsto 0, b \mapsto 1 \rangle$ disagree on $b$, both disagree with $\langle a \mapsto 1 \rangle$ on $a$, and $\{a, b\}$ is incomparable with $\{c\}$). Hence every maximal chain has the form $\emptyset \subsetneq \varphi$ and has length $2 - 1 = 1 \ge 1$.
3. The only non-maximal element is $\emptyset$, and every single-variable assignment over $\{a, b, c\}$ is extended by some element of $\mathcal{P}_2$:
   - $\langle a \mapsto 0 \rangle, \langle b \mapsto 0 \rangle \subseteq \langle a \mapsto 0, b \mapsto 0 \rangle$;
   - $\langle b \mapsto 1 \rangle \subseteq \langle a \mapsto 0, b \mapsto 1 \rangle$;
   - $\langle a \mapsto 1 \rangle, \langle c \mapsto 0 \rangle, \langle c \mapsto 1 \rangle \in \mathcal{P}_2$.

**Failure of $\mathcal{P}_1 \cup \mathcal{P}_2$:**
The assignment $\varphi := \langle a \mapsto 0 \rangle$ lies in $\mathcal{P}_1 \subseteq \mathcal{P}_1 \cup \mathcal{P}_2$ and is **non-maximal** in $\mathcal{P}_1 \cup \mathcal{P}_2$ because $\langle a \mapsto 0 \rangle \subsetneq \langle a \mapsto 0, b \mapsto 0 \rangle \in \mathcal{P}_2$. However, for $v = c \in \mathrm{var}(A_3) \setminus \mathrm{var}(\varphi)$ and $\varepsilon = 0$, no element $\varphi' \in \mathcal{P}_1 \cup \mathcal{P}_2$ satisfies $\langle a \mapsto 0, c \mapsto 0 \rangle \subseteq \varphi'$. Therefore $\mathcal{P}_1 \cup \mathcal{P}_2$ is **not** weakly $1$-consistent for $A_3$. $\blacksquare$

*(Remark: The failure occurs precisely because a maximal element of $\mathcal{P}_1$ can become non-maximal in $\mathcal{P}_1 \cup \mathcal{P}_2$ when covered by a larger element of $\mathcal{P}_2$, triggering the universal extension requirement for all remaining variables.)*

---

## 2. General Counterexample for Every $k \in \mathbb{N}_0$

### Case $k = 0$ ($F = A_2$)
Let $V = \{a, b\}$ and let $F = A_2$ be the full clause-set of all $2^2 = 4$ clauses of length $2$ over $V$ (so $\bot \notin \varphi * A_2 \iff n(\varphi) \le 1$). Set
$$\mathcal{P}_1 := \{\emptyset\}, \qquad \mathcal{P}_2 := \{\langle a \mapsto 0 \rangle\}.$$
Both are nonempty antichains of consistent partial assignments, so every maximal chain has length $0 \ge 0$ and there are no non-maximal elements; hence both are weakly $0$-consistent for $A_2$. In $\mathcal{P}_1 \cup \mathcal{P}_2 = \{\emptyset, \langle a \mapsto 0 \rangle\}$, the element $\emptyset$ is non-maximal, yet no element extends $\langle a \mapsto 1 \rangle$. Thus $\mathcal{P}_1 \cup \mathcal{P}_2$ is not weakly $0$-consistent for $A_2$.

### Case $k \ge 1$ ($F = A_{k+2}$)
Let $V = \{x_1, \dots, x_{k-1}, a, b, c\}$ ($|V| = k + 2$) and let $F = A_{k+2}$ be the full clause-set of all $2^{k+2}$ clauses of length $k + 2$ over $V$ (so $\bot \notin \varphi * A_{k+2} \iff n(\varphi) \le k + 1$).

Let $\theta_0 := \langle x_1 \mapsto 0, \dots, x_{k-1} \mapsto 0, a \mapsto 0, b \mapsto 0 \rangle$ and $\theta_1 := \langle x_1 \mapsto 0, \dots, x_{k-1} \mapsto 0, a \mapsto 0, b \mapsto 1 \rangle$ (both of size $k + 1$), and set $U := \{\theta_0, \theta_1\}$. Define:
$$\mathcal{P}_1 := \{\varphi \in \mathcal{PASS} : \mathrm{var}(\varphi) \subseteq V \text{ and } n(\varphi) \le k\},$$
$$\mathcal{P}_2 := \{\varphi \in \mathcal{P}_1 : n(\varphi) \le k - 1\} \;\cup\; \{\varphi \in \mathcal{P}_1 : n(\varphi) = k \text{ and } \varphi \not\subset \theta_0,\; \varphi \not\subset \theta_1\} \;\cup\; U.$$
*(Note that for $k = 1$, $\{x_1, \dots, x_{k-1}\} = \emptyset$ and this reduces identically to Section 1.)*

**Check $\mathcal{P}_1$:** Every $\varphi \in \mathcal{P}_1$ has $n(\varphi) \le k < k + 2$, so $\bot \notin \varphi * A_{k+2}$; $\mathcal{P}_1$ is nonempty ($\emptyset \in \mathcal{P}_1$). The maximal elements are precisely those with $n(\varphi) = k$, and since $\mathcal{P}_1$ is downward-closed, every maximal chain has exact length $k$. Every non-maximal $\varphi$ has $n(\varphi) \le k - 1$, so $\varphi \cup \langle v \mapsto \varepsilon \rangle \in \mathcal{P}_1$ for all $v \in V \setminus \mathrm{var}(\varphi)$ and $\varepsilon \in \{0, 1\}$. Thus $\mathcal{P}_1$ is weakly $k$-consistent for $A_{k+2}$.

**Check $\mathcal{P}_2$:**
1. *Minimal consistency:* $\emptyset \in \mathcal{P}_2$ (since $0 \le k - 1$), $\mathrm{var}(\mathcal{P}_2) \subseteq V$, and every $\varphi \in \mathcal{P}_2$ has $n(\varphi) \le k + 1 < k + 2$, so $\bot \notin \varphi * A_{k+2}$.
2. *Maximal chains have length $\ge k$ (in fact, exactly $k$):* Since $\mathcal{P}_2$ contains *all* partial assignments on $V$ of sizes $0, 1, \dots, k - 1$, any maximal chain $K$ in $\mathcal{P}_2$ must contain one element of each size $0, 1, \dots, k - 1$ (otherwise a missing-size subset of the smallest element in $K$ of larger size could be inserted into $K$, contradicting maximality). Furthermore, the largest element of $K$ cannot have size $k - 1$ because every size-$(k-1)$ assignment $\varphi$ has at least one proper extension in $\mathcal{P}_2$: if $c \notin \mathrm{var}(\varphi)$, then $\varphi \cup \langle c \mapsto 0 \rangle$ has size $k$ and is neither a subset of $\theta_0$ nor of $\theta_1$ (since $c \notin \mathrm{var}(\theta_0) \cup \mathrm{var}(\theta_1)$); if $c \in \mathrm{var}(\varphi)$, then $\varphi$ already assigns $c$, so picking any $v \in V \setminus \mathrm{var}(\varphi)$ gives $\varphi \cup \langle v \mapsto 0 \rangle \in \mathcal{P}_2$ (likewise neither a subset of $\theta_0$ nor of $\theta_1$). Every element of size $k$ in $\mathcal{P}_2$ is incomparable with $U$ (by definition) and every element of $U$ has size $k + 1$ (and $\theta_0, \theta_1$ disagree on $b$), so the maximum element of $K$ has size $k$ or $k + 1$. Thus $|K| = k + 1$, giving chain length $k$.
3. *Non-maximal extension condition:* Let $\varphi \in \mathcal{P}_2$ be non-maximal; by (2), $n(\varphi) \le k - 1$. Let $v \in V \setminus \mathrm{var}(\varphi)$ and $\varepsilon \in \{0, 1\}$, and set $\psi := \varphi \cup \langle v \mapsto \varepsilon \rangle$ (so $n(\psi) \le k$).
   - If $n(\psi) \le k - 1$, then $\psi \in \mathcal{P}_2$ directly.
   - If $n(\psi) = k$ and $\psi \not\subset \theta_0, \psi \not\subset \theta_1$, then $\psi \in \mathcal{P}_2$ directly.
   - If $n(\psi) = k$ and $\psi \subset \theta_\beta$ for some $\beta \in \{0, 1\}$, then $\theta_\beta \in U \subseteq \mathcal{P}_2$ satisfies $\psi \subset \theta_\beta$.
   Hence $\mathcal{P}_2$ is weakly $k$-consistent for $A_{k+2}$.

**Failure of $\mathcal{P}_1 \cup \mathcal{P}_2$:**
We have $\mathcal{P}_1 \cup \mathcal{P}_2 = \mathcal{P}_1 \cup U$. Consider
$$\varphi := \langle x_1 \mapsto 0, \dots, x_{k-1} \mapsto 0, a \mapsto 0 \rangle \in \mathcal{P}_1 \subseteq \mathcal{P}_1 \cup \mathcal{P}_2.$$
Then $n(\varphi) = k$, and $\varphi$ is **non-maximal** in $\mathcal{P}_1 \cup \mathcal{P}_2$ because $\varphi \subsetneq \theta_0 \in U \subseteq \mathcal{P}_1 \cup \mathcal{P}_2$. For $v = c \in V \setminus \mathrm{var}(\varphi)$ and $\varepsilon = 0$, the assignment $\varphi \cup \langle c \mapsto 0 \rangle$ has size $k + 1$ and assigns $c$, whereas every element of $\mathcal{P}_1$ has size $\le k$ and neither $\theta_0$ nor $\theta_1$ assigns $c$. Hence no $\varphi' \in \mathcal{P}_1 \cup \mathcal{P}_2$ satisfies $\varphi \cup \langle c \mapsto 0 \rangle \subseteq \varphi'$. Therefore $\mathcal{P}_1 \cup \mathcal{P}_2$ is **not** weakly $k$-consistent for $A_{k+2}$. $\blacksquare$

---

## 3. Exact Verification

[`verify.py`](verify.py) (stdlib-only, zero `float`, zero `ast.Div`, zero `ast.FloorDiv`, zero `random`) exhaustively verifies:
- `def:minconsis` and `def:weak-consistency` (including exact enumeration of **all** maximal chains in $(\mathcal{P}, \subsetneq)$, non-maximal extension checks over all $v \in \mathrm{var}(F) \setminus \mathrm{var}(\varphi)$ and $\varepsilon \in \{0, 1\}$, and non-falsification of all clauses in $F$) for $\mathcal{P}_1$, $\mathcal{P}_2$, and failure of $\mathcal{P}_1 \cup \mathcal{P}_2$ for:
  - $k = 0$ on $A_2$,
  - $k = 1$ on $A_3$,
  - $k = 2$ on $A_4$,
  - $k = 3$ on $A_5$.
- *(Note: even for $k = 3$, $|V| = 5$, $|\mathcal{P}_1| = 131$ — verified directly in under 1 second!)*
