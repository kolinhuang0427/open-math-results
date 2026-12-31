# Disproof of Conjecture 3.7 of Baumann & Ulbricht (*JAIR* 66, 2019)

## Statement (Verbatim, *JAIR* 66, 2019, §3.2, p. 1107)
> **Conjecture 3.7.** Let $F$ be an AF. If $S$ is a minimal argument-based $\mathrm{stb}$-$\mathrm{cred}$-diagnosis of $F$, then there is a minimal $\mathrm{stb}$-$\mathrm{scep}$-diagnosis $S'$ of $F$, s.t. $S \subseteq S'$.

By Definitions 2.1(3), 2.2, 2.3, and 3.2 (pp. 1102–1105):
- An argumentation framework (AF) is a finite non-empty directed graph $G = (A, R)$.
- $E \subseteq A$ is a *stable extension* ($E \in \mathrm{stb}(G)$) iff $E$ is conflict-free ($\forall a, b \in E,\, (a, b) \notin R$) and $E^\oplus_G := E \cup \{b \in A \mid \exists a \in E,\, (a, b) \in R\} = A$.
- For $S \subseteq A$, $G_S := (A \setminus S,\, R \cap ((A \setminus S) \times (A \setminus S)))$ is the subframework obtained by deleting $S$.
- $S$ is an *argument-based $\mathrm{stb}$-$\mathrm{cred}$-diagnosis* of $G$ iff $\bigcup \mathrm{stb}(G_S) \neq \emptyset$.
- $S$ is an *argument-based $\mathrm{stb}$-$\mathrm{scep}$-diagnosis* of $G$ iff $\bigcap \mathrm{stb}(G_S) \neq \emptyset$, with the convention $\bigcap \emptyset := \emptyset$.
- *Minimal* means $\subseteq$-minimal. (Note: since $S$ is a set of arguments and $S \subseteq S'$, $S'$ is necessarily also an argument-based $\mathrm{stb}$-$\mathrm{scep}$-diagnosis, matching the paragraph heading on p. 1106: *"So let us start with argument-based ones."*)

## Counterexample ($|A| = 7$, $|R| = 17$, self-loop-free, weakly connected)
Let $G = (A, R)$ with $A = \{0, 1, 2, 3, 4, 5, 6\}$ and the 17 directed attacks:
$$
R = \{(0,3),(0,5),\,(1,2),\,(2,0),(2,1),(2,3),(2,4),\,(3,1),(3,2),(3,4),(3,5),\,(4,0),(4,5),\,(5,2),(5,3),(5,4),(5,6)\}.
$$
Equivalently, out-neighbors (`u -> N^+(u)`) and in-neighbors (`u <- N^-(u)`):
| $u$ | $N^+(u)$ | $N^-(u)$ |
|---:|---|---|
| 0 | $\{3, 5\}$ | $\{2, 4\}$ |
| 1 | $\{2\}$ | $\{2, 3\}$ |
| 2 | $\{0, 1, 3, 4\}$ | $\{1, 3, 5\}$ |
| 3 | $\{1, 2, 4, 5\}$ | $\{0, 2, 5\}$ |
| 4 | $\{0, 5\}$ | $\{2, 3, 5\}$ |
| 5 | $\{2, 3, 4, 6\}$ | $\{0, 3, 4\}$ |
| 6 | $\emptyset$ | $\{5\}$ |

Take $S = \{0\}$. Note $G$ is finite, non-empty, weakly connected, and has **no self-attacks** (so it is a valid counterexample both in the paper's general AF class and under the stricter irreflexive-AF convention).

## Complete Self-Contained Proof

### Step 1: $\mathrm{stb}(G) = \emptyset$
Suppose for contradiction that $E \in \mathrm{stb}(G)$. Because $N^-(6) = \{5\}$ and $N^+(6) = \emptyset$, covering $6$ forces either $5 \in E$ or $6 \in E$.
- **Case $5 \in E$:** Since $N^+(5) = \{2, 3, 4, 6\}$ and $(0, 5) \in R$, conflict-freeness yields $E \subseteq \{1, 5\}$. Then $0 \notin E$ and $N^-(0) \cap \{1, 5\} = \{2, 4\} \cap \{1, 5\} = \emptyset$, so $0 \notin E^\oplus_G$, contradiction.
- **Case $6 \in E$:** Since $(5, 6) \in R$, $5 \notin E$. To cover $5$, $E$ must intersect $N^-(5) = \{0, 3, 4\}$:
  - If $0 \in E$: since $N^+(0) = \{3, 5\}$ and $N^-(0) = \{2, 4\}$, $E \subseteq \{0, 1, 6\}$, which leaves $4 \notin E^\oplus_G$ (as $N^-(4) = \{2, 3, 5\}$).
  - If $3 \in E$: since $N^+(3) = \{1, 2, 4, 5\}$ and $(0, 3) \in R$, $E \subseteq \{3, 6\}$, which leaves $0 \notin E^\oplus_G$ (as $N^-(0) = \{2, 4\}$).
  - If $4 \in E$: since $N^+(4) = \{0, 5\}$ and $N^-(4) = \{2, 3, 5\}$, $E \subseteq \{1, 4, 6\}$, which leaves $3 \notin E^\oplus_G$ (as $N^-(3) = \{0, 2, 5\}$).

Hence $\mathrm{stb}(G) = \emptyset$.

### Step 2: $S = \{0\}$ is a minimal argument-based $\mathrm{stb}$-$\mathrm{cred}$-diagnosis of $G$
In $G_{\{0\}}$ (vertex set $\{1, 2, 3, 4, 5, 6\}$), the set $\{1, 5\}$ is conflict-free (neither $(1, 5)$ nor $(5, 1)$ lies in $R$) and satisfies $\{1, 5\}^\oplus_{G_{\{0\}}} = \{1, 5\} \cup \{2\} \cup \{2, 3, 4, 6\} = \{1, 2, 3, 4, 5, 6\}$, so $\{1, 5\} \in \mathrm{stb}(G_{\{0\}})$. (In fact $\mathrm{stb}(G_{\{0\}}) = \{\{1, 5\}, \{3, 6\}\}$, so $\bigcup \mathrm{stb}(G_{\{0\}}) = \{1, 3, 5, 6\} \neq \emptyset$ and $\bigcap \mathrm{stb}(G_{\{0\}}) = \emptyset$.) Thus $\{0\}$ is a $\mathrm{stb}$-$\mathrm{cred}$-diagnosis of $G$. Its only proper subset is $\emptyset$, which is not a $\mathrm{stb}$-$\mathrm{cred}$-diagnosis by Step 1 ($\bigcup \mathrm{stb}(G) = \emptyset$). Therefore $S = \{0\}$ is $\subseteq$-minimal.

### Step 3: $\{3\}$, $\{4\}$, and $\{5\}$ are each argument-based $\mathrm{stb}$-$\mathrm{scep}$-diagnoses of $G$
We check that each singleton deletion yields a unique (non-empty) stable extension:
- **$G_{\{3\}}$ (vertices $\{0,1,2,4,5,6\}$):** $\{1, 4, 6\}$ is conflict-free (edges among $\{1,4,6\}$: none) and $\{1,4,6\}^\oplus = \{1,4,6\} \cup \{2\} \cup \{0,5\} = \{0,1,2,4,5,6\}$. For uniqueness, let $E \in \mathrm{stb}(G_{\{3\}})$. Since $N^-_{G_{\{3\}}}(6) = \{5\}$ and $N^+_{G_{\{3\}}}(6) = \emptyset$:
  - If $5 \in E$, then $E \subseteq \{1, 5\}$ (as $N^+(5) \supseteq \{2, 4, 6\}$ and $(0, 5) \in R$), missing $0$ (as $N^-(0) = \{2, 4\}$).
  - So $6 \in E$ and $5 \notin E$. To cover $5$, $E$ must intersect $N^-_{G_{\{3\}}}(5) = \{0, 4\}$. If $0 \in E$, then $E \subseteq \{0, 1, 6\}$, missing $4$ (as $N^-(4) \cap \{0, 1, 6\} = \emptyset$). Thus $4 \in E$, forcing $E \subseteq \{1, 4, 6\}$, and to cover $2$ (not attacked by $4$ or $6$), $1 \in E$. So $E = \{1, 4, 6\}$.
  Hence $\mathrm{stb}(G_{\{3\}}) = \{\{1, 4, 6\}\}$ and $\bigcap \mathrm{stb}(G_{\{3\}}) = \{1, 4, 6\} \neq \emptyset$.
- **$G_{\{4\}}$ (vertices $\{0,1,2,3,5,6\}$):** $\{0, 1, 6\}$ is conflict-free and $\{0,1,6\}^\oplus = \{0,1,6\} \cup \{3,5\} \cup \{2\} = \{0,1,2,3,5,6\}$. For uniqueness, let $E \in \mathrm{stb}(G_{\{4\}})$.
  - If $5 \in E$, then $E \subseteq \{1, 5\}$, missing $0$.
  - So $6 \in E$ and $5 \notin E$, forcing $E \cap \{0, 3\} \neq \emptyset$. If $3 \in E$, then $E \subseteq \{3, 6\}$, missing $0$. Thus $0 \in E$, forcing $E \subseteq \{0, 1, 6\}$, and to cover $2$, $1 \in E$. So $E = \{0, 1, 6\}$.
  Hence $\mathrm{stb}(G_{\{4\}}) = \{\{0, 1, 6\}\}$ and $\bigcap \mathrm{stb}(G_{\{4\}}) = \{0, 1, 6\} \neq \emptyset$.
- **$G_{\{5\}}$ (vertices $\{0,1,2,3,4,6\}$):** $\{2, 6\}$ is conflict-free and $\{2,6\}^\oplus = \{2,6\} \cup \{0,1,3,4\} = \{0,1,2,3,4,6\}$. For uniqueness, let $E \in \mathrm{stb}(G_{\{5\}})$. Since $6$ is unattacked in $G_{\{5\}}$, $6 \in E$. If $2 \in E$, then $E \subseteq \{2, 6\}$ (as $N^+(2) = \{0,1,3,4\}$), giving $E = \{2, 6\}$. Otherwise $2 \notin E$, so $E \subseteq \{0, 1, 3, 4, 6\}$:
  - If $0 \in E$, then $E \subseteq \{0, 1, 6\}$ (as $(0,3),(2,0),(4,0) \in R$), missing $4$.
  - If $3 \in E$, then $E \subseteq \{3, 6\}$, missing $0$.
  - If $4 \in E$, then $E \subseteq \{1, 4, 6\}$, missing $3$.
  - Otherwise $E \subseteq \{1, 6\}$, missing $0, 3, 4$.
  Hence $\mathrm{stb}(G_{\{5\}}) = \{\{2, 6\}\}$ and $\bigcap \mathrm{stb}(G_{\{5\}}) = \{2, 6\} \neq \emptyset$.

### Step 4: No minimal $\mathrm{stb}$-$\mathrm{scep}$-diagnosis $S'$ of $G$ contains $S = \{0\}$
Let $S' \subseteq A$ be any subset with $0 \in S'$.
- **Case 1 ($S' \cap \{3, 4, 5\} \neq \emptyset$):** Pick $x \in S' \cap \{3, 4, 5\}$. Since $0 \in S' \setminus \{x\}$, we have $\{x\} \subsetneq S'$. By Step 3, $\{x\}$ is a $\mathrm{stb}$-$\mathrm{scep}$-diagnosis of $G$, so $S'$ is **not minimal**.
- **Case 2 ($S' \cap \{3, 4, 5\} = \emptyset$):** Let $B := A \setminus S'$. Then $\{3, 4, 5\} \subseteq B \subseteq \{1, 2, 3, 4, 5, 6\}$.
  - Consider $E_1 := B \cap \{3, 6\}$. It is non-empty ($3 \in E_1$) and conflict-free (neither $(3, 6)$ nor $(6, 3)$ is in $R$). Since $3 \in E_1$ attacks $\{1, 2, 4, 5\}$, we have $E_1 \cup \{1, 2, 4, 5\} \supseteq \{1, 2, 3, 4, 5\} \cup (B \cap \{6\}) \supseteq B$, so $(E_1)^\oplus_{G_{S'}} = B$ and $E_1 \in \mathrm{stb}(G_{S'})$.
  - Consider $E_2 := B \cap \{1, 5\}$. It is non-empty ($5 \in E_2$) and conflict-free (neither $(1, 5)$ nor $(5, 1)$ is in $R$). Since $5 \in E_2$ attacks $\{2, 3, 4, 6\}$, we have $E_2 \cup \{2, 3, 4, 6\} \supseteq \{2, 3, 4, 5, 6\} \cup (B \cap \{1\}) \supseteq B$, so $(E_2)^\oplus_{G_{S'}} = B$ and $E_2 \in \mathrm{stb}(G_{S'})$.
  - Because $\{3, 6\} \cap \{1, 5\} = \emptyset$, we have $\bigcap \mathrm{stb}(G_{S'}) \subseteq E_1 \cap E_2 = \emptyset$. Thus $S'$ is **not** a $\mathrm{stb}$-$\mathrm{scep}$-diagnosis of $G$.

Hence no minimal argument-based $\mathrm{stb}$-$\mathrm{scep}$-diagnosis $S'$ of $G$ satisfies $S \subseteq S'$, disproving Conjecture 3.7. $\square$

*(Remark: The exact same AF $G$ also shows that the minimal argument-based $\mathrm{stb}$-$\mathrm{cred}$-diagnoses of $G$ are $\{0\}, \{3\}, \{4\}, \{5\}$, while the minimal argument-based $\mathrm{stb}$-$\mathrm{scep}$-diagnoses are $\{3\}, \{4\}, \{5\}$. Moreover, $G$ is edge-minimal on $7$ vertices for this counterexample with $S = \{0\}$ — deleting any of the $17$ attacks destroys the counterexample property, as verified in `verify.py`.)*

## Verification
Run `.venv/bin/python targets/baumann-ulbricht-jair11791-conj3.7-stb-diag/verify.py`.
