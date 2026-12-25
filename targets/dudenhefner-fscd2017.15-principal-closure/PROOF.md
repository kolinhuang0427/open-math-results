# Proof: Principal Closure for Arbitrary Simple Types

We prove the conjecture stated by Dudenhefner and Rehof in *FSCD 2017* (LIPIcs Vol. 84, Article 15, Section 6, p. 15:13), generalizing Lemma 41 and Lemma 42 from Problem 2 to **all** simple types $\tau$, and also note a linear-overhead variant using $\rho_i \to a \to a$.

All definitions and results referenced by number (Definitions 6, 15, 19, 23, 29; Lemmas 16, 25; Theorem 32) are from `LIPIcs.FSCD.2017.15`.

## 1. Setup and Construction

Let $\tau$ be any simple type over the denumerable set of type atoms $\mathcal{A}$. Unfolding top-level arrows, write uniquely
$$\tau = \sigma_1 \to \dots \to \sigma_n \to a$$
with $n \ge 0$, $a \in \mathcal{A}$, and simple types $\sigma_1, \dots, \sigma_n$. (Recall $\to$ is right-associative.)

Let $S := \mathrm{ran}(\tau) = \{\rho_1, \dots, \rho_m\}$ be an enumeration of all distinct subformulae of $\tau$ (including $\tau$, every $\sigma_s$, every intermediate tail, and every atom occurring in $\tau$). Since $a$ is a subformula of $\tau$, fix $k \in \{1, \dots, m\}$ such that $\rho_k = a$.

Note that $S$ is closed under taking subformulae. Consequently, for every $i \in \{1, \dots, m\}$, unfolding top-level arrows writes
$$\rho_i = \alpha_{i,1} \to \dots \to \alpha_{i,r_i} \to a_{t(i)}$$
uniquely with $r_i \ge 0$, $a_{t(i)} = \rho_{t(i)} \in \mathcal{A}$ for a unique index $t(i) \in \{1, \dots, m\}$, and $\alpha_{i,u} = \rho_{p(i,u)}$ for a unique index $p(i,u) \in \{1, \dots, m\}$ for each $u \in \{1, \dots, r_i\}$. (When $r_i = 0$, $\rho_i = \rho_{t(i)} \in \mathcal{A}$ and $t(i) = i$.)

For each $s \in \{1, \dots, n\}$, since $\sigma_s \in S$, let $q(s) \in \{1, \dots, m\}$ be the unique index with $\sigma_s = \rho_{q(s)}$.

Define the **principal closure** $\tau^*$ by
$$\tau^* := ((\rho_1 \to \dots \to \rho_m \to a) \to a \to a) \to \tau_{\mathrm{aux}} \to (a \to a) \to \sigma_1 \to \dots \to \sigma_n \to a,$$
where $\tau_{\mathrm{aux}}$ consists of the $m^2$ argument types $\rho_i \to \rho_j \to \rho_j$ ordered lexicographically by $(i, j) \in \{1, \dots, m\}^2$:
$$\tau_{\mathrm{aux}} \to \psi := (\rho_1 \to \rho_1 \to \rho_1) \to (\rho_1 \to \rho_2 \to \rho_2) \to \dots \to (\rho_m \to \rho_m \to \rho_m) \to \psi.$$
Clearly $|\tau^*| = O(m^2 \max_i |\rho_i| + |\tau|) = O(|\tau|^3)$ is polynomial in $|\tau|$.

*(Remark: The exact same proof applies if $S = \{\rho_1, \dots, \rho_m\}$ is any finite set of simple types closed under subformulae and containing $\{\sigma_1, \dots, \sigma_n, a\}$; in particular $\mathrm{ran}(\tau)$ works with no extra elements.)*

### Paths in $\tau^*$

Using paths $\pi \in \{1, 2\}^*$ as in Section 4 (`(α -> β)(1π) = α(π)`, `(α -> β)(2π) = β(π)`), label the distinguished argument paths in $\tau^*$ as follows:
- $\pi_z := 1$, so $\tau^*(\pi_z) = (\rho_1 \to \dots \to \rho_m \to a) \to a \to a$.
  - For each $i \in \{1, \dots, m\}$, set $\bar{\pi}_i := 112^{i-1}1$, so $\tau^*(\bar{\pi}_i) = \rho_i$.
  - Also $\tau^*(\pi_z 1 2^m) = \tau^*(\pi_z 21) = \tau^*(\pi_z 22) = a$.
- For each $(i, j) \in \{1, \dots, m\}^2$, let $\mathrm{idx}(i, j) := (i - 1)m + (j - 1) \in \{0, \dots, m^2 - 1\}$, and set $\pi_i^j := 2^{1 + \mathrm{idx}(i, j)}1$, so $\tau^*(\pi_i^j) = \rho_i \to \rho_j \to \rho_j$.
  - Note $\tau^*(\pi_i^j 1) = \rho_i$, $\tau^*(\pi_i^j 21) = \rho_j$, and $\tau^*(\pi_i^j 22) = \rho_j$.
- $\pi_x := 2^{1 + m^2}1$, so $\tau^*(\pi_x) = a \to a$ (with $\tau^*(\pi_x 1) = \tau^*(\pi_x 2) = a$).
- For each $s \in \{1, \dots, n\}$, set $\hat{\pi}_s := 2^{1 + m^2 + 1 + (s - 1)}1$, so $\tau^*(\hat{\pi}_s) = \sigma_s$.
- $\pi_{\mathrm{ret}} := 2^{1 + m^2 + 1 + n}$, so $\tau^*(\pi_{\mathrm{ret}}) = a$.

Note that for any simple type $\rho$, let $\mathrm{atom}(\rho) := \{\gamma \in \mathrm{dom}(\rho) : \rho(\gamma) \in \mathcal{A}\}$ be the set of all leaf (atomic) paths in $\rho$. For any path $\pi \in \mathrm{dom}(\tau^*)$ with $\tau^*(\pi) = \rho$, the atomic paths of $\tau^*$ lying strictly or weakly under $\pi$ are precisely $\{\pi \cdot \gamma : \gamma \in \mathrm{atom}(\rho)\}$.

## 2. Main Theorem

**Theorem (Principal Closure).** For every simple type $\tau$:
1. If $\tau^*$ is inhabited (in particular, if $\tau^*$ has a normal principal inhabitant), then $\tau$ is inhabited.
2. If $\tau$ is inhabited, then $\tau^*$ has a normal principal inhabitant $M^* \in \mathrm{Long}(\tau^*)$.
3. Moreover, the size of $\tau^*$ is polynomial in $|\tau|$ (and in the linear variant $\tau^*_{\mathrm{lin}}$ of Section 5, $|\tau^*_{\mathrm{lin}}| = O(m|\tau|)$).

Notice that when $\tau = a$ ($n = 0$), $\tau$ is uninhabited, so by (1) $\tau^*$ is also uninhabited and hence not principally inhabited; thus the equivalence holds for every simple type $\tau$ without restriction.

## 3. Proof of (1): Inhabitation of $\tau^*$ Implies Inhabitation of $\tau$

Define the closed $\lambda$-terms
$$Z := \lambda f.\lambda u.u, \qquad K^* := \lambda u.\lambda v.v, \qquad I := \lambda u.u.$$
In the simply typed $\lambda$-calculus:
- $\vdash Z : (\rho_1 \to \dots \to \rho_m \to a) \to a \to a$,
- $\vdash K^* : \rho_i \to \rho_j \to \rho_j$ for every $(i, j) \in \{1, \dots, m\}^2$,
- $\vdash I : a \to a$.

Therefore, if $\vdash M : \tau^*$, then by $1 + m^2 + 1$ applications of $(\to E)$,
$$\vdash M\, Z\, \underbrace{K^* \cdots K^*}_{m^2}\, I : \sigma_1 \to \dots \to \sigma_n \to a = \tau.$$
Thus $\tau$ is inhabited. $\square$

## 4. Proof of (2): Inhabitation of $\tau$ Implies Principal Inhabitation of $\tau^*$

Assume $\tau$ is inhabited. By standard $\beta$-normalization and $\eta$-expansion in the simply typed $\lambda$-calculus (Definition 6; Hindley 2008), there exists a closed $\eta$-long $\beta$-normal term $N' = \lambda w_1 \dots \lambda w_n.\, N \in \mathrm{Long}(\tau)$ whose body $N$ has a derivation using only $(\to I)$ and $(\to LE)$ showing
$$\{w_1 : \sigma_1, \dots, w_n : \sigma_n\} \vdash N : a.$$
(Since $\tau$ is inhabited and no type atom $a$ is inhabited in the empty context, we necessarily have $n \ge 1$.)

### Step 1: $\tau^*$ satisfies property $(\ast)$ (Definition 29)

We must show that for every $\pi \in \mathrm{dom}(\tau^*)$, if $\tau^*(\pi 2) = b \in \mathcal{A}$ then $(\pi 2, \pi 2) \in R_{\tau^*}$ — equivalently, every type atom $b$ occurring in $\tau^*$ occurs at least twice in $\tau^*$.

Every atom $b$ occurring in $\tau^*$ occurs in $\tau$, so $b = \rho_r$ for some $r \in \{1, \dots, m\}$. Then $\tau^*(\bar{\pi}_r) = b$ and $\tau^*(\pi_r^r 1) = b$ with $\bar{\pi}_r \neq \pi_r^r 1$ (since $\bar{\pi}_r$ starts with `1` and $\pi_r^r 1$ starts with `2`). Therefore $(\bar{\pi}_r, \pi_r^r 1) \in R_{\tau^*}$, and by reflexivity/symmetry/transitivity closure every occurrence $\pi'$ of $b$ in $\tau^*$ satisfies $(\pi', \pi') \in R_{\tau^*}$. Hence $\tau^*$ satisfies $(\ast)$.

### Step 2: The $\eta$-expanding copy combinator

We define by structural recursion on a simple type $\rho$ a $\beta$-normal $\lambda$-term $\mathrm{copy}_\rho(u, \pi_u, \pi)$, parameterized by a term variable $u$ and two paths $\pi_u, \pi \in \mathrm{dom}(\tau^*)$ such that $\tau^*(\pi_u) = \tau^*(\pi) = \rho$:

- Write $\rho = \beta_1 \to \dots \to \beta_r \to b$ with $r \ge 0$ and $b \in \mathcal{A}$.
- If $r = 0$ (so $\rho = b \in \mathcal{A}$), set $\mathrm{copy}_\rho(u, \pi_u, \pi) := u$.
- If $r \ge 1$, pick fresh term variables $v_1, \dots, v_r$ and set
  $$\mathrm{copy}_\rho(u, \pi_u, \pi) := \lambda v_1 \dots \lambda v_r.\; u\; \mathrm{copy}_{\beta_1}(v_1, \pi 1, \pi_u 1)\; \mathrm{copy}_{\beta_2}(v_2, \pi 21, \pi_u 21)\; \cdots\; \mathrm{copy}_{\beta_r}(v_r, \pi 2^{r-1}1, \pi_u 2^{r-1}1).$$

**Lemma A (Copy Lemma).** Let $R$ be an equivalence relation on $\mathrm{dom}(\tau^*)$, let $\Delta$ be a path environment containing $(u : \pi_u)$, and let $\pi \in \mathrm{dom}(\tau^*)$ satisfy $\tau^*(\pi_u) = \tau^*(\pi) = \rho$. Then $\Delta \vdash_R \mathrm{copy}_\rho(u, \pi_u, \pi) : \pi$ is derivable (with the exact same head-variable structure as $(\to I)$/$(\to LE)$) if and only if
$$\forall \gamma \in \mathrm{atom}(\rho),\quad (\pi_u \cdot \gamma,\, \pi \cdot \gamma) \in R.$$

*Proof of Lemma A.* By structural induction on $\rho = \beta_1 \to \dots \to \beta_r \to b$.
- **Base case ($r = 0$):** $\mathrm{atom}(\rho) = \{\varepsilon\}$. The unique rule applicable to $u$ at path $\pi$ with $(u : \pi_u) \in \Delta$ is $(\to RE)$ with $0$ arguments, whose sole side condition is $(\pi_u, \pi) \in R$.
- **Inductive step ($r \ge 1$):** The unique derivation of $\Delta \vdash_R \mathrm{copy}_\rho(u, \pi_u, \pi) : \pi$ begins with $r$ applications of $(\to RI)$, producing the environment $\Delta' := \Delta, v_1 : \pi 1, v_2 : \pi 21, \dots, v_r : \pi 2^{r-1}1$ and target path $\pi 2^r$. Next, the unique rule applicable to the head application $u\, E_1 \cdots E_r$ is $(\to RE)$ on $(u : \pi_u) \in \Delta'$, which holds if and only if:
  1. $(\pi_u 2^r, \pi 2^r) \in R$, and
  2. for each $s \in \{1, \dots, r\}$, $\Delta' \vdash_R \mathrm{copy}_{\beta_s}(v_s, \pi 2^{s-1}1, \pi_u 2^{s-1}1) : \pi_u 2^{s-1}1$.
  Since $\tau^*(\pi 2^{s-1}1) = \tau^*(\pi_u 2^{s-1}1) = \beta_s$ and each $\beta_s$ is a proper subformula of $\rho$, the induction hypothesis says (2) holds iff for all $s \in \{1, \dots, r\}$ and all $\gamma' \in \mathrm{atom}(\beta_s)$, $(\pi 2^{s-1}1 \cdot \gamma', \pi_u 2^{s-1}1 \cdot \gamma') \in R$. By symmetry of $R$, combining (1) and (2) gives precisely $(\pi_u \cdot \gamma, \pi \cdot \gamma) \in R$ for all $\gamma \in \mathrm{atom}(\rho) = \{2^r\} \cup \bigcup_{s=1}^r \{2^{s-1}1 \cdot \gamma' : \gamma' \in \mathrm{atom}(\beta_s)\}$. $\square$

*(Notice also that in any derivation in $\vdash_R$ containing $\Delta \vdash_R \mathrm{copy}_\rho(u, \pi_u, \pi) : \pi$, Lemma A forces $(\pi_u \cdot \gamma, \pi \cdot \gamma) \in R$ for all $\gamma \in \mathrm{atom}(\rho)$, and since $\tau^*(\pi_u \cdot \gamma) = \tau^*(\pi \cdot \gamma) \in \mathcal{A}$ and $\pi_u \neq \pi$ in all our invocations below, every such pair lies in $R_{\tau^*}$.)*

### Step 3: Constructing the normal principal inhabitant $M^*$

Work inside the path environment
$$\Delta_0 := \{z : \pi_z,\; x_i^j : \pi_i^j\ (i, j \in [m]),\; x : \pi_x,\; w_s : \hat{\pi}_s\ (s \in [n]),\; y_i : \bar{\pi}_i\ (i \in [m])\}.$$
(Here $x_i^j$, $z$, $x$, $w_s$, $y_i$ are pairwise distinct term variables.)

Define the following closed-under-$\Delta_0$ $\beta$-normal gadget expressions (each using fresh bound variables inside $\mathrm{copy}$):

1. **Atomization of a variable $h : \pi_h$ of type $\rho_j$:**
   $$\mathrm{atomize}_j(h, \pi_h) := h\; \mathrm{copy}_{\rho_{p(j,1)}}(y_{p(j,1)}, \bar{\pi}_{p(j,1)}, \pi_h 1)\; \cdots\; \mathrm{copy}_{\rho_{p(j,r_j)}}(y_{p(j,r_j)}, \bar{\pi}_{p(j,r_j)}, \pi_h 2^{r_j - 1}1).$$
   (When $r_j = 0$, $\mathrm{atomize}_j(h, \pi_h) := h$.) Note $\tau^*(\pi_h 2^{r_j}) = \rho_{t(j)} \in \mathcal{A}$.

2. **Auxiliary-variable exercise term for $(i, j) \in [m]^2$:**
   $$A_{i,j} := x_i^j\; \mathrm{copy}_{\rho_i}(y_i, \bar{\pi}_i, \pi_i^j 1)\; \mathrm{copy}_{\rho_j}(y_j, \bar{\pi}_j, \pi_i^j 21)\; \mathrm{copy}_{\rho_{p(j,1)}}(y_{p(j,1)}, \bar{\pi}_{p(j,1)}, \pi_i^j 221)\; \cdots\; \mathrm{copy}_{\rho_{p(j,r_j)}}(y_{p(j,r_j)}, \bar{\pi}_{p(j,r_j)}, \pi_i^j 22 2^{r_j - 1}1).$$
   Note $\tau^*(\pi_i^j 22 2^{r_j}) = \rho_{t(j)} \in \mathcal{A}$.

3. **List of calls to chain inside $F$:**
   Collect all calls $C_1, \dots, C_L$ (each a pair $(t, E)$ with $t \in [m]$, $\rho_t \in \mathcal{A}$, and $E$ having target path $\pi_t^k 1$):
   - For every $(i, j) \in [m]^2$: the call $(t(j), A_{i,j})$.
   - For every $i \in [m]$: the call $(t(i), \mathrm{atomize}_i(y_i, \bar{\pi}_i))$.
   - For every $s \in [n]$: the call $(t(q(s)), \mathrm{atomize}_{q(s)}(w_s, \hat{\pi}_s))$.

4. **Chain term $B$:**
   Define $B_L := x\, y_k$, and for $\ell = L - 1, \dots, 0$ (letting $C_{\ell + 1} = (t, E)$), set
   $$B_\ell := x_t^k\; E\; (x\, B_{\ell + 1}).$$
   Set $B := x\, B_0$ and $F := \lambda y_1 \dots \lambda y_m.\, B$.

5. **Full term $M^*$:**
   $$M^* := \lambda z.\; \lambda x_1^1 \dots \lambda x_m^m.\; \lambda x.\; \lambda w_1 \dots \lambda w_n.\; x\,(z\, F\, (x\, N)),$$
   where the $\lambda x_i^j$ bind the $m^2$ variables in lexicographic order matching $\tau_{\mathrm{aux}}$.

### Step 4: $M^*$ is in $\beta$-normal form and $M^* \in \mathrm{Long}(\tau^*)$

Every term $\mathrm{copy}_\rho(u, \pi_u, \pi)$ is built only by wrapping abstractions around a variable applied to $\mathrm{copy}$ terms, hence is in $\beta$-normal form. Every $A_{i,j}$, $\mathrm{atomize}_j(\cdot, \cdot)$, $B_\ell$, $B$, $F$, $N$, and $M^*$ applies only variables to $\beta$-normal terms, so $M^*$ is a closed $\beta$-normal form.

To verify $M^* \in \mathrm{Long}(\tau^*)$, by Lemma 25 it suffices to show $\emptyset \vdash_{R_{\tau^*}} M^* : \varepsilon$.
- Applying $(\to RI)$ for $z, x_1^1, \dots, x_m^m, x, w_1, \dots, w_n$ yields environment $\Delta_1 = \Delta_0 \setminus \{y_1 : \bar{\pi}_1, \dots, y_m : \bar{\pi}_m\}$ and target $\pi_{\mathrm{ret}}$ ($\tau^*(\pi_{\mathrm{ret}}) = a$).
- `x (z F (x N))` at $\pi_{\mathrm{ret}}$: $(\to RE)$ on $x : \pi_x$ checks $(\pi_x 2, \pi_{\mathrm{ret}}) \in R_{\tau^*}$ (both $a$, distinct!) and asks for `z F (x N)` at $\pi_x 1$ ($a$).
- `z F (x N)` at $\pi_x 1$: $(\to RE)$ on $z : \pi_z$ checks $(\pi_z 22, \pi_x 1) \in R_{\tau^*}$ (both $a$, distinct!), asks for `x N` at $\pi_z 21$ ($a$), and asks for `F` at $\pi_z 1$.
- `x N` at $\pi_z 21$: $(\to RE)$ on $x : \pi_x$ checks $(\pi_x 2, \pi_z 21) \in R_{\tau^*}$ (both $a$, distinct!), and asks for $N$ at $\pi_x 1$ ($a$). Since $N' = \lambda w_1 \dots \lambda w_n.\, N \in \mathrm{Long}(\tau)$ has a $(\to I)$/$(\to LE)$ derivation of $\{w_1:\sigma_1, \dots, w_n:\sigma_n\} \vdash N : a$, and $\tau^*(\hat{\pi}_s) = \sigma_s$ for all $s \in [n]$ while $\tau^*(\pi_x 1) = a$, replacing each type judgment in that derivation by the corresponding path judgment in $\tau^*$ (noting that by Corollary 18 any side condition $(\pi', \pi'')$ has $\pi' \neq \pi''$ and $\tau^*(\pi') = \tau^*(\pi'') \in \mathcal{A}$, hence lies in $R_{\tau^*}$) gives $\Delta_1 \vdash_{R_{\tau^*}} N : \pi_x 1$.
- `F` at $\pi_z 1$: $m$ applications of $(\to RI)$ bind $y_1 : \bar{\pi}_1, \dots, y_m : \bar{\pi}_m$, producing $\Delta_0$, with target $\pi_z 1 2^m$ ($a$).
- `B = x B_0` at $\pi_z 1 2^m$: $(\to RE)$ on $x : \pi_x$ checks $(\pi_x 2, \pi_z 1 2^m) \in R_{\tau^*}$ (both $a$, distinct!) and asks for $B_0$ at $\pi_x 1$ ($a$).
- By induction on $\ell = 0, \dots, L - 1$, $B_\ell = x_t^k E (x B_{\ell+1})$ at target $\pi_{\mathrm{tgt}}$ (with $\tau^*(\pi_{\mathrm{tgt}}) = a$ and $\pi_{\mathrm{tgt}}$ distinct from $\pi_t^k 22$, which holds since $\pi_{\mathrm{tgt}} = \pi_x 1$ starts with $2^{1+m^2}1$ whereas $\pi_t^k 22$ starts with $2^{1+\mathrm{idx}(t,k)}2$): $(\to RE)$ on $x_t^k : \pi_t^k$ checks $(\pi_t^k 22, \pi_{\mathrm{tgt}}) \in R_{\tau^*}$ (both $a$, distinct!), asks for $x B_{\ell+1}$ at $\pi_t^k 21$ (which checks $(\pi_x 2, \pi_t^k 21) \in R_{\tau^*}$, both $a$ and distinct, and asks for $B_{\ell+1}$ at $\pi_x 1$), and asks for $E$ at $\pi_t^k 1$ (type $\rho_t \in \mathcal{A}$).
  - For $E = A_{i,j}$: $(\to RE)$ on $x_i^j : \pi_i^j$ checks $(\pi_i^j 22 2^{r_j}, \pi_t^k 1) \in R_{\tau^*}$ (both $\rho_t$, distinct since $\pi_i^j 22 2^{r_j}$ ends with $2^{r_j}$ after $22$ while $\pi_t^k 1$ ends with $1$!) and invokes Lemma A on each `copy` argument (each pair of paths $(\pi_u, \pi)$ is distinct and has equal type $\rho$, so $(\pi_u \cdot \gamma, \pi \cdot \gamma) \in R_{\tau^*}$ for all $\gamma \in \mathrm{atom}(\rho)$).
  - For $E = \mathrm{atomize}_j(h, \pi_h)$: $(\to RE)$ on $h : \pi_h$ checks $(\pi_h 2^{r_j}, \pi_t^k 1) \in R_{\tau^*}$ (both $\rho_t$, distinct since $\pi_h \in \{\bar{\pi}_j, \hat{\pi}_s\}$ differs from $\pi_t^k$!) and invokes Lemma A on each `copy` argument (again with distinct paths of equal type).
- Base case $B_L = x\, y_k$ at $\pi_x 1$: $(\to RE)$ on $x : \pi_x$ checks $(\pi_x 2, \pi_x 1) \in R_{\tau^*}$ (both $a$, distinct!) and $(\to RE)$ on $y_k : \bar{\pi}_k$ checks $(\bar{\pi}_k, \pi_x 1) \in R_{\tau^*}$ (both $a$, distinct!).

Thus $\emptyset \vdash_{R_{\tau^*}} M^* : \varepsilon$, so $M^* \in \mathrm{Long}(\tau^*)$ by Lemma 25.

### Step 5: $R_{M^*} = R_{\tau^*}$

Since $M^* \in \mathrm{Long}(\tau^*)$, Lemma 25 gives $R_{M^*} \subseteq R_{\tau^*}$. Write $\pi \equiv \pi'$ for $(\pi, \pi') \in R_{M^*}$ (an equivalence relation). Since $\emptyset \vdash_{R_{M^*}} M^* : \varepsilon$ has a unique derivation shape determined by the syntax of $M^*$, every side condition enforced in Step 4 holds in $R_{M^*}$. We prove that **every** atomic path $\pi \in \mathrm{atom}(\tau^*)$ satisfies $\pi \equiv \bar{\pi}_q$, where $q \in \{1, \dots, m\}$ is the unique index such that $\rho_q = \tau^*(\pi) \in \mathcal{A}$.

1. **All top-level $a$-paths equal $\bar{\pi}_k$:**
   - From $B_L = x\, y_k$ at $\pi_x 1$: $\pi_x 2 \equiv \pi_x 1$ and $\bar{\pi}_k \equiv \pi_x 1$, so $\pi_x 1 \equiv \pi_x 2 \equiv \bar{\pi}_k$.
   - From outer $x\,(z\, F\,(x\, N))$ at $\pi_{\mathrm{ret}}$: $\pi_{\mathrm{ret}} \equiv \pi_x 2 \equiv \bar{\pi}_k$, and $\pi_z 22 \equiv \pi_x 1 \equiv \bar{\pi}_k$.
   - From $x\, N$ at $\pi_z 21$: $\pi_z 21 \equiv \pi_x 2 \equiv \bar{\pi}_k$.
   - From $B = x\, B_0$ at $\pi_z 1 2^m$: $\pi_z 1 2^m \equiv \pi_x 2 \equiv \bar{\pi}_k$.
   - From every $B_\ell = x_t^k\, E\,(x\, B_{\ell+1})$ (at target $\pi_x 1$): $\pi_t^k 22 \equiv \pi_x 1 \equiv \bar{\pi}_k$ and $\pi_t^k 21 \equiv \pi_x 2 \equiv \bar{\pi}_k$ for every $t \in [m]$ with $\rho_t \in \mathcal{A}$ (since every such $t$ appears at least once via $(t, A_{t,t})$ and $(t, \mathrm{atomize}_t(y_t, \bar{\pi}_t))$).

2. **For every $t \in [m]$ with $\rho_t \in \mathcal{A}$, we have $\pi_t^k 1 \equiv \bar{\pi}_t$:**
   Consider the call $(t, \mathrm{atomize}_t(y_t, \bar{\pi}_t))$ (since $\rho_t \in \mathcal{A}$, $r_t = 0$ and $\mathrm{atomize}_t(y_t, \bar{\pi}_t) = y_t$). The $(\to RE)$ rule at target $\pi_t^k 1$ emits $(\bar{\pi}_t, \pi_t^k 1) \in R_{M^*}$, i.e., $\pi_t^k 1 \equiv \bar{\pi}_t$.

3. **Every atomic path under $\bar{\pi}_i$ ($i \in [m]$) equals its canonical atom path:**
   We prove by structural induction on $\rho_i$ that for every $\gamma \in \mathrm{atom}(\rho_i)$, if $\rho_i(\gamma) = \rho_q \in \mathcal{A}$, then $\bar{\pi}_i \cdot \gamma \equiv \bar{\pi}_q$.
   - **Base case ($r_i = 0$):** $\gamma = \varepsilon$ and $\rho_q = \rho_i$, so $q = i$ and $\bar{\pi}_i \equiv \bar{\pi}_i$ by reflexivity.
   - **Inductive step ($r_i \ge 1$):** Consider the call $(t(i), \mathrm{atomize}_i(y_i, \bar{\pi}_i))$ at target $\pi_{t(i)}^k 1$.
     - Its return side condition gives $\bar{\pi}_i 2^{r_i} \equiv \pi_{t(i)}^k 1$, and by (2) $\pi_{t(i)}^k 1 \equiv \bar{\pi}_{t(i)}$, covering $\gamma = 2^{r_i}$.
     - For each $u \in \{1, \dots, r_i\}$, Lemma A applied to $\mathrm{copy}_{\rho_{p(i,u)}}(y_{p(i,u)}, \bar{\pi}_{p(i,u)}, \bar{\pi}_i 2^{u-1}1)$ gives $\bar{\pi}_i 2^{u-1}1 \cdot \gamma' \equiv \bar{\pi}_{p(i,u)} \cdot \gamma'$ for all $\gamma' \in \mathrm{atom}(\rho_{p(i,u)})$. Since $\rho_{p(i,u)}$ is a proper subformula of $\rho_i$, the induction hypothesis gives $\bar{\pi}_{p(i,u)} \cdot \gamma' \equiv \bar{\pi}_q$ where $\rho_q = \rho_{p(i,u)}(\gamma') = \rho_i(2^{u-1}1 \cdot \gamma')$. By transitivity, $\bar{\pi}_i 2^{u-1}1 \cdot \gamma' \equiv \bar{\pi}_q$.

4. **Every atomic path under $\hat{\pi}_s$ ($s \in [n]$) equals its canonical atom path:**
   Let $j = q(s)$ so $\sigma_s = \rho_j$. The call $(t(j), \mathrm{atomize}_j(w_s, \hat{\pi}_s))$ at target $\pi_{t(j)}^k 1$ emits:
   - $\hat{\pi}_s 2^{r_j} \equiv \pi_{t(j)}^k 1 \equiv \bar{\pi}_{t(j)}$ by (2), and
   - for each $u \in \{1, \dots, r_j\}$ and $\gamma' \in \mathrm{atom}(\rho_{p(j,u)})$, $\hat{\pi}_s 2^{u-1}1 \cdot \gamma' \equiv \bar{\pi}_{p(j,u)} \cdot \gamma' \equiv \bar{\pi}_q$ by Lemma A and (3).

5. **Every atomic path under $\pi_i^j$ ($(i, j) \in [m]^2$) equals its canonical atom path:**
   Consider the call $(t(j), A_{i,j})$ at target $\pi_{t(j)}^k 1$.
   - First argument ($\pi_i^j 1$): Lemma A on $\mathrm{copy}_{\rho_i}(y_i, \bar{\pi}_i, \pi_i^j 1)$ plus (3) gives $\pi_i^j 1 \cdot \gamma \equiv \bar{\pi}_i \cdot \gamma \equiv \bar{\pi}_q$ for all $\gamma \in \mathrm{atom}(\rho_i)$.
   - Second argument ($\pi_i^j 21$): Lemma A on $\mathrm{copy}_{\rho_j}(y_j, \bar{\pi}_j, \pi_i^j 21)$ plus (3) gives $\pi_i^j 21 \cdot \gamma \equiv \bar{\pi}_j \cdot \gamma \equiv \bar{\pi}_q$ for all $\gamma \in \mathrm{atom}(\rho_j)$.
   - Return type ($\pi_i^j 22$): For each $u \in \{1, \dots, r_j\}$ and $\gamma' \in \mathrm{atom}(\rho_{p(j,u)})$, Lemma A plus (3) gives $\pi_i^j 22 2^{u-1}1 \cdot \gamma' \equiv \bar{\pi}_{p(j,u)} \cdot \gamma' \equiv \bar{\pi}_q$. For the target atom $\pi_i^j 22 2^{r_j}$, the $(\to RE)$ side condition on $x_i^j$ plus (2) gives $\pi_i^j 22 2^{r_j} \equiv \pi_{t(j)}^k 1 \equiv \bar{\pi}_{t(j)}$.

Items (1)–(5) exhaust every atomic path of $\tau^*$:
$$\mathrm{atom}(\tau^*) = \{\pi_{\mathrm{ret}}, \pi_x 1, \pi_x 2, \pi_z 1 2^m, \pi_z 21, \pi_z 22\} \cup \bigcup_{i=1}^m \{\bar{\pi}_i \cdot \gamma\} \cup \bigcup_{s=1}^n \{\hat{\pi}_s \cdot \gamma\} \cup \bigcup_{i,j=1}^m \{\pi_i^j \cdot \gamma\}.$$
Therefore, for any pair $(\pi, \pi')$ with $\pi \neq \pi'$ and $\tau^*(\pi) = \tau^*(\pi') = b \in \mathcal{A}$ (say $b = \rho_q$), we have $\pi \equiv \bar{\pi}_q$ and $\pi' \equiv \bar{\pi}_q$, hence $(\pi, \pi') \in R_{M^*}$ by symmetry and transitivity. Thus $R_{\tau^*} \subseteq R_{M^*}$, so $R_{M^*} = R_{\tau^*}$.

Since $\tau^*$ satisfies $(\ast)$ (Step 1), $M^* \in \mathrm{Long}(\tau^*)$ (Step 4), and $R_{M^*} = R_{\tau^*}$ (Step 5), Theorem 32 implies that $\tau^*$ is the principal type of the $\beta$-normal form $M^*$. $\square$

## 5. Linear-Overhead Variant $\tau^*_{\mathrm{lin}}$

If one replaces the $m^2$ auxiliary types $\rho_i \to \rho_j \to \rho_j$ by the $m$ auxiliary types $\rho_i \to a \to a$ ($i = 1, \dots, m$), defining
$$\tau^*_{\mathrm{lin}} := ((\rho_1 \to \dots \to \rho_m \to a) \to a \to a) \to (\rho_1 \to a \to a) \to \dots \to (\rho_m \to a \to a) \to (a \to a) \to \sigma_1 \to \dots \to \sigma_n \to a,$$
then $|\tau^*_{\mathrm{lin}}| = O(m|\tau|) = O(|\tau|^2)$ (instead of $O(m^2 \max_i |\rho_i|)$), and the proof simplifies immediately: take $x_i : \rho_i \to a \to a$ in place of $x_i^k$, keep the calls $(t(i), \mathrm{atomize}_i(y_i, \bar{\pi}_i))$ and $(t(q(s)), \mathrm{atomize}_{q(s)}(w_s, \hat{\pi}_s))$, and replace the $m^2$ calls $(t(j), A_{i,j})$ by the $m$ calls $(k, x_i\, \mathrm{copy}_{\rho_i}(y_i, \bar{\pi}_i, \pi_{x_i} 1)\, y_k)$ (chained in $B_\ell := x_t\, E\, (x\, B_{\ell+1})$, i.e. with $x_t^k$ replaced by $x_t$). Note explicitly that:
1. **Property $(\ast)$** holds for $\tau^*_{\mathrm{lin}}$ because every atom $b = \rho_r$ occurring in $\tau^*_{\mathrm{lin}}$ occurs at $\bar{\pi}_r$ (starts with `1`) and at $\pi_{x_r} 1$ (starts with `2`), hence at least twice;
2. **Distinctness of return side conditions:** in each call $(k, x_i\, \mathrm{copy}_{\rho_i}(y_i, \bar{\pi}_i, \pi_{x_i} 1)\, y_k)$ at target $\pi_{x_k} 1$, the return side condition $(\pi_{x_i} 22, \pi_{x_k} 1)$ pairs distinct paths even when $i = k$ (suffix `22` vs. suffix `1`).

Each such call equates $\pi_{x_i} 1 \cdot \gamma \equiv \bar{\pi}_i \cdot \gamma$ (by Lemma A), $\pi_{x_i} 21 \equiv \bar{\pi}_k$ (from $y_k$), and $\pi_{x_i} 22 \equiv \pi_{x_k} 1 \equiv \bar{\pi}_k$ (since the call $(k, \mathrm{atomize}_k(y_k, \bar{\pi}_k)) = (k, y_k)$ forces $\pi_{x_k} 1 \equiv \bar{\pi}_k$), while every remaining step of Sections 3 and 4 carries over verbatim.

## 6. Scope and Non-Claims

- This construction applies to arbitrary simple types over $\to$, using Dudenhefner–Rehof Theorem 32 (`LIPIcs.FSCD.2017.15`, p. 15:9) and standard $\beta$-normalization and $\eta$-expansion in the simply typed $\lambda$-calculus.
- It does **not** claim Lean 4 formalization, external peer review, or extension to intersection types, polymorphic types, or $\lambda I$-calculi.
