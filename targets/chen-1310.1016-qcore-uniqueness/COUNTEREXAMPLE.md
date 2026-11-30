# Counterexample: Non-Isomorphic Q-Cores of a 4-Element Digraph

**Status:** Counterexample, verified by exact computation (not peer review).
**Target:** [TARGET.md](TARGET.md) — First question of Section 6 in Hubie Chen, Florent R. Madelaine, and Barnaby D. Martin, *"Quantified Constraints and Containment Problems"*, *Logical Methods in Computer Science* **11**(3:9) (2015), `arXiv:1310.1016v3` (`L1206–1208`), and the Q-core uniqueness / greedy-containment conjecture of Madelaine–Martin (`arXiv:1204.5981v1` `L1528–1532`).

---

## 1. Counterexample Statement

Consider the relational signature $\sigma = \langle E \rangle$ consisting of a single binary relation symbol $E$ (directed graphs with self-loops permitted). Define the $4$-element digraph $\mathcal{A}_4 = (\{0, 1, 2, 3\}, E_{\mathcal{A}_4})$ with $9$ directed edges:
$$E_{\mathcal{A}_4} = \{(0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (2, 1), (3, 0), (3, 1)\}.$$

Consider its two $3$-element substructures:
- $\mathcal{B}_1 = (\{0, 1, 2\}, E_1)$ with
  $$E_1 = \{(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 1)\}.$$
- $\mathcal{B}_2' = (\{0, 3, 1\}, E_2')$ with
  $$E_2' = \{(0, 0), (0, 3), (0, 1), (3, 0), (3, 1), (1, 1)\}.$$

**Theorem.** Both $\mathcal{B}_1$ and $\mathcal{B}_2'$ are Q-cores of $\mathcal{A}_4$ (under both arbitrary non-induced substructure inclusion and induced substructure inclusion), and $\mathcal{B}_1 \not\cong \mathcal{B}_2'$.

Consequently, the Q-core of a finite structure is **not** unique up to isomorphism (answering `1310.1016v3` §6 `L1207` negatively), and a Q-core need not sit inside every $\mathrm{pH}$-equivalent substructure of $\mathcal{A}_4$ (refuting `1204.5981v1` `L1528–1532`).

---

## 2. Verification of Each Claim

### 2.1 Containment in $\mathcal{A}_4$
Clearly $\{0, 1, 2\} \subset \{0, 1, 2, 3\}$ with $E_1 = E_{\mathcal{A}_4} \cap \{0,1,2\}^2$, and $\{0, 3, 1\} \subset \{0, 1, 2, 3\}$ with $E_2' = E_{\mathcal{A}_4} \cap \{0,3,1\}^2$ (note $(1, 0), (1, 3), (3, 3) \notin E_{\mathcal{A}_4}$). Thus both $\mathcal{B}_1$ and $\mathcal{B}_2'$ are substructures (in fact, induced substructures) of $\mathcal{A}_4$.

### 2.2 Non-Isomorphism ($\mathcal{B}_1 \not\cong \mathcal{B}_2'$)
In $\mathcal{B}_1$, vertex $0$ is the unique vertex with out-degree $3$, and its in-degree is $1$ (only $(0, 0)$). In $\mathcal{B}_2'$, vertex $0$ is the unique vertex with out-degree $3$, and its in-degree is $2$ ($(0, 0)$ and $(3, 0)$). Hence $\mathcal{B}_1 \not\cong \mathcal{B}_2'$.

### 2.3 $\mathrm{pH}$-Equivalence ($\mathcal{A}_4 \sim_{\mathrm{pH}} \mathcal{B}_1 \sim_{\mathrm{pH}} \mathcal{B}_2'$)
Because $|\mathcal{A}_4|, |\mathcal{B}_1|, |\mathcal{B}_2'| > 1$, equality-free $\mathrm{pH}$ and $\mathrm{pH}$ with equality coincide (`1310.1016v3` `L925`). By Theorem 2 (`theo:main:result`) of `1310.1016v3`, $\mathcal{X} \sim_{\mathrm{pH}} \mathcal{Y}$ holds iff $\mathcal{X}^r \twoheadrightarrow \mathcal{Y}$ and $\mathcal{Y}^s \twoheadrightarrow \mathcal{X}$ for some $r, s \ge 1$.

1. **$\mathcal{A}_4 \twoheadrightarrow \mathcal{B}_1$ ($r = 1$):** Define $g_1 : \{0, 1, 2, 3\} \to \{0, 1, 2\}$ by $(0, 1, 2, 3) \mapsto (0, 1, 2, 0)$. It is surjective onto $\{0, 1, 2\}$, and every edge involving $3$ maps as $(0, 3) \mapsto (0, 0) \in E_1$, $(3, 0) \mapsto (0, 0) \in E_1$, $(3, 1) \mapsto (0, 1) \in E_1$, while edges on $\{0, 1, 2\}$ stay identical.
2. **$\mathcal{A}_4 \twoheadrightarrow \mathcal{B}_2'$ ($r = 1$):** Define $g_2 : \{0, 1, 2, 3\} \to \{0, 3, 1\}$ by $(0, 1, 2, 3) \mapsto (0, 1, 1, 3)$. It is surjective onto $\{0, 3, 1\}$, and maps edges $(0, 2) \mapsto (0, 1) \in E_2'$, $(1, 2) \mapsto (1, 1) \in E_2'$, $(2, 1) \mapsto (1, 1) \in E_2'$, while edges on $\{0, 3, 1\}$ stay identical.
3. **$\mathcal{B}_1^2 \twoheadrightarrow \mathcal{A}_4$ ($s = 2$):** Define $h_1 : \{0, 1, 2\}^2 \to \{0, 1, 2, 3\}$ by
   $$\begin{aligned}
   h_1(0, 0) = h_1(0, 1) = h_1(1, 0) = h_1(2, 0) &= 0, \\
   h_1(0, 2) &= 3, \\
   h_1(1, 1) = h_1(2, 1) = h_1(2, 2) &= 1, \\
   h_1(1, 2) &= 2.
   \end{aligned}$$
   Check every edge $((u_1, v_1), (u_2, v_2))$ of $\mathcal{B}_1^2$ (i.e. $(u_1, u_2) \in E_1$ and $(v_1, v_2) \in E_1$):
   - Surjectivity: $h_1(0,0)=0, h_1(1,1)=1, h_1(1,2)=2, h_1(0,2)=3$.
   - If $h_1(u_1, v_1) = 0$: since $(0, y) \in E_{\mathcal{A}_4}$ for all $y \in \{0, 1, 2, 3\}$, $(h_1(u_1, v_1), h_1(u_2, v_2)) \in E_{\mathcal{A}_4}$ holds automatically.
   - If $(u_1, v_1) = (0, 2)$ ($h_1 = 3$): out-neighbors of $2$ in $\mathcal{B}_1$ must have $v_2 = 1$, and $h_1(u_2, 1) \in \{0, 1\}$ for all $u_2 \in \{0, 1, 2\}$. Both $(3, 0)$ and $(3, 1)$ lie in $E_{\mathcal{A}_4}$.
   - If $(u_1, v_1) \in \{(1,1), (2,1), (2,2)\}$ ($h_1 = 1$): out-neighbors of $\{1, 2\}$ in $\mathcal{B}_1$ stay inside $\{1, 2\}$, so $(u_2, v_2) \in \{1, 2\}^2$, where $h_1(u_2, v_2) \in \{1, 2\}$. Both $(1, 1)$ and $(1, 2)$ lie in $E_{\mathcal{A}_4}$.
   - If $(u_1, v_1) = (1, 2)$ ($h_1 = 2$): out-neighbors of $1$ lie in $\{1, 2\}$ and out-neighbors of $2$ equal $1$, so $(u_2, v_2) \in \{(1,1), (2,1)\}$, both mapped to $1$. And $(2, 1) \in E_{\mathcal{A}_4}$.
4. **$(\mathcal{B}_2')^2 \twoheadrightarrow \mathcal{A}_4$ ($s = 2$):** Define $h_2 : \{0, 3, 1\}^2 \to \{0, 1, 2, 3\}$ by
   $$\begin{aligned}
   h_2(0, 0) = h_2(0, 1) = h_2(3, 0) = h_2(3, 3) = h_2(3, 1) &= 0, \\
   h_2(0, 3) &= 3, \\
   h_2(1, 0) = h_2(1, 1) &= 1, \\
   h_2(1, 3) &= 2.
   \end{aligned}$$
   Check every edge $((u_1, v_1), (u_2, v_2))$ of $(\mathcal{B}_2')^2$:
   - Surjectivity: $h_2(0,0)=0, h_2(1,0)=1, h_2(1,3)=2, h_2(0,3)=3$.
   - If $h_2(u_1, v_1) = 0$: $(0, y) \in E_{\mathcal{A}_4}$ holds for all $y \in \{0, 1, 2, 3\}$.
   - If $(u_1, v_1) = (0, 3)$ ($h_2 = 3$): out-neighbors of $3$ in $\mathcal{B}_2'$ are $\{0, 1\}$, so $v_2 \in \{0, 1\}$, where $h_2(u_2, v_2) \in \{0, 1\}$ for all $u_2 \in \{0, 3, 1\}$. Both $(3, 0)$ and $(3, 1)$ lie in $E_{\mathcal{A}_4}$.
   - If $(u_1, v_1) \in \{(1, 0), (1, 1)\}$ ($h_2 = 1$): the only out-neighbor of $1$ in $\mathcal{B}_2'$ is $1$, so $u_2 = 1$, where $h_2(1, v_2) \in \{1, 2\}$. Both $(1, 1)$ and $(1, 2)$ lie in $E_{\mathcal{A}_4}$.
   - If $(u_1, v_1) = (1, 3)$ ($h_2 = 2$): $u_2 = 1$ and $v_2 \in \{0, 1\}$, so $(u_2, v_2) \in \{(1,0), (1,1)\}$, both mapped to $1$. And $(2, 1) \in E_{\mathcal{A}_4}$.

Therefore, $\mathcal{A}_4 \sim_{\mathrm{pH}} \mathcal{B}_1 \sim_{\mathrm{pH}} \mathcal{B}_2'$.

### 2.4 Minimality Under Non-Induced Substructure Inclusion

Any proper substructure $\mathcal{C} \subsetneq \mathcal{B}$ of a $3$-element digraph $\mathcal{B} \in \{\mathcal{B}_1, \mathcal{B}_2'\}$ has either $|C| = 1$, $|C| = 2$, or $|C| = 3$ with $E(\mathcal{C}) \subseteq E(\mathcal{B}) \setminus \{e\}$ for some single edge $e \in E(\mathcal{B})$. Because the identity map on a $3$-element vertex set is a surjective homomorphism $\mathcal{C} \twoheadrightarrow \mathcal{B} \setminus \{e\}$, if $\mathcal{C} \sim_{\mathrm{pH}} \mathcal{B}$ then $\mathcal{B} \setminus \{e\}$ satisfies every $\mathrm{pH}$ sentence true in $\mathcal{B}$. We rule out every proper substructure via explicit equality-free $\mathrm{pH}$ sentences:

First note that $\mathcal{B}_1$ (and hence $\mathcal{B}_2' \sim_{\mathrm{pH}} \mathcal{B}_1$) satisfies all of:
- $\phi_1 := \exists x\, E(x, x)$ (witness $x = 0$),
- $\phi_2 := \forall x \exists y\, E(x, y)$ (`0->0, 1->1, 2->1` in $\mathcal{B}_1$),
- $\phi_3 := \forall x \exists y\, E(y, x)$ (`0->0, 0->1, 0->2` in $\mathcal{B}_1$),
- $\phi_4 := \exists x \forall y\, E(x, y)$ (witness $x = 0$),
- $\phi_5 := \forall x \exists y\, (E(x, y) \land E(y, y))$ (`0->0, 1->1, 2->1` in $\mathcal{B}_1$),
- $\phi_6 := \forall x \exists y\, (E(x, y) \land E(y, x))$ (`0<->0, 1<->1, 2<->1` in $\mathcal{B}_1$),
- $\phi_7 := \forall x_1 \forall x_2 \exists y\, (E(x_1, y) \land E(x_2, y))$ (witness $y = 1$ in $\mathcal{B}_2'$, since $N^+_{\mathcal{B}_2'}(v) \ni 1$ for all $v \in \{0, 3, 1\}$; and $\mathcal{B}_1 \sim_{\mathrm{pH}} \mathcal{B}_2'$),

and **fails** both:
- $\psi_1 := \forall x\, E(x, x)$ (fails at $x = 2$ in $\mathcal{B}_1$),
- $\psi_2 := \exists y \forall x\, (E(x, y) \land E(y, x))$ (in $\mathcal{B}_1$: $y=0$ fails $E(1,0)$, $y=1$ fails $E(1,0)$, $y=2$ fails $E(2,2)$).

Now check every proper substructure $\mathcal{C}$:
1. **$|C| = 1$:** The two $1$-element digraphs on $\{c\}$ are separated directly in equality-free $\mathrm{pH}$: $(\{c\}, \emptyset)$ fails $\phi_1 = \exists x\, E(x, x)$ (true in $\mathcal{B}_1, \mathcal{B}_2'$), while $(\{c\}, \{(c, c)\})$ satisfies $\psi_1 = \forall x\, E(x, x)$ (false in $\mathcal{B}_1, \mathcal{B}_2'$). (Under $\mathrm{pH}$ with equality, $|\mathcal{C}^r| = 1 < 3$ also rules out $\mathcal{C}^r \twoheadrightarrow \mathcal{B}_i$.)
2. **$|C| = 2$ (all $16$ digraphs on $\{0, 1\}$):**
   - The $10$ digraphs missing a self-loop, an out-edge at some vertex, or an in-edge at some vertex fail at least one of $\phi_1, \phi_2, \phi_3$.
   - The $4$ digraphs with both self-loops ($\{(0,0),(1,1)\}$, $\{(0,0),(0,1),(1,1)\}$, $\{(0,0),(1,0),(1,1)\}$, and $K_2^\star$) all satisfy $\psi_1 = \forall x\, E(x, x)$, which fails in $\mathcal{B}_1$.
   - The remaining $2$ digraphs ($\{(0,0),(0,1),(1,0)\}$ and $\{(0,1),(1,0),(1,1)\}$) both satisfy $\psi_2 = \exists y \forall x\, (E(x,y) \land E(y,x))$ (witness $y = 0$ and $y = 1$ respectively), which fails in $\mathcal{B}_1$.
   Hence **no** $2$-element digraph is $\mathrm{pH}$-equivalent to $\mathcal{B}_1$ or $\mathcal{B}_2'$.
3. **Single-edge deletions $\mathcal{B}_1 \setminus \{e\}$:**
   - Drop $(0,0), (0,1)$, or $(0,2)$: $\phi_4 = \exists x \forall y\, E(x, y)$ fails.
   - Drop $(2,1)$: $\phi_2 = \forall x \exists y\, E(x, y)$ fails at $x = 2$.
   - Drop $(1,1)$: $\phi_5 = \forall x \exists y\, (E(x, y) \land E(y, y))$ fails at $x = 1$ (only out-neighbor is $2$, which has no loop).
   - Drop $(1,2)$: $\phi_6 = \forall x \exists y\, (E(x, y) \land E(y, x))$ fails at $x = 2$ (only out-neighbor is $1$, and $(1,2)$ is absent).
4. **Single-edge deletions $\mathcal{B}_2' \setminus \{e\}$:**
   - Drop $(0,0), (0,3)$, or $(0,1)$: $\phi_4 = \exists x \forall y\, E(x, y)$ fails.
   - Drop $(1,1)$: $\phi_2 = \forall x \exists y\, E(x, y)$ fails at $x = 1$.
   - Drop $(3,0)$: $\phi_6 = \forall x \exists y\, (E(x, y) \land E(y, x))$ fails at $x = 3$ (only remaining out-neighbor is $1$, and $(1,3)$ is absent).
   - Drop $(3,1)$: $\phi_7 = \forall x_1 \forall x_2 \exists y\, (E(x_1, y) \land E(x_2, y))$ fails for $x_1 = 3, x_2 = 1$ ($N^+(3) = \{0\}$ and $N^+(1) = \{1\}$ are disjoint).

Therefore neither $\mathcal{B}_1$ nor $\mathcal{B}_2'$ has any $\mathrm{pH}$-equivalent proper substructure, so both are genuine Q-cores of $\mathcal{A}_4$ and $\mathcal{B}_1 \not\cong \mathcal{B}_2'$. $\square$

---

## 3. Exact Mechanical Verification

Run:
```bash
.venv/bin/python targets/chen-1310.1016-qcore-uniqueness/verify.py
```
Expected output ends with `PASS`.
