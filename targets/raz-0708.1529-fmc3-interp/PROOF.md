# Failure of Feasible Monotone Interpolation for Depth-$3$ Multilinear Proofs (`depth-3 fMC`)

- **Target:** `targets/raz-0708.1529-fmc3-interp`
- **Primary Source:** Ran Raz and Iddo Tzameret, *"Resolution over Linear Equations and Multilinear Proofs"*, `arXiv:0708.1529v1` (10 Aug 2007; *Ann. Pure Appl. Logic* 155(3):194–224, 2008; `ECCC TR07-078`), §1 (`main.tex` L583–586), §6 (`Definition 6.12`, L2606–2654), §7 (`Theorem 7.2`, `Corollary 7.6`, L3350–3436), §8 (`Definitions 8.1–8.4`, `Corollary 8.9`, L3479–3649, L4091–4115), and Appendix A (`Definition A.1`, L4510–4606); building on Raz and Tzameret (`RT06`, *The Strength of Multilinear Proofs*, `ECCC TR06-001` / *Comput. Complex.* 2008).
- **Exact Quoted Open Question (`arXiv:0708.1529v1`, §1, `main.tex` L583–586):**
  > *"The possibility that multilinear proofs (possibly, operating with depth-$3$ multilinear formulas) possess the feasible monotone interpolation property (and hence, admit exponential-size lower bounds) remains open."*
- **Resolution:** **NEGATIVE (Unconditional Disproof).** Neither `depth-3 fMC` nor unrestricted `fMC` (over any field of characteristic $0$, or more generally any field of size at least $n + 2$) possesses the feasible monotone interpolation property.
- **Status Label:** Written proof with explicit polynomial-size construction, exact non-asymptotic bounds, and exact-arithmetic symbolic verification (`verify.py`, pure Python stdlib, zero floats, zero `ast.Div`). *(Not peer reviewed.)*

---

## Executive Summary of Main Results

We construct explicit, polynomial-size, **syntactically multilinear** `depth-3 fMC` refutations of the full clique-coloring contradiction $\mathrm{CLIQUE}(n, k, k')$ (`Definition 6.12` of `arXiv:0708.1529v1`) for **all** parameters $1 \le k' < k \le n$ — including the maximally tight regime $k' = k - 1$ — using only the strictly restricted **single-variable `Product` rule** ($p \mapsto v \cdot p$) and the **`Addition` rule** ($p, q \mapsto \alpha p + \beta q$).

- **Theorem 1 (Polynomial-Size `depth-3 fMC` Refutations of $\mathrm{CLIQUE}(n, k, k')$).**
  Let $1 \le k' < k \le n$ be integers, and let $\mathbb{F}$ be any field of characteristic $0$ (more generally, any field with $|\mathbb{F}| \ge \max(n + 1, k + 2)$; in particular $|\mathbb{F}| \ge n + 2$ suffices for all $1 \le k' < k \le n$). Under both standard CNF-to-polynomial translations (Encoding A of `RT06` Def. 2.5 using $\bar{x}$, and Encoding B of `arXiv:0708.1529v1` Def. 8.5 using $1 - x$), $\mathrm{CLIQUE}(n, k, k')$ has a syntactically multilinear `depth-3 fMC` refutation $\pi$ over $\mathbb{F}$, using only single-variable `Product` and `Addition` rules, satisfying:
  1. Every proof-line is a $\Sigma\Pi\Sigma$ multilinear formula of depth at most $3$ (under both edge-count depth of `Definition 8.1` and internal gate-layer count);
  2. Number of lines: $L \le 40\, n^5 k^2 k' (k + k' + 1) \le 80\, n^9$;
  3. Maximum formula size of any single line:
     $$S_{\max} \le 1 + 3(k + 1)(n + 1)^2\big(n(k + k' + 3) + 2k + 3\big) \le 51\, n^5;$$
  4. Total proof size:
     $$|\pi| = \sum_{j=1}^L |\Phi_j| \le L \cdot S_{\max} \le 4{,}080\, n^{14}.$$

- **Corollary 1 (Negative Resolution of Raz–Tzameret 2007 Open Problem, `arXiv:0708.1529v1` §1 L583–586).**
  Over every field $\mathbb{F}$ of characteristic $0$ (the exact setting of `arXiv:0708.1529v1` §1.2 L842–843 and §8.2 L3664–3665), and more generally over any sequence of fields with $|\mathbb{F}_n| \ge n + 2$, **`depth-3 fMC`** — and hence **`depth-d fMC`** for every $d \ge 3$ as well as unrestricted **`fMC`** — **does not possess the feasible monotone interpolation property** (`Definition A.1`). In fact, at $k = \lfloor (n / (16 \log_2 n))^{2/3} \rfloor$ and $k' = k - 1$, $\mathrm{CLIQUE}(n, k, k')$ has `depth-3 fMC` refutations of size $\le 4{,}080\, n^{14}$, whereas by Alon–Boppana (`AB87`, `Theorem 7.2` of `arXiv:0708.1529v1`) every monotone Boolean circuit separating $\mathcal{U}_A$ ($k$-cliques) from $\mathcal{V}_B$ ($k'$-colorable graphs) requires size $2^{\Omega((n / \log n)^{1/3})}$. *(Remark: By Pudlák [`Pud97`], the same holds even for monotone real circuits.)*

- **Corollary 2 (Exponential Separation Between `depth-3 fMC` and $R^0(\mathrm{lin})$).**
  Over every field $\mathbb{F}$ of characteristic $0$, `depth-3 fMC` is **exponentially stronger** than $R^0(\mathrm{lin})$: `depth-3 fMC` polynomially simulates $R^0(\mathrm{lin})$ (`Corollary 8.9` of `arXiv:0708.1529v1`), while for $k$ satisfying $\frac{1}{2} \cdot \frac{n}{8\log n} \le k\sqrt{k} \le \frac{n}{8\log n}$ and $k' = k - 1$, $\mathrm{CLIQUE}(n, k, k')$ admits `depth-3 fMC` refutations of size $\le 4{,}080\, n^{14}$ (Theorem 1) yet requires $R^0(\mathrm{lin})$ refutation size $2^{\Omega(n^\varepsilon)}$ for every $\varepsilon < 1/3$ (`Corollary 7.6` of `arXiv:0708.1529v1`).

---

## 1. Exact Definitions (Verbatim Against `arXiv:0708.1529v1`)

### 1.1 Arithmetic Formulas, Multilinearity, and `depth-k fMC`

Following `arXiv:0708.1529v1` §8.1 (`Definitions 8.1–8.4`, `main.tex` L3479–3649):

1. **Arithmetic formula (`Definition 8.1`):** Fix a field $\mathbb{F}$. An *arithmetic formula* $\Phi$ over variables $X$ is a finite rooted tree with edges directed from leaves to the unique root, of unbounded finite fan-in. Each leaf is labeled by a variable in $X$ or a field element in $\mathbb{F}$; each edge may be labeled by a field element in $\mathbb{F}$; each internal node is labeled $+$ (plus gate) or $\times$ (product gate). The *size* $|\Phi|$ is the total number of nodes in the tree. The *depth* of $\Phi$ is the maximal number of edges on a path from a leaf to the root.
   - A $\Sigma\Pi\Sigma$ formula has structure: root $+$ gate $\leftarrow$ middle $\times$ gates $\leftarrow$ bottom $+$ gates (linear forms) $\leftarrow$ leaves (variables or constants, with scalar-labeled edges). Any leaf-to-root path traverses at most $3$ edges (and at most $3$ internal gates), so its depth is at most $3$ under both edge-count and gate-layer conventions.
2. **Multilinear formula (`Definition 8.2`):** $\Phi$ is *multilinear* if the formal polynomial computed at every gate belongs to $\mathbb{F}[X]$ with individual degree at most $1$ in every variable. A formula is *syntactically multilinear* if at every $\times$ gate, the sets of variables appearing in the subformulas of distinct children are pairwise disjoint. Syntactic multilinearity strictly implies Definition 8.2 by induction on formula depth.
3. **Formula Multilinear Calculus (`fMC`, `Definition 8.3`):** Fix $\mathbb{F}$ and variables $X = \{x_1, \dots, x_N\}$ together with formal distinct barred variables $\bar{X} = \{\bar{x}_1, \dots, \bar{x}_N\}$. The *Boolean axioms of `fMC`* are $x_i + \bar{x}_i - 1$ and $x_i \cdot \bar{x}_i$ for all $1 \le i \le N$. Given a set $Q = \{Q_1, \dots, Q_m\} \subset \mathbb{F}[X, \bar{X}]$ of multilinear polynomials, an *`fMC` proof of $g$ from $Q$* is a sequence $\pi = (\Phi_1, \dots, \Phi_L)$ of multilinear formulas computing multilinear polynomials $(p_1, \dots, p_L)$ with $p_L = g$ such that each $p_j$ is either an axiom in $Q$, a Boolean axiom of `fMC`, or deduced from previous lines $p_{j_1}, p_{j_2}$ ($j_1, j_2 < j$) by:
   - **Product:** from $p_{j_1}$ deduce $q \cdot p_{j_1}$ for some $q \in \mathbb{F}[X, \bar{X}]$ such that $q \cdot p_{j_1}$ is formally multilinear. *(In our proof we only ever apply the strictly stronger single-variable restriction of `RT06` Remark after Def. 2.6: $q = v \in X \cup \bar{X}$ where $v$ does not occur in $\Phi_{j_1}$.)*
   - **Addition:** from $p_{j_1}, p_{j_2}$ deduce $\alpha \cdot p_{j_1} + \beta \cdot p_{j_2}$ for $\alpha, \beta \in \mathbb{F}$.
   An *`fMC` refutation* of $Q$ is an `fMC` proof of the constant polynomial $1$ (interpreted as $1 = 0$). Its *size* is $|\pi| := \sum_{j=1}^L |\Phi_j|$.
4. **`depth-k fMC` (`Definition 8.4`):** The restriction of `fMC` in which every formula $\Phi_j$ in $\pi$ has depth at most $k$.

### 1.2 The Clique-Coloring Contradiction $\mathrm{CLIQUE}(n, k, k')$

Fix integers $1 \le k' < k \le n$ (hence $n \ge k \ge 2$ and $k' \ge 1$). Following `Definition 6.12` of `arXiv:0708.1529v1` (`main.tex` L2594–2654), let the propositional variables be:
- Edge variables $p_{i, j}$ for $1 \le i < j \le n$ (representing an undirected edge $\{i, j\}$ in $G$; note: our proof only ever accesses $p_{i, j}$ with $i < j$, so it holds identically whether $p_{i, j}$ and $p_{j, i}$ denote the same unordered-pair variable or distinct ordered-pair variables),
- Clique variables $q_{\ell, i}$ for $\ell \in [k]$ and $i \in [n]$ ("vertex $i$ is the $\ell$-th vertex of the $k$-clique"),
- Coloring variables $r_{t, i}$ for $t \in [k']$ and $i \in [n]$ ("vertex $i$ belongs to independent set / color class $t$").

The CNF $\mathrm{CLIQUE}(n, k, k') = A(\vec{p}, \vec{q}) \land B(\vec{p}, \vec{r})$ consists of seven clause families:
- $A(\vec{p}, \vec{q})$:
  - **(i)** $\bigvee_{i=1}^n q_{\ell, i}$ for all $\ell \in [k]$,
  - **(ii)** $\neg q_{\ell, i} \vee \neg q_{\ell, j}$ for all $\ell \in [k]$ and $1 \le i < j \le n$,
  - **(iii)** $\neg q_{\ell, i} \vee \neg q_{\ell', i}$ for all $i \in [n]$ and $1 \le \ell < \ell' \le k$,
  - **(iv)** $\neg q_{\ell, i} \vee \neg q_{\ell', j} \vee p_{i, j}$ for all $\ell \neq \ell' \in [k]$ and $1 \le i < j \le n$ (and symmetrically $j < i$ with $p_{j, i}$).
- $B(\vec{p}, \vec{r})$:
  - **(v)** $\bigvee_{t=1}^{k'} r_{t, i}$ for all $i \in [n]$,
  - **(vi)** $\neg r_{t, i} \vee \neg r_{t', i}$ for all $i \in [n]$ and $1 \le t < t' \le k'$,
  - **(vii)** $\neg p_{i, j} \vee \neg r_{t, i} \vee \neg r_{t, j}$ for all $1 \le i < j \le n$ and $t \in [k']$.

We handle **both** standard algebraic CNF translations into $Q \subset \mathbb{F}[X, \bar{X}]$:
- **Encoding A (`RT06` Def. 2.5, PCR-style):** positive literal $x \mapsto \bar{x}$, negative literal $\neg x \mapsto x$, clause $\mapsto$ product of literal translations:
  $$\text{(i)}\;\prod_{i=1}^n \bar{q}_{\ell, i},\quad \text{(ii)}\;q_{\ell, i} q_{\ell, j},\quad \text{(iii)}\;q_{\ell, i} q_{\ell', i},\quad \text{(iv)}\;q_{\ell, i} q_{\ell', j} \bar{p}_{i, j},$$
  $$\text{(v)}\;\prod_{t=1}^{k'} \bar{r}_{t, i},\quad \text{(vi)}\;r_{t, i} r_{t', i},\quad \text{(vii)}\;p_{i, j} r_{t, i} r_{t, j}.$$
- **Encoding B (`PC` / `arXiv:0708.1529v1` Def. 8.5):** identical to Encoding A except positive literals translate as $x \mapsto 1 - x$, giving (i') $\prod_{i=1}^n (1 - q_{\ell, i})$, (iv') $q_{\ell, i} q_{\ell', j} (1 - p_{i, j})$, and (v') $\prod_{t=1}^{k'} (1 - r_{t, i})$.

### 1.3 Feasible Monotone Interpolation (`Definition A.1`)

From `arXiv:0708.1529v1` Appendix A (`main.tex` L4518–4606): let $A(\vec{p}, \vec{q})$ and $B(\vec{p}, \vec{r})$ be collections of formulas over pairwise disjoint variable tuples $\vec{p}, \vec{q}, \vec{r}$ with $A \land B$ unsatisfiable, such that either $A$ is monotone increasing in $\vec{p}$ (Condition 1) or $B$ is monotone decreasing in $\vec{p}$ (Condition 2). Let $\mathcal{U}_A := \{\vec{\alpha} : \exists \vec{\beta},\, A(\vec{\alpha}, \vec{\beta}) = 1\}$ and $\mathcal{V}_B := \{\vec{\alpha} : \exists \vec{\gamma},\, B(\vec{\alpha}, \vec{\gamma}) = 1\}$. A proof system $\mathcal{P}$ has the *feasible monotone interpolation property* if every $\mathcal{P}$-refutation of $A \land B$ of size $S$ implies the existence of a monotone Boolean circuit (fan-in $2$ gates $\land, \lor$) of size $\mathrm{poly}(S)$ separating $\mathcal{U}_A$ from $\mathcal{V}_B$.

In $\mathrm{CLIQUE}(n, k, k')$, $\vec{p}$ occurs only positively in $A(\vec{p}, \vec{q})$ (clause (iv)) and only negatively in $B(\vec{p}, \vec{r})$ (clause (vii)), so **both** Conditions 1 and 2 hold. Moreover, $\mathcal{U}_A$ is the set of $n$-vertex graphs containing a $k$-clique and $\mathcal{V}_B$ is the set of $k'$-colorable $n$-vertex graphs (which contains all complete $k'$-partite graphs on $n$ vertices).

---

## 2. Core Algebraic Idea: Why Depth $3$ Suffices

For each vertex $i \in [n]$, clique prefix $\ell \in \{0, 1, \dots, k\}$, and color prefix $s \in \{0, 1, \dots, k'\}$, define the vertex-local linear forms:
$$Q_i^{(\ell)} := \sum_{a=1}^\ell q_{a, i}, \qquad Q_i := Q_i^{(k)}, \qquad R_{i, s} := \sum_{t=1}^s r_{t, i}, \qquad \widetilde{Q}_i := k - \sum_{\ell=1}^k \bar{q}_{\ell, i}.$$
On any $0/1$ assignment satisfying $\mathrm{CLIQUE}(n, k, k')$, $Q_i \in \{0, 1\}$ indicates whether vertex $i$ lies in the $k$-clique (with $\sum_{i=1}^n Q_i = k$), and $R_{i, s} \in \{0, 1\}$ indicates whether vertex $i$ receives one of the first $s$ colors. The number of clique vertices colored by $\{1, \dots, s\}$ is $r_s := \sum_{i=1}^n Q_i R_{i, s}$.

A naive generating function $\prod_{i=1}^n (1 + T Q_i R_{i, s})$ has quadratic vertex factors $1 + T Q_i R_{i, s}$ (depth $2$ $\Sigma\Pi$), pushing Lagrange interpolation $\sum_u w_u \prod_i (1 + T_u Q_i R_{i, s})$ to **depth $4$** ($\Sigma\Pi\Sigma\Pi$).

Our key innovation replaces the quadratic factor $1 + T Q_i R_{i, s}$ by the **linear** bivariate vertex factor:
$$F_i^{(\ell, R)}(\mu, z) := 1 - Q_i^{(\ell)} + \mu z Q_i^{(\ell)} + (1 - \mu) z R_i,$$
and forms the vertex-factorized generating polynomial:
$$A^{(\ell, R)}(\mu, z) := \prod_{i=1}^n F_i^{(\ell, R)}(\mu, z), \qquad B_j^{(\ell, R)}(\mu, z) := \prod_{i \in [n] \setminus \{j\}} F_i^{(\ell, R)}(\mu, z),$$
where $R = (R_1, \dots, R_n)$ is any tuple in which each $R_i$ is either $R_{i, s_i}$ (for some $s_i \in \{0, \dots, k'\}$) or the constant $1$.

Evaluate $F_i^{(k, R)}(\mu, z)$ on $(Q_i, R_i) \in \{0, 1\}^2$:
- $(0, 0) \mapsto 1$,
- $(0, 1) \mapsto 1 + (1 - \mu) z$,
- $(1, 0) \mapsto \mu z$,
- $(1, 1) \mapsto z$.

Therefore, on any assignment with $Q_i, R_i \in \{0, 1\}$, $\sum_i Q_i = k$, $r = \sum_i Q_i R_i$, and $m = \sum_i (1 - Q_i) R_i$:
$$A^{(k, R)}(\mu, z) = \mu^{k - r}\, z^k\, \big(1 + (1 - \mu) z\big)^m.$$
Three structural properties make this polynomial work inside `depth-3 fMC`:
1. **Exact depth-$3$ representation:** For any fixed scalars $\mu, z \in \mathbb{F}$, each $F_i^{(\ell, R)}(\mu, z)$ is a **depth-$1$ linear form** using only variables of vertex $i$. Thus $A^{(\ell, R)}(\mu, z)$ is a syntactically multilinear **depth-$2$ $\Pi\Sigma$ formula**, and any doubly-interpolated coefficient $[\mu^a z^d] A^{(\ell, R)}(\mu, z)$ (a linear combination over $(u, v)$ of depth-$2$ products) is a syntactically multilinear **depth-$3$ $\Sigma\Pi\Sigma$ formula**.
2. **Exact decoupling of $r$ from $m$:** Every power $z^d$ for $d < k$ vanishes, and the lowest surviving coefficient $[z^k] A^{(k, R)}(\mu, z) = \mu^{k - r}$ depends **solely** on the clique-color count $r$ (the constant term of $(1 + (1 - \mu) z)^m$ is $1$, completely eliminating $m$). Thus $r \le s$ is expressed algebraically by $[\mu^a] C_s(\mu) = 0$ for all $0 \le a \le k - s - 1$, where $C_s(\mu) := [z^k] A^{(k, R^{(s)})}(\mu, z)$.
3. **Barred-variable linear projection:** To induct from color $s - 1$ to color $s$ without ever squaring $Q_m$ (which would violate multilinearity), we multiply by the formal barred linear form $\widetilde{Q}_m = k - \sum_{\ell=1}^k \bar{q}_{\ell, m}$. Because $\widetilde{Q}_m$ uses only barred variables $\bar{q}_{\ell, m}$ (disjoint from $A^{(k, R)}$) and satisfies $\widetilde{Q}_m(1 - Q_m) = 0$ and $(\widetilde{Q}_m - 1) Q_m = 0$ as depth-$2$ $\Pi\Sigma$ identities, multiplying by $\widetilde{Q}_m$ projects out the $(1 - Q_m)$ component while fixing the $Q_m$ component, cleanly isolating the single-color increment at depth $3$.

---

## 3. Complete Proof of Theorem 1

Fix integers $1 \le k' < k \le n$ and a field $\mathbb{F}$ with $|\mathbb{F}| \ge \max(n + 1, k + 2)$ (for characteristic $0$, take $z_u = u$ and $\mu_v = v + 1$). Fix $n + 1$ distinct elements $z_0, z_1, \dots, z_n \in \mathbb{F}$ and $k + 1$ distinct **nonzero** elements $\mu_0, \mu_1, \dots, \mu_k \in \mathbb{F} \setminus \{0\}$. (These exist since $|\mathbb{F}| \ge n + 1$ and $|\mathbb{F} \setminus \{0\}| = |\mathbb{F}| - 1 \ge k + 1$.)

Throughout Section 3, writing "$p = 0$" means the polynomial $p$ is derived as a line of our `depth-3 fMC` proof, represented by a syntactically multilinear $\Sigma\Pi\Sigma$ formula of depth at most $3$.

### Lemma 1 (Depth-$3$ Single-Variable Primitives & Formal Lagrange Extraction)

1. **(Single-variable `Product`, `prod_var`):** Let $\Phi = \sum_{r=1}^P c_r \prod_{h} L_{r, h}$ be a syntactically multilinear $\Sigma\Pi\Sigma$ formula (depth $\le 3$, with $P$ product gates; $P = 1$ if depth $\le 2$) computing $p$, and let $v \in X \cup \bar{X}$ be a variable not occurring in $\Phi$. One single-variable `Product` step derives $v \cdot p$ as the syntactically multilinear formula $\sum_{r=1}^P c_r (v \cdot \prod_h L_{r, h})$ of depth $\le 3$ (depth $\le 2$ if $\Phi$ is depth $\le 2$, merging $v$ directly into the single $\times$ gate) and size $\le |\Phi| + 2P$.
2. **(Linear-form multiplication, `prod_lin`):** Let $\Phi$ be as in (1) and let $L = c_0 + \sum_{w=1}^t c_w v_w$ ($t \ge 0$, $c_w \in \mathbb{F} \setminus \{0\}$) be a linear form whose variables $\{v_1, \dots, v_t\}$ do not occur in $\Phi$. Then $L \cdot p$ is derivable from $p$ using at most $2t + 2$ single-variable `Product` and `Addition` steps, with every intermediate line syntactically multilinear of depth $\le 3$ (and depth $\le 2$ at every accumulation step when $\Phi$ is depth $\le 2$ and $P = 1$!).
   *Proof:* Define partial linear forms $L^{(r)} := c_0 + \sum_{w=1}^r c_w v_w$ for $r = 0, \dots, t$. Derive $L^{(0)} \cdot p = c_0 \cdot p$ in one `Addition` step ($c_0 \cdot p + 0 \cdot p$). For $r = 1, \dots, t$: apply `prod_var` to derive $v_r \cdot p$ ($1$ step), then apply `Addition` to derive $L^{(r)} \cdot p = L^{(r-1)} \cdot p + c_r (v_r \cdot p)$, represented directly as the factored depth-$\le 3$ formula $\sum_{j=1}^P \gamma_j (L^{(r)} \cdot \prod_h L_{j, h})$ (or depth-$\le 2$ formula $L^{(r)} \cdot \Phi$ if $P = 1$ and $\Phi$ is depth $\le 2$). Since $v_1, \dots, v_r$ are disjoint from $\Phi$, every gate is syntactically multilinear. The total number of steps is at most $1 + 2t$ (or $1$ if $L = 0$), hence $\le 2t + 2$. $\square$
3. **(Vertex-product multiplication, `mul_by_F_prod`):** If a depth-$\le 2$ syntactically multilinear formula $\Phi$ computing $p$ contains no variables from vertex subset $I \subseteq [n]$, then applying `prod_lin` sequentially for $i \in I$ with $F_i^{(\ell, R)}(\mu, z_u)$ derives $p \cdot \prod_{i \in I} F_i^{(\ell, R)}(\mu, z_u)$ as a single syntactically multilinear depth-$\le 2$ $\Pi\Sigma$ formula in at most $|I| \cdot (2(k + k') + 2) \le 2n(k + k' + 1)$ steps.
4. **(Balanced binary-tree summation, `sum_lines`):** Given $M \ge 1$ already-derived depth-$\le 3$ $\Sigma\Pi\Sigma$ lines $(p_0, \dots, p_{M-1})$ and scalars $(w_0, \dots, w_{M-1}) \in \mathbb{F}^M$, pairing adjacent weighted lines in a balanced binary tree derives $\sum_{r=0}^{M-1} w_r p_r$ in at most $M$ `Addition` steps (at most $M + 1$ if a final canonical depth-$\le 3$ rewrite is appended), with every intermediate line being a depth-$\le 3$ $\Sigma\Pi\Sigma$ formula whose number of $\Pi$-gates is at most the sum of the numbers of $\Pi$-gates of its constituent leaves.
5. **(Exact formal Lagrange extraction):** For distinct points $t_0, \dots, t_D \in \mathbb{F}$, define the Lagrange basis polynomials
   $$\Lambda_u(T) := \prod_{\substack{0 \le v \le D \\ v \neq u}} \frac{T - t_v}{t_u - t_v} = \sum_{d=0}^D w_{d, u}\, T^d \in \mathbb{F}[T].$$
   Then for **any** polynomial $P(\vec{x}; T) \in (\mathbb{F}[X, \bar{X}])[T]$ of degree at most $D$ in $T$, Lagrange interpolation gives the **exact formal polynomial identity** in $\mathbb{F}[X, \bar{X}]$:
   $$[T^d] P(\vec{x}; T) = \sum_{u=0}^D w_{d, u}\, P(\vec{x}; t_u) \qquad \forall d \in \{0, 1, \dots, D\}.$$
   We denote the resulting weights for $z_0, \dots, z_n$ by $w^{(z)}_{d, u}$ ($0 \le d, u \le n$) and for $\mu_0, \dots, \mu_k$ by $w^{(\mu)}_{a, v}$ ($0 \le a, v \le k$). Note that for any fixed prefix $\Gamma$ of depth-$\le 1$ factors disjoint from vertices $I \subseteq [n]$ and any univariate scalar polynomial $h(z) \in \mathbb{F}[z]$ with $\deg_z(h) + |I| \le n$,
   $$[z^d]\!\left(\Gamma \cdot h(z) \prod_{i \in I} F_i^{(\ell, R)}(\mu, z)\right) = \sum_{u=0}^n w^{(z)}_{d, u}\, h(z_u)\, \Gamma \prod_{i \in I} F_i^{(\ell, R)}(\mu, z_u)$$
   is a syntactically multilinear depth-$3$ $\Sigma\Pi\Sigma$ formula with at most $n + 1$ product gates.

---

### Lemma 2 (Preprocessing of Local, Pairwise, and Barred-Variable Identities)

From the axioms of $\mathrm{CLIQUE}(n, k, k')$ (under either Encoding A or Encoding B) and the Boolean axioms of `fMC`, the following depth-$\le 2$ identities are derivable in `depth-3 fMC`:

- **(2a)** $\sum_{i=1}^n q_{\ell, i} - 1 = 0$ for all $\ell \in [k]$.
- **(2b)** $\sum_{t=1}^{k'} r_{t, i} - 1 = 0$ for all $i \in [n]$.
- **(2c)** $Q_a Q_m r_{s, a} r_{s, m} = 0$ for all $1 \le a < m \le n$ and all $s \in [k']$.
- **(2d)** $\widetilde{Q}_m (1 - Q_m) = 0$ and $(\widetilde{Q}_m - 1) Q_m = 0$ for all $m \in [n]$.
- **(2e)** $q_{\ell, j} Q_j^{(\ell - 1)} = 0$ for all $j \in [n], \ell \in \{2, \dots, k\}$, and $r_{s, m} R_{m, s - 1} = 0$ for all $m \in [n], s \in \{2, \dots, k'\}$.

*Proof.*
- **(2a):** Under Encoding A, start from axiom (i) $\prod_{i=1}^n \bar{q}_{\ell, i} = 0$. For $m = 1, \dots, n$, multiply the Boolean axiom $q_{\ell, m} + \bar{q}_{\ell, m} - 1 = 0$ via `prod_lin` / `prod_var` by $\prod_{i=1}^{m-1} (1 - q_{\ell, i}) \prod_{i=m+1}^n \bar{q}_{\ell, i}$ (disjoint variables, depth $2$) and subtract from the current product; after $n$ steps this derives $\prod_{i=1}^n (1 - q_{\ell, i}) = 0$. (Under Encoding B, $\prod_{i=1}^n (1 - q_{\ell, i}) = 0$ is already axiom (i').) Next, for $m = 1, \dots, n$, let $P_m := \prod_{i=1}^m (1 - q_{\ell, i})$ and $S_m := 1 - \sum_{i=1}^m q_{\ell, i}$. For $m = 1$, $P_1 - S_1 = 0$ identically (derived as $0 \cdot \Phi_0$). For $m = 2, \dots, n$, use `prod_lin` to multiply $P_{m-1} - S_{m-1} = 0$ (depth $\le 3$, two product gates) by the disjoint linear form $(1 - q_{\ell, m})$, and add $\sum_{i=1}^{m-1} q_{\ell, i} q_{\ell, m} = 0$ (axioms (ii)) via `sum_lines`. The exact formal identity
  $$(1 - q_{\ell, m})(P_{m-1} - S_{m-1}) + \sum_{i=1}^{m-1} q_{\ell, i} q_{\ell, m} = P_m - (1 - q_{\ell, m})\!\left(1 - \sum_{i=1}^{m-1} q_{\ell, i}\right) + \sum_{i=1}^{m-1} q_{\ell, i} q_{\ell, m} = P_m - S_m$$
  derives $P_m - S_m = 0$. Finally, subtracting $P_n = 0$ from $P_n - S_n = 0$ yields $-S_n = \sum_{i=1}^n q_{\ell, i} - 1 = 0$.
- **(2b):** Identical to (2a), replacing $\{q_{\ell, 1}, \dots, q_{\ell, n}\}$, (i), (ii) by $\{r_{1, i}, \dots, r_{k', i}\}$, (v), (vi).
- **(2c):** Fix $1 \le a < m \le n$ and $s \in [k']$. For every pair $(\ell, \ell') \in [k]^2$:
  - If $\ell = \ell'$: apply `prod_var` twice to axiom (ii) $q_{\ell, a} q_{\ell, m} = 0$ with $r_{s, a}$ and $r_{s, m}$ to get $q_{\ell, a} q_{\ell, m} r_{s, a} r_{s, m} = 0$.
  - If $\ell \neq \ell'$: multiply axiom (vii) $p_{a, m} r_{s, a} r_{s, m} = 0$ by $q_{\ell, a}, q_{\ell', m}$ to get $p_{a, m} q_{\ell, a} q_{\ell', m} r_{s, a} r_{s, m} = 0$. Under Encoding A, multiply axiom (iv) $q_{\ell, a} q_{\ell', m} \bar{p}_{a, m} = 0$ by $r_{s, a}, r_{s, m}$, multiply the Boolean axiom $p_{a, m} + \bar{p}_{a, m} - 1 = 0$ by $q_{\ell, a}, q_{\ell', m}, r_{s, a}, r_{s, m}$, and combine:
    $$q_{\ell, a} q_{\ell', m} \bar{p}_{a, m} r_{s, a} r_{s, m} + p_{a, m} q_{\ell, a} q_{\ell', m} r_{s, a} r_{s, m} - (p_{a, m} + \bar{p}_{a, m} - 1) q_{\ell, a} q_{\ell', m} r_{s, a} r_{s, m} = q_{\ell, a} q_{\ell', m} r_{s, a} r_{s, m} = 0.$$
    (Under Encoding B, simply add axiom (iv') $q_{\ell, a} q_{\ell', m}(1 - p_{a, m}) r_{s, a} r_{s, m}$ to $p_{a, m} q_{\ell, a} q_{\ell', m} r_{s, a} r_{s, m}$.)
  Summing over all $(\ell, \ell') \in [k]^2$ via `sum_lines` and rewriting in the depth-$2$ $\Pi\Sigma$ form $(\sum_{\ell=1}^k q_{\ell, a})(\sum_{\ell'=1}^k q_{\ell', m}) r_{s, a} r_{s, m}$ yields $Q_a Q_m r_{s, a} r_{s, m} = 0$.
- **(2d):** Fix $m \in [n]$. First, summing the negated Boolean axioms $-(q_{\ell, m} + \bar{q}_{\ell, m} - 1) = 0$ over $\ell \in [k]$ gives the depth-$1$ line
  $$\widetilde{Q}_m - Q_m = k - \sum_{\ell=1}^k \bar{q}_{\ell, m} - \sum_{\ell=1}^k q_{\ell, m} = 0.$$
  Second, expand $\widetilde{Q}_m (1 - Q_m)$ as the exact formal polynomial identity:
  $$\widetilde{Q}_m (1 - Q_m) = \sum_{\ell=1}^k (1 - \bar{q}_{\ell, m}) - \sum_{\ell=1}^k (1 - \bar{q}_{\ell, m}) q_{\ell, m} - \sum_{\ell \neq \ell'} (1 - \bar{q}_{\ell, m}) q_{\ell', m}$$
  $$= -\sum_{\ell=1}^k (q_{\ell, m} + \bar{q}_{\ell, m} - 1) + \sum_{\ell=1}^k q_{\ell, m} \bar{q}_{\ell, m} + \sum_{\ell \neq \ell'} (q_{\ell, m} + \bar{q}_{\ell, m} - 1) q_{\ell', m} - \sum_{\ell \neq \ell'} q_{\ell, m} q_{\ell', m}.$$
  Every term on the right-hand side is either a Boolean axiom ($q_{\ell, m} + \bar{q}_{\ell, m} - 1$ or $q_{\ell, m} \bar{q}_{\ell, m}$), a single-variable `Product` of a Boolean axiom by the disjoint variable $q_{\ell', m}$ ($\ell' \neq \ell$), or axiom (iii) ($q_{\ell, m} q_{\ell', m}$). Summing via `sum_lines` and rewriting in the syntactically multilinear depth-$2$ $\Pi\Sigma$ form $\widetilde{Q}_m \cdot (1 - Q_m)$ derives $\widetilde{Q}_m (1 - Q_m) = 0$. Finally, one `Addition` step gives
  $$-\widetilde{Q}_m (1 - Q_m) + (\widetilde{Q}_m - Q_m) = (\widetilde{Q}_m - 1) Q_m = 0,$$
  also represented as a syntactically multilinear depth-$2$ $\Pi\Sigma$ formula (since $\widetilde{Q}_m - 1$ uses only barred variables $\bar{q}_{\ell, m}$ and $Q_m$ uses only unbarred variables $q_{\ell, m}$).
- **(2e):** Sum axioms (iii) $q_{\ell, j} q_{a, j} = 0$ over $a = 1, \dots, \ell - 1$ (resp. axioms (vi) $r_{s, m} r_{t, m} = 0$ over $t = 1, \dots, s - 1$) via `sum_lines` and rewrite in the depth-$2$ $\Pi\Sigma$ form $q_{\ell, j} Q_j^{(\ell - 1)}$ (resp. $r_{s, m} R_{m, s - 1}$). $\square$

---

### Lemma 3 (Vanishing of Low $z$-Degrees and Constant-$1$ Normalization)

Let $R = (R_1, \dots, R_n)$ be any tuple where each $R_i$ is either $R_{i, s_i}$ ($0 \le s_i \le k'$) or the constant $1$, and let $\mu \in \mathbb{F}$ be any scalar. Then in `depth-3 fMC` we can derive:
$$[z^d] A^{(k, R)}(\mu, z) = 0 \qquad \forall d \in \{0, 1, \dots, k - 1\}. \tag{3.1}$$
**Bonus Clause (Normalization at $R = \mathbf{1} := (1, \dots, 1)$ and $\mu = 0$):** When $R = \mathbf{1}$ and $\mu = 0$ (so $F_i^{(\ell, \mathbf{1})}(0, z) = 1 - Q_i^{(\ell)} + z$), we simultaneously derive:
$$[z^k] A^{(k, \mathbf{1})}(0, z) - 1 = [z^k] \prod_{i=1}^n (1 - Q_i + z) - 1 = 0. \tag{3.2}$$

*Proof.* We prove by induction on $\ell = 0, 1, \dots, k$ that $[z^d] A^{(\ell, R)}(\mu, z) = 0$ for all $0 \le d \le \ell - 1$ (and, in the bonus case, also $[z^\ell] A^{(\ell, \mathbf{1})}(0, z) - 1 = 0$).

- **Base case $\ell = 0$:** The range $0 \le d \le -1$ is empty. In the bonus case, $A^{(0, \mathbf{1})}(0, z) = (1 + z)^n$, so $[z^0] A^{(0, \mathbf{1})}(0, z) - 1 = 1 - 1 = 0$ is formally the zero polynomial (derived in one step as $0 \cdot \Phi_0$).

- **Inductive step ($\ell - 1 \to \ell$, for $1 \le \ell \le k$):** Assume $[z^d] A^{(\ell - 1, R)}(\mu, z) = 0$ has been derived for all $0 \le d \le \ell - 2$ (and in the bonus case, also $[z^{\ell - 1}] A^{(\ell - 1, \mathbf{1})}(0, z) - 1 = 0$). Note that none of the variables $\{q_{\ell, 1}, \dots, q_{\ell, n}\}$ occur anywhere in $A^{(\ell - 1, R)}(\mu, z)$ or $B_j^{(\ell - 1, R)}(\mu, z)$.

  **Precomputation of vertex-$\ell$ error terms:** If $\ell \ge 2$, for each $j \in [n]$ and each $u \in \{0, \dots, n\}$, apply `mul_by_F_prod` to the depth-$2$ identity $q_{\ell, j} Q_j^{(\ell - 1)} = 0$ (Lemma 2e, which uses only vertex $j$) over $I = [n] \setminus \{j\}$ and scale by $(\mu z_u - 1)$ to obtain the depth-$2$ line:
  $$E_{\ell, j}(z_u) := (\mu z_u - 1)\, q_{\ell, j} Q_j^{(\ell - 1)}\, B_j^{(\ell - 1, R)}(\mu, z_u) = 0.$$
  (For $\ell = 1$, $Q_j^{(0)} = 0$, so $E_{1, j}(z_u) = 0$ identically.) Because $\deg_z((\mu z - 1) B_j^{(\ell - 1, R)}(\mu, z)) \le 1 + (n - 1) = n$, Lagrange extraction over $z_0, \dots, z_n$ is exact.

  **Step 3.1 (Vertex-$j$ extraction):** For each $j \in [n]$, we derive
  $$[z^d]\!\left(q_{\ell, j} B_j^{(\ell - 1, R)}(\mu, z)\right) = 0 \qquad \forall d \in \{0, 1, \dots, \ell - 2\}$$
  by inner induction on $d$ (and, in the bonus case, also $[z^{\ell - 1}](q_{\ell, j} B_j^{(\ell - 1, \mathbf{1})}(0, z)) - q_{\ell, j} = 0$ at $d = \ell - 1$).
  Observe the exact formal polynomial identity at vertex $j$:
  $$q_{\ell, j} F_j^{(\ell - 1, R)}(\mu, z) = q_{\ell, j}\big(1 + (1 - \mu) z R_j\big) + (\mu z - 1)\, q_{\ell, j} Q_j^{(\ell - 1)}.$$
  Multiplying by $B_j^{(\ell - 1, R)}(\mu, z)$ and taking $[z^d]$ yields the formal identity:
  $$q_{\ell, j}\cdot [z^d] A^{(\ell - 1, R)}(\mu, z) - \sum_{u=0}^n w^{(z)}_{d, u} E_{\ell, j}(z_u) - (1 - \mu) R_j \cdot [z^{d - 1}]\!\left(q_{\ell, j} B_j^{(\ell - 1, R)}(\mu, z)\right) = [z^d]\!\left(q_{\ell, j} B_j^{(\ell - 1, R)}(\mu, z)\right)$$
  (with $[z^{-1}] \equiv 0$). Each term on the left is derived at depth $\le 3$:
  - $q_{\ell, j} \cdot [z^d] A^{(\ell - 1, R)}(\mu, z) = 0$ via `prod_var` from the outer IH (or in the bonus case at $d = \ell - 1$, $q_{\ell, j} \cdot ([z^{\ell - 1}] A^{(\ell - 1, \mathbf{1})} - 1) = 0$),
  - $\sum_{u=0}^n w^{(z)}_{d, u} E_{\ell, j}(z_u) = 0$ via `sum_lines`,
  - for $d \ge 1$, $(1 - \mu) R_j \cdot [z^{d - 1}](q_{\ell, j} B_j^{(\ell - 1, R)}(\mu, z)) = 0$ via `prod_lin` (or scalar multiplication when $R_j = 1$) from the inner IH at $d - 1$, valid because $R_j$ uses only $r$-variables of vertex $j$, which do not occur in $q_{\ell, j} B_j^{(\ell - 1, R)}$.
  Combining via `Addition` and rewriting to the canonical Lagrange depth-$3$ formula gives $[z^d](q_{\ell, j} B_j^{(\ell - 1, R)}(\mu, z)) = 0$ (and in the bonus case at $d = \ell - 1$, $[z^{\ell - 1}](q_{\ell, j} B_j^{(\ell - 1, \mathbf{1})}(0, z)) - q_{\ell, j} = 0$).

  **Step 3.2 ($z_u$-level recurrence and degree-$d$ extraction):** Fix any $u \in \{0, \dots, n\}$ and write $z = z_u$. Observe that $F_i^{(\ell, R)}(\mu, z) = F_i^{(\ell - 1, R)}(\mu, z) + (\mu z - 1) q_{\ell, i}$. Define the hybrids $H_i^{(m)} := F_i^{(\ell, R)}(\mu, z)$ for $i \le m$ and $H_i^{(m)} := F_i^{(\ell - 1, R)}(\mu, z)$ for $i > m$ ($0 \le m \le n$). For each $m \in [n]$, expanding $\prod_{i=1}^n H_i^{(m)} - \prod_{i=1}^n H_i^{(m - 1)} = (\mu z - 1) q_{\ell, m} \prod_{i < m} F_i^{(\ell, R)} \prod_{i > m} F_i^{(\ell - 1, R)}$ and telescoping the prefix $i < m$ back from $\ell$ to $\ell - 1$ yields the exact formal identity:
  $$\prod_{i=1}^n H_i^{(m)} - \prod_{i=1}^n H_i^{(m - 1)} - (\mu z - 1) q_{\ell, m} B_m^{(\ell - 1, R)}(\mu, z) = (\mu z - 1)^2 \sum_{a=1}^{m-1} (q_{\ell, a} q_{\ell, m}) \prod_{i < a} F_i^{(\ell, R)}(\mu, z) \prod_{\substack{i > a \\ i \neq m}} F_i^{(\ell - 1, R)}(\mu, z).$$
  Each summand on the right is derived as a single depth-$2$ $\Pi\Sigma$ line by applying `mul_by_F_prod` to axiom (ii) $q_{\ell, a} q_{\ell, m} = 0$ (whose variables $\{q_{\ell, a}, q_{\ell, m}\}$ are disjoint from vertices $[n] \setminus \{a, m\}$) and scaling by $(\mu z - 1)^2$. Summing over $a = 1, \dots, m - 1$ via `sum_lines` and rewriting to the $3$-product-gate LHS derives the $m$-th telescope step at depth $3$.

  Next, apply `mul_by_F_prod` to Lemma 2a ($\sum_{j=1}^n q_{\ell, j} - 1 = 0$, disjoint from $A^{(\ell - 1, R)}$) to derive the depth-$2$ line
  $$\left(\sum_{j=1}^n q_{\ell, j} - 1\right) A^{(\ell - 1, R)}(\mu, z) = 0.$$
  Now combine: sum the $n$ telescope steps over $m = 1, \dots, n$, subtract $(\sum_{j=1}^n q_{\ell, j} - 1) A^{(\ell - 1, R)}(\mu, z) = 0$, and add $\sum_{j=1}^n E_{\ell, j}(z) = 0$ via `sum_lines`. The telescoping $H^{(m)}$ terms collapse to $A^{(\ell, R)}(\mu, z) - A^{(\ell - 1, R)}(\mu, z)$, the $-A^{(\ell - 1, R)}(\mu, z)$ cancels, and for each $j \in [n]$ the coefficient of $q_{\ell, j} B_j^{(\ell - 1, R)}(\mu, z)$ simplifies identically:
  $$-\big(F_j^{(\ell - 1, R)}(\mu, z) + (\mu z - 1)\big) + (\mu z - 1) Q_j^{(\ell - 1)} = -z\big(\mu + (1 - \mu) R_j\big).$$
  Hence, rewriting in the $(n + 1)$-product-gate depth-$3$ form yields, for every $u \in \{0, \dots, n\}$:
  $$R_\ell(z_u) := A^{(\ell, R)}(\mu, z_u) - z_u \sum_{j=1}^n q_{\ell, j}\big(\mu + (1 - \mu) R_j\big) B_j^{(\ell - 1, R)}(\mu, z_u) = 0. \tag{3.3}$$
  Notice that every term of $R_\ell(z)$ has $z$-degree at most $n$ (since $z \cdot B_j^{(\ell - 1, R)}(\mu, z)$ has degree $1 + (n - 1) = n$). Therefore, for each $d \in \{0, 1, \dots, \ell - 1\}$, summing $\sum_{u=0}^n w^{(z)}_{d, u} R_\ell(z_u)$ yields:
  $$[z^d] A^{(\ell, R)}(\mu, z) - \sum_{j=1}^n \big(\mu + (1 - \mu) R_j\big)\cdot [z^{d - 1}]\!\left(q_{\ell, j} B_j^{(\ell - 1, R)}(\mu, z)\right) = 0.$$
  - For $d = 0$, the sum over $j$ is empty, directly giving $[z^0] A^{(\ell, R)}(\mu, z) = 0$.
  - For $1 \le d \le \ell - 1$, multiply each Step 3.1 line $[z^{d - 1}](q_{\ell, j} B_j^{(\ell - 1, R)}) = 0$ by the disjoint linear form $\mu + (1 - \mu) R_j$ via `prod_lin` (or scalar $1$ when $R_j = 1$) and add all $n$ terms together with $\sum_{u=0}^n w^{(z)}_{d, u} R_\ell(z_u) = 0$ via `sum_lines`, deriving $[z^d] A^{(\ell, R)}(\mu, z) = 0$.
  - In the bonus case ($R = \mathbf{1}, \mu = 0$, where $\mu + (1 - \mu) R_j = 1$) at $d = \ell$: combine $\sum_{u=0}^n w^{(z)}_{\ell, u} R_\ell(z_u) = 0$, the $n$ Step 3.1 lines $[z^{\ell - 1}](q_{\ell, j} B_j^{(\ell - 1, \mathbf{1})}(0, z)) - q_{\ell, j} = 0$, and Lemma 2a ($\sum_{j=1}^n q_{\ell, j} - 1 = 0$) via `sum_lines` to derive $[z^\ell] A^{(\ell, \mathbf{1})}(0, z) - 1 = 0$.

  This completes the induction on $\ell$. $\square$

---

### Lemma 4 (Vertex Splitting and Barred-Variable Projection at $\mu \neq 0$)

Fix $s \in \{1, \dots, k'\}$, a vertex $m \in [n]$, a nonzero scalar $\mu \in \mathbb{F} \setminus \{0\}$, and a color-prefix tuple $R = (R_1, \dots, R_n)$ such that $R_m = R_{m, s - 1}$ (crucially, the variable $r_{s, m}$ does **not** appear anywhere in $A^{(k, R)}(\mu, z)$). Define:
$$M_d := [z^d]\!\left(Q_m r_{s, m} B_m^{(k, R)}(\mu, z)\right), \qquad P_d := [z^d]\!\left((1 - Q_m) r_{s, m} B_m^{(k, R)}(\mu, z)\right).$$
Then from Lemma 2 and Lemma 3 applied to $(R, \mu)$, we can derive in `depth-3 fMC`:
1. $M_{k - 2} = 0$ and $P_{k - 1} = 0$ (note $k \ge 2 \implies k - 2 \ge 0$), and
2. (Projection Equation (B))
   $$\widetilde{Q}_m r_{s, m} \cdot [z^k] A^{(k, R)}(\mu, z) - \mu \cdot M_{k - 1} = 0. \tag{4.1}$$

*Proof.* At vertex $m$, $F_m^{(k, R)}(\mu, z) = (1 - Q_m) + \mu z Q_m + (1 - \mu) z R_{m, s - 1}$. Because $r_{s, m}$ and $\{\bar{q}_{\ell, m}\}_{\ell=1}^k$ do not appear in $A^{(k, R)}(\mu, z)$ or $B_m^{(k, R)}(\mu, z)$, every product below is syntactically multilinear.

First, precompute for each $u \in \{0, \dots, n\}$ the depth-$2$ error lines by applying `prod_var` ($r_{s, m}$) and `mul_by_F_prod` over $[n] \setminus \{m\}$ to Lemma 2d and Lemma 2e:
- $E^{(1)}_u := \widetilde{Q}_m (1 - Q_m) r_{s, m} B_m^{(k, R)}(\mu, z_u) = 0$,
- $E^{(2)}_u := (\widetilde{Q}_m - 1) Q_m r_{s, m} B_m^{(k, R)}(\mu, z_u) = 0$,
- for $s \ge 2$: $E^{(3)}_u := (1 - \mu) z_u \cdot r_{s, m} R_{m, s - 1} B_m^{(k, R)}(\mu, z_u) = 0$, and $E^{(4)}_u := (1 - \mu) z_u \cdot \widetilde{Q}_m r_{s, m} R_{m, s - 1} B_m^{(k, R)}(\mu, z_u) = 0$ (all $0$ identically for $s = 1$).
Notice all $z$-degrees are $\le 1 + (n - 1) = n$, so Lagrange extraction over $z_0, \dots, z_n$ is exact.

**Part 1 ($M_{k - 2} = 0$ and $P_{k - 1} = 0$):**
By Lemma 3 at $d = k - 1$, we have $[z^{k - 1}] A^{(k, R)}(\mu, z) = 0$. Multiply by the disjoint variable $r_{s, m}$ via `prod_var` and subtract $\sum_{u=0}^n w^{(z)}_{k - 1, u} E^{(3)}_u = 0$: since $r_{s, m} F_m^{(k, R)}(\mu, z) - (1 - \mu) z r_{s, m} R_{m, s - 1} = r_{s, m}(1 - Q_m) + \mu z r_{s, m} Q_m$, this derives
$$P_{k - 1} + \mu \cdot M_{k - 2} = 0. \tag{4.2}$$
Next, multiply (4.2) by the disjoint barred linear form $\widetilde{Q}_m$ via `prod_lin`, and subtract $\sum_{u=0}^n w^{(z)}_{k - 1, u} E^{(1)}_u = 0$ and $\mu \sum_{u=0}^n w^{(z)}_{k - 2, u} E^{(2)}_u = 0$ via `sum_lines`. The exact formal cancellations
$$\widetilde{Q}_m P_{k - 1} - [z^{k - 1}]\!\left(\widetilde{Q}_m(1 - Q_m) r_{s, m} B_m^{(k, R)}\right) = 0,$$
$$\mu \widetilde{Q}_m M_{k - 2} - \mu [z^{k - 2}]\!\left((\widetilde{Q}_m - 1) Q_m r_{s, m} B_m^{(k, R)}\right) = \mu M_{k - 2}$$
leave $\mu \cdot M_{k - 2} = 0$. Since $\mu \neq 0$, scaling by $\mu^{-1} \in \mathbb{F}$ via one `Addition` step yields $M_{k - 2} = 0$ (rewritten in its canonical $(n + 1)$-gate Lagrange depth-$3$ formula). Finally, subtracting $\mu \cdot M_{k - 2} = 0$ from (4.2) gives $P_{k - 1} = 0$.

**Part 2 (Projection Equation (B)):**
Observe the exact formal identity at vertex $m$:
$$\widetilde{Q}_m r_{s, m} F_m^{(k, R)}(\mu, z) - \mu z Q_m r_{s, m} = \widetilde{Q}_m(1 - Q_m) r_{s, m} + \mu z (\widetilde{Q}_m - 1) Q_m r_{s, m} + (1 - \mu) z \widetilde{Q}_m r_{s, m} R_{m, s - 1}.$$
Multiplying by $B_m^{(k, R)}(\mu, z)$ and taking $[z^k]$ shows that combining $\sum_{u=0}^n w^{(z)}_{k, u} E^{(1)}_u = 0$, $\mu \sum_{u=0}^n w^{(z)}_{k - 1, u} E^{(2)}_u = 0$, and $\sum_{u=0}^n w^{(z)}_{k, u} E^{(4)}_u = 0$ via `sum_lines` directly yields (4.1), represented canonically with $2(n + 1)$ product gates at depth $3$. $\square$

---

### Lemma 5 (Color-Count Induction)

For $s \in \{0, 1, \dots, k'\}$, let $R^{(s)} := (R_{1, s}, \dots, R_{n, s})$ and define
$$C_s(\mu) := [z^k] A^{(k, R^{(s)})}(\mu, z).$$
In `depth-3 fMC`, we can derive:
$$[\mu^a] C_s(\mu) = 0 \qquad \forall s \in \{0, 1, \dots, k'\},\quad \forall a \in \{0, 1, \dots, k - s - 1\}. \tag{5.1}$$

*Proof.* First observe a critical degree bound: in every factor $F_i^{(k, R)}(\mu, z) = (1 - Q_i) + z(\mu Q_i + (1 - \mu) R_i)$, the parameter $\mu$ appears **only** multiplied by $z$. Consequently, for any $R$:
$$\deg_\mu\!\left([z^d] A^{(k, R)}(\mu, z)\right) \le d, \qquad \deg_\mu\!\left([z^d] B_m^{(k, R)}(\mu, z)\right) \le d.$$
In particular, $\deg_\mu(C_s(\mu)) \le k$, $\deg_\mu(M_{k - 1}^{(s - 1, m)}(\mu)) \le k - 1$ (where $M_{k - 1}^{(s - 1, m)}(\mu) := [z^{k - 1}](Q_m r_{s, m} B_m^{(k, R^{(s - 1)})}(\mu, z))$), and hence both $(1 - \mu) M_{k - 1}^{(s - 1, m)}(\mu)$ and $\mu M_{k - 1}^{(s - 1, m)}(\mu)$ have $\mu$-degree at most $k$. Therefore, Lagrange extraction over the $k + 1$ nonzero points $\mu_0, \dots, \mu_k$ is exact for every polynomial in this lemma.

We now induct on $s = 0, 1, \dots, k'$:

- **Base case $s = 0$:** Since $R_{i, 0} = 0$, $F_i^{(k, R^{(0)})}(\mu, z) = (1 - Q_i) + \mu z Q_i$. In the formal expansion of $A^{(k, R^{(0)})}(\mu, z) = \prod_{i=1}^n ((1 - Q_i) + \mu z Q_i)$, every power of $z$ carries the exact same power of $\mu$, so $C_0(\mu) = \mu^k \cdot [z^k] \prod_{i=1}^n (1 - Q_i + z Q_i)$. Thus for every $a \in \{0, 1, \dots, k - 1\}$, $[\mu^a] C_0(\mu)$ is identically the formal zero polynomial $0 \in \mathbb{F}[X, \bar{X}]$ (derived as $0 \cdot \Phi_0$).

- **Inductive step ($s - 1 \to s$, for $1 \le s \le k'$):** Assume $[\mu^b] C_{s - 1}(\mu) = 0$ has been derived for all $b \in \{0, 1, \dots, k - s\}$. Note that $r_{s, 1}, \dots, r_{s, n}$ do not occur in $C_{s - 1}(\mu)$.

  **Step 5.1 (Outer and inner telescopes at each $\mu = \mu_v$, $0 \le v \le k$):**
  Fix $v \in \{0, \dots, k\}$ and write $\mu = \mu_v \neq 0$. For $0 \le m \le n$, define the hybrid color-prefix tuple $W^{(m)} = (W^{(m)}_1, \dots, W^{(m)}_n)$ by $W^{(m)}_i := R_{i, s}$ for $i \le m$ and $W^{(m)}_i := R_{i, s - 1}$ for $i > m$. Thus $W^{(0)} = R^{(s - 1)}$ and $W^{(n)} = R^{(s)}$.

  For each $m \in [n]$, apply Lemma 4 to $(R^{(s - 1)}, m, s, \mu)$ to obtain Equation (B):
  $$B_{s, m}(\mu) := \widetilde{Q}_m r_{s, m} C_{s - 1}(\mu) - \mu M_{k - 1}^{(s - 1, m)}(\mu) = 0. \tag{5.2}$$
  Now consider the $m$-th outer transition from $W^{(m - 1)}$ to $W^{(m)}$ ($1 \le m \le n$). Since $W^{(m)}_i = W^{(m - 1)}_i$ for $i \neq m$ and $F_m^{(k, W^{(m)})}(\mu, z) - F_m^{(k, W^{(m - 1)})}(\mu, z) = (1 - \mu) z r_{s, m}$, splitting $r_{s, m} = (1 - Q_m) r_{s, m} + Q_m r_{s, m}$ gives the formal identity:
  $$[z^k] A^{(k, W^{(m)})}(\mu, z) - [z^k] A^{(k, W^{(m - 1)})}(\mu, z) = (1 - \mu) P_{k - 1}^{(W^{(m - 1)}, m)}(\mu) + (1 - \mu) M_{k - 1}^{(W^{(m - 1)}, m)}(\mu). \tag{5.3}$$
  By Lemma 4 applied to $(W^{(m - 1)}, m, s, \mu)$ (valid since $W^{(m - 1)}_m = R_{m, s - 1}$ has no $r_{s, m}$), we have $P_{k - 1}^{(W^{(m - 1)}, m)}(\mu) = 0$.

  To equate $M_{k - 1}^{(W^{(m - 1)}, m)}(\mu)$ with $M_{k - 1}^{(s - 1, m)}(\mu) = M_{k - 1}^{(W^{(0)}, m)}(\mu)$, run the **inner telescope** over $a = 1, \dots, m - 1$:
  - Note that for $1 \le a < m$, the hybrid $W^{(a - 1)}$ has $W^{(a - 1)}_m = R_{m, s - 1}$ AND $W^{(a - 1)}_a = R_{a, s - 1}$, so **neither $r_{s, m}$ nor $r_{s, a}$** appears in $A^{(k, W^{(a - 1)})}(\mu, z)$!
  - By Lemma 4 applied to $(W^{(a - 1)}, m, s, \mu)$ (reusing the cached Lemma 3 call for $(W^{(a - 1)}, \mu)$!), we derive:
    $$M_{k - 2}^{(W^{(a - 1)}, m)}(\mu) = [z^{k - 2}]\!\left(Q_m r_{s, m} B_m^{(k, W^{(a - 1)})}(\mu, z)\right) = 0.$$
  - Multiply this line by the disjoint variable $r_{s, a}$ via `prod_var`, obtaining:
    $$[z^{k - 2}]\!\left(Q_m r_{s, m} r_{s, a} F_a^{(k, W^{(a - 1)})}(\mu, z) \prod_{i \in [n] \setminus \{a, m\}} F_i^{(k, W^{(a - 1)})}(\mu, z)\right) = 0.$$
  - Expand the vertex-$a$ factor:
    $$Q_m r_{s, m} r_{s, a} F_a^{(k, W^{(a - 1)})}(\mu, z) = Q_m r_{s, m} r_{s, a} + (\mu z - 1)(Q_a Q_m r_{s, a} r_{s, m}) + (1 - \mu) z Q_m r_{s, m} (r_{s, a} R_{a, s - 1}).$$
  - By Lemma 2c ($Q_a Q_m r_{s, a} r_{s, m} = 0$, depth $2$) and Lemma 2e ($r_{s, a} R_{a, s - 1} = 0$, depth $2$, multiplied by $r_{s, m}$ and $Q_m$ via `prod_var` and `prod_lin`), applying `mul_by_F_prod` over $I = [n] \setminus \{a, m\}$ (z-degree $\le 1 + (n - 2) = n - 1 \le n$) and Lagrange-extracting $[z^{k - 2}]$ derives both error terms as $0$. Subtracting them leaves:
    $$D_{m, a}(\mu) := [z^{k - 2}]\!\left(Q_m r_{s, m} r_{s, a} \prod_{i \in [n] \setminus \{a, m\}} F_i^{(k, W^{(a - 1)})}(\mu, z)\right) = 0.$$
  - Observe that $(1 - \mu) D_{m, a}(\mu) = M_{k - 1}^{(W^{(a)}, m)}(\mu) - M_{k - 1}^{(W^{(a - 1)}, m)}(\mu)$ identically!
  Combining $(1 - \mu) P_{k - 1}^{(W^{(m - 1)}, m)}(\mu) = 0$ and $(1 - \mu)^2 D_{m, a}(\mu) = 0$ ($1 \le a \le m - 1$) via `sum_lines` cancels the inner telescope and yields, from (5.3):
  $$[z^k] A^{(k, W^{(m)})}(\mu, z) - [z^k] A^{(k, W^{(m - 1)})}(\mu, z) - (1 - \mu) M_{k - 1}^{(s - 1, m)}(\mu) = 0.$$
  Summing this over $m = 1, \dots, n$ via `sum_lines` collapses the outer telescope and derives **Equation (A)** at $\mu = \mu_v$:
  $$E_s(\mu_v) := C_s(\mu_v) - C_{s - 1}(\mu_v) - (1 - \mu_v) \sum_{m=1}^n M_{k - 1}^{(s - 1, m)}(\mu_v) = 0. \tag{5.4}$$

  **Step 5.2 ($\mu$-Lagrange extraction of $[\mu^a] M_{k - 1}^{(s - 1, m)} = 0$ and $[\mu^a] C_s = 0$):**
  For every $m \in [n]$ and every $a \in \{0, 1, \dots, k - s - 1\}$, set $b := a + 1 \in \{1, \dots, k - s\}$:
  1. Combine (5.2) over $v = 0, \dots, k$ with weights $w^{(\mu)}_{b, v}$ via `sum_lines`. Since $\deg_\mu(C_{s - 1}) \le k$ and $\deg_\mu(\mu M_{k - 1}^{(s - 1, m)}) \le k$, this gives the exact formal identity:
     $$\widetilde{Q}_m r_{s, m} \cdot [\mu^b] C_{s - 1}(\mu) - [\mu^a] M_{k - 1}^{(s - 1, m)}(\mu) = 0.$$
  2. From the induction hypothesis $[\mu^b] C_{s - 1}(\mu) = 0$ (whose variables are disjoint from $r_{s, m}$ and $\{\bar{q}_{\ell, m}\}$), apply `prod_var` ($r_{s, m}$) and `prod_lin` ($\widetilde{Q}_m$) to derive $\widetilde{Q}_m r_{s, m} \cdot [\mu^b] C_{s - 1}(\mu) = 0$.
  3. Subtracting the two lines yields $[\mu^a] M_{k - 1}^{(s - 1, m)}(\mu) = 0$ (rewritten canonically with $(k + 1)(n + 1)$ product gates at depth $3$).

  Finally, for every $a \in \{0, 1, \dots, k - s - 1\}$, take the linear combination $\sum_{v=0}^k w^{(\mu)}_{a, v} E_s(\mu_v) = 0$ of (5.4), yielding:
  $$[\mu^a] C_s(\mu) - [\mu^a] C_{s - 1}(\mu) - \sum_{m=1}^n \Big([\mu^a] M_{k - 1}^{(s - 1, m)}(\mu) - [\mu^{a - 1}] M_{k - 1}^{(s - 1, m)}(\mu)\Big) = 0$$
  (with $[\mu^{-1}] \equiv 0$). Adding $[\mu^a] C_{s - 1}(\mu) = 0$ (IH, since $a \le k - s - 1 < k - s$), adding $[\mu^a] M_{k - 1}^{(s - 1, m)}(\mu) = 0$, and subtracting $[\mu^{a - 1}] M_{k - 1}^{(s - 1, m)}(\mu) = 0$ (for $a \ge 1$) across $m \in [n]$ via `sum_lines` derives $[\mu^a] C_s(\mu) = 0$, rewritten canonically with $(k + 1)(n + 1)$ product gates at depth $3$.

  This completes the induction on $s$. $\square$

---

### Proof of Theorem 1 (Final Contradiction $1 = 0$)

Since $k' < k$, we have $k - k' - 1 \ge 0$, so Lemma 5 at $s = k'$ and $a = 0$ yields:
$$[\mu^0] C_{k'}(\mu) = 0.$$
Because $\deg_\mu(C_{k'}(\mu)) \le k$, the constant term $[\mu^0] C_{k'}(\mu)$ equals $C_{k'}(0) = [z^k] A^{(k, R^{(k')})}(0, z)$ as an **exact formal polynomial identity** in $\mathbb{F}[X, \bar{X}]$. Thus one `Addition` rewrite ($1 \cdot p + 0 \cdot p$) represents this line in the canonical $(n + 1)$-product-gate depth-$3$ formula for $[z^k] \prod_{i=1}^n (1 - Q_i + z R_{i, k'}) = 0$.

Now telescope $R_{m, k'}$ to $1$ for $m = 1, \dots, n$: let $H^{(m)}_i := 1$ for $i \le m$ and $H^{(m)}_i := R_{i, k'}$ for $i > m$. At step $m$, applying `mul_by_F_prod` over $[n] \setminus \{m\}$ to Lemma 2b ($R_{m, k'} - 1 = 0$, disjoint from vertices $[n] \setminus \{m\}$) and Lagrange-extracting $[z^k]$ (with extra factor $z$, total $z$-degree $1 + (n - 1) = n$) derives
$$[z^k] A^{(k, H^{(m - 1)})}(0, z) - [z^k] A^{(k, H^{(m)})}(0, z) = [z^k]\!\left(z (R_{m, k'} - 1) B_m^{(k, H^{(m - 1)})}(0, z)\right) = 0.$$
Subtracting these $n$ lines sequentially from $[z^k] A^{(k, H^{(0)})}(0, z) = 0$ yields
$$[z^k] A^{(k, \mathbf{1})}(0, z) = [z^k] \prod_{i=1}^n (1 - Q_i + z) = 0.$$
On the other hand, the Bonus Clause (3.2) of Lemma 3 yields $[z^k] \prod_{i=1}^n (1 - Q_i + z) - 1 = 0$. One final `Addition` step subtracts the latter from the former, deriving the constant polynomial $1$ (`1 = 0`).

Every line in the proof is a syntactically multilinear $\Sigma\Pi\Sigma$ formula of depth at most $3$, derived using only axioms of $\mathrm{CLIQUE}(n, k, k')$, Boolean axioms of `fMC`, single-variable `Product`, and `Addition`. $\square$

---

## 4. Explicit Non-Asymptotic Complexity Bounds

We now verify the explicit closed-form bounds stated in Theorem 1 for all integers $1 \le k' < k \le n$ (hence $n \ge k \ge 2$, $k' \ge 1$, and $k + k' + 1 \le 2n$).

### 4.1 Maximum Single-Line Formula Size $S_{\max}$

1. **Single $\Pi\Sigma$-gate bound $B$:** Every depth-$1$ factor $F_i^{(\ell, R)}(\mu, z)$ has at most $1 + k + k'$ leaves plus $1$ `+` gate, hence size $\le k + k' + 2$. Inspecting every depth-$\le 2$ product gate in Lemmas 2–5:
   - In Lemma 3 (`eq2_u`): $(\sum_{j=1}^n q_{\ell, j} - 1) \prod_{i=1}^n F_i$ has size $\le 1 + (n + 2) + n(k + k' + 2) = n(k + k' + 3) + 3$.
   - In Lemma 4 (`E^{(1)}_u`, `E^{(2)}_u`, `E^{(4)}_u`): at most $3$ prefix factors of total size $\le (k + 2) + (k + 2) + 1 = 2k + 5$ and $n - 1$ factors $F_i$, giving size $\le 1 + (2k + 5) + (n - 1)(k + k' + 2) \le n(k + k' + 2) + k + 4$.
   - In Lemma 5 (`c_prev_qtr`): $\widetilde{Q}_m \cdot r_{s, m} \cdot \prod_{i=1}^n F_i$ has size $\le 1 + (k + 2) + 1 + n(k + k' + 2) = n(k + k' + 2) + k + 4$.
   - In Lemma 5 (`Inner` & `Inner_vi`): $4$ prefix factors of total size $\le 2k + 4$ and $n - 2$ factors $F_i$, giving size $\le n(k + k' + 2) + 1$.
   - In Lemma 2 (`2a`–`2e`): size $\le \max(3n + 1, 2k + 2, 9)$.
   All cases are bounded by:
   $$B := n(k + k' + 3) + 2k + 3.$$
   Since $k + k' \le 2n - 1$, $k \le n$, and $n \ge 2$, we have $B \le n(2n + 2) + 2n + 3 = 2n^2 + 4n + 3 \le 5n^2$ (at $n = 2$: $8 + 8 + 3 = 19 \le 20$).

2. **Maximum number of $\Pi$-gates $G_{\max}$ per line:** Checking every `sum_lines` / `Addition` / `prod_lin` line across Lemmas 2–5:
   - Lemma 2: at most $\max(n + 1, 2k^2) \le 2n^2$.
   - Lemma 3 Step 3.1: at most $3(n + 1)$; Step 3.2 `a_terms`: at most $n - 1$; `comb_terms`: at most $4n + 1$; `[z^d]` extraction (`comb_list`): at most $(n + 1)^2 + n(n + 2) + 1 = 2(n + 1)^2$.
   - Lemma 4: at most $4(n + 1)$.
   - Lemma 5: `inner_diffs`: at most $3(n + 1)$; `comb_m_terms` and `step_m_eqs`: at most $3n(n + 1)$; `M_coeff`: at most $3(k + 1)(n + 1)$; `C_coeff` (`comb_Ca`, combining $k + 1$ lines of $E_s(\mu_v)$ each having $(n + 2)(n + 1)$ gates, one $C_{s - 1}$ line of $(k + 1)(n + 1)$ gates, and at most $2n$ lines of $M_{\text{coeff}}$ each having $(k + 1)(n + 1)$ gates):
     $$(k + 1)(n + 2)(n + 1) + (2n + 1)(k + 1)(n + 1) = 3(k + 1)(n + 1)^2.$$
   - Final contradiction: at most $2(n + 1)$.
   Hence $G_{\max} \le 3(k + 1)(n + 1)^2$, and every single formula in $\pi$ has size at most
   $$S_{\max} \le 1 + 3(k + 1)(n + 1)^2 B \le 1 + 3 \cdot \frac{3}{2} n \cdot \frac{9}{4} n^2 \cdot 5n^2 = 1 + \frac{405}{8} n^5 \le 51\, n^5$$
   (using $k + 1 \le \frac{3}{2} n$, $(n + 1)^2 \le \frac{9}{4} n^2$ for $n \ge 2$, and $1 \le \frac{3}{8} \cdot 2^5 = 12$).

### 4.2 Total Line Count $L$ and Proof Size $|\pi|$

Let $T_F := 2n(k + k' + 1)$ bound the lines emitted by one `mul_by_F_prod` call (Lemma 1(3)). Note $n \ge 2$, $k \ge 2$, $k' \ge 1$, $k + k' + 1 \ge 4$, and $T_F \ge 16$.

1. **Axioms + Lemma 2:**
   - Initial & Boolean axioms: $2(\binom{n}{2} + nk + nk') + k + k\binom{n}{2} + n\binom{k}{2} + 4\binom{n}{2}\binom{k}{2} + n + n\binom{k'}{2} + \binom{n}{2} k' \le 3n^2 k^2 + 3n^2$.
   - Lemma 2(2a): each of the $k$ rows uses at most $\sum_{m=0}^{n-1}(2m + n) = 2n^2 - n$ lines for Encoding A conversion (since `prod_lin` on the single-variable form $1 - q_{\ell, i}$ emits at most $3$ lines) plus $2 + \sum_{m=1}^{n-1}(m + 4) = \frac{1}{2}n^2 + \frac{7}{2}n - 2$ lines for $P_m - S_m$, totaling $\frac{5}{2}n^2 + \frac{5}{2}n - 2 \le 4n^2$ per row ($\le 4n^2 k$ total).
   - Lemma 2(2b): identically at most $4k'^2 + 2$ per vertex ($\le 4n k'^2 + 2n$ total; valid at $k' = 1$ since $3 \le 6$).
   - Lemma 2(2e): at most $n k^2 + n k'^2$ lines.
   - Lemma 2(2c): for each of the $k' \binom{n}{2}$ triples, $k$ equal-row pairs ($2$ lines each) + $k(k-1)$ unequal-row pairs ($\le 10$ lines each) + `sum_lines` ($\le k^2 + 1$ lines) $\le 11 k^2 + 1 \le 12 k^2$ lines per triple ($\le 6 n^2 k^2 k'$ total).
   - Lemma 2(2d): per vertex, `qt_minus_q` ($\le k + 1$) + $k(k-1)$ `prod_var` + `sum_lines` ($\le 2k^2 + 1$) + $1 \le 3k^2 + k + 3 \le 5k^2$ ($\le 5n k^2$ total).
   - Combined Axioms + Lemma 2 subtotal: $\le 10 n^2 k^2 k' + 12 n^2 k$.

2. **Lemma 3 (one call to `prove_lemma3`):** For each $\ell \in [k]$:
   - `err_qQ`: $\le n(n + 1)(T_F + 1)$ lines.
   - Step 3.1: $\le nk(n + 2k' + 8)$ lines.
   - Step 3.2 `rel_by_u`: $\le (n + 1)\big[(\frac{n(n-1)}{2} + 1) T_F + n^2 + 2n + 2\big]$ lines.
   - `[z^d]` extraction: $\le (k + 1) n (2k' + 4) + 3(k + 1)$ lines.
   Group the $T_F$-terms using $\frac{n(n-1)}{2} + n + 1 \le \frac{3}{2} n^2$ and $n + 1 \le \frac{3}{2} n$ (both valid for all $n \ge 2$): their sum is at most $\frac{9}{4} n^3 T_F = \frac{9}{2} n^4 (k + k' + 1)$. Group the non-$T_F$ terms using $k \le n$, $k' \le n - 1$, $n \ge 2$, $k + k' + 1 \ge 4$, and $2k' + 4 \le 3(k + k' + 1)$:
   $$n(n+1) + nk(n + 2k' + 8) + (n+1)(n^2 + 2n + 2) + (k+1)n(2k'+4) + 3(k+1) \le \frac{159}{64} n^4(k + k' + 1) < \frac{7}{2} n^4(k + k' + 1).$$
   Adding both halves gives at most $8 n^4 (k + k' + 1)$ lines per $\ell$, hence at most $8 n^4 k (k + k' + 1)$ lines per call.
   Crucially, across the entire proof, `prove_lemma3` is cached by $(R, \mu)$ and invoked **only** for the $n$ hybrids $W^{(0)}, \dots, W^{(n - 1)}$ at each $(s, v) \in [k'] \times \{0, \dots, k\}$ (every inner-telescope $U^{(a)} = W^{(a)}$ hits the cache!) plus one bonus call at $(\mathbf{1}, 0)$ — at most $n(k + 1) k' + 1 \le \frac{3}{2} n k k' + 1$ calls total!
   - Subtotal from all Lemma 3 calls: $\le 12 n^5 k^2 k' (k + k' + 1) + 8 n^4 k (k + k' + 1)$.

3. **Lemma 4 (excluding cached Lemma 3):** Invoked for $(s, v) \in [k'] \times \{0, \dots, k\}$ and $0 \le a \le m < n$ ($\frac{n(n+1)}{2} (k + 1) k' \le \frac{9}{8} n^2 k k'$ calls). Each call emits at most $(n + 1)(4 T_F + 2) + 6n + 4k + 30 \le 12 n^2 (k + k' + 1) + 12n + 32 \le 16 n^2 (k + k' + 1)$ lines (using $12n + 32 \le 4 n^2(k + k' + 1)$ for all $n \ge 2, k + k' + 1 \ge 4$):
   - Subtotal: $\le \frac{9}{8} \cdot 16\, n^4 k k'(k + k' + 1) = 18\, n^4 k k' (k + k' + 1)$.

4. **Lemma 5 (inner telescope + outer sums + `M_coeff`, `C_coeff`) + Final Contradiction:**
   - Inner telescope ($k'(k + 1)\binom{n}{2} \le \frac{3}{4} n^2 k k'$ iterations, each emitting $\le 2(n + 1) T_F + 2n + 2k + 11 \le 6 n^2(k + k' + 1) + 4n + 11 \le 8 n^2(k + k' + 1)$ lines): $\le 6\, n^4 k k' (k + k' + 1)$.
   - Outer sums (`step_m`, `eqA`), `M_coeff`, `C_coeff`, and base case $s = 0$: $\le \frac{9}{4} n^2 k k' + \frac{9}{4} n k k' + 6 n k^2 k' + 5 n k k' + k \le 12 n^2 k^2 k'$.
   - Final contradiction: $\le 1 + n((n + 1) T_F + n + 4) + 1 \le 3 n^3(k + k' + 1) + n^2 + 4n + 2 \le 4 n^3 (k + k' + 1)$.

Summing all four parts (using $nk \ge 4$, $nkk' \ge 4$, $n^2 k^2 k' \ge 16$, $n^3(k + k' + 1) \ge 32$):
$$L \le 12 n^5 k^2 k'(k + k' + 1) + 24 n^4 k k'(k + k' + 1) + 8 n^4 k(k + k' + 1) + 4 n^3(k + k' + 1) + 22 n^2 k^2 k' + 12 n^2 k$$
$$\le (12 + 6 + 2 + 1 + 2)\, n^5 k^2 k'(k + k' + 1) = 23\, n^5 k^2 k'(k + k' + 1) < 40\, n^5 k^2 k'(k + k' + 1) \le 80\, n^9,$$
and therefore
$$|\pi| = \sum_{j=1}^L |\Phi_j| \le L \cdot S_{\max} \le 80\, n^9 \cdot 51\, n^5 = 4{,}080\, n^{14}. \qquad \square$$

---

## 5. Proofs of Corollaries 1 and 2

### Proof of Corollary 1 (Failure of Feasible Monotone Interpolation)

Recall Alon–Boppana (`AB87`, quoted verbatim as `Theorem 7.2` of `arXiv:0708.1529v1`, `main.tex` L3350–3356):
> *Let $k, k'$ be integers such that $3 \le k' < k$ and $k\sqrt{k'} \le n / (8 \log n)$. Then every monotone Boolean circuit that computes a clique separator function $Q^n_{k, k'}$ (outputting $1$ on every $k$-clique and $0$ on every complete $k'$-partite graph) requires size at least*
> $$\frac{1}{8}\left(\frac{n}{4 k \sqrt{k'} \log n}\right)^{(\sqrt{k'} + 1)/2}.$$

For every integer $n \ge 2^{16}$, define:
$$k(n) := \left\lfloor \left(\frac{n}{16 \log_2 n}\right)^{2/3} \right\rfloor, \qquad k'(n) := k(n) - 1.$$
Verify all hypotheses (noting $\ln n < \log_2 n$, so every inequality below holds under **both** base-$2$ and natural logarithms):
1. At $n = 2^{16}$, $n / (16 \log_2 n) = 2^{16} / 256 = 256$, so $k(2^{16}) = \lfloor 256^{2/3} \rfloor = 40 \ge 4$. Since $x \mapsto x / (16 \log_2 x)$ is strictly increasing for $x \ge 3$, we have $4 \le k(n) \le n$ and $3 \le k'(n) < k(n) \le n$ for all $n \ge 2^{16}$.
2. $k \sqrt{k'} < k^{3/2} \le \frac{n}{16 \log_2 n} < \frac{n}{8 \log_2 n} < \frac{n}{8 \ln n}$.
3. Consequently, the base of the Alon–Boppana bound satisfies $\frac{n}{4 k \sqrt{k'} \log n} \ge 4$ (for both $\log_2$ and $\ln$). Hence every monotone Boolean circuit separating $\mathcal{U}_A$ ($k$-cliques) from $\mathcal{V}_B$ ($k'$-colorable graphs, which contains every complete $k'$-partite graph) has size at least
   $$M(n) \ge \frac{1}{8} \cdot 4^{(\sqrt{k'} + 1)/2} = \frac{1}{4} \cdot 2^{\sqrt{k'(n)}} = 2^{\Omega((n / \log n)^{1/3})}.$$

On the other hand, for any field $\mathbb{F}$ of characteristic $0$ (or any field family with $|\mathbb{F}_n| \ge n + 2$), Theorem 1 produces a `depth-3 fMC` refutation (hence also a `depth-d fMC` refutation for every $d \ge 3$, and an unrestricted `fMC` refutation) of $\mathrm{CLIQUE}(n, k(n), k'(n))$ of size $S(n) \le 4{,}080\, n^{14}$. Since for every fixed polynomial $q(S) = O(S^c)$ we have $q(S(n)) = n^{O(c)} = o(2^{\Omega((n / \log n)^{1/3})})$, no monotone Boolean circuit of size polynomial in $S(n)$ separates $\mathcal{U}_A$ from $\mathcal{V}_B$. Therefore `depth-3 fMC`, `depth-d fMC` ($d \ge 3$), and `fMC` do **not** possess the feasible monotone interpolation property (`Definition A.1`). $\square$

*Remark on Field Size:* Over a **fixed finite field** $\mathbb{F}_q$ (with $q$ constant independent of $n$), Theorem 1 applies only while $n \le q - 2$, because the bivariate Lagrange extraction requires $n + 1$ distinct $z$-points and $k + 1$ distinct nonzero $\mu$-points. Over every field of characteristic $0$ — the explicit setting of `arXiv:0708.1529v1` (§1.2 L842–843, §8.2 L3664–3665) — and over any field family with $|\mathbb{F}_n| \ge n + 2$, Theorem 1 and Corollary 1 hold unconditionally for all $n$.

### Proof of Corollary 2 (Exponential Separation `depth-3 fMC` $\gg$ $R^0(\mathrm{lin})$)

By `Corollary 8.9` of `arXiv:0708.1529v1` (`main.tex` L4091–4115), `depth-3 fMC` over any field of characteristic $0$ polynomially simulates $R^0(\mathrm{lin})$. Conversely, for any integer $k$ satisfying $\frac{1}{2} \cdot \frac{n}{8 \log n} \le k\sqrt{k} \le \frac{n}{8 \log n}$ and $k' = k - 1$ (which exists for all sufficiently large $n$ and satisfies $3 \le k' < k \le n$), `Corollary 7.6` of `arXiv:0708.1529v1` (`main.tex` L3407–3413) proves that every $R^0(\mathrm{lin})$ refutation of $\mathrm{CLIQUE}(n, k, k')$ has size at least $2^{\Omega(n^\varepsilon)}$ for every $\varepsilon < 1/3$, whereas Theorem 1 gives a `depth-3 fMC` refutation of the exact same CNF of size at most $4{,}080\, n^{14}$. Thus `depth-3 fMC` is exponentially stronger than $R^0(\mathrm{lin})$. $\square$

---

## 6. Mechanical Verification Summary (`verify.py`)

The self-contained pure-stdlib Python verifier [`verify.py`](verify.py) (zero floats, zero complex numbers, zero `ast.Div` `/`, exact `Fraction` and modular integer arithmetic, `-W error`-clean) implements both the explicit proof generator and a completely independent from-scratch verifier enforcing `Definitions 8.1–8.4` and the strict single-variable `Product` rule across seven suites:

1. **Suite 1 (Self-AST audit):** Pure stdlib imports only; $0$ floats, $0$ complex, $0$ `ast.Div`, $0$ negative exponents.
2. **Suite 2 (Exact symbolic $\mathbb{Q}$, Encoding A `bar`):** Full canonical monomial expansion in $\mathbb{Q}[X, \bar{X}]$ checking every line and inference rule on `CLIQUE(2,2,1)`, `CLIQUE(3,2,1)`, `CLIQUE(3,3,1)` ($k - k' = 2$), `CLIQUE(3,3,2)`, and `CLIQUE(4,2,1)`.
3. **Suite 3 (Exact symbolic $\mathbb{Q}$, Encoding B `1-x`):** Full canonical monomial expansion on `CLIQUE(2,2,1)`, `CLIQUE(3,2,1)`, and `CLIQUE(3,3,2)`.
4. **Suite 4 (Exact symbolic tight finite fields $\mathbb{F}_p$):** Full canonical monomial expansion in $\mathbb{F}_p[X, \bar{X}]$ on `CLIQUE(2,2,1)/F_5`, `CLIQUE(3,2,1)/F_5`, `CLIQUE(3,3,1)/F_5` (exact tight boundary $p = 5$, $k - k' = 2$), `CLIQUE(3,3,2)/F_5` (exact tight boundary $p = 5 = \max(3+1, 3+2)$), and `CLIQUE(4,3,2)/F_5` (exact tight boundary $p = 5 = \max(4+1, 3+2)$).
5. **Suite 5 (Larger structural + exact symbolic axiom check + exact deterministic multi-point evaluation & closed-form bounds):** Verifies `CLIQUE(4,3,2)/Q`, `CLIQUE(4,4,2)/F_7`, and `CLIQUE(5,3,2)/F_7` against depth $\le 3$, syntactic multilinearity, exact symbolic axiom membership, exact point identities, and the explicit closed-form bounds $L, S_{\max}, |\pi|$ of Section 4.
6. **Suite 6 (Exact integer Alon–Boppana separation):** Exact integer verification of Corollary 1's exponential gap at $n = 2^{24}, 2^{36}, 2^{48}, 2^{60}$.
7. **Suite 7 (Adversarial negative & satisfiability tests):** Confirms rejection of depth-$4$, non-multilinear $\times$, overlapping single-variable `Product`, wrong `Addition` coefficient, smuggled axiom `1`, and incomplete proofs, and verifies satisfiability of `CLIQUE(3,2,2)`.
