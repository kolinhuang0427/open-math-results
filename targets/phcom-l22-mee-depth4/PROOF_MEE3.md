# Many-One $\Sigma_2^p$-Completeness of Depth-$3$ Formula Minimization $\mathrm{MEE}_3$ (`phcom [*L22]`)

*(Companion to [`PROOF.md`](PROOF.md), which proves many-one $\Sigma_2^p$-completeness of $\mathrm{MEE}_d$ for every fixed $d \ge 4$. Together they close **all** fixed $d \ge 3$ in Schaefer–Umans `phcom.pdf` `[*L22]`, pp. 8–9.)*

---

## 1. Exact Definitions and Main Theorem

We use the exact model of Buchfuhrer and Umans (*JCSS* 77(1):142–153, 2011, `doi:10.1016/j.jcss.2010.06.011`), Schaefer and Umans (`phcom.pdf`, Oct 5, 2008, `[*L22]`, pp. 8–9), and [`PROOF.md`](PROOF.md) §1:

- Formulas are **unbounded-fan-in** Boolean formulas over $\{\lor, \land, \neg\}$ in negation normal form (NNF, negations only on variables; optional constants $\{\top, \bot\}$), with alternating layers of $\lor$ and $\land$ gates.
- **Depth:** Literals ($x, \neg x$) and constants ($\top, \bot$) have depth $0$; a single $\lor$- or $\land$-gate over literals has depth $1$; DNF ($\lor$-$\land$) and CNF ($\land$-$\lor$) have depth $2$; $\lor$-$\land$-$\lor$ ($\Sigma_3$) and $\land$-$\lor$-$\land$ ($\Pi_3$) have depth $3$. (Equivalently, $\mathrm{depth}(\psi)$ is the maximum number of alternating $\{\lor, \land\}$-gates along any root-to-leaf path.)
- **Size:** $L(\psi)$ is the total number of leaf occurrences of propositional variables ($L(\top) = L(\bot) = 0$).
- **Decision problems $\mathrm{MEE}_3$, $\mathrm{MEE}_3^\lor$, $\mathrm{MEE}_3^\land$:** Given a depth-$\le 3$ formula $\phi$ (resp. with top gate $\lor$, or $\land$) and an integer $k \ge 0$, decide whether there exists an equivalent formula $\psi \equiv \phi$ of depth $\le 3$ (resp. with top gate $\lor$, or $\land$) such that $L(\psi) \le k$ (equivalently $< k$, via shifting $K$ to $K + 1$).

*(Here "depth $\le 3$ with top gate $\lor$" means any NNF formula of depth $\le 3$ whose root gate, if its depth is $3$, is $\lor$; i.e., a $\lor$-$\land$-$\lor$ formula, permitting fan-in-$1$ outer gates or subformulas of depth $\le 2$.)*

> **Relation to prior work.** Adapts the weighted $\alpha \lor (r \land \beta)$ anchor template of Reijo Jaakkola (`arXiv:2610.34516v1`, Oct 25, 2026) and the `SHORTEST IMPLICANT CORE` reduction with guard variable $z_3$ of [`PROOF.md`](PROOF.md). The key depth-$3$ mechanism replaces the outer depth-$3$ conjunction $\eta \land \tau$ with a depth-$3$ multiplexer using **two** fresh weight-$1$ split-guard variables $z_1, z_2$:
> $$D := \bigl(z_1 \land z_2 \land \tau\bigr) \lor \bigl((\neg z_1 \lor \neg z_2) \land \eta\bigr), \qquad \phi := D \lor \bigl(r \land (\neg q \lor \eta \lor \neg z_3)\bigr).$$
> At depth $4$, $\phi$ would admit the spurious shortcut $D \lor (r \land (\neg q \lor (z_1 \land z_2) \lor \neg z_3))$ of size $2M + 2nW + b + 2$. At **depth $3$**, however, a single copy of $r$ and $\neg q$ forces any equivalent $\lor$-$\land$-$\lor$ formula of size $\le K$ to place $\neg q$ inside a single flat $\lor$-clause $B_q$ of a CNF $\beta'$ under $r \land \beta'$; splitting the guard into $z_1 \land z_2$ bars *both* $+z_1$ and $+z_2$ (as well as $\neg z_1, \neg z_2$) from $B_q$, while every $\land$-$\lor$-$\land$ equivalent requires weight at least $2M + 3nW > K$.

**Theorem 2 (Depth $3$).** *Each of $\mathrm{MEE}_3$, $\mathrm{MEE}_3^\lor$, and $\mathrm{MEE}_3^\land$ is **$\Sigma_2^p$-complete under polynomial-time many-one reductions** (both with and without constants $\{\top, \bot\}$, and for both $\le k$ and $< k$ thresholds).*

**Corollary 3 (All fixed $d \ge 3$).** *Combining Theorem 2 with Theorem 1 of [`PROOF.md`](PROOF.md), for every fixed integer $d \ge 3$, each of $\mathrm{MEE}_d$, $\mathrm{MEE}_d^\lor$, and $\mathrm{MEE}_d^\land$ is $\Sigma_2^p$-complete under polynomial-time many-one reductions.*

---

## 2. Membership in $\Sigma_2^p$

Identical to [`PROOF.md`](PROOF.md) §2 with $d = 3$: if $L(\phi) \le k$ accept; else guess a constant-free depth-$\le 3$ NNF formula $\psi'$ over $\mathrm{var}(\phi)$ (respecting any top-gate constraint; handling constant $\phi$ directly) with $L(\psi') \le k < L(\phi)$ (polynomial bit-length after suppressing redundant unary gates of the same type and merging adjacent same-type layers), check size/depth/top gate in polynomial time, and verify $\forall v : \mathrm{var}(\phi) \to \{0,1\},\; v(\psi') = v(\phi)$ in $\mathsf{coNP}$.

---

## 3. $\Sigma_2^p$-Hardness for $\mathrm{MEE}_3$ and $\mathrm{MEE}_3^\lor$

We reduce from **`SHORTEST IMPLICANT CORE`** (`phcom [*L10]`, Umans FOCS 1998 / *JCSS* 63(4):597–611, 2001, `doi:10.1006/jcss.2001.1775`): given a DNF $D_0 = \bigvee_{t=1}^m T_t$ over $\Phi$, an implicant $C$ of $D_0$ ($\bigwedge_{\ell \in C} \ell \models D_0$), and an integer $k \ge 0$, decide whether there exists $C' \subseteq C$ with $|C'| \le k$ such that $\bigwedge_{\ell \in C'} \ell \models D_0$.

### 3.1 Preprocessing

Apply the exact four preprocessing steps of [`PROOF.md`](PROOF.md) §3.1 (using a fixed constant-free exact-depth-$3$ top-$\lor$ YES instance, e.g., $((a_1 \lor a_2) \land a_3) \lor a_4$ with threshold $4$ for $\le k$, or $5$ for $< k$, on trivial YES cases $k \ge |C|$ or $D_0 \equiv \top$ after cleaning terms). Thus we may assume $D_0 = \bigvee_{t=1}^m T_t$ is a constant-free DNF over $\Phi$ with $m \ge 1$ nonempty consistent conjunctive terms, $C = \{y_1, \dots, y_n\} \subseteq \Phi$ consists of $n \ge 2$ distinct positive variables with $\bigwedge_{i=1}^n y_i \models D_0$, and $0 \le k < n$.

### 3.2 Construction (Exact Depth $3$, Top Gate $\lor$)

Introduce pairwise distinct fresh variables $x_1, \dots, x_n, z_1, z_2, z_3, q, r \notin \Phi$, and put
$$\Psi := \Phi \cup \{x_1, \dots, x_n, z_1, z_2, z_3, q, r\}.$$
Define the positive integers
$$b := L(D_0) + 3m + 3n + 3, \qquad W := b + 1, \qquad M := (3n + 1)W, \qquad K := 2M + (2n + k)W + b,$$
and the weight function $w : \Psi \to \mathbb{Z}_+$ by
$$w(s) := \begin{cases} 1, & s \in \Phi \cup \{z_1, z_2, z_3\}, \\ W, & s \in \{x_1, \dots, x_n\}, \\ M, & s \in \{q, r\}. \end{cases}$$
For each $s \in \Psi$, let $S_s$ be a block of $w(s)$ fresh pairwise distinct variables (with $S_s = \{s\}$ whenever $w(s) = 1$), pairwise disjoint across distinct $s \in \Psi$, and set $\mathcal{V} := \bigcup_{s \in \Psi} S_s$.

For any subset $I \subseteq \{1, \dots, n\}$, set $\eta_I := \bigvee_{i \in I} \neg x_i$ (with $\eta_\emptyset := \bot$) and $\eta := \eta_{[n]} = \bigvee_{i=1}^n \neg x_i$. Define the base formulas in $\mathrm{PL}[\Psi]$:
$$D := \Bigl(\bigvee_{t=1}^m (z_1 \land z_2 \land z_3 \land T_t)\Bigr) \;\lor\; \Bigl(\bigvee_{i=1}^n (z_1 \land z_2 \land x_i \land \neg y_i)\Bigr) \;\lor\; \bigl((\neg z_1 \lor \neg z_2) \land \eta\bigr),$$
$$\psi_I := D \;\lor\; \bigl(r \land (\neg q \lor \eta_I \lor \neg z_3)\bigr), \qquad \phi := \psi_{[n]} = D \;\lor\; \bigl(r \land (\neg q \lor \eta \lor \neg z_3)\bigr).$$

For each $I \subseteq \{1, \dots, n\}$, define the expanded constant-free NNF formula $\psi_I^w$ over $\mathcal{V}$ (obtained by substituting $s \mapsto \bigwedge_{u \in S_s} u$ and flattening adjacent identical gates) explicitly as the top-level $\lor$ of the following $m + n + 2$ disjuncts:
1. For $t \in \{1, \dots, m\}$: $z_1 \land z_2 \land z_3 \land T_t$ (depth $1$, flat $\land$, size $3 + L(T_t)$).
2. For $i \in \{1, \dots, n\}$: $z_1 \land z_2 \land \neg y_i \land \bigwedge_{u \in S_{x_i}} u$ (depth $1$, flat $\land$, size $3 + W$).
3. $(\neg z_1 \lor \neg z_2) \land \bigl(\bigvee_{i=1}^n \bigvee_{u \in S_{x_i}} \neg u\bigr)$ (depth $2$, $\land$ of two flat $\lor$-clauses, size $2 + nW$).
4. $\bigl(\bigwedge_{u \in S_r} u\bigr) \land \bigl(\bigvee_{u \in S_q} \neg u \lor \bigvee_{i \in I} \bigvee_{u \in S_{x_i}} \neg u \lor \neg z_3\bigr)$ (depth $2$, $\land$ of literals and one flat $\lor$-clause, size $2M + |I|W + 1$).

Put $\phi^w := \psi_{[n]}^w$ and output $(\phi^w, K)$. Since $n \ge 2$, $m \ge 1$, $M, W \ge 1$, every gate has fan-in at least $2$, and $\psi_I^w$ is a constant-free alternating NNF formula of **exact depth $3$** ($\lor$-$\land$-$\lor$, top gate $\lor$) of size
$$L(\psi_I^w) = \bigl(3m + L(D_0)\bigr) + (3n + nW) + (2 + nW) + (2M + |I|W + 1) = 2M + (2n + |I|)W + b.$$
In particular, $L(\phi^w) = 2M + 3nW + b = O\bigl(n(L(D_0) + n)\bigr)$, so $(\phi^w, K)$ is computable in polynomial time.

---

### 3.3 Forward Direction ($\text{YES} \implies \exists$ depth-$3$ top-$\lor$ witness of size $\le K$)

Suppose $I \subseteq \{1, \dots, n\}$ satisfies $|I| \le k$ and $\bigwedge_{i \in I} y_i \models D_0$. Then $\psi_I^w$ is a constant-free NNF formula of depth $3$ with top gate $\lor$, and $L(\psi_I^w) = 2M + (2n + |I|)W + b \le 2M + (2n + k)W + b = K$.

It remains to verify $\psi_I^w \equiv \phi^w$, for which it suffices to show $\psi_I \equiv \phi$ (since both are equivalent to substituting $s \mapsto \bigwedge_{u \in S_s} u$):
- ($\psi_I \models \phi$): Immediate from $\eta_I \models \eta$.
- ($\phi \models \psi_I$): Let $v : \Psi \to \{0,1\}$ satisfy $v(\phi) = 1$. If $v(D) = 1$, then $v(\psi_I) = 1$. Otherwise $v(D) = 0$, so $v(r) = 1$ and $v(\neg q \lor \eta \lor \neg z_3) = 1$. If $v(q) = 0$ or $v(z_3) = 0$, then $v(\psi_I) = 1$. Otherwise $v(q) = v(z_3) = 1$ and $v(\eta) = 1$. Because $v(D) = 0$, we must have $v((\neg z_1 \lor \neg z_2) \land \eta) = 0$, forcing $v(z_1) = v(z_2) = 1$. Now $v(z_1) = v(z_2) = v(z_3) = 1$ together with $v(D) = 0$ yields both $v(D_0) = 0$ and $v(x_i \land \neg y_i) = 0$ for all $i \in \{1, \dots, n\}$. Since $\bigwedge_{i \in I} y_i \models D_0$ and $v(D_0) = 0$, there exists $i \in I$ with $v(y_i) = 0$. Then $v(x_i \land \neg y_i) = 0$ forces $v(x_i) = 0$, so $v(\eta_I) = 1$ and hence $v(\psi_I) = 1$.

---

### 3.4 Reverse Direction ($\exists$ depth-$\le 3$ formula $\chi \equiv \phi^w$ of size $\le K \implies \text{YES}$)

Suppose $\chi$ is **any** unbounded-fan-in depth-$\le 3$ formula over $\{\lor, \land, \neg\}$ (with **either** top gate $\lor$ or top gate $\land$, optionally containing $\{\top, \bot\}$) such that $\chi \equiv \phi^w$ and $L(\chi) \le K$.

**Step 1 (Depth-preserving weighted projection).**
Replace every variable outside $\mathcal{V}$ occurring in $\chi$ by $\top$, and push all $\neg$ to leaves via De Morgan's laws (preserving $\mathrm{depth} \le 3$ and not increasing $L$). For each $s \in \Psi$, choose $u^*(s) \in S_s$ minimizing the leaf occurrence count in the resulting formula; substitute $u^*(s) \mapsto s$ and every $u \in S_s \setminus \{u^*(s)\} \mapsto \top$. As in [`PROOF.md`](PROOF.md) §3.4 Step 1, this yields a depth-$\le 3$ NNF formula $\psi_0 \equiv \phi$ with $\mathrm{size}_w(\psi_0) \le L(\chi) \le K$ (where $\mathrm{size}_w$ sums $w(s)$ over all leaf occurrences of $s$ and $\neg s$). Eliminate all constants $\top, \bot$ using the standard Boolean identities (which never increases $\mathrm{size}_w$ or depth) and merge adjacent identical gates. Note that $\phi$ is non-constant:
- taking $v_0$ with $x_1 = \dots = x_n = 1$, $z_1 = z_2 = 0$, $z_3 = 1$, $q = 1$, $r = 0$, and $v_0(\Phi) = \{0\}$ gives $v_0(\phi) = 0$;
- setting $q = 0, r = 1$ instead gives $\phi = 1$.

Thus we obtain a constant-free alternating NNF formula $\psi \in \mathrm{PL}[\Psi]$ of depth $\le 3$ with $\psi \equiv \phi$ and $\mathrm{size}_w(\psi) \le K$.

**Step 2 (Weight inequalities and unique $r, \neg q$).**
Since $0 \le k \le n - 1$ and $b = W - 1$:
$$K = 2M + (2n + k)W + W - 1 \le 2M + 3nW - 1 < 2M + 3nW < 3M,$$
so $w(r) = w(q) = M > K/3$; also $|J|W \le kW + b < (k + 1)W$ implies $|J| \le k$.

Under the partial assignment $\rho_0$ setting $x_1 = \dots = x_n = 1$, $z_1 = z_2 = 0$, $z_3 = 1$, and every $y \in \Phi$ to $0$, we have $\eta|_{\rho_0} = 0$, $D|_{\rho_0} = 0$, and $\neg z_3|_{\rho_0} = 0$, so $\psi|_{\rho_0} \equiv \phi|_{\rho_0} = r \land \neg q$. Because $\psi$ is in NNF, $r$ must occur positively in $\psi$ and $q$ must occur negatively in $\psi$. Since $M > K/3$ and $\mathrm{size}_w(\psi) \le K$, $r$ occurs **exactly once** in $\psi$ (as the positive literal $r$) and $q$ occurs **exactly once** in $\psi$ (as the negative literal $\neg q$).

In particular, $\psi$ has depth $d' \in \{1, 2, 3\}$. Below we write $v[s/c]$ for the assignment obtained from $v$ by setting $s \mapsto c$ (and $v[s_1/c_1, s_2/c_2]$ similarly).

**Step 3 (Eliminating top gate $\land$: every $\land$-$\lor$-$\land$ equivalent has $\mathrm{size}_w \ge 2M + 3nW > K$).**
Suppose $\psi$ has a top-level $\land$ representation $\psi = E_1 \land \dots \land E_p$ ($p \ge 1$), where each $E_a$ is a DNF ($\lor$ of conjunctive terms of literals; this includes all formulas of depth $1$ with top $\land$, depth $2$ CNF, and depth $3$ $\land$-$\lor$-$\land$). Without loss of generality, the unique occurrence of $r$ lies in $E_1$. Since $E_1$ is a DNF, write $E_1 = (r \land \sigma) \lor \alpha_1$, where $\sigma$ is a conjunction of literals ($\top$ if $r$ is a singleton term) and $\alpha_1$ is a DNF ($\bot$ if $E_1$ has one term), neither containing $r$. Put $\gamma := \bigwedge_{a=2}^p E_a$ ($\top$ if $p = 1$). Note that $r \notin \mathrm{var}(\gamma)$.

- *Case 3a: $\neg q$ occurs in $\sigma$.* Let $v$ set $x_1 = \dots = x_n = 0$, $z_1 = z_2 = 1$, $z_3 = 0$, $q = 1$, $y = 0$ (for all $y \in \Phi$). Then $v(D) = 0$, so $v[r/0](\phi) = 0$, while $v[r/1](\phi) = 1$ (from $\neg z_3 = 1$). Hence $v(\gamma) = 1$, so $v[r/0](\psi) = 0$ forces $v(\alpha_1) = 0$. Since $v(q) = 1$ and $\neg q$ occurs in $\sigma$, we have $v(\sigma) = 0$. Thus $v[r/1](E_1) = 0$, contradicting $v[r/1](\phi) = 1$.

- *Case 3b: $\neg q$ occurs in $\alpha_1$.* Let $v$ set $x_1 = \dots = x_n = 1$, $z_1 = z_2 = 0$, $z_3 = 1$, $q = 0$, $y = 0$. Then $v(D) = 0$, $v[r/0](\phi) = 0$, and $v[r/1](\phi) = 1$ (from $\neg q = 1$). Hence $v(\gamma) = 1$, $v(\alpha_1) = 0$, and therefore $v(\sigma) = 1$. Because $q$ occurs only in $\alpha_1$, we have $q \notin \mathrm{var}(\sigma) \cup \mathrm{var}(\gamma)$, so $v[q/1](\sigma) = v[q/1](\gamma) = 1$, giving $v[q/1, r/1](\psi) = 1$, contradicting $v[q/1, r/1](\phi) = 0$.

- *Case 3c: $\neg q$ occurs in $E_a$ for some $a \ge 2$ (WLOG $E_2$).* Write the DNF $E_2$ as $(\neg q \land \tau') \lor \alpha_2$ ($\tau'$ a term or $\top$, $\alpha_2$ a DNF or $\bot$, neither containing $q$ or $r$), and let $\gamma' := \bigwedge_{a=3}^p E_a$ ($\top$ if $p = 2$). Note that $\alpha_1$ and $\alpha_2$ are disjoint subformulas (lying in distinct conjuncts $E_1, E_2$) and $r, q \notin \mathrm{var}(\alpha_1) \cup \mathrm{var}(\alpha_2) \cup \mathrm{var}(\gamma')$, while $q \notin \mathrm{var}(E_1)$ and $r \notin \mathrm{var}(E_2)$. Fix any $i \in \{1, \dots, n\}$:
  1. *Positive $x_i$ in $\alpha_1$:* Let $v$ set $z_1 = z_2 = 1$, $z_3 = 0$, $q = 0$, $y = 0$, $x_i = 1$, and $x_j = 0$ for all $j \ne i$. Then $v(D) = 1$ (from $z_1 \land z_2 \land x_i \land \neg y_i$), so $v[r/0](\phi) = 1$, giving $v[r/0](E_1) = v(\alpha_1) = 1$. Put $v' := v[x_i/0]$. Then $v'(D) = 0$ (since $z_3 = 0$, all $x_\ell = 0$, and $z_1 = z_2 = 1$), $v'[r/1](\phi) = 1$ (from $\neg q = 1$), so $v'(E_2 \land \gamma') = 1$; since $v'[r/0](\phi) = 0$, we obtain $v'(\alpha_1) = 0$.
  2. *Negative $x_i$ in $\alpha_1$:* Let $v$ set $z_1 = z_2 = 0$, $z_3 = 1$, $q = 0$, $y = 0$, $x_i = 0$, and $x_j = 1$ for all $j \ne i$. Then $v(D) = 1$ (from $(\neg z_1 \lor \neg z_2) \land \neg x_i$), so $v[r/0](\phi) = 1$, giving $v(\alpha_1) = 1$. Put $v' := v[x_i/1]$. Then $v'(D) = 0$ (all $x_\ell = 1$, $z_1 = z_2 = 0$), $v'[r/1](\phi) = 1$ (from $\neg q = 1$), so $v'(E_2 \land \gamma') = 1$; since $v'[r/0](\phi) = 0$, we obtain $v'(\alpha_1) = 0$.
  3. *Negative $x_i$ in $\alpha_2$:* Let $v$ set $z_1 = z_2 = 0$, $z_3 = 1$, $r = 1$, $y = 0$, $x_i = 0$, and $x_j = 1$ for all $j \ne i$. Then $v(D) = 1$, so $v[q/1](\phi) = 1$, giving $v[q/1](E_2) = v(\alpha_2) = 1$. Put $v' := v[x_i/1]$. Then $v'(D) = 0$ and $v'[q/0](\phi) = 1$ (from $r = 1, \neg q = 1$), so $v'(E_1 \land \gamma') = 1$. Yet $v'[q/1](\phi) = 0$ (since $z_1 = z_2 = 0, z_3 = 1, q = 1$, all $x_\ell = 1$), forcing $v'(\alpha_2) = 0$.

  Since $\alpha_1, \alpha_2$ are in NNF and disjoint from each other and from $\{r, \neg q\}$, every $x_i$ occurs at least twice in $\alpha_1$ and at least once in $\alpha_2$. Thus $\mathrm{size}_w(\psi) \ge M + M + 2nW + nW = 2M + 3nW > K$, a contradiction.

**Step 4 (Top gate $\lor$: exact CNF extraction and core recovery).**
By Step 3, $\psi$ has top gate $\lor$: $\psi = C_1 \lor \dots \lor C_T$ ($T \ge 1$), where each $C_t$ is a CNF ($\land$ of clauses of literals; this includes depth $1$ top-$\lor$, depth $2$ DNF, and depth $3$ $\lor$-$\land$-$\lor$). WLOG the unique occurrence of $r$ lies in $C_1$. Write $C_1 = (r \lor \gamma) \land \beta'$, where $\gamma$ is a clause of literals ($\bot$ if $r$ is a unit clause) and $\beta'$ is a CNF ($\top$ if $C_1$ has one clause), neither containing $r$. Put $\alpha := \bigvee_{t=2}^T C_t$ ($\bot$ if $T = 1$). Then:
- Setting $r = 0$ yields $\alpha \lor (\gamma \land \beta') \equiv \phi|_{r=0} = D$, so $\alpha \models D$ and $\gamma \land \beta' \models D$.
- Setting $r = 1$ yields $\alpha \lor \beta' \equiv \phi|_{r=1} = D \lor \neg q \lor \eta \lor \neg z_3$; since $\alpha \models D$, we obtain
  $$D \lor \beta' \;\equiv\; D \lor \neg q \lor \eta \lor \neg z_3.$$

We isolate $r$ and $\neg q$:
1. *$\neg q$ does not occur in $\gamma$:* Let $v$ set $x_1 = \dots = x_n = 1$, $z_1 = z_2 = 0$, $z_3 = 1$, $q = 0$, $y = 0$. Then $v(D) = 0$ and $v(D \lor \beta') = 1$, so $v(\beta') = 1$. Since $\gamma \land \beta' \models D$, we have $v(\gamma) = 0$, so $\neg q$ cannot be a literal of $\gamma$.
2. *$\neg q$ occurs in $\beta'$:* Otherwise $q \notin \mathrm{var}(\beta')$; for $v$ as in (1), $v(\beta') = 1$ implies $v[q/1](\beta') = 1$, contradicting $v[q/1](D \lor \neg q \lor \eta \lor \neg z_3) = 0$.
3. *$\gamma$ is empty ($\gamma = \bot$):* Suppose some literal $\ell$ appears in $\gamma$. Since $r$ occurs only outside $\gamma$, $q$ occurs only as $\neg q$ in $\beta'$, we have $\ell \notin \{r, \neg r, q, \neg q\}$. For any assignment $v$ with $v(D) = 0$, we have $v[q/0](D) = 0$ and $v[q/0](D \lor \beta') = 1$, so $v[q/0](\beta') = 1$; since $\gamma \land \beta' \models D$, this forces $v[q/0](\gamma) = 0$, hence $v(\ell) = v[q/0](\ell) = 0$. Thus $\ell \models D$. However:
   - taking $x_1 = \dots = x_n = 0$, $z_1 = z_2 = 1$, $z_3 = 0$, and choosing $v|_{\Phi}$ so that $v(\ell) = 1$ when $\ell \in \{y, \neg y : y \in \Phi\}$ gives $D = 0$ and $\ell = 1$ (refuting $\ell \models D$) whenever $\ell \in \{\neg x_i : i \in [n]\} \cup \{z_1, z_2, \neg z_3\} \cup \{y, \neg y : y \in \Phi\}$;
   - taking $x_1 = \dots = x_n = 1$, $z_1 = z_2 = 0$, $z_3 = 1$, and $y = 0$ gives $D = 0$ and $\ell = 1$ (refuting $\ell \models D$) whenever $\ell \in \{x_i : i \in [n]\} \cup \{\neg z_1, \neg z_2, z_3\}$.
   Contradiction!

Therefore $C_1 = r \land \beta'$, $\alpha \equiv D$, $D \lor \beta' \equiv D \lor \neg q \lor \eta \lor \neg z_3$, and $\mathrm{size}_w(\alpha) + \mathrm{size}_w(\beta') + M = \mathrm{size}_w(\psi) \le K$.

**Step 5 (Variable count $|J| \le k$ and flat-clause extraction of the core).**
- *Every $x_i$ occurs both positively and negatively in $\alpha \equiv D$:* Exactly as in Step 3c(1)–(2), for each $i \in \{1, \dots, n\}$, $v = (z_1=z_2=1, z_3=0, y=0, x_i=1, x_{j \ne i}=0)$ satisfies $v(D) = 1$ and $v[x_i/0](D) = 0$ (forcing $+x_i$ in $\alpha$), while $v = (z_1=z_2=0, z_3=1, y=0, x_i=0, x_{j \ne i}=1)$ satisfies $v(D) = 1$ and $v[x_i/1](D) = 0$ (forcing $\neg x_i$ in $\alpha$).
- Let $J := \{i \in \{1, \dots, n\} : x_i \text{ occurs in } \beta'\}$. Since $\alpha$ contains $\ge 2n$ occurrences of $\{x_1, \dots, x_n\}$ and $\beta'$ contains $\neg q$ plus $\ge |J|$ occurrences of $\{x_1, \dots, x_n\}$:
  $$2M + (2n + |J|)W \le \mathrm{size}_w(\alpha) + \mathrm{size}_w(\beta') + M \le K = 2M + (2n + k)W + b,$$
  whence $|J|W \le kW + b < (k + 1)W$ and thus **$|J| \le k$**.
- *Restricting the clause $B_q$:* Since $\beta'$ is a CNF and $\neg q$ occurs exactly once in $\beta'$ (and $+q$ does not occur), write $\beta' = B_q \land B_1 \land \dots \land B_s$ ($s \ge 0$), where $B_q$ is the unique clause containing $\neg q$, and each $B_h$ ($1 \le h \le s$) is a clause with $q \notin \mathrm{var}(B_h)$.

  Let $v : \Psi \to \{0,1\}$ be **any** assignment satisfying $v(D) = 0$, $v(q) = 1$, $v(\eta) = 0$, and $v(z_3) = 1$. Then:
  - $v[q/0](D) = 0$ and $v[q/0](D \lor \neg q \lor \eta \lor \neg z_3) = 1$, so $v[q/0](\beta') = 1$; since $q \notin \mathrm{var}(B_h)$, we have $v(B_h) = 1$ for all $h \in \{1, \dots, s\}$.
  - $v(D \lor \neg q \lor \eta \lor \neg z_3) = 0$, so $v(\beta') = 0$, which forces **$v(B_q) = 0$** (hence every literal in $B_q$ is falsified by $v$).

  Apply this to two families of assignments:
  1. $x_1 = \dots = x_n = 1$, $q = 1$, $z_3 = 1$, $z_1 = 1$, $z_2 = 0$, and arbitrary $y \in \Phi$ (here $z_2 = 0$ and $\eta = 0$, so $D = 0$). Since $v(B_q) = 0$ for every choice of $v|_{\Phi}$, the clause $B_q$ contains **no** literal from $\{x_j : j \in J\} \cup \{z_1, \neg z_2, z_3\} \cup \{y, \neg y : y \in \Phi\}$.
  2. $x_1 = \dots = x_n = 1$, $q = 1$, $z_3 = 1$, $z_1 = 0$, $z_2 = 1$, and $y = 0$ (here $z_1 = 0$ and $\eta = 0$, so $D = 0$). Thus $B_q$ contains **no** literal from $\{\neg z_1, z_2\}$.

  Because $r \notin \mathrm{var}(B_q)$, $q$ does not occur positively in $B_q$, and no $x_i$ with $i \notin J$ occurs in $\beta'$, every literal of the clause $B_q$ belongs to
  $$\{\neg q, \neg z_3\} \cup \{\neg x_j : j \in J\}.$$

- *Implicant core property ($\bigwedge_{j \in J} y_j \models D_0$):* Suppose for contradiction there exists $u : \Phi \to \{0,1\}$ with $u(y_j) = 1$ for all $j \in J$ and $u(D_0) = 0$. Extend $u$ to $v : \Psi \to \{0,1\}$ by setting $z_1 = z_2 = z_3 = 1$, $q = 1$, $r = 0$, $x_j = 1$ for all $j \in J$, and $x_i = 0$ for all $i \in \{1, \dots, n\} \setminus J$.
  - Since $|J| \le k < n$, there exists $i \notin J$ with $v(x_i) = 0$, so $v(\eta) = 1$ and $v(D \lor \neg q \lor \eta \lor \neg z_3) = 1$.
  - We have $v(D_0) = u(D_0) = 0$, $v(x_j \land \neg y_j) = 0$ for all $j \in J$ (as $u(y_j) = 1$), $v(x_i \land \neg y_i) = 0$ for all $i \notin J$ (as $v(x_i) = 0$), and $v(\neg z_1 \lor \neg z_2) = 0$. Hence $v(D) = 0$.
  - From $D \lor \beta' \equiv D \lor \neg q \lor \eta \lor \neg z_3$, we get $v(\beta') = 1$, and thus $v(B_q) = 1$.
  - However, $v(\neg q) = 0$, $v(\neg z_3) = 0$, and $v(\neg x_j) = 0$ for every $j \in J$, so $v(B_q) = 0$ — contradiction!

Hence $C' := \{y_j : j \in J\} \subseteq C$ has size $|C'| = |J| \le k$ and satisfies $\bigwedge_{j \in J} y_j \models D_0$.

---

## 4. Fixed Top Gate $\land$ ($\mathrm{MEE}_3^\land$)

For $\mathrm{MEE}_3^\land$, output $(\overline{\phi^w}, K)$, where $\overline{\phi^w}$ is obtained from $\phi^w$ by applying De Morgan's laws recursively (swapping $\lor \leftrightarrow \land$ and negating every leaf literal). Then $\overline{\phi^w}$ is a constant-free alternating NNF formula of exact depth $3$ with top gate $\land$, computed in polynomial time, and $\chi \equiv \overline{\phi^w} \iff \overline{\chi} \equiv \phi^w$ with $L(\overline{\chi}) = L(\chi)$, $\mathrm{depth}(\overline{\chi}) = \mathrm{depth}(\chi)$, and top gate swapped $\land \leftrightarrow \lor$. Thus Theorem 2 holds for $\mathrm{MEE}_3^\land$ as well. $\blacksquare$

---

## 5. Verification and Scope Notes

- **Exact verifier:** [`verify_mee3.py`](verify_mee3.py) (`python3 -B -W error -u targets/phcom-l22-mee-depth4/verify_mee3.py`, `0 float`, `0 ast.Div`).
- **Scope note:** Together with [`PROOF.md`](PROOF.md), this resolves $\mathrm{MEE}_d$, $\mathrm{MEE}_d^\lor$, and $\mathrm{MEE}_d^\land$ under polynomial-time many-one reductions for **every fixed $d \ge 3$** under the standard literal-occurrence size measure and unbounded-fan-in alternating NNF depth of `phcom [*L22]` and Buchfuhrer–Umans (2011). Note that $\mathrm{MEE}_3$ strictly uses the depth-$3$ restriction (the depth-$4$ formula $D^w \lor (r^w \land (\neg q^w \lor (z_1 \land z_2) \lor \neg z_3))$ is equivalent to $\phi^w$ and smaller than $K$ whenever $k \ge 1$). Does not address the $\{\lor, \land, \neg, \to\}$ signature of Garey–Johnson, $\neg$-counting size measures, or Lean formalization.
