# Proof: $\mathrm{DP} \cap \mathrm{coDP}$ Distinguishes Robust 1-tt-Completeness from Robust 2-tt-Completeness

**Target:** Section 4 (following Corollary 4.8) Conjecture of Edith Hemaspaandra, Lane A. Hemaspaandra, and Harald Hempel, *"$R_{1-\mathrm{tt}}^{\mathrm{SN}}(\mathrm{NP})$ Distinguishes Robust Many-One and Turing Completeness"* (CIAC 1997 / *Theory of Computing Systems* 31:307–325, 1998 / `arXiv:cs/9910003v1`, `main.tex` ll. 3185–3189).

**Label:** Written proof + exact finite verification (`verify.py`, `PASS`).

---

## Theorem

1. **(Robust 2-tt-completeness):** For every oracle $A$, $\mathrm{DP}^A \cap \mathrm{coDP}^A$ has $\le_{2\text{-tt}}^p$-complete (and hence $\le_{2\text{-tt}}^{p,A}$-complete) sets; indeed, every $\le_m^p$-complete set for $\mathrm{NP}^A$ (such as the canonical $K^A$) is $\le_{2\text{-tt}}^p$-complete for $\mathrm{DP}^A \cap \mathrm{coDP}^A$, and every $\le_m^{p,A}$-complete set for $\mathrm{NP}^A$ is $\le_{2\text{-tt}}^{p,A}$-complete for $\mathrm{DP}^A \cap \mathrm{coDP}^A$.
2. **(Failure of robust 1-tt-completeness):** There exists a recursive oracle $A$ such that $\mathrm{DP}^A \cap \mathrm{coDP}^A$ has **no** $\le_{1\text{-tt}}^{p,A}$-complete set (and hence no $\le_{1\text{-tt}}^p$-complete, $\le_m^{p,A}$-complete, or $\le_m^p$-complete set).

Consequently, $\mathrm{DP} \cap \mathrm{coDP}$ distinguishes robust 1-tt-completeness from robust 2-tt-completeness.

---

## Proof of Part 1 (Robust 2-tt-Completeness)

Fix any oracle $A$, and let $K^A \in \mathrm{NP}^A$ be any $\le_m^p$-complete set for $\mathrm{NP}^A$ (for instance, the canonical set $K^A := \{\langle i, x, 0^t \rangle : N_i^A(x) \text{ accepts within } t \text{ steps}\}$). Since $\mathrm{NP}^A \subseteq \mathrm{DP}^A \cap \mathrm{coDP}^A$ (any $L \in \mathrm{NP}^A$ satisfies $L = L - \emptyset = \overline{\Sigma^* - L}$), we have $K^A \in \mathrm{DP}^A \cap \mathrm{coDP}^A$. For any $L \in \mathrm{DP}^A \cap \mathrm{coDP}^A$, write $L = L_1 - L_2$ with $L_1, L_2 \in \mathrm{NP}^A$. By $\le_m^p$-completeness of $K^A$ for $\mathrm{NP}^A$, there exist polynomial-time functions $f_1, f_2 \in \mathrm{FP}$ such that $x \in L_1 \iff f_1(x) \in K^A$ and $x \in L_2 \iff f_2(x) \in K^A$. Querying $K^A$ in parallel on $(f_1(x), f_2(x))$ with truth table $(q_1 \land \neg q_2)$ shows $L \le_{2\text{-tt}}^p K^A$ (and thus $L \le_{2\text{-tt}}^{p,A} K^A$). Likewise, if $S^A$ is any $\le_m^{p,A}$-complete set for $\mathrm{NP}^A$, the same construction with $f_1, f_2 \in \mathrm{FP}^A$ yields $L \le_{2\text{-tt}}^{p,A} S^A$, so $S^A$ is $\le_{2\text{-tt}}^{p,A}$-complete for $\mathrm{DP}^A \cap \mathrm{coDP}^A$. $\square$

---

## Proof of Part 2 (No $\le_{1\text{-tt}}^{p,A}$-Complete Set Relative to a Recursive Oracle $A$)

### Step 1: Downward Closure and Index-Set Characterization

**Lemma 1 (Downward closure under $\le_{1\text{-tt}}^{p,A}$):** For every oracle $A$, $\mathrm{DP}^A \cap \mathrm{coDP}^A$ is closed downwards under $\le_{1\text{-tt}}^{p,A}$ reductions. Consequently, $\mathrm{DP}^A \cap \mathrm{coDP}^A$ has a $\le_{1\text{-tt}}^{p,A}$-complete set if and only if it has a $\le_m^p$-complete set.

*Proof.* Let $L \le_{1\text{-tt}}^{p,A} B$ where $B = B_1 - B_2 = \overline{B_3 - B_4} \in \mathrm{DP}^A \cap \mathrm{coDP}^A$ ($B_1, B_2, B_3, B_4 \in \mathrm{NP}^A$). On input $x$, the $\mathrm{FP}^A$ generator produces a single query $q(x)$ and an evaluator mode in $\{0, 1, \mathrm{id}, \neg\}$, partitioning $\Sigma^*$ into four $\mathrm{P}^A$-decidable disjoint sets $P_0, P_1, P_{\mathrm{id}}, P_\neg$. Then:
$$L = \big(P_1 \cup (P_{\mathrm{id}} \cap q^{-1}(B_1)) \cup (P_\neg \cap q^{-1}(B_3))\big) - \big((P_{\mathrm{id}} \cap q^{-1}(B_2)) \cup (P_\neg \cap q^{-1}(B_4))\big) \in \mathrm{DP}^A,$$
and since $\overline{L} \le_{1\text{-tt}}^{p,A} B$ by negating the evaluator, $\overline{L} \in \mathrm{DP}^A$ as well, so $L \in \mathrm{DP}^A \cap \mathrm{coDP}^A$. The equivalence between having a $\le_{1\text{-tt}}^{p,A}$-complete set and having a $\le_m^p$-complete set follows immediately from Lemma 4.4 (`l:m-1tt`) of Hemaspaandra–Hemaspaandra–Hempel (1998). $\square$

**Lemma 2 (Index-quadruple characterization):** Fix a standard clocked enumeration $\{N_j\}_{j \ge 1}$ of all nondeterministic polynomial-time oracle Turing machines (with $N_j$ running in time at most $n^j + j$ on inputs of length $n$, and supporting polynomial-time syntactic padding). For any oracle $A$, if $\mathrm{DP}^A \cap \mathrm{coDP}^A$ has a $\le_m^p$-complete set, then there exists a $\mathrm{P}$-decidable set $I$ of index quadruples $\langle j_1, j_2, j_3, j_4 \rangle$ such that:
1. $(\forall \langle j_1, j_2, j_3, j_4 \rangle \in I)\,\big[L(N_{j_1}^A) - L(N_{j_2}^A) = \overline{L(N_{j_3}^A) - L(N_{j_4}^A)}\big]$, and
2. $\mathrm{DP}^A \cap \mathrm{coDP}^A = \{L(N_{j_1}^A) - L(N_{j_2}^A) : \langle j_1, j_2, j_3, j_4 \rangle \in I\}$.

*Proof.* Let $L_0 = L(N_{a_1}^A) - L(N_{a_2}^A) = \overline{L(N_{a_3}^A) - L(N_{a_4}^A)}$ be $\le_m^p$-complete for $\mathrm{DP}^A \cap \mathrm{coDP}^A$, and let $\{T_r\}_{r \ge 1}$ be a standard clocked enumeration of all deterministic polynomial-time transducers computing $\mathrm{FP}$ ($T_r$ running in time $n^r + r$). For each $r \ge 1$ and $c \in \{1,2,3,4\}$, construct the padded $\mathrm{NP}^A$ machine $M_{r, c}$ that on input $x$ computes $y = T_r(x)$ and runs $N_{a_c}^A(y)$, carrying an explicit unary padding block $1^{B(r)}$ of bit-length $B(r) = \Theta(r^{a_c}) \ge r$ chosen large enough to dominate its runtime exponent $a_c$ (note at $n = 1$ the composition runtime bound $(1 + r)^{a_c} = \Theta(r^{a_c})$). Thus its canonical index $j_c(r)$ in $\{N_j\}$ is computable from $r$ in $\mathrm{poly}(r)$ time, satisfies $|j_c(r)| \ge B(r) \ge r$, and allows $(r, c)$ to be recovered from $j_c(r)$ in $\mathrm{poly}(|j_c(r)|)$ time. Set $I := \{\langle j_1(r), j_2(r), j_3(r), j_4(r) \rangle : r \ge 1\}$. To decide $I$ in polynomial time on input $w$, parse $w = \langle j_1, j_2, j_3, j_4 \rangle$, extract candidate $r$ from $j_1$ checking $r \le |j_1|$ (rejecting immediately otherwise), recompute $\langle j_1(r), \dots, j_4(r) \rangle$ in $\mathrm{poly}(r) \le \mathrm{poly}(|w|)$ time, and accept iff it equals $w$. Hence $I \in \mathrm{P}$, property (1) holds because $L(M_{r,1}^A) - L(M_{r,2}^A) = T_r^{-1}(L_0) = \overline{T_r^{-1}(\overline{L_0})} = \overline{L(M_{r,3}^A) - L(M_{r,4}^A)}$, and property (2) holds by $\le_m^p$-completeness of $L_0$ together with closure of $\mathrm{DP}^A \cap \mathrm{coDP}^A$ under $\le_m^p$. $\square$

### Step 2: The Boolean Monotonicity Obstruction

**Lemma 3 (Monotone $\mathrm{DP} \cap \mathrm{coDP}$ cannot express $\neg(X_0 \oplus Z)$ on $\{X_0 \neq X_1\}$):** Let $M_1, M_2, M_3, M_4 : \{0,1\}^3 \to \{0,1\}$ be monotone Boolean functions of $(X_0, X_1, Z)$ such that $f := M_1 \land \neg M_2$ satisfies $\neg f = M_3 \land \neg M_4$ on all of $\{0,1\}^3$. Then $f$ cannot agree with $\neg(X_0 \oplus Z)$ on all four inputs $\{(1,0,0), (0,1,0), (1,0,1), (0,1,1)\}$.

*Proof.* Suppose for contradiction that $f(1,0,0) = 0$, $f(0,1,0) = 1$, $f(1,0,1) = 1$, and $f(0,1,1) = 0$.
- Since $f(0,1,0) = 1$, we have $M_1(0,1,0) = 1$, so by monotonicity of $M_1$, $M_1(0,1,1) = 1$. Since $f(0,1,1) = 0$ and $f = M_1 \land \neg M_2$, this forces $M_2(0,1,1) = 1$. By monotonicity of $M_2$, $M_2(1,1,1) = 1$, and hence $f(1,1,1) = 0$.
- Symmetrically, $(\neg f)(1,0,0) = 1$ gives $M_3(1,0,0) = 1 \implies M_3(1,0,1) = 1$ by monotonicity of $M_3$. Combined with $(\neg f)(1,0,1) = 0$ and $\neg f = M_3 \land \neg M_4$, this forces $M_4(1,0,1) = 1 \implies M_4(1,1,1) = 1$ by monotonicity of $M_4$, and hence $(\neg f)(1,1,1) = 0$, i.e., $f(1,1,1) = 1$.
Contradiction. $\square$

### Step 3: Stage-by-Stage Oracle Construction

Let $\{\widehat{M}_h\}_{h \ge 1}$ be a standard enumeration of all deterministic polynomial-time Turing machines, and for each $h \ge 1$ let $p_h$ denote the $h$-th prime. For each $h \ge 1$, define:
$$P_h := \{0^n : n \ge 3 \land (\exists k \ge 1)[n = p_h^k]\},$$
$$D_h := \big\{0^n \in P_h : \big((\exists y \in \Sigma^{n-2})[00y \in A]\big) \iff \big((\exists z \in \Sigma^{n-2})[11z \in A]\big)\big\}.$$
Throughout the construction, we maintain the invariant $\circledast_h$ for every $h$ not canceled via Case 1: at every length $n = p_h^k \ge 3$,
$$(\circledast) \qquad \big((\exists y \in \Sigma^{n-2})[00y \in A]\big) \iff \neg \big((\exists y \in \Sigma^{n-2})[01y \in A]\big).$$
Whenever $\circledast$ holds on all $0^n \in P_h$, we have $D_h \in \mathrm{DP}^A \cap \mathrm{coDP}^A$ explicitly via $D_h = U_1 - U_2 = \overline{U_3 - U_4}$ where
- $U_1 := X_1 \cup (X_0 \cap Z)$, $U_2 := X_1 \cap Z$, $U_3 := \overline{P_h} \cup X_0 \cup (X_1 \cap Z)$, $U_4 := X_0 \cap Z$,
with $X_0 := \{0^n \in P_h : \exists y\,[00y \in A]\}$, $X_1 := \{0^n \in P_h : \exists y\,[01y \in A]\}$, and $Z := \{0^n \in P_h : \exists z\,[11z \in A]\}$, all in $\mathrm{NP}^A$ (and $\overline{P_h} \in \mathrm{P} \subseteq \mathrm{NP}^A$).

We construct $A = \bigcup_{m \ge 0} A_m$ in stages with $A_0 = \emptyset$ and $\mathrm{Canceled} = \emptyset$. Fix the standard length-lexicographical enumeration $w_1, w_2, \dots$ of $\Sigma^*$. For $h \ge 1$ and $e \ge 1$, we say the pair $(h, e)$ is a *candidate* if $w_e$ encodes a valid quadruple $\langle j_1, j_2, j_3, j_4 \rangle \in \mathbb{N}_{\ge 1}^4$ and $\widehat{M}_h$ accepts $w_e$.

**Stage $m$ ($m \ge 1$):** For each $h \le m$ and $e \le m$, simulate $\widehat{M}_h(w_e)$ for $m$ steps. Consider all uncanceled pairs $(h, e) \notin \mathrm{Canceled}$ ($1 \le h, e \le m$) such that $\widehat{M}_h(w_e)$ accepts within $m$ steps and $w_e$ encodes a valid quadruple $\langle j_1, j_2, j_3, j_4 \rangle$; if at least one such pair exists, select the pair $(h, e)$ minimizing $h + e$ (breaking ties by smallest $h$).

If (i) no such uncanceled $(h, e)$ exists, or (ii) $m < 3$, or (iii) $m$ is not of the form $p_h^q$ for any $q \ge 1$, or (iv) letting $J := \max(j_1, j_2, j_3, j_4)$ and $\gamma := m^J + J$, we have $96 \gamma \ge 2^{m-2}$:
- Set $A_m := A_{m-1} \cup \{0^m\}$ if $m \ge 3$ (else $A_m := A_{m-1}$), preserving $\circledast$ at length $m$ (since $0^m \in 00\Sigma^{m-2}$ and $A \cap 01\Sigma^{m-2} = \emptyset$), and proceed to Stage $m + 1$.

Otherwise, $(h, e)$ with $w_e = \langle j_1, j_2, j_3, j_4 \rangle$ is selected, $m = p_h^q \ge 3$, $\gamma = m^J + J$ bounds the length of every oracle query made by $N_{j_1}, N_{j_2}, N_{j_3}, N_{j_4}$ on input $0^m$, and $96 \gamma < 2^{m-2}$. Notice by our jumping rule below, no string of length $\ge m$ has been queried or placed in $A_{m-1}$. Let $\mathrm{Prot}_m$ be the finite set of all subsets $B' \subseteq \bigcup_{\widehat{i}=m+1}^\gamma \Sigma^{\widehat{i}}$ having **exactly one** string at each length $\widehat{i} \in (m, \gamma]$ and satisfying $\circledast$ at each length $\widehat{i} \in (m, \gamma]$ (for instance, $B'' := \{0^{\widehat{i}} : m < \widehat{i} \le \gamma\} \in \mathrm{Prot}_m$).

- **Case 1 (Goal 1 — break property (1) of Lemma 2):** There exist $B \subseteq \Sigma^m$ and $B' \in \mathrm{Prot}_m$ such that, setting $A' := A_{m-1} \cup B \cup B'$,
  $$0^m \in \big(L(N_{j_1}^{A'}) - L(N_{j_2}^{A'})\big) \triangle \big(\overline{L(N_{j_3}^{A'}) - L(N_{j_4}^{A'})}\big).$$
  In this case, pick the lexicographically first witnessing pair $(B, B')$, mark machine index $h$ as permanently canceled (equivalently adding $(h, e')$ to $\mathrm{Canceled}$ for all $e' \ge 1$ via a finite set $C_1$ of canceled indices $h$), set $A_p := A_{m-1} \cup B \cup B'$ for all $m \le p \le \gamma$, and jump directly to Stage $\gamma + 1$. Since all computations of $N_{j_1}, \dots, N_{j_4}$ on $0^m$ query only strings of length $\le \gamma$, $0^m$ permanently witnesses $L(N_{j_1}^A) - L(N_{j_2}^A) \neq \overline{L(N_{j_3}^A) - L(N_{j_4}^A)}$, disqualifying $\widehat{M}_h$. Moreover, $B'$ preserves $\circledast$ at all lengths $m+1, \dots, \gamma$, and since $m = p_h^q$ cannot equal $p_{h'}^{q'}$ for any $h' \neq h$, $\circledast_{h'}$ is unaffected for all $h' \neq h$.

- **Case 2 (Goal 2 — diagonalize against $D_h$):** For every $B \subseteq \Sigma^m$ and every $B' \in \mathrm{Prot}_m$,
  $$0^m \in L(N_{j_1}^{A'}) - L(N_{j_2}^{A'}) \iff 0^m \notin L(N_{j_3}^{A'}) - L(N_{j_4}^{A'}).$$
  Fix $B'' := \{0^{\widehat{i}} : m < \widehat{i} \le \gamma\} \in \mathrm{Prot}_m$ and set $A_{\mathrm{base}} := A_{m-1} \cup B''$. Pick a triple $(x_0, x_1, z) \in 00\Sigma^{m-2} \times 01\Sigma^{m-2} \times 11\Sigma^{m-2}$ uniformly at random. For each $T \subseteq \{x_0, x_1, z\}$ and each $r \in \{1, 2, 3, 4\}$, if $N_{j_r}^{A_{\mathrm{base}} \cup T}(0^m)$ accepts, its lexicographically first accepting path $p_{r, T}$ depends only on $T$ and makes at most $\gamma$ queries to $\Sigma^m$. For each $u \in \{x_0, x_1, z\} \setminus T$, $\Pr[u \text{ is queried on } p_{r, T}] \le \gamma / 2^{m-2}$. By the union bound over all $4 \times 8 = 32$ pairs $(r, T)$ and at most $3$ elements $u \notin T$,
  $$\Pr[\exists r \in \{1..4\},\, T \subseteq \{x_0,x_1,z\},\, u \in \{x_0,x_1,z\} \setminus T : u \text{ queried on } p_{r,T}] \le \frac{96 \gamma}{2^{m-2}} < 1.$$
  Deterministically select the lexicographically first good triple $(x_0, x_1, z)$ avoiding all cross-queries, and define $M_r(T) := \mathbf{1}[0^m \in L(N_{j_r}^{A_{\mathrm{base}} \cup T})]$ for $r = 1, 2, 3, 4$ and $T \subseteq \{x_0, x_1, z\}$. Because $p_{r, T}$ queries no $u \in \{x_0, x_1, z\} \setminus T$, each $M_r$ is a monotone Boolean function on $\{0,1\}^3$ (identifying $T$ with $(X_0, X_1, Z) \in \{0,1\}^3$). By the failure of Case 1, $(M_1 \land \neg M_2) = \neg(M_3 \land \neg M_4)$ everywhere on $\{0,1\}^3$. By Lemma 3, $M_1 - M_2$ disagrees with $D_h^{A_{\mathrm{base}} \cup T^*}(0^m)$ on at least one of the four $\circledast$-valid extensions $T^* \in \{\{x_0\}, \{x_0, z\}, \{x_1\}, \{x_1, z\}\}$. Set $A_p := A_{\mathrm{base}} \cup T^*$ for all $m \le p \le \gamma$, add $(h, e)$ to the finite set $C_2$ of canceled pairs (contributing to $\mathrm{Canceled} = (C_1 \times \mathbb{N}_{\ge 1}) \cup C_2$), and jump to Stage $\gamma + 1$. This preserves $\circledast$ at length $m$ and all lengths $m+1, \dots, \gamma$, and permanently ensures $0^m \in D_h^A \triangle (L(N_{j_1}^A) - L(N_{j_2}^A))$.

### Verification of Diagonalization and Recursiveness

For any machine $\widehat{M}_h$ accepting a set of quadruples $I_h = L(\widehat{M}_h)$:
- For any fixed valid quadruple $w_e \in I_h$, $\widehat{M}_h(w_e)$ accepts in some finite number of steps $t_{h, e}$, so $(h, e)$ is visible at every stage $m \ge \max(h, e, t_{h, e})$ until canceled. Since only finitely many pairs $(h', e')$ satisfy $h' + e' \le h + e$ and $96(m^J + J) < 2^{m-2}$ holds for all sufficiently large $m = p_h^q$, every valid $(h, e)$ with $w_e \in I_h$ eventually attains the minimal active key $h + e$ at a prime-power stage $m = p_h^q$ and is canceled (either together with all $(h, e')$ in Case 1 via $C_1$, or individually in Case 2 via $C_2$).
- If $\widehat{M}_h$ ever hits Case 1, then $I_h$ fails property (1) of Lemma 2.
- Otherwise, $\widehat{M}_h$ never hits Case 1, so $\circledast$ holds at every $n = p_h^k \ge 3$ and hence $D_h \in \mathrm{DP}^A \cap \mathrm{coDP}^A$; yet every valid quadruple $w_e = \langle j_1, j_2, j_3, j_4 \rangle \in I_h$ is canceled in Case 2, so $D_h \neq L(N_{j_1}^A) - L(N_{j_2}^A)$ for all $\langle j_1, j_2, j_3, j_4 \rangle \in I_h$, violating property (2) of Lemma 2.

By Lemmas 1 and 2, $\mathrm{DP}^A \cap \mathrm{coDP}^A$ has no $\le_{1\text{-tt}}^{p,A}$-complete set. Each stage searches finite sets of bounded size and maintains $\mathrm{Canceled} = (C_1 \times \mathbb{N}_{\ge 1}) \cup C_2$ as a pair of finite sets $(C_1, C_2)$ (testing $(h, e) \in \mathrm{Canceled}$ via $h \in C_1 \lor (h, e) \in C_2$), so $A$ is recursive. $\square$

---

## Verification & Scope Check

- **What is established:** Full resolution of the Section 4 (following Corollary 4.8) conjecture of Hemaspaandra–Hemaspaandra–Hempel (1997/1998, `arXiv:cs/9910003v1`): $\mathrm{DP}^A \cap \mathrm{coDP}^A$ robustly has $\le_{2\text{-tt}}^p$-complete sets for all oracles $A$, yet relative to an explicitly constructed recursive oracle $A$ lacks $\le_{1\text{-tt}}^{p,A}$-complete sets (and hence $\le_m^{p,A}$-, $\le_m^p$-, and $\le_{1\text{-tt}}^p$-complete sets).
- **Mechanical verification:** `verify.py` (`PASS`) exhaustively checks all $20^4$ quadruples of 3-variable monotone Boolean functions (confirming 0 hits in $\mathrm{DP}_{\text{mon}} \cap \mathrm{coDP}_{\text{mon}}$ agreeing with $D_h$ on $\{X_0 \neq X_1\}$), verifies the explicit $D_h = U_1 - U_2 = \overline{U_3 - U_4}$ construction across all cases, and verifies the $\le_{1\text{-tt}}^{p,A}$ downward-closure identity across all valid inputs and truth tables.
- **What is not established:** Unconditional (non-relativized) non-existence of $\le_{1\text{-tt}}^p$-complete sets for $\mathrm{DP} \cap \mathrm{coDP}$ (which would imply $\mathrm{P} \neq \mathrm{NP}$).
