# Exponential Separation `OTAB ≰ NTAB` on Clausal Minimal Entailment

## Main Theorem

Let `OTAB` be Olivetti's tableau calculus for propositional minimal entailment (`arXiv:1405.1565v1`, Section 2, Fig. `fig_contype`, rules (A)–(B), closure rules 1–3, ignorable rules 1–2) and let `NTAB` be Niemelä's tableau calculus for clausal minimal entailment (`ECCC TR14-014` / *IJCAR 2014*, LNCS 8562, Section 6, Fig. 6, rules `(N1)`, `(N2)`, closure rules 1–3).

**Theorem (`OTAB ≰ NTAB`; settles the remaining direction of Open Problem 2 of `arXiv:1405.1565v1`, L778).**
For every integer $k \ge 1$, there exists an explicit classically inconsistent 3-CNF clause set $\Gamma_k$ over $3k$ variables ($3k + 1$ clauses, encoding length $O(k \log k)$ bits) such that:
1. $\Gamma_k \vdash_M \bot$ has an `OTAB`-tableau with exactly **$11k$ nodes and $4k$ leaves** (all $T$-closed, zero ignorable branches; bit-size $O(k \log k)$ storing one signed formula per node, and $O(k^2 \log k)$ even if every leaf copies its entire branch), whereas
2. every MM-closed `NTAB`-tableau for $\Gamma_k \vdash_M \bot$ has at least **$2^k$ leaves** (hence bit-size at least $2^k$).

Consequently, `NTAB` does **not** (weakly or polynomially) simulate `OTAB` ($\mathrm{OTAB} \not\le \mathrm{NTAB}$, and a fortiori $\mathrm{OTAB} \not\le_p \mathrm{NTAB}$), even when restricted to their common domain of 3-CNF theories $\Gamma$ and succedent $\varphi = \bot$ (where $\mathrm{CNF}(\neg \bot) = \emptyset$).

Combined with $\mathrm{NTAB} \not\le \mathrm{OTAB}$ (Report `#473`, `targets/beyersdorff-1405.1565-otab-circ-ntab/`, superpolynomial separation via $H_n \vdash_M \bot$), **`OTAB` and `NTAB` are incomparable** under both $\le$ and $\le_p$ (exponential separation for $\mathrm{OTAB} \not\le \mathrm{NTAB}$, superpolynomial separation via $H_n$ for $\mathrm{NTAB} \not\le \mathrm{OTAB}$).

---

## Construction: The Implication-Diamond Chain $\Gamma_k$

For each integer $k \ge 1$, let $P_k := \{a_i, b_i, c_i : 1 \le i \le k\}$ be $3k$ distinct propositional variables. Define the clause set $\Gamma_k$ consisting of the following $3k + 1$ clauses (each of width at most $3$):
- $S_1 := \{a_1, b_1\}$ (as formula: $a_1 \lor b_1$);
- for $i = 2, \dots, k$: $S_i := \{\neg c_{i-1}, a_i, b_i\}$ (as formula: $\neg c_{i-1} \lor (a_i \lor b_i)$, right-associated);
- for $i = 1, \dots, k$: $L_i := \{\neg a_i, c_i\}$ (as formula: $\neg a_i \lor c_i$) and $R_i := \{\neg b_i, c_i\}$ (as formula: $\neg b_i \lor c_i$);
- $Z_k := \{\neg c_k\}$ (as formula: $\neg c_k$).

*(Notice the encoding length of $\Gamma_k \vdash_M \bot$ is $O(k \log k)$ bits: $3k + 1$ clauses of at most $3$ literals, each variable index using $O(\log k)$ bits.)*

### Claim 1 (Validity: $\Gamma_k$ is classically inconsistent, so $\Gamma_k \models_M \bot$)
Suppose for contradiction that an assignment $\alpha : P_k \to \{0, 1\}$ satisfies $\Gamma_k$. We prove by induction on $i = 1, \dots, k$ that $\alpha(c_i) = 1$:
- For $i = 1$: $S_1$ forces $\alpha(a_1) = 1$ or $\alpha(b_1) = 1$; then $L_1$ or $R_1$ forces $\alpha(c_1) = 1$.
- For $i \ge 2$: by the induction hypothesis $\alpha(c_{i-1}) = 1$, so $S_i$ forces $\alpha(a_i) = 1$ or $\alpha(b_i) = 1$; then $L_i$ or $R_i$ forces $\alpha(c_i) = 1$.

In particular $\alpha(c_k) = 1$, contradicting $Z_k = \{\neg c_k\}$. Therefore $\Gamma_k$ has no models, so $\Gamma_k \models_M \bot$ vacuously (and likewise $\Gamma_k \models_M \emptyset$). $\square$

---

### Claim 2 (Linear-size `OTAB`-tableau for $\Gamma_k \vdash_M \bot$)
We build an `OTAB`-tableau $\mathcal{T}_k$ directly from the rules in `arXiv:1405.1565v1`, Section 2 (Fig. `fig_contype`, rule (B) for $T(A \lor B) \mapsto T(A) \mid T(B)$, and $T$-closure: $T(A)$ and $T(\neg A)$ on the same branch). Note that $F(\bot)$ is never expanded and never used for closure.

- **Initial branch:** the $3k + 1$ unmarked nodes $\{T(C) : C \in \Gamma_k\}$ together with $F(\bot)$ — total **$3k + 2$ nodes**.
- **Top-down stage loop ($i = k, k-1, \dots, 1$):** Maintain the invariant that upon entering stage $i$, there is a **unique** non-closed branch $\mathcal{B}_i$, and it contains the unmarked literal $T(\neg c_i)$ (true at $i = k$ since $Z_k = \{\neg c_k\} \in \Gamma_k$).
  1. Apply rule (B) to $T(L_i) = T(\neg a_i \lor c_i)$ on $\mathcal{B}_i$, splitting into $T(\neg a_i)$ and $T(c_i)$ ($2$ new nodes). The $T(c_i)$ branch contains both $T(c_i)$ and $T(\neg c_i)$, hence is **$T$-closed** ($1$ leaf).
  2. On the surviving branch (now containing $T(\neg a_i)$), apply rule (B) to $T(R_i) = T(\neg b_i \lor c_i)$, splitting into $T(\neg b_i)$ and $T(c_i)$ ($2$ new nodes). The $T(c_i)$ branch is **$T$-closed** against $T(\neg c_i)$ ($1$ leaf).
  3. On the surviving branch (now containing $T(\neg a_i)$ and $T(\neg b_i)$):
     - **If $i \ge 2$:** apply rule (B) to $T(S_i) = T(\neg c_{i-1} \lor (a_i \lor b_i))$, splitting into $T(\neg c_{i-1})$ and $T(a_i \lor b_i)$ ($2$ new nodes). On the second branch, apply rule (B) to $T(a_i \lor b_i)$, splitting into $T(a_i)$ ($T$-closed against $T(\neg a_i)$) and $T(b_i)$ ($T$-closed against $T(\neg b_i)$) ($2$ new nodes, $2$ leaves). The unique surviving branch is $\mathcal{B}_{i-1}$, containing $T(\neg c_{i-1})$. (Stage $i \ge 2$ adds **$8$ nodes** and closes **$4$ leaves**.)
     - **If $i = 1$:** apply rule (B) to $T(S_1) = T(a_1 \lor b_1)$, splitting into $T(a_1)$ ($T$-closed against $T(\neg a_1)$) and $T(b_1)$ ($T$-closed against $T(\neg b_1)$) ($2$ new nodes, $2$ leaves). No open branches remain! (Stage $1$ adds **$6$ nodes** and closes **$4$ leaves**.)

*(Check of exact size:)*
- Total nodes in $\mathcal{T}_k$: $(3k + 2) + 8(k - 1) + 6 = 11k$ nodes!
- Total leaves in $\mathcal{T}_k$: $4k$ leaves, **every single one $T$-closed** (zero ignorable branches needed!).
- Since each node holds a single signed subformula of length $O(\log k)$ bits, the bit-size of $\mathcal{T}_k$ is $O(k \log k)$ (and $O(k^2 \log k)$ even if every leaf copies its entire branch). $\square$

*(Remark: Deleting the inert $F(\bot)$ node gives an `OTAB`-tableau for $\Gamma_k \vdash_M$ with $11k - 1$ nodes and $4k$ $T$-closed leaves.)*

---

### Claim 3 (Exponential lower bound for `NTAB`: $\ge 2^k$ leaves)
Let $\mathcal{T}$ be any MM-closed `NTAB`-tableau for $\Gamma_k \vdash_M \bot$. As in `ECCC TR14-014` Section 6 (Theorem 19), $\mathrm{CNF}(\neg \bot) = \emptyset$, so the initial branch of $\mathcal{T}$ contains precisely the clauses of $\Gamma_k$. Moreover, since $\Gamma_k$ is classically inconsistent (Claim 1), for every branch $B$ and every atom $a$, the set $N_{\Gamma_k}(B) \cup \Gamma_k$ is inconsistent and hence entails $a$; thus no branch of $\mathcal{T}$ is ungrounded, and **every leaf of $\mathcal{T}$ is classically closed** by closure rule 1 (some clause $\{\neg x_1, \dots, \neg x_r\}$ together with unit clauses $\{x_1\}, \dots, \{x_r\}$ occur on the branch, where the negative clause may be a derived unit clause $\{\neg x\}$ or a clause in $\Gamma_k$).

For any node $u$ of $\mathcal{T}$ (taking the root $r$ to be the bottom of the initial clause list $\Gamma_k$), let:
- $P(u) := \{ x \in P_k : \{x\} \text{ is derived (by `(N1)` or `(N2)`) on the path from } r \text{ to } u \}$ (identical to all positive unit clauses on the branch, since $\Gamma_k$ contains none),
- $N(u) := \{ x \in P_k : \{\neg x\} \text{ is derived (by `(N2)`) on the path from } r \text{ to } u \}$ (excluding the initial negative unit clause $Z_k = \{\neg c_k\}$),
- $\mathcal{T}_u$ be the subtree of $\mathcal{T}$ rooted at $u$, with leaf count $\ell(u)$ and total node count $|\mathcal{T}_u|$.

*(Crucial observation on $Z_k = \{\neg c_k\}$:* No clause on any branch of $\mathcal{T}$ contains $c_k$ together with another positive literal: in $\Gamma_k$, $c_k$ appears positively only in $L_k = \{\neg a_k, c_k\}$ and $R_k = \{\neg b_k, c_k\}$, each of which has only one positive literal, and every derived clause is a unit clause. Therefore, $Z_k = \{\neg c_k\}$ can **never** serve as a negative-unit side premise $\{\neg a_r\}$ ($a_r \neq x$) of rule `(N1)`; every negative-unit side premise used in `(N1)` is a derived unit clause, so $a_r \in N(u)$. Likewise, $Z_k$ has zero positive literals and cannot serve as the main premise of `(N1)` or `(N2)`.*)*

For each $i \in \{1, \dots, k\}$, let $V_{\ge i} := \bigcup_{j=i}^k \{a_j, b_j, c_j\}$. Say a node $u$ satisfies **Condition $(H_i)$** if:
1. **(Consistency with $\Gamma_k \setminus \{Z_k\}$):** There exists an assignment $\alpha : P_k \to \{0, 1\}$ that satisfies every clause in $\Gamma_k \setminus \{Z_k\}$ and agrees with $(P(u), N(u))$ (i.e., $\alpha(x) = 1$ for all $x \in P(u)$ and $\alpha(x) = 0$ for all $x \in N(u)$).
2. **(Layer-$i$ frontier untouched):** $(P(u) \cup N(u)) \cap V_{\ge i} = \emptyset$.

**Inductive Claim.** For every $i \in \{1, \dots, k\}$ and every node $u$ of $\mathcal{T}$ satisfying $(H_i)$, we have $\ell(u) \ge 2^{k - i + 1}$.

*Proof.* We proceed by **outer descending induction on $i = k, k - 1, \dots, 1$**, and for each fixed $i$ by **inner induction on $|\mathcal{T}_u|$** (the finite number of nodes in the subtree rooted at $u$).

Fix $i \in \{1, \dots, k\}$ and a node $u$ satisfying $(H_i)$, witnessed by an assignment $\alpha$.

- **First, $u$ cannot be a closed leaf:** Every purely negative clause occurring on the branch from the initial list $\Gamma_k$ up to $u$ is either $Z_k = \{\neg c_k\}$ (note $\emptyset \notin \Gamma_k$) or a derived negative unit clause $\{\neg x\}$ with $x \in N(u)$ (since `(N1)` and `(N2)` produce only unit clauses). Closing against $Z_k$ requires $c_k \in P(u)$, impossible because $c_k \in V_{\ge i}$ and $(H_i)(2)$ gives $P(u) \cap V_{\ge i} = \emptyset$. Closing against a derived $\{\neg x\}$ ($x \in N(u)$) requires $x \in P(u) \cap N(u)$, impossible because $(H_i)(1)$ guarantees $\alpha(x) = 1$ on $P(u)$ and $\alpha(x) = 0$ on $N(u)$.

- **Therefore a rule (`(N1)` or `(N2)`) is applied at $u$**, deriving a unit clause on some variable $x \in P_k$ from a main premise clause $C$ occurring earlier on the branch. Since `(N1)` and `(N2)` require at least one positive literal in $C$, either $C \in \Gamma_k \setminus \{Z_k\}$ or $C$ is a previously derived positive unit clause $\{x\}$ with $x \in P(u)$ (a derived negative unit clause has zero positive literals). We consider two cases according to the layer of $x$:

  - **Case 1: $x \notin V_{\ge i}$ (i.e., $x$ belongs to some layer $j < i$).**
    - If the rule is **`(N1)`**, it has a single child $u'$ with $P(u') = P(u) \cup \{x\}$ and $N(u') = N(u)$. By definition of `(N1)`, all negative literals $\neg b$ of $C$ satisfy $b \in P(u)$ (so $\alpha(b) = 1$), and by the observation above every negative-unit side premise $\{\neg a\}$ ($a \neq x$) for a positive literal $a \neq x$ of $C$ is derived, so $a \in N(u)$ (hence $\alpha(a) = 0$). If $C = \{x\}$ with $x \in P(u)$, then $\alpha(x) = 1$ immediately by $(H_i)(1)$; if $C \in \Gamma_k \setminus \{Z_k\}$, then $\alpha \models C$ forces $\alpha(x) = 1$. Thus in either case $\alpha$ agrees with $(P(u'), N(u'))$, and $(P(u') \cup N(u')) \cap V_{\ge i} = \emptyset$, so $u'$ satisfies $(H_i)$. Since $|\mathcal{T}_{u'}| < |\mathcal{T}_u|$, the inner induction hypothesis yields $\ell(u) = \ell(u') \ge 2^{k - i + 1}$.
    - If the rule is **`(N2)`**, it has two children $u_+$ (with $P(u_+) = P(u) \cup \{x\}, N(u_+) = N(u)$) and $u_-$ (with $P(u_-) = P(u), N(u_-) = N(u) \cup \{x\}$). Put $u' := u_+$ if $\alpha(x) = 1$ and $u' := u_-$ if $\alpha(x) = 0$. Then $\alpha$ agrees with $(P(u'), N(u'))$, and since $x \notin V_{\ge i}$, $(P(u') \cup N(u')) \cap V_{\ge i} = \emptyset$; thus $u'$ satisfies $(H_i)$ with $|\mathcal{T}_{u'}| < |\mathcal{T}_u|$. By the inner induction hypothesis, $\ell(u) = \ell(u_+) + \ell(u_-) \ge \ell(u') \ge 2^{k - i + 1}$.

    *(Note: this covers redundant re-derivations of literals already in $P(u) \cup N(u)$ automatically, since $|\mathcal{T}_{u'}| < |\mathcal{T}_u|$ strictly decreases.)*

  - **Case 2: $x \in V_{\ge i}$ (i.e., $x$ belongs to some layer $j \ge i$).**
    The main premise $C$ cannot be a previously derived positive unit clause $\{x\}$, because $(H_i)(2)$ gives $P(u) \cap V_{\ge i} = \emptyset$. Thus $C \in \Gamma_k \setminus \{Z_k\}$. Inspect every clause $C \in \Gamma_k \setminus \{Z_k\}$ containing a positive literal in $V_{\ge i}$:
    - $L_j = \{\neg a_j, c_j\}$ ($j \ge i$): applying `(N1)` or `(N2)` requires $\{a_j\} \in P(u)$, contradicting $(H_i)(2)$ since $a_j \in V_{\ge i}$.
    - $R_j = \{\neg b_j, c_j\}$ ($j \ge i$): requires $\{b_j\} \in P(u)$, contradicting $(H_i)(2)$ since $b_j \in V_{\ge i}$.
    - $S_j = \{\neg c_{j-1}, a_j, b_j\}$ ($j > i$): requires $\{c_{j-1}\} \in P(u)$, contradicting $(H_i)(2)$ since $j - 1 \ge i$ implies $c_{j-1} \in V_{\ge i}$.
    - Hence the premise clause **must** be $C = S_i$ ($S_1 = \{a_1, b_1\}$ if $i = 1$, or $S_i = \{\neg c_{i-1}, a_i, b_i\}$ if $i \ge 2$), and $x \in \{a_i, b_i\}$.
    - Moreover, the rule **cannot be `(N1)`**: by the observation above, every negative-unit side premise used in `(N1)` is derived, so `(N1)` on $S_i$ deriving $\{a_i\}$ requires $b_i \in N(u)$, and deriving $\{b_i\}$ requires $a_i \in N(u)$, both contradicting $(H_i)(2)$ since $a_i, b_i \in V_{\ge i}$.
    - Therefore the rule at $u$ **must be `(N2)`** on $S_i$, branching into two children $u_+$ (adding $\{x\}$) and $u_-$ (adding $\{\neg x\}$).

    Let $\{y\} := \{a_i, b_i\} \setminus \{x\}$. Define two assignments $\alpha_+, \alpha_- : P_k \to \{0, 1\}$ that coincide with $\alpha$ on $P_k \setminus V_{\ge i}$, and on $V_{\ge i}$ set:
    $$\alpha_+(x) := 1,\;\; \alpha_+(y) := 0,\;\; \alpha_+(c_i) := 1, \qquad \alpha_-(x) := 0,\;\; \alpha_-(y) := 1,\;\; \alpha_-(c_i) := 1,$$
    and $\alpha_+(v) := \alpha_-(v) := 1$ for every $v \in V_{\ge i + 1}$ (when $i < k$).

    Both $\alpha_+$ and $\alpha_-$ satisfy every clause of $\Gamma_k \setminus \{Z_k\}$:
    - Clauses in layers $< i$: involve only variables in $P_k \setminus V_{\ge i}$, where $\alpha_\pm$ agree with $\alpha \models \Gamma_k \setminus \{Z_k\}$.
    - $S_i$: satisfied because $\alpha_+(x) = 1$ and $\alpha_-(y) = 1$ (regardless of $c_{i-1}$ when $i \ge 2$).
    - $L_i, R_i$: satisfied because $\alpha_\pm(c_i) = 1$.
    - Clauses $S_j, L_j, R_j$ for $j > i$: satisfied because $\alpha_\pm(a_j) = \alpha_\pm(b_j) = \alpha_\pm(c_j) = 1$.

    Furthermore, because $(P(u) \cup N(u)) \cap V_{\ge i} = \emptyset$, $\alpha_+$ agrees with $(P(u_+), N(u_+))$ (including $\alpha_+(x) = 1$) and $\alpha_-$ agrees with $(P(u_-), N(u_-))$ (including $\alpha_-(x) = 0$).
    - **If $i = k$:** both $u_+$ and $u_-$ have $P \cap N = \emptyset$ (witnessed by $\alpha_+, \alpha_-$) and $c_k \notin P$ (since $c_k \neq x$ and $c_k \notin P(u)$). Thus neither $u_+$ nor $u_-$ is a closed leaf, so $\ell(u_+) \ge 1$ and $\ell(u_-) \ge 1$, giving $\ell(u) = \ell(u_+) + \ell(u_-) \ge 2 = 2^{k - k + 1}$.
    - **If $i < k$:** since $x \in \{a_i, b_i\}$ is disjoint from $V_{\ge i + 1}$, both $u_+$ and $u_-$ satisfy $(P(u_\pm) \cup N(u_\pm)) \cap V_{\ge i + 1} = \emptyset$, so both $u_+$ and $u_-$ satisfy $(H_{i+1})$. By the outer induction hypothesis at level $i + 1$, we have $\ell(u_+) \ge 2^{k - i}$ and $\ell(u_-) \ge 2^{k - i}$, giving
      $$\ell(u) = \ell(u_+) + \ell(u_-) \ge 2^{k - i} + 2^{k - i} = 2^{k - i + 1}.$$

This completes the induction. At the root $r$ of $\mathcal{T}$, we have $P(r) = N(r) = \emptyset$; the all-$1$ assignment satisfies every clause of $\Gamma_k \setminus \{Z_k\}$ (each contains a positive literal), so $r$ satisfies $(H_1)$. Therefore $\mathcal{T}$ has at least $\ell(r) \ge 2^k$ leaves (and hence bit-size at least $2^k$). $\square$

---

### Completion of the Proof
For every $k \ge 1$, $\Gamma_k \vdash_M \bot$ has an `OTAB`-tableau of size $O(k \log k)$ (or $O(k^2 \log k)$ duplicating every branch) by Claim 2, whereas every MM-closed `NTAB`-tableau for $\Gamma_k \vdash_M \bot$ has at least $2^k$ leaves (hence size $\ge 2^k$) by Claim 3. Since $2^k$ is not bounded by any polynomial in $O(k^2 \log k)$, $\mathrm{NTAB}$ does not simulate (nor p-simulate) $\mathrm{OTAB}$ ($\mathrm{OTAB} \not\le \mathrm{NTAB}$).

*(Exact check: `verify.py` verifies exact minimum `NTAB` rule-application counts (`(N1)` + `(N2)`) on $\Gamma_k$ for $k = 1, 2, 3, 4, 5$ as $4, 12, 28, 60, 124 = 4(2^k - 1)$ with leaf counts $2, 4, 8, 16, 32 = 2^k$ — showing the $2^k$ leaf bound is **exact**!)* $\square$
