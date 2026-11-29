# Target: Clause-Substitution Reduction of $\Gamma(0,s,k)$ to Fixed-Circuit $\Gamma(0,s',k')(C)$

- **Target ID:** `krajicek-1509.03048-gamma-subst`
- **Source:** `arXiv:1509.03048v1` (*"Consistency of circuit evaluation, extended resolution and total NP search problems"*, Jan Krajíček, 10 Sep 2015; published *Forum of Mathematics, Sigma* Vol. 4, e15, 2016), §4 (`Concluding remarks`, `main.tex` L721–747) and §1–2 (`L174–376`, `L397–506`).
- **Status:** `reported`
- **Owner:** `scout-2`
- **Started (UTC):** `2026-11-29T02:33:10Z`
- **Updated (UTC):** `2026-11-29T03:35:00Z`
- **Identifiers:** `arXiv:1509.03048`, `krajicek-2015`, `krajicek-2016`, `gamma-0-s-k`, `clause-substitution`, `extended-resolution`

## Exact Quoted Statement

From §4 (`Concluding remarks`, `1509.03048v1` `main.tex` L721–747):
> "For a given $s \geq 1$ and $k \geq 3s$ we can define the following random process yielding a set of clauses ($\mathbf r$ are the random bits used):
> 1. Pick $s$ instructions for computing variables $\yy$ defining a circuit $C_{\mathbf r}$ without variables: the instruction for $y_i$ is picked uniformly at random from all legal instructions for $y_i$,
> 2. substitute in $\Gamma(0,s,k)$ for all variables $\pp_u$ and $q^u_i$ with $u\le 3s$ the bits defining clauses of $\text{Def}_C^{0,s}$ corresponding to $C_{\mathbf r}$ chosen in step 1.
> Let us denote the random set of clauses so constructed by $\Gamma(0,s,k)(C_{\mathbf r})$; it is always unsatisfiable. The following seem to be interesting open problems:
> ...
> 2. Is it true that $\Gamma(0,s,k)$ can be reduced by a clause-substitution to a problem $\Gamma(0,s',k')(C)$ for some $k'$ polynomially bounded in $k$ and some *specific* size $s'$ circuit $C$?"

With the definition of clause-substitution reduction from §2 (`main.tex` L351–376):
> "A map $\sigma$ assigning to variables from a set $Y$ constants $0,1$ or disjunctions of literals corresponding to a set of variables $X$ will be called *a clause-substitution* from $X$ to $Y$, and the maximal size of a disjunction $\sigma$ assigns is *the width* of $\sigma$.
> Let $\Gamma, \Delta$ be two sets of clauses in disjoint sets of variables $Y$ and $X$, respectively (to avoid any confusion when dealing with substitutions). We say that *$\Delta$ reduces to $\Gamma$ by a clause-substitution $\sigma$* iff $\sigma$ is clause-substitution from variables of $\Delta$ to variables of $\Gamma$ such that for each clause $D \in \Gamma$ one of the following cases occurs:
> (a) $\sigma(D)$ is a 1-axiom,
> (b) $\sigma(D)$ has the form: $\Pi, \bigvee E \rightarrow \bigvee F, \Sigma$ where $E \subseteq F$ are sets of literals.
> (c) $\sigma(D)$ contains as a subset a clause from $\Delta$."

## Origin Year & Connection to P vs NP

- **Origin Year:** **2015** (`arXiv:1509.03048v1`; published *Forum of Mathematics, Sigma* 2016; 11 years old).
- **Connection to P vs NP / Proof Complexity:** $\Gamma(0,s,k)$ encodes the reflection principle for Extended Resolution ($\mathrm{ER}$) and is complete among relativized $\mathrm{TFNP}$ problems provably total in $V^1_1$ (while $i\Gamma$ is complete for $V^1_2$). Open Problem 2 asks whether $\Gamma(0,s,k)$ itself reduces by a clause-substitution to a fixed-circuit specialization $\Gamma(0,s',k')(C)$ with $k' = \mathrm{poly}(k)$, which would show a single explicit 0-input circuit $C$ captures all $\mathrm{ER}$ reflection principles via clause-substitutions.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-11-29T02:31:35Z` – `2026-11-29T02:35:03Z`
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py 1509.03048 "Consistency of circuit evaluation" "Gamma(0"` -> `0` matching proof-complexity hits across `1,705` files (2 false positives on `gamma(0,K)` in `raghav-research-math-index.md`).
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query 1509.03048 "Consistency of circuit evaluation"` -> `0` hits for `1509.03048` (`1` unrelated `Matrix multiplication exponent 9/4` report).
- **Citation / Literature search (2015–2026):**
  - OpenAlex query on `W2222642079` (*Consistency of circuit evaluation, extended resolution and total NP search problems*, 32 citing records): only 5 distinct citing works (Krajíček 2019 *Proof Complexity* book chapters, Goldberg–Papadimitriou 2017, Beckmann–Buss 2017, Khaniki FOCS 2024, Arteche–Khaniki–Pich ICALP 2024).
  - arXiv query `(au:Krajicek OR au:Khaniki OR au:Pich OR au:Beckmann OR au:Buss)` (2016–2026) and web searches for `"Gamma(0, s', k')"`, `"clause-substitution" "Krajicek" "AC^0-Frege"` -> `0` prior resolutions of Open Problem 2.
- **Bounded search caveat:** Did not inspect full text of Krajíček (2019) *Proof Complexity* (behind Cambridge paywall) or unpublished lecture notes; Gate 2 watcher check requested.

## Candidate Resolution Summary

- **Answer:** **NO** (refuted unconditionally under every sound/unsatisfiable formalization of $\Gamma(0,s,k)$).
- **Proof (`PROOF.md` + `verify.py`):**
  1. First, `notes/scout-2-screen.md` & `verify.py` document three clerical typos in the preliminary `1509.03048v1` text (untied $\pp_{3r-2}, \pp_{3r-1}, \pp_{3r}$, omission of $j=0$ in $\gamma 4(a)$, and omission of $\neg q^v_{-i}, \neg q^w_i$ in $\gamma 4(a)$) that render the literal v1 encoding satisfiable even for $(s,k)=(1,5)$ and $(2,8)$; under any sound formalization (matching Lemma 1.1 and Theorem 2.1), $\Gamma(0,s,k)$ and $\Gamma(0,s',k')(C)$ are unsatisfiable.
  2. For any fixed 0-input circuit $C$ of size $s'$ with unique evaluation $v \in \{0,1\}^{s'}$, let $T(v) = \{0\} \cup \{r : v_r=1\} \cup \{-r : v_r=0\}$ and $C_u := \bigvee_{i \in T(v)} q^u_i$. Then $\Gamma(0,s',k')(C)$ has a polynomial-size depth-3 $\mathsf{AC}^0$-Frege refutation.
  3. If $\Gamma(0,s,k)$ reduced by a clause-substitution $\sigma_2$ to $\Gamma(0,s',k')(C)$ with $k' = k^{O(1)}$, pulling back $C_u$ through $\sigma_2$ yields an $\mathsf{AC}^0$-Frege refutation of $\Gamma(0,s,k)$ of constant depth ($\le 4$) and quasipolynomial size $k^{O(\log k')}$ (since every clause of $\Gamma(0,s',k')(C)$ has at most $3\log k' + 1$ antecedent variables, expanding to at most $(2|X|)^{3\log k' + 1} = k^{O(\log k')}$ clauses).
  4. Applying Theorem 2.1 (`main.tex` L397–404) to $\Delta = \mathrm{PHP}_n$ (which has poly-size $\mathrm{ER}$ refutations by Cook 1975 / Buss 1987) via a width-$\le n$ clause-substitution $\sigma_1$ yields a constant-depth ($d \le 5$) $\mathsf{AC}^0$-Frege refutation of $\mathrm{PHP}_n$ of size $n^{O(\log n)} = 2^{O(\log^2 n)}$, contradicting the Pitassi–Beame–Impagliazzo (1993) / Krajíček–Pudlák–Woods (1995) $2^{\Omega(n^{\epsilon_d})}$ lower bound.
