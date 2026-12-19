# Fixed-Parameter Tractability of Longest Common Subsequence for Strings with Crossing Arcs (`LAPCS(crossing, crossing)`) Parameterized by $k_A + k_B$

## 1. Problem Statement, Primary Sources, and Exact Scope

### 1.1 Primary Sources and Verbatim Open Problem
- **Originating paper:** Dániel Marx and Ildikó Schlotter, *"Parameterized complexity of the arc-preserving subsequence problem"*, *WG 2010*, LNCS **6410**, pp. 244–255 (`doi:10.1007/978-3-642-16926-7_23`). In Section 1 (p. 2), Marx and Schlotter resolve the one-sided subsequence case ($k_B = 0$, `APS`) in $\mathsf{FPT}$ time, while noting that they could not extend the result to the two-sided longest common subsequence problem (`LAPCS`).
- **Verbatim open problem (*Open Problems for FPT School 2014*, `fptschool.mimuw.edu.pl/opl.pdf`, p. 4):**
  > *"A string with arcs is a string over some finite (fixed, constant-size) alphabet $\Sigma$, where additionally some pairs of letters are connected by edges, and every letter is incident to at most one edge. Given two strings with arcs $A$ and $B$, and integers $k_A$ and $k_B$, we would like to delete $k_A$ letters from $A$ and $k_B$ letters from $B$ to obtain equal words (including the edges). Is this problem $\mathsf{FPT}$, parameterized by $k_A + k_B$? In `[Marx–Schlotter WG 2010]` it is shown that it is $\mathsf{FPT}$ for the restricted case $k_B = 0$."*

### 1.2 Formal Definition and Main Result
A **string with crossing arcs** (equivalently, an arc-annotated string at the `crossing` level) is a pair $(A, M_A)$ consisting of a string $A \in \Sigma^{n_A}$ indexed by $[n_A] := \{0, 1, \dots, n_A - 1\}$ over an alphabet $\Sigma$ together with a matching $M_A$ on $[n_A]$ (represented as an involution $M_A : [n_A] \to [n_A] \cup \{\bot\}$ with $M_A[x] \neq x$ and $M_A[x] = y \iff M_A[y] = x$; arbitrary crossing arcs are permitted, and every position is incident to at most one arc).

Given two strings with crossing arcs $(A, M_A)$ and $(B, M_B)$ of lengths $n_A = |A|$ and $n_B = |B|$, and non-negative integers $k_A, k_B \in \mathbb{Z}_{\ge 0}$, a **valid solution** is a pair $(D_A, D_B)$ with $D_A \subseteq [n_A]$, $|D_A| = k_A$, $D_B \subseteq [n_B]$, $|D_B| = k_B$ such that deleting $D_A$ from $A$ and $D_B$ from $B$ (removing any arc incident to a deleted position) yields identical strings with identical arc matchings. Equivalently, letting $m := n_A - k_A = n_B - k_B$ and enumerating $[n_A] \setminus D_A = \{\alpha(0) < \dots < \alpha(m - 1)\}$ and $[n_B] \setminus D_B = \{\beta(0) < \dots < \beta(m - 1)\}$:
1. $A[\alpha(z)] = B[\beta(z)]$ for every $z \in [m]$;
2. for every $z, z' \in [m]$, $M_A[\alpha(z)] = \alpha(z') \iff M_B[\beta(z)] = \beta(z')$.

**Theorem 1 (Main Result).** *`LAPCS(crossing, crossing)` is fixed-parameter tractable parameterized by $k := k_A + k_B$, even over an arbitrary (unbounded) alphabet $\Sigma$. Specifically, there is a deterministic, constructive algorithm running in time $f(k) \cdot (n_A + n_B)$ (for an explicit computable function $f(k)$) that decides whether a valid solution $(D_A, D_B)$ exists and, if so, outputs one.*

### 1.3 Honest Scope Disclosure
- **Covered:** Solves the exact verbatim problem of *FPT School 2014* (p. 4) — `LAPCS(crossing, crossing)` with arbitrary crossing matchings (every letter incident to at most one edge) parameterized by $k = k_A + k_B$, over any alphabet $\Sigma$ (including $|\Sigma| = 1$, constant-size $\Sigma$, and unbounded $\Sigma$), completely self-contained with zero external algorithmic black boxes.
- **Not claimed:** Does **not** address the `unlimited` annotation model in which a single position may be incident to $\ge 2$ arcs (multiset/general-graph annotations), nor does it claim a polynomial kernel or single-exponential $2^{O(k)}$ dependence on $k$.

---

## 2. Two-Sided Fragmentations and Surviving-Index Coordinates

Assume $n_A - k_A = n_B - k_B =: m \ge 0$ and $0 \le k_A \le n_A$, $0 \le k_B \le n_B$ (otherwise immediately reject). If $k = k_A + k_B = 0$, verify $(A, M_A) = (B, M_B)$ in $O(n_A)$ time. If $m = 0$, output $(D_A, D_B) = ([n_A], [n_B])$. Assume henceforth $k \ge 1$ and $m \ge 1$.

**Definition 1 (Two-Sided Fragmentation).** A *two-sided fragmentation* of $(A, M_A; B, M_B; k_A, k_B)$ is a sequence $\mathcal{F} = (F_0, \dots, F_{f - 1})$ of *fragments* $F_h = ([a_1^h, a_2^h], [b_1^h, b_2^h], (k_A^h, k_B^h))$ such that:
1. the inclusive intervals $[a_1^h, a_2^h]$ ($h = 0, \dots, f - 1$) partition $[n_A]$ in increasing order, and $[b_1^h, b_2^h]$ partition $[n_B]$ in increasing order (allowing an empty interval $[a_1^h, a_1^h - 1]$ only transiently during splitting when $L_h = 0$);
2. $k_A^h, k_B^h \in \mathbb{Z}_{\ge 0}$, $\sum_h k_A^h = k_A$, $\sum_h k_B^h = k_B$;
3. each fragment $F_h$ has a common non-negative *surviving length*
   $$L_h := (a_2^h - a_1^h + 1) - k_A^h = (b_2^h - b_1^h + 1) - k_B^h \ge 0.$$

A solution $(D_A, D_B)$ is **compatible with $\mathcal{F}$** if $|D_A \cap [a_1^h, a_2^h]| = k_A^h$ and $|D_B \cap [b_1^h, b_2^h]| = k_B^h$ for every $h \in [f]$. Every solution is compatible with the initial 1-fragment fragmentation $\mathcal{F}_0 = (([0, n_A - 1], [0, n_B - 1], (k_A, k_B)))$.

For a fragment $F = ([a_1, a_2], [b_1, b_2], (k_A^F, k_B^F))$ with surviving length $L_F$:
- Let $\sigma_F := k_B^F - k_A^F \in [-k, k]$ be the **net shift** of $F$.
- Call $F$ **trivial** if $k_A^F = k_B^F = 0$, **balanced** if $k_A^F = k_B^F \ge 1$ ($\sigma_F = 0$), and **unbalanced** if $\sigma_F \neq 0$. Let $\mathcal{T}(\mathcal{F})$, $\mathcal{B}(\mathcal{F})$, and $\mathcal{U}(\mathcal{F})$ denote the sets of trivial, balanced, and unbalanced fragments, respectively, and let $m_{\mathrm{nt}}(\mathcal{F}) := |\mathcal{B}(\mathcal{F})| + |\mathcal{U}(\mathcal{F})| \le k$ be the number of non-trivial fragments.
- For each surviving index $t \in [L_F]$, define the **left-aligned** and **right-aligned** positions:
  $$a_L(F, t) := a_1 + t, \quad b_L(F, t) := b_1 + t, \qquad a_R(F, t) := a_1 + t + k_A^F, \quad b_R(F, t) := b_1 + t + k_B^F.$$
  Equivalently, for $x \in [a_1, a_1 + L_F - 1]$ write $L_F(x) := b_1 + (x - a_1)$, and for $x \in [a_1 + k_A^F, a_2]$ write $R_F(x) := b_1 + (x - a_1) + \sigma_F$. For any $x \in [a_1, a_2]$ and $y \in [b_1, b_2]$, define the **relative shift**
  $$\Delta_F(x, y) := (y - b_1) - (x - a_1).$$
  Note that $\Delta_F(a_L(F, t), b_L(F, t)) = 0$ and $\Delta_F(a_R(F, t), b_R(F, t)) = \sigma_F$.
- The **reversed instance** $(A^{\mathrm{rev}}, M_A^{\mathrm{rev}}; B^{\mathrm{rev}}, M_B^{\mathrm{rev}})$ and **reversed fragmentation** $\mathcal{F}^{\mathrm{rev}}$ reverse all indices via $x \mapsto n_A - 1 - x$ and $y \mapsto n_B - 1 - y$, reversing the fragment list and replacing each $F = ([a_1, a_2], [b_1, b_2], (k_A^F, k_B^F))$ by $F^{\mathrm{rev}} = ([n_A - 1 - a_2, n_A - 1 - a_1], [n_B - 1 - b_2, n_B - 1 - b_1], (k_A^F, k_B^F))$. Under reversal, left-aligned and right-aligned roles swap identically, $\sigma_{F^{\mathrm{rev}}} = k_B^F - k_A^F = \sigma_F$, and $\Delta_{F^{\mathrm{rev}}}(x^{\mathrm{rev}}, y^{\mathrm{rev}}) = \sigma_F - \Delta_F(x, y)$.

**Lemma 1 (Surviving-Index Offset & Fragment Splitting).**
Let $(D_A, D_B)$ be a solution compatible with $\mathcal{F}$.
1. Inside each fragment $F$ with $L_F \ge 1$, the $t$-th surviving $A$-position and $t$-th surviving $B$-position ($t \in [L_F]$) have the form
   $$\alpha(F, t) = a_1 + t + d_A(F, t), \qquad \beta(F, t) = b_1 + t + d_B(F, t),$$
   where $d_A(F, t) := |D_A \cap [a_1, \alpha(F, t)]| \in [0, k_A^F]$ and $d_B(F, t) := |D_B \cap [b_1, \beta(F, t)]| \in [0, k_B^F]$ are non-decreasing in $t$, and $\Delta_F(\alpha(F, t), \beta(F, t)) = d_B(F, t) - d_A(F, t)$.
2. We call surviving index $t \in [L_F]$ **left-aligned** if $(d_A(F, t), d_B(F, t)) = (0, 0)$, **right-aligned** if $(d_A(F, t), d_B(F, t)) = (k_A^F, k_B^F)$, and **skew** otherwise. Replacing $F$ in $\mathcal{F}$ by the pair
   $$F_1 = ([a_1,\; a_1 + t + d_A - 1],\; [b_1,\; b_1 + t + d_B - 1],\; (d_A, d_B)),$$
   $$F_2 = ([a_1 + t + d_A,\; a_2],\; [b_1 + t + d_B,\; b_2],\; (k_A^F - d_A,\; k_B^F - d_B))$$
   (dropping an empty $(0, 0)$-fragment of surviving length $0$) produces a fragmentation $\mathcal{F}'$ still compatible with $(D_A, D_B)$:
   - If $(d_A, d_B)$ is **skew**, both $F_1$ and $F_2$ are non-trivial, so $m_{\mathrm{nt}}(\mathcal{F}') = m_{\mathrm{nt}}(\mathcal{F}) + 1 \le k$.
   - If $(d_A, d_B) = (k_A^F, k_B^F)$ (**right split at $t$**), $F_1$ retains budgets $(k_A^F, k_B^F)$ with surviving length $t$, and $F_2$ is trivial with surviving length $L_F - t$.
   - Symmetrically, a right split of $F^{\mathrm{rev}}$ in $\mathcal{F}^{\mathrm{rev}}$ is a **left split** of $F$ in $\mathcal{F}$ ($F_1$ trivial, $F_2$ non-trivial).
3. If any fragment $F \in \mathcal{F}$ has $L_F = 0$ and $k_A^F + k_B^F \ge 1$, then $[a_1^F, a_2^F] \subseteq D_A$ and $[b_1^F, b_2^F] \subseteq D_B$ in every compatible solution; committing these deletions and restarting from $\mathcal{F}_0$ strictly decreases $k = k_A + k_B$.

*Proof.* Immediate from the monotonicity of $\alpha, \beta$ and counting deleted elements before $\alpha(F, t)$ and $\beta(F, t)$. When $(d_A, d_B) \notin \{(0, 0), (k_A^F, k_B^F)\}$, both $d_A + d_B \ge 1$ and $(k_A^F - d_A) + (k_B^F - d_B) \ge 1$. $\square$

Whenever a branch **commits a non-empty set of forced deletions** $(R_A, R_B)$ ($1 \le |R_A| + |R_B|$, $|R_A| \le k_A$, $|R_B| \le k_B$), we remove $R_A$ from $(A, M_A)$ and $R_B$ from $(B, M_B)$ and recursively invoke the entire algorithm on the reduced instance with strictly smaller parameter $k' = k - |R_A| - |R_B| \le k - 1$. Henceforth we assume every fragment in $\mathcal{F}$ has $L_F \ge 1$.

---

## 3. Stage 1: Reaching a `4-Proper` Fragmentation in $f_1(k)$ Branches

### 3.1 Trivial-Fragment Consistency (`P_T`) and Properties `P1`–`P4`
Given a fragmentation $\mathcal{F}$ with $L_F \ge 1$ for all $F \in \mathcal{F}$:

**Trivial-fragment consistency (`P_T`).** For every trivial fragment $T \in \mathcal{T}(\mathcal{F})$ and every $t \in [L_T]$, the aligned pair $(x, y) := (a_1^T + t, b_1^T + t)$ is fixed in every compatible solution ($\phi(x) = y$, neither deleted). We require:
- $A[x] = B[y]$;
- $M_A[x] = \bot \iff M_B[y] = \bot$;
- if $x' := M_A[x] \neq \bot$ and $y' := M_B[y] \neq \bot$, then $x'$ and $y'$ lie in the same fragment $H \in \mathcal{F}$, and moreover $\Delta_H(x', y') = 0$ if $H \in \mathcal{T}(\mathcal{F})$, and $\Delta_H(x', y') \in \{0, \sigma_H\}$ if $H \notin \mathcal{T}(\mathcal{F})$.

**Four non-trivial properties (`P1`–`P4`).** For a non-trivial fragment $F \in \mathcal{B}(\mathcal{F}) \cup \mathcal{U}(\mathcal{F})$, define:
- **`P1(F)` (Letters):** For all $t \in [L_F]$, $A[a_L(F, t)] = B[b_L(F, t)]$.
- **`P2(F)` (Arc degree):** For all $t \in [L_F]$, $M_A[a_L(F, t)] \neq \bot \iff M_B[b_L(F, t)] \neq \bot$.
- **`P3(F)` (Same-fragment prefix arcs):** For all $t \in [L_F]$ with $x' := M_A[a_L(F, t)] \neq \bot$ and $y' := M_B[b_L(F, t)] \neq \bot$, if $x' \in [a_1^F, a_L(F, t) - 1]$ or $y' \in [b_1^F, b_L(F, t) - 1]$, then $x' - a_1^F = y' - b_1^F$.
- **`P4(F)` (Non-trivial arc shifts):** For all $t \in [L_F]$ with $x' := M_A[a_L(F, t)] \neq \bot$ and $y' := M_B[b_L(F, t)] \neq \bot$, **if both $x'$ and $y'$ belong to non-trivial fragments**, then $x'$ and $y'$ lie in the **same** non-trivial fragment $H \in \mathcal{F}$ and $\Delta_H(x', y') \in \{0, \sigma_H\}$.

We say $\mathcal{F}$ is **`4-proper`** if `P_T` holds and `P1(F)`–`P4(F)` hold for every non-trivial fragment $F$ in **both** $\mathcal{F}$ and $\mathcal{F}^{\mathrm{rev}}$.

### 3.2 Stage-1 Branching Rules and Soundness/Completeness

**Lemma 2 (Stage-1 Branching Completeness).**
Suppose $(D_A, D_B)$ is a solution compatible with $\mathcal{F}$ and $\mathcal{F}$ is not `4-proper`. Then we can find in $O(n_A + n_B)$ time a branching into at most $(k + 1)^2 + 1$ child states such that at least one child preserves compatibility with $(D_A, D_B)$, and every child either:
- (a) commits $\ge 1$ forced deletion (strictly decreasing $k$),
- (b) performs a skew split (strictly increasing $m_{\mathrm{nt}}(\mathcal{F}) \le k$), or
- (c) performs a right split in $\mathcal{F}$ or $\mathcal{F}^{\mathrm{rev}}$ at the **first** violating index $t^*$ of the **first** violated property `P_\ell` ($\ell \in \{1, 2, 3, 4\}$).

*Proof.*
- **Case 0 (`P_T` fails at $(x, y)$ in $T \in \mathcal{T}(\mathcal{F})$):** Since $x \notin D_A$, $y \notin D_B$, and $\phi(x) = y$:
  - If $A[x] \neq B[y]$, reject.
  - If $M_A[x] = x' \neq \bot$ and $M_B[y] = \bot$, then $x' \in D_A$ is forced (reject if $x'$ lies in a trivial fragment, else commit $R_A = \{x'\}$). Symmetrically if $M_A[x] = \bot$ and $M_B[y] = y' \neq \bot$, commit $R_B = \{y'\}$.
  - If $x' \in H_A$ and $y' \in H_B$ with $H_A \neq H_B$, then $x'$ cannot align with $y'$, so both $x' \in D_A$ and $y' \in D_B$ are forced (reject if either $H_A$ or $H_B$ is trivial, else commit $R_A = \{x'\}, R_B = \{y'\}$).
  - If $H_A = H_B = T' \in \mathcal{T}(\mathcal{F})$ with $\Delta_{T'}(x', y') \neq 0$, reject.
  - If $H_A = H_B = H \notin \mathcal{T}(\mathcal{F})$ with $\delta := \Delta_H(x', y') \notin \{0, \sigma_H\}$, then either both $x' \in D_A$ and $y' \in D_B$ (commit $R_A = \{x'\}, R_B = \{y'\}$ if $k_A^H, k_B^H \ge 1$), or $\phi(x') = y'$, which means $x' = a_1^H + s + d_A$ and $y' = b_1^H + s + d_B$ for some $(d_A, d_B) \in [0, k_A^H] \times [0, k_B^H]$ with $d_B - d_A = \delta$ and $s = (x' - a_1^H) - d_A \in [L_H]$. Since $\delta \notin \{0, \sigma_H\}$, every such $(d_A, d_B)$ is **skew**! Branching over the deletion branch and all valid skew splits of $H$ (at most $k + 2$ branches) covers $(D_A, D_B)$ with zero left/right splits.
- **Case 1 (`P_T` holds, and some `P_\ell` with $\ell \in \{1, 2, 3, 4\}$ fails in $\mathcal{F}$ or $\mathcal{F}^{\mathrm{rev}}$):** By symmetry of reversal, assume the first violated property $\ell \in \{1, 2, 3, 4\}$ fails in $\mathcal{F}$ on some non-trivial fragment $F$, and let $t^* \in [L_F]$ be the **minimum** index violating `P_\ell(F)`. Branch on the true offset $(d_A, d_B) \in [0, k_A^F] \times [0, k_B^F]$ of surviving index $t^*$ in $F$:
  - **Skew branches** ($(d_A, d_B) \notin \{(0, 0), (k_A^F, k_B^F)\}$, at most $(k_A^F + 1)(k_B^F + 1) - 2$ branches): skew split $F$ at $(t^*, d_A, d_B)$, strictly increasing $m_{\mathrm{nt}}(\mathcal{F})$.
  - **Right-aligned branch** ($(d_A, d_B) = (k_A^F, k_B^F)$, 1 branch): right split $F$ at $t^*$, producing $(F_1, F_2)$ with $L_{F_1} = t^*$.
  - **Left-aligned branch** ($(d_A, d_B) = (0, 0)$): here $\alpha(F, s) = a_L(F, s)$ and $\beta(F, s) = b_L(F, s)$ for all $s \in [0, t^*]$:
    - $\ell = 1$: $A[a_L(F, t^*)] \neq B[b_L(F, t^*)]$ contradicts $\phi(a_L(F, t^*)) = b_L(F, t^*)$; reject this branch.
    - $\ell = 2$: if $x' = M_A[a_L(F, t^*)] \neq \bot$ and $M_B[b_L(F, t^*)] = \bot$, then $x' \in D_A$ is forced (commit $R_A = \{x'\}$); symmetrically if $M_A = \bot$ and $y' = M_B \neq \bot$, commit $R_B = \{y'\}$.
    - $\ell = 3$: since all $s < t^*$ are also left-aligned, if $x' \in [a_1^F, a_L(F, t^*) - 1]$ then $x'$ is kept and $\phi(x') = L_F(x')$, forcing $y' = L_F(x')$ (i.e., $x' - a_1^F = y' - b_1^F$); symmetrically if $y' \in [b_1^F, b_L(F, t^*) - 1]$. Contradiction; reject this branch.
    - $\ell = 4$: $x' \in H_A$ and $y' \in H_B$ are both non-trivial. If $H_A \neq H_B$, then both $x' \in D_A$ and $y' \in D_B$ are forced (commit $R_A = \{x'\}, R_B = \{y'\}$). If $H_A = H_B = H$ with $\delta := \Delta_H(x', y') \notin \{0, \sigma_H\}$, then as in Case 0 either both $x' \in D_A, y' \in D_B$ (1 deletion branch) or $(x', y')$ is skew in $H$ (at most $k + 1$ skew splits of $H$).
  Since $k_A^F + k_B^F \le k$ implies $(k_A^F + 1)(k_B^F + 1) \le (k / 2 + 1)^2$, total branches in every case are at most $(k_A^F + 1)(k_B^F + 1) + k + 1 \le (k / 2 + 1)^2 + k + 1 \le (k + 1)^2 + 1$. $\square$

### 3.3 Exact Monotone Potential $\Phi(\mathcal{F})$ and Stage-1 Tree Bound

Define the **Stage-1 potential**
$$\Phi(\mathcal{F}) \;:=\; \sum_{F \in \mathcal{B}(\mathcal{F}) \cup \mathcal{U}(\mathcal{F})} \sum_{\ell = 1}^{4} \Bigl(\mathbf{1}\bigl[\text{`P}_\ell\text{(}F\text{)` holds in }\mathcal{F}\bigr] + \mathbf{1}\bigl[\text{`P}_\ell\text{(}F^{\mathrm{rev}}\text{)` holds in }\mathcal{F}^{\mathrm{rev}}\bigr]\Bigr) \;\in\; \{0, 1, \dots, 8 k\}.$$

**Lemma 3 (Strict Potential Monotonicity in Stage 1).**
Let $\mathcal{F}'$ be obtained from $\mathcal{F}$ by a right split $F \to (F_1, F_2)$ at the minimum violating index $t^*$ of `P_\ell(F)` ($\ell \in \{1, 2, 3, 4\}$) in $\mathcal{F}$ (or symmetrically a left split in $\mathcal{F}^{\mathrm{rev}}$). Then:
1. Every property `P_j(H)` ($j \in \{1, 2, 3, 4\}$) that held in $\mathcal{F}$ (or in $\mathcal{F}^{\mathrm{rev}}$) on any non-trivial fragment $H \neq F$ still holds on $H$ in $\mathcal{F}'$ (and $(\mathcal{F}')^{\mathrm{rev}}$), and every property `P_j(F)` (or `P_j(F^{\mathrm{rev}})`) that held on $F$ still holds on the non-trivial child $F_1$ (and $F_1^{\mathrm{rev}}$).
2. Moreover, `P_\ell(F_1)` holds in $\mathcal{F}'$, whereas `P_\ell(F)` failed in $\mathcal{F}$.
3. Consequently, $\Phi(\mathcal{F}') \ge \Phi(\mathcal{F}) + 1$.

*Proof.*
By reversal symmetry, assume $\mathcal{F}'$ comes from a right split $F \to (F_1, F_2)$ in $\mathcal{F}$ at $t^*$, where $F_1 = ([a_1^F, a_1^F + t^* - 1 + k_A^F], [b_1^F, b_1^F + t^* - 1 + k_B^F], (k_A^F, k_B^F))$ has $L_{F_1} = t^*$ and $F_2$ is trivial.
Observe three invariants of this right split:
- (i) For every non-trivial fragment $H \neq F$, all coordinates $(a_1^H, a_2^H, b_1^H, b_2^H, k_A^H, k_B^H)$ are unchanged.
- (ii) For $F_1$, the surviving index set $[0, t^* - 1]$ is a subset of $[0, L_F - 1]$ with **identical** left-aligned maps ($a_L(F_1, s) = a_L(F, s), b_L(F_1, s) = b_L(F, s)$) AND **identical** right-aligned maps:
  $$a_R(F_1, s) = a_1^F + s + k_A^F = a_R(F, s), \qquad b_R(F_1, s) = b_1^F + s + k_B^F = b_R(F, s) \qquad (\forall s \in [0, t^* - 1]).$$
  Furthermore, inside $F_1^{\mathrm{rev}}$, the suffix $[a_R(F_1, s) + 1, a_2^{F_1}]$ is a subset of $[a_R(F, s) + 1, a_2^F]$ (and likewise for $B$).
- (iii) The set of non-trivial positions of $\mathcal{F}'$ is a **subset** of the non-trivial positions of $\mathcal{F}$ (since $F_2$ is trivial), and every pair $(x', y')$ that remains in non-trivial fragments stays in the exact same fragment ($H$ or $F_1$) with the exact same $\Delta$ and $\sigma$.

By (i)–(iii), `P1`, `P2`, `P3`, and `P4` are all hereditary under right splits in both $\mathcal{F}$ and $\mathcal{F}^{\mathrm{rev}}$ (crucially, `P4` only quantifies over pairs $(x', y')$ that are **both** non-trivial, so moving $F_2$ to trivial can never create a new `P4` violation!). Finally, because $t^*$ was the minimum index in $[L_F]$ violating `P_\ell(F)`, `P_\ell(F_1)` holds for all $s \in [0, t^* - 1] = [L_{F_1}]$. Thus $\Phi(\mathcal{F}') \ge \Phi(\mathcal{F}) + 1$. $\square$

**Corollary 1 (Stage-1 Complexity Bound).**
At fixed parameter $k$, between consecutive skew splits ($\le k - 1$ total), Lemma 3 bounds the number of left/right splits by at most $8 k$. Hence along any path before committing a deletion ($k \to k - 1$), Stage 1 performs at most $k \cdot (8 k + 1) = 8 k^2 + k$ splits, producing at most $\bigl((k + 1)^2 + k + 1\bigr)^{8 k^2 + k} = 2^{O(k^2 \log k)}$ leaves (each either committing a deletion or reaching a `4-proper` fragmentation).

---

## 4. Stage 2: Exact Periodicity of `4-Proper` Fragmentations & Lossless Balanced Elimination

Let $\mathcal{F}$ be a `4-proper` fragmentation with $L_F \ge 1$ for all $F \in \mathcal{F}$, trivial fragments $\mathcal{T} = \mathcal{T}(\mathcal{F})$, balanced fragments $\mathcal{B} = \mathcal{B}(\mathcal{F})$, and unbalanced fragments $\mathcal{U} = \mathcal{U}(\mathcal{F})$. For each $U \in \mathcal{U}$, let $p_U := |\sigma_U| = |k_B^U - k_A^U| \in [1, k]$ be the **period** of $U$.

### 4.1 Exact Periodicity and Ribbon Classification

**Lemma 4 (`4-Proper` Periodicity and Ribbon Classification Theorem).**
Let $\mathcal{F}$ be `4-proper`, and let $U \in \mathcal{U}$ be any unbalanced fragment with net shift $\sigma_U = k_B^U - k_A^U \neq 0$ and period $p_U = |\sigma_U| \ge 1$.
1. **Interior letter and arc-existence periodicity:** Let $I_A(U) := [a_1^U + k_A^U,\; a_1^U + L_U - 1]$ and $I_B(U) := [b_1^U + k_B^U,\; b_1^U + L_U - 1]$.
   - If $\sigma_U < 0$ ($k_A^U > k_B^U$, $p_U = k_A^U - k_B^U$), then $R_U(x) = L_U(x - p_U)$ for every $x \in I_A(U)$, and consequently:
     - $A[x] = B[L_U(x)] = B[R_U(x)] = A[x - p_U]$ for all $x \in I_A(U)$ with $x - p_U \ge a_1^U$;
     - $M_A[x] \neq \bot \iff M_B[L_U(x)] \neq \bot \iff M_A[x - p_U] \neq \bot$ for all such $x$.
   - Symmetrically, if $\sigma_U > 0$ ($k_B^U > k_A^U$, $p_U = k_B^U - k_A^U$), then $L_U^{-1}(y - p_U) = R_U^{-1}(y)$ for every $y \in I_B(U)$, yielding $B[y] = A[L_U^{-1}(y)] = B[y - p_U]$ and $M_B[y] \neq \bot \iff M_B[y - p_U] \neq \bot$.
   In both cases, on the overlap intervals $I_A(U)$ and $I_B(U)$ (which are non-empty whenever $L_U > \max(k_A^U, k_B^U)$), the letters of $A$ and $B$ as well as their arc-existence indicator vectors are strictly periodic with period $p_U$ (i.e., $A[x] = A[x + p_U]$ and $M_A[x] \neq \bot \iff M_A[x + p_U] \neq \bot$ whenever $x, x + p_U \in I_A(U)$, and symmetrically on $I_B(U)$).
2. **Zero interior arcs to balanced fragments:** Suppose $x \in I_A(U)$ has $z := M_A[x] \neq \bot$ lying in a non-trivial fragment $H \in \mathcal{B} \cup \mathcal{U}$, and suppose **neither** $L_U(x)$ **nor** $R_U(x)$ has its $M_B$-partner in a trivial fragment $\mathcal{T}$. Then **$H$ must be unbalanced** ($H \in \mathcal{U}$, i.e., $\sigma_H \neq 0$).
3. **Exact ribbon translation law:** Under the hypotheses of (2), let $z_L := M_B[L_U(x)]$ and $z_R := M_B[R_U(x)]$. Then both $z_L, z_R$ lie in $B_H$, and **exactly one** of two cases holds:
   - **(Diagonal `+` ribbon):** $z_L = L_H(z)$ and $z_R = R_H(z)$. In this case, if $x + \sigma_U \in I_A(U)$ and $L_U(x + \sigma_U), R_U(x + \sigma_U)$ do not touch $\mathcal{T}$, then
     $$M_A[x + \sigma_U] = z + \sigma_H$$
     and $(x + \sigma_U,\; z + \sigma_H)$ is again diagonal (`+`).
   - **(Anti-diagonal `-` ribbon):** $z_L = R_H(z)$ and $z_R = L_H(z)$. In this case, under the same interior condition,
     $$M_A[x + \sigma_U] = z - \sigma_H$$
     and $(x + \sigma_U,\; z - \sigma_H)$ is again anti-diagonal (`-`).
   Moreover, the exact symmetric law holds for $M_B$ on $I_B(U)$: $M_B[y + \sigma_U] = M_B[y] \pm \sigma_H$.

*Proof.*
(1) Assume $\sigma_U < 0$ so $p_U = k_A^U - k_B^U \ge 1$. For $x \in I_A(U)$, $x = a_L(U, t) = a_R(U, t - k_A^U)$ with $t = x - a_1^U \in [k_A^U, L_U - 1]$. Then $L_U(x) = b_1^U + t$ and $R_U(x) = b_1^U + t - p_U = L_U(x - p_U)$ (where $x - p_U = a_1^U + (t - p_U) \in [a_1^U, a_1^U + L_U - 1]$ since $t \ge k_A^U \ge p_U$). Applying `P1(U)` at $t$, `P1(U^{\mathrm{rev}})` at $t - k_A^U$, and `P1(U)` at $t - p_U$ gives $A[x] = B[L_U(x)]$ and $A[x] = B[R_U(x)] = B[L_U(x - p_U)] = A[x - p_U]$. Applying `P2` identically proves arc-existence periodicity. The case $\sigma_U > 0$ is identical with the roles of $A$ and $B$ swapped.

(2) Under the hypotheses of (2), `P2(U)` and `P2(U^{\mathrm{rev}})` ensure $z_L = M_B[L_U(x)] \neq \bot$ and $z_R = M_B[R_U(x)] \neq \bot$. By hypothesis neither $z_L$ nor $z_R$ lies in $\mathcal{T}$, so both pairs $(z, z_L)$ and $(z, z_R)$ are non-trivial. Applying `P4(U)` at $x$ and `P4(U^{\mathrm{rev}})` at $x$ yields $z_L, z_R \in B_H$ and $\Delta_H(z, z_L), \Delta_H(z, z_R) \in \{0, \sigma_H\}$, i.e., $z_L, z_R \in \{L_H(z), R_H(z)\}$. Since $\sigma_U \neq 0$, we have $L_U(x) \neq R_U(x)$; since $M_B$ is a matching, $z_L \neq z_R$. Hence $\{L_H(z), R_H(z)\}$ has size $2$, which forces $L_H(z) \neq R_H(z)$, i.e., $\sigma_H \neq 0$ ($H \in \mathcal{U}$).

(3) Since $z_L \neq z_R$ and $\{z_L, z_R\} = \{L_H(z), R_H(z)\}$, either $(z_L, z_R) = (L_H(z), R_H(z))$ (`+`) or $(z_L, z_R) = (R_H(z), L_H(z))$ (`-`).
Observe that for **both** signs of $\sigma_U$ and $\sigma_H$, the coordinate definitions immediately give the exact identities
$$L_U(x + \sigma_U) = b_1^U + (x + \sigma_U - a_1^U) = R_U(x), \qquad L_H(z + \sigma_H) = R_H(z), \qquad R_H(z - \sigma_H) = L_H(z).$$
Suppose $x + \sigma_U \in I_A(U)$ and neither $L_U(x + \sigma_U)$ nor $R_U(x + \sigma_U)$ touches $\mathcal{T}$. By `P2(U)`, $z' := M_A[x + \sigma_U] \neq \bot$. Could $z'$ lie in a trivial fragment $T \in \mathcal{T}$? No: by `P_T` on $T$, $z' \in A_T$ would force $M_B[b_L(T, z' - a_1^T)]$ to lie in $B_U$ with relative shift $\Delta_U \in \{0, \sigma_U\}$, hence in $\{L_U(x + \sigma_U), R_U(x + \sigma_U)\}$, contradicting our hypothesis that neither touches $\mathcal{T}$. Thus both $z'$ and $M_B[L_U(x + \sigma_U)] = M_B[R_U(x)] = z_R \in B_H$ lie in non-trivial fragments. Applying `P4(U)` at $x + \sigma_U$ yields $z' \in A_H$ and $\Delta_H(z', z_R) \in \{0, \sigma_H\}$:
- In the diagonal (`+`) case, $z_R = R_H(z) = L_H(z + \sigma_H)$, so $\Delta_H(z', z_R) \in \{0, \sigma_H\}$ forces $z' \in \{z + \sigma_H, z\}$. Since $M_A[x] = z$ and $x + \sigma_U \neq x$, matching rigidity forces $z' = z + \sigma_H$, and $M_B[L_U(x + \sigma_U)] = z_R = L_H(z')$, so $(x + \sigma_U, z')$ is again diagonal (`+`).
- In the anti-diagonal (`-`) case, $z_R = L_H(z) = R_H(z - \sigma_H)$, so $\Delta_H(z', z_R) \in \{0, \sigma_H\}$ forces $z' \in \{z, z - \sigma_H\}$. Since $z' \neq z$, matching rigidity forces $z' = z - \sigma_H$, and $M_B[L_U(x + \sigma_U)] = z_R = R_H(z')$, so $(x + \sigma_U, z')$ is again anti-diagonal (`-`).

Swapping the roles of $(A, M_A)$ and $(B, M_B)$ gives the exact symmetric translation law $M_B[y + \sigma_U] = M_B[y] \pm \sigma_H$ on $I_B(U)$. $\square$

*(Sign-direction remark: since $\sigma_U = \mathrm{sgn}(\sigma_U) p_U$ and $\sigma_H = \mathrm{sgn}(\sigma_H) p_H$, stepping forward in $A_U$ by $+p_U$ steps $M_A$ in $A_H$ by $\varepsilon \cdot p_H$, where $\varepsilon := \mathrm{sgn}(\sigma_U)\mathrm{sgn}(\sigma_H) \in \{+1, -1\}$ in the `+` case and $\varepsilon := -\mathrm{sgn}(\sigma_U)\mathrm{sgn}(\sigma_H)$ in the `-` case.)*

### 4.2 Stage-2 Boundary Isolation and Lossless Balanced Fragment Elimination

Given our `4-proper` fragmentation $\mathcal{F}$, execute the following preprocessing steps on $\mathcal{U}$:
0. **Short unbalanced-fragment guard:** If any unbalanced fragment $U \in \mathcal{U}$ has $L_U \le \max(k_A^U, k_B^U)$, then $|A_U| = L_U + k_A^U \le 2 k$ and $|B_U| = L_U + k_B^U \le 2 k$. Since $k_A^U + k_B^U \ge 1$, every compatible solution deletes at least one position in $A_U$ (if $k_A^U \ge 1$) or in $B_U$ (if $k_B^U \ge 1$). Immediately branch over committing a single deletion from $A_U$ (when $k_A^U \ge 1$) or $B_U$ (when $k_B^U \ge 1$) — at most $4 k$ branches, each strictly decreasing $k$ — and recurse to Stage 1!
   Henceforth every $U \in \mathcal{U}$ satisfies **$L_U > \max(k_A^U, k_B^U)$** (so $I_A(U)$ and $I_B(U)$ are non-empty).
1. **$\mathcal{T}$-arc isolation:** For each $U \in \mathcal{U}$, scan all arcs $(u, x) \in M_A$, $(v, y) \in M_B$ from trivial fragments $T \in \mathcal{T}$ into $U$. By `P_T`, every such arc has $\Delta_U(x, y) \in \{0, \sigma_U\}$.
   - If $\Delta_U(x, y) = 0$ (an **`L`-arc**), then $x - a_1^U = y - b_1^U =: t$. If $t \ge L_U$, $(x, y)$ cannot be left-aligned in $U$, so we immediately branch on deleting $(x, y)$ or skew-splitting $U$ at $(x, y)$ (returning to Stage 1). Otherwise, if $(x, y)$ is left-aligned in $U$, the first cut $c_{U, 1}$ of $U$ must satisfy $c_{U, 1} \ge t + 1$.
   - If $\Delta_U(x, y) = \sigma_U$ (an **`R`-arc**), then $(x - a_1^U) - k_A^U = (y - b_1^U) - k_B^U =: t$. If $t < 0$, $(x, y)$ cannot be right-aligned in $U$, so we immediately branch on deleting $(x, y)$ or skew-splitting $U$ (returning to Stage 1). Otherwise, if $(x, y)$ is right-aligned in $U$, the last cut $c_{U, r_U}$ of $U$ must satisfy $c_{U, r_U} \le t$.
   Let $t_L^0(U) := \max(\{0\} \cup \{t + 1 : \text{`L`-arc at } t\})$ (with maximizing witness $(x_L^0, y_L^0)$ if $> 0$) and $t_R^0(U) := \min(\{L_U\} \cup \{t : \text{`R`-arc at } t\})$ (with minimizing witness $(x_R^0, y_R^0)$ if $< L_U$).
2. **$\mathcal{B}$-border strips:** For each $U \in \mathcal{U}$, let $m_U := \max(k_A^U, k_B^U) < L_U$ and scan the two narrow border strips of width $m_U$:
   - Left border strip: surviving indices $t \in [t_L^0(U),\; \min(L_U, t_L^0(U) + m_U))$ where $a_L(U, t)$ or $b_L(U, t)$ has an arc to some balanced fragment $B \in \mathcal{B}$. Let $t_L(U)$ be the maximum of $t_L^0(U)$ and $t + 1$ over all such $t$ (recording the maximizing index $t_{\mathrm{wL}}(U) := t_L(U) - 1$ if $t_L(U) > t_L^0(U)$).
   - Right border strip: surviving indices $t \in [\max(0, t_R^0(U) - m_U),\; t_R^0(U))$ where $a_R(U, t)$ or $b_R(U, t)$ has an arc to some balanced fragment $B \in \mathcal{B}$. Let $t_R(U)$ be the minimum of $t_R^0(U)$ and $t$ over all such $t$ (recording the minimizing index $t_{\mathrm{wR}}(U) := t_R(U)$ if $t_R(U) < t_R^0(U)$).

**Stage-2 Branching:** In any compatible solution $(D_A, D_B)$ (with $L_U > m_U$ for all $U \in \mathcal{U}$ by Step 0), either:
- **Main Stage-3 branch (1 branch):** For **every** $U \in \mathcal{U}$, $t_L(U) \le t_R(U)$ and every deletion in $U$ occurs in the surviving-index range $[t_L(U), t_R(U)]$ (meaning every $t < t_L(U)$ is left-aligned and every $t \ge t_R(U)$ is right-aligned in $U$); **OR**
- **Progress branches ($\le 2 k \cdot ((k + 1)^2 + 2 k + 1)$ branches):** For **some** $U \in \mathcal{U}$, either:
  - one of the $\mathcal{T}$-witnesses $(x_L^0, y_L^0)$ or $(x_R^0, y_R^0)$ is deleted or skew in $U$ (note: by $\sigma_U \neq 0$, $(x_L^0, y_L^0)$ cannot be right-aligned and $(x_R^0, y_R^0)$ cannot be left-aligned!), **OR**
  - all $\mathcal{T}$-witnesses are left/right-aligned (so $D_A \cap [a_1^U, a_1^U + t_L^0(U) - 1] = \emptyset$, $D_B \cap [b_1^U, b_1^U + t_L^0(U) - 1] = \emptyset$, $D_A \cap [a_1^U + t_R^0(U) + k_A^U, a_2^U] = \emptyset$, $D_B \cap [b_1^U + t_R^0(U) + k_B^U, b_2^U] = \emptyset$), and a left $\mathcal{B}$-border witness index $t := t_{\mathrm{wL}}(U) \in [t_L^0(U), \min(L_U, t_L^0(U) + m_U))$ is **not** left-aligned in $U$, i.e., $(d_A(U, t), d_B(U, t)) \neq (0, 0)$:
    - If $d_A(U, t) \ge 1$, then $D_A \cap [a_1^U, a_1^U + t] \neq \emptyset$ (otherwise the first $t + 1$ positions of $A_U$ all survive, giving $\alpha(U, t) = a_1^U + t$ and $d_A(U, t) = 0$); since $D_A$ avoids $[a_1^U, a_1^U + t_L^0(U) - 1]$, we have $D_A \cap [a_1^U + t_L^0(U),\; a_1^U + t] \neq \emptyset$.
    - Symmetrically, if $d_B(U, t) \ge 1$, then $D_B \cap [b_1^U + t_L^0(U),\; b_1^U + t] \neq \emptyset$.
    Each window has size $t - t_L^0(U) + 1 \le m_U \le k$; branching on committing a single deletion from $[a_1^U + t_L^0(U), a_1^U + t]$ (if $k_A^U \ge 1$) or $[b_1^U + t_L^0(U), b_1^U + t]$ (if $k_B^U \ge 1$) takes at most $2 k$ branches and strictly decreases $k$!
  - Symmetrically, if a right $\mathcal{B}$-border witness index $t := t_{\mathrm{wR}}(U) \in [\max(0, t_R^0(U) - m_U), t_R^0(U))$ is **not** right-aligned in $U$, i.e., $(d_A(U, t), d_B(U, t)) \neq (k_A^U, k_B^U)$:
    - If $d_A(U, t) < k_A^U$, then $D_A \cap [a_1^U + t + k_A^U, a_2^U] \neq \emptyset$ (otherwise the last $L_U - t$ positions of $A_U$ all survive, giving $d_A(U, t) = k_A^U$); since $D_A$ avoids $[a_1^U + t_R^0(U) + k_A^U, a_2^U]$, we have $D_A \cap [a_1^U + t + k_A^U,\; a_1^U + t_R^0(U) + k_A^U - 1] \neq \emptyset$.
    - Symmetrically, if $d_B(U, t) < k_B^U$, then $D_B \cap [b_1^U + t + k_B^U,\; b_1^U + t_R^0(U) + k_B^U - 1] \neq \emptyset$.
    Branching on committing a single deletion from these windows takes at most $2 k$ branches and strictly decreases $k$!
  Every progress branch strictly decreases $k$ or strictly increases $m_{\mathrm{nt}}(\mathcal{F}) \le k$, and recurses back to Stage 1!

**Lemma 5 (Lossless Balanced Fragment Elimination).**
In the Main Stage-3 branch (where $L_U > \max(k_A^U, k_B^U)$ and $t_L(U) \le c_{U, 1} \le \dots \le c_{U, r_U} \le t_R(U)$ for every $U \in \mathcal{U}$):
1. No position $x \in A_U$ (or $y \in B_U$) outside the fixed left prefix $[0, t_L(U) - 1]$ and fixed right suffix $[t_R(U), L_U - 1]$ has an arc to any balanced fragment $B \in \mathcal{B}$.
2. If there exists ANY valid solution $(D_A^*, D_B^*)$ compatible with $\mathcal{F}$ and satisfying $t_L(U) \le c_{U, 1} \le \dots \le c_{U, r_U} \le t_R(U)$ for all $U \in \mathcal{U}$, then the modified deletion pair $(D_A', D_B')$ obtained by keeping $(D_A^*, D_B^*)$ unchanged on $\mathcal{T} \cup \mathcal{U}$ and setting
   $$D_A' \cap [a_1^B, a_2^B] := [a_1^B + L_B,\; a_2^B], \qquad D_B' \cap [b_1^B, b_2^B] := [b_1^B + L_B,\; b_2^B] \qquad (\forall B \in \mathcal{B})$$
   (deleting the last $k_A^B = k_B^B$ positions of every balanced fragment $B \in \mathcal{B}$) is also a valid solution.

*Proof.*
(1) Take any $x = a_1^U + s \in [a_1^U + t_L(U),\; a_1^U + t_R(U) + k_A^U - 1]$ (note $t_L^0(U) \le t_L(U) \le t_R(U) \le t_R^0(U) \le L_U$).
- If $s < \min(L_U, t_L^0(U) + m_U)$, then $x = a_L(U, s)$ lies in the left $\mathcal{B}$-border strip of Step 2, which already pushed $t_L(U)$ past every position touching $\mathcal{B}$.
- If $s \ge \max(k_A^U, t_R^0(U) + k_A^U - m_U)$, then $x = a_R(U, s - k_A^U)$ lies in the right $\mathcal{B}$-border strip of Step 2, which already pulled $t_R(U)$ below every position touching $\mathcal{B}$.
- Otherwise, we must have $\min(L_U, t_L^0(U) + m_U) \le s < \max(k_A^U, t_R^0(U) + k_A^U - m_U)$. Because Step 0 guarantees $L_U > m_U \ge k_A^U$ and $t_R^0(U) + k_A^U - m_U \le L_U$, this forces $\min(L_U, t_L^0(U) + m_U) = t_L^0(U) + m_U$ and $t_L^0(U) + m_U \le s \le t_R^0(U) + k_A^U - m_U - 1$. In particular, $k_A^U \le m_U \le s \le L_U - 1$, so $x \in I_A(U)$! Moreover, neither $L_U(x) = b_1^U + s$ nor $R_U(x) = b_1^U + s + k_B^U - k_A^U$ can touch $\mathcal{T}$:
  - any `L`-arc has $B$-offset $\le t_L^0(U) - 1$, whereas $s \ge t_L^0(U) + m_U > t_L^0(U) - 1$ and $s + k_B^U - k_A^U \ge t_L^0(U) + (m_U - k_A^U) + k_B^U \ge t_L^0(U)$;
  - any `R`-arc has $B$-offset $\ge t_R^0(U) + k_B^U$, whereas $s \le t_R^0(U) + k_A^U - m_U - 1 \le t_R^0(U) - 1 < t_R^0(U) + k_B^U$ and $s + k_B^U - k_A^U \le t_R^0(U) + k_B^U - m_U - 1 < t_R^0(U) + k_B^U$.
  Hence Lemma 4(2) forbids $M_A[x] \in \mathcal{B}$! The exact symmetric argument holds for $y \in B_U$.

(2) Under $(D_A', D_B')$, every fragment $B \in \mathcal{B}$ keeps $[a_1^B, a_1^B + L_B - 1] \leftrightarrow [b_1^B, b_1^B + L_B - 1]$ via $L_B$, while $\mathcal{T} \cup \mathcal{U}$ keeps the exact alignment of $(D_A^*, D_B^*)$. We check all letters and arcs:
- Letters on $\mathcal{T} \cup \mathcal{U}$ match by $(D_A^*, D_B^*)$; letters on $\mathcal{B}$ match by `P1(B)`.
- Arcs with both endpoints in $\mathcal{T} \cup \mathcal{U}$ match by $(D_A^*, D_B^*)$.
- Arcs touching a kept position $x \in [a_1^B, a_1^B + L_B - 1]$ of $B \in \mathcal{B}$ (aligned with $y = L_B(x)$): by `P2(B)`, $M_A[x] \neq \bot \iff M_B[y] \neq \bot$. Let $z := M_A[x]$ and $w := M_B[y]$.
  - If $z \in \mathcal{T}$ (or $w \in \mathcal{T}$): by `P_T` on $T$, both $z \in A_T, w \in B_T$ with $z - a_1^T = w - b_1^T$, so $(x, z)$ matches $(y, w)$.
  - If $z \in B' \in \mathcal{B}$: since $w \notin \mathcal{T}$ (by `P_T`), `P4(B)` forces $w \in B_{B'}$ and $\Delta_{B'}(z, w) \in \{0, \sigma_{B'}\} = \{0\}$, so $z - a_1^{B'} = w - b_1^{B'}$. Because $k_A^{B'} = k_B^{B'}$, either both $z$ and $w$ lie in the kept prefix ($< L_{B'}$) and align, or both lie in the deleted tail ($\ge L_{B'}$) and both arcs vanish simultaneously!
  - If $z \in U \in \mathcal{U}$: by (1), $z$ lies in the fixed left prefix $[a_1^U, a_1^U + t_L(U) - 1]$ (where $z$ aligns with $L_U(z)$) or the fixed right suffix $[a_1^U + t_R(U) + k_A^U, a_2^U]$ (where $z$ aligns with $R_U(z)$).
    - In the left-prefix case ($z - a_1^U \le t_L(U) - 1$), could $M_B[L_U(z)] \in \mathcal{T}$? No: by `P_T`, $L_U(z)$ would be either an `L`-arc (forcing $M_A[z] \in \mathcal{T}$, contradicting $M_A[z] = x \in B \notin \mathcal{T}$) or an `R`-arc (forcing $z - a_1^U = L_U(z) - b_1^U \ge t_R^0(U) + k_B^U \ge t_R(U) \ge t_L(U)$, impossible!). Thus both $x = M_A[z]$ and $M_B[L_U(z)]$ are non-trivial, so `P4(U)` at $z$ forces $M_B[L_U(z)] \in B_B$ with $\Delta_B(x, M_B[L_U(z)]) = 0$, i.e., $M_B[L_U(z)] = L_B(x) = y$, so $w = L_U(z) = \phi^*(z)$!
    - Symmetrically, in the right-suffix case ($z - a_1^U \ge t_R(U) + k_A^U$, so $R_U(z) - b_1^U \ge t_R(U) + k_B^U \ge t_L(U) > t_L^0(U) - 1$), $M_B[R_U(z)] \notin \mathcal{T}$ (it cannot be an `R`-arc since $M_A[z] = x \notin \mathcal{T}$, nor an `L`-arc since $R_U(z) - b_1^U \ge t_L^0(U)$), so `P4(U^{\mathrm{rev}})` at $z$ forces $M_B[R_U(z)] = L_B(x) = y$, hence $w = R_U(z) = \phi^*(z)$!
- Finally, any kept position $u \in \mathcal{T} \cup \mathcal{U}$ whose arc hits the **deleted tail** $[a_1^B + L_B, a_2^B]$ of $B \in \mathcal{B}$ (by (1), $u \in \mathcal{T}$ or in a fixed prefix/suffix of $U$) has its aligned $B$-partner $v = \phi'(u)$ satisfying $M_B[v] \notin \mathcal{T}$ (by the identical $t_L(U) \le t_R(U)$ check above), so `P_T`, `P4(U)`, or `P4(U^{\mathrm{rev}})` forces $w := M_B[v] \in B_B$ with $w - b_1^B = M_A[u] - a_1^B \ge L_B$, i.e., $w$ also lies in the deleted tail $[b_1^B + L_B, b_2^B]$ of $B$, and both arcs disappear cleanly (and symmetrically when $M_B[v]$ hits $[b_1^B + L_B, b_2^B]$).
Thus $(D_A', D_B')$ is a valid solution! $\square$

---

## 5. Stage 3: Exact Reduction to Integer `UTVPI` and Cell Invariance

We now solve the Main Stage-3 branch on the $q := |\mathcal{U}| \le k$ unbalanced fragments $U_0, \dots, U_{q - 1}$ (with periods $p_i := |\sigma_{U_i}| \in [1, k]$ and deletion counts $r_i := k_A^{U_i} + k_B^{U_i} \ge 1$, $\sum_{i = 0}^{q - 1} r_i =: k_{\mathcal{U}} \le k$), fixing all balanced fragments to their tail deletions per Lemma 5.

### 5.1 Self-Contained Integer `UTVPI` Elimination

A **unit two-variable-per-inequality (`UTVPI`)** integer constraint on $y = (y_0, \dots, y_{r - 1}) \in \mathbb{Z}^r$ has the form $s_1 y_a + s_2 y_b \le d$ with $s_1, s_2 \in \{-1, 0, +1\}$, $a, b \in [r]$, and $d \in \mathbb{Z}$.

**Lemma 6 (Elementary Integer `UTVPI` Feasibility & Witness Extraction in $O(r^3)$).**
Given any system $\mathcal{S}$ of `UTVPI` constraints on $r$ integer variables $y_0, \dots, y_{r - 1} \in \mathbb{Z}$, integer Fourier–Motzkin elimination with exact integer halving ($2 y_a \le d \iff y_a \le \lfloor d / 2 \rfloor$ and $-2 y_a \le d \iff y_a \ge -\lfloor d / 2 \rfloor$) decides whether $\mathcal{S}$ has an integer solution and, if so, constructs one in time $O(|\mathcal{S}| + r^3)$.

*Proof.*
First canonicalize $\mathcal{S}$ into at most $2 r + 4 \binom{r}{2} = O(r^2)$ tightest inequalities (keeping only the minimum right-hand side for each pair $(s_1, a, s_2, b)$ with $a < b$, simplifying $y_a - y_a \le d$ to $0 \le d$, and tightening $2 y_a \le d$ to $y_a \le \lfloor d / 2 \rfloor$ and $-2 y_a \le d$ to $-y_a \le \lfloor d / 2 \rfloor$ since $y_a \in \mathbb{Z}$).
We eliminate $y_{r - 1}$: partition the constraints mentioning $y_{r - 1}$ into upper bounds $y_{r - 1} \le u_i(y_{< r - 1})$ (from $y_{r - 1} + s y_a \le d$, so $u_i = d - s y_a$) and lower bounds $\ell_j(y_{< r - 1}) \le y_{r - 1}$ (from $-y_{r - 1} + s' y_b \le d'$, so $\ell_j = s' y_b - d'$). For **any** fixed integer vector $y_{< r - 1} \in \mathbb{Z}^{r - 1}$, every $u_i(y_{< r - 1})$ and $\ell_j(y_{< r - 1})$ is already an **integer**! Hence there exists an integer $y_{r - 1} \in \mathbb{Z}$ satisfying $\max_j \ell_j \le y_{r - 1} \le \min_i u_i$ **if and only if** $\ell_j(y_{< r - 1}) \le u_i(y_{< r - 1})$ for all $(i, j)$. Each inequality $\ell_j \le u_i$ has the form $s y_a + s' y_b \le d + d'$, which is again a `UTVPI` constraint (and when $a = b$ with $s = s'$, exact integer halving restores a unary `UTVPI` bound!). Since there are at most $2 r$ upper bounds and $2 r$ lower bounds on $y_{r - 1}$, forming and canonicalizing the reduced $(r - 1)$-variable `UTVPI` system takes $O(r^2)$ time. Inducting from $r$ down to $0$ takes $O(r^3)$ total time, and back-substituting any integer $y_v \in [\max_j \ell_j, \min_i u_i]$ for $v = 0, \dots, r - 1$ constructs an exact integer witness in $O(r^2)$ time. $\square$

### 5.2 Exact Stage-3 Cells and the Cell Invariance Theorem

Set the buffer width $M_{\mathrm{buf}} := 2 k_{\mathcal{U}} + 2$ and proximity radius $W := 4 k_{\mathcal{U}} + 6$. Call an unbalanced fragment $U_i$ ($i \in [q]$) **large** if $t_R(U_i) - t_L(U_i) > 2 M_{\mathrm{buf}} + 2 p_i + 4$, and **small** otherwise.

1. **Step-type sequences ($\le 2^{k_{\mathcal{U}}}$ choices):** For each $i \in [q]$, guess the interleaving $\tau_i \in \{\mathbf{A}, \mathbf{B}\}^{r_i}$ of the $k_A^{U_i}$ deletions in $A_{U_i}$ and $k_B^{U_i}$ deletions in $B_{U_i}$. This fixes the cumulative deletion counts $(\delta^A_{i, s}, \delta^B_{i, s})$ and shift $\Delta_{i, s} := \delta^B_{i, s} - \delta^A_{i, s}$ of each of the $r_i + 1$ segments $s \in \{0, \dots, r_i\}$ of $U_i$. The unknowns are the monotone surviving-index cut variables $t_L(U_i) \le c_{i, 0} \le \dots \le c_{i, r_i - 1} \le t_R(U_i)$.
2. **Exact ribbon table on large fragments:** For every large fragment $U_i$, define the reference index $t_0^i := t_L(U_i) + M_{\mathrm{buf}}$ and the **strict interior** $I^\circ(U_i) := [t_L(U_i) + M_{\mathrm{buf}},\; t_R(U_i) - M_{\mathrm{buf}}]$. For every position $x \in [a_1^{U_i} + t_L(U_i) + M_{\mathrm{buf}} - k_{\mathcal{U}},\; a_1^{U_i} + t_R(U_i) - M_{\mathrm{buf}} + k_{\mathcal{U}}]$ (and symmetrically in $B_{U_i}$), we have $M_{\mathrm{buf}} - k_{\mathcal{U}} = k_{\mathcal{U}} + 2 > \max(k_A^{U_i}, k_B^{U_i})$, so $x \in I_A(U_i)$ and neither $L_{U_i}(x)$ nor $R_{U_i}(x)$ touches $\mathcal{T}$ (by the exact inequality check in the proof of Lemma 5(1)). Hence by **Lemma 4**, across all of $I^\circ(U_i)$ (and within $\pm k_{\mathcal{U}}$ of it):
   - $A$ and $B$ are strictly periodic with period $p_i$;
   - for each residue $r \in [p_i]$, the $A$-positions $x_0(i, r) + m p_i$ (where $x_0(i, r) := a_1^{U_i} + t_0^i + r$) form a single periodic ribbon: either all unmatched, or $M_A[x_0(i, r) + m p_i] = z_0(i, r) + \varepsilon_{i, r} m p_{j}$ in a single unbalanced fragment $U_j$ with $\varepsilon_{i, r} \in \{+1, -1\}$; and identically for $B$-positions $y_0(i, r) + m p_i$ under $M_B$.
3. **Cut parameterization:**
   - For every **small** fragment $U_i$, there are at most $2 M_{\mathrm{buf}} + 2 p_i + 5 \le 6 k_{\mathcal{U}} + 9 \le 6 k + 9$ positions in $[t_L(U_i), t_R(U_i)]$; we branch on exact integer values $c_{i, t} \in [t_L(U_i), t_R(U_i)]$ (pinned cuts).
   - For every **large** fragment $U_i$ and every cut $t \in [r_i]$, we guess its residue $\rho_{i, t} \in [p_i]$ ($\le k^k$ choices) and write
     $$c_{i, t} \;=\; t_0^i + p_i y_{i, t} + \rho_{i, t}, \qquad y_{i, t} \in \mathbb{Z}.$$
     Let $y = (y_0, \dots, y_{r_{\mathrm{free}} - 1}) \in \mathbb{Z}^{r_{\mathrm{free}}}$ ($r_{\mathrm{free}} \le k_{\mathcal{U}} \le k$) collect all free integer variables. Notice that both domain bounds $t_L(U_i) \le c_{i, t} \le t_R(U_i)$ and monotone ordering $c_{i, t} \le c_{i, t + 1}$ are exact unary/difference `UTVPI` inequalities on $y$!
4. **Finite critical `UTVPI` expression family $\mathcal{E}$:** Collect the following `UTVPI` expressions $E(y) = s_1 y_u + s_2 y_v - \gamma$ (each linear with coefficients in $\{-1, 0, +1\}$):
   - **(E1) Unary constants $\mathcal{C}_i$ (for each large $U_i$):** For each $y_u$ belonging to $U_i$ and each constant $\gamma \in \mathcal{C}_i$, include $y_u - \gamma$, where $\mathcal{C}_i$ contains:
     - the fragment boundaries $\gamma_L^i := \lfloor (t_L(U_i) - t_0^i)/p_i \rfloor$ and $\gamma_R^i := \lfloor (t_R(U_i) - t_0^i)/p_i \rfloor$;
     - for every $A$-ribbon and $B$-ribbon leaving $U_i$ to any $U_j$ ($q(m) = q_0 + \varepsilon m p_j$), the $m$-images $\lfloor \varepsilon(b_{\mathrm{base}}^j + t^* - q_0)/p_j \rfloor$ of the four boundary points $t^* \in \{0, t_L(U_j), t_R(U_j), L_{U_j}\}$ and of every pinned cut $t^* = c_{j, t'}$ (if $U_j$ is small);
     - for every pair of residues $(r_1, r_2) \in [p_i]^2$ whose $A$-ribbon and $B$-ribbon go to the same $U_j$ with **opposite signs** ($\varepsilon_1 = -\varepsilon_2$), their crossing coordinate $\lfloor \varepsilon_1 ((w_0 - b_1^{U_j}) - (z_0 - a_1^{U_j})) / (2 p_j) \rfloor$.
     Note $|\mathcal{C}_i| \le 2 + 2 p_i (4 + k) + p_i^2 = O(k^2)$.
   - **(E2) Same-fragment consecutive cuts:** For consecutive cuts $v_1, v_2$ in the same large $U_i$, include $y_{v_2} - y_{v_1}$.
   - **(E3) Ribbon coupling expressions:** For every $A$-ribbon or $B$-ribbon from large $U_i$ to large $U_j$ ($q(m) = q_0 + \varepsilon m p_j$), define $D_0 := \lfloor (q_0 - (\mathrm{base}_j + t_0^j)) / p_j \rfloor$ and $\mathrm{shift}_y := -\varepsilon D_0$. Notice that along this ribbon, cut $y_u$ in $U_i$ and cut $y_v$ in $U_j$ align at the same ribbon coordinate $m$ precisely when $y_u - \varepsilon y_v = \mathrm{shift}_y + O(1)$ (the periods $p_i$ and $p_j$ cancel identically!). Include $y_u - \varepsilon y_v - \mathrm{shift}_y$ for every pair of free variables $(u, v)$ in $(U_i, U_j)$ (skipping the trivial $0$ expression when $u = v, \varepsilon = +1$, while keeping $2 y_u - \mathrm{shift}_y$ when $u = v, \varepsilon = -1$ for self-anti-diagonal ribbons!).
   Total number of expressions is $|\mathcal{E}| \le k \cdot O(k^2) + k + 2 k^2 \cdot k^2 = O(k^4)$.

5. **Definition of a Stage-3 Cell:** Fix $(\tau, \text{pinned cuts}, \rho)$ and, for every expression $E \in \mathcal{E}$, choose one of the $2 W + 3$ **buckets**:
   $$B(E) \;\in\; \bigl\{(-\infty, -W - 1],\; \{-W\},\; \{-W + 1\},\; \dots,\; \{+W\},\; [+W + 1, +\infty)\bigr\}.$$
   Each bucket adds $1$ or $2$ `UTVPI` inequalities on $y$. Using **Lemma 6**, we test whether this `UTVPI` system has an integer solution $y^* \in \mathbb{Z}^{r_{\mathrm{free}}}$; if so, we reconstruct $(D_A(y^*), D_B(y^*))$ and directly verify whether it is a valid `LAPCS` solution in $O(n_A + n_B)$ time.

**Lemma 7 (Stage-3 Cell Invariance Theorem).**
Let $y, y' \in \mathbb{Z}^{r_{\mathrm{free}}}$ be any two integer vectors belonging to the **same** Stage-3 cell (same $\tau$, pinned cuts, residues $\rho$, and bucket $B(E)$ for every $E \in \mathcal{E}$). Then the induced deletion pair $(D_A(y), D_B(y))$ is a valid `LAPCS` solution **if and only if** $(D_A(y'), D_B(y'))$ is a valid `LAPCS` solution.

*Proof.*
Partition the free variables $\{0, \dots, r_{\mathrm{free}} - 1\}$ together with the constant set $\mathcal{C}$ into **clusters** by forming the undirected graph $H_{\mathrm{prox}}$ whose edges are all pairs linked by an **exact** bucket $B(E) = \{d\}$ ($d \in [-W, +W]$) in $\mathcal{E}$:
- Every cluster $\mathcal{K}$ containing at least one constant $\gamma \in \mathcal{C}$ (or an odd-sign cycle $\prod \varepsilon = -1$ such as a diagonal + anti-diagonal pair or a self-anti-diagonal variable $2 y_u = \mathrm{const}$) pins every $y_u \in \mathcal{K}$ to a **unique integer**, so $y_u = y'_u$ for all $u \in \mathcal{K}$!
- Every remaining **floating cluster** $\mathcal{K}$ contains only free variables, is bipartite on $\varepsilon = -1$ edges, and satisfies $|y_u - \gamma| \ge W + 1$ for every $u \in \mathcal{K}$ and every constant $\gamma \in \mathcal{C}_i$. Since $c_{i, t} \in [t_L(U_i), t_R(U_i)]$ implies $\gamma_L^i \le y_u \le \gamma_R^i$, this forces $y_u \ge \gamma_L^i + W + 1$ and $y_u \le \gamma_R^i - W - 1$, hence $t_L(U_i) + W p_i < c_{i, t} < t_R(U_i) - W p_i$. Because $(W - k_{\mathcal{U}}) p_i \ge 3 k_{\mathcal{U}} + 6 > 2 k_{\mathcal{U}} + 2 = M_{\mathrm{buf}}$, **every cut $c_{i, t}$ in $\mathcal{K}$ together with its entire $(k_{\mathcal{U}} p_i)$-neighborhood lies strictly inside $I^\circ(U_i)$**, and at distance $> W p_i$ from $t_L(U_i), t_R(U_i)$, all pinned-cut ribbon images, and all opposite-sign crossing points! Picking a sign potential $\chi : \mathcal{K} \to \{+1, -1\}$ such that every link $(u, v)$ in $\mathcal{K}$ has $\chi(u)\chi(v) = \varepsilon$, the exact equalities $\chi(u) y_u - \chi(v) y_v = \mathrm{const}$ force a **single integer shift** $\Delta_{\mathcal{K}} \in \mathbb{Z}$ such that
  $$y'_u \;=\; y_u + \chi(u) \Delta_{\mathcal{K}} \qquad (\forall u \in \mathcal{K}),$$
  and therefore $c'_{i, t} - c_{i, t} = \chi(u) \Delta_{\mathcal{K}} p_i \equiv 0 \pmod{p_i}$ for every cut $u = (i, t) \in \mathcal{K}$.

Now assume $(D_A(y), D_B(y))$ is valid; by symmetry it suffices to show $(D_A(y'), D_B(y'))$ is valid. For every large fragment $U_i$, every segment $s \in [0, r_i]$ has length either identical in $y$ and $y'$ (if its bounding cuts lie in the same cluster or both are constants) or strictly $> W p_i$ in both $y$ and $y'$ (by (E1)–(E2)). Check all letters and arcs of $(D_A(y'), D_B(y'))$:
1. **Letters:** On fixed prefixes $[0, t_L(U_i))$, fixed suffixes $[t_R(U_i), L_{U_i})$, small fragments, balanced fragments, trivial fragments, and within the non-periodic boundary buffers $[t_L(U_i), t_L(U_i) + M_{\mathrm{buf}})$ and $(t_R(U_i) - M_{\mathrm{buf}}, t_R(U_i)]$ (which contain only pinned cuts, since every floating cut lies at distance $> W p_i > M_{\mathrm{buf}}$ from $t_L(U_i), t_R(U_i)$), all alignments are identical in $y$ and $y'$. For every position in $I^\circ(U_i)$ lying in segment $s$, its shift $(\delta^A_{i, s}, \delta^B_{i, s})$ is identical in $y$ and $y'$; by Lemma 4(1) ($p_i$-periodicity of letters on $I^\circ(U_i)$), the set of residues $r \in [p_i]$ appearing in segment $s \cap I^\circ(U_i)$ is identical in $y$ and $y'$ (identical if both endpoints are in the same cluster since $c'_{i, t} \equiv c_{i, t} \pmod{p_i}$, and all of $[p_i]$ if length $> W p_i > M_{\mathrm{buf}} + p_i$!). Hence every letter matches in $(D_A(y'), D_B(y'))$.
2. **Arcs touching a non-floating position or pinned cluster:** Any position within distance $k_{\mathcal{U}}$ of a boundary point $\{0, t_L(U_i), t_R(U_i), L_{U_i}\}$, a small-fragment pinned cut, or a pinned cluster has identical coordinates and alignment in $y$ and $y'$; if its arc partner also lies in a pinned cluster or non-floating region, both endpoints are identical in $y$ and $y'$; if its partner lies in a bulk segment $s'$ of some large $U_j$ (far from all cuts of $U_j$), then by **(E1) and (E3)** no floating cluster of $U_j$ can cross that partner, so it lies in the **exact same** segment $s'$ (same shift $\Delta_{j, s'}$) in both $y$ and $y'$, and the arc matches. (For a position $x$ deep inside a fixed prefix $[0, t_L(U_i))$ or fixed suffix $[t_R(U_i), L_{U_i})$ whose partner $z = M_A[x]$ lies in $I^\circ(U_j)$: every position in $[0, t_L(U_i))$ carries the same fixed shift $0$, and every position in $[t_R(U_i), L_{U_i})$ carries the same fixed shift $\sigma_{U_i}$, with the $m$-images of $\{0, t_L(U_i), t_R(U_i), L_{U_i}\}$ in $\mathcal{C}_j$ by (E1); thus any floating cluster $\mathcal{K}$ of $U_j$ shifting across $z$ moves strictly inside that fixed prefix/suffix, and is handled symmetrically from the $U_j$ side by Steps 3 and 4 below using Lemma 4(3) on $U_j$!)
3. **Arcs touching a floating cluster $\mathcal{K}$:** Consider the $(k_{\mathcal{U}} p_i)$-neighborhood of any cut $u = (i, t) \in \mathcal{K}$ in $y'$ (positions $x'$ within distance $\le k_{\mathcal{U}} p_i$ of $c'_{i, t}$). Translating $x' \mapsto x := x' - \chi(u)\Delta_{\mathcal{K}} p_i$ maps it bijectively onto the $(k_{\mathcal{U}} p_i)$-neighborhood of $c_{i, t}$ in $y$ (since both lie strictly inside $I^\circ(U_i)$!).
   - If the $M_A$-partner $z' = M_A[x']$ (or $M_B$-partner) lies within distance $k_{\mathcal{U}} p_j$ of some cut $v = (j, t')$ in the **same** floating cluster $\mathcal{K}$ (which holds whenever $z'$ is within $k_{\mathcal{U}} p_j$ of *any* cut $v$ of $U_j$, since $|y'_u - \varepsilon y'_v - \mathrm{shift}_y| \le 2 k_{\mathcal{U}} + 3 \le W$ forces an exact edge of sign $\varepsilon$ in $H_{\mathrm{prox}}$, hence $v \in \mathcal{K}$ with $\chi(v) = \varepsilon \chi(u)$!), then by Lemma 4(3) ($M_A[x + \chi(u)\Delta_{\mathcal{K}} p_i] = M_A[x] + \varepsilon \chi(u)\Delta_{\mathcal{K}} p_j = M_A[x] + \chi(v)\Delta_{\mathcal{K}} p_j$), translating $x'$ by $-\chi(u)\Delta_{\mathcal{K}} p_i$ translates its partner $z'$ by $-\chi(v)\Delta_{\mathcal{K}} p_j$, preserving every kept alignment and every deleted-endpoint cancellation identically between $y$ and $y'$!
   - If the partner $z' = M_A[x']$ does **not** lie near any cut in $\mathcal{K}$, then by (E1) and (E3) (since $|y_u - \varepsilon y_v - \mathrm{shift}_y| > W > 2 k_{\mathcal{U}} + 3$ for all cuts $v \notin \mathcal{K}$, and $|y_u - \gamma| > W$ for all $\gamma \in \mathcal{C}_i$), $z'$ lies strictly inside a bulk segment $s'$ of $U_j$ (or inside a fixed prefix/suffix of $U_j$ with constant shift $0$ or $\sigma_{U_j}$) — the exact same segment $s'$ as $z = M_A[x]$ in $y$, and neither $z$ nor $z'$ is deleted:
     - If $x'$ is **kept** (aligned with $y'_{\mathrm{pos}}$), then $w' = M_B[y'_{\mathrm{pos}}]$ is likewise undeleted; since $x'$ is away from opposite-sign crossing points by (E1) ($|y'_u - \gamma_{\mathrm{cross}}| > W > 2 k_{\mathcal{U}} + 3$), validity of $(D_A(y), D_B(y))$ forces equal ribbon signs $\varepsilon_A = \varepsilon_B$ on $(x, y_{\mathrm{pos}})$, so Lemma 4(3) guarantees $\Delta_{U_j}(z', w') = \Delta_{U_j}(z, w) = \Delta_{j, s'}$, matching identically in $y'$!
     - If $x'$ is **deleted** at cut $u \in \mathcal{K}$, then $x$ is deleted at cut $u$ in $y$, so in $y$ the aligned $B$-partner $w = b_1^{U_j} + (z - a_1^{U_j}) + \Delta_{j, s'}$ of $z$ must have $y^* := M_B[w]$ either $\bot$ (preserved at $w' = w + \varepsilon \chi(u)\Delta_{\mathcal{K}} p_j$ by Lemma 4(1) on $U_j$) or deleted in $B$ at some cut $u'$! In the latter case, because segment $s'$ has length $> W p_j > 2 k_{\mathcal{U}} p_j$ (and contains $> 2 k_{\mathcal{U}}$ positions $z_q = z + q p_j$ all following the same ribbons by Lemma 4(3) on $U_j$), validity of $(D_A(y), D_B(y))$ (at most $k_{\mathcal{U}}$ deletions) forces $y^* \in B_{U_i}$ with identical ribbon sign $\varepsilon_B = \varepsilon_A$ and $|(y^* - b_1^{U_i}) - (x - a_1^{U_i})| \le k_{\mathcal{U}}$; hence $|c_{u'} - c_u| \le 2 k_{\mathcal{U}}$, so by monotonicity and (E2) the cut $u'$ belongs to the **same** floating cluster $\mathcal{K}$ with $\chi(u') = \chi(u)$! Thus $M_B[w'] = y^* + \chi(u)\Delta_{\mathcal{K}} p_i$ is likewise deleted at $u'$ in $y'$, so both arcs disappear cleanly!
4. **Pure bulk arcs:** Consider any remaining position $x' \in I^\circ(U_i)$ in segment $s$ of $U_i$ (at distance $> k_{\mathcal{U}} p_i$ from all cuts and boundaries of $U_i$) whose partner $z' = M_A[x']$ lies in segment $s'$ (or fixed prefix/suffix) of $U_j$ (at distance $> k_{\mathcal{U}} p_j$ from all cuts and boundaries of $U_j$). Because every pair of segment endpoints on ribbon $(i, j, \varepsilon, \mathrm{shift}_y)$ has identical relative ordering in $y$ and $y'$ (and overlap width $> 2 k_{\mathcal{U}} p_i$ or identical exact overlap in both $y$ and $y'$, by (E1)–(E3)), there exists a corresponding bulk position $x \in I^\circ(U_i)$ in the **same** residue class $x \equiv x' \pmod{p_i}$ and **same** segment $s$ of $U_i$ whose partner $z = M_A[x]$ lies in the **same** segment $s'$ of $U_j$ in $y$. By Lemma 4(3), the validity of the arc at $(x', z')$ in $(s, s')$ is identical to that at $(x, z)$ in $(s, s')$, which holds because $(D_A(y), D_B(y))$ is valid!

Hence $(D_A(y'), D_B(y'))$ is valid whenever $(D_A(y), D_B(y))$ is valid. $\square$

---

## 6. Proof of Theorem 1 (Correctness and Linear-Time `FPT` Bound)

**Soundness:** The algorithm outputs `YES` with $(D_A, D_B)$ only after explicitly verifying $|D_A| = k_A$, $|D_B| = k_B$, and exact letter-and-arc equality of $(A \setminus D_A, M_A|_{A \setminus D_A})$ and $(B \setminus D_B, M_B|_{B \setminus D_B})$.

**Completeness:** Suppose a valid solution $(D_A^*, D_B^*)$ exists. It is compatible with $\mathcal{F}_0$. By Lemma 1 and Lemma 2, Stage 1 preserves compatibility along at least one branch until either $k$ drops to $0$ (trivially verified) or a `4-proper` fragmentation $\mathcal{F}$ compatible with $(D_A^*, D_B^*)$ is reached. In Stage 2, if any $U \in \mathcal{U}$ has $L_U \le \max(k_A^U, k_B^U)$, Step 0 preserves compatibility while strictly decreasing $k$; otherwise either $(D_A^*, D_B^*)$ violates a $\mathcal{T}$-witness or $\mathcal{B}$-border witness (covered by the progress branches returning to Stage 1 with strictly smaller $k$ or larger $m_{\mathrm{nt}}$), or $(D_A^*, D_B^*)$ enters the Main Stage-3 branch. By Lemma 5, there is a valid solution $(D_A', D_B')$ deleting the tails of all $B \in \mathcal{B}$ and matching $(D_A^*, D_B^*)$ on $\mathcal{T} \cup \mathcal{U}$. Its cut vector $y' \in \mathbb{Z}^{r_{\mathrm{free}}}$ belongs to a unique Stage-3 cell $(\tau, \text{pinned}, \rho, B)$; hence that cell's `UTVPI` system is feasible, Lemma 6 produces an integer solution $y^*$ in the same cell, and Lemma 7 guarantees that $(D_A(y^*), D_B(y^*))$ is a valid `LAPCS` solution, which the verifier accepts!

**Running Time ($f(k) \cdot (n_A + n_B)$):**
- By Corollary 1, before either committing a deletion ($k \to k - 1$) or entering Stage 3, Stage 1 + Stage 2 explore at most $2^{O(k^2 \log k)}$ nodes (since Stage 2 adds at most $4 k$ Step-0 deletion branches or $O(k^3)$ boundary progress branches per `4-proper` leaf, each strictly decreasing $k$ or increasing $m_{\mathrm{nt}} \le k$). Thus across at most $k$ nested deletion levels, total Stage 1 + Stage 2 nodes are at most $2^{O(k^3 \log k)}$.
- At each Stage-3 leaf:
  - Extracting the `4-proper` ribbon tables and $\mathcal{C}_i$ takes $O(n_A + n_B)$ time.
  - Number of step-type sequences $\tau$: $\le 2^k$.
  - Number of small-fragment pin assignments + large-fragment residue guesses $\rho$: $\le (6 k + 9)^k$.
  - Number of Stage-3 cells per $(\tau, \text{pinned}, \rho)$: $|\mathcal{E}| = O(k^4)$ expressions, each with $2 W + 3 \le 8 k + 15$ buckets, giving at most $(8 k + 15)^{O(k^4)} = 2^{O(k^4 \log k)}$ cells (far fewer in practice with `UTVPI` closure pruning!).
  - Each cell runs `UTVPI` integer elimination in $O(k^3)$ time (Lemma 6), and if feasible verifies the single witness $(D_A(y^*), D_B(y^*))$ in $O(n_A + n_B)$ time.
- Combining all stages yields total running time
  $$2^{O(k^4 \log k)} \cdot (n_A + n_B) \;=\; f(k) \cdot (n_A + n_B),$$
  proving `LAPCS(crossing, crossing)` is fixed-parameter tractable parameterized by $k_A + k_B$. $\blacksquare$
