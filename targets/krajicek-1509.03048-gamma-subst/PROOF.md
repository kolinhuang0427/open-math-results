# Proof: Refutation of Open Problem 2 in Krajíček (`arXiv:1509.03048v1` / *FoM Sigma* 2016)

## 1. Statement and Formalization Clarifications

In §4 (*Concluding remarks*, `1509.03048v1` `main.tex` L742–745), Krajíček asks:

> **Open Problem 2.** *Is it true that $\Gamma(0,s,k)$ can be reduced by a clause-substitution to a problem $\Gamma(0,s',k')(C)$ for some $k'$ polynomially bounded in $k$ and some specific size $s'$ circuit $C$?*

We prove that the answer is **NO** (for every $c > 0$, for sufficiently large $k$ there exist $(s,k)$ with $k \ge 3s$ such that $\Gamma(0,s,k)$ does not reduce by any clause-substitution to $\Gamma(0,s',k')(C)$ for any $k' \le k^c$, $s' \le k'/3$, and any 0-input size-$s'$ circuit $C$).

### Remark on Preliminary-Version Clerical Omissions in `1509.03048v1`

In the preliminary draft `1509.03048v1`, the clause list $\gamma 1$–$\gamma 5$ (`main.tex` L246–324) contains three minor formalization omissions that make the literal transcription satisfiable on small instances (verified in `verify.py` / `notes/probe_gamma.py`):
1. Variables $\pp_{3r-2}, \pp_{3r-1}, \pp_{3r}$ are not constrained to agree on the instruction for $y_r$ (even though Theorem 2.1, L428–443, assigns them identically).
2. In $\gamma 4(a)$ (L294), $j=0$ is omitted from the range $j \neq i, -i$ (even though $0 \in \{-(n+s), \dots, (n+s)\}$ in L186 and $q^v_0$ tracks constant $1$).
3. In $\gamma 4(a)$ (L286–300), resolving $D_v$ and $D_w$ on literal $\ell$ (index $i$) forces $\neg q^u_i, \neg q^u_{-i}$ without either forbidding tautological input literals ($\pp_u(\ab) \to \neg q^v_{-i}$ and $\pp_u(\ab) \to \neg q^w_i$, which we call **Way A**) or preserving the surviving copy ($q^w_i \to q^u_i$ and $q^v_{-i} \to q^u_{-i}$, which we call **Way B**). Without either fix, weakening $\{y_1\}$ to $\{y_1, \neg y_1\}$ and resolving with $\{y_1\}$ yields $\emptyset$.

If those omissions were left unfixed, $\Gamma(0,s',k')(C)$ itself would be satisfiable for $k' \ge 3s'+2$, making Lemma 1.1 false and clause-substitution reduction to $\Gamma(0,s',k')(C)$ trivial (mapping every variable to a satisfying assignment). Under the intended sound formalization (fixing (1), (2), and either Way A or Way B for (3), under which Lemma 1.1 and Theorem 2.1 both hold), we prove that Open Problem 2 is false.

---

## 2. Proof Outline

1. **Fixed-Circuit Induction Clauses:** Fix any 0-input size-$s'$ circuit $C$ and any $k' \ge 3s'$. Let $v = (v_1, \dots, v_{s'}) \in \{0,1\}^{s'}$ be the unique truth assignment satisfying $\mathrm{Def}_C^{0,s'}(\yy')$, and set
   $$T(v) := \{0\} \cup \{r \in [s'] : v_r = 1\} \cup \{-r : r \in [s'], v_r = 0\}.$$
   In $\Gamma' := \Gamma(0,s',k')(C)$, every clause $D'_u$ ($u \le 3s'$) of $\mathrm{Def}_C^{0,s'}$ contains at least one literal indexed by $T(v)$, and the truth-preservation clauses $C_u := \bigvee_{i \in T(v)} q^u_i$ inductively derive $C_{k'}$, contradicting $\gamma 5$.
2. **Pullback via $\sigma_2$ to $\mathsf{AC}^0$-Frege for $\Gamma(0,s,k)$:** Suppose $\Delta := \Gamma(0,s,k)$ (on variable set $X$, $|X| = O(k^2)$) reduces by a clause-substitution $\sigma_2$ to $\Gamma'$ with $k' \le k^c$. Because every clause $D \in \Gamma'$ has at most $e \le t' + 1 = 3\log_2 k' + 1$ variables in its antecedent, $\sigma_2(D)$ expands into at most $(2|X|)^{3\log_2 k' + 1} = k^{O(\log k)}$ clauses, so $\Delta \vdash \sigma_2(D)$ in constant-depth ($\le 3$) Frege of size $k^{O(\log k)}$. Pulling back the inductive clauses $C_u$ yields a constant-depth ($\le 4$) $\mathsf{AC}^0$-Frege refutation of $\Gamma(0,s,k)$ of size $k^{O(\log k)}$.
3. **Pullback via Theorem 2.1 to $\mathrm{PHP}_n$:** Taking $\Delta_0 = \mathrm{PHP}_n$ (width $w = n$, $N = n(n+1)$ variables), which has a polynomial-size Extended Resolution ($\mathrm{ER}$) refutation of size $m = \mathrm{poly}(n)$ (Cook 1975; Buss 1987), Theorem 2.1 (`1509.03048v1` L397–404) gives $k = O(N m) = \mathrm{poly}(n)$ and a clause-substitution $\sigma_1$ of width $\le n$ reducing $\mathrm{PHP}_n$ to $\Gamma(0,s,k)$. Applying $\sigma_1$ yields a constant-depth ($d \le 5$, independent of $n$) $\mathsf{AC}^0$-Frege refutation of $\mathrm{PHP}_n$ of quasipolynomial size $n^{O(\log n)} = 2^{O(\log^2 n)}$, contradicting the exponential lower bound $2^{\Omega(n^{\epsilon_d})}$ for bounded-depth Frege proofs of $\mathrm{PHP}_n$ (Pitassi–Beame–Impagliazzo 1993; Krajíček–Pudlák–Woods 1995).

---

## 3. Detailed Proof

### Lemma 1 (Variables and Antecedent Width of $\Gamma(0,s,k)$)
For any $s \ge 1$ and $k \ge 3s$, $\Gamma(0,s,k)$ has $O(k^2)$ variables: $(2s+1)k$ $\qq$-variables and $k \cdot t$ $\pp$-variables where $t = \lceil 3\log_2 k \rceil$ (for $k'$, $t' = \lceil 3\log_2 k' \rceil$). Moreover, in $\Gamma' = \Gamma(0,s',k')(C)$:
- Clauses from $\gamma 1, \gamma 2$ have been evaluated to constants $0,1$ by $C$ (since $C$ is a valid 0-input circuit, all $\gamma 1, \gamma 2$ clauses are satisfied).
- Every remaining clause $D \in \Gamma'$ (from $\gamma 3, \gamma 4, \gamma 5$) has at most $t' + 1$ variables occurring negatively in $D$ (i.e., positively in the antecedent of the sequent representation of $D$). Specifically: $\gamma 3$ and $\gamma 4(c)$ have $\le t'$; $\gamma 4(a)$ and $\gamma 4(b)$ have $\le t' + 1$; and $\gamma 5$ has $1$. $\square$

### Lemma 2 (Constant-Depth Derivation of $\sigma_2(\Gamma')$ from $\Delta$)
Let $\Delta = \Gamma(0,s,k)$ on variable set $X$ ($|X| = O(k^2)$), and suppose $\Delta$ reduces to $\Gamma' = \Gamma(0,s',k')(C)$ by a clause-substitution $\sigma_2$. For each variable $y$ of $\Gamma'$, $\sigma_2(y) \in \{0,1\}$ or $\sigma_2(y) = \bigvee L_y$ where $L_y$ is a set of literals over $X$ with $|L_y| \le 2|X| = O(k^2)$.

For every clause $D \in \Gamma'$, write $D$ as $(\ell_1, \dots, \ell_e \to r_1, \dots, r_f)$ where $e \le t' + 1$ and each $\ell_a$ is a variable of $\Gamma'$ (positive in the antecedent) and each $r_b$ is a variable of $\Gamma'$ (positive in the succedent; any negated $\pp$-atom $p_{u,m}$ from $a_m = 0$ is moved to the succedent). Under $\sigma_2$, the substituted formula $\sigma_2(D)$ is:
$$\sigma_2(D) \;\equiv\; \bigvee_{a=1}^e \left(\bigwedge_{\lambda \in L_{\ell_a}} \neg \lambda\right) \;\lor\; \bigvee_{b=1}^f \bigvee L_{r_b},$$
which is a depth-2 formula (DNF of width at most $2|X|$) of size $O(t' |X| + s' |X|) = O(k^2 k')$.

By definition of clause-substitution reduction (`main.tex` L364–375), one of three cases holds for $D$:
- **(a)** $\sigma_2(D)$ contains the constant $1$ (a 1-axiom), which is a tautology of size $O(k^2 k')$ and depth $2$.
- **(b)** $\sigma_2(D)$ has the form $\Pi, \bigvee E \to \bigvee F, \Sigma$ with $E \subseteq F$, which is equivalent to $(\bigwedge_{\lambda \in E} \neg \lambda) \lor (\bigvee_{\lambda \in F} \lambda) \lor \dots$, a tautology provable in depth $2$ and size $O(k^2 k')$.
- **(c)** $\sigma_2(D)$ contains as a subset a clause $A \in \Delta$. Distributing the conjunctions over disjunctions turns $\sigma_2(D)$ into the conjunction of at most
  $$\prod_{a=1}^e |L_{\ell_a}| \le (2|X|)^{t'+1} = O(k^2)^{3\log_2 k' + 2} = k^{O(\log k')}$$
  clauses, each containing $A \in \Delta$. Factoring them back one antecedent position $a = 1, \dots, e$ at a time via the depth-3 identity $\bigwedge_{\lambda \in L_{\ell_a}} (B \lor \neg \lambda) \to (B \lor \bigwedge_{\lambda \in L_{\ell_a}} \neg \lambda)$ derives $\sigma_2(D)$ from $\Delta$ in depth $\le 3$ and size $O(e \cdot (2|X|)^{t'+1} \cdot k^2 k') = k^{O(\log k')} \cdot k'$. $\square$

### Lemma 3 (Constant-Depth Pullback Refutation of $\Gamma(0,s,k)$)
Suppose $k' \le k^c$ for a constant $c > 0$. Let $v \in \{0,1\}^{s'}$ be the unique assignment satisfying $\mathrm{Def}_C^{0,s'}(\yy')$, and let $T(v) = \{0\} \cup \{r : v_r = 1\} \cup \{-r : v_r = 0\}$. For each $u \in \{3s'+1, \dots, k'\}$, define the clause (depth-1 disjunction over $X$)
$$C_u := \bigvee_{i \in T(v)} \sigma_2(q^u_i),$$
and for $u \in \{1, \dots, 3s'\}$, since $\mathrm{Def}_C^{0,s'}$ is satisfied by $v$, $q^u_i = 1$ for some $i \in T(v)$ in $C$, so $C_u \equiv 1$. For each $u \in \{3s'+1, \dots, k'\}$ and $\ab \in \{0,1\}^{t'}$, define the depth-2 formula
$$\Phi_{u,\ab} := \bigwedge_{m=1}^{t'} (\sigma_2(p_{u,m}))^{a_m},$$
where $F^1 := F$ (depth-1 disjunction) and $F^0 := \neg F \equiv \bigwedge_{\lambda \in L} \neg \lambda$ (depth-1 conjunction of literals).

We prove by induction on $u = 3s'+1, \dots, k'$ that $\Delta \vdash \Phi_{u,\ab} \to C_u$ (and hence $\Delta \vdash C_u$) in constant depth $\le 4$ and total size $k^{O(\log k)}$:
- **Invalid $\ab$ ($\gamma 3$):** Lemma 2 gives $\Delta \vdash \neg \Phi_{u,\ab}$ (from $\pp_u(\ab) \to$), whence $\Delta \vdash \Phi_{u,\ab} \to C_u$.
- **1-axiom ($\gamma 4(c)$):** Lemma 2 gives $\Delta \vdash \Phi_{u,\ab} \to \sigma_2(q^u_0)$. Since $0 \in T(v)$, $\sigma_2(q^u_0)$ is a disjunct of $C_u$, so $\Delta \vdash \Phi_{u,\ab} \to C_u$.
- **Weakening from $e < u$ ($\gamma 4(b)$):** For every $i \in T(v)$, Lemma 2 gives $\Delta \vdash \Phi_{u,\ab} \land \sigma_2(q^e_i) \to \sigma_2(q^u_i)$. Disjoining over $i \in T(v)$ gives $\Delta \vdash \Phi_{u,\ab} \land C_e \to C_u$. Combined with the inductive hypothesis $\Delta \vdash C_e$, we obtain $\Delta \vdash \Phi_{u,\ab} \to C_u$.
- **Resolution of $D'_e, D'_f$ ($e, f < u$) on $y'_r$ ($\gamma 4(a)$):** Suppose $y'_r \in D'_e$ and $\neg y'_r \in D'_f$ (the swapped case is identical).
  - If $v_r = 1$, then $r \in T(v)$ and $-r \notin T(v)$. For every $j \in T(v) \setminus \{r\}$, we have $j \neq r, -r$, so $\gamma 4(a)$ includes $\pp_u(\ab), q^f_j \to q^u_j$ (including $j = 0$). Under **Way A**, $\gamma 4(a)$ also includes $\pp_u(\ab) \to \neg q^f_r$ (or $\neg q^f_r \lor \neg q^f_{-r}$ combined with $\pp_u(\ab) \to q^f_{-r}$), so $\Delta \vdash \Phi_{u,\ab} \land \sigma_2(q^f_r) \to \bot$; under **Way B**, $\gamma 4(a)$ includes $\pp_u(\ab), q^f_r \to q^u_r$. In both cases, disjoining over $j \in T(v)$ yields $\Delta \vdash \Phi_{u,\ab} \land C_f \to C_u$, and the inductive hypothesis $\Delta \vdash C_f$ gives $\Delta \vdash \Phi_{u,\ab} \to C_u$.
  - If $v_r = 0$, then $-r \in T(v)$ and $r \notin T(v)$, and the symmetric argument using $C_e$ yields $\Delta \vdash \Phi_{u,\ab} \land C_e \to C_u$, hence $\Delta \vdash \Phi_{u,\ab} \to C_u$.
- **Eliminating $\pp_u$:** For each $m = t', t'-1, \dots, 0$ and prefix $\ab' \in \{0,1\}^m$, resolving $(\Phi_{u,\ab'0} \to C_u)$ and $(\Phi_{u,\ab'1} \to C_u)$ with the depth-2 tautology $\sigma_2(p_{u,m+1}) \lor \neg \sigma_2(p_{u,m+1})$ derives $(\Phi_{u,\ab'} \to C_u)$. After $2^{t'} \le (k')^3$ steps per $u$, we derive $C_u$. (Note that $\Phi_{u,\ab} \to C_u \equiv \neg \Phi_{u,\ab} \lor C_u$ has depth $\le 3$.)

Finally, at $u = k'$, $\gamma 5$ gives $(\to \neg q^{k'}_i)$ for every $i \in T(v)$. By Lemma 2, $\Delta \vdash \neg \sigma_2(q^{k'}_i)$ for all $i \in T(v)$, hence $\Delta \vdash \neg C_{k'}$, contradicting $\Delta \vdash C_{k'}$. Since $k' \le k^c$, the total size is $O(k' \cdot (k')^3 \cdot k^{O(\log k')}) = k^{O(\log k)}$ and the formula depth is a constant $d_0 \le 4$. $\square$

### Theorem (Negative Resolution of Open Problem 2)
*No polynomial $k' = k^{O(1)}$ and fixed 0-input size-$s'$ circuit $C$ exist such that $\Gamma(0,s,k)$ reduces by a clause-substitution to $\Gamma(0,s',k')(C)$ for all $s \ge 1, k \ge 3s$.*

**Proof.** Suppose for contradiction that for some constant $c > 0$ and all sufficiently large $s, k \ge 3s$, $\Gamma(0,s,k)$ reduces by a clause-substitution $\sigma_2$ to $\Gamma(0,s',k')(C)$ with $k' \le k^c$ and $s' \le k'/3$.

Let $\mathrm{PHP}_n$ be the propositional Pigeonhole Principle with $n+1$ pigeons and $n$ holes, which has $N = n(n+1)$ variables, $O(n^3)$ clauses of width $\le n$, and a polynomial-size Extended Resolution ($\mathrm{ER}$) refutation $\pi$ of size $m = n^{O(1)}$ (Cook 1975; Buss 1987). By Theorem 2.1 of Krajíček (`arXiv:1509.03048v1` L397–404), $\mathrm{PHP}_n$ reduces to $\Gamma(0,s,k)$ for $k = O(N m) = n^{O(1)}$ and $s \le k/3$ via a clause-substitution $\sigma_1$ of width $\le \max(n,3) = n$.

By Lemma 3, $\Gamma(0,s,k)$ has a depth-$d_0$ ($d_0 \le 4$) Frege refutation of size $k^{O(\log k)} = n^{O(\log n)} = 2^{O(\log^2 n)}$. Applying the substitution $\sigma_1$ (which replaces each variable $x \in X$ by $0, 1$, or a width-$\le n$ disjunction of literals of $\mathrm{PHP}_n$, i.e. a depth-1 formula) transforms every axiom of $\Gamma(0,s,k)$ into either a 1-axiom, a valid sequent $\Pi, \bigvee E \to \bigvee F, \Sigma$ ($E \subseteq F$), or a formula containing a clause of $\mathrm{PHP}_n$ in its succedent (note that in Theorem 2.1, L420–470, $\sigma_1(\pp_u)$ has width $\le 1$, $\sigma_1(q^u_i)$ for $i \neq 0$ is in $\{0,1\}$, and $\sigma_1(q^u_0)$ only enters the antecedent in $\gamma 4(b)$ under case (b) and in $\gamma 5$ as $0$, so every $\sigma_1(A)$ for $A \in \Gamma(0,s,k)$ is derived from $\mathrm{PHP}_n$ in depth $\le 2$ and size $O(n)$).

Hence $\mathrm{PHP}_n$ has an $\mathsf{AC}^0$-Frege refutation of constant depth $d \le d_0 + 1 \le 5$ and size $2^{O(\log^2 n)}$. However, by the bounded-depth Frege lower bound for $\mathrm{PHP}_n$ (Pitassi–Beame–Impagliazzo 1993; Krajíček–Pudlák–Woods 1995), any depth-$d$ Frege refutation of $\mathrm{PHP}_n$ requires size $2^{\Omega(n^{\epsilon_d})}$ for a constant $\epsilon_d > 0$ depending only on $d$. For sufficiently large $n$, $2^{O(\log^2 n)} < 2^{\Omega(n^{\epsilon_d})}$, a contradiction. $\blacksquare$
