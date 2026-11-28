# Proof of Nordström–Razborov Conjecture 1: $O(|\mathcal{D}|^k)$ Variables in Minimally Unsatisfiable $k$-DNF Sets

## 1. Exact Primary-Source Statement and Main Theorem

In *On Minimal Unsatisfiability and Time-Space Trade-offs for $k$-DNF Resolution* (`arXiv:0910.3127v2`, ICALP 2011, `MinUnsatAndTimeSpaceTradeoffs.tex`), Jakob Nordström and Alexander Razborov recall the Ben-Sasson–Nordström definition of minimal unsatisfiability for $k$-DNF sets (`§2`, `MinUnsatAndTimeSpaceTradeoffs.tex`, lines 332–345) and pose Conjecture 1 (`§5`, lines 1484–1494):

> **Preliminaries (`MinUnsatAndTimeSpaceTradeoffs.tex`, lines 332–336):** *Recall that a DNF formula is a disjunction of terms, or conjunctions, of literals, i.e., unnegated or negated variables. If all terms have size at most $k$, then the formula is referred to as a $k$-DNF formula (where $k$ should be thought of as some arbitrary but fixed constant).*
>
> **Definition (`MinUnsatAndTimeSpaceTradeoffs.tex`, lines 338–345):** *A set of DNF formulas $\mathcal{D}$ is minimally unsatisfiable if it is unsatisfiable and furthermore, replacing any single term $T$ appearing in a single DNF formula $D \in \mathcal{D}$ with a proper subterm of $T$ makes the resulting set satisfiable.*
>
> **Conjecture 1 (`MinUnsatAndTimeSpaceTradeoffs.tex`, lines 1484–1494):** *Suppose that $\mathcal{D}$ is a minimally unsatisfiable $k$-DNF set for some arbitrary but fixed positive integer $k$. Then the number of variables in $\mathcal{D}$ is at most $O(|\mathcal{D}|)^k$.*

*(Convention on nontrivial terms: following Ben-Sasson–Nordström `arXiv:1008.1789` §3.1, p. 15, every term in a $k$-DNF formula is identified with a consistent/nontrivial set of at most $k$ literals containing no complementary pair $\{x, \bar{x}\}$. Without this standard convention, the single $2$-DNF formula $\{(x_1 \land \bar{x}_1) \lor \dots \lor (x_N \land \bar{x}_N)\}$ would have $|\mathcal{D}| = 1$ and arbitrarily many variables, contradicting even the Ben-Sasson–Nordström $(k|\mathcal{D}|)^{k+1}$ upper bound.)*

### Main Result

**Theorem 1.** Let $k \ge 1$ and $m \ge 1$ be integers, and let $\mathcal{D} = \{D_1, \dots, D_m\}$ be a minimally unsatisfiable $k$-DNF set of $m = |\mathcal{D}|$ formulas over a finite variable set $V = \operatorname{Vars}(\mathcal{D})$. Writing $B := k(m - 1)$ (with the convention $0^0 := 1$), we have
$$|\operatorname{Vars}(\mathcal{D})| \le m \sum_{j=1}^{k-1} B^j + \max\!\big(0,\, m B^{k-1} - 1\big).$$
In particular:
1. If $m = 1$, then $|\operatorname{Vars}(\mathcal{D})| = 0$.
2. If $k = 1$, then $|\operatorname{Vars}(\mathcal{D})| \le m - 1$ (recovering Tarsi's 1986 lemma).
3. If $k = 2$ and $m \ge 2$, then $|\operatorname{Vars}(\mathcal{D})| \le 4m(m - 1) - 1 < 4m^2$.
4. For all $k \ge 2$ and $m \ge 2$,
   $$|\operatorname{Vars}(\mathcal{D})| \le 3 k^{k-1} m (m - 1)^{k-1} - 2m - 1 < 3 k^{k-1} m^k.$$
Hence, for every fixed positive integer $k$, every minimally unsatisfiable $k$-DNF set $\mathcal{D}$ has at most $3 k^{k-1} |\mathcal{D}|^k = O(|\mathcal{D}|^k)$ variables, settling Nordström–Razborov Conjecture 1 in the affirmative and matching their $\Omega(|\mathcal{D}|)^k$ lower bound up to a factor depending only on $k$.

---

## 2. Notation and Setup

Let $\mathcal{D} = \{D_1, \dots, D_m\}$ ($m \ge 1$) be a minimally unsatisfiable $k$-DNF set ($k \ge 1$). Write $[m] := \{1, \dots, m\}$ and let $V := \operatorname{Vars}(\mathcal{D})$ be the finite set of Boolean variables occurring in $\mathcal{D}$.

- A **literal** over a variable $v \in V$ is either $v$ (positive) or $\bar{v}$ (negative); we write $\operatorname{var}(\ell) := v$ for $\ell \in \{v, \bar{v}\}$, and $\neg \ell$ for the complementary literal ($\neg v := \bar{v}$, $\neg \bar{v} := v$). For a set of literals $L$, define $\neg L := \{\neg \ell : \ell \in L\}$ and $\operatorname{Vars}(L) := \{\operatorname{var}(\ell) : \ell \in L\}$.
- A **$k$-term** $T$ is a consistent (nontrivial) set of at most $k$ literals (so $T \cap \neg T = \emptyset$, hence $|T| = |\operatorname{Vars}(T)| \le k$). The empty term $\emptyset$ evaluates to $1$ on every assignment. A **proper subterm** of $T$ is a strict subset $T' \subsetneq T$.
- A **$k$-DNF formula** $D$ is a finite set of $k$-terms, interpreted as their disjunction; the empty $k$-DNF $\emptyset$ evaluates to $0$ on every assignment.
- A **truth assignment** $\alpha : V \to \{0, 1\}$ satisfies a literal $v$ if $\alpha(v) = 1$, satisfies $\bar{v}$ if $\alpha(v) = 0$, satisfies a term $T$ if it satisfies every $\ell \in T$, satisfies a $k$-DNF $D$ if it satisfies at least one term $T \in D$, and satisfies $\mathcal{D}$ if it satisfies every $D_i \in \mathcal{D}$.
- A **restriction** $\rho$ is a consistent set of literals ($\rho \cap \neg \rho = \emptyset$). An assignment $\alpha$ *agrees with* $\rho$ if $\alpha$ satisfies every literal in $\rho$.

We first record the trivial case $m = 1$: if $\mathcal{D} = \{D_1\}$ is unsatisfiable, then $D_1$ cannot contain any $k$-term $T$ (as any consistent term $T$ can be satisfied by setting its literals to $1$), so $D_1 = \emptyset$ and $|\operatorname{Vars}(\mathcal{D})| = 0$. The formula in Theorem 1 also evaluates to $0$ when $m = 1$ (since $B = 0$, the empty or zero sum gives $0$, and $\max(0, 1 \cdot 0^{k-1} - 1) = 0$ for all $k \ge 1$). Assume henceforth that $m \ge 2$ (though Lemmas 1 and 2 below hold for $m = 1$ as well).

---

## 3. Lemma 1: Truncated Depth-$(k-1)$ Hitting Trees and Variable Split $V = U \sqcup Y$

Our proof combines two ingredients: first, we truncate the Ben-Sasson–Nordström (`arXiv:1008.1789`, Lemma 5.10 and Claim 5.11) hitting-tree recursion at depth $k - 1$ instead of depth $k$, capturing a variable set $U$ of size $O_k(m^k)$ and at most $O_k(m^k)$ frontier pairs $(i, S)$ such that every variable outside $U$ appears only as the final literal of $k$-terms attached to those frontier pairs; second (Section 4), we apply a generalized Tarsi–Hall elimination to bound $|V \setminus U|$ by the number of frontier pairs minus $1$.

**Lemma 1.** Let $\mathcal{D} = \{D_1, \dots, D_m\}$ be a minimally unsatisfiable $k$-DNF set ($k \ge 1, m \ge 1$) over $V = \operatorname{Vars}(\mathcal{D})$, and set $B := k(m - 1)$. There exist a variable subset $U \subseteq V$ and, for each $i \in [m]$, a family $\mathcal{N}_{i, k-1}$ of consistent $(k - 1)$-literal sets such that, setting $Y := V \setminus U$ and
$$\mathcal{P} := \big\{ (i, S) : i \in [m],\; S \in \mathcal{N}_{i, k-1},\; \exists y \in Y \text{ such that } S \cup \{y\} \in D_i \text{ or } S \cup \{\bar{y}\} \in D_i \big\},$$
the following four properties hold:
1. $|U| \le m \sum_{j=1}^{k-1} B^j$ (with the empty sum equal to $0$ when $k = 1$).
2. Every $(i, S) \in \mathcal{P}$ satisfies $|S| = k - 1$ and $\operatorname{Vars}(S) \subseteq U$.
3. $|\mathcal{P}| \le m B^{k-1}$ (with $0^0 := 1$).
4. Every term $T \in D_i$ ($i \in [m]$) with $\operatorname{Vars}(T) \cap Y \neq \emptyset$ has size $|T| = k$, contains **exactly one** literal $\ell_y$ with $\operatorname{var}(\ell_y) \in Y$, and satisfies $S := T \setminus \{\ell_y\} \in \mathcal{N}_{i, k-1}$ (hence $(i, S) \in \mathcal{P}$ and $\operatorname{Vars}(S) \subseteq U$).

*Proof.* For each $i \in [m]$, we construct sets $\mathcal{N}_{i, 0}, \mathcal{N}_{i, 1}, \dots, \mathcal{N}_{i, k-1}$ recursively, where every $S \in \mathcal{N}_{i, d}$ is a consistent set of exactly $d$ literals.

- **Base ($d = 0$):** Set $\mathcal{N}_{i, 0} := \{\emptyset\}$. (When $k = 1$, the recursion stops immediately; set $U := \emptyset$ and $Y := V$. Properties 1–4 hold trivially: $|U| = 0$, $\operatorname{Vars}(\emptyset) = \emptyset$, $|\mathcal{P}| \le m = m B^0$, and every term $T \in D_i$ mentioning a variable $y \in V$ has size $|T| = 1$, so $T = \emptyset \cup \{\ell_y\}$ with $(i, \emptyset) \in \mathcal{P}$.)

- **Recursive step ($0 \le d \le k - 2$, for $k \ge 2$):** Assume $\mathcal{N}_{i, d}$ has been constructed. Initialize $\mathcal{N}_{i, d+1} := \emptyset$. For each $S \in \mathcal{N}_{i, d}$, consider the set of terms in $D_i$ strictly containing $S$:
  - If there is no term $T \in D_i$ with $S \subsetneq T$, do nothing for $S$.
  - Otherwise, pick one term $T \in D_i$ with $S \subsetneq T$, and pick one literal $a \in T \setminus S$. By minimal unsatisfiability of $\mathcal{D}$, replacing the single term $T$ in $D_i$ with its proper subterm $T \setminus \{a\}$ yields a satisfiable $k$-DNF set; choose a truth assignment $\alpha_{i, S} : V \to \{0, 1\}$ satisfying it.
    - Since $\mathcal{D}$ is unsatisfiable and $\alpha_{i, S}$ satisfies every $D_j$ ($j \neq i$), $\alpha_{i, S}$ cannot satisfy any term of $D_i \setminus \{T\}$ or $T$ itself; therefore $\alpha_{i, S}$ must satisfy $T \setminus \{a\}$, and in particular $\alpha_{i, S}$ satisfies every literal in $S \subseteq T \setminus \{a\}$.
    - For each $j \in [m] \setminus \{i\}$, choose one term $T_j \in D_j$ satisfied by $\alpha_{i, S}$ (so $|T_j| \le k$). Define the restriction
      $$\rho_{i, S} := S \cup \bigcup_{j \in [m] \setminus \{i\}} T_j.$$
    - Every literal in $\rho_{i, S}$ is satisfied by $\alpha_{i, S}$, so $\rho_{i, S}$ is consistent. Moreover,
      $$|\rho_{i, S} \setminus S| \le \sum_{j \in [m] \setminus \{i\}} |T_j| \le k(m - 1) = B.$$
    - **Hitting property:** For every term $T' \in D_i$ with $S \subseteq T'$, we claim that
      $$T' \cap \neg(\rho_{i, S} \setminus S) \neq \emptyset.$$
      Indeed, if $T' \cap (\neg \rho_{i, S}) = \emptyset$, then because both $\rho_{i, S}$ and $T'$ are consistent, their union $\rho_{i, S} \cup T'$ would be a consistent restriction; extending it arbitrarily to $V$ would yield an assignment satisfying $T_j \subseteq \rho_{i, S}$ (hence $D_j$) for every $j \neq i$ as well as $T'$ (hence $D_i$), contradicting the unsatisfiability of $\mathcal{D}$. Thus $T' \cap (\neg \rho_{i, S}) \neq \emptyset$. Since $S \subseteq T'$ and $T'$ is consistent, $T' \cap (\neg S) = \emptyset$; therefore $T'$ must intersect $(\neg \rho_{i, S}) \setminus (\neg S) = \neg(\rho_{i, S} \setminus S)$.
    - **Distinct-variable property:** For every $a' \in \neg(\rho_{i, S} \setminus S)$, we have $\operatorname{var}(a') \notin \operatorname{Vars}(S)$. (Write $a' = \neg b$ with $b \in \rho_{i, S} \setminus S$: we cannot have $b \in S$, and we cannot have $\neg b \in S$ because $S \cup \{b\} \subseteq \rho_{i, S}$ is consistent.) Hence $S \cup \{a'\}$ is a consistent set of $d + 1$ literals.
    - Add $S \cup \{a'\}$ to $\mathcal{N}_{i, d+1}$ for every $a' \in \neg(\rho_{i, S} \setminus S)$.

After completing depths $d = 0, \dots, k - 2$ for all $i \in [m]$, define
$$U := \bigcup_{i=1}^m \bigcup_{d=0}^{k-2} \bigcup_{\substack{S \in \mathcal{N}_{i, d} \\ \rho_{i, S} \text{ defined}}} \operatorname{Vars}(\rho_{i, S}), \qquad Y := V \setminus U.$$

We verify Properties 1–4 for $k \ge 2$:

- **Proof of Property 1 and Property 3:** For each $i \in [m]$, $|\mathcal{N}_{i, 0}| = 1 = B^0$, and each $S \in \mathcal{N}_{i, d}$ contributes at most $|\rho_{i, S} \setminus S| \le B$ elements to $\mathcal{N}_{i, d+1}$; by induction on $d$, $|\mathcal{N}_{i, d}| \le B^d$ for all $0 \le d \le k - 1$. In particular, $|\mathcal{P}| \le \sum_{i=1}^m |\mathcal{N}_{i, k-1}| \le m B^{k-1}$, proving Property 3.

  Furthermore, by induction on $d \in \{0, \dots, k - 1\}$, for every $S \in \mathcal{N}_{i, d}$ we have
  $$\operatorname{Vars}(S) \subseteq \bigcup_{r=0}^{d-1} \bigcup_{\substack{S' \in \mathcal{N}_{i, r} \\ \rho_{i, S'} \text{ defined}}} \operatorname{Vars}(\rho_{i, S'} \setminus S').$$
  (For $d = 0$, $\operatorname{Vars}(\emptyset) = \emptyset$; if $S = S' \cup \{a'\} \in \mathcal{N}_{i, d+1}$ with $a' \in \neg(\rho_{i, S'} \setminus S')$, then $\operatorname{Vars}(S) = \operatorname{Vars}(S') \cup \{\operatorname{var}(a')\}$.) Since $\operatorname{Vars}(\rho_{i, S}) = \operatorname{Vars}(S) \cup \operatorname{Vars}(\rho_{i, S} \setminus S)$, it follows that
  $$U = \bigcup_{i=1}^m \bigcup_{d=0}^{k-2} \bigcup_{\substack{S \in \mathcal{N}_{i, d} \\ \rho_{i, S} \text{ defined}}} \operatorname{Vars}(\rho_{i, S} \setminus S).$$
  Because $|\operatorname{Vars}(\rho_{i, S} \setminus S)| \le |\rho_{i, S} \setminus S| \le B$, we obtain
  $$|U| \le \sum_{i=1}^m \sum_{d=0}^{k-2} |\mathcal{N}_{i, d}| \cdot B \le m \sum_{d=0}^{k-2} B^{d+1} = m \sum_{j=1}^{k-1} B^j,$$
  proving Property 1. The same induction at $d = k - 1$ shows $\operatorname{Vars}(S) \subseteq U$ for every $S \in \mathcal{N}_{i, k-1}$, proving Property 2.

- **Proof of Property 4:** Fix $i \in [m]$ and any term $T \in D_i$ with $\operatorname{Vars}(T) \cap Y \neq \emptyset$; let $y \in \operatorname{Vars}(T) \cap Y$. We construct by induction on $d = 0, 1, \dots, k - 1$ a set $S_d \in \mathcal{N}_{i, d}$ with $S_d \subseteq T$.
  - For $d = 0$, take $S_0 := \emptyset \in \mathcal{N}_{i, 0}$.
  - Given $S_d \in \mathcal{N}_{i, d}$ ($0 \le d \le k - 2$) with $S_d \subseteq T$: since $\operatorname{Vars}(S_d) \subseteq U$ while $y \in \operatorname{Vars}(T) \setminus U$, we strictly have $S_d \subsetneq T$. Therefore $\rho_{i, S_d}$ was constructed in the recursive step, and by the hitting property $T$ contains some literal $a_{d+1} \in \neg(\rho_{i, S_d} \setminus S_d)$. Then $S_{d+1} := S_d \cup \{a_{d+1}\} \in \mathcal{N}_{i, d+1}$ satisfies $S_{d+1} \subseteq T$.

  At $d = k - 1$, we obtain $S_{k-1} \in \mathcal{N}_{i, k-1}$ with $S_{k-1} \subseteq T$, $|S_{k-1}| = k - 1$, and $\operatorname{Vars}(S_{k-1}) \subseteq U$. Because $T$ contains $S_{k-1}$ together with a literal $\ell_y$ over $y \in Y = V \setminus U$ (so $\ell_y \notin S_{k-1}$) and $|T| \le k$, we must have $|T| = k$ and $T = S_{k-1} \cup \{\ell_y\}$. Thus $\ell_y$ is the unique literal of $T$ whose variable lies in $Y$, and $(i, S_{k-1}) \in \mathcal{P}$. $\square$

---

## 4. Lemma 2: Generalized Tarsi–Hall Elimination on the Frontier Graph

Consider the finite bipartite graph $G = (\mathcal{P}, Y, E)$ with parts $\mathcal{P}$ and $Y$ from Lemma 1, where an edge connects $(i, S) \in \mathcal{P}$ to $y \in Y$ if and only if $S \cup \{y\} \in D_i$ or $S \cup \{\bar{y}\} \in D_i$. For any subset $\mathcal{Q} \subseteq \mathcal{P}$, let $N_G(\mathcal{Q}) \subseteq Y$ denote the neighborhood of $\mathcal{Q}$ in $G$.

**Lemma 2.** $|Y| \le \max(0,\, |\mathcal{P}| - 1)$.

*Proof.* Every variable $y \in Y \subseteq \operatorname{Vars}(\mathcal{D})$ occurs in at least one term $T \in D_i$ for some $i \in [m]$; by Lemma 1(4), $T = S \cup \{\ell_y\}$ for some $(i, S) \in \mathcal{P}$ with $((i, S), y) \in E$. Hence $N_G(\mathcal{P}) = Y$. In particular, if $|\mathcal{P}| = 0$, then $Y = \emptyset$ and $|Y| = 0 = \max(0, -1)$.

Assume now that $|\mathcal{P}| \ge 1$, and suppose for contradiction that $|Y| \ge |\mathcal{P}|$. For each subset $\mathcal{Q} \subseteq \mathcal{P}$, define its deficiency
$$\delta(\mathcal{Q}) := |\mathcal{Q}| - |N_G(\mathcal{Q})|.$$
Observe that $\delta(\emptyset) = 0$ and $\delta(\mathcal{P}) = |\mathcal{P}| - |Y| \le 0$. Since $|\mathcal{P}| \ge 1$, the family of proper subsets of $\mathcal{P}$ is nonempty (it contains $\emptyset$). Choose a proper subset $\mathcal{Q} \subsetneq \mathcal{P}$ maximizing $\delta(\mathcal{Q})$ among all proper subsets of $\mathcal{P}$. Because $\delta(\mathcal{Q}) \ge \delta(\emptyset) = 0 \ge \delta(\mathcal{P})$, the subset $\mathcal{Q}$ in fact maximizes $\delta$ over **all** subsets of $\mathcal{P}$.

Set $Y_{\mathcal{Q}} := N_G(\mathcal{Q})$ and $Y_{\mathrm{free}} := Y \setminus Y_{\mathcal{Q}}$. For every subset $\mathcal{R} \subseteq \mathcal{P} \setminus \mathcal{Q}$, since $\mathcal{Q} \cap \mathcal{R} = \emptyset$ and $N_G(\mathcal{Q} \cup \mathcal{R}) = Y_{\mathcal{Q}} \sqcup (N_G(\mathcal{R}) \cap Y_{\mathrm{free}})$, maximality of $\delta(\mathcal{Q})$ yields
$$|\mathcal{Q}| - |Y_{\mathcal{Q}}| = \delta(\mathcal{Q}) \ge \delta(\mathcal{Q} \cup \mathcal{R}) = |\mathcal{Q}| + |\mathcal{R}| - |Y_{\mathcal{Q}}| - |N_G(\mathcal{R}) \cap Y_{\mathrm{free}}|,$$
and hence
$$|N_G(\mathcal{R}) \cap Y_{\mathrm{free}}| \ge |\mathcal{R}| \qquad \text{for all } \mathcal{R} \subseteq \mathcal{P} \setminus \mathcal{Q}.$$
By Hall's Marriage Theorem on the finite bipartite graph induced on $(\mathcal{P} \setminus \mathcal{Q}, Y_{\mathrm{free}})$, there exists an injection
$$f : \mathcal{P} \setminus \mathcal{Q} \longrightarrow Y_{\mathrm{free}}$$
such that $((i, S), f(i, S)) \in E$ for every $(i, S) \in \mathcal{P} \setminus \mathcal{Q}$. Thus, for each $(i, S) \in \mathcal{P} \setminus \mathcal{Q}$, we may choose a literal $\ell_{(i, S)} \in \{f(i, S),\, \neg f(i, S)\}$ such that
$$T_{(i, S)} := S \cup \{\ell_{(i, S)}\} \in D_i.$$

Now define the auxiliary $k$-DNF set $\mathcal{D}' = \{D_1', \dots, D_m'\}$ by setting, for each $i \in [m]$,
$$D_i' := \big\{ T \in D_i : \operatorname{Vars}(T) \subseteq U \cup Y_{\mathcal{Q}} \big\} \;\cup\; \big\{ S : (i, S) \in \mathcal{P} \setminus \mathcal{Q} \big\}.$$
We establish two claims about $\mathcal{D}'$:

1. **$\mathcal{D}'$ is satisfiable.**
   Since $\mathcal{Q} \subsetneq \mathcal{P}$, pick one pair $(i_0, S_0) \in \mathcal{P} \setminus \mathcal{Q}$. Because $\operatorname{Vars}(S_0) \subseteq U$ (Lemma 1(2)) and $f(i_0, S_0) \in Y = V \setminus U$, we have $\ell_{(i_0, S_0)} \notin S_0$, so $S_0$ is a proper subterm of $T_{(i_0, S_0)} \in D_{i_0}$. Let $\mathcal{D}^{(0)} = \{D_1^{(0)}, \dots, D_m^{(0)}\}$ be the set obtained from $\mathcal{D}$ by replacing the single term $T_{(i_0, S_0)}$ in $D_{i_0}$ with $S_0$. By minimal unsatisfiability of $\mathcal{D}$, there exists a truth assignment $\alpha : V \to \{0, 1\}$ satisfying $\mathcal{D}^{(0)}$.

   We verify that $\alpha$ satisfies $D_i'$ for every $i \in [m]$. Fix $i \in [m]$ and let $T^* \in D_i^{(0)}$ be a term satisfied by $\alpha$.
   - If $i = i_0$ and $T^* = S_0$, then $S_0 \in D_{i_0}'$ (since $(i_0, S_0) \in \mathcal{P} \setminus \mathcal{Q}$), so $\alpha$ satisfies $D_{i_0}'$.
   - Otherwise $T^* \in D_i$. If $\operatorname{Vars}(T^*) \subseteq U \cup Y_{\mathcal{Q}}$, then $T^* \in D_i'$, so $\alpha$ satisfies $D_i'$. If instead $\operatorname{Vars}(T^*)$ contains some variable $y \in V \setminus (U \cup Y_{\mathcal{Q}}) = Y_{\mathrm{free}}$, then by Lemma 1(4) we have $T^* = S \cup \{\ell_y\}$ for some $(i, S) \in \mathcal{P}$ with $((i, S), y) \in E$. Because $y \notin Y_{\mathcal{Q}} = N_G(\mathcal{Q})$, we must have $(i, S) \in \mathcal{P} \setminus \mathcal{Q}$, whence $S \in D_i'$. Since $S \subseteq T^*$ and $\alpha$ satisfies $T^*$, $\alpha$ satisfies $S$ and hence satisfies $D_i'$.

   Thus $\alpha$ satisfies $\mathcal{D}'$.

2. **Modifying $\alpha$ on $Y_{\mathrm{free}}$ yields a satisfying assignment for $\mathcal{D}$.**
   Define $\tilde{\alpha} : V \to \{0, 1\}$ by:
   - $\tilde{\alpha}(v) := \alpha(v)$ for every $v \in U \cup Y_{\mathcal{Q}}$;
   - for each $(i, S) \in \mathcal{P} \setminus \mathcal{Q}$, set $\tilde{\alpha}(f(i, S)) \in \{0, 1\}$ so that $\tilde{\alpha}$ satisfies the literal $\ell_{(i, S)}$;
   - $\tilde{\alpha}(v) := 0$ for every remaining $v \in Y_{\mathrm{free}} \setminus \operatorname{im}(f)$.

   This assignment is well-defined because $U \cup Y_{\mathcal{Q}}$ is disjoint from $Y_{\mathrm{free}}$ and $f : \mathcal{P} \setminus \mathcal{Q} \to Y_{\mathrm{free}}$ is injective.

   Now fix any $i \in [m]$. Since $\alpha$ satisfies $D_i'$, there exists a term $T' \in D_i'$ satisfied by $\alpha$:
   - If $T' \in D_i$ with $\operatorname{Vars}(T') \subseteq U \cup Y_{\mathcal{Q}}$, then since $\tilde{\alpha}$ agrees with $\alpha$ on $U \cup Y_{\mathcal{Q}}$, $\tilde{\alpha}$ satisfies $T' \in D_i$.
   - If $T' = S$ for some $(i, S) \in \mathcal{P} \setminus \mathcal{Q}$, then $\operatorname{Vars}(S) \subseteq U \subseteq U \cup Y_{\mathcal{Q}}$ (Lemma 1(2)), so $\tilde{\alpha}$ satisfies $S$; by definition of $\tilde{\alpha}$ at $f(i, S)$, $\tilde{\alpha}$ also satisfies $\ell_{(i, S)}$. Hence $\tilde{\alpha}$ satisfies $T_{(i, S)} = S \cup \{\ell_{(i, S)}\} \in D_i$.

   Therefore $\tilde{\alpha}$ satisfies every formula $D_i \in \mathcal{D}$, contradicting the unsatisfiability of $\mathcal{D}$.

This contradiction proves $|Y| \le |\mathcal{P}| - 1$, completing the proof of Lemma 2. $\square$

---

## 5. Proof of Theorem 1

Combining $V = U \sqcup Y$ with Lemma 1(1), Lemma 1(3), and Lemma 2 gives, for all $k \ge 1$ and $m \ge 1$ (with $B := k(m - 1)$ and $0^0 := 1$),
$$|\operatorname{Vars}(\mathcal{D})| = |U| + |Y| \le m \sum_{j=1}^{k-1} B^j + \max\!\big(0,\, m B^{k-1} - 1\big).$$
We verify the four consequences:
1. For $m = 1$, $B = 0$, so the bound evaluates to $0$.
2. For $k = 1$, the sum $\sum_{j=1}^{0} B^j$ is empty ($0$) and $B^0 = 1$, yielding $|\operatorname{Vars}(\mathcal{D})| \le m - 1$.
3. For $k = 2$ and $m \ge 2$, $B = 2(m - 1) \ge 2$, yielding $|\operatorname{Vars}(\mathcal{D})| \le mB + (mB - 1) = 4m(m - 1) - 1 < 4m^2$.
4. For all $k \ge 2$ and $m \ge 2$, we have $B = k(m - 1) \ge 2$. Observe the exact algebraic identity
   $$(2 B^{k-1} - 2)(B - 1) - (B^k - B) = (B - 2)(B^{k-1} - 1) \ge 0.$$
   Dividing by $B - 1 > 0$ gives
   $$\sum_{j=1}^{k-1} B^j = \frac{B^k - B}{B - 1} \le 2 B^{k-1} - 2.$$
   Substituting into the bound above yields
   $$|\operatorname{Vars}(\mathcal{D})| \le m(2 B^{k-1} - 2) + (m B^{k-1} - 1) = 3 m B^{k-1} - 2m - 1 = 3 k^{k-1} m (m - 1)^{k-1} - 2m - 1 < 3 k^{k-1} m^k.$$

For any fixed positive integer $k$, this gives $|\operatorname{Vars}(\mathcal{D})| = O(|\mathcal{D}|^k)$, establishing Conjecture 1 of Nordström and Razborov (`arXiv:0910.3127v2`, §5). $\square$

---

## 6. Structural Remark: Separating Distinct Variables from Term Count

Ben-Sasson and Nordström's original proof (`arXiv:1008.1789`, Claim 5.11) bounds not only the number of variables but the total number of *terms* in $\mathcal{D}$ by $(km)^{k+1}$. That $(km)^{k+1}$ bound is in fact tight up to $k$-dependent factors for the *number of terms*: lifting the standard triangular minimally unsatisfiable CNF $\{y_1,\; \bar{y}_1 \lor y_2,\; \dots,\; \bar{y}_1 \lor \dots \lor \bar{y}_{t-1}\}$ by $(k-1)$ independent weight-$\le 1$ selector blocks produces a minimally unsatisfiable $k$-DNF set of $O_k(m)$ formulas with $\Theta_k(m^{k+1})$ distinct terms and $\Theta_k(m^k)$ variables. The reason Theorem 1 improves the variable bound from $O_k(m^{k+1})$ to $O_k(m^k)$ is that Lemma 2 avoids summing over the $O(km)$ literals inside each depth-$(k-1)$ star $(i, S) \in \mathcal{P}$, instead exploiting variable sharing across stars via Hall's Marriage Theorem just as Tarsi's lemma does at $k = 1$.
