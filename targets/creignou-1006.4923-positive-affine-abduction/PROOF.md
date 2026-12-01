# Proof: $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F}) \in \mathrm{P}$ for Non-$\top$-Reproducing Affine Clones

**Status:** Written proof with self-contained $\mathbb{F}_2$ linear-algebraic algorithm and exact mechanical verification ([`verify.py`](verify.py)), awaiting Gate 2–3 checks (`check`, `watch`, `audit`).

## 1. Theorem Statement

Let $B$ be a finite set of Boolean functions such that $\mathrm{L}_0 \subseteq [B] \subseteq \mathrm{L}$ or $\mathrm{L}_3 \subseteq [B] \subseteq \mathrm{L}$ (in Post's lattice, $[B] \in \{\mathrm{L}_0, \mathrm{L}_3, \mathrm{L}\}$). Then the positive propositional abduction problem with $B$-formula manifestations, $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F})$, belongs to $\mathrm{P}$ (and since it was shown $\oplus\mathrm{L}$-hard in Creignou–Schmidt–Thomas, *J. Logic and Computation* 2012 / `arXiv:1006.4923v1` Section 4.2.3, its complexity matches $\mathrm{P}\text{-}\mathbf{ABD}(B, +\mathcal{Q})$: in $\mathrm{P}$ and $\oplus\mathrm{L}$-hard).

This resolves the open complexity gap between $\oplus\mathrm{L}$-hardness and $\mathrm{NP}$-membership stated in `arXiv:1006.4923v1` (`abduction.tex` `L1152–1168`, `L1607–1613`) and Schmidt (2012, Sections 3.3–3.4, pp. 57 & 62).

## 2. Why the Open Problem Collapses to $\mathrm{P}$

In `arXiv:1006.4923v1`, the authors already established:
1. $\mathrm{P}\text{-}\mathbf{ABD}(B, +\mathcal{Q}) \in \mathrm{P}$ for $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ (`thm:P-abd(PQ)_main`, item 3, citing Nordh–Zanuttini 2008 `Proposition 66`, misnumbered as Theorem 66),
2. $\mathrm{P}\text{-}\mathbf{ABD}(B, +\mathcal{T})$ is $\mathrm{NP}$-complete for $[B] \in \{\mathrm{L}_0, \mathrm{L}_3, \mathrm{L}\}$ (`prop:P-abd(PT)-L0-L3-NP-c`, citing Nordh–Zanuttini `Proposition 70`).

Unlike a positive term $t = \bigwedge_{i \in I} x_i$ (which is a *conjunction* of equations and is not in $\mathcal{L}(B)$ when $[B] \subseteq \mathrm{L}$), **every single $B$-formula $\varphi \in \mathcal{L}(B)$ with $[B] \subseteq \mathrm{L}$ evaluates to a single affine Boolean function over $\mathbb{F}_2$**:
$$\varphi(x) \equiv b_\varphi \oplus \bigoplus_{x \in S_\varphi} x \qquad \text{with } b_\varphi \in \{0,1\},\ S_\varphi \subseteq \mathrm{Vars}(\varphi).$$
Consequently, introducing **one fresh non-hypothesis variable** $q \notin \mathrm{Vars}(\Gamma)$ and appending the single affine constraint $q \leftrightarrow \varphi$ to the knowledge base $\Gamma$ preserves satisfiability and entailment for **every** $E \subseteq A$, reducing $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F})$ directly to the single-positive-literal problem $\mathrm{P}\text{-}\mathbf{ABD}(B \cup \{\top\}, +\mathcal{Q}) \in \mathrm{P}$.

*(Remark on why the circumscription analogy in `1006.4923` `L1612–1613` failed to transfer: in propositional circumscription [Durand–Hermann 2003; Thomas 2009], **all** variables including any auxiliary $q$ are minimized, which makes clause/formula circumscription $\mathrm{coNP}$-complete even when single-literal circumscription is in $\mathrm{P}$. In $\mathrm{P}\text{-}\mathbf{ABD}$, however, $q \notin A$ is **varied** rather than part of the hypothesis set $A$, so $q \leftrightarrow \varphi$ alters neither $A$ nor the set of valid explanations $E \subseteq A$.)*

---

## 3. Proof I (Direct Reduction to `thm:P-abd(PQ)_main`)

Let $\mathcal{P} = (\Gamma, A, \varphi)$ be an instance of $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F})$, where $[B] \in \{\mathrm{L}_0, \mathrm{L}_3, \mathrm{L}\}$, $\Gamma \subseteq \mathcal{L}(B)$, $A \subseteq \mathrm{Vars}(\Gamma)$, and $\varphi \in \mathcal{L}(B)$ satisfies $\mathrm{Vars}(\varphi) \subseteq \mathrm{Vars}(\Gamma) \setminus A$.

**Step 1 (Adjoining $\top$):**
By `lem:constants_sometimes_available` (`1006.4923` `L457`), $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F}) \equiv_{\log}^m \mathrm{P}\text{-}\mathbf{ABD}(B \cup \{\top\}, \mathcal{F})$ (indeed, the forward inclusion $\mathcal{L}(B) \subseteq \mathcal{L}(B \cup \{\top\})$ is the identity map). Moreover, $[\mathrm{L}_0 \cup \{\top\}] = [\mathrm{L}_3 \cup \{\top\}] = \mathrm{L}$, so $[B \cup \{\top\}] = \mathrm{L}$.

**Step 2 (Affine extraction and balanced formula construction):**
Since every connective $g \in B \cup \{\top\}$ belongs to $\mathrm{L}$, each $g$ is of the form $g(y_1,\dots,y_r) \equiv c_g \oplus \bigoplus_{j \in I_g} y_j$ (a fixed finite table determined solely by the finite basis $B$). Evaluating the formula tree of $\varphi$ modulo $2$ in polynomial time yields the affine normal form
$$\varphi \equiv b_\varphi \oplus \bigoplus_{x \in S_\varphi} x, \qquad b_\varphi \in \{0,1\},\ S_\varphi \subseteq \mathrm{Vars}(\varphi).$$
Let $q \notin \mathrm{Vars}(\Gamma)$ be a fresh propositional variable. Since $[B \cup \{\top\}] = \mathrm{L}$, the binary exclusive-or $u \oplus v$ and ternary $u \oplus v \oplus w$ have constant-size $(B \cup \{\top\})$-representations. Building a balanced binary/ternary $\oplus$-tree of logarithmic depth over the leaves $S_\varphi \cup \{q\} \cup (\{\top\} \text{ if } b_\varphi = 0 \text{ else } \emptyset)$ produces in polynomial time a $(B \cup \{\top\})$-formula $\psi_q$ of size polynomial in $|\varphi|$ satisfying
$$\psi_q \equiv \Big(q \oplus 1 \oplus b_\varphi \oplus \bigoplus_{x \in S_\varphi} x\Big) \equiv (q \leftrightarrow \varphi).$$
Define $\Gamma' := \Gamma \cup \{\psi_q\}$ and output $\mathcal{P}' := (\Gamma', A, q)$. Note $A \subseteq \mathrm{Vars}(\Gamma) \subseteq \mathrm{Vars}(\Gamma')$ and $q \in \mathrm{Vars}(\Gamma') \setminus A$, so $\mathcal{P}'$ is a valid instance of $\mathrm{P}\text{-}\mathbf{ABD}(B \cup \{\top\}, +\mathcal{Q})$.

**Step 3 (Exact equivalence of explanations):**
For every subset $E \subseteq A$:
1. *Satisfiability:* Since $q \notin \mathrm{Vars}(\Gamma) \cup \mathrm{Vars}(\varphi) \cup A$, any assignment $\sigma : \mathrm{Vars}(\Gamma) \to \{0,1\}$ satisfying $\Gamma \land E$ extends uniquely via $\sigma(q) := \sigma(\varphi)$ to a satisfying assignment of $\Gamma' \land E$; conversely, restricting any satisfying assignment of $\Gamma' \land E$ to $\mathrm{Vars}(\Gamma)$ satisfies $\Gamma \land E$. Thus $\Gamma' \land E$ is satisfiable if and only if $\Gamma \land E$ is satisfiable.
2. *Entailment:* Because every model of $\Gamma' \land E$ satisfies $\psi_q$, it satisfies $q = \varphi$. Therefore $\Gamma' \land E \models q$ if and only if $\Gamma' \land E \models \varphi$, which (as $q$ appears nowhere in $\Gamma, E, \varphi$) holds if and only if $\Gamma \land E \models \varphi$.

Hence $\mathcal{P}$ has a positive explanation $E \subseteq A$ if and only if $\mathcal{P}'$ has a positive explanation $E \subseteq A$. By `thm:P-abd(PQ)_main` item 3 (`1006.4923` `L1044`), $\mathrm{P}\text{-}\mathbf{ABD}(B \cup \{\top\}, +\mathcal{Q}) \in \mathrm{P}$, so $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F}) \in \mathrm{P}$. (And if desired, applying the reverse direction of `lem:constants_sometimes_available` to $+\mathcal{Q}$ as noted in `1006.4923` `L479` reduces $\mathcal{P}'$ directly into $\mathrm{P}\text{-}\mathbf{ABD}(B, +\mathcal{Q})$.) $\square$

---

## 4. Proof II (Self-Contained Polynomial-Time Algorithm & Witness Extraction)

To eliminate any reliance on external theorem numbering (`Proposition 66` vs `Theorem 66` in `noza08`) and give an explicit constructive witness $E \subseteq A$, we prove every algorithmic step directly over $\mathbb{F}_2$.

Given $\mathcal{P} = (\Gamma, A, \varphi)$ with $[B] \subseteq \mathrm{L}$, let $V = \mathrm{Vars}(\Gamma)$ and $N = |V| + 1$, indexing $V \cup \{q\}$ with a fresh variable $q \notin V$.

### Lemma 1 (Affine Representation & Projection)
Writing each affine formula $\psi \in \Gamma$ in the normal form $\psi \equiv b_\psi \oplus \bigoplus_{v \in S_\psi} v$ ($b_\psi \in \{0,1\}$ as in `L18`/`L34`), the constraint $\psi = 1$ is the single linear equation $\sum_{v \in S_\psi} v = 1 \oplus b_\psi \pmod 2$ over $\mathbb{F}_2$, and the equivalence $\psi_q \equiv (q \leftrightarrow \varphi)$ (i.e., $\psi_q = 1$, matching `L36`) is the single linear equation $q + \sum_{x \in S_\varphi} x = b_\varphi \pmod 2$. Let $S_{\mathrm{full}}$ denote this system of $|\Gamma|+1$ equations over $V \cup \{q\}$.

1. If $S_{\mathrm{full}}$ is inconsistent (checked by Gaussian elimination over $\mathbb{F}_2$), then $\Gamma$ is unsatisfiable and $\mathcal{P}$ has no explanation.
2. Otherwise, perform Gaussian elimination placing all variables in $V \setminus A$ before all variables in $A \cup \{q\}$. Let $S_{\mathrm{proj}}$ be the subset of RREF equations whose leading variable lies in $A \cup \{q\}$ (equivalently, all variables in $V \setminus A$ have coefficient $0$). Because every RREF pivot in $V \setminus A$ can be satisfied uniquely after any assignment to $A \cup \{q\}$ satisfying $S_{\mathrm{proj}}$, the solution set of $S_{\mathrm{proj}}$ on $\{0,1\}^{A \cup \{q\}}$ equals the exact projection of $\mathrm{Sol}(S_{\mathrm{full}})$ onto $A \cup \{q\}$. Consequently, for every $E \subseteq A$, $(\Gamma \land E \text{ SAT and } \Gamma \land E \models \varphi)$ holds if and only if $(S_{\mathrm{proj}} \land E \text{ SAT and } S_{\mathrm{proj}} \land E \models q)$.

### Lemma 2 (Polarity Flip & Reduction to Minimal-Model Existence)
For each $x \in A$, substitute $x = 1 \oplus x'$, obtaining an affine system $S' : A_{\mathrm{mat}} z = b'$ over $\mathbb{F}_2$ on $z = (x'_{A}, q)$ (where $K = |A|+1$). Choosing a positive subset $E \subseteq A$ (assigning $x = 1$ for $x \in E$) corresponds bijectively to setting $x' = 0$ for $x \in E$. Let $W = \mathrm{Sol}(S') \subseteq \{0,1\}^K$. For vectors $\mu, \mu' \in \{0,1\}^K$, write $\mu' < \mu$ for the coordinatewise strict order ($\mu'_i \le \mu_i$ for all $i$, $\mu' \neq \mu$).

**Claim:** *There exists $E \subseteq A$ such that $S' \land \{x' = 0 : x \in E\}$ is satisfiable and entails $q = 1$ if and only if $S'$ admits a coordinatewise-minimal solution $\mu \in W$ with $\mu_q = 1$.*

*Proof:*
- ($\Rightarrow$) Let $E \subseteq A$ be an explanation. Then $W_E := \{\nu \in W : \nu_x = 0 \text{ for all } x \in E\}$ is nonempty and every $\nu \in W_E$ satisfies $\nu_q = 1$. Let $\mu \in W_E$ have minimal Hamming weight among elements of $W_E$. If $\mu' \in W$ satisfies $\mu' \le \mu$, then for every $x \in E$ we have $0 \le \mu'_x \le \mu_x = 0$, so $\mu' \in W_E$; by minimality of $\mu$ in $W_E$, $\mu' = \mu$. Hence $\mu$ is minimal in $W$, and $\mu_q = 1$.
- ($\Leftarrow$) Suppose $\mu \in W$ is coordinatewise minimal in $W$ and $\mu_q = 1$. Define $E := \{x \in A : \mu_x = 0\}$. Then $\mu \in W_E$, so $W_E$ is nonempty. Suppose towards contradiction that some $\mu' \in W_E$ had $\mu'_q = 0$. For all $x \in E$, $\mu'_x = 0 = \mu_x$; for all $x \in A \setminus E$, $\mu_x = 1 \ge \mu'_x$; and $\mu'_q = 0 < 1 = \mu_q$. Thus $\mu' < \mu$ in $W$, contradicting minimality of $\mu$. Hence $S' \land \{x' = 0 : x \in E\}$ entails $q = 1$. $\square$

### Lemma 3 (Standard Form, Connected Components, and Shortest-Hyperpath Criterion; Durand–Hermann 2003)
Put $S'$ into reduced row echelon form over $\mathbb{F}_2$ (which preserves $W$ and its coordinatewise order).

- **Degenerate case (forced constant $q$):** If $q$ is a pivot variable whose RREF row has zero coefficients on all non-pivot variables, then $q = b_{\mathrm{row}}$ in every model of $S'$. Since $S'$ is satisfiable, an explanation exists if and only if $b_{\mathrm{row}} = 1$ (in which case $E = \emptyset$ works).
- **Non-degenerate case ($q$ as a free variable):** Otherwise, if $q$ is initially a pivot variable, its RREF row has a $1$ in some free column $c \in A$; pivoting on $(q\text{-row}, c)$ preserves $\mathrm{Sol}(S')$ and makes $q$ a free variable. Thus, after permuting columns so pivot variables $u$ precede free variables $v$ with $v_0 = q$, $S'$ has the standard form
  $$(I_r \mid B)\begin{pmatrix} u \\ v \end{pmatrix} = b \pmod 2.$$
  Partition the columns and rows of $B$ into connected components of the column-row bipartite incidence graph (`B(i, j) = 1`). Since disconnected blocks share neither variables $u$ nor $v$, $\mathrm{Sol}(S')$ and its coordinatewise minimal elements factor as the Cartesian product over connected components. Let $C_q$ be the connected component of $v_0 = q$, with rows $R_q$ and free columns $F_q$.

**Claim:** *There exists a minimal solution $\mu \in W$ with $\mu_q = 1$ if and only if there exists a row $i \in R_q$ with $b_i = 1$.*

*Proof:*
- ($\Rightarrow$) If $b_i = 0$ for every $i \in R_q$, then assigning $u_i = 0$ ($i \in R_q$) and $v_j = 0$ ($j \in F_q$) satisfies the $C_q$-subsystem and is pointwise strictly smaller on $C_q$ than any solution with $v_0 = q = 1$; combining with any fixed minimal solution on the remaining components shows no solution with $\mu_q = 1$ can be minimal.
- ($\Leftarrow$) Suppose $b_i = 1$ for some $i \in R_q$. By BFS from $j_0 = q$ in the bipartite incidence graph of $B(R_q, F_q)$, find a **shortest** alternating sequence of distinct free columns and distinct rows
  $$j_0 \in F_q,\ i_0 \in R_q,\ j_1 \in F_q,\ i_1 \in R_q,\ \dots,\ j_p \in F_q,\ i_p \in R_q$$
  such that $B(i_t, j_t) = B(i_t, j_{t+1}) = 1$ for $0 \le t < p$, $B(i_p, j_p) = 1$, $b_{i_t} = 0$ for all $0 \le t < p$, and $b_{i_p} = 1$. (Minimality of $p$ ensures $i_0, \dots, i_{p-1}$ all have $b_{i_t} = 0$, that $B(i_t, j_s) = 1$ holds *only* for $s \in \{t, t+1\}$ when $t < p$, and that $B(i_p, j_s) = 1$ holds *only* for $s = p$.)
  Define the free-variable assignment $v^*$ by $v^*_{j_t} = 1$ for $0 \le t \le p$ and $v^*_j = 0$ for all $j \notin \{j_0,\dots,j_p\}$, and let $u^* := b \oplus B v^*$ be its unique extension in $W$. Clearly $u^*_{i_t} = b_{i_t} \oplus (B v^*)_{i_t} = 0 \oplus (1 + 1) = 0$ for $0 \le t < p$ and $u^*_{i_p} = 1 \oplus 1 = 0$, while $\mu^*_q = v^*_{j_0} = 1$.
  To see that $\mu^* = (u^*, v^*)$ is coordinatewise minimal in $W$, suppose $\tilde{\mu} = (\tilde{u}, \tilde{v}) \in W$ satisfies $\tilde{\mu} \le \mu^*$. Then $\mathrm{one}(\tilde{v}) \subseteq \mathrm{one}(v^*) = \{j_0, \dots, j_p\}$, and for each $t \in \{0,\dots,p\}$ we have $0 \le \tilde{u}_{i_t} \le u^*_{i_t} = 0$, hence $\tilde{u}_{i_t} = 0 = u^*_{i_t}$. Thus the difference $\delta := v^* \oplus \tilde{v}$ supported on $J \subseteq \{j_0,\dots,j_p\}$ satisfies $(B\delta)_{i_t} = u^*_{i_t} \oplus \tilde{u}_{i_t} = 0$ for all $0 \le t \le p$. Restricted to rows $(i_0, \dots, i_p)$ and columns $(j_0, \dots, j_p)$, $B$ is $(p+1) \times (p+1)$ **upper bi-diagonal** with $1$s on the main diagonal and superdiagonal, hence invertible over $\mathbb{F}_2$ (determinant $1$). Therefore $\delta = 0$, so $\tilde{v} = v^*$ and $\tilde{\mu} = \mu^*$.
  Returning to $A$, $E := \{x \in A : \mu^*_{x'} = 0\}$ is an explicitly constructed valid positive explanation for $(\Gamma, A, \varphi)$. $\square$

### Complexity
Every step—affine evaluation of $\Gamma$ and $\varphi$, two $\mathbb{F}_2$ Gaussian eliminations on at most $(|\Gamma|+1) \times (|V|+1)$ matrices, and a BFS on the bipartite incidence graph of $B$—runs in polynomial time ($O((|\Gamma| + |V|) \cdot |V|^2)$ bit operations). Combined with the known $\oplus\mathrm{L}$-hardness (`1006.4923` `L1154–1156`), $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F}) \in \mathrm{P}$ and is $\oplus\mathrm{L}$-hard for all $\mathrm{L}_0 \subseteq [B] \subseteq \mathrm{L}$ and $\mathrm{L}_3 \subseteq [B] \subseteq \mathrm{L}$. $\blacksquare$
