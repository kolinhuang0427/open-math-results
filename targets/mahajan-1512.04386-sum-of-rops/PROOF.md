# Complete Resolution of Remark 2 and Question 3 (and Sharpening of Question 1) of Mahajan–Tawari (2015/2018)

## 1. Exact Primary-Source Statements and Definitions

### Primary Source & Version Lineage
- **Preprint (`arXiv:1512.04386v1`, `fullversion.tex`, Dec. 2015):** Meena Mahajan and Anuj Tawari, *"Read-once polynomials: How many summands suffice?"*
- **Conference & Revised Preprint (`arXiv:1603.02605v1` / CSR 2016, LNCS 9691, pp. 266–279 / ECCC TR15-204 Rev. 1–2):** *"Sums of read-once formulas: How many summands suffice?"*
- **Published Journal Version (*Theoretical Computer Science* 708 (2018), pp. 34–45, DOI `10.1016/j.tcs.2017.10.019`):** Meena Mahajan and Anuj Tawari, *"Sums of read-once formulas: How many summands are necessary?"*

### Verbatim Definitions and Open Problems
From `arXiv:1512.04386v1` (`fullversion.tex`), unchanged in substance in TCS 2018 (verified via ECCC TR15-204 Rev. 2):

> **Definition 1 (`def:ROF`, `fullversion.tex` L277–293; TCS 2018 Def. 3):**
> *"A read-once arithmetic formula (ROF) over a field $\mathbb{F}$ in the variables $\{x_1, x_2, \ldots, x_n\}$ is a binary tree as follows. The leaves are labeled by variables and internal nodes by $\{+, \times\}$. In addition, every node is labeled by a pair of field elements $(\alpha, \beta) \in \mathbb{F}^2$. Each input variable labels at most one leaf. The computation is performed in the following way. A leaf labeled by $x_i$ and $(\alpha, \beta)$ computes $\alpha x_i + \beta$. If a node $v$ is labeled by $\star \in \{+, \times\}$ and $(\alpha, \beta)$ and its children compute the polynomials $f_1$ and $f_2$, then $v$ computes $\alpha(f_1 \star f_2) + \beta$. We say that $f$ is a read-once polynomial (ROP) if it can be computed by a ROF, and is in $\Sigma^k \cdot \mathrm{ROP}$ if it can be expressed as the sum of at most $k$ ROPs."*

> **Proposition 1 (`prop:easy-upper-bound`, `fullversion.tex` L295–299):**
> *"For every $n$, every $n$-variate multilinear polynomial can be written as the sum of at most $\lceil 3 \times 2^{n-4} \rceil$ ROPs."* (In particular, for $n = 4$, every $4$-variate multilinear polynomial lies in $\Sigma^3 \cdot \mathrm{ROP}(\mathbb{F})$ over every field $\mathbb{F}$.)

> **Remark 2 (§4, `fullversion.tex` L755–760; TCS 2018 §4 Remark 2(2)):**
> *"If $\mathbb{F}$ is an algebraically closed field, then for every $\alpha, \beta, \gamma$, condition C3 fails, and so every $f^{\alpha,\beta,\gamma}$ can be written as a sum of 2 ROPs. However we do not know if there are other examples, or whether all multilinear 4-variate polynomials are expressible as the sum of two ROPs."*

> **Question 3 (§6 Conclusions item 3, `fullversion.tex` L1119–1121; TCS 2018 §5 item 3):**
> *"In particular, can 4-variate multilinear polynomials separate sums of 3 ROPs from sums of 2 ROPs over every field? If not, what is an explicit example?"*

> **Question 1 (§6 Conclusions item 1, `fullversion.tex` L1107–1113; updated in `arXiv:1603.02605v1` / TCS 2018 Prop. 7 & Remark 1):**
> In `1512.04386v1`, Mahajan–Tawari ask for the tight bound between $\lceil n/2 \rceil$ and $3 \cdot 2^{n-4}$; in `1603.02605v1` and TCS 2018 (Proposition 7 and Remark 1), they already added non-explicit counting lower bounds of $\Omega(2^n / n^2)$ over every field and $\Omega(2^n / (n \log n))$ over finite fields, leaving open the exact tight bound and explicit exponential lower bounds.

---

## 2. Main Results

Denote $S_4^3 := x_1 x_2 x_3 + x_1 x_2 x_4 + x_1 x_3 x_4 + x_2 x_3 x_4$.

### Theorem 1 (Negative Resolution of Remark 2 — Unconditional Dimension Bound)
Let $\mathbb{F}$ be **any** algebraically closed field (of arbitrary characteristic $0$ or $p \ge 2$). Identifying the space of $4$-variate multilinear polynomials over $\mathbb{F}$ with $\mathbb{A}^{16}_{\mathbb{F}}$ (and the space of non-constant coefficients with $\mathbb{A}^{15}_{\mathbb{F}}$), the set $\Sigma^2 \cdot \mathrm{ROP}(\mathbb{F})$ is contained in a finite union of images of polynomial morphisms $\mathbb{A}^{15}_{\mathbb{F}} \to \mathbb{A}^{16}_{\mathbb{F}}$ (and $\mathbb{A}^{14}_{\mathbb{F}} \to \mathbb{A}^{15}_{\mathbb{F}}$ on non-constant coordinates). Consequently, its Zariski closure satisfies
$$\dim \overline{\Sigma^2 \cdot \mathrm{ROP}(\mathbb{F})} \le 15 < 16 \quad (\text{and } \le 14 < 15 \text{ in non-constant coordinates}),$$
so $\Sigma^2 \cdot \mathrm{ROP}(\mathbb{F}) \subsetneq \Sigma^3 \cdot \mathrm{ROP}(\mathbb{F})$ over every algebraically closed field $\mathbb{F}$.

### Theorem 2 (Complete Affirmative Resolution of Question 3 — Explicit Witnesses over Every Field)
Over **every** field $\mathbb{F}$ (finite or infinite, algebraically closed or not, of every characteristic $0$ or $p \ge 2$), $4$-variate multilinear polynomials strictly separate $\Sigma^3 \cdot \mathrm{ROP}(\mathbb{F})$ from $\Sigma^2 \cdot \mathrm{ROP}(\mathbb{F})$. Explicitly, for every field $\mathbb{F}$, the polynomial $f_{\mathbb{F}} \in \mathbb{F}[x_1, x_2, x_3, x_4]$ below satisfies $f_{\mathbb{F}} \in \Sigma^3 \cdot \mathrm{ROP}(\mathbb{F}) \setminus \Sigma^2 \cdot \mathrm{ROP}(\mathbb{F})$ (and in every case except $\mathbb{F} = \mathbb{F}_2$, in fact $f_{\mathbb{F}} \notin \Sigma^2 \cdot \mathrm{ROP}(\overline{\mathbb{F}})$):

1. **$\operatorname{char}(\mathbb{F}) = 0$ or prime $p \notin \{2, 3, 5, 11, 19\}$:**
   $$p_3(x_1, x_2, x_3, x_4) := x_1 + x_2 + x_3 + 4 x_4 + 2 x_1 x_2 + x_1 x_3 + 2 x_2 x_4 + S_4^3.$$
2. **$\operatorname{char}(\mathbb{F}) \in \{11, 19\}$:**
   $$R_2(x_1, x_2, x_3, x_4) := 3(x_1 + x_3 + x_4) + 3 x_1 x_2 + 2 x_2 x_3 + x_2 x_4 + 3 x_3 x_4 + S_4^3.$$
3. **$\operatorname{char}(\mathbb{F}) = 3$:**
   $$p_{(3)}(x_1, x_2, x_3, x_4) := x_1 + 2 x_2 + 2 x_3 + 2 x_4 + x_1 x_2 + 2 x_1 x_3 + x_1 x_4 + 2 x_3 x_4 + S_4^3.$$
4. **$\operatorname{char}(\mathbb{F}) = 5$:**
   $$p_{(5)}(x_1, x_2, x_3, x_4) := 2 x_1 + 2 x_2 + 2 x_3 + 3 x_4 + 4 x_1 x_2 + 2 x_1 x_4 + 4 x_2 x_4 + 4 x_3 x_4 + S_4^3.$$
5. **$\mathbb{F} = \mathbb{F}_2$:**
   $$q_{(2)}(x_1, x_2, x_3, x_4) := x_1 + x_2 + x_3 + x_1 x_3 + S_4^3.$$
6. **$\operatorname{char}(\mathbb{F}) = 2$ and $|\mathbb{F}| \ge 4$ (including every $\mathbb{F}_{2^m}$ for $m \ge 2$, every infinite field of characteristic $2$, and $\overline{\mathbb{F}}_2$):**
   Let $\alpha \in \mathbb{F}$ be **any** element satisfying $\alpha(\alpha + 1)(\alpha^3 + \alpha^2 + 1) \neq 0$ (such an $\alpha$ always exists: either root of $t^2 + t + 1 = 0$ if $\mathbb{F} = \mathbb{F}_4$, any root of $t^3 + t + 1 = 0$ if $\mathbb{F} = \mathbb{F}_8$, and at least $|\mathbb{F}| - 5 \ge 3$ elements whenever $|\mathbb{F}| \ge 8$). Then
   $$R_\alpha(x_1, x_2, x_3, x_4) := (\alpha + 1)(x_1 + x_3 + x_4) + (\alpha + 1) x_1 x_2 + \alpha x_2 x_3 + x_2 x_4 + (\alpha + 1) x_3 x_4 + S_4^3.$$

*(Structural Remark on Characteristic $2$:* Exhaustive symbolic computation (`notes/scan_all62_gf2bar.py`) over all $31$ $S_4$-orbits (modulo constants) of the $768$ polynomials in $\mathbb{F}_2[x_1, x_2, x_3, x_4] \setminus \Sigma^2 \cdot \mathrm{ROP}(\mathbb{F}_2)$ reveals that **every** polynomial in $\mathbb{F}_2[x_1, x_2, x_3, x_4]$ actually lies in $\Sigma^2 \cdot \mathrm{ROP}(\overline{\mathbb{F}}_2)$. Hence **no** single polynomial with integer coefficients in $\mathbb{Z}[x_1, x_2, x_3, x_4]$ can separate $\Sigma^3 \cdot \mathrm{ROP}$ from $\Sigma^2 \cdot \mathrm{ROP}$ over $\overline{\mathbb{F}}_2$; using a coefficient $\alpha \in \mathbb{F} \setminus \mathbb{F}_2$ in characteristic $2$ is therefore mathematically unavoidable.)*

### Theorem 3 (Secondary — Existential Sharpening of TCS 2018 Proposition 7 for Question 1)
For every $n \ge 1$ and every infinite field $\mathbb{F}$, there exist $n$-variate multilinear polynomials over $\mathbb{F}$ requiring at least
$$k \ge \left\lceil \frac{2^n - 1}{2n - 1} \right\rceil = \Omega\!\left(\frac{2^n}{n}\right)$$
ROPs in any $\Sigma^k \cdot \mathrm{ROP}(\mathbb{F})$ representation. This sharpens the $\Omega(2^n / n^2)$ bound of Mahajan–Tawari (`arXiv:1603.02605v1` / TCS 2018 Proposition 7) by a factor of $n$ over infinite fields. Over finite fields $\mathbb{F}_q$, exact unordered tree counting $T(n) = (2n-2)!/(n-1)!$ yields $k \ge \Omega\!\left(\frac{2^n}{n + n \log_q n}\right)$, matching TCS 2018 Remark 1 (and giving $\Omega(2^n/n)$ whenever $q \ge n^{\Omega(1)}$).
*(Scope note: Closing the remaining $O(n)$ factor between $\Omega(2^n/n)$ and $3 \cdot 2^{n-4}$, as well as explicit $n$-variate lower bounds beyond Ramya–Rao / Ghosal–Rao's $2^{\Omega(n)}$ bounds over function fields, remain open in Question 1.)*

---

## 3. Proof of Theorems 1 and 3 (Affine-Patch Parametrization of ROFs)

We give a completely elementary, characteristic-free proof that requires neither smoothness nor Jacobian rank assumptions (hence works unconditionally in characteristic $2$ and every positive characteristic).

### Lemma 1 (Full-Leaf Padding and Tree Count)
Over any field $\mathbb{F}$ and for any $n \ge 1$, every $n$-variate ROP (including constants and polynomials depending on fewer than $n$ variables) is computed by a ROF whose underlying binary tree has **exactly $n$ leaves** labeled by a bijection to $\{x_1, \dots, x_n\}$. Up to commutativity of $+$ and $\times$, there are exactly
$$T(n) = \frac{(2n-2)!}{(n-1)!} = C_{n-1} n!$$
distinct unordered full binary tree topologies with $n$ variable-labeled leaves and $n - 1$ internal nodes labeled by $\{+, \times\}$.

**Proof.** If a ROF $R$ omits variables $x_{i_1}, \dots, x_{i_r}$ (or is a constant $c$, which is computed by a leaf $(0, c)$ on $x_1$ omitting $x_2, \dots, x_n$), attach each omitted variable $x_{i_j}$ via a leaf labeled $(0, 0)$ (computing $0$) joined to the current root by a $+$-node labeled $(1, 0)$. This preserves the computed polynomial and produces a full binary tree with $n$ leaves. Unordered rooted full binary trees with $n$ labeled leaves are counted by the double factorial $(2n-3)!! = \frac{(2n-2)!}{2^{n-1}(n-1)!}$ (induction on $n$: attaching leaf $n$ to any of the $2n-3$ edges of an $(n-1)$-leaf tree). Assigning each of the $n-1$ internal nodes a gate in $\{+, \times\}$ multiplies by $2^{n-1}$, yielding $T(n) = (2n-2)!/(n-1)!$. $\square$

### Lemma 2 (Affine-Patch Parametrization of ROFs)
Let $\mathcal{T}$ be any fixed labeled binary tree on $n \ge 1$ variables. Over **any** field $\mathbb{F}$, the set of all polynomials computed by $\mathcal{T}$ (as node labels $(\alpha_v, \beta_v)$ range over $\mathbb{F}^2$) is contained in a finite union of at most $N(n) \le (2n+1)^{n-1}$ images of polynomial maps
$$\Phi_{\mathcal{T}, j} : \mathbb{F}^{2n-1} \times \mathbb{F} \longrightarrow \mathbb{F}^{2^n}, \qquad (\mathbf{u}, c) \longmapsto \Psi_{\mathcal{T}, j}(\mathbf{u}) + c \cdot 1,$$
where $\Psi_{\mathcal{T}, j}(\mathbf{u})$ has zero constant term and is **linearly scalable**: for each patch $j$, there is a nonempty subset $J_j \subseteq \{1, \dots, 2n-1\}$ of coordinates (or $\Psi_{\mathcal{T}, j} \equiv 0$ identically) such that for every $\lambda \in \mathbb{F}$ and $\mathbf{u} \in \mathbb{F}^{2n-1}$, replacing $u_i \mapsto \lambda u_i$ for all $i \in J_j$ (keeping $u_i$ fixed for $i \notin J_j$) multiplies $\Psi_{\mathcal{T}, j}(\mathbf{u})$ by $\lambda$.

**Proof.** By induction on $n \ge 1$:
- **Base case $n = 1$:** A leaf computes $\alpha x_1 + \beta$. Set $N(1) = 1$, $\Psi(u_1) = u_1 x_1$, $c = \beta$, and $J_1 = \{1\}$. Scaling $u_1 \mapsto \lambda u_1$ scales $\Psi$ by $\lambda$.
- **Inductive step ($n \ge 2$):** Let the root of $\mathcal{T}$ have operation $\star \in \{+, \times\}$, label $(\alpha, \beta) \in \mathbb{F}^2$, and left/right subtrees $\mathcal{T}_1, \mathcal{T}_2$ on $n_1, n_2 \ge 1$ variables ($n_1 + n_2 = n$). By induction, the left and right children lie in finite unions of patches $(\Psi_1(\mathbf{u}) + c_1)$ and $(\Psi_2(\mathbf{v}) + c_2)$ with $\mathbf{u} \in \mathbb{F}^{2n_1 - 1}$, $\mathbf{v} \in \mathbb{F}^{2n_2 - 1}$ and scaling sets $J_1, J_2$. Fix one pair of patches $(j_1, j_2)$:
  1. **Root $\star = +$:** The node computes $\alpha(\Psi_1(\mathbf{u}) + \Psi_2(\mathbf{v})) + (\alpha(c_1 + c_2) + \beta)$. Multiply the coordinates $J_1$ of $\mathbf{u}$ and $J_2$ of $\mathbf{v}$ by $\alpha$ (which works even if $\alpha = 0$ without dividing!). The non-constant part is $\Psi_1(\mathbf{u}') + \Psi_2(\mathbf{v}')$, depending on $(2n_1 - 1) + (2n_2 - 1) = 2n - 2 < 2n - 1$ parameters (pad with one dummy parameter), with combined scaling set $J_1 \cup J_2$, and independent constant term $c = \alpha(c_1 + c_2) + \beta$.
  2. **Root $\star = \times$:** First absorb $\alpha$ linearly into the left factor by scaling $J_1$ in $\mathbf{u}$ and $c_1$ by $\alpha$, yielding $(\Psi_1(\mathbf{u}') + c_1')(\Psi_2(\mathbf{v}) + c_2) + \beta$. Let $K_2 := J_2 \cup \{\text{coord of } c_2\}$ be the nonempty subset of the $2n_2$ coordinates of $(\mathbf{v}, c_2)$ whose simultaneous scaling by $\lambda \in \mathbb{F}$ multiplies the entire right factor $F_2 = \Psi_2(\mathbf{v}) + c_2$ by $\lambda$. Partition $\mathbb{F}^{2n_2}$ into $|K_2| + 1 \le 2n_2 + 1$ patches:
     - **Zero patch:** Every coordinate in $K_2$ is $0$. Then $F_2 \equiv 0$, so the node computes the constant $\beta$ ($\Psi \equiv 0$, $0$ non-constant parameters).
     - **Patch $r \in K_2$:** Coordinate $r$ of $(\mathbf{v}, c_2)$ is nonzero (say $v_r \neq 0$). Multiply $F_1 = \Psi_1(\mathbf{u}') + c_1'$ linearly by $v_r$ (scaling $J_1$ and $c_1'$) and multiply $F_2$ linearly by $v_r^{-1}$ (scaling $K_2$). Now coordinate $r$ of $F_2$ is **fixed to $1$**, leaving $2n_2 - 1$ free parameters in $(\mathbf{v}'', c_2'')$! Expanding $(\Psi_1(\mathbf{u}'') + c_1'')(\Psi_2(\mathbf{v}'') + c_2'') + \beta$:
       $$\text{non-constant part} = \Psi_1(\mathbf{u}'') \Psi_2(\mathbf{v}'') + c_1'' \Psi_2(\mathbf{v}'') + c_2'' \Psi_1(\mathbf{u}''), \qquad \text{constant term} = c_1'' c_2'' + \beta.$$
       The non-constant part depends on $2n_1 + (2n_2 - 1) = 2n - 1$ free parameters $(\mathbf{u}'', c_1'', (\mathbf{v}'', c_2'')_{\setminus \{r\}})$, and scaling $J_1 \cup \{\text{coord of } c_1''\}$ linearly by $\lambda$ multiplies the entire non-constant part by $\lambda$ (while leaving coordinate $r$ fixed at $1$!). The additive constant $c = c_1'' c_2'' + \beta$ remains free via $\beta$.
- Patch count satisfies $N(n) \le \max_{n_1 + n_2 = n} (2n_2 + 1) N(n_1) N(n_2) \le (2n+1)^{n-1}$. $\square$

### Proof of Theorem 1 and Theorem 3
For any $n, k \ge 1$, every $f \in \Sigma^k \cdot \mathrm{ROP}(\mathbb{F})$ is a sum $R_1 + \dots + R_k$ where each $R_i$ lies in one of finitely many polynomial patches $\Psi_i(\mathbf{u}^{(i)}) + c_i$ of Lemma 2 ($\mathbf{u}^{(i)} \in \mathbb{F}^{2n-1}$). The $k$ constant parameters $c_1, \dots, c_k$ sum to a single scalar $c = c_1 + \dots + c_k$. Hence $\Sigma^k \cdot \mathrm{ROP}(\mathbb{F})$ is contained in a **finite union** of images of polynomial maps
$$\mathbb{F}^{k(2n-1) + 1} \longrightarrow \mathbb{F}^{2^n} \qquad (\text{and } \mathbb{F}^{k(2n-1)} \longrightarrow \mathbb{F}^{2^n - 1} \text{ on non-constant coefficients}).$$

- **Over any algebraically closed field $\overline{\mathbb{F}}$:** By the theorem on dimension of fibers / Krull dimension of polynomial images, the Zariski closure of the image of any morphism $\mathbb{A}^m_{\overline{\mathbb{F}}} \to \mathbb{A}^M_{\overline{\mathbb{F}}}$ has dimension at most $m$. A finite union of closed subsets of dimension $\le m$ has dimension $\le m$.
  - Taking $n = 4, k = 2$ gives $\dim \overline{\Sigma^2 \cdot \mathrm{ROP}(\overline{\mathbb{F}})} \le 2(7) + 1 = 15 < 16$ in $\mathbb{A}^{16}_{\overline{\mathbb{F}}}$ (and $\le 14 < 15$ in $\mathbb{A}^{15}_{\overline{\mathbb{F}}}$), proving **Theorem 1** unconditionally in every characteristic.
  - For general $n$ and any infinite field $\mathbb{F}$, embed $\mathbb{F} \hookrightarrow \overline{\mathbb{F}}$: if $\Sigma^k \cdot \mathrm{ROP}(\mathbb{F}) = \mathbb{F}^{2^n}$, then since $\mathbb{F}^{2^n}$ is Zariski dense in $\mathbb{A}^{2^n}_{\overline{\mathbb{F}}}$ (for any infinite $\mathbb{F}$), we must have $\dim \overline{\Sigma^k \cdot \mathrm{ROP}(\overline{\mathbb{F}})} = 2^n$, forcing $k(2n-1) + 1 \ge 2^n$, i.e.,
    $$k \ge \left\lceil \frac{2^n - 1}{2n - 1} \right\rceil = \Omega\!\left(\frac{2^n}{n}\right).$$
- **Over a finite field $\mathbb{F}_q$:** By Lemma 1, each $n$-variate ROF is specified by one of $T(n) = (2n-2)!/(n-1)!$ labeled trees together with $(2n-1)$ pairs $(\alpha_v, \beta_v) \in \mathbb{F}_q^2$, so $|\mathrm{ROP}_n(\mathbb{F}_q)| \le T(n) q^{4n-2}$. (Using Lemma 2's affine patches tightens the $q$-exponent to $q^{2n}$ at the cost of a $(2n+1)^{n-1}$ factor, which is dominated by $T(n) \le (2n)^n$.) Hence $|\Sigma^k \cdot \mathrm{ROP}(\mathbb{F}_q)| \le (T(n) q^{4n-2})^k < q^{2^n}$ unless
  $$k \ge \frac{2^n}{(4n - 2) + \log_q T(n)} = \Omega\!\left(\frac{2^n}{n + n \log_q n}\right).$$
This completes the proof of Theorems 1 and 3. $\square$

---

## 4. Complete Structural Case Analysis for 4-Variate $\Sigma^2 \cdot \mathrm{ROP}$ (Proof of Theorem 2)

### Lemma 3 (Partial Derivatives of ROPs — Self-Contained Proof of Fact 1)
Let $\mathbb{F}$ be any field and let $R \in \mathbb{F}[x_1, \dots, x_n]$ be a ROP. Then for every $i \in [n]$, the formal partial derivative $\partial_{x_i}(R)$ is a ROP in the remaining variables $\{x_1, \dots, x_n\} \setminus \{x_i\}$.

**Proof.** By induction on the ROF tree of $R$:
- If $x_i$ does not appear in $R$, then $\partial_{x_i}(R) = 0$ (a leaf with $\alpha = \beta = 0$).
- If $R$ is a leaf $\alpha x_i + \beta$, then $\partial_{x_i}(R) = \alpha$ (a constant ROP).
- If the root computes $\alpha(f_1 + f_2) + \beta$ with $x_i$ in $f_1$ (and absent from $f_2$, since $R$ is read-once), then $\partial_{x_i}(R) = \alpha \cdot \partial_{x_i}(f_1)$, which is a ROP by induction (multiplying the root label of $\partial_{x_i}(f_1)$ by $\alpha$).
- If the root computes $\alpha(f_1 \cdot f_2) + \beta$ with $x_i$ in $f_1$ and absent from $f_2$, then $\partial_{x_i}(R) = \alpha \cdot \partial_{x_i}(f_1) \cdot f_2$, which is the product of two variable-disjoint ROPs $\partial_{x_i}(f_1)$ and $f_2$, scaled by $\alpha$ at the root. $\square$

### Lemma 4 (Exhaustive Classification of 3-Variate and 4-Variate ROPs & Degree-2 Obstruction)
Let $\mathbb{F}$ be any field.
1. Every $3$-variate ROP $G(x_b, x_c, x_d) \in \mathbb{F}[x_b, x_c, x_d]$ belongs to one of two families (for some ordering of $\{b, c, d\}$):
   - **(`G-mul`):** $G = (d_1 x_d + d_0)(h_0 + h_1 x_b + h_2 x_c + h_{12} x_b x_c) + c_0$, or
   - **(`G-plus`):** $G = h_0 + h_1 x_b + h_2 x_c + h_{12} x_b x_c + d_1 x_d$.
   *(Proof: By Lemma 1, $G$ has root $\star \in \{+, \times\}$ splitting the $3$ variables as $1 + 2$; absorbing root $\alpha$ into the $2$-variable child and noting that every $2$-variable ROP is a bivariate multilinear polynomial yields `G-mul` or `G-plus`.)*
2. **Degree-2 Obstruction:** No $3$-variate ROP $G(x_b, x_c, x_d)$ with $[x_b x_c x_d] G = 0$ can have all three degree-$2$ coefficients $[x_b x_c] G, [x_b x_d] G, [x_c x_d] G$ nonzero.
   *(Proof: In `G-plus`, $[x_b x_d] G = [x_c x_d] G = 0$. In `G-mul`, $[x_b x_c x_d] G = d_1 h_{12} = 0$: if $d_1 = 0$ then $[x_b x_d] G = [x_c x_d] G = 0$, and if $h_{12} = 0$ then $[x_b x_c] G = 0$.)*
3. Every $4$-variate ROP $R(x_1, x_2, x_3, x_4) \in \mathbb{F}[x_1, x_2, x_3, x_4]$ (including constants and ROPs on $\le 3$ variables, via Lemma 1) belongs to one of four families:
   - **(`Type 22`):** $R = M(x_u, x_v) N(x_w, x_z) + \gamma$ for one of the $3$ partitions $\{\{u,v\}, \{w,z\}\}$ of $[4]$ and bivariate multilinear polynomials $M, N$;
   - **(`Type 13`):** $R = (\alpha x_a + \beta) G(x_b, x_c, x_d) + \gamma$ for some $a \in [4]$, $\alpha, \beta, \gamma \in \mathbb{F}$, and a $3$-variate ROP $G$;
   - **(`PLUS-13`):** $R = \alpha x_a + G(x_b, x_c, x_d)$ for some $a \in [4]$, $\alpha \in \mathbb{F}$, and a $3$-variate ROP $G$ *(note: every ROP on $\le 3$ variables is covered here with $\alpha = 0$)*;
   - **(`PLUS-22`):** $R = M(x_u, x_v) + N(x_w, x_z)$ for bivariate multilinear polynomials $M, N$ (in particular $\deg(R) \le 2$). $\square$

### Lemma 5 (Exhaustive Reduction to Case S + 141 Normalized Algebraic Systems)
Let $\mathbb{F}$ be **any** field, and let $f \in \mathbb{F}[x_1, x_2, x_3, x_4]$ be a multilinear polynomial satisfying
$$[x_1 x_2 x_3 x_4] f = 0 \qquad \text{and} \qquad [x_1 x_2 x_3] f = [x_1 x_2 x_4] f = [x_1 x_3 x_4] f = [x_2 x_3 x_4] f = 1.$$
Suppose $f = R_1 + R_2$ for two $4$-variate ROPs $R_1, R_2 \in \mathbb{F}[x_1, x_2, x_3, x_4]$. Then at least one of the following holds:
- **Case S (Same-Partition $(2+2)+(2+2)$, $3$ partitions):** For one of the $3$ partitions $\{\{u, v\}, \{w, z\}\}$ of $[4]$, the $4 \times 4$ coefficient matrix $M_f$ (rows indexed by $1, x_u, x_v, x_u x_v$ and columns by $1, x_w, x_z, x_w x_z$) has both $\operatorname{rank}(M_f[1:, :]) \le 2$ and $\operatorname{rank}(M_f[:, 1:]) \le 2$ over $\mathbb{F}$ (so all eight $3 \times 3$ minors of $M_f[1:, :]$ and $M_f[:, 1:]$ vanish in $\mathbb{F}$).
- **One of the $141$ normalized polynomial systems below has a solution over $\mathbb{F}$ matching all $15$ non-constant coefficients of $f$:**
  - **Case A ($3$ distinct $(2+2)+(2+2)$ pairs):** For $0 \le i < j \le 2$ indexing partitions $\{\{u_1,u_2\},\{v_1,v_2\}\} \neq \{\{w_1,w_2\},\{z_1,z_2\}\}$:
    $$R_1 = (p_0 + p_1 x_{u_1} + p_2 x_{u_2} + x_{u_1} x_{u_2})(q_0 + q_1 x_{v_1} + q_2 x_{v_2} + u x_{v_1} x_{v_2}),$$
    $$R_2 = (r_0 + r_1 x_{w_1} + r_2 x_{w_2} + x_{w_1} x_{w_2})(s_0 + s_1 x_{z_1} + s_2 x_{z_2} - u x_{z_1} x_{z_2}).$$
  - **Case B1a ($36$ nondegenerate $(1+3)+(2+2)$ pairs):** For $a \in [4]$, $d \in [4]\setminus\{a\}$ (with $\{b,c\} = [4]\setminus\{a,d\}$), and one of the $3$ partitions $\{\{u_1,u_2\},\{v_1,v_2\}\}$:
    $$R_1 = (w_1 x_a + a_0)\big((b_0 + b_1 x_b + b_2 x_c + x_b x_c)(x_d + d_0) + c_0\big),$$
    $$R_2 = (p_0 + p_1 x_{u_1} + p_2 x_{u_2} + x_{u_1} x_{u_2})(q_0 + q_1 x_{v_1} + q_2 x_{v_2} - w_1 x_{v_1} x_{v_2}).$$
  - **Case B1b ($12$ degenerate $(1+3)+(2+2)$ pairs):** For an ordered pair of distinct indices $(a, b)$ in $[4]$ (with $\{c,d\} = [4]\setminus\{a,b\}$):
    $$R_1 = (x_a + a_0)\big((x_b + d_0)(x_c + x_d + h_0) + c_0\big), \qquad R_2 = (x_a + x_b + p_0)(x_c x_d + q_1 x_c + q_2 x_d + q_0).$$
  - **Case C1a ($78$ nondegenerate $(1+3)+(1+3)$ pairs):** Let $\mathcal{T}_{13}$ be the $12$ choices $(a, d, b, c)$ ($a \in [4]$, $d \in [4]\setminus\{a\}$, $\{b,c\} = [4]\setminus\{a,d\}$). For $0 \le i \le j < 12$:
    $$R_1 = (w_1 x_{a_1} + a_0)\big((b_0 + b_1 x_{b_1} + b_2 x_{c_1} + x_{b_1} x_{c_1})(x_{d_1} + d_0) + c_0\big),$$
    $$R_2 = (-w_1 x_{a_2} + e_0)\big((f_0 + f_1 x_{b_2} + f_2 x_{c_2} + x_{b_2} x_{c_2})(x_{d_2} + g_0) + h_0\big).$$
  - **Case C1b ($12$ degenerate $(1+3)+(1+3)$ pairs):** For an unordered pair $\{a, e\} \subset [4]$ and an ordering $(u, v)$ of $[4]\setminus\{a, e\}$:
    $$R_1 = (x_a + a_0)\big((x_u + d_0)(x_e + x_v + h_0) + c_0\big), \qquad R_2 = (x_e + e_0)\big((x_v + g_0)(x_a + x_u + f_0) + b_0\big).$$

**Proof.** We check every combination of the four families in Lemma 4(3), ignoring root additive constants $\gamma_1, \gamma_2$ (which affect only the constant term $c_\emptyset$).

1. **Elimination of `PLUS-22`, `PLUS-13`, and $\alpha = 0$ in `Type 13` (Case D):**
   - *Claim:* No single $4$-variate ROP $R$ can have $[x_1 x_2 x_3 x_4] R = 0$ and all four degree-$3$ coefficients nonzero.
     *Proof of Claim:* `PLUS-22` has degree $\le 2$; `PLUS-13` ($\alpha x_a + G(x_b,x_c,x_d)$) has at most one degree-$3$ monomial ($x_b x_c x_d$); `Type 22` with $m_{12} n_{12} = 0$ misses at least two degree-$3$ monomials; `Type 13` with $\alpha \cdot [x_b x_c x_d] G = 0$ has either $\alpha = 0$ (missing $x_a x_b x_c$) or $[x_b x_c x_d] G = 0$ (missing $x_b x_c x_d$). $\blacksquare$
   - Hence neither $R_1$ nor $R_2$ can be `PLUS-22` (which has degree $\le 2$, forcing the other summand to supply $c_{1234} = 0$ and all four degree-$3$ monomials).
   - If $R_1$ is `PLUS-13` (which includes `Type 13` with $\alpha = 0$, and all $\le 3$-variable ROPs), then $R_1 = \alpha x_a + G(x_b, x_c, x_d)$, so $\partial_{x_a}(R_1) = \alpha \in \mathbb{F}$. Thus $\partial_{x_a}(f) = \alpha + \partial_{x_a}(R_2)$ is a $3$-variate ROP in $\{x_b, x_c, x_d\}$ (by Lemma 3, since adding a constant $\alpha$ at the root preserves being a ROP). Yet $[x_b x_c x_d] \partial_{x_a}(f) = [x_1 x_2 x_3 x_4] f = 0$ while $[x_b x_c] \partial_{x_a}(f) = [x_b x_d] \partial_{x_a}(f) = [x_c x_d] \partial_{x_a}(f) = 1 \neq 0$, contradicting Lemma 4(2).
   - Therefore, both $R_1$ and $R_2$ must be either `Type 22` or `Type 13` with $\alpha \neq 0$.

2. **`Type 22 + Type 22` (Cases S and A):**
   - If $R_1, R_2$ share the same $(2,2)$-partition, then $M_f = \mathbf{m}_1 \mathbf{n}_1^T + \mathbf{m}_2 \mathbf{n}_2^T + (\gamma_1 + \gamma_2) E_{0,0}$. Deleting row $0$ or column $0$ removes the $(\gamma_1+\gamma_2) E_{0,0}$ perturbation, leaving submatrices of a rank-$\le 2$ matrix, yielding **Case S**.
   - If $R_1 = M_1(x_{u_1}, x_{u_2}) N_1(x_{v_1}, x_{v_2}) + \gamma_1$ and $R_2 = M_2(x_{w_1}, x_{w_2}) N_2(x_{z_1}, x_{z_2}) + \gamma_2$ use distinct partitions, let $m_{12}, n_{12}, r_{12}, s_{12}$ be their quadratic leading coefficients. Then $m_{12} n_{12} + r_{12} s_{12} = c_{1234} = 0$.
     - Could $m_{12} n_{12} = r_{12} s_{12} = 0$? If so, $R_1$ contributes at most the two degree-$3$ monomials divisible by one pair $P_1 \in \{\{u_1,u_2\}, \{v_1,v_2\}\}$ (if $m_{12}=0$ or $n_{12}=0$), and $R_2$ contributes at most the two degree-$3$ monomials divisible by one pair $P_2 \in \{\{w_1,w_2\}, \{z_1,z_2\}\}$. Because the two partitions are distinct, $|P_1 \cap P_2| = 1$. Letting $\{x_k\} = P_1 \cap P_2$, every degree-$3$ monomial in $R_1 + R_2$ is divisible by $x_k$, so the degree-$3$ monomial omitting $x_k$ has coefficient $0 \neq 1$, contradiction!
     - Thus $m_{12}, n_{12}, r_{12}, s_{12}$ are all nonzero. Rescaling $(M_1, N_1) \mapsto (m_{12}^{-1} M_1, m_{12} N_1)$ and $(M_2, N_2) \mapsto (r_{12}^{-1} M_2, r_{12} N_2)$ sets $m_{12} = 1, n_{12} = u, r_{12} = 1, s_{12} = -u$, yielding **Case A**.

3. **`Type 13 + Type 22` (Cases B1a and B1b):**
   Let $R_1 = (\alpha x_a + \beta) G(x_b, x_c, x_d) + \gamma_1$ ($\alpha \neq 0$) and $R_2 = M(x_{u_1}, x_{u_2}) N(x_{v_1}, x_{v_2}) + \gamma_2$. Setting $g_3 := [x_b x_c x_d] G$, we have $\alpha g_3 + m_{12} n_{12} = c_{1234} = 0$.
   - If $\alpha g_3 \neq 0$, then $g_3 \neq 0$ and $m_{12} n_{12} = -\alpha g_3 \neq 0$. By Lemma 4(1), $G$ must be `G-mul`: $G = (d_1 x_d + d_0)(h_0 + h_1 x_b + h_2 x_c + h_{12} x_b x_c) + c_0$ with $d_1 h_{12} = g_3 \neq 0$. Rescaling $(d_1 x_d + d_0)$ by $d_1^{-1}$, $(h_0 + \dots + h_{12} x_b x_c)$ by $h_{12}^{-1}$, $c_0$ by $g_3^{-1}$, and $(\alpha x_a + \beta)$ by $g_3$ yields $d_1 = h_{12} = 1$ with leading linear factor $w_1 x_a + a_0$ ($w_1 = \alpha g_3$), and rescaling $(M, N)$ sets $m_{12} = 1, n_{12} = -w_1$: **Case B1a** ($36$ subcases).
   - If $\alpha g_3 = 0$, then $g_3 = 0$ (as $\alpha \neq 0$) and $m_{12} n_{12} = 0$. Since $g_3 = 0$, $R_1$ has no $x_b x_c x_d$ term, so $R_2$ must supply $[x_b x_c x_d] R_2 = 1$. Swapping the two factors of $R_2$ if needed, we have $m_{12} = 0$ and $n_{12} \neq 0$. The degree-$3$ monomials of $R_2$ are $x_{u_1} x_{v_1} x_{v_2}$ and $x_{u_2} x_{v_1} x_{v_2}$; for $x_b x_c x_d$ to be one of them, we must have $\{v_1, v_2\} \subset \{b, c, d\}$, so $a \in \{u_1, u_2\}$. Write $\{u_1, u_2\} = \{a, b\}$ and $\{v_1, v_2\} = \{c, d\}$ ($12$ ordered pairs $(a, b)$). Then $R_2$ has no $x_a x_b x_c$ or $x_a x_b x_d$ terms, so $R_1$ must supply both, forcing $[x_b x_c] G \neq 0$ and $[x_b x_d] G \neq 0$. By Lemma 4(1) with $g_3 = 0$, `G-plus` has at most one degree-$2$ term (impossible), and `G-mul` with $d_1 h_{12} = 0$ must have $h_{12} = 0$ and pivot variable $b$ (the unique variable shared by $x_b x_c$ and $x_b x_d$): $G = (d_1 x_b + d_0)(h_0 + h_1 x_c + h_2 x_d) + c_0$. In particular, $[x_c x_d] G = 0$, so the four degree-$3$ equations are:
     $$[x_b x_c x_d] = p_2 n_{12} = 1, \quad [x_a x_c x_d] = p_1 n_{12} = 1, \quad [x_a x_b x_c] = \alpha d_1 h_1 = 1, \quad [x_a x_b x_d] = \alpha d_1 h_2 = 1.$$
     Thus $n_{12}, p_1, p_2, \alpha, d_1, h_1, h_2$ are all nonzero with $p_1 = p_2$ and $h_1 = h_2$. Rescaling $(M, N)$ by $(n_{12}, n_{12}^{-1})$ sets $n_{12} = 1, p_1 = p_2 = 1$; rescaling $(\alpha x_a + \beta)$ by $\alpha^{-1}$ and $G$ by $\alpha$, then rescaling the two inner factors of $G$ by $d_1^{-1}$ and $h_1^{-1}$ (using $\alpha d_1 h_1 = 1$), sets $\alpha = d_1 = h_1 = h_2 = 1$: **Case B1b** ($12$ subcases).

4. **`Type 13 + Type 13` (Cases C1a and C1b):**
   Let $R_1 = (\alpha_1 x_a + \beta_1) G_1 + \gamma_1$ ($\alpha_1 \neq 0$) and $R_2 = (\alpha_2 x_e + \beta_2) G_2 + \gamma_2$ ($\alpha_2 \neq 0$), with $g_1, g_2$ the degree-$3$ leading coefficients of $G_1, G_2$. Then $\alpha_1 g_1 + \alpha_2 g_2 = c_{1234} = 0$.
   - If $\alpha_1 g_1 \neq 0$, then both $g_1, g_2 \neq 0$, so both $G_1, G_2$ are `G-mul` of degree $3$. Rescaling as in Case B1a sets $d_1 = h_{12} = 1$ in $G_1$ (with leading factor $w_1 x_a + a_0$) and $d_2 = f_{12} = 1$ in $G_2$ (with leading factor $-w_1 x_e + e_0$). Up to swapping $R_1 \leftrightarrow R_2$, this gives **Case C1a** ($\binom{12+1}{2} = 78$ pairs, including $a = e$).
   - If $\alpha_1 g_1 = 0$, then $g_1 = g_2 = 0$ (since $\alpha_1, \alpha_2 \neq 0$).
     - If $a = e$, every degree-$3$ monomial of $R_1 + R_2$ is divisible by $x_a$, so the degree-$3$ monomial omitting $x_a$ has coefficient $0 \neq 1$, impossible.
     - Thus $a \neq e$; write $\{a, e, u, v\} = [4]$. Since $R_1$ contributes only degree-$3$ monomials containing $x_a$ and $R_2$ contributes only those containing $x_e$, we must have $[x_u x_v] G_1 \neq 0$ (to supply $x_a x_u x_v$) and $[x_u x_v] G_2 \neq 0$ (to supply $x_e x_u x_v$). By Lemma 4(2), $G_1(x_e, x_u, x_v)$ misses at least one of $x_e x_u, x_e x_v$, and $G_2(x_a, x_u, x_v)$ misses at least one of $x_a x_u, x_a x_v$. To supply *both* $x_a x_e x_u$ and $x_a x_e x_v$, neither $G_1$ nor $G_2$ can be `G-plus` (which misses both!), and one must be `G-mul` with pivot $u$ (supplying $x_u x_v$ and $x_e x_u$, missing $x_e x_v$) while the other is `G-mul` with pivot $v$ (supplying $x_u x_v$ and $x_a x_v$, missing $x_a x_u$). Matching the four degree-$3$ coefficients (each coming uniquely from one summand) and rescaling each summand exactly as in Case B1b yields **Case C1b** ($\binom{4}{2} \times 2 = 12$ subcases). $\square$

---

## 5. Soundness of Exact All-Prime Verification and Proof of Theorem 2

### Lemma 6 (Soundness of Fraction-Free Content-Tracked Buchberger Elimination over $\mathbb{Z}$)
Let $I = (f_1, \dots, f_m) \subset \mathbb{Z}[v_1, \dots, v_k]$.
1. **Unit linear substitution:** If $f_r = \pm v_j + h$ with $h \in \mathbb{Z}[v_{\setminus \{j\}}]$, then substituting $v_j \mapsto \mp h$ into the remaining generators yields an ideal $I' \subset \mathbb{Z}[v_{\setminus \{j\}}]$ such that $\mathbb{Z}[v]/I \cong \mathbb{Z}[v_{\setminus \{j\}}]/I'$ as rings; in particular, for every field $\mathbb{F}$, $I$ and $I'$ have the same satisfiability over $\overline{\mathbb{F}}$.
2. **Content-tracked fraction-free Buchberger:** Starting from $G_0 = \{f_1, \dots, f_m\}$ and $S_{\mathrm{div}} = \emptyset$, suppose each step either appends a $\mathbb{Z}[v]$-linear combination $a g_1 + b g_2$ ($a, b \in \mathbb{Z}[v], g_1, g_2 \in G$) or replaces a nonzero $h \in G$ by $h / c$ where $c \in \mathbb{Z}_{>0}$ divides every coefficient of $h$ in $\mathbb{Z}[v]$ and adds all prime factors of $c$ to $S_{\mathrm{div}}$. If this process reaches $1 \in G$, then there exists an integer $M \in \mathbb{Z}_{>0}$, **all of whose prime factors lie in $S_{\mathrm{div}}$**, such that $M \in I \subset \mathbb{Z}[v]$. Consequently, $I$ has no common zeros over $\overline{\mathbb{F}}$ for any field $\mathbb{F}$ of characteristic $0$ or prime characteristic $p \notin S_{\mathrm{div}}$.

**Proof.** Part (1) is the standard elimination isomorphism for a monic linear relation. For Part (2), we maintain the invariant that for every $g \in G$, there exists $M_g \in \mathbb{Z}_{>0}$ supported solely on primes in $S_{\mathrm{div}}$ with $M_g g \in I$:
- Initially $M_f = 1$ for every $f \in G_0$.
- For a $\mathbb{Z}[v]$-linear combination $h = a g_1 + b g_2$, setting $M_h = \operatorname{lcm}(M_{g_1}, M_{g_2})$ gives $M_h h = a(M_h / M_{g_1})(M_{g_1} g_1) + b(M_h / M_{g_2})(M_{g_2} g_2) \in I$, and $M_h$ is supported on primes in $S_{\mathrm{div}}$.
- For an exact content division $h' = h / c$, recording all primes dividing $c$ in $S_{\mathrm{div}}$ and setting $M_{h'} = c \cdot M_h$ gives $M_{h'} h' = M_h h \in I$, supported on primes in $S_{\mathrm{div}}$.
When $1 \in G$, $M := M_1 \in I$ is a nonzero integer whose prime divisors all belong to $S_{\mathrm{div}}$. In any field $\mathbb{F}$ of characteristic $0$ or $p \notin S_{\mathrm{div}}$, $M$ is a unit in $\mathbb{F}$, so $1 \in I \cdot \overline{\mathbb{F}}[v]$ and $V_{\overline{\mathbb{F}}}(I) = \emptyset$. $\square$

*(Methodological note: Standard computer algebra routines such as SymPy's `groebner(..., domain=ZZ)` divide out primitive integer contents silently and therefore only test $1 \in I \cdot \mathbb{Q}[v]$, missing odd-prime degenerations. Lemma 6 eliminates this pitfall completely by explicitly tracking every content prime into $S_{\mathrm{div}}$ and verifying every $p \in S_{\mathrm{div}}$ directly over the field $\mathbb{F}_p$.)*

### Proof of Theorem 2
Every witness polynomial in Theorem 2 has $[x_1 x_2 x_3 x_4] f = 0$ and $[x_1 x_2 x_3] f = [x_1 x_2 x_4] f = [x_1 x_3 x_4] f = [x_2 x_3 x_4] f = 1$.

#### Part A: Explicit Membership in $\Sigma^3 \cdot \mathrm{ROP}(\mathbb{F})$
Each polynomial admits an explicit syntactic sum $R_1 + R_2 + R_3$ of three read-once formulas under Definition 1 (verified symbolically and syntactically in `verify.py` Suite 1, with every denominator nonzero in the stated characteristic):

1. **$p_3$ (valid in every $\operatorname{char}(\mathbb{F}) \neq 2$, dividing only by $2$):**
   $$R_1 = \Big(2\big(x_1 + \tfrac{1}{2}\big)\big(x_2 + \tfrac{1}{2}\big) - \tfrac{1}{2}\Big) + (x_3 + 4 x_4), \quad R_2 = \big(x_1(1 + x_2)\big)\big(x_3(1 + x_4)\big), \quad R_3 = x_2 x_4 \big(-(x_1 - 1)(x_3 - 1) + 3\big).$$
2. **$R_t$ (exact identity in $\mathbb{Z}[t][x_1,x_2,x_3,x_4]$ with ZERO divisions — simultaneously gives $R_\alpha$ in char $2$ and $R_2$ in char $11, 19$):**
   $$R_1 = (t + 1)\Big(x_1(1 + x_2) + \big((x_3 + 1)(x_4 + 1) - 1\big)\Big),$$
   $$R_2 = \big(x_2(1 + x_1)\big)\big((x_3 + 1)(x_4 + t) - t\big), \qquad R_3 = x_1 x_3 \big(-(x_2 - 1)(x_4 + t - 1) + (1 - t)\big).$$
3. **$q_{(2)}$ (exact mod $2$, zero divisions):**
   $$R_1 = (x_1 + x_2) + x_3, \qquad R_2 = \big(x_1(1 + x_2)\big)\big(x_3(1 + x_4)\big), \qquad R_3 = x_2 x_4 \big((x_1 + 1)(x_3 + 1) + 1\big).$$
4. **$p_{(3)}$ (exact mod $3$, zero divisions):**
   $$R_1 = \big((x_1 + 2)(x_2 + 1) - 2\big) + \big(2(x_3 + 1)(x_4 + 1) - 2\big), \quad R_2 = \big(x_1(1 + x_2)\big)\big((x_3 + 1)(x_4 + 2) - 2\big),$$
   $$R_3 = x_2 x_3 \big(2(x_1 + 2)(x_4 + 1) - 4\big).$$
5. **$p_{(5)}$ (exact mod $5$, zero divisions):**
   $$R_1 = (2 x_1 + 2 x_3) + \big(4(x_2 + 2)(x_4 + 3) + 1\big), \quad R_2 = \big(x_1(x_3 + 4)\big)\big(4(x_2 + 2)(x_4 + 4) - 2\big),$$
   $$R_3 = x_3 x_4 \big((x_1 + 1)(x_2 + 3) + 1\big).$$

#### Part B: Non-Membership in $\Sigma^2 \cdot \mathrm{ROP}(\mathbb{F})$ Across Every Field $\mathbb{F}$
By Lemma 5, it suffices to rule out Case S and all $141$ systems (Cases A, B1a, B1b, C1a, C1b) in each regime (verified exhaustively in `verify.py` Suites 3–5):

1. **Characteristic $0$ and every odd prime $p \notin \{3, 5, 11, 19\}$ ($p_3$):**
   - *Case S:* For each of the $3$ partitions $(x_1 x_2 | x_3 x_4)$, $(x_1 x_3 | x_2 x_4)$, $(x_1 x_4 | x_2 x_3)$, the $\gcd$ in $\mathbb{Z}$ of the eight $3 \times 3$ minors of $M_{p_3}[1:, :]$ and $M_{p_3}[:, 1:]$ equals $1$. Hence $\operatorname{rank} \ge 3$ over **every** field $\mathbb{F}$.
   - *All $141$ systems:* Running the fraction-free content-tracked Gebauer–Möller Buchberger procedure of Lemma 6 over $\mathbb{Z}$ reaches $1$ on every one of the $141$ systems, collecting a finite superset $S_{\mathrm{div}}$ of content primes (`27` primes: $\{2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 53, 59, 61, 71, 73, 89, 103, 313, 353, 419, 919, 1319, 8969\}$). By Lemma 6, $p_3 \notin \Sigma^2 \cdot \mathrm{ROP}(\overline{\mathbb{F}})$ for characteristic $0$ and every prime $p \notin S_{\mathrm{div}}$. For each of the $22$ odd primes $p \in S_{\mathrm{div}} \setminus \{3, 5, 11, 19\}$, exact Gröbner basis computation over the field $\mathbb{F}_p$ returns `[1]` on all $141$ systems (`verify.py` Suite 5a). Thus $p_3 \notin \Sigma^2 \cdot \mathrm{ROP}(\overline{\mathbb{F}})$ whenever $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) = p \notin \{2, 3, 5, 11, 19\}$.
2. **Exceptional odd primes $p \in \{3, 5, 11, 19\}$ ($p_{(3)}, p_{(5)}, R_2$):**
   For each $(p, f) \in \{(3, p_{(3)}), (5, p_{(5)}), (11, R_2), (19, R_2)\}$: every one of the $3$ partitions has a nonzero $3 \times 3$ minor mod $p$ (ruling out Case S), and exact Gröbner basis computation over the field $\mathbb{F}_p$ returns `[1]` on all $141$ systems (`verify.py` Suite 5b). By Hilbert's Nullstellensatz over $\overline{\mathbb{F}}_p$, $f \notin \Sigma^2 \cdot \mathrm{ROP}(\overline{\mathbb{F}}_p)$.
3. **$\mathbb{F} = \mathbb{F}_2$ ($q_{(2)}$):**
   Exact exhaustive enumeration over $\mathbb{F}_2$ (`verify.py` Suite 3) generates all $2{,}680$ distinct $4$-variate ROPs under Definition 1 and all $64{,}768$ pairwise sums in $\Sigma^2 \cdot \mathrm{ROP}(\mathbb{F}_2)$, confirming $q_{(2)} \notin \Sigma^2 \cdot \mathrm{ROP}(\mathbb{F}_2)$ (and $q_{(2)} + 1 \notin \Sigma^2 \cdot \mathrm{ROP}(\mathbb{F}_2)$).
4. **Characteristic $2$, $|\mathbb{F}| \ge 4$ ($R_\alpha$):**
   Let $B(t) := t(t + 1)(t^3 + t^2 + 1) \in \mathbb{F}_2[t]$ (degree $5$).
   - *Existence of $\alpha \in \mathbb{F}$ with $B(\alpha) \neq 0$:*
     - If $\mathbb{F} = \mathbb{F}_4$, $t^3 + t^2 + 1$ is irreducible of degree $3$ over $\mathbb{F}_2$ and therefore has no roots in $\mathbb{F}_4$; both elements $\alpha \in \mathbb{F}_4 \setminus \mathbb{F}_2$ (roots of $t^2 + t + 1 = 0$) satisfy $B(\alpha) \neq 0$.
     - If $|\mathbb{F}| \ge 8$ (finite $\mathbb{F}_{2^m}$ for $m \ge 3$, or any infinite field of characteristic $2$, including $\overline{\mathbb{F}}_2$), $B(t)$ has degree $5$ and therefore at most $5$ roots in $\mathbb{F}$, leaving at least $|\mathbb{F}| - 5 \ge 3$ elements $\alpha \in \mathbb{F}$ with $B(\alpha) \neq 0$ (in particular, all $3$ roots of $t^3 + t + 1 = 0$ in $\mathbb{F}_8$).
   - *Case S:* In $\mathbb{F}_2[t]$, the $\gcd$s of the eight $3 \times 3$ minors of $M_{R_t}[1:, :]$ and $M_{R_t}[:, 1:]$ for the three partitions are $t + 1$, $t$, and $1$ respectively (`verify.py` Suite 4). Since $t(t + 1) \mid B(t)$, for every $\alpha$ with $B(\alpha) \neq 0$, at least one $3 \times 3$ minor is nonzero in $\mathbb{F}$ for each partition, forcing $\operatorname{rank} \ge 3$.
   - *All $141$ systems:* Over the field $\mathbb{F}_2$, adjoining the Rabinowitsch equation $s_{\mathrm{rab}} \cdot B(t) + 1 = 0$ to each of the $141$ polynomial systems of $R_t$ yields exact Gröbner basis `[1]` in $\mathbb{F}_2[\text{params}, t, s_{\mathrm{rab}}]$ (`verify.py` Suite 4). By Hilbert's Nullstellensatz over $\overline{\mathbb{F}}_2$ (and hence over $\overline{\mathbb{F}}$ for any characteristic-$2$ field $\mathbb{F}$, since $1$ lies in the ideal in $\mathbb{F}_2[\text{params}, t, s_{\mathrm{rab}}] \subseteq \overline{\mathbb{F}}[\text{params}, t, s_{\mathrm{rab}}]$), no solution exists with $B(\alpha) \neq 0$. Thus $R_\alpha \notin \Sigma^2 \cdot \mathrm{ROP}(\overline{\mathbb{F}})$.

Every field $\mathbb{F}$ falls into one of (1)–(4), completing the proof of Theorem 2. $\square$

---

## 6. Verification & Scope Note

- **Exact mechanical verification command:**
  ```bash
  .venv/bin/python targets/mahajan-1512.04386-sum-of-rops/verify.py
  ```
  Runs in exact integer, rational, and finite-field arithmetic (zero floating-point operations) and prints `PASS` upon confirming Suites 1–6.
- **Status label:** Written proof with exact symbolic verification (not yet externally peer reviewed or Lean-formalized).
- **What is settled vs. open:**
  - **Completely settled:** Mahajan–Tawari Remark 2 (negative over every algebraically closed field of every characteristic) and Question 3 (affirmative with explicit witnesses and explicit 3-ROF representations over every field $\mathbb{F}$).
  - **Partially improved / open:** Question 1's existential lower bound is sharpened from $\Omega(2^n/n^2)$ (TCS 2018 Prop. 7) to $\lceil (2^n - 1)/(2n - 1) \rceil = \Omega(2^n/n)$ over infinite fields, while closing the remaining $O(n)$ gap to $3 \cdot 2^{n-4}$ and finding explicit $n$-variate lower bounds over fixed fields remain open.
