# Exact $\Delta_2^p$-Completeness of Consistent Query Answering under Least-Squares Fixes (`arXiv:cs/0503032v3`)

- **Source:** Leopoldo Bertossi, Loreto Bravo, Enrico Franconi, and Andrei Lopatenko, *"Complexity and Approximation of Fixing Numerical Attributes in Databases Under Integrity Constraints"*, `arXiv:cs/0503032v3 [cs.DB]` (28 Oct 2005; *DBPL 2005*, pp. 262–278, `doi:10.1007/11601524_17`; journal version *"The complexity and approximation of fixing numerical attributes in databases under integrity constraints"*, *Information Systems* **33**(4–5), June 2008, pp. 407–434, `doi:10.1016/j.is.2008.01.005`, where Theorem 3(b), p. 416, retains the $\Pi_2^P$ / $\Delta_2^P$-hard gap and p. 417 explicitly states *"It is still open to close the gap between the lower and upper data complexity bounds for CQA."*). Age: **21.1 yr** from `cs/0503032v3` (**18.5 yr** from *Inf. Syst.* 2008).
- **Exact complexity gap closed (Theorem 4(b), p. 9; proof pp. 22–23):**
  > *"Theorem 4. For a fixed set $\mathrm{IC}$ of extended linear denials: (a) The problem $\mathrm{Fix}(\mathrm{IC})$ of checking if an instance is an LS-fix is $\mathrm{coNP}$-complete, and (b) $\mathrm{CQA}$ under skeptical semantics is in $\Pi_2^p$, and, for ground atomic queries, $\Delta_2^p$-hard."*
  (And Theorem 5, p. 9, proves only $\mathrm{coNP}$-hardness for $\mathrm{sum}$ aggregate comparison queries under brave semantics and linear denials.)

## 1. Main Theorem

Fix any finite relational schema $\Sigma = (\mathcal{U}, \mathcal{R}, \mathcal{B}, \mathcal{A})$ with integer fixable attributes $\mathcal{F} \subseteq \mathcal{A}$ (disjoint from primary keys $\mathcal{K}$), fixed positive rational attribute weights $(\alpha_A)_{A \in \mathcal{F}}$ (default $\alpha_A = 1$), any fixed finite set $\mathrm{IC}$ of safe (range-restricted) extended linear denials with typed integer comparisons (in fact even allowing all pairwise attribute comparisons $=, \neq, <, \le, >, \ge$ on $\mathbb{Z}$ as well as $x \,\theta\, c$), and any polynomial-time decidable Boolean query property $Q$ (in particular, all first-order, conjunctive, union-of-conjunctive, and aggregate comparison queries using $\mathrm{sum}, \mathrm{count}, \mathrm{cntd}, \mathrm{avg}, \mathrm{min}, \mathrm{max}$). Under data complexity (input database $D$ with integers encoded in binary, size $|D|$):

1. **Tight Upper Bound (Theorem A):** Both $\mathrm{CQA}(Q, \mathrm{IC}, \mathrm{Skeptical})$ and $\mathrm{CQA}(Q, \mathrm{IC}, \mathrm{Brave})$ belong to **$\Delta_2^p = P^{\mathrm{NP}}$** (not merely $\Pi_2^p$ or $\Sigma_2^p$!). More generally, the same holds for **any fixed integer $p \in \mathbb{Z}_{\ge 1}$** under the weighted $p$-th-power distance $\Delta_{\bar{\alpha}}(D, D') := \sum \alpha_A |v' - v|^p$ (equivalently, the weighted $L_p$ norm $(\sum \alpha_A |v' - v|^p)^{1/p}$, since $t \mapsto t^p$ is strictly increasing on $[0, \infty)$) with arbitrary fixed positive rational weights $\alpha_A > 0$.
2. **Exact Completeness (Theorem B):** There is a fixed schema and a fixed finite set $\mathrm{IC}_0$ of **pure linear denials** (using only $x \,\theta\, c$, no $x = y$ or $x \neq y$ between fixable attributes) such that:
   - $\mathrm{CQA}(Q_{\mathrm{atom}}, \mathrm{IC}_0, \mathrm{Skeptical})$ and $\mathrm{CQA}(Q_{\mathrm{atom}}, \mathrm{IC}_0, \mathrm{Brave})$ are **$\Delta_2^p$-complete** for the fixed ground atomic sentence $Q_{\mathrm{atom}} := \mathrm{Var}(\mathrm{last}, 1, 0, 1)$ (and for the open atomic query $\mathrm{Var}(x, y, z, w)$);
   - $\mathrm{CQA}(Q_{\mathrm{sum}}, \mathrm{IC}_0, \mathrm{Skeptical})$ and $\mathrm{CQA}(Q_{\mathrm{sum}}, \mathrm{IC}_0, \mathrm{Brave})$ are **$\Delta_2^p$-complete** for the aggregate comparison query $Q_{\mathrm{sum}} : q(\mathrm{sum}(\mathrm{tr})),\, \mathrm{sum}(\mathrm{tr}) \ge 1$ with $q(\mathrm{sum}(\mathrm{tr})) \leftarrow \mathrm{Var}(\mathrm{last}, \mathrm{tr}, \mathrm{fa}, w)$ (strengthening Theorem 5's $\mathrm{coNP}$-hardness for linear denials; note $\mathrm{IC}_0$ is non-local under Def. 5, since `tr < 0` and `tr > 1` are forbidden).
   - *(Note: Even $\mathrm{majority}$ semantics is $\Delta_2^p$-hard on $\mathrm{IC}_0$ because the LS-fix is unique.)*
3. **Self-contained repairs to `cs/0503032v3` proofs:** Along the way we fix four defects in `cs/0503032v3`'s proofs (*Inf. Syst.* 2008 already fixed (ii) and (iv), changed (i) to $a = |\mathcal{A}|$ on p. 412—still missing the factor $n$—and left (iii) unfixed on p. 417):
   - *(i) Attribute bound (Theorem 3(a), pp. 20–21):* replaces the missing-factor bound $+n+1$ (whose $n_1$ also omitted rigid integer attributes in $D$) with $+n|\mathcal{F}|+1$ via an exact pigeonhole gap-shifting proof (Lemma 1) that simultaneously preserves $=, \neq, <, \le, >, \ge$ and handles negative initial values/constants and unequal weights $\alpha_A > 0$.
   - *(ii) $L_2$ squared weights (Theorem 4(b), p. 22):* under $L_2$, clearing $w = 2^{n-i}$ costs $4^{n-i}$ (not $2^{n-i}$); still strictly super-increasing since $4^{n-k} = 1 + 3 \sum_{j=k+1}^n 4^{n-j} > \sum_{j=k+1}^n 4^{n-j}$.
   - *(iii) Unsatisfiable $\psi$ (Theorem 4(b), pp. 22–23):* when $\psi$ is unsatisfiable, $\mathrm{Fix}(D, \mathrm{IC}) = \emptyset$, making skeptical CQA vacuously `yes` rather than `no`. Adding a single `Aux(k, s, w_s)` fallback flag (with `Aux`-only cost $1 + 4^n$; total fallback fix cost $1 + 4^n + n + \sum_{i=1}^n 4^{n-i}$) and denial $\neg(\mathrm{Aux}(k, 1, w_s) \land \mathrm{Var}(\mathrm{id}, 1, \mathrm{fa}, w))$ guarantees a unique LS-fix with $\mathrm{tr} = 0$ on all variables whenever $\psi$ is unsatisfiable.
   - *(iv) Bounds on `tr, fa` and typo `v3 ≠ x'_3` (Theorem 4(b), p. 22):* explicitly constrains $0 \le \mathrm{tr}, \mathrm{fa} \le 1$ so values $\ge 2$ cannot evade the 8 non-extended clause denials, and uses pure linear denials replacing the typoed constraint 4 (which also had arity-3 `Var(_, v_1, x'_1)`).

## 2. Proof of Theorem A ($\Delta_2^p$ Upper Bound)

Let $D$ be an input database with $n$ tuples total across all relations in $\mathcal{R}$, and suppose $D \models \mathcal{K}$ (Definition 2 precondition, checked first in polynomial time; if $D \not\models \mathcal{K}$, no fix exists). Let $L := n \cdot |\mathcal{F}|$ be the number of fixable cells $(\bar{k}, R, A)$ ($A \in \mathcal{F}$). Let
$$m_0 := \max\!\bigl(\{0\} \cup \{|v| : v \in \mathbb{Z} \text{ appears in } D\} \cup \{|c| : c \in \mathbb{Z} \text{ appears in } \mathrm{IC}\}\bigr), \qquad M_0 := m_0 + L + 1.$$
(If $L = 0$, the only candidate instance is $D$ itself, so checking $D \models \mathrm{IC}$ and $D \models Q$ runs in polynomial time.) Assume $L \ge 1$.

**Lemma 1 (Exact Box Bound for LS-Fixes).** Every LS-fix $D^*$ of $D$ with respect to $\mathrm{IC}$ (under any $L_p$ distance, $p \ge 1$, with arbitrary positive weights $\alpha_A > 0$, even when $\mathrm{IC}$ allows all comparisons $=, \neq, <, \le, >, \ge$ among attributes and constants) satisfies $|D^*(\bar{k}, R, A)| \le M_0$ for every fixable cell $(\bar{k}, R, A)$.

*Proof.* Suppose for contradiction that some fixable cell in $D^*$ has value $> M_0$ (the case $< -M_0$ is completely symmetric). Let $v_1 < v_2 < \dots < v_r$ be all distinct integer values strictly greater than $m_0$ occurring in fixable cells of $D^*$. Because there are $L$ fixable cells total, $1 \le r \le L$. Set $v_0 := m_0$. Since $v_r > M_0 = m_0 + L + 1$, we have
$$\sum_{j=1}^{r} (v_j - v_{j-1}) = v_r - v_0 \ge L + 2 > r,$$
so by the pigeonhole principle there exists $j \in \{1, \dots, r\}$ such that $v_j - v_{j-1} \ge 2$.

Define $D^{**}$ from $D^*$ by replacing every cell value $y \ge v_j$ with $y - 1$, leaving all values $\le v_{j-1}$ (in particular, all rigid attribute values, which come from $D$ and thus lie in $[-m_0, m_0]$) unchanged.
- *Preservation of keys and rigid attributes:* Every rigid attribute lies in $[-m_0, m_0]$ and is untouched; thus $D^{**}$ shares the schema, keys, and rigid attributes of $D$.
- *Preservation of $\mathrm{IC}$:* Every constant $c$ in $\mathrm{IC}$ satisfies $c \le m_0 = v_0 \le v_{j-1}$. For any two values $x, y$ occurring in cells of $D^*$ or as constants in $\mathrm{IC}$:
  - if $x, y \le v_{j-1}$, neither changes;
  - if $x, y \ge v_j$, both decrease by $1$, preserving their exact order and equality;
  - if $x \le v_{j-1}$ and $y \ge v_j$, then $y - 1 \ge v_j - 1 \ge v_{j-1} + 1 > v_{j-1} \ge x$, so $x < y - 1$ still holds.
  Hence every atomic comparison ($=, \neq, <, \le, >, \ge$) has the exact same truth value in $D^{**}$ as in $D^*$, so $D^{**} \models \mathrm{IC}$.
- *Strict distance decrease:* At least one fixable cell has value $v_r \ge v_j$ and is shifted. Every shifted cell $(\bar{k}, R, A)$ is fixable (as rigid values lie in $[-m_0, m_0]$) and had original value $v_{\mathrm{orig}}$ in $D$ satisfying $v_{\mathrm{orig}} \le m_0 \le v_{j-1} < y - 1 < y$, so $|(y - 1) - v_{\mathrm{orig}}|^p < |y - v_{\mathrm{orig}}|^p$. Since all $\alpha_A > 0$, we obtain $\Delta_{\bar{\alpha}}(D, D^{**}) < \Delta_{\bar{\alpha}}(D, D^*)$, contradicting that $D^*$ is an LS-fix.

The symmetric case (a fixable cell $< -M_0$) takes $w_1 > w_2 > \dots > w_r$ below $w_0 := -m_0$, finds $j$ with $w_{j-1} - w_j \ge 2$, and shifts every cell value $\le w_j$ up by $1$, yielding the same contradiction. $\square$

*(Scaling for rational weights and fixed integer $p \in \mathbb{Z}_{\ge 1}$.)* Fix an integer $p \in \mathbb{Z}_{\ge 1}$ (minimizing $\Delta_{\bar{\alpha}}(D, D') = \sum_{R \in \mathcal{R},\, A \in \mathcal{F} \cap \mathrm{att}(R)} \alpha_A |D' - D|^p$ gives the exact same minimizers as $(\Delta_{\bar{\alpha}})^{1/p}$). Let $q_\alpha \in \mathbb{Z}_{>0}$ be a common denominator of the fixed rational weights $(\alpha_A)_{A \in \mathcal{F}}$, and set $\tilde{\alpha}_A := q_\alpha \alpha_A \in \mathbb{Z}_{>0}$. Because $p$ is a positive integer and every fixable value is an integer, multiplying $\Delta_{\bar{\alpha}}$ by $q_\alpha > 0$ leaves the set of LS-fixes unchanged and makes every distance $\Delta_{\tilde{\alpha}}(D, D')$ a nonnegative integer in $[0, \Delta_{\max}]$ for all $D'$ with fixable cells in $[-M_0, M_0]$, where
$$\Delta_{\max} := \sum_{R \in \mathcal{R},\, A \in \mathcal{F} \cap \mathrm{att}(R)} |\mathrm{val}(\mathcal{K}_R)| \cdot \tilde{\alpha}_A \cdot (2 M_0)^p$$
(for $L_2$, $p = 2$). Note that Proposition 1 extends immediately to every fixed integer $p \in \mathbb{Z}_{\ge 1}$ and fixed $\alpha_A > 0$, because $\{D'' : \Delta_{\tilde{\alpha}}(D, D'') \le \Delta_{\max}\}$ is finite (so every nonempty set of fixes attains a minimum, and Lemma 1 keeps all minimizers in $[-M_0, M_0]$). Because $D$ encodes integers in binary and $\mathrm{IC}$ is fixed, $m_0 \le 2^{|D|} + c_{\mathrm{IC}}$ (for a constant $c_{\mathrm{IC}}$), $M_0 = m_0 + L + 1 \le 2^{O(|D|)}$, and $\Delta_{\max}$ has $O(|D|)$ bits (for fixed $\mathcal{R}, \mathcal{F}, \bar{\alpha}, p \in \mathbb{Z}_{\ge 1}$).

**The $\Delta_2^p = P^{\mathrm{NP}}$ algorithm.** Define the $\mathrm{NP}$ decision problems (with $\mathrm{IC}$, $\Sigma$, $\bar{\alpha}$, $Q$ fixed):
- $\mathcal{O}_{\mathrm{feas}}(D, K) :\equiv \exists D'$ (same keys and rigid attributes as $D$, all fixable attributes in $[-M_0, M_0]$) such that $D' \models \mathrm{IC}$ and $\Delta_{\tilde{\alpha}}(D, D') \le K$.
  *(Membership in $\mathrm{NP}$: each fixable value in $[-M_0, M_0]$ has $O(|D|)$ bits, so $D'$ has polynomial size; checking $D' \models \mathrm{IC}$ takes time $O(n^m)$ where $m$ is the max number of atoms in a denial of fixed $\mathrm{IC}$; computing $\Delta_{\tilde{\alpha}}(D, D') \le K$ uses exact polynomial-bit integer arithmetic.)*
- $\mathcal{O}_{\mathrm{bad}}(D, K) :\equiv \exists D'$ (same keys and rigid attributes as $D$, all fixable attributes in $[-M_0, M_0]$) such that $D' \models \mathrm{IC}$, $\Delta_{\tilde{\alpha}}(D, D') \le K$, and $D' \not\models Q$.
- $\mathcal{O}_{\mathrm{good}}(D, K) :\equiv \exists D'$ (same keys and rigid attributes as $D$, all fixable attributes in $[-M_0, M_0]$) such that $D' \models \mathrm{IC}$, $\Delta_{\tilde{\alpha}}(D, D') \le K$, and $D' \models Q$.
  *(Both $\mathcal{O}_{\mathrm{bad}}$ and $\mathcal{O}_{\mathrm{good}}$ lie in $\mathrm{NP}$ because $Q$ is polynomial-time decidable on $D'$.)*

Given $D$:
1. Query $\mathcal{O}_{\mathrm{feas}}(D, \Delta_{\max})$. By Lemma 1 and Proposition 1, $\mathrm{Fix}(D, \mathrm{IC}) \neq \emptyset$ iff this returns `yes`. If `no`, return `yes` for skeptical CQA (vacuously true) and `no` for brave CQA (vacuously false).
2. Otherwise, binary search over $K \in [0, \Delta_{\max}]$ using $\lceil \log_2(\Delta_{\max} + 1) \rceil = O(|D|)$ adaptive queries to $\mathcal{O}_{\mathrm{feas}}(D, \mathrm{mid})$ to find the exact minimum integer $\mathrm{OPT} := \min\{\Delta_{\tilde{\alpha}}(D, D') : D' \text{ is a fix of } D \text{ in } [-M_0, M_0]\}$. By Lemma 1, $\mathrm{OPT}$ is the global minimum distance over all fixes in $\mathbb{Z}$, so $D' \in \mathrm{Fix}(D, \mathrm{IC}) \iff (D' \text{ is a fix of } D \text{ in } [-M_0, M_0] \land \Delta_{\tilde{\alpha}}(D, D') \le \mathrm{OPT})$.
3. For **skeptical** CQA, query $\mathcal{O}_{\mathrm{bad}}(D, \mathrm{OPT})$ and return the negated answer. For **brave** CQA, query $\mathcal{O}_{\mathrm{good}}(D, \mathrm{OPT})$ and return the answer.

Total running time is polynomial in $|D|$ with $O(|D|)$ adaptive calls to an $\mathrm{NP}$ oracle, so both problems belong to $P^{\mathrm{NP}} = \Delta_2^p$. $\square$

*(Remark: The same algorithm applies verbatim to open queries $(D, \bar{t})$ by substituting $\bar{t}$ into $Q$, and to all $\mathrm{sum}, \mathrm{count}, \mathrm{cntd}, \mathrm{avg}, \mathrm{min}, \mathrm{max}$ aggregate comparison queries since evaluating such a query on a fixed instance $D'$ takes polynomial time — handling empty groups $c = 0$ for $\mathrm{avg}$ explicitly in $O(1)$ and using exact cross-multiplication for $c \ge 1$.)*

## 3. Proof of Theorem B ($\Delta_2^p$-Completeness for Fixed Pure Linear Denials)

We reduce from $\mathrm{LEXMAX\text{-}3SAT}$ (Krentel 1988, *JCSS* 36(3):490–509, Theorem 3.4): given a $3\mathrm{CNF}$ formula $\psi(X_1, \dots, X_n) = C_1 \land \dots \land C_m$ ($n \ge 1$; each clause has exactly $3$ literals, padded by repeating a literal if needed), decide whether $\psi$ is satisfiable **and** $X_n = 1$ in the lexicographically maximum satisfying assignment $\alpha^* = (\alpha^*_1, \dots, \alpha^*_n) \in \{0, 1\}^n$ (where $X_1$ is most significant and $X_n$ is least significant).

**Fixed schema and weights ($\alpha_A = 1$, $L_2$ squared distance $\Delta$).**
- $\mathrm{Var}(\mathrm{id}, \mathrm{tr}, \mathrm{fa}, w)$: primary key $\{\mathrm{id}\}$ (rigid), fixable integer attributes $\{\mathrm{tr}, \mathrm{fa}, w\}$.
- $\mathrm{Cl}(\mathrm{cid}, v_1, b_1, v_2, b_2, v_3, b_3)$: primary key $\{\mathrm{cid}\}$, all attributes rigid.
- $\mathrm{Aux}(k, s, w_s)$: primary key $\{k\}$ (rigid), fixable integer attributes $\{s, w_s\}$.

**Fixed set $\mathrm{IC}_0$ of 19 pure linear denials** (every built-in atom has the form $x \,\theta\, c$ with constant $c \in \{0, 1\}$):
1. Bounds ($6$ denials): $\mathrm{tr} < 0$, $\mathrm{tr} > 1$, $\mathrm{fa} < 0$, $\mathrm{fa} > 1$ on $\mathrm{Var}$; $s < 0$, $s > 1$ on $\mathrm{Aux}$.
2. Boolean choice ($2$ denials): $\neg(\mathrm{Var}(\mathrm{id}, \mathrm{tr}, \mathrm{fa}, w) \land \mathrm{tr} < 1 \land \mathrm{fa} < 1)$ and $\neg(\mathrm{Var}(\mathrm{id}, \mathrm{tr}, \mathrm{fa}, w) \land \mathrm{tr} > 0 \land \mathrm{fa} > 0)$.
3. Weight penalties ($2$ denials):
   - $\neg(\mathrm{Var}(\mathrm{id}, \mathrm{tr}, \mathrm{fa}, w) \land \mathrm{fa} = 1 \land w > 0)$;
   - $\neg(\mathrm{Aux}(k, s, w_s) \land s = 1 \land w_s > 0)$.
4. Clause enforcement when $s = 0$ ($8$ denials, one per $(b_1, b_2, b_3) \in \{0, 1\}^3$):
   $$\forall \dots\,\neg\bigl(\mathrm{Aux}(k, 0, w_s) \land \mathrm{Cl}(\mathrm{cid}, v_1, b_1, v_2, b_2, v_3, b_3) \land \mathrm{Var}(v_1, 1 - b_1, f_1, w_1) \land \mathrm{Var}(v_2, 1 - b_2, f_2, w_2) \land \mathrm{Var}(v_3, 1 - b_3, f_3, w_3)\bigr).$$
5. Fallback cleanup when $s = 1$ ($1$ denial):
   $$\forall \dots\,\neg\bigl(\mathrm{Aux}(k, 1, w_s) \land \mathrm{Var}(\mathrm{id}, 1, \mathrm{fa}, w)\bigr).$$

**Polynomial-time reduction.** Given $\psi(X_1, \dots, X_n) = C_1 \land \dots \land C_m$, build database $D_\psi$:
- In $\mathrm{Var}$: for $i = 1, \dots, n$, insert $(\mathrm{name}(i), 0, 0, 2^{n-i})$, where $\mathrm{name}(i) = X_i$ for $i < n$ and $\mathrm{name}(n) = \mathrm{last}$ (binary size of $2^{n-i}$ is $O(n)$).
- In $\mathrm{Cl}$: for each clause $C_j = \ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3}$, insert $(C_j, \mathrm{name}(i_{j,1}), b_{j,1}, \mathrm{name}(i_{j,2}), b_{j,2}, \mathrm{name}(i_{j,3}), b_{j,3})$, where $b_{j,r} = 1$ if $\ell_{j,r} = +X_{i_{j,r}}$ and $b_{j,r} = 0$ if $\ell_{j,r} = \neg X_{i_{j,r}}$.
- In $\mathrm{Aux}$: insert the single tuple $(0, 0, 2^n)$.

Clearly $D_\psi$ is constructed in polynomial time.

**Correctness.** Consider any fix $D'$ of $D_\psi$ with respect to $\mathrm{IC}_0$.
- By denials (1)–(2), $s \in \{0, 1\}$, and for every $i \in \{1, \dots, n\}$, $(\mathrm{tr}_i, \mathrm{fa}_i) \in \{(1, 0), (0, 1)\}$; write $\alpha_i := \mathrm{tr}_i \in \{0, 1\}$.
- Every $\mathrm{Var}$ tuple incurs squared change $1$ from $(\mathrm{tr}_i, \mathrm{fa}_i)$ regardless of $\alpha_i$.
  - If $\alpha_i = 1$ ($\mathrm{fa}_i = 0$), denial (3) imposes no constraint on $w_i$, so minimal cost sets $w_i = 2^{n-i}$ (extra cost $0$).
  - If $\alpha_i = 0$ ($\mathrm{fa}_i = 1$), denial (3) forces $w_i \le 0$, so minimal cost sets $w_i = 0$ (extra cost $(2^{n-i})^2 = 4^{n-i}$).
- **Case $s = 0$:** Denial (3) imposes no constraint on $w_s$, so minimal cost sets $w_s = 2^n$ (cost $0$ on $\mathrm{Aux}$). Denial (4) forbids any clause $C_j$ whose three literals all evaluate to false under $\alpha$ (since $+X_{i}$ is false iff $\alpha_i = 0 = 1 - b$, and $\neg X_i$ is false iff $\alpha_i = 1 = 1 - b$). Thus the minimum-cost fixes with $s = 0$ are in bijection with satisfying assignments $\alpha$ of $\psi$, with exact distance
  $$\Delta(D_\psi, D_\alpha) = n + \sum_{i=1}^n (1 - \alpha_i)\,4^{n-i}.$$
- **Case $s = 1$:** Denial (3) forces $w_s \le 0$ (minimal cost sets $w_s = 0$, giving cost $1^2 + (2^n)^2 = 1 + 4^n$ on $\mathrm{Aux}$), and denial (5) forces $\alpha_i = 0$ ($\mathrm{fa}_i = 1, w_i = 0$) for all $i \in \{1, \dots, n\}$. Thus the unique minimum-cost fix $D_{\mathrm{fb}}$ with $s = 1$ always exists (guaranteeing $\mathrm{Fix}(D_\psi, \mathrm{IC}_0) \neq \emptyset$!), has $\mathrm{Var}(\mathrm{last}, 0, 1, 0)$, and has distance
  $$\Delta(D_\psi, D_{\mathrm{fb}}) = 1 + 4^n + n + \sum_{i=1}^n 4^{n-i}.$$

Now compare the two cases:
- **If $\psi$ is unsatisfiable:** No $s = 0$ fix exists, so $D_{\mathrm{fb}}$ is the **unique** LS-fix of $D_\psi$. In $D_{\mathrm{fb}}$, $\mathrm{Var}(\mathrm{last}, 1, 0, 1)$ is false and $\mathrm{sum}(\mathrm{tr})$ over $\mathrm{id} = \mathrm{last}$ is $0 < 1$.
- **If $\psi$ is satisfiable:** Every $s = 0$ fix $D_\alpha$ has distance $\Delta(D_\psi, D_\alpha) \le n + \sum_{i=1}^n 4^{n-i} < 1 + 4^n + n + \sum_{i=1}^n 4^{n-i} = \Delta(D_\psi, D_{\mathrm{fb}})$, so every LS-fix has $s = 0$. Moreover, for any two distinct assignments $\alpha, \beta \in \{0, 1\}^n$ with $\alpha >_{\mathrm{lex}} \beta$, let $k \in \{1, \dots, n\}$ be the smallest index where $\alpha_k \neq \beta_k$; then $\alpha_k = 1, \beta_k = 0$, and
  $$\Delta(D_\psi, D_\beta) - \Delta(D_\psi, D_\alpha) = 4^{n-k} + \sum_{i=k+1}^n (\alpha_i - \beta_i)\,4^{n-i} \ge 4^{n-k} - \sum_{i=k+1}^n 4^{n-i} = 4^{n-k} - \frac{4^{n-k} - 1}{3} = \frac{2 \cdot 4^{n-k} + 1}{3} > 0.$$
  Hence the **unique** LS-fix is $D_{\alpha^*}$, where $\alpha^*$ is the unique lexicographically maximum satisfying assignment of $\psi$. In $D_{\alpha^*}$, the tuple for $\mathrm{last}$ is $(\mathrm{last}, 1, 0, 1)$ iff $\alpha^*_n = 1$ (since $2^{n-n} = 1$), and $\mathrm{sum}(\mathrm{tr})$ over $\mathrm{id} = \mathrm{last}$ is $\alpha^*_n \ge 1$ iff $\alpha^*_n = 1$.

Because the LS-fix is **unique** in both cases, skeptical, brave, and majority semantics all coincide on $D_\psi$, answering `yes` iff $\psi \in \mathrm{LEXMAX\text{-}3SAT}$. Combined with Theorem A, $\mathrm{CQA}(Q_{\mathrm{atom}}, \mathrm{IC}_0, S)$ and $\mathrm{CQA}(Q_{\mathrm{sum}}, \mathrm{IC}_0, S)$ are $\Delta_2^p$-complete for $S \in \{\mathrm{Skeptical}, \mathrm{Brave}\}$ (and $\Delta_2^p$-hard for $S = \mathrm{Majority}$). $\square$

*(Remark on $L_1$ distance: keeping $w_i = 2^{n-i}$ under $L_1$ gives $|0 - 2^{n-i}| = 2^{n-i}$ and $2^{n-k} - (2^{n-k} - 1) = 1 > 0$, yielding the exact same $\Delta_2^p$-completeness under $L_1$ as well.)*

## 4. Verification Receipt

- `verify.py` (strict pure-integer AST-audited, `imports == {'ast', 'sys'}`, zero floats, only `Add/Sub/Mult`, zero division/mod/bitwise) checks:
  1. Lemma 1 gap-shifting construction across 12 adversarial cases (positive/negative values beyond $M_0$, duplicate values above $M_0$, tight unit gaps forcing interior shift, rigid attribute equality, extended comparisons $=, \neq, <, \le, >, \ge$, unequal positive weights $\alpha_A$, and $L_1$ & $L_2$).
  2. Theorem A $\Delta_2^p$ binary-search algorithm against brute-force enumeration over hand-picked boxes (not full $[-M_0, M_0]^L$) on: Example 5 (`cs/0503032v3` p. 6, $\Delta = 10$, 2 LS-fixes, box `[(15,18), (50,52), (16,18), (50,51), (25,27), (25,26)]` with `432` points over the 6 fixable cells of $t_1, t_2, t_4, t_5$, omitting already-consistent tuples $t_3, t_6$); infeasible Example 6 (`IC_1`, box `[0, 4]^3`, `125` points); and a negative extended denial (`orig = (-2, 1, 0)`) with $x \neq y$, $x < z$, and $y \ge -1$ under unequal weights $\alpha_A = (3, 1, 2)$ on box `[-4, 3]^3` (`512` points).
  3. Theorem B fixed 19-denial schema $\mathrm{IC}_0$ across `91` `3CNF` cases (`4` at $n=1$, `57` at $n=2$, `30` structured cases at $n=3$: `21` $\alpha^*_n=1$, `8` $\alpha^*_n=0$, `1` UNSAT; including unique SAT, ties at $X_1, X_2$, repeated-literal clauses), verifying uniqueness of the LS-fix, exact distance identities, fallback cleanup on UNSAT, equivalence of `skeptical`, `brave`, `majority`, $Q_{\mathrm{atom}}$, and $Q_{\mathrm{sum}}$, and strict super-increasing gap identity $3 \cdot 4^{n-k} - (4^{n-k} - 1) = 2 \cdot 4^{n-k} + 1 > 0$ for $n = 1..20$.

## 5. Non-Claims

- Does **not** claim $\Delta_2^p$-membership for non-integer real $p \ge 1$ (e.g., $p = 3/2$), $L_\infty$, binary-encoded/unfixed $p$, real-valued fixable attributes ($\mathbb{R}$), aggregation constraints, general arithmetic constraints (e.g., $x + y \le c$), combined complexity, or a $\Delta_2^p$ upper bound for majority semantics (majority is shown $\Delta_2^p$-hard only). Does **not** claim $\Delta_2^p$-hardness for *local* denials (Def. 5).
- Not formalized in Lean or another proof assistant; internal audit only, not external peer review.
