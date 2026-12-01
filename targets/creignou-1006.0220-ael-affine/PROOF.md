# Proof: Exact $\oplus\mathrm{L}$-Completeness of Affine Autoepistemic Logic (`EXP(B)`, `MEMB(B)`, `MEMC(B)`, `arXiv:1006.0220`)

## Theorem

Let $B$ be any finite set of Boolean functions such that $[B \cup \{0, 1\}] = \mathcal{L}$ (equivalently $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$, i.e., $[B] \in \{\mathcal{L}_2, \mathcal{L}_0, \mathcal{L}_1, \mathcal{L}_3, \mathcal{L}\}$). Then the expansion existence problem $\mathrm{EXP}(B)$, consistent expansion existence $\mathrm{EXP}^*(B)$, brave reasoning $\mathrm{MEMB}(B)$, and cautious reasoning $\mathrm{MEMC}(B)$ for $B$-autoepistemic logic (`arXiv:1006.0220v1`, `ae_logic.tex`, Sections 2–3) are all **$\oplus\mathrm{L}$-complete** under deterministic logspace many-one reductions $\le_m^{\log}$.

---

## Step 1: Clone Equivalence and Single-Occurrence Ternary XOR over $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$

Every $g \in B \subseteq \mathcal{L}$ has the unique $\mathbb{F}_2$-affine representation $g(z_1, \dots, z_r) = c_g \oplus \bigoplus_{k \in S_g} z_k \pmod 2$ for fixed $c_g \in \{0, 1\}$ and $S_g \subseteq \{1, \dots, r\}$. If every $g \in B$ had $|S_g| \le 1$, then $B \subseteq \mathcal{N}$ and $[B \cup \{0, 1\}] \subseteq \mathcal{N} \subsetneq \mathcal{L}$. Conversely, if $B \subseteq \mathcal{L}$ contains some $g$ with $|S_g| \ge 2$:
- Pick distinct $j_1, j_2 \in S_g$ and fix a single auxiliary atom $t$ (anchored to $1$ by $t \in \Sigma$ in Step 4). If $|S_g|$ is even ($\ge 2$), substitute $j_1 \mapsto x$, $j_2 \mapsto y$, and $j \mapsto t$ for **every** $j \notin \{j_1, j_2\}$ (both remaining essential coordinates in $S_g \setminus \{j_1, j_2\}$ and any dummy coordinates $j \notin S_g$). Since $|S_g \setminus \{j_1, j_2\}|$ is even, when $t = 1$ all $t$'s cancel modulo $2$, giving $h_2(x, y) = c_g \oplus x \oplus y$ in which $x$ and $y$ each occur **once**; then $\mathrm{xor3}_B^{(t)}(x, y, z) := h_2(h_2(x, y), z)$ equals $x \oplus y \oplus z$ whenever $t = 1$, and $x, y, z$ each occur **once**.
- If $|S_g|$ is odd ($\ge 3$), pick distinct $j_1, j_2, j_3 \in S_g$ and identify all $j \notin \{j_1, j_2, j_3\}$ with a single auxiliary atom $t$ (later anchored to $1$ by axiom $t \in \Sigma$), obtaining $h_3(x, y, z) = c' \oplus x \oplus y \oplus z$ ($c' := (c_g \oplus |S_g \setminus \{j_1, j_2, j_3\}|) \bmod 2$ when $t = 1$) in which $x, y, z$ each occur once. If $c' = 0$, set $\mathrm{xor3}_B^{(t)}(x, y, z) := h_3(x, y, z)$; if $c' = 1$, set $\mathrm{xor3}_B^{(t)}(x, y, z) := h_3(h_3(x, y, z), t, t)$, which equals $x \oplus y \oplus z$ whenever $t = 1$ and still uses $x, y, z$ once each.

Thus $[B \cup \{0, 1\}] = \mathcal{L} \iff \mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$.

---

## Step 2: Deterministic Logspace Linearization of $(\Sigma, \varphi)$

Given $\Sigma = \{\phi_1, \dots, \phi_k\} \subseteq \mathcal{L}_L(B)$ (and optionally a query formula $\varphi \in \mathcal{L}_L(B)$ for $\mathrm{MEMB}(B)$ / $\mathrm{MEMC}(B)$) over propositional variables $X = \{x_1, \dots, x_{n_0}\}$:
Let $\mathcal{F} := \Sigma$ (for $\mathrm{EXP}, \mathrm{EXP}^*$) or $\mathcal{F} := \Sigma \cup \{\varphi\}$ (for $\mathrm{MEMB}, \mathrm{MEMC}$), and let $\mathrm{SF}^L(\mathcal{F})$ be the set of all $L$-prefixed subformulas occurring in $\mathcal{F}$ (deduplicated up to syntactic AST equality). Partition $\mathrm{SF}^L(\mathcal{F})$ by tracking $\mathrm{SF}^L(\Sigma)$ vs $\mathrm{SF}^L(\varphi) \setminus \mathrm{SF}^L(\Sigma)$.

Introduce one fresh variable $y_\psi$ for each non-atomic $L\psi \in \mathrm{SF}^L(\mathcal{F})$ ($\psi \notin X$), plus (when a query $\varphi$ is present) one fresh variable $y_\varphi$, and set $z_\psi := \psi$ if $\psi \in X$ else $y_\psi$. Let:
- $\mathbf{x} := (x_1, \dots, x_{n_0}, y_{\psi_1}, \dots, y_{\psi_t}, [y_\varphi]) \in \mathbb{F}_2^n$;
- $J_{\mathcal{F}} \subseteq \{1, \dots, n\}$: the coordinate indices $j$ of $\mathbf{x}$ corresponding to $z_\psi$ for $L\psi \in \mathrm{SF}^L(\mathcal{F})$ (`m_L := |J_{\mathcal{F}}|`), and $J_\Sigma \subseteq J_{\mathcal{F}}$ the subset coming from $\mathrm{SF}^L(\Sigma)$;
- $\mathbf{y} = (y_j)_{j \in J_{\mathcal{F}}} \in \mathbb{F}_2^{m_L}$, where $y_j \in \{0, 1\}$ encodes $L x_j$ vs $\neg L x_j$.

Form the linear equation system over $\mathbb{F}_2$:
1. For each axiom $\phi_i \in \Sigma$ (`1 \le i \le k`): replace every maximal $L$-subformula $L\psi \in \mathrm{SF}^q(\phi_i)$ by $L z_\psi$, and assert $\phi_i' = 1 \pmod 2$ (`\Sigma`-rows).
2. For each non-atomic $L\psi \in \mathrm{SF}^L(\mathcal{F})$: assert the definitional equation $y_\psi \oplus \psi' = 0 \pmod 2$, where $\psi'$ replaces maximal $L$-subformulas $L\chi \in \mathrm{SF}^q(\psi)$ by $L z_\chi$ (`def`-rows).
3. If a query $\varphi$ is present: assert $y_\varphi \oplus \varphi' = 0 \pmod 2$ (`def`-row for $y_\varphi$).

Write the subsystem formed by $\Sigma$-rows together with `def`-rows for $\mathrm{SF}^L(\Sigma)$ as $A_\Sigma \mathbf{x}_\Sigma \oplus B_\Sigma \mathbf{y}_\Sigma = C_\Sigma$, and the full system (including `def`-rows for $\mathrm{SF}^L(\varphi)$ and $y_\varphi$) as:
$$A \mathbf{x} \oplus B_{\mathrm{mat}} \mathbf{y} = C \pmod 2.$$

**Logspace Computability:** In any AST formula tree $F$ over $B \subseteq \mathcal{L}$ with maximal $L$-subformulas treated as leaves, each internal gate node $u$ applies $g_u(z_1, \dots, z_r) = c_{g_u} \oplus \bigoplus_{a \in S_{g_u}} z_a$. Because $F$ is a tree and $\oplus$ is linear, the coefficient of leaf symbol $v$ in $F$ equals the parity ($\bmod 2$) of leaves labeled $v$ whose root-to-leaf path enters every ancestor gate $u$ at an active index $a \in S_{g_u}$, and the constant term equals the parity ($\bmod 2$) of nodes $u$ with $c_{g_u} = 1$ whose root-to-$u$ path uses active edges. Comparing AST subtrees for equality and walking root-to-node paths take deterministic logspace $O(\log(|\Sigma| + |\varphi|))$.

**Correctness (`arXiv:1006.0220`, `L653–660` & Def `def:modelsL`):**
Because every new variable $y_\psi$ (`\psi \in \mathrm{SF}^L(\Sigma)`) is uniquely determined by its acyclic `def`-row $y_\psi = \psi'$ in terms of $X$ and $\mathbf{y}_\Sigma$, consistent $\Sigma$-full sets $\Lambda$ are in bijection with consistent full sets $\Lambda'$ of the $L$-atomic $\Sigma$-system $A_\Sigma \mathbf{x}_\Sigma \oplus B_\Sigma \mathbf{y}_\Sigma = C_\Sigma$. Moreover, adding the fresh variables $y_\psi$ (`L\psi \in \mathrm{SF}^L(\varphi) \setminus \mathrm{SF}^L(\Sigma)`) and $y_\varphi$ via their acyclic `def`-rows extends each assignment on $\mathbf{x}_\Sigma$ uniquely without constraining $X$ or changing $\mathrm{rowspace}(A_\Sigma)$ on $\mathbf{x}_\Sigma$-coordinates, and mirrors Definition `def:modelsL` (`L257–266`) inductively up to $y_\varphi$: $\Sigma \cup \Lambda \models_L \varphi$ iff $e_{y_\varphi} \in \mathrm{rowspace}(A)$ and $x_{y_\varphi} = 1$ in the induced consistent assignment!

---

## Step 3: Combined $\mathbb{F}_2$-Linear System Characterization (`EXP*(B), EXP(B), MEMB(B), MEMC(B) \in \oplus\mathrm{L}`)

Write $\mathrm{FEAS}_2(M, b) \in \{0, 1\}$ for the predicate that $M z = b \pmod 2$ has a solution over $\mathbb{F}_2$. By Buntrock–Damm–Hertrampf–Meinel (1992, *Math. Systems Theory* **25**(3):223–237), $\mathrm{FEAS}_2$ is $\oplus\mathrm{L}$-complete and $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$ (in particular $\oplus\mathrm{L} = \mathrm{co}\text{-}\oplus\mathrm{L}$).

1. **Inconsistent Stable Expansion (`lem:inconsistent-expansion`, `L315–330`):**
   $\mathcal{L}_L(B)$ is a stable expansion of $\Sigma$ iff $\Sigma \cup \mathrm{SF}^L(\Sigma)$ is inconsistent, iff setting $\mathbf{y}_\Sigma = \mathbf{1}$ makes $A_\Sigma \mathbf{x}_\Sigma = B_\Sigma \mathbf{1} \oplus C_\Sigma$ infeasible, i.e., iff $\neg \mathrm{FEAS}_2(A_\Sigma,\, B_\Sigma \mathbf{1} \oplus C_\Sigma)$.

2. **Combined-System Characterization of Consistent Full Sets:**
   Let $S_{\mathrm{det}} := \{j \in J_{\mathcal{F}} : e_j \in \mathrm{rowspace}(A)\} = \{j \in J_{\mathcal{F}} : \mathrm{FEAS}_2(A^T, e_j) = 1\}$. Consider the combined linear system over $(\mathbf{x}, \mathbf{y}) \in \mathbb{F}_2^{n + m_L}$:
   $$(M_{\mathrm{comb}}, C_{\mathrm{comb}}): \quad \begin{cases} A \mathbf{x} \oplus B_{\mathrm{mat}} \mathbf{y} = C, & \\ x_j \oplus y_j = 0 & \text{for every } j \in S_{\mathrm{det}}, \\ y_j = 0 & \text{for every } j \in J_{\mathcal{F}} \setminus S_{\mathrm{det}}. \end{cases}$$

   **Claim.** *Solutions $(\mathbf{x}, \mathbf{y})$ of $(M_{\mathrm{comb}}, C_{\mathrm{comb}})$ project surjectively on $\mathbf{y}_\Sigma$ onto all consistent $\Sigma$-full sets $\Lambda'_{\mathbf{y}_\Sigma}$ (and uniquely extend $\mathbf{y}$ to $\mathrm{SF}^L(\varphi)$ via Definition `def:modelsL`, forcing $x_{y_\varphi}$ to equal $\llbracket \Sigma \cup \Lambda_{\mathbf{y}_\Sigma} \models_L \varphi \rrbracket$ whenever $e_{y_\varphi} \in \mathrm{rowspace}(A)$).*

   *Proof.*
   - ($\Rightarrow$) Given any solution $(\mathbf{x}, \mathbf{y})$ of $(M_{\mathrm{comb}}, C_{\mathrm{comb}})$: $A\mathbf{x} = B_{\mathrm{mat}}\mathbf{y} \oplus C$ proves consistency of $\Sigma \cup \Lambda_{\mathbf{y}_\Sigma}$. For each $j \in S_{\mathrm{det}}$, writing $e_j = A^T\lambda_j$, every solution $\mathbf{x}'$ of $A\mathbf{x}' = B_{\mathrm{mat}}\mathbf{y} \oplus C$ satisfies $x'_j = \lambda_j^T(B_{\mathrm{mat}}\mathbf{y} \oplus C) = x_j = y_j$; hence $A\mathbf{x}' = B_{\mathrm{mat}}\mathbf{y} \oplus C \models x_j$ iff $y_j = 1$. For each $j \in J_{\mathcal{F}} \setminus S_{\mathrm{det}}$, there exists $\mathbf{z} \in \ker(A)$ with $z_j = 1$, so $\mathbf{x}$ and $\mathbf{x} \oplus \mathbf{z}$ both satisfy $A\mathbf{x}' = B_{\mathrm{mat}}\mathbf{y} \oplus C$ while differing at $j$; hence $x_j$ is not entailed, matching $y_j = 0$. By bottom-up induction on nesting depth of $L$ in $\mathrm{SF}^L(\mathcal{F})$, $(y_j)$ satisfies Definition `def:full-set` on $\mathrm{SF}^L(\Sigma)$ and Definition `def:modelsL` on $\mathrm{SF}^L(\varphi)$. Finally, $\Sigma \cup \Lambda_{\mathbf{y}_\Sigma} \models_L \varphi$ holds iff every solution $\mathbf{x}'$ of $A\mathbf{x}' = B_{\mathrm{mat}}\mathbf{y} \oplus C$ has $x'_{y_\varphi} = 1$, i.e., iff $e_{y_\varphi} \in \mathrm{rowspace}(A)$ and $x_{y_\varphi} = 1$.
   - ($\Leftarrow$) Conversely, for any consistent $\Sigma$-full set $\Lambda$, extending $\mathbf{y}$ uniquely to $J_{\mathcal{F}} \setminus J_\Sigma$ by Definition `def:modelsL` (`y_j = 1` iff $\Sigma \cup \Lambda \models_L \psi_j$) and picking any model $\mathbf{x}$ of $A\mathbf{x} = B_{\mathrm{mat}}\mathbf{y} \oplus C$ satisfies $x_j = y_j$ for all $j \in S_{\mathrm{det}}$ and $y_j = 0$ for all $j \notin S_{\mathrm{det}}$. $\square$

3. **Deciding All Four Problems in $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$:**
   - **$\mathrm{EXP}^*(B) \in \oplus\mathrm{L}$:** accept iff $\mathrm{FEAS}_2(M_{\mathrm{comb}}, C_{\mathrm{comb}}) = 1$.
   - **$\mathrm{EXP}(B) \in \oplus\mathrm{L}$:** accept iff $\neg\mathrm{FEAS}_2(A_\Sigma, B_\Sigma\mathbf{1}\oplus C_\Sigma)$ or $\mathrm{FEAS}_2(M_{\mathrm{comb}}, C_{\mathrm{comb}}) = 1$.
   - **$\mathrm{MEMB}(B) \in \oplus\mathrm{L}$:** accept iff $\neg\mathrm{FEAS}_2(A_\Sigma, B_\Sigma\mathbf{1}\oplus C_\Sigma)$, or both $\mathrm{FEAS}_2(A^T, e_{y_\varphi}) = 1$ and $\mathrm{FEAS}_2(M_{\mathrm{comb}} \cup \{x_{y_\varphi} = 1\}) = 1$.
   - **$\mathrm{MEMC}(B) \in \oplus\mathrm{L}$:** reject iff EITHER ($\mathrm{FEAS}_2(A^T, e_{y_\varphi}) = 0$ and $\mathrm{FEAS}_2(M_{\mathrm{comb}}, C_{\mathrm{comb}}) = 1$) OR ($\mathrm{FEAS}_2(A^T, e_{y_\varphi}) = 1$ and $\mathrm{FEAS}_2(M_{\mathrm{comb}} \cup \{x_{y_\varphi} = 0\}) = 1$).
   Since the deterministic logspace transducer generates $(M_{\mathrm{comb}}, C_{\mathrm{comb}})$ on the fly using $O(\log |\mathcal{F}|)$ work tape and calls $\mathrm{FEAS}_2$, $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$ places all four problems in **$\oplus\mathrm{L}$**.

---

## Step 4: Direct Constant-Free $\oplus\mathrm{L}$-Hardness Across $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$

To prove $\oplus\mathrm{L}$-hardness under $\le_m^{\log}$ cleanly for every finite $B$ with $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$ (including bases without $0$ or $1$, avoiding the edge case where `0 -> Lf` in `ae_logic.tex L304` alters an inconsistent theory $\Sigma = \{0\}$), reduce directly from the $\oplus\mathrm{L}$-complete problem $\mathrm{FEAS}_2$ (`M x = b` over $\mathbb{F}_2$, $m$ equations in $n$ variables $x_1, \dots, x_n$):

Introduce two fresh variables $t$ (`true` anchor) and $f$ (`false` proxy inside $Lf$), add the singleton axiom $t \in \Sigma_M$, and obtain $\mathrm{xor3}_B^{(t)}(u, v, w) \equiv u \oplus v \oplus w$ from Step 1 (a constant-size $B$-formula where $u, v, w$ each appear once and $t$ serves as true-anchor if needed).
- For each equation $\bigoplus_{j \in I_i} x_j = b_i$ (`1 \le i \le m`), we require $\bigoplus_{j \in I_i} x_j \oplus (1 \oplus b_i) = 1 \pmod 2$:
  - Let $L_i$ be the list of variables $[x_j : j \in I_i]$, plus $[t]$ if $b_i = 0$ (representing $+1$).
  - If $|L_i|$ is even, append $Lf$ (`= 0` in every consistent expansion), so $|L_i| \ge 1$ is always odd (e.g., an infeasible `0 = 1` row yields $L_i = [Lf]$).
  - Combine $L_i$ via a balanced ternary tree of $\mathrm{xor3}_B^{(t)}$ (splitting any odd list of length $\ge 3$ recursively into three odd sublists, each $\le \lceil |L_i|/3 \rceil + 1$, giving $O(\log |L_i|)$ depth) into $\phi_i \in \mathcal{L}_L(B)$ (`\phi_i \equiv 1 \oplus b_i \oplus \bigoplus_{j \in I_i} x_j` whenever $t = 1$ and $Lf = 0$).
- Set $\Sigma_M := \{t\} \cup \{\phi_1, \dots, \phi_m\} \subseteq \mathcal{L}_L(B)$ (built in deterministic logspace, size $O((n+m) \cdot m)$).

**Correctness:**
- Look at $\Sigma_M \cup \mathrm{SF}^L(\Sigma_M)$: because $\mathrm{xor3}_B^{(t)}(u,v,w)$ equals $u \oplus v \oplus w$ whenever $t = 1$, under the assignment $t = 1$, $Lf = 1$, and $x_1 = \dots = x_n = 1$, every odd-length XOR $\phi_i$ evaluates to $1 \oplus \dots \oplus 1 = 1$. Therefore $\Sigma_M \cup \mathrm{SF}^L(\Sigma_M)$ is **always consistent**, so $\Sigma_M$ never admits the inconsistent expansion ($\mathrm{EXP}^*(\Sigma_M) \iff \mathrm{EXP}(\Sigma_M)$).
- Since $f$ never appears outside $Lf$, in every consistent $\Sigma_M$-full set $\Lambda$ we have $\neg Lf \in \Lambda$ (`Lf = 0`), while $t \in \Sigma_M$ forces $t = 1$. Thus consistent stable expansions of $\Sigma_M$ correspond to solutions of $M\mathbf{x} = b$, giving:
  1. $\mathrm{FEAS}_2 \le_m^{\log} \mathrm{EXP}^*(B)$ and $\mathrm{FEAS}_2 \le_m^{\log} \mathrm{EXP}(B)$ via $M\mathbf{x} = b \mapsto \Sigma_M$;
  2. $\mathrm{FEAS}_2 \le_m^{\log} \mathrm{MEMB}(B)$ via $M\mathbf{x} = b \mapsto (\Sigma_M, t)$ (`t` belongs to every expansion iff one exists);
  3. $\overline{\mathrm{FEAS}_2} \le_m^{\log} \mathrm{MEMC}(B)$ via $M\mathbf{x} = b \mapsto (\Sigma_M, f)$ (`f` is never in a consistent expansion, and $\Sigma_M$ has no inconsistent expansion, so $f$ belongs to all expansions iff none exist).
Since $\oplus\mathrm{L} = \mathrm{co}\text{-}\oplus\mathrm{L}$, all four problems $\mathrm{EXP}(B)$, $\mathrm{EXP}^*(B)$, $\mathrm{MEMB}(B)$, and $\mathrm{MEMC}(B)$ are **$\oplus\mathrm{L}$-complete** under $\le_m^{\log}$. $\blacksquare$
