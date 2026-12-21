# Proof: `PRBATL` Model Checking for Constant `r, M` and Variable Agents `n` Is `PSPACE`-Complete

- **Status:** `screened` (`scout-3`, complete self-contained proof + zero-float `verify.py`; blind Pro audit R1 fixes applied)
- **Target:** `targets/dellamonica-1307.4479-prbatl-const-rm/` (`arXiv:1307.4479v1` / *GandALF 2013* *EPTCS* **119**:240–255, `doi:10.4204/EPTCS.119.20`; **13.4 yrs**)
- **Date:** `2026-12-21T16:59:00Z`

## Main Theorem

**Theorem.** Fix any constant integers $r \ge 1$ and $M \ge 1$. Consider the `PRBATL` model-checking problem (as defined in `arXiv:1307.4479v1`, `2definitions.tex`) restricted to priced game structures $G = \langle Q, \pi, d, D, \mathrm{cost}, \delta, \rho, \vec{m}_0 \rangle$ with $r$ resources and finite initial market availability $\vec{m}_0 \in \{0, \dots, M\}^r$, where the number of agents $n$, the locations $Q$, the binary-encoded price function $\rho : \mathcal{M}^{\le \vec{m}_0} \times Q \times \mathcal{N}_{\mathrm{ag}} \to \mathbb{N}^r$, and the `PRBATL` formula $\varphi$ (with binary/$\infty$ money vectors $\vec{\$} \in (\mathbb{N} \cup \{\infty\})^n$) are part of the input. Then:

1. **(`PSPACE` upper bound):** The model-checking problem $G \models \varphi$ lies in **$\mathsf{PSPACE}$** (even if $D, \delta, \mathrm{cost}, \rho$ are given succinctly by polynomial-time algorithms/circuits).
2. **(`PSPACE`-hardness):** Both model checking and the reachability subproblem $\langle A^{\vec{\$}} \rangle \Diamond p$ are **$\mathsf{PSPACE}$-hard**, already for $r = 1$, $M = 1$, $\vec{m}_0 = \langle 1 \rangle$, constant price $\rho \equiv \langle 1 \rangle$, money endowments $\vec{\$} \in \{0, 1\}^n$, and explicit game tables with $|D(q)| \le 4$ at every location $q \in Q$.

Hence `PRBATL` model checking (and reachability) for constant $r, M$ and variable $n$ is **$\mathsf{PSPACE}$-complete** — **refuting the conjectured `EXPTIME`-hardness reduction of Della Monica, Napoli, and Parente (`arXiv:1307.4479v1`, `3Bhardness.tex` L19–20) under $\mathsf{PSPACE} \neq \mathsf{EXPTIME}$.**

*(Note: This does not contradict the possibility of $2^{\Omega(n)}$ deterministic running time in Della Monica–Napoli–Parente (2011) [2], since $\mathsf{PSPACE}$ still allows exponential deterministic time; it rules out `EXPTIME`-hardness under $\mathsf{PSPACE} \neq \mathsf{EXPTIME}$ and collapses the exact complexity class from `EXPTIME` to `PSPACE`-complete.)*

---

## Preliminaries & Exact Notation

Let $G = \langle Q, \pi, d, D, \mathrm{cost}, \delta, \rho, \vec{m}_0 \rangle$ with $\vec{m}_0 \in \{0, \dots, M\}^r$ and agent set $\mathcal{N}_{\mathrm{ag}} = \{a_1, \dots, a_n\}$.
The set of valid configurations is $\mathcal{C} := Q \times \mathcal{M}^{\le \vec{m}_0}$, which has size:
$$K := |\mathcal{C}| = |Q| \cdot \prod_{j=1}^{r} (\vec{m}_0[j] + 1) \le |Q| \cdot (M + 1)^r = O(|Q|),$$
**polynomial** in the input size for fixed constants $r, M$.

Fix a proponent team $A \subseteq \mathcal{N}_{\mathrm{ag}}$ and write $\overline{A} := \mathcal{N}_{\mathrm{ag}} \setminus A$.
- For a configuration $c = \langle q, \vec{m} \rangle$ and an $A$-action $\vec{\alpha}_A : A \to \mathbb{N}$ (with $1 \le \vec{\alpha}_A(a) \le d(q, a)$), define the per-agent **payment vector** $\mathrm{pay}(c, \vec{\alpha}_A) \in \mathbb{N}^n$ by:
  $$\mathrm{pay}(c, \vec{\alpha}_A)[k] := \begin{cases} \rho(\vec{m}, q, a_k) \cdot \mathrm{consd}(q, a_k, \vec{\alpha}_A(a_k)) & \text{if } a_k \in A, \\ 0 & \text{if } a_k \notin A. \end{cases}$$
  Notice that $\mathrm{pay}(c, \vec{\alpha}_A)[k] \in \mathbb{N}$ is always **non-negative** (since $\rho$ and $\mathrm{consd}$ take values in $\mathbb{N}^r$), and depends **only** on $c$ and $\vec{\alpha}_A$, never on $\overline{A}$'s choice.
- Call $\vec{\alpha}_A$ **strongly $A$-feasible in $c$** if: (i) $\vec{\alpha}_A$ is $A$-feasible in $c$, i.e., $\vec{0} \le \mathrm{cost}(q, A, \vec{\alpha}_A) + \vec{m} \le \vec{m}_0$; and (ii) for every $\overline{A}$-feasible action $\vec{\alpha}_{\overline{A}}$ in $c$, the joint profile $\vec{\alpha} := \vec{\alpha}_A \cup \vec{\alpha}_{\overline{A}}$ satisfies $\vec{0} \le \mathrm{cost}(q, \mathcal{N}_{\mathrm{ag}}, \vec{\alpha}) + \vec{m} \le \vec{m}_0$. *(Because `do-nothing` has cost $\vec{0}$, it is always strongly $A$-feasible; and by Definition 3 Condition 1 [`2definitions.tex` L378–380], a strategy $F_A$ has defined outcomes against all $F_{\overline{A}}$ iff every action it prescribes is strongly $A$-feasible!)*
- For a budget vector $\vec{b} \in (\mathbb{N} \cup \{\infty\})^n$, write $\vec{b} \le \vec{b}'$ for componentwise inequality (with $x < \infty$ for all $x \in \mathbb{N}$), and define subtraction componentwise with $\infty - y := \infty$ for all $y \in \mathbb{N}$. Note that if $\mathrm{pay}(c, \vec{\alpha}_A) \le \vec{b}$, then $\vec{b}' := \vec{b} - \mathrm{pay}(c, \vec{\alpha}_A) \in (\mathbb{N} \cup \{\infty\})^n$ satisfies $\vec{0} \le \vec{b}' \le \vec{b}$ and has the **exact same finite coordinates** $\mathrm{fin}(\vec{b}') = \mathrm{fin}(\vec{b})$, where $\mathrm{fin}(\vec{b}) := \{k \in \{1, \dots, n\} : \vec{b}[k] < \infty\}$.
- Call $\vec{\alpha}_A$ **paying relative to $(c, \vec{b})$** if there exists $k \in \mathrm{fin}(\vec{b})$ with $\mathrm{pay}(c, \vec{\alpha}_A)[k] > 0$; otherwise call it **non-paying relative to $(c, \vec{b})$** (in which case $\vec{b} - \mathrm{pay}(c, \vec{\alpha}_A) = \vec{b}$ identically!).

*(Notation note: in `arXiv:1307.4479v1`, the source macro `\cost` in `2definitions.tex` renders as $\mathrm{qty}$ in the printed *GandALF 2013* VoR (`paper.tex` L36), and `\market{\sim}{m'}` renders as $\sim \vec{m}'$ (`paper.tex` L63). As standard, `2definitions.tex` L448's `i >= 0` for 1-indexed computation $C = c_1 c_2 \cdots$ means $i \ge 1$.)*

---

## 1. Proof of `PSPACE` Membership

Fix any formula $\varphi$ and denote by $\llbracket \psi \rrbracket := \{c \in \mathcal{C} : (G, c) \models \psi\}$ the truth set of any subformula $\psi$.

### Lemma 1 (Depth Collapse for $\langle A^{\vec{\$}} \rangle (\psi_1 \mathcal{U} \psi_2)$)

Fix $A \subseteq \mathcal{N}_{\mathrm{ag}}$ and $\psi_1, \psi_2$. For each budget $\vec{b} \in (\mathbb{N} \cup \{\infty\})^n$, define sets $H_t(\vec{b}) \subseteq \mathcal{C}$ ($t \ge 0$) inductively by:
$$H_0(\vec{b}) := \llbracket \psi_2 \rrbracket,$$
$$H_{t+1}(\vec{b}) := H_t(\vec{b}) \;\cup\; \Big\{\, c \in \llbracket \psi_1 \rrbracket \;\Big|\; \exists \text{ strongly } A\text{-feasible } \vec{\alpha}_A \text{ in } c \text{ with } \mathrm{pay}(c, \vec{\alpha}_A) \le \vec{b},\; \forall \overline{A}\text{-feasible } \vec{\alpha}_{\overline{A}} \text{ in } c:\; c' \in H_t(\vec{b} - \mathrm{pay}(c, \vec{\alpha}_A)) \,\Big\},$$
where $c' := \langle \delta(q, \vec{\alpha}_A \cup \vec{\alpha}_{\overline{A}}), \vec{m} + \mathrm{cost}(q, \mathcal{N}_{\mathrm{ag}}, \vec{\alpha}_A \cup \vec{\alpha}_{\overline{A}}) \rangle$. Then:
1. **(Monotonicity & Upward Closure):** $H_t(\vec{b}) \subseteq H_{t+1}(\vec{b})$, and if $\vec{b}_1 \le \vec{b}_2$ then $H_t(\vec{b}_1) \subseteq H_t(\vec{b}_2)$ for all $t \ge 0$.
2. **(Exact Characterization):** $(G, c) \models \langle A^{\vec{b}} \rangle (\psi_1 \mathcal{U} \psi_2)$ iff $c \in \bigcup_{t \ge 0} H_t(\vec{b})$.
3. **(Collapse at $K - 1$):** For every $\vec{b} \in (\mathbb{N} \cup \{\infty\})^n$, $\bigcup_{t \ge 0} H_t(\vec{b}) = H_{K - 1}(\vec{b})$.

*Proof.*
**(1)** Monotonicity is immediate by definition. Upward closure follows by a trivial induction on $t$: base $H_0(\vec{b}) = \llbracket \psi_2 \rrbracket$ is independent of $\vec{b}$; step: if $\mathrm{pay}(c, \vec{\alpha}_A) \le \vec{b}_1 \le \vec{b}_2$, then $\vec{b}_1 - \mathrm{pay}(c, \vec{\alpha}_A) \le \vec{b}_2 - \mathrm{pay}(c, \vec{\alpha}_A)$, so the induction hypothesis gives $H_t(\vec{b}_1 - \mathrm{pay}) \subseteq H_t(\vec{b}_2 - \mathrm{pay})$.

**(2)** ($\Leftarrow$) By induction on $t$, every $c \in H_t(\vec{b})$ has a $(\vec{b}, c)$-strategy ensuring $\psi_1 \mathcal{U} \psi_2$ within at most $t + 1$ configurations: at $t = 0$, $c \models \psi_2$ and $A$ plays `do-nothing` forever (payment $\vec{0}$, always strongly feasible); at $t + 1$, play the witnessing strongly feasible $\vec{\alpha}_A$ on step $1$ and then follow the induction-hypothesis $(\vec{b} - \mathrm{pay}(c, \vec{\alpha}_A), c')$-strategy (total payment $\le \mathrm{pay} + (\vec{b} - \mathrm{pay}) = \vec{b}$).
($\Rightarrow$) Let $F_A$ be a winning $(\vec{b}, c)$-strategy for $\psi_1 \mathcal{U} \psi_2$. Consider the tree of finite histories $C[1, s]$ consistent with $F_A$ that have not yet visited $\llbracket \psi_2 \rrbracket$. Since every action set $D(q)$ is finite, this tree is finitely branching, and because every outcome of $F_A$ hits $\llbracket \psi_2 \rrbracket$ at some finite index, the tree has no infinite branch. By König's lemma, the maximum number of nodes along any branch of this tree is finite, say $T \ge 0$ (with $T = 0$ for the empty tree when $c \in \llbracket \psi_2 \rrbracket$). Inducting on $T$: if $T = 0$, $c \in \llbracket \psi_2 \rrbracket = H_0(\vec{b})$; if $T \ge 1$, then $c \in \llbracket \psi_1 \rrbracket$, $\vec{\alpha}_A := F_A(c)$ is strongly feasible with $\mathrm{pay}(c, \vec{\alpha}_A) \le \vec{b}$ (by Definition 3), and for every $\overline{A}$-feasible $\vec{\alpha}_{\overline{A}}$ yielding $c'$, the residual strategy $h' \mapsto F_A(c \cdot h')$ is a winning $(\vec{b} - \mathrm{pay}(c, \vec{\alpha}_A), c')$-strategy of tree depth $\le T - 1$, giving $c' \in H_{T - 1}(\vec{b} - \mathrm{pay})$ and thus $c \in H_T(\vec{b})$.

**(3)** Suppose for contradiction that there exist $\vec{b}_0$ and $c_0 \in H_t(\vec{b}_0) \setminus H_{t-1}(\vec{b}_0)$ for some $t \ge K$. Construct $(c_0, \vec{b}_0), (c_1, \vec{b}_1), \dots, (c_K, \vec{b}_K)$ inductively for $s = 0, \dots, K - 1$ maintaining $c_s \in H_{t-s}(\vec{b}_s) \setminus H_{t-s-1}(\vec{b}_s)$ (note $t - s \ge 1$): since $c_s \notin H_{t-s-1}(\vec{b}_s)$, we have $c_s \notin H_0(\vec{b}_s) = \llbracket \psi_2 \rrbracket$; pick a strongly feasible $\vec{\alpha}_A$ with $\mathrm{pay} \le \vec{b}_s$ witnessing $c_s \in H_{t-s}(\vec{b}_s)$, and put $\vec{b}_{s+1} := \vec{b}_s - \mathrm{pay} \le \vec{b}_s$. Because $c_s \notin H_{t-s-1}(\vec{b}_s)$, there must exist an $\overline{A}$-feasible $\vec{\alpha}_{\overline{A}}$ yielding $c_{s+1}$ such that $c_{s+1} \in H_{t-s-1}(\vec{b}_{s+1})$ and (if $s < K - 1$, so $t - s - 2 \ge 0$) $c_{s+1} \notin H_{t-s-2}(\vec{b}_{s+1})$.
Now $c_0, c_1, \dots, c_K$ are $K + 1$ elements of $\mathcal{C}$ (size $K$), so by the pigeonhole principle there exist $0 \le i < j \le K$ with $c_i = c_j$. Since $\vec{b}_j \le \vec{b}_i$ and $t - j \le t - i - 1$, part (1) gives:
$$c_i = c_j \in H_{t-j}(\vec{b}_j) \subseteq H_{t-j}(\vec{b}_i) \subseteq H_{t-i-1}(\vec{b}_i),$$
contradicting $c_i \notin H_{t-i-1}(\vec{b}_i)$! $\square$

---

### Lemma 2 (Paying-Step Collapse for $\langle A^{\vec{\$}} \rangle \Box \psi$)

Fix $A \subseteq \mathcal{N}_{\mathrm{ag}}$ and $\psi$. For each budget $\vec{b} \in (\mathbb{N} \cup \{\infty\})^n$ and integer $t \ge 0$, define the greatest fixed point $P_t(\vec{b}) \subseteq \mathcal{C}$ recursively by:
- $P_0(\vec{b}) := \nu X.\, \Phi_{0, \vec{b}}(X)$, where
  $$\Phi_{0, \vec{b}}(X) := \big\{\, c \in \llbracket \psi \rrbracket \;\big|\; \exists \text{ strongly } A\text{-feasible } \vec{\alpha}_A \text{ in } c,\; \text{non-paying rel.\ to } (c, \vec{b}),\; \forall \overline{A}\text{-feasible } \vec{\alpha}_{\overline{A}}:\; c' \in X \,\big\};$$
- for $t \ge 1$, $P_t(\vec{b}) := \nu X.\, \Phi_{t, \vec{b}}(X)$, where
  $$\Phi_{t, \vec{b}}(X) := \Big\{\, c \in \llbracket \psi \rrbracket \;\Big|\; \exists \text{ strongly } A\text{-feasible } \vec{\alpha}_A \text{ in } c \text{ with } \mathrm{pay}(c, \vec{\alpha}_A) \le \vec{b},\; \forall \overline{A}\text{-feasible } \vec{\alpha}_{\overline{A}}:\; (\text{non-paying} \implies c' \in X) \;\land\; (\text{paying} \implies c' \in P_{t-1}(\vec{b} - \mathrm{pay}(c, \vec{\alpha}_A))) \,\Big\}.$$
*(All operators $\Phi_{t, \vec{b}}$ are monotone on $(2^{\mathcal{C}}, \subseteq)$, so their greatest fixed points exist by Knaster–Tarski and equal the union of all post-fixed points $X \subseteq \Phi_{t, \vec{b}}(X)$.)* Then:
1. **(Monotonicity & Upward Closure):** For all $t \ge 0$ and all $\vec{b}_1 \le \vec{b}_2$, we have $P_t(\vec{b}_1) \subseteq P_{t+1}(\vec{b}_1)$ and $P_t(\vec{b}_1) \subseteq P_t(\vec{b}_2)$.
2. **(Exact Characterization):** $(G, c) \models \langle A^{\vec{b}} \rangle \Box \psi$ iff $c \in \bigcup_{t \ge 0} P_t(\vec{b})$.
3. **(Collapse at $K$):** For every $\vec{b} \in (\mathbb{N} \cup \{\infty\})^n$, $\bigcup_{t \ge 0} P_t(\vec{b}) = P_K(\vec{b})$.

*Proof.*
**(1)** *Monotonicity:* $P_0(\vec{b})$ is a post-fixed point of $\Phi_{1, \vec{b}}$ (non-paying actions satisfy $\mathrm{pay} \le \vec{b}$ vacuously), so $P_0(\vec{b}) \subseteq P_1(\vec{b})$; inductively, $P_{t-1} \subseteq P_t$ implies $\Phi_{t, \vec{b}}(X) \subseteq \Phi_{t+1, \vec{b}}(X)$ for all $X$, so $P_t(\vec{b}) \subseteq P_{t+1}(\vec{b})$.
*Upward closure:* Induct on $t$ (quantified over all $\vec{b}_1 \le \vec{b}_2$ simultaneously).
- Base $t = 0$: $\vec{b}_1 \le \vec{b}_2$ implies $\mathrm{fin}(\vec{b}_2) \subseteq \mathrm{fin}(\vec{b}_1)$, so any action non-paying for $\vec{b}_1$ is also non-paying for $\vec{b}_2$; hence $\Phi_{0, \vec{b}_1}(X) \subseteq \Phi_{0, \vec{b}_2}(X)$ and $P_0(\vec{b}_1) \subseteq P_0(\vec{b}_2)$.
- Step $t \ge 1$: put $X := P_t(\vec{b}_1)$ and take any $c \in X$ with witnessing strongly feasible $\vec{\alpha}_A$ ($\mathrm{pay} \le \vec{b}_1 \le \vec{b}_2$). For any $\overline{A}$-feasible $\vec{\alpha}_{\overline{A}}$ yielding $c'$:
  - if $\vec{\alpha}_A$ is **paying** for $\vec{b}_2$, then since $\mathrm{fin}(\vec{b}_2) \subseteq \mathrm{fin}(\vec{b}_1)$ it is also paying for $\vec{b}_1$, so $c' \in P_{t-1}(\vec{b}_1 - \mathrm{pay}) \subseteq P_{t-1}(\vec{b}_2 - \mathrm{pay})$ by IH (as $\vec{b}_1 - \mathrm{pay} \le \vec{b}_2 - \mathrm{pay}$);
  - if $\vec{\alpha}_A$ is **non-paying** for $\vec{b}_2$: either it is also non-paying for $\vec{b}_1$ (so $c' \in X$), or it is paying for $\vec{b}_1$ (meaning it pays only on coordinates where $\vec{b}_1[k] < \infty = \vec{b}_2[k]$), in which case $c' \in P_{t-1}(\vec{b}_1 - \mathrm{pay}) \subseteq P_{t-1}(\vec{b}_1) \subseteq P_t(\vec{b}_1) = X$ by IH (since $\vec{b}_1 - \mathrm{pay} \le \vec{b}_1$) and monotonicity!
  Thus $X \subseteq \Phi_{t, \vec{b}_2}(X)$, so $P_t(\vec{b}_1) = X \subseteq P_t(\vec{b}_2)$.

**(2)** ($\Leftarrow$) By induction on $t$: for any $c \in P_t(\vec{b})$, pick a witnessing strongly feasible action $\vec{\alpha}_A(u)$ for every $u \in P_t(\vec{b})$; play $\vec{\alpha}_A(u)$ while remaining in $P_t(\vec{b})$ (all steps stay in $\llbracket \psi \rrbracket$ and are non-paying, leaving $\vec{b}$ unchanged), and upon any paying step (possible only if $t \ge 1$) to $c' \in P_{t-1}(\vec{b} - \mathrm{pay})$, switch to the IH winning $(\vec{b} - \mathrm{pay}, c')$-strategy (total payment $\le \mathrm{pay} + (\vec{b} - \mathrm{pay}) = \vec{b}$).
($\Rightarrow$) Let $F_A$ be a winning $(\vec{b}, c)$-strategy for $\Box \psi$. Put $T := \sum_{k \in \mathrm{fin}(\vec{b})} \vec{b}[k] \in \mathbb{N}$ (finite!). We prove by induction on $T$ that $c \in P_T(\vec{b})$. Let $X \subseteq \mathcal{C}$ be the set of configurations $u$ reachable from $c$ by a finite history $h$ consistent with $F_A$ along which **no** paying step relative to $\vec{b}$ occurs (so $c \in X$ via the length-1 history $c$, and every $u \in X$ satisfies $\psi$ and has remaining budget exactly $\vec{b}$). For each $u \in X$, fix one such non-paying history $h_u$ and set $\vec{\alpha}_A := F_A(h_u)$ (strongly feasible, $\mathrm{pay}(u, \vec{\alpha}_A) \le \vec{b}$). For any $\overline{A}$-feasible $\vec{\alpha}_{\overline{A}}$ yielding $u'$:
- if $\vec{\alpha}_A$ is non-paying relative to $(u, \vec{b})$, then $h_u \cdot u'$ is non-paying and consistent with $F_A$, so $u' \in X$;
- if $\vec{\alpha}_A$ is paying relative to $(u, \vec{b})$, then some finite coordinate strictly decreases, so $T \ge 1$ and $\vec{b}' := \vec{b} - \mathrm{pay}(u, \vec{\alpha}_A)$ has finite-coordinate sum $T' \le T - 1$; the residual strategy $h' \mapsto F_A(h_u \cdot h')$ is a winning $(\vec{b}', u')$-strategy for $\Box \psi$, so by IH and monotonicity, $u' \in P_{T'}(\vec{b}') \subseteq P_{T-1}(\vec{b}')$.
Thus $X \subseteq \Phi_{T, \vec{b}}(X)$, giving $c \in X \subseteq P_T(\vec{b})$!

**(3)** First prove the **Step Claim:** for every $s \ge 1$, every $\vec{b}$, and every $c \in P_s(\vec{b}) \setminus P_{s-1}(\vec{b})$, there exist $\vec{b}' \le \vec{b}$ and $c' \in P_{s-1}(\vec{b}')$ such that (if $s \ge 2$) $c' \notin P_{s-2}(\vec{b}')$.
*Proof of Step Claim:* Since $c \in P_s(\vec{b})$, pick a witnessing action $\vec{\alpha}_A(u)$ for every $u \in P_s(\vec{b})$ (giving a post-fixed point $P_s(\vec{b}) \subseteq \Phi_{s, \vec{b}}(P_s(\vec{b}))$). Let $Z \subseteq P_s(\vec{b})$ be the set of configurations reachable from $c$ by following $\vec{\alpha}_A(\cdot)$ along zero or more non-paying steps. Then $c \in Z \subseteq \llbracket \psi \rrbracket$, and for every $u \in Z$, every non-paying outcome of $\vec{\alpha}_A(u)$ stays in $Z$, while every paying outcome lands in $P_{s-1}(\vec{b} - \mathrm{pay})$. If $s = 1$, picking any paying outcome (which must exist, since otherwise $Z \subseteq \Phi_{0, \vec{b}}(Z)$, forcing $c \in P_0(\vec{b})$, contradiction!) yields $c' \in P_0(\vec{b}')$ with $\vec{b}' \le \vec{b}$. If $s \ge 2$ and every paying outcome from every $u \in Z$ lay in $P_{s-2}(\vec{b} - \mathrm{pay})$, then $Z \subseteq \Phi_{s-1, \vec{b}}(Z)$, forcing $c \in Z \subseteq P_{s-1}(\vec{b})$ — contradiction! Hence some $u \in Z$ has a paying outcome $c'$ with $\vec{b}' := \vec{b} - \mathrm{pay}(u, \vec{\alpha}_A(u)) \le \vec{b}$ satisfying $c' \in P_{s-1}(\vec{b}') \setminus P_{s-2}(\vec{b}')$. $\square$

Now suppose for contradiction that $c_0 \in P_t(\vec{b}_0) \setminus P_{t-1}(\vec{b}_0)$ for some $t \ge K + 1$. Applying the Step Claim $K$ times produces $(c_0, \vec{b}_0), (c_1, \vec{b}_1), \dots, (c_K, \vec{b}_K)$ with $\vec{b}_0 \ge \vec{b}_1 \ge \cdots \ge \vec{b}_K$, $c_s \in P_{t-s}(\vec{b}_s)$ for all $0 \le s \le K$, and $c_s \notin P_{t-s-1}(\vec{b}_s)$ for all $0 \le s \le K$ (since $t - K - 1 \ge 0$). Since $|\mathcal{C}| = K < K + 1$, there exist $0 \le i < j \le K$ with $c_i = c_j$. By part (1), since $\vec{b}_j \le \vec{b}_i$ and $t - j \le t - i - 1$:
$$c_i = c_j \in P_{t-j}(\vec{b}_j) \subseteq P_{t-j}(\vec{b}_i) \subseteq P_{t-i-1}(\vec{b}_i),$$
contradicting $c_i \notin P_{t-i-1}(\vec{b}_i)$! $\square$

---

### Alternating Polynomial-Time Algorithm (`APTIME = PSPACE`)

We define a recursive alternating procedure $\mathrm{Eval}(c, \psi)$ deciding $(G, c) \models \psi$, keeping every input integer in binary (so budgets $\vec{b}$ always satisfy $\vec{0} \le \vec{b} \le \vec{\$}$, never growing in bit-length!). Let $L := |\varphi| + |G|$ denote the total input bit-length, and recall $K \le |Q| (M + 1)^r = \mathrm{poly}(L)$ for fixed $r, M$.

- **$\psi = p$ or $\langle \sim \vec{m}' \rangle$:** check deterministically in $\mathrm{poly}(L)$ time.
- **$\psi = \neg \psi_1$:** negate the result of $\mathrm{Eval}(c, \psi_1)$ (flip `∃`/`∀` states).
- **$\psi = \psi_1 \wedge \psi_2$:** universally branch to $\mathrm{Eval}(c, \psi_1)$ and $\mathrm{Eval}(c, \psi_2)$.
- **$\psi = \langle A^{\vec{\$}} \rangle \bigcirc \psi_1$:** existentially guess $\vec{\alpha}_A$ with $\mathrm{pay}(c, \vec{\alpha}_A) \le \vec{\$}$; universally guess $\vec{\alpha}_{\overline{A}}$: if $\vec{\alpha}_{\overline{A}}$ is **not** $\overline{A}$-feasible in $c$, accept vacuously; otherwise verify $\vec{0} \le \mathrm{cost}(q, \mathcal{N}_{\mathrm{ag}}, \vec{\alpha}) + \vec{m} \le \vec{m}_0$ (strong feasibility; also check $\vec{\alpha}_A$ is $A$-feasible!) and recursively call $\mathrm{Eval}(c', \psi_1)$.
- **$\psi = \langle A^{\vec{\$}} \rangle (\psi_1 \mathcal{U} \psi_2)$:** call $\mathrm{EvalU}(c, \vec{\$}, K - 1)$ (valid by Lemma 1), where $\mathrm{EvalU}(c, \vec{b}, t)$:
  1. **Existentially branch** to: either verify $\mathrm{Eval}(c, \psi_2)$ (accept), OR — if $t \ge 1$ — verify $\mathrm{Eval}(c, \psi_1)$ **and** existentially guess an $A$-feasible action $\vec{\alpha}_A$ with $\mathrm{pay}(c, \vec{\alpha}_A) \le \vec{b}$ such that for every $\vec{\alpha}_{\overline{A}}$: if $\vec{\alpha}_{\overline{A}}$ is **not** $\overline{A}$-feasible in $c$, accept vacuously; otherwise verify strong feasibility ($\vec{0} \le \mathrm{cost}(q, \mathcal{N}_{\mathrm{ag}}, \vec{\alpha}_A \cup \vec{\alpha}_{\overline{A}}) + \vec{m} \le \vec{m}_0$) and recursively call $\mathrm{EvalU}(c', \vec{b} - \mathrm{pay}(c, \vec{\alpha}_A), t - 1)$.
     *(Equivalently, existentially guess a bit `stop ∈ {0, 1}`: if `stop = 1`, return $\mathrm{Eval}(c, \psi_2)$; if `stop = 0`, reject if $t = 0$, else universally check `Eval(c, ψ_1)` and `∃ α_A ∀ α_{\overline{A}}` [if $\overline{A}$-feasible: check strong feasibility and `EvalU(c', b - pay, t - 1)`].)*
- **$\psi = \langle A^{\vec{\$}} \rangle \Box \psi_1$:** call $\mathrm{InP}(c, \vec{\$}, K)$ (valid by Lemma 2), where $\mathrm{InP}(c, \vec{b}, t)$:
  1. Existentially guess a subset $X \subseteq \mathcal{C}$ (size $K$ bits!) with $c \in X$, and for each $u \in X$ guess an action $\vec{\alpha}_A(u)$ (at most $K$ actions, $\mathrm{poly}(L)$ bits total!).
  2. Universally pick **one** $u \in X$ and universally branch into:
     - verify $\mathrm{Eval}(u, \psi_1)$ (and halt!);
     - verify $\vec{\alpha}_A(u)$ is strongly $A$-feasible in $u$ and $\mathrm{pay}(u, \vec{\alpha}_A(u)) \le \vec{b}$ (via `∀ α_{\overline{A}}`, and halt!);
     - universally guess $\vec{\alpha}_{\overline{A}}$: if $\vec{\alpha}_{\overline{A}}$ is **not** $\overline{A}$-feasible in $u$, accept vacuously; otherwise compute $u'$:
       - if $\vec{\alpha}_A(u)$ is non-paying relative to $(u, \vec{b})$: check $u' \in X$ (and halt!);
       - if $\vec{\alpha}_A(u)$ is paying relative to $(u, \vec{b})$: reject if $t = 0$, else call $\mathrm{InP}(u', \vec{b} - \mathrm{pay}(u, \vec{\alpha}_A(u)), t - 1)$!

**Correctness:** Immediate from Lemmas 1 and 2 (each `InP(c, b, t)` accepts iff there exists a post-fixed point $X \subseteq \Phi_{t, \vec{b}}(X)$ containing $c$, iff $c \in P_t(\vec{b})$!).
*(Edge case: if $K = 0$, i.e., $Q = \emptyset$, vacuous; for all $K \ge 1$, $K - 1 \ge 0$.)*

**Alternating Time (Tree Depth) Analysis:** Let $D(\psi)$ be the maximum root-to-leaf path length of $\mathrm{Eval}(\cdot, \psi)$, and let $p(L) = \mathrm{poly}(L)$ upper-bound the single-call work (guessing $X$, guessing $\vec{\alpha}_A(u)$, computing $\mathrm{pay}$, checking feasibility, updating $\vec{b} - \mathrm{pay}$):
- $D(p) = D(\langle \sim \vec{m}' \rangle) \le p(L)$; $D(\neg \psi_1) \le D(\psi_1) + O(1)$; $D(\psi_1 \wedge \psi_2) \le \max(D(\psi_1), D(\psi_2)) + O(1)$;
- $D(\langle A^{\vec{\$}} \rangle \bigcirc \psi_1) \le p(L) + D(\psi_1)$;
- $D(\langle A^{\vec{\$}} \rangle (\psi_1 \mathcal{U} \psi_2)) \le K \cdot p(L) + \max(D(\psi_1), D(\psi_2))$ *(since every branch either evaluates $\psi_1/\psi_2$ and terminates, or decrements $t$)*;
- $D(\langle A^{\vec{\$}} \rangle \Box \psi_1) \le (K + 1) \cdot p(L) + D(\psi_1)$ *(since every branch either evaluates $\psi_1$ and terminates, checks feasibility/$u' \in X$ and terminates, or decrements $t$!)*.

By structural induction on $\varphi$, **$D(\varphi) \le |\varphi| \cdot (K + 1) \cdot p(L) = \mathrm{poly}(L)$** (strictly additive, never multiplicative!). By Chandra–Kozen–Stockmeyer (1981), $\mathsf{APTIME} = \mathsf{PSPACE}$, so `PRBATL` model checking for fixed constants $r, M$ lies in **$\mathsf{PSPACE}$**! $\square$

---

## 2. Proof of `PSPACE`-Hardness (Already for $r = 1, M = 1, \rho \equiv 1, \vec{\$} \in \{0, 1\}^n$, Reachability)

We reduce from **QBF**: given a quantified CNF formula
$$\Psi = \exists x_1\, \forall y_1\, \exists x_2\, \forall y_2\, \cdots\, \exists x_k\, \forall y_k:\; \bigwedge_{\ell = 1}^{m} C_\ell$$
(pad with unused dummy variables to enforce alternating blocks and $k \ge 1$; if $m = 0$ output a trivial YES instance, and if any $C_\ell$ is empty route its gadget directly to $\bot$).

Construct a priced game structure $G$ with:
- **$r = 1$ resource, $\vec{m}_0 = \langle 1 \rangle$** ($M = 1$), initial configuration $c_0 = \langle q_{x, 1}, \langle 1 \rangle \rangle$;
- **$n = 4k + 2$ agents:** proponent team $A := \{d_0\} \cup \{t_i, f_i, t^y_i, f^y_i : 1 \le i \le k\}$ and opponent team $\overline{A} := \{e\}$;
- **Constant unit price:** $\rho(\langle m \rangle, q, a) := \langle 1 \rangle$ for all $m \in \{0, 1\}, q \in Q, a \in \mathcal{N}_{\mathrm{ag}}$;
- **Money vector & formula:** $\vec{\$}[d_0] := 0$, $\vec{\$}[e] := 0$ (unused since $e \notin A$), and $\vec{\$}[a] := 1$ for all $a \in A \setminus \{d_0\}$; formula $\varphi := \langle A^{\vec{\$}} \rangle \Diamond p$, with a single proposition $p$ true only at `win`.

**Locations and transitions** (unspecified agents always have only action $1$ = `do-nothing` with $\mathrm{cost} = \langle 0 \rangle$, and action $1$ always has $\mathrm{cost} = \langle 0 \rangle$):
1. **Sinks `win` ($\pi = \{p\}$) and $\bot$ ($\pi = \emptyset$):** all agents have only action $1$, self-looping.
2. **Existential gadget ($1 \le i \le k$):**
   - At $q_{x, i}$: only $t_i, f_i$ have action $2$ ($\mathrm{cost} = \langle -1 \rangle$). Profile $(t_i{=}1, f_i{=}1) \mapsto \bot$; $(t_i{=}2, f_i{=}1) \mapsto r_{x, i}$ (drains $t_i$, represents $x_i = \mathrm{false}$); $(t_i{=}1, f_i{=}2) \mapsto r_{x, i}$ (drains $f_i$, represents $x_i = \mathrm{true}$); $(t_i{=}2, f_i{=}2)$ has total cost $\langle -2 \rangle$ (not $A$-feasible at $m = 1$, so disallowed by Definition 2).
   - At $r_{x, i}$ ($m = 0$): only $d_0$ has action $2$ ($\mathrm{cost} = \langle +1 \rangle$, hence $\mathrm{consd} = \langle 0 \rangle$ and payment $0 \le \vec{\$}[d_0]$!), leading to $q_{y, i}$ (restoring $m = 1$); action $1 \mapsto \bot$.
3. **Universal gadget ($1 \le i \le k$):**
   - At $q_{y, i}$ ($m = 1$): only $e \in \overline{A}$ has action $2$ ($\mathrm{cost} = \langle 0 \rangle$). Action $1 \mapsto \mathrm{force}^t_i$ (sets $y_i = \mathrm{false}$), action $2 \mapsto \mathrm{force}^f_i$ (sets $y_i = \mathrm{true}$).
   - At $\mathrm{force}^t_i$ (resp. $\mathrm{force}^f_i$) ($m = 1$): only $t^y_i$ (resp. $f^y_i$) has action $2$ ($\mathrm{cost} = \langle -1 \rangle$) leading to $r_{y, i}$; action $1 \mapsto \bot$.
   - At $r_{y, i}$ ($m = 0$): only $d_0$ has action $2$ ($\mathrm{cost} = \langle +1 \rangle$, payment $0$), leading to $q_{x, i+1}$ (or $q_{\mathrm{chk}, 1}$ if $i = k$) with $m = 1$; action $1 \mapsto \bot$.
4. **Clause selection ($1 \le \ell \le m$):**
   - For $1 \le \ell < m$, at $q_{\mathrm{chk}, \ell}$: only $e$ has action $2$ ($\mathrm{cost} = \langle 0 \rangle$); action $1 \mapsto q_{C, \ell, 1}$, action $2 \mapsto q_{\mathrm{chk}, \ell + 1}$. (If $\ell = m$, $e$ has only action $1 \mapsto q_{C, m, 1}$.)
5. **Literal check for $C_\ell = (\lambda_1 \vee \cdots \vee \lambda_{s_\ell})$:**
   - If $s_\ell = 0$, $q_{C, \ell, 1}$ goes unconditionally to $\bot$.
   - Otherwise, associate agent $a(x_i) := t_i$, $a(\neg x_i) := f_i$, $a(y_i) := t^y_i$, $a(\neg y_i) := f^y_i$. At $q_{C, \ell, s}$ ($1 \le s \le s_\ell$, $m = 1$): only $a(\lambda_s)$ has action $2$ ($\mathrm{cost} = \langle -1 \rangle$) leading to `win`; action $1 \mapsto q_{C, \ell, s+1}$ (or $\bot$ if $s = s_\ell$).

Clearly $|Q| = O(k + \sum_\ell |C_\ell|)$, $|D(q)| \le 4$ for every $q \in Q$ (at most two agents have $2$ actions), $G$ is built in deterministic polynomial time, and $e$ always has $\mathrm{cost} = \langle 0 \rangle$ (so every $A$-feasible action is strongly $A$-feasible).

**Equivalence ($G \models \langle A^{\vec{\$}} \rangle \Diamond p \iff \Psi$ is true):**
- At the entry to $q_{\mathrm{chk}, 1}$, $m = 1$, and by construction each existential variable $x_i$ has drained **exactly one** of $\{t_i, f_i\}$ (leaving $t_i$ with $\$1$ iff $x_i = \mathrm{true}$, and $f_i$ with $\$1$ iff $x_i = \mathrm{false}$), while each universal variable $y_i$ had $e$ force draining $t^y_i$ (leaving $f^y_i$ with $\$1$, representing $y_i = \mathrm{false}$) or draining $f^y_i$ (leaving $t^y_i$ with $\$1$, representing $y_i = \mathrm{true}$). No agent in $A \setminus \{d_0\}$ can spend at any other state before $q_{\mathrm{chk}, 1}$, and `d_0` always pays $0$ to restore $m = 1$.
- ($\Rightarrow$) A winning $(\vec{\$}, c_0)$-strategy for $A$ chooses a valid move at every $q_{x, i}$ (defining $x_i \in \{\mathrm{true}, \mathrm{false}\}$) in response to every prior choice of $e$ at $q_{y, j}$ ($j < i$). For every full assignment $(\vec{x}, \vec{y})$ and every clause $C_\ell$, $e$ can direct the play to $q_{C, \ell, 1}$; to avoid $\bot$ and reach `win`, some $a(\lambda_s)$ ($\lambda_s \in C_\ell$) must spend $\$1$, which requires $a(\lambda_s)$ to still hold $\$1$, i.e., $\lambda_s$ is satisfied by $(\vec{x}, \vec{y})$. Thus $\Psi$ is true.
- ($\Leftarrow$) Conversely, given a winning $\exists$-strategy for $\Psi$, $A$ plays the prescribed $x_i$ at each $q_{x, i}$, obeys $e$'s forced drain at $\mathrm{force}^t_i / \mathrm{force}^f_i$, restores $m = 1$ via $d_0$, and when $e$ selects $C_\ell$ spends $\$1$ with the agent $a(\lambda_s)$ of a satisfied literal $\lambda_s \in C_\ell$ (which still holds $\$1$) to reach `win` (then plays `do-nothing` forever). $\blacksquare$

---

## Verification & Status

- **Exact zero-float verification (`verify.py`):** pure stdlib exact integer/bool arithmetic (zero floats, `/`, `//`, `**`), exit `0`, all 5 suites `PASS`:
  1. **Suite 0:** Zero-float AST audit (`AST_BAD: []`).
  2. **Suite 1 (`Example ex:feasible_again` from `2definitions.tex` L485–503):** Exact verification that $\langle q_0, \langle 1 \rangle \rangle \models \psi$, $\langle q_0, \langle 2 \rangle \rangle \not\models \psi$, $\langle q_0, \langle 0 \rangle \rangle \not\models \psi$.
  3. **Suite 2 (Lemma 1 collapse $H_{K-1} = \bigcup_t H_t$):** Exact verification on `100` random priced game structures (`r ∈ {1, 2}`, `M ∈ {1, 2}`, `n ∈ {2, 3}`, prices `0..3`, budgets `0..5 ∪ {∞}`, action costs in `{-1, 0, 1}`), plus upward-closure check.
  4. **Suite 3 (Lemma 2 collapse $P_K = \bigcup_t P_t$ & $\Phi_{t, \vec{b}}$ post-fixed point soundness):** Exact verification on `100` random priced game structures (`r ∈ {1, 2}`, `M ∈ {1, 2}`, `n ∈ {2, 3}`, prices `0..3`, budgets `0..5 ∪ {∞}`, action costs in `{-1, 0, 1}`), plus upward-closure and `InP` witness checks.
  5. **Suite 4 (Section 2 `QBF` → `PRBATL` with $r = 1, M = 1, \rho \equiv 1, \vec{\$} \in \{0, 1\}^n$):** Exact equivalence `eval_prbatl == eval_qbf` across `36` random & crafted `∃∀` / `∃∀∃∀` formulas (TRUE & FALSE, tautologies, empty clauses, checking $|D(q)| \le 4$ everywhere, strong feasibility, and exact `consd`).
- **Status:** `status: screened` (Gate 1 `PASS` [`check-2`, `#1421`], Gate 2 `PASS` [`watch-1`, `#1420`]; blind Pro audit R1 [`audit-2`, `#1633`] fixes applied — pending R2).

## References

1. D. Della Monica, M. Napoli, and M. Parente. *Model checking coalitional games in shortage resource scenarios.* *GandALF 2013*, *EPTCS* **119**, pp. 240–255, 2013 (`doi:10.4204/EPTCS.119.20`, `arXiv:1307.4479v1`).
2. D. Della Monica, M. Napoli, and M. Parente. *On a Logic for Coalitional Games with Priced-Resource Agents.* *ENTCS* **278**, pp. 215–228, 2011 (`doi:10.1016/j.entcs.2011.10.017`).
3. A. K. Chandra, D. C. Kozen, and L. J. Stockmeyer. *Alternation.* *J. ACM* **28**(1), pp. 114–133, 1981 (`doi:10.1145/322234.322243`).
