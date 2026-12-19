# Many-One $\Sigma_2^p$-Completeness of Bounded-Depth Formula Minimization $\mathrm{MEE}_d$ ($d \ge 4$) (`phcom [*L22]`)

*(Companion to [`PROOF_MEE3.md`](PROOF_MEE3.md), which proves many-one $\Sigma_2^p$-completeness of $\mathrm{MEE}_3$, $\mathrm{MEE}_3^\lor$, and $\mathrm{MEE}_3^\land$. Together they close **all** fixed $d \ge 3$ in Schaefer–Umans `phcom.pdf` `[*L22]`, pp. 8–9.)*

## 1. Exact Definitions and Main Theorem

Following Buchfuhrer and Umans (*JCSS* 77(1):142–153, 2011, `doi:10.1016/j.jcss.2010.06.011`) and Schaefer and Umans (`phcom.pdf`, Oct 5, 2008, `[*L22]`, pp. 8–9):

- Formulas are **unbounded-fan-in** Boolean formulas over $\{\lor, \land, \neg\}$ in negation normal form (NNF, negations only on variables), with alternating layers of $\lor$ and $\land$ gates (and optional constants $\top, \bot$).
- **Depth:** Literals ($x, \neg x$) and constants ($\top, \bot$) have depth $0$; a single $\lor$- or $\land$-gate over literals has depth $1$; DNF ($\lor$-$\land$) and CNF ($\land$-$\lor$) have depth $2$; $\lor$-$\land$-$\lor$ and $\land$-$\lor$-$\land$ have depth $3$; and $\lor$-$\land$-$\lor$-$\land$ and $\land$-$\lor$-$\land$-$\lor$ have depth $4$. (Equivalently, $\mathrm{depth}(\psi)$ is the maximum number of alternating $\{\lor, \land\}$-gates along any root-to-leaf path.)
- **Size:** $L(\psi)$ is the number of leaf occurrences of propositional variables (with $L(\top) = L(\bot) = 0$).
- **Decision problem $\mathrm{MEE}_d$** (resp. $\mathrm{MEE}_d^\lor$, $\mathrm{MEE}_d^\land$): Given a depth-$\le d$ formula $\phi$ (resp. with top gate $\lor$, or $\land$) and an integer $k \ge 0$, is there an equivalent formula $\psi \equiv \phi$ of depth $\le d$ (resp. with top gate $\lor$, or $\land$) such that $L(\psi) \le k$ (or $< k$)?

> **Credit and relation to prior work.** This proof adapts the $\alpha \lor (r \land \beta)$ rewriting template of Reijo Jaakkola (`arXiv:2610.34516v1`, Oct 25, 2026), which proved many-one $\Sigma_2^p$-completeness for *unbounded-depth* `MEE` via a depth-$6$ reduction from `Succinct Set Cover` (`SSC`) and did not address bounded-depth $\mathrm{MEE}_d$. Here we replace `SSC` with `SHORTEST IMPLICANT CORE` (`phcom [*L10]`, Umans FOCS 1998 / *JCSS* 63(4):597–611, 2001) and introduce a weight-$1$ guard variable $z$, collapsing the reduction depth from $6$ to **$4$** ($\lor$-$\land$-$\lor$-$\land$) while preserving the unbounded-depth lower bound.

**Theorem 1.** *For every fixed integer $d \ge 4$, each of $\mathrm{MEE}_d$, $\mathrm{MEE}_d^\lor$, and $\mathrm{MEE}_d^\land$ is **$\Sigma_2^p$-complete under polynomial-time many-one reductions** (both with and without constants $\{\top, \bot\}$, and for both $\le k$ and $< k$ thresholds).*

*(For $< k$, shift the output threshold $K$ to $K + 1$. Below we prove the $\le k$ variant.)*

---

## 2. Membership in $\Sigma_2^p$

Given $(\phi, k)$ with $V = \mathrm{var}(\phi)$: if $L(\phi) \le k$, accept immediately. Otherwise $k < L(\phi)$. Any equivalent depth-$\le d$ NNF formula $\psi$ (with same top-gate restriction) of size $L(\psi) \le k$ can have all variables outside $V$ replaced by an arbitrary $x \in V$ (if $V = \emptyset$, $\phi$ is constant and decided directly) without changing depth, top gate, or $L$. Eliminating constants $\top, \bot$ either reduces $\psi$ to a single constant (size $0 \le k$, checked directly if $\phi$ is constant) or yields a constant-free depth-$\le d$ NNF formula (preserving depth $\le d$; if a top-gate restriction is enforced and constant elimination removes the top gate, a unary/dummy wrapper or checking directly handles constant $\phi$ and depth-$1$ formulas) with $L(\psi') \le k$ and $O(k)$ nodes, hence bit-length $O(k \log(|V| + 2)) = \mathrm{poly}(|\phi|)$. Checking $L(\psi') \le k$, depth $\le d$, and top gate takes polynomial time; checking $\forall v : V \to \{0,1\},\; v(\psi') = v(\phi)$ lies in $\mathsf{coNP}$. Thus $\mathrm{MEE}_d, \mathrm{MEE}_d^\lor, \mathrm{MEE}_d^\land \in \Sigma_2^p$.

*(Note: if a fixed top gate $\lor$ is enforced and a non-constant witness $\psi'$ has top gate $\land$ and depth $\le d - 1$, viewing $\psi'$ as a fan-in-$1$ $\lor$-gate preserves depth $\le d$; and if it has depth $d$ with top gate $\land$, it is not a valid $\mathrm{MEE}_d^\lor$ witness.)*

---

## 3. $\Sigma_2^p$-Hardness for $\mathrm{MEE}_d$ and $\mathrm{MEE}_d^\lor$ ($d \ge 4$)

We reduce from **`SHORTEST IMPLICANT CORE`** (`phcom [*L10]`), proved $\Sigma_2^p$-complete under polynomial-time many-one reductions by Umans (FOCS 1998, pp. 556–565; *JCSS* 63(4):597–611, 2001, `doi:10.1006/jcss.2001.1775`):

- **Input:** A DNF formula $D = \bigvee_{t=1}^m T_t$ over variables $\Phi$, an implicant $C$ of $D$ (a set of literals on distinct variables such that $\bigwedge_{\ell \in C} \ell \models D$), and an integer $k \ge 0$.
- **Question:** Is there a subset $C' \subseteq C$ with $|C'| \le k$ such that $\bigwedge_{\ell \in C'} \ell \models D$?

### 3.1 Preprocessing

1. If $k \ge |C|$, output a fixed YES instance (e.g., $(x, 1)$ for a single variable $x$, which has depth $0 \le 4$; if top gate $\lor$ must be explicit, use $(x \lor x, 2)$, and for $\mathrm{MEE}_d^\land$, use $(x \land x, 2)$; for strict threshold $< k$, increase the threshold by $1$, i.e., $2$ resp. $3$).
2. Clean each conjunctive term $T_t$ of $D$: remove duplicate literals and $\top$, and delete any term containing $\bot$ or a complementary pair $v, \neg v$. If any term becomes empty (so $D \equiv \top$), then $\emptyset \subseteq C$ is an implicant core of size $0 \le k$; output the fixed YES instance. (Note $D$ cannot become empty, since $C$ is a consistent conjunction of literals implying $D$.)
3. Flip the polarity of any variable $x \in \Phi$ appearing negatively in $C$ (replacing $x \leftrightarrow \neg x$ throughout $D$ and $C$), so WLOG $C = \{x_1, \dots, x_n\}$ consists of $n \ge 1$ distinct positive variables and $0 \le k < n$.
4. If $n = 1$, add one fresh variable $x_2 \notin \Phi$ (not appearing in $D$) to both $\Phi$ and $C$. This preserves that $C$ is an implicant of $D$, does not alter the existence of a core of size $\le k$ (since $k = 0$), and ensures **$n \ge 2$** and **$0 \le k < n$**.

After preprocessing, $D = \bigvee_{t=1}^m T_t$ is a constant-free DNF with $m \ge 1$ nonempty conjunctive terms of literals over $\Phi$.

### 3.2 Construction (Exact Depth $4$, Top Gate $\lor$)

Introduce a fresh guard variable $z \notin \Phi$, fresh selector variables $p_1, \dots, p_n$, and fresh anchor variables $q, r$, all pairwise distinct and disjoint from $\Phi$. Put
$$\Psi := \Phi \cup \{z, p_1, \dots, p_n, q, r\}.$$
Define
$$b := L(D) + m + n + 1, \qquad W := b + 1, \qquad M := (3n + 1)W,$$
and define the weight function $w : \Psi \to \mathbb{Z}_+$ by
$$w(s) := \begin{cases} 1, & s \in \Phi \cup \{z\}, \\ W, & s \in \{p_1, \dots, p_n\}, \\ M, & s \in \{q, r\}. \end{cases}$$
Set the threshold to
$$K := 2M + (2n + k)W + b.$$

For each $s \in \Psi$, introduce a block $S_s$ of $w(s)$ fresh pairwise distinct variables (with $S_s = \{s\}$ for $s \in \Phi \cup \{z\}$), pairwise disjoint across distinct $s \in \Psi$. Let $\mathcal{V} := \bigcup_{s \in \Psi} S_s$.

Define the base formula $\phi \in \mathrm{PL}[\Psi]$ via:
$$\eta := \bigvee_{i=1}^n \neg p_i, \qquad \tau := \Bigl(\bigvee_{t=1}^m (T_t \land z)\Bigr) \lor \Bigl(\bigvee_{i=1}^n (p_i \land \neg x_i)\Bigr), \qquad \delta := \eta \land \tau,$$
$$\phi := \delta \lor \bigl(r \land (\neg q \lor \eta \lor \neg z)\bigr).$$

Define the expanded constant-free NNF formula $\phi^w$ over $\mathcal{V}$ explicitly as an alternating unbounded-fan-in formula:
- $\eta^w := \bigvee_{i=1}^n \bigvee_{u \in S_{p_i}} \neg u$ (**depth $1$**, top $\lor$, fan-in $nW$);
- $\tau^w := \bigl(\bigvee_{t=1}^m (T_t \land z)\bigr) \lor \bigl(\bigvee_{i=1}^n (\neg x_i \land \bigwedge_{u \in S_{p_i}} u)\bigr)$ (**depth $2$**, top $\lor$; each of the $m + n$ children is a flat $\land$ of literals, since $w(v) = 1$ for all $v \in \Phi \cup \{z\}$);
- $\delta^w := \eta^w \land \tau^w$ (**depth $3$**, top $\land$; children are $\eta^w$ of depth $1$ and $\tau^w$ of depth $2$);
- $\mu^w := \bigl(\bigwedge_{u \in S_r} u\bigr) \land \bigl(\bigvee_{u \in S_q} \neg u \lor \eta^w \lor \neg z\bigr)$ (**depth $2$**, top $\land$; children are positive literals $u \in S_r$ and a single flat $\lor$-clause of negative literals);
- $\phi^w := \delta^w \lor \mu^w$ (**depth $4$**, top $\lor$; children are $\delta^w$ of depth $3$ and $\mu^w$ of depth $2$).

*(Note: $\phi^w$ is logically equivalent to substituting $s \mapsto \bigwedge_{u \in S_s} u$ into $\phi$, since $\neg(\bigwedge_{u \in S_s} u) \equiv \bigvee_{u \in S_s} \neg u$ by De Morgan's law.)*

The reduction outputs $(\phi^w, K)$. Since $W = O(L(D) + n)$ and $M = O(n(L(D) + n))$, the formula $\phi^w$ has size $O(n(L(D) + n))$ and is constructed in polynomial time.

---

### 3.3 Forward Direction ($\text{YES} \implies \exists$ depth-$4$ top-$\lor$ witness of size $\le K$)

Suppose there exists $I \subseteq \{1, \dots, n\}$ with $|I| \le k$ such that $\bigwedge_{i \in I} x_i \models D$. Define:
$$\mu_I^w := \Bigl(\bigwedge_{u \in S_r} u\Bigr) \land \Bigl(\bigvee_{u \in S_q} \neg u \lor \Bigl(\bigvee_{i \in I} \bigvee_{u \in S_{p_i}} \neg u\Bigr) \lor \neg z\Bigr), \qquad \psi_I^w := \delta^w \lor \mu_I^w.$$

- **Depth and top gate:** $\delta^w$ has depth $3$ (top $\land$) and $\mu_I^w$ has depth $2$ (top $\land$; even if $I = \emptyset$, the inner $\lor$-clause still contains $\bigvee_{u \in S_q} \neg u \lor \neg z$). Thus $\psi_I^w$ is a constant-free NNF formula of **depth $4$** with **top gate $\lor$** (hence valid for $\mathrm{MEE}_d^\lor$ and $\mathrm{MEE}_d$ for every $d \ge 4$).
- **Size:**
  $$L(\psi_I^w) = \underbrace{nW}_{\eta^w} + \underbrace{\bigl(L(D) + m + nW + n\bigr)}_{\tau^w} + \underbrace{M}_{S_r} + \underbrace{M}_{S_q} + \underbrace{|I|W}_{I} + \underbrace{1}_{\neg z} = 2M + (2n + |I|)W + b \le 2M + (2n + k)W + b = K.$$
- **Equivalence ($\psi_I^w \equiv \phi^w$):** Let $\psi_I := \delta \lor (r \land (\neg q \lor \bigvee_{i \in I} \neg p_i \lor \neg z))$ (with empty disjunction $= \bot$). It suffices to prove $\psi_I \equiv \phi$:
  - ($\psi_I \models \phi$): Immediate from $\bigvee_{i \in I} \neg p_i \models \bigvee_{i=1}^n \neg p_i = \eta$.
  - ($\phi \models \psi_I$): Let $v : \Psi \to \{0,1\}$ satisfy $v(\phi) = 1$. If $v(\delta) = 1$, then $v(\psi_I) = 1$. Otherwise $v(\delta) = 0$, so $v(r) = 1$ and $v(\neg q \lor \eta \lor \neg z) = 1$. If $v(q) = 0$ or $v(z) = 0$, then $v(\psi_I) = 1$. Otherwise $v(q) = v(z) = 1$, forcing $v(\eta) = 1$. Since $v(\delta) = v(\eta \land \tau) = 0$, we get $v(\tau) = 0$. With $v(z) = 1$, $v(\tau) = 0$ implies both $v(D) = 0$ and $v(p_i \land \neg x_i) = 0$ for all $i \in \{1, \dots, n\}$. Because $\bigwedge_{i \in I} x_i \models D$ and $v(D) = 0$, there exists $i \in I$ such that $v(x_i) = 0$ (in particular $I \ne \emptyset$ when $D \not\equiv \top$). Then $v(p_i \land \neg x_i) = 0$ forces $v(p_i) = 0$, so $v(\bigvee_{i \in I} \neg p_i) = 1$, and hence $v(\psi_I) = 1$.

---

### 3.4 Reverse Direction ($\exists$ equivalent formula of ANY depth with $L(\chi) \le K \implies \text{YES}$)

Suppose there exists an arbitrary (unbounded-fan-in, **unbounded-depth**) formula $\chi$ over $\{\lor, \land, \neg\}$ (optionally with $\{\top, \bot\}$) such that $\chi \equiv \phi^w$ and $L(\chi) \le K$.

**Step 1 (Weighted projection to base $\phi$, Lemma 1).**
1. Replace any variable outside $\mathcal{V}$ occurring in $\chi$ by $\top$, push all $\neg$ to leaves (NNF), and obtain $\chi_1 \equiv \phi^w$ over $\{\lor, \land, \neg, \top, \bot\}$ with $L(\chi_1) \le L(\chi) \le K$.
2. For each $s \in \Psi$, choose $u^*(s) \in S_s$ minimizing the leaf occurrence count $\mathrm{occ}_{\chi_1}(u)$ among $u \in S_s$. Obtain $\psi_0$ from $\chi_1$ by substituting $u^*(s) \mapsto s$ and every $u \in S_s \setminus \{u^*(s)\} \mapsto \top$.
   - For any $v : \Psi \to \{0,1\}$, define $\hat{v}$ on $\mathcal{V}$ by $\hat{v}(u^*(s)) = v(s)$ and $\hat{v}(u) = 1$ for $u \in S_s \setminus \{u^*(s)\}$. Then $\hat{v}(\bigwedge_{u \in S_s} u) = v(s)$ for all $s \in \Psi$, so $v(\psi_0) = \hat{v}(\chi_1) = \hat{v}(\phi^w) = v(\phi)$. Hence $\psi_0 \equiv \phi$.
   - Since $|S_s| = w(s)$, $\mathrm{size}_w(\psi_0) = \sum_{s \in \Psi} w(s)\,\mathrm{occ}_{\chi_1}(u^*(s)) \le \sum_{s \in \Psi} \sum_{u \in S_s} \mathrm{occ}_{\chi_1}(u) = L(\chi_1) \le K$.
3. Eliminate all constants $\top, \bot$ using the standard Boolean identities (including $\neg \top \equiv \bot$, $\neg \bot \equiv \top$, never increasing $\mathrm{size}_w$). Note $\phi$ is non-constant: setting $p_1 = \dots = p_n = 1, z = 1, q = 1$ gives $\phi = 0$, whereas setting $p_1 = \dots = p_n = 1, z = 1, q = 0, r = 1$ gives $\phi = 1$. Thus elimination yields a constant-free NNF formula $\psi \in \mathrm{PL}[\Psi]$ over $\{\lor, \land, \neg\}$ with $\psi \equiv \phi$ and $\mathrm{size}_w(\psi) \le K$.

**Step 2 (Two weight inequalities).**
Since $0 \le k \le n - 1$ and $b = W - 1$:
1. $K = 2M + (2n + k)W + W - 1 \le 2M + 3nW - 1 < 2M + (3n + 1)W = 3M$, so **$w(q) = w(r) = M > K/3$**.
2. $kW + b = kW + W - 1 < (k + 1)W$, so **$|J|W \le kW + b \implies |J| \le k$**.

**Step 3 (Path-sibling decomposition).**
1. Setting $p_1 = \dots = p_n = 1$ and $z = 1$ reduces $\eta$ to $0$, $\delta$ to $0$, $\neg z$ to $0$, and thus $\phi$ (and $\psi$) to $r \land \neg q$. Because $\psi$ is in NNF, $q$ must occur negatively in $\psi$ (otherwise $\psi|_{p=1,z=1}$ would be monotone in $q$) and $r$ must occur positively in $\psi$ (otherwise $\psi|_{p=1,z=1}$ would be anti-monotone in $r$).
2. Since $w(q) = w(r) = M > K/3$ and $\mathrm{size}_w(\psi) \le K$, neither $q$ nor $r$ can occur twice (else $\mathrm{size}_w(\psi) \ge 3M > K$). Hence $q$ occurs **exactly once** (as $\neg q$) and $r$ occurs **exactly once** (as $r$).
3. Binarize the unbounded-fan-in syntax tree of $\psi$ (replacing each $t$-ary $\lor$ or $\land$ gate by any binary tree of the same gate type; this preserves equivalence, NNF, leaves, and $\mathrm{size}_w$). Because $\psi$ is in NNF, the unique path from the unique positive leaf $r$ to the root is $\neg$-free (consists solely of $\lor$- and $\land$-nodes). Along this path, let $\gamma_1, \dots, \gamma_\ell$ be the sibling subformulas at the $\lor$-nodes and $\sigma_1, \dots, \sigma_s$ be the sibling subformulas at the $\land$-nodes. None contains $r$, and they partition all leaves of $\psi$ other than $r$.
4. **Claim: $\gamma_i \models \delta$ for every $i \in \{1, \dots, \ell\}$.** Suppose for contradiction that some assignment $v : \Psi \to \{0,1\}$ satisfies $v(\delta) = 0$ and $v(\gamma_i) = 1$. Let $v_0 := v[q/0]$. Then $v_0(\delta) = 0$ (since $q \notin \mathrm{var}(\delta)$), and $v_0(\gamma_i) = 1$ (since $q$ occurs only negatively in $\psi$, hence only negatively in $\gamma_i$). Thus the parent $\lor$-node of $\gamma_i$ evaluates to $1$ under $v_0$ regardless of the value of $r$; since $r$ occurs nowhere else in $\psi$, $v_0[r/0](\psi) = v_0[r/1](\psi)$. Yet $v_0[r/0](\phi) = 0$ and $v_0[r/1](\phi) = 0 \lor (1 \land (1 \lor v_0(\eta) \lor v_0(\neg z))) = 1$, contradicting $\psi \equiv \phi$.
5. Set $\alpha := \bigvee_{i=1}^\ell \gamma_i$ ($\bot$ if $\ell = 0$) and $\beta := \bigwedge_{j=1}^s \sigma_j$ ($\top$ if $s = 0$). Then:
   - $\psi \equiv \alpha \lor (r \land \beta)$: if $v(\alpha) = 1$, some $v(\gamma_i) = 1$, so $v(\delta) = 1$ and $v(\psi) = v(\phi) = 1$; if $v(\alpha) = 0$, every $\gamma_i = 0$, so every $\lor$-node on the path passes through its on-path child and every $\land$-node conjoins $\sigma_j$, giving $v(\psi) = v(r \land \beta)$.
   - $\mathrm{size}_w(\alpha) + \mathrm{size}_w(\beta) + M = \mathrm{size}_w(\psi) \le K$.
   - Setting $r = 0$ gives $\alpha \equiv \phi|_{r=0} = \delta$.
   - Setting $r = 1$ gives $\delta \lor \beta \equiv \alpha \lor \beta \equiv \phi|_{r=1} = \delta \lor \neg q \lor \eta \lor \neg z \equiv \eta \lor \neg q \lor \neg z$ (using $\delta = \eta \land \tau \models \eta$).

**Step 4 (Polarity lower bound in $\alpha$ and core extraction).**
Let $J := \{i \in \{1, \dots, n\} : p_i \text{ occurs in } \beta\}$.

1. **Every $p_i$ occurs at least twice in $\alpha$:** Fix any $i \in \{1, \dots, n\}$.
   - *Positive occurrence:* Define $v$ by setting $v(p_i) = 1$, $v(p_j) = 0$ for all $j \ne i$ (nonempty since $n \ge 2$), $v(x_i) = 0$, $v(z) = 0$, and all other variables $0$. Then $v(\eta) = 1$ (from $p_j = 0$) and $v(\tau) = 1$ (from $p_i \land \neg x_i$), so $v(\delta) = 1$. Flipping $p_i$ to $0$ makes all $p_\ell = 0$ and $z = 0$, so $v[p_i/0](\tau) = 0$ and $v[p_i/0](\delta) = 0$. Since $\alpha \equiv \delta$ is in NNF, $p_i$ occurs positively in $\alpha$.
   - *Negative occurrence:* Pick any $j \ne i$ (using $n \ge 2$). Define $v$ by setting $v(p_i) = 0$, $v(p_\ell) = 1$ for all $\ell \ne i$, $v(x_j) = 0$, $v(z) = 0$, and all other variables $0$. Then $v(\eta) = 1$ (from $\neg p_i$) and $v(\tau) = 1$ (from $p_j \land \neg x_j$), so $v(\delta) = 1$. Flipping $p_i$ to $1$ makes all $p_\ell = 1$, so $v[p_i/1](\eta) = 0$ and $v[p_i/1](\delta) = 0$. Since $\alpha \equiv \delta$ is in NNF, $p_i$ occurs negatively in $\alpha$.

2. **Size $|J| \le k$:** Thus $\alpha$ contains at least $2n$ occurrences of $\{p_1, \dots, p_n\}$, $\beta$ contains at least $|J|$ occurrences of $\{p_1, \dots, p_n\}$, and $\alpha \lor \beta$ contains the unique occurrence of $q$ (disjoint from $r$ and $\{p_1, \dots, p_n\}$). Hence
   $$2M + (2n + |J|)W \le \mathrm{size}_w(\alpha) + \mathrm{size}_w(\beta) + M \le K = 2M + (2n + k)W + b.$$
   Subtracting $2M + 2nW$ gives $|J|W \le kW + b < (k + 1)W$, so $|J| \le k$.

3. **Implicant property ($\bigwedge_{j \in J} x_j \models D$):** Suppose for contradiction that there exists $u : \Phi \to \{0,1\}$ such that $u(x_j) = 1$ for all $j \in J$ and $u(D) = 0$. Extend $u$ to $v : \Psi \to \{0,1\}$ by setting $v(z) = 1$, $v(q) = 1$, $v(r) = 0$, $v(p_j) = 1$ for all $j \in J$, and $v(p_i) = 0$ for all $i \notin J$.
   - Since $|J| \le k < n$, there exists $i \notin J$ with $v(p_i) = 0$, so $v(\eta) = 1$ and $v(\eta \lor \neg q \lor \neg z) = 1$.
   - We have $v(D \land z) = u(D) = 0$. For $j \in J$, $v(\neg x_j) = 0$; for $i \notin J$, $v(p_i) = 0$. Hence $v(p_\ell \land \neg x_\ell) = 0$ for all $\ell \in \{1, \dots, n\}$, so $v(\tau) = 0$ and $v(\delta) = 0$.
   - Since $\delta \lor \beta \equiv \eta \lor \neg q \lor \neg z$, we obtain $v(\beta) = 1$.
   - Now define $v'$ from $v$ by setting $v'(p_i) = 1$ for every $i \notin J$ (leaving $\Phi, z, q, r$, and $\{p_j : j \in J\}$ unchanged). Since no variable $p_i$ with $i \notin J$ occurs in $\beta$, we have $v'(\beta) = v(\beta) = 1$, so $v'(\delta \lor \beta) = 1$.
   - On the other hand, $v'(p_1) = \dots = v'(p_n) = 1$, $v'(q) = 1$, and $v'(z) = 1$, so $v'(\eta \lor \neg q \lor \neg z) = 0$, contradicting $\delta \lor \beta \equiv \eta \lor \neg q \lor \neg z$.

Hence $C' := \{x_j : j \in J\} \subseteq C$ is an implicant core of $D$ of size $|J| \le k$, so the `SHORTEST IMPLICANT CORE` instance is a YES instance. $\square$

---

## 4. Fixed Top Gate $\land$ ($\mathrm{MEE}_d^\land$, $d \ge 4$)

For $\mathrm{MEE}_d^\land$, output $(\overline{\phi^w}, K)$ (with the dual trivial YES instance $(x \land x, 2)$, or threshold $3$ for $< k$, in Step 1 of §3.1), where $\overline{\phi^w}$ is obtained from $\phi^w$ by applying De Morgan's laws recursively (swapping $\lor \leftrightarrow \land$ and negating all literals). This is computed in polynomial time, produces an NNF formula of exact depth $4$ with top gate $\land$, and satisfies $\chi \equiv \overline{\phi^w} \iff \overline{\chi} \equiv \phi^w$ with $L(\overline{\chi}) = L(\chi)$ and $\mathrm{depth}(\overline{\chi}) = \mathrm{depth}(\chi)$ and top gate swapped $\land \leftrightarrow \lor$. Thus $\mathrm{MEE}_d^\land$ is $\Sigma_2^p$-complete under polynomial-time many-one reductions for every fixed $d \ge 4$. $\blacksquare$

---

## 5. What Is Not Established

- $\mathrm{MEE}_3$ (depth $3$: $\lor$-$\land$-$\lor$ and $\land$-$\lor$-$\land$) under polynomial-time many-one reductions is settled separately in the companion proof [`PROOF_MEE3.md`](PROOF_MEE3.md) (verified by [`verify_mee3.py`](verify_mee3.py)); together with this proof, all fixed $d \ge 3$ of `phcom [*L22]` are closed.
- $\mathrm{MEE}_d$ with $\neg$-counting size measures (since depth-$4$ NNF places $\neg$ only at leaves, $U(\psi_I^w) = \Theta(nW)$ rather than $O(b)$).
- Lean formalization and independent peer review (verified by exact computation on finite cases via `verify.py` and `verify_mee3.py`).
