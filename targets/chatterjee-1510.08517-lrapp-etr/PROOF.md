# Proof: `LRAPP` Realizability with Angelic Non-Determinism Is $\exists\mathbb{R}$-Complete

## Theorem

**Theorem 1.** The $\mathrm{LRAPP}$ realizability problem (`arXiv:1510.08517`, `thm:mainalgorithm`; *POPL 2016*, *ACM SIGPLAN Notices* **51**(1):327–342, `doi:10.1145/2914770.2837639`, proceedings DOI `10.1145/2837614.2837639`; *ACM TOPLAS* **40**(2), Art. 7, pp. 7:1–7:45, 2018, `doi:10.1145/3174800`) is **$\exists\mathbb{R}$-complete**, closing the prior `NP-hard and in PSPACE` gap.

Moreover, $\exists\mathbb{R}$-hardness already holds for **structured, non-probabilistic, non-demonic** $\mathrm{APP}$s (generated strictly by the grammar of Figure 1 of `arXiv:1510.08517`) with **simple guards** (matching `thm:mainalgorithm`(3) and `semantics.tex` L385), a single `while` loop, zero random variables, and an inductive linear invariant $I$ whose assertions consist only of non-negativity, equality, and one-hot Boolean flags (plus the loop exit guard $x_0 < 1$).

*(Recall $\exists\mathbb{R}$ is the complexity class of problems polynomial-time many-one reducible to deciding the truth of existential sentences $\exists y_1 \cdots \exists y_m\, \Phi(y_1, \dots, y_m)$ over $(\mathbb{R}, +, \cdot, 0, 1, =, \le)$, where $\Phi$ is a quantifier-free Boolean combination of polynomial equations and inequalities with integer coefficients. We have $\mathrm{NP} \subseteq \exists\mathbb{R} \subseteq \mathrm{PSPACE}$.)*

---

## Membership in $\exists\mathbb{R}$

Let $(P, \mathcal{G}_P, I)$ be an instance of $\mathrm{LRAPP}$ realizability with rational program constants, probabilities, random-variable expectations $\mathbb{E}_{\mathcal{R}}(r)$, and linear invariant assertions $I(\ell) = \{H_{1, \ell}, \dots, H_{k_\ell, \ell}\}$.

By Algorithm $\mathrm{LRSMSynth}$ (`arXiv:1510.08517`, Section 3.1):
1. In polynomial time, using Lemma `lemm:linearemptiness` (linear feasibility with strict and non-strict inequalities), discard any empty assertion $H_{k, \ell}$ or $H_{k, \ell} \wedge \phi'$.
2. By Farkas' Lemma, Motzkin's Transposition Theorem, and Lemma `lemm:closedness` (every target set in C2, C3, and C4—including finite unions of closed half-spaces at angelic locations—is closed), there exists an LRSM $\eta$ wrt $I$ for $\mathcal{G}_P$ (with $\varepsilon \ge 1$ and $K, K' \le -1$) if and only if the polynomial-size existentially quantified formula
   $$\Xi_P := \varepsilon \ge 1 \;\land\; K, K' \le -1 \;\land\; \bigwedge_{\ell \in L} (\phi_\ell \land \varphi_\ell)$$
   is satisfiable over $\mathbb{R}$.
3. Every constraint in $\Xi_P$ is a polynomial (in fact degree $\le 2$) inequality or equation with rational coefficients over the real variables $(\{\mathbf{a}^\ell, b^\ell\}_{\ell \in L}, \varepsilon, K, K', \{\xi^{k,\ell}, \zeta^{k,\ell}\})$, where each Motzkin assertion $\Psi[\overline{H_{k,\ell}}, \mathbf{C}^\ell, \mathbf{d}^\ell](\xi^{k,\ell}, \zeta^{k,\ell})$ uses **fresh** multiplier variables $(\xi^{k,\ell}, \zeta^{k,\ell})$ per $(k, \ell)$ (avoiding the minor indexing typo in `arXiv:1510.08517`, `termination.tex` L595). Moreover, each strict inequality $\mathbf{1}^{\mathrm{T}}\zeta^{k,\ell} > 0$ is equivalently replaced by $\mathbf{1}^{\mathrm{T}}\zeta^{k,\ell} = 1$ (since $\Psi$ is positively homogeneous in $(\xi^{k,\ell}, \zeta^{k,\ell})$: dividing a solution by $\mathbf{1}^{\mathrm{T}}\zeta^{k,\ell} > 0$ preserves all linear constraints and non-negativity). Clearing rational denominators yields a polynomial-size existential sentence over $(\mathbb{R}, +, \cdot, 0, 1, =, \le)$.

Hence $\mathrm{LRAPP}$ realizability belongs to $\exists\mathbb{R}$.

*(Note on strict inequalities in `APP` guards: any guard $G(\tau)$ in DNF is partitioned into conjunctions $\phi'$, and for every non-empty $H_{k, \ell} \wedge \phi'$, Lemma `lemm:closedness` justifies replacing strict inequalities by non-strict inequalities in $\overline{H_{k, \ell} \wedge \phi'}$. Note also that for a fixed instance of $\mathrm{APP}$ with binary-encoded constants, all denominators in $\Xi_P$ have polynomial bit-length.)*

---

## $\exists\mathbb{R}$-Hardness (Reduction from `ETR-INV`)

We reduce from **`ETR-INV`**, proved $\exists\mathbb{R}$-complete by Abrahamsen, Adamaszek, and Miltzow (*J. ACM* **69**(1), Art. 4, pp. 4:1–4:70, 2022, `doi:10.1145/3486220`, `arXiv:1704.06969v4`, `def:etrinv`): given real variables $v_1, \dots, v_n$ and a finite set of equations $\mathcal{C}$ of the form
$$v_i = 1, \qquad v_i + v_j = v_k, \qquad v_i \cdot v_j = 1,$$
decide whether there exists an assignment $v_1, \dots, v_n \in [\frac{1}{2}, 2]$ satisfying all equations in $\mathcal{C}$.

### Step 1: Homogeneous Rescaling and Auxiliary Variables

If any equation in $\mathcal{C}$ has the form $v_i + v_j = v_i$ or $v_i + v_j = v_j$, it forces $v_j = 0$ (resp. $v_i = 0$), contradicting $v_j \in [\frac{1}{2}, 2]$; in that case output the fixed non-terminating $\mathrm{APP}$ `while (x >= 0) do skip od` (with initial $x = 0$ and invariant $I(\ell) = \{x \ge 0\}$), which has no LRSM by Theorem `thm:supermartingale-correctness`.

Otherwise, rescale $\hat{v}_i := v_i / 2 \in [\frac{1}{4}, 1]$ and introduce a positive homogeneous scale variable $u_0 > 0$ representing $1$, with $u_i := u_0 \hat{v}_i$ and an auxiliary variable $u_{0q}$ representing $\frac{1}{4} u_0$. List the inversion constraints as $e = 1, \dots, m$. For each inversion $e$:
- if $i = j$ (i.e., $v_i^2 = 1$), introduce a fresh copy variable $u_{\tilde{j}_e}$ constrained by $u_{\tilde{j}_e} = u_i$, and replace the second factor by $u_{\tilde{j}_e}$ so that $i \neq j$ for every inversion;
- introduce two fresh auxiliary variables $u_e'$ and $w_e$.

Let $X$ be the finite set of all continuous variables:
$$X := \{x_0, x_{0q}, x_1, \dots, x_n\} \cup \{x_{\tilde{j}_e} : e \text{ had } i=j\} \cup \{x_e', x_{w_e} : e \in [m]\}.$$
(We write $u_x$ for the homogeneous variable associated with $x \in X$; note $|X| = O(n + m)$.)

Collect a finite list of $R$ gadget constraints ($r = 1, \dots, R$), each associated with a fresh Boolean selector variable $z_r$ and a non-empty polyhedral cone $C_r \subseteq \mathbb{R}_{\ge 0}^X$:

1. **Quarter constraint ($u_{0q} = \frac{1}{4} u_0$):** two deterministic gadgets enforcing $4 u_{0q} \le u_0$ and $u_0 \le 4 u_{0q}$.
2. **Range bounds ($\frac{1}{4} u_0 \le u_i \le u_0$ for all $i \in [n]$):** two deterministic gadgets enforcing $u_{0q} \le u_i$ and $u_i \le u_0$.
3. **Copy constraints ($u_{\tilde{j}_e} = u_i$ for each copied inversion):** two deterministic gadgets enforcing $u_{\tilde{j}_e} \le u_i$ and $u_i \le u_{\tilde{j}_e}$.
4. **Unit constraints ($v_i = 1$, i.e., $2 u_i = u_0$):** two deterministic gadgets enforcing $2 u_i \le u_0$ and $u_0 \le 2 u_i$.
5. **Addition constraints ($v_i + v_j = v_k$, i.e., $u_i + u_j = u_k$):**
   - if $i = j$ ($i \neq k$): two deterministic gadgets enforcing $2 u_i \le u_k$ and $u_k \le 2 u_i$;
   - if $i, j, k$ are pairwise distinct: two deterministic gadgets enforcing $u_i + u_j \le u_k$ and $u_k \le u_i + u_j$.
6. **Inversion constraints ($v_i \cdot v_j = 1$, i.e., $u_i \cdot u_j = \frac{1}{4} u_0^2$, with $i \neq j$):**
   - two deterministic addition gadgets enforcing $u_i + u_e' = u_0$ (note $i, e', 0$ distinct) and two enforcing $u_{0q} + w_e = u_j$ (note $0q, w_e, j$ distinct);
   - **one angelic gadget** (with the 6 pairwise-distinct variables $x_0, x_j, x_i, x_e', x_{0q}, x_{w_e}$) enforcing
     $$\exists t_e \in [0, 1]: \quad t_e u_0 \le u_i,\quad (1 - t_e) u_0 \le u_e',\quad t_e u_j \le u_{0q},\quad (1 - t_e) u_j \le w_e.$$

Observe that $R \ge 2$ (from item 1) and $R = O(n + m)$.

**Lemma 1 (Algebraic Equivalence).** There exist real numbers $(u_x)_{x \in X}$ with $u_x \ge 0$ for all $x \in X$ and $u_0 > 0$ satisfying all $R$ constraints (1)–(6) if and only if $(\{v_1, \dots, v_n\}, \mathcal{C})$ is a YES-instance of `ETR-INV`.

*Proof.* ($\Rightarrow$) Suppose such $(u_x)$ exist with $u_0 > 0$. By (1), $u_{0q} = \frac{1}{4} u_0$. For each $i \in [n]$, set $v_i := 2 u_i / u_0$; by (2), $v_i \in [\frac{1}{2}, 2]$. Constraints (3)–(5) divide directly by $u_0$ to yield $u_{\tilde{j}_e} = u_i$, $v_i = 1$, and $v_i + v_j = v_k$. For each inversion $e$ in (6), add the first two inequalities to obtain $u_0 = t_e u_0 + (1 - t_e) u_0 \le u_i + u_e' = u_0$, so equality holds in both and $t_e = u_i / u_0$ (as $u_0 > 0$). Add the last two inequalities to obtain $u_j = t_e u_j + (1 - t_e) u_j \le u_{0q} + w_e = u_j$, so equality holds in both and $t_e u_j = u_{0q} = \frac{1}{4} u_0$. Substituting $t_e = u_i / u_0$ yields $u_i u_j = \frac{1}{4} u_0^2$, i.e., $v_i v_j = 1$.

($\Leftarrow$) Conversely, given $v_1, \dots, v_n \in [\frac{1}{2}, 2]$ satisfying $\mathcal{C}$ and any fixed $u_0 > 0$, set $u_{0q} := \frac{1}{4} u_0$, $u_i := \frac{u_0}{2} v_i \in [\frac{1}{4} u_0, u_0]$, $u_{\tilde{j}_e} := u_i$, $u_e' := u_0 - u_i \ge 0$, $w_e := u_j - \frac{1}{4} u_0 \ge 0$, and $t_e := u_i / u_0 \in [\frac{1}{4}, 1] \subseteq [0, 1]$. Then $t_e u_0 = u_i$, $(1-t_e) u_0 = u_e'$, $t_e u_j = \frac{u_i u_j}{u_0} = \frac{u_0}{4} = u_{0q}$, and $(1-t_e) u_j = u_j - u_{0q} = w_e$, so all constraints (1)–(6) hold with equality. $\square$

### Step 2: Construction of the Structured `APP` $P$ and Invariant $I$

The program variables are $\mathcal{X} := X \cup \{z_1, \dots, z_R\}$ (no random variables), all initialized to $0$.

Each gadget $r \in [R]$ has a polyhedral assertion $H_r$ defined by setting $z_r = 1$, all $z_{r'} = 0$ ($r' \neq r$), and restricting $\mathbf{x} = (x)_{x \in X}$ to the cone $C_r$ (setting all non-active variables of $X$ to $0$), plus a straight-line (or single-`if angel`) body $\langle \mathrm{body}_r \rangle$ ending with `z_r := 0`:

| Constraint form | Active cone $C_r$ (other $x = 0$) | $\langle \mathrm{body}_r \rangle$ | Steps $L_r$ |
|---|---|---|---|
| $u_a \le u_b$ ($a \neq b$) | $x_b \ge 0$ | `x_a := x_b; x_b := 0; z_r := 0` | $3$ |
| $c \cdot u_a \le u_b$ ($c \in \{2,4\},\, a \neq b$) | $x_b \ge 0$ | `x_a := c * x_b; x_b := 0; z_r := 0` | $3$ |
| $u_b \le c \cdot u_a$ ($c \in \{2,4\},\, a \neq b$) | $x_a \ge 0$ | `x_b := (1/c) * x_a; x_a := 0; z_r := 0` | $3$ |
| $u_a + u_b \le u_c$ ($a,b,c$ distinct) | $x_c \ge 0$ | `x_a := x_c; x_b := x_c; x_c := 0; z_r := 0` | $4$ |
| $u_c \le u_a + u_b$ ($a,b,c$ distinct) | $x_a \ge 0 \land x_b = x_a$ | `x_c := x_a; x_a := 0; x_b := 0; z_r := 0` | $4$ |
| Angelic inversion $e$ ($x_0,x_j,x_i,x_e',x_{0q},x_{w_e}$ distinct) | $x_i, x_e', x_{0q}, x_{w_e} \ge 0$ | `if angel then (x_0 := x_i; x_j := x_{0q}; x_i := 0; x_e' := 0; x_{0q} := 0; x_{w_e} := 0; z_r := 0) else (x_0 := x_e'; x_j := x_{w_e}; x_i := 0; x_e' := 0; x_{0q} := 0; x_{w_e} := 0; z_r := 0) fi` | $8$ |

*(Note: $L_r$ is the total number of transitions from entry of $\langle \mathrm{body}_r \rangle$ back to the loop header $\ell_{\mathrm{head}}$, including the `if angel` edge itself in the angelic case, where each branch has $7$ sequential assignments so $L_r = 1 + 7 = 8$.)*

Define the structured `APP` $P$ (generated strictly by Figure 1 of `arXiv:1510.08517`):
```
skip;
while (x_0 >= 1 or z_1 >= 0.5 or ... or z_R >= 0.5) do
    if (z_1 >= 0.5) then <body_1>
    else if (z_2 >= 0.5) then <body_2>
    ...
    else if (z_R >= 0.5) then <body_R>
    else x_0 := x_0 - 1
    fi ... fi
od
```
*(In the grammar of Figure 1, each strict negation in a guard is $\neg(z_r \ge 0.5)$ or $\neg(x_0 \ge 1)$.)*

Let $\ell_0$ be the initial location (before `skip`), $\ell_{\mathrm{head}}$ the `while` header, $\ell^{\mathrm{out}}$ the terminal location, $\ell_{\mathrm{chk}, k}$ ($1 \le k \le R$) the `if (z_k >= 0.5)` location, and $\ell_{\mathrm{dec}}$ the `x_0 := x_0 - 1` location. Define:
$$H_{\mathrm{pos}} := \{ \mathbf{x} \ge \mathbf{0},\; x_0 \ge 1,\; \mathbf{z} = \mathbf{0} \}, \qquad H_{\mathrm{exit}} := \{ \mathbf{x} \ge \mathbf{0},\; x_0 < 1,\; \mathbf{z} = \mathbf{0} \}.$$
Assign the linear invariant $I$ by:
- $I(\ell_0) = \{ \{\mathbf{x} = \mathbf{0},\; \mathbf{z} = \mathbf{0}\} \}$ and $I(\ell^{\mathrm{out}}) = \{ H_{\mathrm{exit}} \}$;
- $I(\ell_{\mathrm{head}}) = \{ H_{\mathrm{pos}}, H_{\mathrm{exit}}, H_1, \dots, H_R \}$;
- $I(\ell_{\mathrm{chk}, k}) = \{ H_{\mathrm{pos}}, H_k, \dots, H_R \}$ for $k = 1, \dots, R$;
- $I(\ell_{\mathrm{dec}}) = \{ H_{\mathrm{pos}} \}$;
- for each location $\ell$ inside $\langle \mathrm{body}_r \rangle$ reached after assignment prefix $f_1, \dots, f_t$ (with $t = 0$ at entry), $I(\ell) = \{ (f_t \circ \cdots \circ f_1)(H_r) \}$ (a single non-empty linear assertion defined by linear equalities and non-negativity).

*(Well-formedness & invariance.)* Every $H_{k, \ell}$ is non-empty (e.g., $\mathbf{0} \in \{\mathbf{x}=\mathbf{0},\mathbf{z}=\mathbf{0}\} \subseteq H_{\mathrm{exit}}$, $\mathbf{e}_{x_0} \in H_{\mathrm{pos}}$, $\mathbf{e}_{z_r} \in H_r$). At $\ell_0$, the initial valuation $\mathbf{0}$ lies in $I(\ell_0)$, steps to $(\ell_{\mathrm{head}}, \mathbf{0}) \in H_{\mathrm{exit}}$, and exits the loop immediately to $\ell^{\mathrm{out}}$. Moreover, $I$ is fully **inductive**: for every transition $\tau = (\ell, f, \ell')$ and every $H \in I(\ell)$, $f(H \cap G(\tau)) \subseteq \bigcup I(\ell')$:
- at $\ell_{\mathrm{head}}$, the `while` guard matches $H_{\mathrm{pos}}, H_1, \dots, H_R$ and its negation matches $H_{\mathrm{exit}}$;
- at $\ell_{\mathrm{chk}, k}$, `z_k >= 0.5` matches exactly $H_k$ (entering $\langle \mathrm{body}_k \rangle$) and `¬(z_k >= 0.5)` matches $H_{\mathrm{pos}}, H_{k+1}, \dots, H_R$ (moving to $\ell_{\mathrm{chk}, k+1}$ or $\ell_{\mathrm{dec}}$);
- $\ell_{\mathrm{dec}}$ decrements $x_0 \ge 1$ to $x_0 \ge 0$ with all $x \ge 0, \mathbf{z} = \mathbf{0}$, landing in $H_{\mathrm{pos}} \cup H_{\mathrm{exit}}$;
- the final assignment `z_r := 0` of every $\langle \mathrm{body}_r \rangle$ produces $\mathbf{x} \ge \mathbf{0}, \mathbf{z} = \mathbf{0}$, landing in $H_{\mathrm{pos}} \cup H_{\mathrm{exit}}$.

Clearly $(P, \mathcal{G}_P, I)$ is constructed in polynomial time.

---

### Step 3: Correctness

**Claim.** $(P, \mathcal{G}_P, I)$ admits an LRSM $\eta$ wrt $I$ if and only if $(\{v_1, \dots, v_n\}, \mathcal{C})$ is a YES-instance of `ETR-INV`.

#### ($\Rightarrow$) Soundness of the Reduction

Suppose $\eta$ is an LRSM wrt $I$ for $\mathcal{G}_P$ with constants $\varepsilon \ge 1$ and $K' \le K \le -1$. Write
$$\eta(\ell_{\mathrm{head}}, \mathbf{x}, \mathbf{z}) = \sum_{x \in X} u_x x + \sum_{r=1}^R c_r z_r + d_{\mathrm{head}}.$$

1. **Non-negativity ($u_x \ge 0$):** Fix any $x \in X$. For every $\tau > 0$, the point $\tau \mathbf{e}_x$ (with $z = 0$ and, if $x = x_0$, using $\tau \ge 1$ in $H_{\mathrm{pos}}$) belongs to $I(\ell_{\mathrm{head}})$. By C2, $\eta(\ell_{\mathrm{head}}, \tau \mathbf{e}_x, \mathbf{0}) = \tau u_x + d_{\mathrm{head}} \ge 0$ for all $\tau \ge 1$. Dividing by $\tau$ and letting $\tau \to +\infty$ yields $u_x \ge 0$.

2. **Positivity ($u_0 > 0$):** Consider the path $\ell_{\mathrm{head}} \to \ell_{\mathrm{chk}, 1} \to \dots \to \ell_{\mathrm{chk}, R} \to \ell_{\mathrm{dec}} \xrightarrow{x_0 := x_0 - 1} \ell_{\mathrm{head}}$ of length $R + 2$. Every point of $H_{\mathrm{pos}}$ follows this exact path. Summing C4 along these $R + 2$ steps at the point $\tau \mathbf{e}_{x_0} \in H_{\mathrm{pos}}$ (for any $\tau \ge 1$) telescopes all intermediate $\eta$-values and yields
   $$\eta(\ell_{\mathrm{head}}, (\tau - 1)\mathbf{e}_{x_0}, \mathbf{0}) \le \eta(\ell_{\mathrm{head}}, \tau \mathbf{e}_{x_0}, \mathbf{0}) - (R + 2)\varepsilon,$$
   i.e., $(\tau - 1) u_0 + d_{\mathrm{head}} \le \tau u_0 + d_{\mathrm{head}} - (R + 2)\varepsilon$, hence $u_0 \ge (R + 2)\varepsilon \ge R + 2 > 0$.

3. **Deterministic gadgets (1)–(5) and the addition parts of (6):** For any deterministic gadget $r \in [R]$ with cone $C_r$ and composed update map $F_r : \mathbb{R}^X \to \mathbb{R}^X$ (which sets $z_r := 0$), every point $(\mathbf{x}, \mathbf{e}_{z_r})$ with $\mathbf{x} \in C_r$ follows the unique deterministic path $\ell_{\mathrm{head}} \to \ell_{\mathrm{chk}, 1} \to \dots \to \ell_{\mathrm{chk}, r} \to \langle \mathrm{body}_r \rangle \to \ell_{\mathrm{head}}$ of length $r + 1 + L_r$. Summing C4 along this path at $(\tau \mathbf{x}, \mathbf{e}_{z_r})$ (since $C_r$ is a cone, $\tau \mathbf{x} \in C_r$ for all $\tau \ge 0$) telescopes all intermediate $\eta$-values and yields
   $$\sum_{y \in X} u_y (F_r(\tau \mathbf{x}))_y + d_{\mathrm{head}} \le \sum_{y \in X} u_y (\tau x_y) + c_r + d_{\mathrm{head}} - (r + 1 + L_r)\varepsilon.$$
   Dividing by $\tau > 0$ and letting $\tau \to +\infty$ yields $\mathbf{u}^{\mathrm{T}} F_r(\mathbf{x}) \le \mathbf{u}^{\mathrm{T}} \mathbf{x}$ for all $\mathbf{x} \in C_r$. Substituting the generator $\mathbf{x}$ of each ray in the table above (writing $1/c \in \{0.5, 0.25\}$ as a decimal constant per Figure 1 of `arXiv:1510.08517`) yields precisely:
   - $u_a \le u_b$ (for $x_b = 1$);
   - $c u_a \le u_b$ (for $x_b = 1$) and $\frac{1}{c} u_b \le u_a$, i.e., $u_b \le c u_a$ (for $x_a = 1$);
   - $u_a + u_b \le u_c$ (for $x_c = 1$) and $u_c \le u_a + u_b$ (for $x_a = x_b = 1$).

4. **Angelic inversion gadgets (6):** Fix an inversion gadget $r \in [R]$ for $e: v_i v_j = 1$, with active variables $S_e = (x_i, x_e', x_{0q}, x_{w_e})$ and $C_r = \{ \mathbf{x} \in \mathbb{R}_{\ge 0}^X : x = 0 \text{ for } x \notin S_e \}$. Let $\ell_{\mathrm{ang}}$ be its `if angel` location, and $\ell_{A, 0}, \ell_{B, 0}$ the entry locations of its `then` and `else` branches, with composed branch maps $F_A(\mathbf{x}) = x_i \mathbf{e}_{x_0} + x_{0q} \mathbf{e}_{x_j}$ and $F_B(\mathbf{x}) = x_e' \mathbf{e}_{x_0} + x_{w_e} \mathbf{e}_{x_j}$ (setting $\mathbf{z} = \mathbf{0}$).
   - Summing C4 along the deterministic prefix $\ell_{\mathrm{head}} \to \ell_{\mathrm{chk}, 1} \to \dots \to \ell_{\mathrm{chk}, r} \to \ell_{\mathrm{ang}}$ (length $r + 1$) gives, for all $\mathbf{x} \in C_r$:
     $$\eta(\ell_{\mathrm{ang}}, \mathbf{x}, \mathbf{e}_{z_r}) \le \eta(\ell_{\mathrm{head}}, \mathbf{x}, \mathbf{e}_{z_r}) - (r + 1)\varepsilon.$$
   - Summing C4 along the $7$ deterministic steps of Branch $A$ (resp. Branch $B$) back to $\ell_{\mathrm{head}}$ gives, for all $\mathbf{x} \in C_r$:
     $$\eta(\ell_{A, 0}, \mathbf{x}, \mathbf{e}_{z_r}) \ge \mathbf{u}^{\mathrm{T}} F_A(\mathbf{x}) + d_{\mathrm{head}} + 7\varepsilon, \qquad \eta(\ell_{B, 0}, \mathbf{x}, \mathbf{e}_{z_r}) \ge \mathbf{u}^{\mathrm{T}} F_B(\mathbf{x}) + d_{\mathrm{head}} + 7\varepsilon.$$
   - At the angelic location $\ell_{\mathrm{ang}}$, C4 states that for all $(\mathbf{x}, \mathbf{z}) \in H_r$,
     $$\min\bigl(\eta(\ell_{A, 0}, \mathbf{x}, \mathbf{z}),\, \eta(\ell_{B, 0}, \mathbf{x}, \mathbf{z})\bigr) \le \eta(\ell_{\mathrm{ang}}, \mathbf{x}, \mathbf{z}) - \varepsilon,$$
     i.e., $H_r \cap \{ (\mathbf{x}, \mathbf{z}) : \eta(\ell_{A, 0}, \mathbf{x}, \mathbf{z}) - \eta(\ell_{\mathrm{ang}}, \mathbf{x}, \mathbf{z}) + \varepsilon > 0 \;\land\; \eta(\ell_{B, 0}, \mathbf{x}, \mathbf{z}) - \eta(\ell_{\mathrm{ang}}, \mathbf{x}, \mathbf{z}) + \varepsilon > 0 \} = \emptyset$. Write $H_r = \{ \mathbf{p} : \mathbf{A}\mathbf{p} \le \mathbf{b} \}$ (which is non-empty) and denote the two affine differences by $\mathbf{g}_A^{\mathrm{T}}\mathbf{p} + h_A$ and $\mathbf{g}_B^{\mathrm{T}}\mathbf{p} + h_B$ (so the excluded strict inequalities read $(-\mathbf{g}_A)^{\mathrm{T}}\mathbf{p} < h_A$ and $(-\mathbf{g}_B)^{\mathrm{T}}\mathbf{p} < h_B$). By Motzkin's Transposition Theorem, there exist $\xi \ge \mathbf{0}$ and $\zeta_A, \zeta_B \ge 0$ with $\zeta_A + \zeta_B > 0$ such that
     $$\mathbf{A}^{\mathrm{T}}\xi - \zeta_A \mathbf{g}_A - \zeta_B \mathbf{g}_B = \mathbf{0}, \qquad \mathbf{b}^{\mathrm{T}}\xi + \zeta_A h_A + \zeta_B h_B \le 0.$$
     Dividing by $\zeta_A + \zeta_B > 0$, setting $t_e := \zeta_A / (\zeta_A + \zeta_B) \in [0, 1]$ (so $1 - t_e = \zeta_B / (\zeta_A + \zeta_B)$), and keeping $\tilde{\xi} := \xi / (\zeta_A + \zeta_B) \ge \mathbf{0}$, for every $\mathbf{p} \in H_r$ (where $\mathbf{p}^{\mathrm{T}}\mathbf{A}^{\mathrm{T}}\tilde{\xi} \le \mathbf{b}^{\mathrm{T}}\tilde{\xi}$) we obtain:
     $$t_e(\mathbf{g}_A^{\mathrm{T}}\mathbf{p} + h_A) + (1 - t_e)(\mathbf{g}_B^{\mathrm{T}}\mathbf{p} + h_B) = \mathbf{p}^{\mathrm{T}}\mathbf{A}^{\mathrm{T}}\tilde{\xi} + t_e h_A + (1 - t_e) h_B \le \mathbf{b}^{\mathrm{T}}\tilde{\xi} + t_e h_A + (1 - t_e) h_B \le 0,$$
     i.e., $t_e \eta(\ell_{A, 0}, \mathbf{x}, \mathbf{e}_{z_r}) + (1 - t_e) \eta(\ell_{B, 0}, \mathbf{x}, \mathbf{e}_{z_r}) \le \eta(\ell_{\mathrm{ang}}, \mathbf{x}, \mathbf{e}_{z_r}) - \varepsilon$ for all $\mathbf{x} \in C_r$.
   - Combining with the prefix and suffix inequalities yields, for all $\mathbf{x} \in C_r$:
     $$t_e \mathbf{u}^{\mathrm{T}} F_A(\mathbf{x}) + (1 - t_e) \mathbf{u}^{\mathrm{T}} F_B(\mathbf{x}) \le \mathbf{u}^{\mathrm{T}} \mathbf{x} + c_r - (r + 9)\varepsilon.$$
   - Evaluating at $\mathbf{x} = \tau \mathbf{e}_s$ for each $s \in \{x_i, x_e', x_{0q}, x_{w_e}\}$, dividing by $\tau > 0$, and letting $\tau \to +\infty$ yields
     $$t_e u_0 \le u_i,\qquad (1 - t_e) u_0 \le u_e',\qquad t_e u_j \le u_{0q},\qquad (1 - t_e) u_j \le w_e.$$

By Lemma 1, $(\{v_1, \dots, v_n\}, \mathcal{C})$ is a YES-instance of `ETR-INV`.

#### ($\Leftarrow$) Completeness of the Reduction

Suppose $v_1, \dots, v_n \in [\frac{1}{2}, 2]$ satisfy $\mathcal{C}$. Set $\varepsilon := 1$, $K = K' := -1$, $u_0 := R + 2$, and define $(u_x)_{x \in X}$ and $(t_e)_{e \in [m]}$ as in the ($\Leftarrow$) direction of Lemma 1 (so $u_x \ge 0$ for all $x \in X$, $u_0 = R + 2$, and all constraints (1)–(6) hold with equality).

Define the linear expression map $\eta$:
- $\eta(\ell^{\mathrm{out}}, \mathbf{x}, \mathbf{z}) := -1$, $\quad \eta(\ell_0, \mathbf{x}, \mathbf{z}) := 1$;
- $\eta(\ell_{\mathrm{head}}, \mathbf{x}, \mathbf{z}) := \sum_{x \in X} u_x x + \sum_{r=1}^R (R + 20) z_r$;
- $\eta(\ell_{\mathrm{chk}, k}, \mathbf{x}, \mathbf{z}) := \sum_{x \in X} u_x x + \sum_{r=k}^R (R + 20) z_r - k \quad$ for $k = 1, \dots, R$;
- $\eta(\ell_{\mathrm{dec}}, \mathbf{x}, \mathbf{z}) := \sum_{x \in X} u_x x - (R + 1)$;
- For each deterministic gadget $r$ (with assignment sequence $f_1, \dots, f_{L_r}$, where $f_{L_r}$ is `z_r := 0` and $L_r \in \{3, 4\}$), at location $\ell_{r, t}$ ($0 \le t \le L_r - 1$), define $\eta(\ell_{r, t}, \mathbf{x}, \mathbf{z}) := \mathbf{u}^{\mathrm{T}}(\pi_X((f_{L_r} \circ \cdots \circ f_{t+1})(\mathbf{x}, \mathbf{z}))) + (L_r - t) z_r$, where $\pi_X$ denotes the $\mathbf{x}$-coordinate projection of the suffix update (since the last assignment is `z_r := 0`).
- For each angelic inversion gadget $r$ (for $e: v_i v_j = 1$, $L_r = 8$), define:
  - $\eta(\ell_{r, \mathrm{ang}}, \mathbf{x}, \mathbf{z}) := u_i x_i + u_e' x_e' + u_{0q} x_{0q} + w_e x_{w_e} + 8 z_r$;
  - at step $t \in \{0, \dots, 6\}$ of Branch $A$ (resp. Branch $B$) with suffix $f_{A, t+1}, \dots, f_{A, 7}$ (resp. $f_{B, t+1}, \dots, f_{B, 7}$), define $\eta(\ell_{r, A, t}, \mathbf{x}, \mathbf{z}) := \mathbf{u}^{\mathrm{T}}(\pi_X((f_{A, 7} \circ \cdots \circ f_{A, t+1})(\mathbf{x}, \mathbf{z}))) + (7 - t) z_r$ (and analogously for Branch $B$).

Verify C1–C4 directly:
- **C1 (linearity):** Every $\eta(\ell, \cdot)$ is affine over $\mathcal{X}$.
- **C2 (non-negativity for $\ell \neq \ell^{\mathrm{out}}$):**
  - $\ell_0$: $1 \ge 0$.
  - $\ell_{\mathrm{head}}$: $u_x, x, z_r \ge 0 \implies \eta \ge 0$ on every assertion of $I(\ell_{\mathrm{head}})$.
  - $\ell_{\mathrm{chk}, k}$: on $H_{\mathrm{pos}}$ ($x_0 \ge 1, z = 0$), $\eta \ge u_0 x_0 - k \ge (R + 2) - R = 2 \ge 0$; on $H_r$ ($r \ge k$, $z_r = 1$), $\eta \ge (R + 20) - k \ge 20 \ge 0$.
  - $\ell_{\mathrm{dec}}$: on $H_{\mathrm{pos}}$, $\eta \ge u_0 x_0 - (R + 1) \ge (R + 2) - (R + 1) = 1 \ge 0$.
  - Body locations $\ell_{r, t}, \ell_{r, \mathrm{ang}}, \ell_{r, A, t}, \ell_{r, B, t}$: all coefficients of active variables are non-negative, every active variable is non-negative on the corresponding invariant assertion (since all assignments preserve non-negativity on $C_r$), and the $z_r$-term is $\ge 1 > 0$.
- **C3 (terminating negativity):** $\eta(\ell^{\mathrm{out}}, \cdot) = -1 \in [K', K] = [-1, -1]$.
- **C4 (supermartingale decrease by $\ge \varepsilon = 1$):**
  - $\ell_0 \to \ell_{\mathrm{head}}$ on $\{\mathbf{x} = \mathbf{0}, \mathbf{z} = \mathbf{0}\}$: $\eta(\ell_{\mathrm{head}}, \mathbf{0}, \mathbf{0}) - \eta(\ell_0, \mathbf{0}, \mathbf{0}) = 0 - 1 = -1$.
  - $\ell_{\mathrm{head}} \to \ell^{\mathrm{out}}$ on $H_{\mathrm{exit}}$: $-1 - \sum u_x x \le -1$.
  - $\ell_{\mathrm{head}} \to \ell_{\mathrm{chk}, 1}$: on $H_{\mathrm{pos}}$ and on $H_r$, difference is $-1$.
  - $\ell_{\mathrm{chk}, k} \to \ell_{\mathrm{chk}, k+1}$ ($k < R$) and $\ell_{\mathrm{chk}, R} \to \ell_{\mathrm{dec}}$: on $H_{\mathrm{pos}}$ and on $H_r$ ($r \ge k + 1$), difference is $-(k + 1) - (-k) = -1$.
  - $\ell_{\mathrm{dec}} \to \ell_{\mathrm{head}}$ (`x_0 := x_0 - 1`): $\sum u_x x - u_0 - (\sum u_x x - (R + 1)) = -(R + 2) + (R + 1) = -1$.
  - $\ell_{\mathrm{chk}, r} \to \text{entry of }\langle \mathrm{body}_r \rangle$ on $H_r$: the $\mathbf{x}$-part satisfies $\mathbf{u}^{\mathrm{T}} F_r(\mathbf{x}) \le \mathbf{u}^{\mathrm{T}}\mathbf{x}$ (for deterministic $r$) or equality $u_i x_i + u_e' x_e' + u_{0q} x_{0q} + w_e x_{w_e} = \mathbf{u}^{\mathrm{T}}\mathbf{x}$ (for angelic $r$); the constant part drops from $R + 20 - r \ge 20$ to $L_r \le 8$, so the difference is at most $8 - 20 = -12 \le -1$.
  - Each deterministic assignment step inside $\langle \mathrm{body}_r \rangle$ (and inside Branches $A, B$): the pulled-back $\mathbf{x}$-part cancels identically and the $z_r$-coefficient decreases by $1$, giving difference $-1$.
  - Each angelic location $\ell_{r, \mathrm{ang}}$ on $H_r$: using $t_e = u_i / u_0 \in [0, 1]$, we have $t_e u_0 = u_i$, $(1 - t_e) u_0 = u_e'$, $t_e u_j = u_{0q}$, and $(1 - t_e) u_j = w_e$, so for every $(\mathbf{x}, \mathbf{e}_{z_r}) \in H_r$:
    $$\min\bigl(\eta(\ell_{r, A, 0}, \mathbf{x}, \mathbf{e}_{z_r}),\, \eta(\ell_{r, B, 0}, \mathbf{x}, \mathbf{e}_{z_r})\bigr) \le t_e \eta(\ell_{r, A, 0}, \mathbf{x}, \mathbf{e}_{z_r}) + (1 - t_e) \eta(\ell_{r, B, 0}, \mathbf{x}, \mathbf{e}_{z_r})$$
    $$= u_i x_i + u_e' x_e' + u_{0q} x_{0q} + w_e x_{w_e} + 7 = \eta(\ell_{r, \mathrm{ang}}, \mathbf{x}, \mathbf{e}_{z_r}) - 1.$$

Thus $\eta$ is a valid LRSM wrt $I$ for $\mathcal{G}_P$. Together with $\exists\mathbb{R}$ membership, this proves $\mathrm{LRAPP}$ realizability is $\exists\mathbb{R}$-complete. $\square$

---

## Verification

See [verify.py](verify.py) (zero-float exact stdlib arithmetic using `fractions.Fraction` and exact quadratic field $\mathbb{Q}(\sqrt{2})$, AST-audited with `AST_BAD: []`):
- **Suite 1 (Rational YES-instance with 3-distinct-variable `add`):** Builds the full structured `APP` SGS + DNF guards + inductive invariant $I$ + exact `Fraction` LRSM $\eta$ for the `ETR-INV` instance $v_1 = 1,\; v_2 + v_2 = v_1,\; v_2 + v_1 = v_3,\; v_2 \cdot v_4 = 1,\; v_3 \cdot v_5 = 1$ (with $v_2 = \frac{1}{2}, v_3 = \frac{3}{2}, v_4 = 2, v_5 = \frac{2}{3}$, exercising **3 pairwise distinct indices** in `('add', 2, 1, 3)`!), explicitly checking DNF guard exhaustiveness, pairwise disjointness, and guard-matching at $\ell_{\mathrm{head}}$ and every $\ell_{\mathrm{chk}, k}$, non-emptiness of every $H_{k,\ell}$ (via explicit witness points), full-transition inductivity of $I$, and **C1–C4** at every vertex and extreme ray of every $H_{k,\ell}$ (including exact `min` check via convex combination $t_e$ and pointwise sampling).
- **Suite 2 (Irrational YES-instance — $\mathbb{Q}(\sqrt{2})$):** Builds the full `APP` for $v_1 = 1,\; v_2 + v_2 = v_3,\; v_2 \cdot v_3 = 1$ (whose unique solution in $[\frac{1}{2}, 2]^3$ is $v_2 = 1/\sqrt{2},\; v_3 = \sqrt{2}$, forcing $2 t^2 = 1$ with **no** rational solution!), verifies guards, non-emptiness, inductivity, and **C1–C4** exactly in $\mathbb{Q}(\sqrt{2})$ with zero floating-point arithmetic, and checks no rational $p/q$ with $q \le 200$ solves $2 p^2 = q^2$.
- **Suite 3 (Copy-variable inversion, negative/mutation rejection, & UNSAT soundness):** Tests $i = j$ copy handling on $v_1 \cdot v_1 = 1$ (YES); verifies `build_lrapp_and_lrsm` **rejects** invalid witnesses (wrong inversion, out-of-range $v = 3$ and $v = 1/3$, broken 3-distinct-var `add`, and rational approximation $17/12 \approx \sqrt{2}$); verifies `v_i + v_j = v_i` preprocessing rejection; and derives the algebraic contradiction directly from the **extracted gadget cone/Motzkin inequalities** of the UNSAT instance $v_1 \cdot v_1 = 1 \land v_1 + v_1 = v_2 \land v_1 \cdot v_2 = 1$.
- **Suite 4:** Exact zero-float/complex AST audit (`AST_BAD: []`).

## References

1. K. Chatterjee, H. Fu, P. Novotný, and R. Hasheminezhad, *Algorithmic Analysis of Qualitative and Quantitative Termination Problems for Affine Probabilistic Programs*, in *Proc. POPL 2016*, *ACM SIGPLAN Notices* **51**(1), pp. 327–342, 2016 (`doi:10.1145/2914770.2837639`, proceedings DOI `10.1145/2837614.2837639`, `arXiv:1510.08517`).
2. K. Chatterjee, H. Fu, P. Novotný, and R. Hasheminezhad, *Algorithmic Analysis of Qualitative and Quantitative Termination Problems for Affine Probabilistic Programs*, *ACM Trans. Program. Lang. Syst.* **40**(2), Art. 7, pp. 7:1–7:45, 2018 (`doi:10.1145/3174800`).
3. M. Abrahamsen, A. Adamaszek, and T. Miltzow, *The Art Gallery Problem is $\exists\mathbb{R}$-complete*, *J. ACM* **69**(1), Art. 4, pp. 4:1–4:70, 2022 (online Dec 2021; `doi:10.1145/3486220`, `arXiv:1704.06969v4`).
