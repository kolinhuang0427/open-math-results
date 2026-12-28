# Proof: Constraint Solving for Unary Knuth–Bendix Orders Is in $\mathrm{P}$

## Theorem

Let $\Sigma = \Sigma_1 \cup \Sigma_0$ be any fixed finite signature consisting of unary function symbols $\Sigma_1$ and constants $\Sigma_0 \neq \emptyset$. Let $w : \Sigma \to \mathbb{N}$ be any fixed admissible weight function ($w(c) > 0$ for all $c \in \Sigma_0$, and at most one symbol $f \in \Sigma_1$ has $w(f) = 0$), and let $\gg$ be any fixed total precedence on $\Sigma$ compatible with $w$ ($f$ is $\gg$-greatest if present). Let $\succ$ be the resulting Knuth–Bendix order on $\mathrm{TA}(\Sigma)$.

Then the ordering constraint satisfiability problem — given a finite conjunction $C$ of atomic formulas $s =_{\mathrm{TA}} t$ and $s \succ t$ over $\Sigma$ and variables $x_1, \dots, x_n$, decide whether there exists a grounding substitution $\theta$ into $\mathrm{TA}(\Sigma)$ satisfying $C$ (and construct one if so) — is solvable in **deterministic polynomial time** in $|C|$.

*(Remark: Non-strict atoms $s \succeq t$ can also be included without changing the result, as noted in Section 6.)*

*(Remark on lower bound / completeness: Note that the open problem asks to "describe the complexity of the constraint solving problem for Knuth–Bendix orders in the case of signatures consisting of unary function symbols and constants" (`L2305–2307`), contrasting with Theorem~\ref{thm:KBOisNPcomp} (NP-complete for some general signatures) and the constants-only lemma (`L2016–2020`, in $\mathrm{P}$). Here we establish membership in $\mathrm{P}$ for every fixed unary signature, weight function, and compatible precedence. We do not claim $\mathrm{P}$-completeness.)*

---

## Notation

Write $\Sigma_1^+ := \{g \in \Sigma_1 : w(g) > 0\}$. Write `has_f` for the boolean predicate $\exists f \in \Sigma_1$ with $w(f) = 0$; if `has_f` holds, $f$ denotes this unique symbol (the $\gg$-maximum element of $\Sigma$).

Every term over $\Sigma$ has the unique form $u(a)$ where $u \in \Sigma_1^*$ is a finite word of unary symbols (read outermost-first: $(g u')(a) = g(u'(a))$, $\varepsilon(a) = a$) and $a$ is either a variable $x_i$ or a constant $c \in \Sigma_0$. Write $w(u) := \sum_{g \in u} w(g)$ (sum over letters with multiplicity), so $|u(a)| = w(u) + |a|$.

On ground terms $s = u(c_1)$ and $t = v(c_2)$ of equal weight $|s| = |t|$, the Knuth–Bendix order coincides with strict lexicographic order on the finite symbol strings $u c_1$ and $v c_2$ ordered by $\gg$:
$$s \succ t \iff (|s| > |t|) \;\lor\; \bigl(|s| = |t| \text{ and } u c_1 \succ_{\mathrm{lex}} v c_2\bigr).$$
In particular, $\succ$ is strictly monotonic: $s \succ t \implies u(s) \succ u(t)$, and $u(s) \succ u(t) \implies s \succ t$, for every $u \in \Sigma_1^*$.

Write $w_{\min} := \min_{c \in \Sigma_0} w(c) \ge 1$ and $w_{\max,0} := \max_{c \in \Sigma_0} w(c)$.
If $\Sigma_1^+ \neq \emptyset$, let $d := \gcd\{w(g) : g \in \Sigma_1^+\} \ge 1$. Pick a positive element $g_* \in \Sigma_1^+$ with $b_1 := w(g_*)/d$, and let $\{b_1, \dots, b_s\} = \{w(g)/d : g \in \Sigma_1^+\}$. Define
$$F_w := (b_1 - 1) \sum_{j=2}^s b_j \quad (\text{with } F_w := 0 \text{ if } s = 1),$$
and define the fixed signature constant
$$W_0 := w_{\max,0} + F_w \cdot d + d.$$

**Claim 0 (Semigroup Representation).** *For every integer $m \ge F_w$, there exists a word $z \in (\Sigma_1^+)^*$ with $w(z) = m d$. Consequently, if $\Sigma_1^+ \neq \emptyset$, then for every $W \ge W_0$ such that $W \equiv w(c) \pmod d$ for some $c \in \Sigma_0$, there exists a ground term $t \in \mathrm{TA}(\Sigma)$ of weight $W$ containing no occurrence of $f$.*

*Proof.* If $s = 1$, $b_1 = 1$ and $m = m b_1$, so $z = g_*^m$ works. For $s \ge 2$, since $\gcd(b_1, \dots, b_s) = 1$, Bézout's identity yields integers $\lambda_1, \dots, \lambda_s \in \mathbb{Z}$ with $\sum_{j=1}^s \lambda_j b_j = 1$. Multiplying by $m$ gives $m = \sum_{j=1}^s (m \lambda_j) b_j$. For each $j \in \{2, \dots, s\}$, choose the unique $r_j \in \{0, 1, \dots, b_1 - 1\}$ with $r_j \equiv m \lambda_j \pmod{b_1}$. Then $m - \sum_{j=2}^s r_j b_j$ is divisible by $b_1$ and is nonnegative because $\sum_{j=2}^s r_j b_j \le (b_1 - 1) \sum_{j=2}^s b_j = F_w \le m$. Setting $r_1 := (m - \sum_{j=2}^s r_j b_j)/b_1 \in \mathbb{N}$ gives $m = \sum_{j=1}^s r_j b_j$, so choosing $r_j$ copies of a symbol of weight $b_j d$ gives $z \in (\Sigma_1^+)^*$ with $w(z) = m d$. For $W \ge W_0$ with $W \equiv w(c) \pmod d$, we have $(W - w(c))/d \ge F_w$, so $z(c)$ is an $f$-free ground term of weight $W$. $\square$

---

## Step 1: Polynomial-Time Equality Elimination

We first eliminate all equations $s =_{\mathrm{TA}} t$ from $C$ in polynomial time, leaving an equivalent conjunction $C'$ of strict inequalities $s \succ t$ whose word lengths are linearly bounded by $|C|$.

Maintain a partial mapping $\sigma$ sending each eliminated variable $x$ either to a ground term $t_x$ or to $w_x(r_x)$ where $r_x$ is an active (uneliminated) variable and $w_x \in \Sigma_1^*$. Initialize all variables as active ($\sigma(x) = x$). Process the equations of $C$ one by one:

Given an equation $u(a) =_{\mathrm{TA}} v(b)$, apply $\sigma$ to both sides to obtain $u'(a') =_{\mathrm{TA}} v'(b')$. Let $p := \mathrm{lcp}(u', v')$ be the longest common prefix of $u'$ and $v'$, and write $u' = p \hat{u}$, $v' = p \hat{v}$. Since term algebras are free, $u'(a') =_{\mathrm{TA}} v'(b') \iff \hat{u}(a') =_{\mathrm{TA}} \hat{v}(b')$.
1. If both $a', b'$ are constants: the equation holds iff $\hat{u} a' = \hat{v} b'$ as strings; otherwise return `UNSAT`.
2. If $a'$ is a variable and $b'$ is a constant: if $\hat{u}$ is nonempty, then either $\hat{v}$ is empty (UNSAT, as a unary symbol cannot equal a constant) or $\hat{u}[0] \neq \hat{v}[0]$ (UNSAT, since $p$ was maximal). Thus $\hat{u}$ must be $\varepsilon$; set $\sigma(a') := \hat{v}(b')$ and propagate $\sigma$ into all stored values of $\sigma$.
3. If $a'$ is a constant and $b'$ is a variable: symmetric to (2).
4. If both $a', b'$ are variables:
   - If $a' = b'$: the equation holds iff $\hat{u} = \hat{v}$ (otherwise return `UNSAT`: if $\hat{u} = \varepsilon \neq \hat{v}$ or vice versa, a proper subterm cannot equal the whole term; if both nonempty, $\hat{u}[0] \neq \hat{v}[0]$).
   - If $a' \neq b'$: if both $\hat{u}, \hat{v}$ are nonempty, then $\hat{u}[0] \neq \hat{v}[0]$ and return `UNSAT`. Otherwise, without loss of generality $\hat{u} = \varepsilon$; set $\sigma(a') := \hat{v}(b')$ and propagate $\sigma$ into all stored values of $\sigma$.

**Lemma 1 (Correctness & Size Bound).** *The procedure terminates in $O(|C|^2)$ steps (or returns `UNSAT` iff no solution exists). Upon success, every active variable $r$ and every eliminated variable $x$ satisfies $|w_x| \le \sum_{e \in E} |\,|u_e| - |v_e|\,| \le |C|$ for non-ground $\sigma(x) = w_x(r_x)$ (and $|\sigma(x)|_{\text{len}} \le 1 + \sum_{e \in E} |\,|u_e| - |v_e|\,| \le |C| + 1$ for ground terms), where $E$ is the set of equations in $C$.*

*Proof.* Each processed equation either drops tautologically, rejects, or eliminates one active variable (or grounds one component). Consider the spanning forest $F_E$ of original equations $e$ that caused an elimination in cases (2), (3), or (4b). In any solution $\theta$, every equation $e : u_e(a_e) = v_e(b_e)$ forces $|\theta(a_e)|_{\text{len}} - |\theta(b_e)|_{\text{len}} = |v_e| - |u_e|$, where $|t|_{\text{len}}$ denotes the total symbol count (number of unary symbols plus $1$ for the constant). For any connected component $K$ of $F_E$:
- If $K$ contains a constant $c$, the unique tree path in $F_E$ from $c$ to any variable $x \in K$ uses each equation of $E$ at most once, so for every ground solution $\theta$ (and hence in $\sigma(x)$), $|\sigma(x)|_{\text{len}} \le 1 + \sum_{e \in E} |\,|v_e| - |u_e|\,| \le |C| + 1$.
- If $K$ contains only variables, every active root $r$ of $K$ is assigned only in case (4b) via $r = \hat{v}(r')$, so $|r|_{\text{len}} \ge |r'|_{\text{len}}$. Hence the unique remaining active root $r_K$ of $K$ has the minimum symbol count among all variables in $K$, and for every $x \in K$ with $\sigma(x) = w_x(r_K)$, the unique tree path in $F_E$ between $x$ and $r_K$ gives $|w_x| = |x|_{\text{len}} - |r_K|_{\text{len}} \le \sum_{e \in E} |\,|v_e| - |u_e|\,| \le |C|$.

Since each equation is applied at most once and substituting $\sigma$ into each remaining inequality $s \succ t$ replaces at most two variables by terms of symbol count $\le |C| + 1$, the resulting equality-free constraint $C'$ has at most $|C|$ inequalities, at most $n \le |C|$ variables, and every word $u$ occurring in $C'$ has length $|u| \le 2|C| + 1$. (And the exact syntactic substitution $\sigma$ ensures $C$ and $C'$ are equisatisfiable, with any solution of $C'$ extending uniquely via $\sigma$ to a solution of $C$.) $\square$

For the rest of the proof, replace $C$ by this equality-free conjunction of $m$ strict inequalities over variables $x_1, \dots, x_n$. Note that all parameters are bounded linearly in the original input size $|C_{\mathrm{orig}}|$:
- $\Delta_{\max} := \max\bigl(\{0\} \cup \{ |w(u) - w(v)| : u(a) \succ v(b) \text{ in } C \}\bigr) = O(|C_{\mathrm{orig}}|)$ (since $w$ is fixed),
- $G_{\max} := \max\bigl(\{0\} \cup \{ |t_c| : t_c \text{ is a ground term in } C \}\bigr) = O(|C_{\mathrm{orig}}|)$.
If `has_f` holds, also let:
- $F := \max\bigl(\{0\} \cup \{ |u|_f : u \text{ is a unary prefix of a non-ground term in } C \}\bigr) = O(|C_{\mathrm{orig}}|)$,
- $F_0 := \max\bigl(\{F\} \cup \{ \max f\text{-block length in } t_c : t_c \text{ is a ground term in } C \}\bigr) = O(|C_{\mathrm{orig}}|)$,
where $|u|_f$ counts occurrences of $f$ in $u$, and a *maximal $f$-block* of a term $f^{a_0} g_1 f^{a_1} \cdots g_r f^{a_r} c$ ($g_j \in \Sigma_1^+$, $c \in \Sigma_0$) has length $a_j \in \mathbb{N}$.

Also preprocess each inequality in $C$:
- Ground-vs-ground $t_1 \succ t_2$: evaluate directly; drop if true, return `UNSAT` if false.
- Variable-vs-variable $u(x_i) \succ v(x_j)$: let $p = \mathrm{lcp}(u, v)$ and replace $(u, v)$ by $(u', v')$ with $u = p u'$, $v = p v'$ (equivalent by monotonicity). If $i = j$:
  - if $w(u') < w(v')$, return `UNSAT`;
  - if $w(u') = w(v')$ and ($u' = \varepsilon$, or ($v' \neq \varepsilon$ and $u'[0] \ll v'[0]$)), return `UNSAT`;
  - otherwise ($w(u') > w(v')$, or $w(u') = w(v')$ and $u' \neq \varepsilon, v' = \varepsilon$ [so $u' = f^q, q \ge 1$], or $w(u') = w(v')$ and $u', v' \neq \varepsilon, u'[0] \gg v'[0]$), the constraint holds for every ground term $x_i$, so drop it.

*(Check: if $w(u') = w(v')$ and $u' \neq \varepsilon, v' = \varepsilon$, then $w(u') = 0$, so `has_f` holds and $u' = f^q$ for $q \ge 1$; for any ground term $t$, $|f^q(t)| = |t|$ and $f^q(t)$ has strictly more leading $f$'s than $t$, while $f$ is $\gg$-greatest, so $f^q(t) \succ t$ always holds!)*

Thus every remaining constraint $e \in C$ has one of three forms:
- (VV) $u(x_i) \succ v(x_j)$ with $i \neq j$, and at least one of $u, v$ is $\varepsilon$ OR $u[0] \neq v[0]$;
- (VC) $u(x_i) \succ t_c$;
- (CV) $t_c \succ v(x_j)$.

*(Note: if $n = 0$ after preprocessing, return `SAT`.)*

---

## Step 2: Finite-Slice Rank Calculus (`T_M`, `offset_M`, Contiguity)

For any integer $M \in \mathbb{N}$ (when `has_f` holds; ignore $M$ when `has_f` is false), define the subset $\mathrm{TA}_M(\Sigma) \subseteq \mathrm{TA}(\Sigma)$:
- If `has_f` is false: $\mathrm{TA}_M(\Sigma) := \mathrm{TA}(\Sigma)$ (every weight slice is finite).
- If `has_f` is true: $\mathrm{TA}_M(\Sigma)$ is the set of all ground terms $f^{a_0} g_1 f^{a_1} \cdots g_r f^{a_r} c$ ($g_j \in \Sigma_1^+$, $c \in \Sigma_0$) such that $0 \le a_j \le M$ for every $j \in \{0, \dots, r\}$.

For each weight $W \in \mathbb{N}$, let $T_M(W) := \{ t \in \mathrm{TA}_M(\Sigma) : |t| = W \}$, and let $T_M^+(W) \subseteq T_M(W)$ be the subset of terms whose outermost symbol is not $f$. Both are finite and ordered by the restriction of $\succ$. Their cardinalities obey the exact recurrence (for $W \ge 1$, with $T_M(W) = T_M^+(W) = 0$ for $W \le 0$):
$$|T_M^+(W)| = |\{c \in \Sigma_0 : w(c) = W\}| + \sum_{g \in \Sigma_1^+} |T_M(W - w(g))|,$$
$$|T_M(W)| = \begin{cases} (M + 1) \cdot |T_M^+(W)| & \text{if } \mathtt{has\_f}, \\ |T_M^+(W)| & \text{otherwise.} \end{cases}$$

For any $t \in T_M(W)$, define its **within-weight rank**
$$r_{M, W}(t) := \bigl|\{ s \in T_M(W) : s \prec t \}\bigr| \in \{0, 1, \dots, |T_M(W)| - 1\}.$$

For any word $u \in \Sigma_1^*$ (whose maximal $f$-blocks have length $\le M$ when `has_f` holds) and any $W \ge 1$ with $T_M(W) \neq \emptyset$, define $\mathrm{offset}_M(u, W) \in \mathbb{N}$ recursively as follows (writing $W_{\mathrm{tot}} := w(u) + W$):
- $\mathrm{offset}_M(\varepsilon, W) := 0$.
- If `has_f` holds and $u = f^p$ ($p \ge 1$): $\mathrm{offset}_M(f^p, W) := p \cdot |T_M^+(W)|$.
- If $u = f^p g u'$ where $p \ge 0$ ($p = 0$ if not `has_f`) and $g \in \Sigma_1^+$:
  $$\mathrm{offset}_M(u, W) := p \cdot |T_M^+(W_{\mathrm{tot}})| + \sum_{\substack{h \in \Sigma_0 \\ h \ll g}} \mathbf{1}[w(h) = W_{\mathrm{tot}}] + \sum_{\substack{h \in \Sigma_1^+ \\ h \ll g}} |T_M(W_{\mathrm{tot}} - w(h))| + \mathrm{offset}_M(u', W).$$

For a ground term $t_c = u(c) \in \mathrm{TA}_M(\Sigma)$, its rank in $T_M(|t_c|)$ is $r_M(u(c)) := \mathrm{offset}_M(u, w(c)) + \sum_{h \in \Sigma_0,\, h \ll c} \mathbf{1}[w(h) = w(c)] + \sum_{h \in \Sigma_1^+,\, h \ll c} |T_M(w(c) - w(h))|$.

**Lemma 2 (Exact Affine Shift & Additivity).** *Assume $T_M(W) \neq \emptyset$, and (if `has_f` holds) that all maximal $f$-blocks of $u \in \Sigma_1^*$ have length $\le M$ and $t \in T_M(W)$ has leading $f$-block length $a_0(t) \le M - q(u)$, where $q(u)$ is the trailing $f$-block length of $u$. Then $u(t) \in T_M(w(u) + W)$ and:*
1. *(Exact Affine Shift)* $r_{M, w(u) + W}(u(t)) = \mathrm{offset}_M(u, W) + r_{M, W}(t)$.
2. *(Additivity)* *For any $u_1, u_2 \in \Sigma_1^*$ with maximal $f$-blocks of $u_1 u_2$ of length $\le M$,*
   $$\mathrm{offset}_M(u_1 u_2, W) = \mathrm{offset}_M(u_1, w(u_2) + W) + \mathrm{offset}_M(u_2, W).$$

*Proof.* (1) By induction on the number of $\Sigma_1^+$ symbols in $u$.
- Base $u = \varepsilon$: trivial.
- Base $u = f^p$ (`has_f` true, $p \ge 1$): write $t = f^a(t^+)$ with $0 \le a \le M - p$ and $t^+ \in T_M^+(W)$. Then $f^p(t) = f^{p+a}(t^+) \in T_M(W)$ since $p + a \le M$. A term $s = f^b(s^+) \in T_M(W)$ satisfies $s \prec f^{p+a}(t^+)$ iff either $b < p$ ($p \cdot |T_M^+(W)|$ terms), or $p \le b < p + a$ ($a \cdot |T_M^+(W)|$ terms), or $b = p + a$ and $s^+ \prec t^+$ ($r_{M,W}^+(t^+)$ terms). The last two sum to $r_{M,W}(t)$, yielding $p \cdot |T_M^+(W)| + r_{M,W}(t)$.
- Inductive step $u = f^p g u'$ ($g \in \Sigma_1^+$, $W_{\mathrm{tot}} = w(u) + W$): by hypothesis $u'(t) \in T_M(w(u') + W)$ and $r_{M, w(u')+W}(u'(t)) = \mathrm{offset}_M(u', W) + r_{M,W}(t)$. Moreover $u(t) = f^p g(u'(t)) \in T_M(W_{\mathrm{tot}})$ since $p \le M$ and $u$ has no $f$-block $> M$ (and $a_0(t) \le M - q(u) = M - q(u')$). A term $s \in T_M(W_{\mathrm{tot}})$ satisfies $s \prec f^p g(u'(t))$ iff either (a) $a_0(s) < p$ ($p \cdot |T_M^+(W_{\mathrm{tot}})|$ terms), or (b) $a_0(s) = p$ and the symbol after $f^p$ is some $h \in \Sigma_0 \cup \Sigma_1^+$ with $h \ll g$ (counted by the two sums over $h \ll g$), or (c) $s = f^p g(s')$ with $s' \in T_M(w(u') + W)$ and $s' \prec u'(t)$ (counted by $r_{M, w(u')+W}(u'(t))$). Summing gives the exact formula.

(2) Immediate by the same induction on the number of $\Sigma_1^+$ symbols in $u_1$ (checking the boundary case $u_1 = f^{p_1}$ and $u_2 = f^{p_2} u'_2$: $(p_1 + p_2)|T_M^+| = p_1 |T_M^+| + p_2 |T_M^+|$ since $w(f^{p_2}) = 0$). $\square$

*(Remark: Given any $W \ge 1$ and $0 \le r < |T_M(W)|$, the unique term $t \in T_M(W)$ with $r_{M,W}(t) = r$ is reconstructed in $O(W |\Sigma|)$ arithmetic operations by inverting the definition: if `has_f`, divide $r$ by $|T_M^+(W)|$ to obtain the leading $f$-exponent $a_0$ and remainder; then scan $h \in \Sigma_0 \cup \Sigma_1^+$ in increasing $\gg$-order, subtracting $1$ or $|T_M(W - w(h))|$ until locating the block containing the remainder, and recurse on $W - w(h)$.)*

---

## Step 3: Polynomial Weight Bound and $f$-Block Compression

**Lemma 3 ($f$-Block Compression).** *Assume `has_f` holds. Suppose $C$ has a solution $\theta$ in $\mathrm{TA}(\Sigma)$ with $|\theta(x_i)| \le W^*$ for all $i \in \{1, \dots, n\}$. Define*
$$M_{\mathrm{cap}}(W^*) := F_0 + n(W^* + 1)(F + 1).$$
*Then $C$ has a solution $\theta'$ in $\mathrm{TA}_{M_{\mathrm{cap}}(W^*)}(\Sigma)$ with $|\theta'(x_i)| = |\theta(x_i)|$ for every $i \in \{1, \dots, n\}$.*

*Proof.* Each term $\theta(x_i)$ has weight $\le W^*$ and therefore contains at most $W^*$ symbols of $\Sigma_1^+$, hence at most $W^* + 1$ maximal $f$-blocks. Let $S \subset \mathbb{N}$ be the sorted union of $\{0, 1, \dots, F_0\}$ and all maximal $f$-block lengths appearing in $\theta(x_1), \dots, \theta(x_n)$. Write $S = \{s_0 < s_1 < \dots < s_{K-1}\}$ with $s_0 = 0$; note $K - (F_0 + 1) \le n(W^* + 1)$.

Define $\pi : S \to \mathbb{N}$ by $\pi(s_0) = 0$ and $\pi(s_j) := \pi(s_{j-1}) + \min(s_j - s_{j-1}, F + 1)$ for $j \ge 1$. Then:
1. $\pi$ is strictly increasing, $\pi(t) = t$ for all $t \in \{0, \dots, F_0\}$ (since consecutive integers differ by $1 \le F + 1$), and $\pi(s_{K-1}) \le F_0 + (K - F_0 - 1)(F + 1) \le M_{\mathrm{cap}}(W^*)$.
2. For all $a, b \in S$ and all $q \in \{0, 1, \dots, F\}$:
   $$\mathrm{cmp}(a, b + q) = \mathrm{cmp}(\pi(a), \pi(b) + q),$$
   where $\mathrm{cmp}(x, y) \in \{<, =, >\}$. *Check:* if $a < b$, then $\pi(a) < \pi(b) \le \pi(b) + q$. If $b \le a \le b + F$, then every consecutive gap in $S$ between $b$ and $a$ is $\le a - b \le F < F + 1$, so $\pi(a) - \pi(b) = a - b$, giving equality of comparisons with $q$. If $a > b + F$, then either all gaps between $b$ and $a$ are $\le F + 1$ (so $\pi(a) - \pi(b) = a - b > F \ge q$) or at least one gap is $\ge F + 1$ (so $\pi(a) - \pi(b) \ge F + 1 > q$).

Define $\theta'(x_i)$ by applying $\pi$ to every maximal $f$-block length of $\theta(x_i)$ while leaving all $\Sigma_1^+$ symbols and the constant unchanged. Clearly $|\theta'(x_i)| = |\theta(x_i)|$ and $\theta'(x_i) \in \mathrm{TA}_{M_{\mathrm{cap}}(W^*)}(\Sigma)$.

Check every constraint $e \in C$:
- **Case (VV):** $u(x_i) \succ v(x_j)$ with either $u[0] \neq v[0]$ or one of $u, v$ empty. If $|u(x_i)| > |v(x_j)|$, weights are unchanged. If equal weight and $u, v$ are both nonempty with $u[0] \gg v[0]$, the outermost symbols are unchanged. Otherwise, by symmetry say $u = \varepsilon$, so we compare $\theta(x_i)$ against $v(\theta(x_j))$. Write $\theta(x_i) = f^{a_0} g_1 f^{a_1} \cdots g_r f^{a_r} c$, $v = f^{p_0} h_1 f^{p_1} \cdots h_\ell f^{p_\ell}$ ($\ell \ge 0$, $p_j \le F \le F_0$), and $\theta(x_j) = f^{b_0} g'_1 \cdots c'$. Scanning the canonical $(\text{$f$-block}, \text{$\Sigma_1^+ \cup \Sigma_0$ symbol})$ pairs from left to right:
  - At positions $0 \le t < \ell$: we compare $a_t$ vs $p_t$ (both in $S$, shift $q = 0$) and then $g_{t+1}$ vs $h_{t+1}$ (unchanged).
  - At position $t = \ell$ (if reached): we compare $a_\ell$ vs $p_\ell + b_0$ (both in $S$, shift $q = p_\ell \le F$), preserved by property (2).
  - At positions $t > \ell$ (if reached): we compare $a_t$ vs $b_{t - \ell}$ (both in $S$, shift $q = 0$) and symbols unchanged.
  Thus the first differing position agrees in $\theta$ and $\theta'$, so $\theta'(x_i) \succ v(\theta'(x_j))$. (The symmetric case $v = \varepsilon$ is identical.)
- **Case (VC) / (CV):** Every $f$-block of the ground term $t_c$ is in $\{0, \dots, F_0\}$ (fixed by $\pi$), and every $f$-block $p_t$ of $u$ (resp. $v$) satisfies $p_t \le F \le F_0$. At position $t = \ell$ (if reached), we compare $p_\ell + a_0$ vs some $q_0 \in \{0, \dots, F_0\}$: if $p_\ell > q_0$ then both $p_\ell + a_0 > q_0$ and $p_\ell + \pi(a_0) > q_0$; if $p_\ell \le q_0$ then $q_0 - p_\ell \in \{0, \dots, F_0\} \subseteq S$, so comparing $a_0$ vs $q_0 - p_\ell$ is preserved by property (2). All other positions compare elements of $S$ with shift $0$ or symbols directly. $\square$

---

**Lemma 4 (Tight Path & Cycle Bound via Peak Elimination).** *Let $M \in \mathbb{N}$ (when `has_f` holds) and let $H$ be a set of $k$ variables with weights $(W_h)_{h \in H}$ such that $T_M(W_h) \neq \emptyset$ for all $h \in H$. Let $E_H$ be a set of (VV) constraints $u(x_i) \succ v(x_j)$ ($i, j \in H$, with $u = \varepsilon$ or $v = \varepsilon$) that are all weight-tight at $(W_h)$ (i.e. $w(u) + W_i = w(v) + W_j$) and satisfiable in $\mathrm{TA}(\Sigma)$ at some weight vector $(W_h + \Delta)$ (same shift $\Delta \in \mathbb{Z}$ for all $h \in H$).*
*Suppose that for every constraint $(u, i, v, j) \in E_H$, the total $f$-count satisfies $|u|_f, |v|_f \le F$ (when `has_f` holds). Define the rank-difference edge $(j \to i)$ with integer weight $d(e) := \mathrm{offset}_M(v, W_j) - \mathrm{offset}_M(u, W_i) + 1$. Assume either:*
- *(a) `has_f` is false, $|\Sigma_1^+| \ge 2$, and $|T_M(W_h)| > k$ for all $h \in H$; OR*
- *(b) `has_f` is true, $|T_M^+(W_h)| \ge k$ for all $h \in H$, and $M \ge 4 k (F + 1)$.*

*Then the directed graph $G_H = (H, \{ (j \to i, d(e)) : e \in E_H \})$ has **no positive-weight directed cycle**, and for every simple directed path $P$ in $G_H$ from $v_0$ to $v_q$ ($0 \le q \le k - 1$):*
- *In case (a): $\sum_{e \in P} d(e) \le |T_M(W_{v_q})| - \min_{h \in H} |T_M(W_h)| + q < |T_M(W_{v_q})|$.*
- *In case (b): $\sum_{e \in P} d(e) \le k(F + 1) |T_M^+(W_{v_q})| < (M - F + 1) |T_M^+(W_{v_q})|$.*

*Proof.* Label each directed edge $e = (x \to y)$ representing $u(y) \succ v(x)$ by the pair $(u, v)$ and an integer edge-count $c(e)$ (initially $c(e) = 1$), maintaining the invariant $w(u) + W_y = w(v) + W_x$, $d(e) = \mathrm{offset}_M(v, W_x) - \mathrm{offset}_M(u, W_y) + c(e)$, and (when `has_f` holds) $|u|_f, |v|_f \le c(e) \cdot F$. Call an edge:
- **FLAT** if $u = v = \varepsilon$ (so $W_y = W_x$),
- **UP** if $u = \varepsilon, v \neq \varepsilon$ (so $y \succ v(x)$, $W_y \ge W_x$),
- **DOWN** if $v = \varepsilon, u \neq \varepsilon$ (so $u(y) \succ x$, $W_x \ge W_y$).

Note that every labeled edge is a valid logical consequence of $E_H$ (for any solution $\eta$ of $E_H$, $u(\eta(y)) \succ v(\eta(x))$ holds, with strict weight equality at any uniform shift $W_h + \Delta$).

Consider any directed walk $Q$ (either a simple cycle of $t \le k$ edges, or a simple path of $t \le k - 1$ edges) with total edge-count $t$. Repeatedly apply the following length-reducing merges to consecutive edges $e_1 = (x \to y, u_1, v_1, c_1)$ and $e_2 = (y \to z, u_2, v_2, c_2)$:
1. **FLAT:** if $e_1$ is FLAT ($u_1 = v_1 = \varepsilon$), replace $(e_1, e_2)$ by $(x \to z, u_2, v_2, c_1 + c_2)$; symmetrically if $e_2$ is FLAT.
2. **UP–UP:** if $u_1 = u_2 = \varepsilon$, replace by $(x \to z, \varepsilon, v_2 v_1, c_1 + c_2)$ (since $z \succ v_2(y) \succ v_2 v_1(x)$).
3. **DOWN–DOWN:** if $v_1 = v_2 = \varepsilon$, replace by $(x \to z, u_1 u_2, \varepsilon, c_1 + c_2)$ (since $u_1(u_2(z)) \succ u_1(y) \succ x$).
4. **PEAK:** if $u_1 = \varepsilon, v_1 \neq \varepsilon$ and $u_2 \neq \varepsilon, v_2 = \varepsilon$ (so $u_2(z) \succ y \succ v_1(x)$), let $p := \mathrm{lcp}(u_2, v_1)$ and write $u_2 = p a$, $v_1 = p b$.
   - Since $\eta$ satisfies $u_2(\eta(z)) \succ v_1(\eta(x))$ at equal weight, we cannot have $a = b = \varepsilon$ with $z = x$ (would yield $x \succ x$), and we cannot have both $a, b$ nonempty with $a[0] \ll b[0]$.
   - If $a = \varepsilon$ or $b = \varepsilon$: replace $(e_1, e_2)$ by $(x \to z, a, b, c_1 + c_2)$ (valid by monotonicity of $p$; if $a = b = \varepsilon$ and $z \neq x$, this yields a FLAT edge).

By Lemma 2(2), **every** merge preserves the exact sum of edge weights $d(e_1) + d(e_2)$ (since $\mathrm{offset}_M(v_2 v_1, W_x) = \mathrm{offset}_M(v_2, W_y) + \mathrm{offset}_M(v_1, W_x)$ and $-\mathrm{offset}_M(u_1, W_y) - \mathrm{offset}_M(u_2, W_z) = -\mathrm{offset}_M(u_1 u_2, W_z)$), preserves the exact sum of edge-counts $c_1 + c_2$, and preserves $|u|_f, |v|_f \le c \cdot F \le t F \le M$ (in case (b)). Also in step 4, $\mathrm{offset}_M(p b, W_x) - \mathrm{offset}_M(p a, W_z) = \mathrm{offset}_M(b, W_x) - \mathrm{offset}_M(a, W_z)$ because $w(b) + W_x = w(a) + W_z$.

*(Single-edge cycle check: if a cycle shrinks to a single edge $e = (x \to x, u, v, t)$, then $u = v = \varepsilon$ contradicts $x \succ x$ in $\eta$; $u = \varepsilon, v \neq \varepsilon$ forces $w(v) = 0$, so `has_f` holds and $v = f^q$ ($q \ge 1$), contradicting $\eta(x) \succ f^q(\eta(x))$; and $v = \varepsilon, u \neq \varepsilon$ forces $u = f^q$ ($q \ge 1$) with $d(e) = -q |T_M^+(W_x)| + t$, analyzed right below.)*

- **Single-edge cycle $(x \to x, f^q, \varepsilon, t)$:** in case (b), we have $|T_M^+(W_x)| \ge k \ge t$ and $q \ge 1$, so $d(e) = -q |T_M^+(W_x)| + t \le -k + t \le 0$.

*(And check the same thing when $u_1, v_1$ have $a = \varepsilon, b = f^q$ in a 2-edge cycle — reduces to the single-edge cycle just checked!)*

When no more merges apply to $Q$, either $Q$ is a single edge, or $Q$ strictly alternates between UP and DOWN edges, and every PEAK $(x \xrightarrow{\mathrm{UP}} y \xrightarrow{\mathrm{DOWN}} z)$ with $u_2 = p a, v_1 = p b$ has both $a, b$ nonempty with $a[0] \gg b[0]$.

**Peak Gap Lower Bound:** For each such irreducible PEAK $(x \xrightarrow{\mathrm{UP}} y \xrightarrow{\mathrm{DOWN}} z)$, its combined offset contribution is $\mathrm{offset}_M(v_1, W_x) - \mathrm{offset}_M(u_2, W_z) = \mathrm{offset}_M(b, W_x) - \mathrm{offset}_M(a, W_z)$. Let $W' := w(b) + W_x = w(a) + W_z$. Since $b[0] \ll a[0]$:
- Every term $b(s) \in T_M(W')$ (with $s \in T_M(W_x)$ and $a_0(s) \le M - q(b)$) begins with $b[0]$ and therefore satisfies $b(s) \prec a(t_{\min, W_z})$.
- In **case (a)** (`has_f` false), all $|T_M(W_x)|$ terms $s \in T_M(W_x)$ qualify, so by Lemma 2(1),
  $$\mathrm{offset}_M(b, W_x) - \mathrm{offset}_M(a, W_z) \le -|T_M(W_x)| \le -\min_{h \in H} |T_M(W_h)| < -k.$$
- In **case (b)** (`has_f` true), every term $s \in T_M(W_x)$ with $a_0(s) \le M - q(b)$ qualifies; since $q(b) \le t F \le k F$ and $M \ge 4 k (F + 1)$, we have $M - q(b) + 1 \ge 3 k F + 4 k + 1 > k$. Thus:
  $$\mathrm{offset}_M(b, W_x) - \mathrm{offset}_M(a, W_z) \le -(M - q(b) + 1) |T_M^+(W_x)| < -k.$$

**Concluding the cycle case:** If $Q$ is a cycle and has $\ge 1$ irreducible PEAK (after cyclically rotating if needed so it starts at a low vertex, every edge belongs to exactly one PEAK), then $\sum_{e \in Q} d(e) = t + \sum_{\text{peaks}} (\text{offset diff}) \le k - (k + 1) < 0$. If $Q$ has $0$ peaks, it merged to a single edge, which we already proved has $d(e) \le 0$. Thus $G_H$ has **no positive-weight cycle**!

**Concluding the path case:** Decompose the reduced alternating path $P'$ (from $v_0$ to $v_q$, total edge-count $t \le k - 1$) into: (i) an optional initial DOWN edge ($v_0 \to v_1$, offset contribution $-\mathrm{offset}_M(u, W_{v_1}) \le 0$), (ii) $r \ge 0$ consecutive PEAK pairs (each contributing $\le -\min_h |T_M(W_h)| < -k$ in case (a), and $\le -(M - t F + 1)|T_M^+(W_x)|$ in case (b)), and (iii) an optional final UP edge ($v' \to v_q$, labeled $(\varepsilon, v, c_{\mathrm{up}})$ with $c_{\mathrm{up}} \le t$).
- **Case (a):** By Lemma 2(1), the final UP edge satisfies $\mathrm{offset}_M(v, W_{v'}) \le |T_M(W_{v_q})| - |T_M(W_{v'})| \le |T_M(W_{v_q})| - \min_{h \in H} |T_M(W_h)|$ (since the $|T_M(W_{v'})|$ terms $v(s)$ lie in $T_M(W_{v_q})$ starting at $\mathrm{offset}_M(v, W_{v'})$). Summing (i), (ii) ($\le 0$), (iii), and $+t$ gives $\sum_{e \in P} d(e) \le |T_M(W_{v_q})| - \min_{h \in H} |T_M(W_h)| + t < |T_M(W_{v_q})|$ (since $\min_h |T_M(W_h)| > k > t$).
- **Case (b):** Look at the final UP edge $(\varepsilon, v, c_{\mathrm{up}})$ (if present). Write $v = f^p v'$ with $p \le |v|_f \le c_{\mathrm{up}} F \le t F$.
  - If $v' = \varepsilon$ (so $v = f^p$ and $W_{v_q} = W_{v'}$): $\mathrm{offset}_M(v, W_{v'}) = p |T_M^+(W_{v_q})| \le t F |T_M^+(W_{v_q})|$.
  - If $v' \neq \varepsilon$ (starts with $g \in \Sigma_1^+$): every term $f^p v'(s)$ has leading $f$-block length exactly $p$, so $\mathrm{offset}_M(v, W_{v'}) < (p + 1)|T_M^+(W_{v_q})| \le (t F + 1)|T_M^+(W_{v_q})|$.
  In both cases, adding (i) ($\le 0$), (ii) ($\le 0$), and $+t \le t |T_M^+(W_{v_q})|$ gives
  $$\sum_{e \in P} d(e) \le (t F + 1 + t) |T_M^+(W_{v_q})| \le \bigl((k - 1)(F + 1) + 1\bigr) |T_M^+(W_{v_q})| \le k(F + 1) |T_M^+(W_{v_q})| < (M - F + 1) |T_M^+(W_{v_q})|,$$
  since $M \ge 4 k (F + 1)$ and $k \ge 1$ imply $M - F + 1 \ge 3 k F + 4 k + 1 > k(F + 1)$. (For $k = 1$, a simple path has $t = 0$ edges and sum $0 < (M - F + 1)|T_M^+(W_{v_0})|$.) $\square$

---

**Lemma 5 (Polynomial Weight Bound $W_{\max}$).** *Define the explicit signature-and-constraint bound $W_{\max}$ as follows:*
- **Case 1 ($\Sigma_1^+ = \emptyset$):** $W_{\max} := w_{\max,0}$.
- **Case 2 ($\Sigma_1^+ \neq \emptyset$, `has_f` false, $|\Sigma_1^+| = 1$):** $W_{\max} := G_{\max} + n(\Delta_{\max} + w_{\max,0} + 2 d)$.
- **Case 3 ($\Sigma_1^+ \neq \emptyset$, `has_f` false, $|\Sigma_1^+| \ge 2$):** pick two distinct symbols $g_1, g_2 \in \Sigma_1^+$, set $B := w(g_1) w(g_2)$, let $k_n \ge 0$ be the least integer with $2^{k_n} > n$, and set $W_{\max} := G_{\max} + n(\Delta_{\max} + W_0 + k_n B + d)$.
- **Case 4 ($\Sigma_1^+ \neq \emptyset$, `has_f` true):** $W_{\max} := G_{\max} + n(\Delta_{\max} + W_0 + d)$.

*If $C$ is satisfiable in $\mathrm{TA}(\Sigma)$, then $C$ has a solution $\theta$ satisfying $|\theta(x_i)| \le W_{\max}$ for all $i \in \{1, \dots, n\}$.*

*Proof.* Case 1 is trivial since every ground term has the form $f^a(c)$ ($c \in \Sigma_0$), whose weight is $w(c) \le w_{\max,0}$.

For Cases 2–4, let $\theta$ be a solution of $C$ minimizing $\sum_{i=1}^n |\theta(x_i)|$ (exists since weights lie in $\mathbb{N}$). Order the variable weights $|\theta(x_{\pi(1)})| \le \dots \le |\theta(x_{\pi(n)})|$. Let $W_{\mathrm{gap}}$ be the factor multiplying $n$ in the definition of $W_{\max}$ (so $W_{\max} = G_{\max} + n W_{\mathrm{gap}}$).

Suppose for contradiction that $|\theta(x_{\pi(n)})| > G_{\max} + n W_{\mathrm{gap}}$. Setting $W_{\mathrm{prev}}(0) := G_{\max}$ and $W_{\mathrm{prev}}(j) := |\theta(x_{\pi(j)})|$ for $j \ge 1$, the pigeonhole principle gives an index $j \in \{0, \dots, n-1\}$ with $|\theta(x_{\pi(j+1)})| - W_{\mathrm{prev}}(j) > W_{\mathrm{gap}}$. Let $H := \{x_{\pi(j+1)}, \dots, x_{\pi(n)}\}$ (nonempty, $|H| =: k \le n$) and $L := \{x_{\pi(1)}, \dots, x_{\pi(j)}\}$.

Define new weights $W_h^{\mathrm{new}} := |\theta(x_h)| - d$ for $h \in H$. Note that every constraint touching $H$ behaves as follows:
- (CV) $t_c \succ v(x_h)$: impossible in $\theta$ since $|\theta(x_h)| > G_{\max} \ge |t_c|$.
- (VC) $u(x_h) \succ t_c$: $W_h^{\mathrm{new}} + w(u) \ge |\theta(x_h)| - d > G_{\max} + W_{\mathrm{gap}} - d > G_{\max} \ge |t_c|$, so **strictly satisfied by weight** at $W^{\mathrm{new}}$.
- Cross (VV) $u(x_\ell) \succ v(x_h)$ ($\ell \in L, h \in H$): impossible in $\theta$ since $|\theta(x_h)| - |\theta(x_\ell)| > W_{\mathrm{gap}} > \Delta_{\max} \ge w(u) - w(v)$.
- Cross (VV) $u(x_h) \succ v(x_\ell)$ ($h \in H, \ell \in L$): $W_h^{\mathrm{new}} - |\theta(x_\ell)| + w(u) - w(v) > W_{\mathrm{gap}} - d - \Delta_{\max} \ge 1 > 0$, so **strictly satisfied by weight** at $W^{\mathrm{new}}$.

It therefore suffices to find a grounding $\theta'|_H$ of $H$ with $|\theta'(x_h)| = W_h^{\mathrm{new}}$ satisfying all internal constraints $C|_H$ (combining with $\theta|_L$ yields a solution of $C$ with strictly smaller weight sum, a contradiction).

- **In Case 2** ($\Sigma_1^+ = \{g\}$, $w(g) = d$, no $f$): for every $h \in H$, $|\theta(x_h)| > W_{\mathrm{gap}} \ge w_{\max,0} + d > w_{\max,0}$, so $\theta(x_h)$ cannot be a constant; thus $\theta(x_h) = g(t_h)$ for a unique $t_h \in \mathrm{TA}(\Sigma)$ of weight $W_h^{\mathrm{new}}$. Setting $\theta'(x_h) := t_h$, every internal constraint $g^p(x_h) \succ g^q(x_{h'})$ holds because $g^p(g(t_h)) = g(g^p(t_h)) \succ g(g^q(t_{h'})) = g^q(g(t_{h'}))$ implies $g^p(t_h) \succ g^q(t_{h'})$ by monotonicity.
- **In Case 3** (`has_f` false, $|\Sigma_1^+| \ge 2$): for every $h \in H$, $W_h^{\mathrm{new}} \equiv |\theta(x_h)| \pmod d$ (hence congruent mod $d$ to some $w(c)$, $c \in \Sigma_0$) and $W_h^{\mathrm{new}} > W_0 + k_n B$. For any $t_0 \in T(W_h^{\mathrm{new}} - k_n B)$ (exists by Claim 0), prepending any word in $\{g_1^{w(g_2)}, g_2^{w(g_1)}\}^{k_n}$ (two distinct words of equal weight $B$) produces $2^{k_n}$ distinct terms in $T(W_h^{\mathrm{new}})$, so $|T(W_h^{\mathrm{new}})| \ge 2^{k_n} > n \ge k$. Let $E_H$ be the internal constraints of $C|_H$ that are weight-tight at $(|\theta(x_h)|)$ (hence also at $(W_h^{\mathrm{new}})$); all other internal constraints are strictly satisfied by weight at $(W_h^{\mathrm{new}})$, and any $e \in E_H$ with both $u, v \neq \varepsilon$ has $u[0] \gg v[0]$ (since satisfied by $\theta$) and is thus also automatically satisfied at $(W_h^{\mathrm{new}})$. Dropping those constant-true edges, Lemma 4(a) applies to the remaining tight edges of $E_H$ at $(W_h^{\mathrm{new}})$: the rank-difference graph $G_H$ has no positive cycle, and the longest-path distances $r_h := \max\{\sum_{e \in P} d(e) : P \text{ simple path in } G_H \text{ ending at } h\}$ (including the empty path of weight $0$) satisfy $0 \le r_h < |T(W_h^{\mathrm{new}})|$ and $r_i - r_j \ge \mathrm{offset}(v, W_j^{\mathrm{new}}) - \mathrm{offset}(u, W_i^{\mathrm{new}}) + 1$ for every edge. Choosing $\theta'(x_h) \in T(W_h^{\mathrm{new}})$ with rank $r_h$ satisfies $C|_H$ by Lemma 2(1).
- **In Case 4** (`has_f` true, $\Sigma_1^+ \neq \emptyset$): set $M := \max\bigl(4 k (F + 1),\; F + k(|\theta(x_{\pi(n)})| + 1)(F + 1)\bigr)$. For every $h \in H$, $W_h^{\mathrm{new}} > W_0 = w_{\max,0} + F_w d + d$ and $W_h^{\mathrm{new}} \equiv |\theta(x_h)| \equiv w(c) \pmod d$ for some $c \in \Sigma_0$, so $W_h^{\mathrm{new}} - w(c) \ge (F_w + 1) d \ge d > 0$. By Claim 0, there exists a nonempty word $z = g z' \in (\Sigma_1^+)^+$ ($g \in \Sigma_1^+$) of weight $W_h^{\mathrm{new}} - w(c)$, so $z'(c) \in T_M(W_h^{\mathrm{new}} - w(g))$ and hence $\{g(f^a(z'(c))) : 0 \le a \le M\} \subseteq T_M^+(W_h^{\mathrm{new}})$, giving $|T_M^+(W_h^{\mathrm{new}})| \ge M + 1 > k$ (and $T_M(W_h^{\mathrm{new}}) \neq \emptyset$). By Lemma 3 applied to $C|_H$ (with $F_0 = F$, since $C|_H$ has no ground terms), $C|_H$ is satisfied in $\mathrm{TA}_{M - F}(\Sigma)$ at weights $(|\theta(x_h)|)$. Again retain the tight internal constraints with $u = \varepsilon$ or $v = \varepsilon$ (all others are strictly satisfied by weight or by $u[0] \gg v[0]$). By Lemma 4(b) applied to $G_H$ at weights $(W_h^{\mathrm{new}})$ with parameter $M$, $G_H$ has no positive cycle and longest-path ranks $r_h$ satisfy $0 \le r_h < (M - F + 1)|T_M^+(W_h^{\mathrm{new}})|$. Thus the unique term $\theta'(x_h) \in T_M(W_h^{\mathrm{new}})$ of rank $r_h$ has leading $f$-block length $a_0(\theta'(x_h)) \le M - F \le M - q(u)$ for every word $u$ occurring in $C|_H$, so Lemma 2(1) implies $\theta'|_H$ satisfies every constraint of $C|_H$.

In all three cases we obtain a strictly smaller solution of $C$, contradicting minimality. $\square$

---

## Step 4: The Polynomial-Time Algorithm

Given the preprocessed equality-free constraint $C$ over $x_1, \dots, x_n$:

1. Compute $W_{\max}$ from Lemma 5.
2. If `has_f` is true, set
   $$M_{\mathrm{cap}} := F_0 + n(W_{\max} + 1)(F + 1), \qquad M := M_{\mathrm{cap}} + \max(F, 4 n (F + 1))$$
   (so $M \ge M_{\mathrm{cap}} + F$, $M \ge F$, and $M - F + 1 > n(F + 1)$).
   If `has_f` is false, leave $M$ unused ($\mathrm{TA}_M = \mathrm{TA}$).
3. Precompute the table $|T_M^+(W)|, |T_M(W)|$ for $1 \le W \le W_{\max} + \max_u w(u)$ using the exact linear recurrence of Step 2.
4. Build the weight-difference edge set $E_w$ on vertex set $V := \{x_1, \dots, x_n, v_0\}$ (where $v_0$ represents weight $0$):
   - For each $i \in \{1, \dots, n\}$: $(v_0 \to x_i,\; w_{\min})$.
   - For each (VV) constraint $u(x_i) \succ v(x_j)$:
     - if $u, v$ are both nonempty and $u[0] \ll v[0]$: add $(x_j \to x_i,\; w(v) - w(u) + 1)$ (and drop this constraint from the rank step, since it is satisfied whenever the weight inequality is strict);
     - otherwise: add $(x_j \to x_i,\; w(v) - w(u))$.
   - For each (VC) constraint $u(x_i) \succ t_c$: add $(v_0 \to x_i,\; |t_c| - w(u))$.
   - For each (CV) constraint $t_c \succ v(x_j)$: add $(x_j \to v_0,\; w(v) - |t_c|)$.
5. Initialize $W[v] := 0$ for all $v \in V$. Repeat:
   - **(a) Weight closure (Bellman–Ford):** Relax every edge $(a \to b, \delta) \in E_w$ via $W[b] \leftarrow \max(W[b], W[a] + \delta)$ for at most $|V|$ passes. If $W[v_0] > 0$ or the $(|V|+1)$-th pass still changes some $W[b]$ (positive-weight cycle in $E_w$), return `UNSAT`.
   - **(b) Cutoff check:** If $W[x_i] > W_{\max}$ for any $i \in \{1, \dots, n\}$, return `UNSAT`.
   - **(c) Nonempty-slice check:** If $|T_M(W[x_i])| = 0$ for any $i$, increment $W[x_i] \leftarrow W[x_i] + 1$ for every such $i$ and `continue`.
   - **(d) Tight rank graph:** Construct the constraint-only directed edge set $E_r^{\mathrm{con}}$ on $V$:
     - For each remaining (VV) constraint $u(x_i) \succ v(x_j)$ with $W[x_i] + w(u) = W[x_j] + w(v)$:
       - if $u, v$ are both nonempty (so necessarily $u[0] \gg v[0]$), skip (automatically satisfied);
       - otherwise add $(x_j \to x_i,\; \mathrm{offset}_M(v, W[x_j]) - \mathrm{offset}_M(u, W[x_i]) + 1)$.
     - For each (VC) constraint $u(x_i) \succ t_c$ with $W[x_i] + w(u) = |t_c|$: add $(v_0 \to x_i,\; r_M(t_c) - \mathrm{offset}_M(u, W[x_i]) + 1)$.
     - For each (CV) constraint $t_c \succ v(x_j)$ with $|t_c| = W[x_j] + w(v)$: add $(x_j \to v_0,\; \mathrm{offset}_M(v, W[x_j]) - r_M(t_c) + 1)$.
   - **(e) Rank closure (Bellman–Ford):** Initialize $r[v] := 0$ for all $v \in V$ and parent pointers $\mathrm{par}[v] := \bot$. Run $|V|$ relaxation passes over $E_r^{\mathrm{con}}$ (updating $r[b] \leftarrow r[a] + d, \mathrm{par}[b] \leftarrow a$ whenever $r[a] + d > r[b]$).
     - If pass $|V|$ still relaxes some edge, follow $\mathrm{par}$ backwards $|V|$ steps from the updated vertex to extract a simple positive-weight directed cycle $K$ in $E_r^{\mathrm{con}}$. If $v_0 \in K$, return `UNSAT`. Otherwise increment $W[x] \leftarrow W[x] + 1$ for every $x \in K$ and `continue`.
     - If $r[v_0] > 0$, return `UNSAT`.
   - **(f) Capacity check:** Set $\mathrm{cap}[x_i] := (M - F + 1) \cdot |T_M^+(W[x_i])|$ if `has_f`, else $|T_M(W[x_i])|$. Let $O := \{ x_i : r[x_i] \ge \mathrm{cap}[x_i] \}$. If $O \neq \emptyset$, increment $W[x] \leftarrow W[x] + 1$ for every $x \in O$ and `continue`.
   - **(g) Success:** For each $i \in \{1, \dots, n\}$, reconstruct the unique term $\theta(x_i) \in T_M(W[x_i])$ with rank $r[x_i]$, and return `SAT` with $\theta$ (extended to eliminated variables via $\sigma$).

---

## Step 5: Soundness, Completeness, and Polynomial Time

**Soundness of `SAT`.** When step 5(g) is reached, we have $0 \le r[x_i] < \mathrm{cap}[x_i]$ for every $i$, so $\theta(x_i) \in T_M(W[x_i])$ exists and (when `has_f` holds) satisfies $a_0(\theta(x_i)) \le M - F \le M - q(u)$ for every word $u$ in $C$. By step 5(a), every edge in $E_w$ holds, so every constraint with strict weight inequality holds (including any dropped (VV) constraint with $u[0] \ll v[0]$), and no constraint violates weight order. For every weight-tight constraint:
- If (VV) with $u, v \neq \varepsilon$: $u[0] \gg v[0]$, so $u(\theta(x_i)) \succ v(\theta(x_j))$.
- Otherwise (VV, VC, or CV): by step 5(e), $r[b] \ge r[a] + d$ holds for the corresponding edge $(a \to b, d) \in E_r$, which by Lemma 2(1) translates identically to $r_M(\text{lhs}\theta) \ge r_M(\text{rhs}\theta) + 1$, hence $\text{lhs}\theta \succ \text{rhs}\theta$.
(Recall also that every ground term $t_c$ of $C$ lies in $\mathrm{TA}_M(\Sigma)$ since $M \ge F_0$.) Thus $\theta$ is a genuine solution of $C$ in $\mathrm{TA}(\Sigma)$.

**Soundness of `UNSAT` (Completeness).** Suppose $C$ is satisfiable in $\mathrm{TA}(\Sigma)$. By Lemma 5, $C$ has a solution $\theta^*$ with $|\theta^*(x_i)| \le W_{\max}$ for all $i$. By Lemma 3 (if `has_f` holds; trivially if not), $C$ has a solution $\theta'$ in $\mathrm{TA}_{M_{\mathrm{cap}}}(\Sigma)$ with $|\theta'(x_i)| = |\theta^*(x_i)| \le W_{\max}$ for all $i$. Put $W'[x_i] := |\theta'(x_i)|$ and $W'[v_0] := 0$, and $r'[x_i] := r_{M, W'[x_i]}(\theta'(x_i))$ and $r'[v_0] := 0$. Note that (if `has_f` holds) $a_0(\theta'(x_i)) \le M_{\mathrm{cap}} \le M - F$, so $r'[x_i] < \mathrm{cap}[x_i]$ and Lemma 2(1) applies to every term $u(\theta'(x_i))$ and $v(\theta'(x_j))$ in $C$.

We prove the loop invariant **$W[v] \le W'[v]$ for all $v \in V$**:
- *Base:* $W[v] = 0 \le W'[v]$.
- *Step 5(a):* Every edge $(a \to b, \delta) \in E_w$ satisfies $W'[b] \ge W'[a] + \delta$ because $\theta'$ satisfies $C$ (and when $u, v \neq \varepsilon$ with $u[0] \ll v[0]$, equal weight is impossible, so $W'[x_i] + w(u) \ge W'[x_j] + w(v) + 1$). Thus every relaxation preserves $W[b] \le W'[b]$; in particular $W[v_0] \le 0$ and no positive cycle exists in $E_w$.
- *Step 5(b):* Never triggers since $W[x_i] \le W'[x_i] \le W_{\max}$.
- *Step 5(c):* If $|T_M(W[x_i])| = 0$, then $W'[x_i] \neq W[x_i]$ (since $\theta'(x_i) \in T_M(W'[x_i])$), so $W'[x_i] \ge W[x_i] + 1$.
- *Steps 5(e)–(f) (tight-path invariant):* Every edge $(a \to b, d) \in E_r^{\mathrm{con}}$ comes from a tight constraint in $E_w$ and therefore satisfies $W'[b] - W'[a] \ge W[b] - W[a]$.
  - If pass $|V|$ relaxes an edge $(a \to b, d)$, following $\mathrm{par}$ backwards from $b$ (with $\mathrm{par}[b]$ newly set to $a$) yields a simple directed cycle $K$ in $E_r^{\mathrm{con}}$ of strictly positive total edge weight $\sum_{e \in K} d(e) > 0$ (each parent edge $(u \to v)$ was set when $r_{\text{curr}}[v] = r_{\text{then}}[u] + d(u,v) \le r_{\text{curr}}[u] + d(u,v)$, with strict inequality $<$ at the predecessor of the vertex on $K$ whose $r$ reached its final value strictly last, so summing around $K$ gives $\sum_{e \in K} d(e) > 0$). If any $u \in K$ satisfied $W'[u] = W[u]$, summing $W'[b] - W'[a] \ge W[b] - W[a]$ around $K$ forces $W'[v] = W[v]$ for all $v \in K$, making every edge of $K$ weight-tight in $\theta'$ and yielding $0 = \sum_{e \in K} (r'[b] - r'[a]) \ge \sum_{e \in K} d(e) > 0$, a contradiction. Thus $v_0 \in K$ is impossible (since $W'[v_0] = 0 = W[v_0]$), so returning `UNSAT` is sound; and if $v_0 \notin K$, then $W'[x] \ge W[x] + 1$ for all $x \in K$, preserving the invariant.
  - Otherwise, pass $|V|$ made no updates, so every edge satisfies $r[b] \ge r[a] + d$, the parent graph is acyclic, and every vertex $u$ with $\mathrm{par}[u] = \bot$ has $r[u] = 0$. Whenever $\mathrm{par}[v] = u$ was last set, $r[v]$ equaled the then-current value of $r[u]$ plus $d(u, v)$; since $r$ is non-decreasing, at termination $r[v] - r[u] \le d(u, v)$. Hence tracing $\mathrm{par}$ backwards from any vertex $v$ terminates at a root $u_0$ ($\mathrm{par}[u_0] = \bot$, $r[u_0] = 0$) along a simple path $P = (u_0 \to u_1 \to \dots \to u_t = v)$ in $E_r^{\mathrm{con}}$ with $\sum_{s=1}^t d(u_{s-1}, u_s) \ge r[v]$.
    - If $r[v_0] > 0$: applying this to $v = v_0$, since $W'[v_0] = W[v_0] = 0$ and $W'[u_0] \ge W[u_0]$, summing $W'[u_s] - W'[u_{s-1}] \ge W[u_s] - W[u_{s-1}]$ along $P$ forces $W'[u_s] = W[u_s]$ for all $s$, so $0 = r'[v_0] \ge r'[u_0] + \sum_{s=1}^t d(u_{s-1}, u_s) \ge 0 + r[v_0] > 0$, contradiction. Thus returning `UNSAT` is sound.
    - If $r[x_i] \ge \mathrm{cap}[x_i]$ (step 5(f)): applying this to $v = x_i$, if $W'[x_i] = W[x_i]$, then using $W'[u_0] \ge W[u_0]$ and summing along $P$ forces $W'[u_s] = W[u_s]$ for all $s$, so $r'[x_i] \ge r'[u_0] + \sum_{s=1}^t d(u_{s-1}, u_s) \ge 0 + r[x_i] \ge \mathrm{cap}[x_i]$, contradicting $r'[x_i] < \mathrm{cap}[x_i]$. Hence $W'[x_i] \ge W[x_i] + 1$, preserving the invariant.

**Polynomial Running Time.** Let $S := |C_{\mathrm{orig}}|$ be the input constraint size (with $(\Sigma, w, \gg)$ fixed).
- Step 1 runs in $O(S^2)$ steps and produces $n \le S$, $m \le S$, words of length $O(S)$, $\Delta_{\max}, G_{\max}, F, F_0 = O(S)$.
- Step 2–3: $W_{\max} = O(S^2)$ and (if `has_f`) $M = O(S^4)$. The table $|T_M^+(W)|, |T_M(W)|$ for $W \le W_{\max} + O(S)$ has $O(S^2)$ entries, each satisfying $|T_M(W)| \le (|\Sigma_0| + |\Sigma_1^+|(M+1))^W$, hence bit-length $O(W_{\max} \log(M + 2)) = O(S^2 \log S)$ (or $O(S^2)$ if `has_f` is false). Computing the table takes $O(S^2)$ additions/multiplications by $M + 1$ of $O(S^2 \log S)$-bit integers.
- Step 5: Every iteration that executes `continue` strictly increases $\sum_{i=1}^n W[x_i]$ by at least $1$, while remaining bounded by $n W_{\max} = O(S^3)$ (by step 5(b)). Hence the loop executes at most $n W_{\max} + 1 = O(S^3)$ iterations.
- Each iteration runs Bellman–Ford on $|V| = n + 1 = O(S)$ vertices and $O(S)$ edges, computing at most $O(S)$ calls to $\mathrm{offset}_M$ and $r_M$ (each taking $O(S)$ additions/comparisons of $O(S^2 \log S)$-bit integers; note `offset_M` evaluates `p * Tp_size` with $p \le F = O(S)$). Thus each iteration takes $O(S^2)$ arithmetic operations on $O(S^2 \log S)$-bit integers (strictly polynomial in $S$).
- Step 5(g) reconstructs each $\theta(x_i)$ in $O(W_{\max}) = O(S^2)$ steps (outputting each maximal $f$-block exponent $a_j \le M = O(S^4)$ either in binary in $O(\log S)$ bits or even in unary in $O(S^4)$ symbols — polynomial size either way!).

Hence the entire algorithm runs in **deterministic polynomial time** in $|C_{\mathrm{orig}}|$. $\square$

---

## Step 6: Remark on Non-Strict Inequalities $s \succeq t$

If the constraint language also allows non-strict atoms $s \succeq t$:
- Preprocessing drops $s \succeq s$ and $u(x_i) \succeq v(x_i)$ when $w(u) > w(v)$ or ($w(u)=w(v)$ and $u \succ_{\mathrm{lex}} v$);
- In $E_w$, $u(x_i) \succeq v(x_j)$ with $u[0] \ll v[0]$ still adds $w(v) - w(u) + 1$ (since equal weight gives $u \prec v$);
- In $E_r^{\mathrm{con}}$, the edge weight omits the $+1$ (i.e., $d = \mathrm{offset}_M(v, W[x_j]) - \mathrm{offset}_M(u, W[x_i])$), and in Lemma 4 the edge-count increment is $0$ for non-strict edges (still $c \le t$ and $|u|_f, |v|_f \le (\text{\# original edges}) \cdot F$, so Lemma 4 holds verbatim).
*(In the single-edge cycle $(x \to x, f^q, \varepsilon, c_{\mathrm{strict}})$, the number of strict steps in $[\eta(x), f^q(\eta(x))]$ is $c_{\mathrm{strict}} \le t$, so $d(e) = -q |T_M^+(W_x)| + c_{\mathrm{strict}} \le 0$ holds verbatim.)*
