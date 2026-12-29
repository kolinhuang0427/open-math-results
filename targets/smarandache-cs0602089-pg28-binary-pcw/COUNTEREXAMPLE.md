# Counterexample to Smarandache–Vontobel (`arXiv:cs/0602089v1`, L1562–1567)

## Disproved Statement

In `arXiv:cs/0602089v1` (`smarandache_vontobel_it2006_subm1_arxiv1.tex`, lines 1562–1567; published as *IEEE Trans. Inf. Theory* 53(7):2376–2393, 2007), Smarandache and Vontobel conjecture:

> Let $\mathbf{H} := \mathbf{H}_{\mathrm{PG}(2,q)}$ (for $q = 2^s$, $s \ge 1$) and let $\boldsymbol{\omega} \in \mathcal{K}(\mathbf{H})$ be a minimal pseudo-codeword of type $\mathbf{t}$ with $t_0 \ge 0$, $t_1 > 0$, and $t_\ell = 0$ otherwise. Then $\boldsymbol{\omega}$ is a minimal codeword (of $C_{\mathrm{PG}(2,q)}$).

We show this conjecture is **false** at $q = 8 = 2^3$ ($n = q^2 + q + 1 = 73$, $k = 73 - 3^3 - 1 = 45$).

## Explicit Construction

Represent the finite field $\mathbb{F}_8 = \mathbb{F}_2[\alpha]/(\alpha^3 + \alpha + 1)$ by integers $a = a_0 + 2a_1 + 4a_2 \in \{0, \dots, 7\}$ corresponding to $a_0 + a_1 \alpha + a_2 \alpha^2$.

Let $\mathcal{P} = \mathrm{PG}(2, 8)$ be the set of $73$ normalized nonzero triples over $\mathbb{F}_8$:
- $(1, b, c)$ for $b, c \in \{0, \dots, 7\}$ (indices $8b + c \in \{0, \dots, 63\}$),
- $(0, 1, c)$ for $c \in \{0, \dots, 7\}$ (indices $64 + c \in \{64, \dots, 71\}$),
- $(0, 0, 1)$ (index $72$).

Let the $73$ lines $\ell_p$ ($p \in \mathcal{P}$) be the sets $\{x \in \mathcal{P} : p_0 x_0 + p_1 x_1 + p_2 x_2 = 0\}$ in $\mathbb{F}_8$, and let $\mathbf{H} = \mathbf{H}_{\mathrm{PG}(2,8)} \in \{0,1\}^{73 \times 73}$ be the line-by-point incidence matrix. Because the Desarguesian projective plane $\mathrm{PG}(2,q)$ over $\mathbb{F}_q$ is unique up to projective isomorphism for every prime power $q$ (and at $q = 8$ is in fact the unique projective plane of order $8$), any standard cyclic or non-cyclic choice of $\mathbf{H}_{\mathrm{PG}(2,8)}$ differs from $\mathbf{H}$ only by row and column permutations, which preserve $\mathcal{K}(\mathbf{H})$, its extreme rays, vector types, and membership in $C_{\mathrm{PG}(2,8)}$.

Define the 22-point subset $S \subset \mathcal{P}$ by its indices:
$$S = \{1, 3, 4, 9, 13, 17, 19, 22, 30, 31, 34, 39, 43, 44, 45, 53, 55, 58, 62, 68, 69, 70\},$$
equivalently in projective coordinates over $\mathbb{F}_8$:
$$\begin{aligned}
S = \{&(1,0,1), (1,0,3), (1,0,4), (1,1,1), (1,1,5), (1,2,1), (1,2,3), (1,2,6), \\
      &(1,3,6), (1,3,7), (1,4,2), (1,4,7), (1,5,3), (1,5,4), (1,5,5), (1,6,5), \\
      &(1,6,7), (1,7,2), (1,7,6), (0,1,4), (0,1,5), (0,1,6)\}.
\end{aligned}$$
Let $\boldsymbol{\omega} = \mathbf{1}_S \in \{0, 1\}^{73}$ be the characteristic vector of $S$.

## Proof That $\boldsymbol{\omega}$ Refutes the Conjecture

1. **Type:** $\boldsymbol{\omega}$ has $t_0 = 73 - 22 = 51 \ge 0$, $t_1 = 22 > 0$, and $t_\ell = 0$ for all $\ell \in \mathbb{R}_{\ge 0} \setminus \{0, 1\}$.

2. **Membership in $\mathcal{K}(\mathbf{H})$:** Clearly $\omega_i \ge 0$ for all $i$. For any line $\ell$ and any $i \in \ell$, the fundamental cone inequality $\sum_{i' \in \ell \setminus \{i\}} \omega_{i'} \ge \omega_i$ holds automatically if $i \notin S$, and holds for $i \in S \cap \ell$ iff $|S \cap \ell| \ge 2$. Therefore, $\mathbf{1}_S \in \mathcal{K}(\mathbf{H})$ iff no line is a $1$-secant of $S$.

   Computing $|S \cap \ell|$ over all $73$ lines yields the secant distribution:
   - $6$ lines with $|S \cap \ell| = 0$,
   - $0$ lines with $|S \cap \ell| = 1$,
   - $26$ lines with $|S \cap \ell| = 2$,
   - $28$ lines with $|S \cap \ell| = 3$,
   - $6$ lines with $|S \cap \ell| = 4$,
   - $4$ lines with $|S \cap \ell| = 5$,
   - $3$ lines with $|S \cap \ell| = 6$.

   Check: $6 + 0 + 26 + 28 + 6 + 4 + 3 = 73$. Since no line has $|S \cap \ell| = 1$, all $73 \cdot 9 + 73 = 730$ inequalities defining $\mathcal{K}(\mathbf{H})$ hold, so $\boldsymbol{\omega} \in \mathcal{K}(\mathbf{H})$.

3. **Minimality (extreme ray of $\mathcal{K}(\mathbf{H})$):** A nonzero vector $\boldsymbol{\omega} \in \mathcal{K}(\mathbf{H})$ generates an edge (extreme ray) $\{\alpha \boldsymbol{\omega} : \alpha \ge 0\}$ of the pointed polyhedral cone $\mathcal{K}(\mathbf{H}) \subseteq \mathbb{R}_{\ge 0}^{73}$ iff the set of tight inequalities satisfied with equality at $\boldsymbol{\omega}$ has rank $73 - 1 = 72$, equivalently its real kernel has dimension $1$.

   The full set of tight cone inequalities at $\boldsymbol{\omega} = \mathbf{1}_S$ has size $157$: the $51$ nonnegativity equalities $\omega_i = 0$ ($i \notin S$), the $52$ inequalities from the $26$ $2$-secants ($2$ per $2$-secant), and the $54$ inequalities from the $6$ $0$-secants ($9$ per $0$-secant). Clearly $\mathbf{1}_S$ lies in the kernel of all $157$ tight equalities ($\dim \ker \ge 1$). Conversely, let $\mathbf{v} \in \mathbb{R}^{73}$ satisfy every tight inequality with equality:
   - For each of the $51$ points $i \notin S$, $\omega_i = 0$ is tight, forcing $v_i = 0$.
   - For each of the $26$ lines $\ell$ with $S \cap \ell = \{u, w\}$ (a $2$-secant), both inequalities $\sum_{i' \in \ell \setminus \{u\}} \omega_{i'} \ge \omega_u$ and $\sum_{i' \in \ell \setminus \{w\}} \omega_{i'} \ge \omega_w$ are tight ($1 = 1$), giving $\sum_{i' \in \ell \setminus \{u\}} v_{i'} = v_u$. Since $v_{i'} = 0$ for all $i' \in \ell \setminus \{u, w\}$, this reduces to $v_w = v_u$.

   The graph $G_2(S)$ with vertex set $S$ ($22$ vertices) and edge set given by the $26$ $2$-secants of $S$ is **connected** (verified by DFS in `verify.py`). Hence $v_u = v_w$ for all $u, w \in S$, so $\mathbf{v} = c \cdot \mathbf{1}_S$ for some $c \in \mathbb{R}$ ($\dim \ker \le 1$). Thus the kernel of all $157$ tight equalities has dimension $1$ (rank $72$), proving that $\boldsymbol{\omega} = \mathbf{1}_S$ is a minimal pseudo-codeword of $\mathbf{H}_{\mathrm{PG}(2,8)}$.

4. **Not a codeword (hence not a minimal codeword):** A binary vector $\boldsymbol{\omega} \in \{0,1\}^{73}$ lies in $C_{\mathrm{PG}(2,8)}$ iff $|S \cap \ell|$ is even for every line $\ell$. Here $28 + 4 = 32$ lines meet $S$ in an odd number of points ($3$ or $5$), so $\mathbf{H} \boldsymbol{\omega} \not\equiv \mathbf{0} \pmod 2$. Thus $\boldsymbol{\omega} \notin C_{\mathrm{PG}(2,8)}$.

## Consistency Checks

- **Fundamental polytope membership:** Because every line meets $S$ in $s \in \{0, 2, 3, 4, 5, 6\}$ points, $\frac{1}{3} \mathbf{1}_S$ lies in the local parity-check polytope $\mathcal{P}_\ell$ of every line $\ell$:
  - $s = 0$: $\mathbf{0}$;
  - $s \in \{2, 4, 6\}$: $\frac{1}{3} \mathbf{1}_{S \cap \ell} + \frac{2}{3} \mathbf{0}$;
  - $s = 3$: $\frac{1}{6} \sum_{p \in S \cap \ell} \mathbf{1}_{(S \cap \ell) \setminus \{p\}} + \frac{1}{2} \mathbf{0}$ (each point in $S \cap \ell$ appears in $2$ terms, giving $2 \cdot \frac{1}{6} = \frac{1}{3}$; weights sum to $3 \cdot \frac{1}{6} + \frac{1}{2} = 1$);
  - $s = 5$: $\frac{1}{12} \sum_{p \in S \cap \ell} \mathbf{1}_{(S \cap \ell) \setminus \{p\}} + \frac{7}{12} \mathbf{0}$ (each point in $S \cap \ell$ appears in $4$ terms, giving $4 \cdot \frac{1}{12} = \frac{1}{3}$; weights sum to $5 \cdot \frac{1}{12} + \frac{7}{12} = 1$).
  Hence $\frac{1}{3}\mathbf{1}_S \in \mathcal{P}(\mathbf{H}_{\mathrm{PG}(2,8)})$ (and in fact $\frac{2}{3}\mathbf{1}_S \in \mathcal{P}(\mathbf{H}_{\mathrm{PG}(2,8)})$ via the $3$-cover below).
- **Explicit $3$-cover (triple-cover) realization of $2\mathbf{1}_S$ and impossibility of a $2$-cover:**
  No $2$-cover of the Tanner graph $\mathsf{T}(\mathbf{H}_{\mathrm{PG}(2,8)})$ can realize $2\mathbf{1}_S$: a $2$-cover codeword projecting to $2\mathbf{1}_S$ would satisfy $\frac{1}{2}(2\mathbf{1}_S) = \mathbf{1}_S \in \mathcal{P}(\mathbf{H}_{\mathrm{PG}(2,8)})$, contradicting $\mathcal{P}(\mathbf{H}) \cap \{0,1\}^{73} = C_{\mathrm{PG}(2,8)}$ (directly, every $i \in S$ would have both lifted copies equal to $1$ and every $i \notin S$ equal to $0$, forcing both lifted check nodes of every $3$-secant and $5$-secant to have odd weight $3$ or $5$). Instead, the minimum cover degree realizing $2\mathbf{1}_S$ is **$M = 3$** (a triple cover): assign lifted variable values $(1, 1, 0)$ to every $i \in S$ and $(0, 0, 0)$ to every $i \notin S$, and for each line $\ell$ with $s = |S \cap \ell|$, choose edge permutations $\pi_{\ell, i} \in S_3$ ($i \in \ell$) so that the $1$-valued incident sets on the three lifted check sheets $(\ell^{(0)}, \ell^{(1)}, \ell^{(2)})$ are:
  - $s \in \{0, 2, 4, 6\}$: $(S \cap \ell,\; S \cap \ell,\; \emptyset)$ (weights $s, s, 0$, all even);
  - $s = 3$ ($S \cap \ell = \{a, b, c\}$): $(\{a, b\},\; \{a, c\},\; \{b, c\})$ (weights $2, 2, 2$, all even);
  - $s = 5$ ($S \cap \ell = \{a, b, c, d, e\}$): $(\{a, b, c, d\},\; \{a, b, c, e\},\; \{d, e\})$ (weights $4, 4, 2$, all even).
  In every case each $i \in S \cap \ell$ sends its two $1$-sheets to $2$ distinct check sheets and its $0$-sheet to the remaining sheet (while each $i \in \ell \setminus S$ uses the identity permutation), so explicit edge permutations $\pi_{\ell, i} \in S_3$ satisfy all $3 \times 73 = 219$ lifted check nodes with even parity (verified explicitly in `verify.py`).
- **Consistency with paper bounds:** $C_{\mathrm{PG}(2,8)}$ has $\operatorname{rank}_{\mathbb{F}_2}(\mathbf{H}) = 28$ ($k = 45$). Lemma (L1576–1583) requires $\operatorname{wt}_H(\boldsymbol{\omega}) \le n - k + 1 = 29$; here $22 \le 29$. Theorem `\ref{theorem:awgnc:pseudo:weight:lower:bound:5:1}` (L1517–1537) requires $w_p^{\mathrm{AWGNC}}(\boldsymbol{\omega}) \ge 13$; here $w_p^{\mathrm{AWGNC}}(\mathbf{1}_S) = 22^2 / 22 = 22 \ge 13$.

## Verification

Run `.venv/bin/python -B -W error -u targets/smarandache-cs0602089-pg28-binary-pcw/verify.py`. It uses pure Python built-ins only (`IMPORTS: []`, zero floats, zero complex, zero `ast.Div`, zero `ast.FloorDiv`, zero `ast.Pow`) and checks:
- $\mathbb{F}_8$ field axioms (commutativity, associativity, distributivity, nonzero inverses) for $\alpha^3 + \alpha + 1 = 0$,
- all projective plane axioms for $\mathrm{PG}(2,8)$ ($73$ points, $73$ lines, uniform degrees $9$, every pair of distinct points on a unique line, every pair of distinct lines intersecting in a unique point),
- $\operatorname{rank}_{\mathbb{F}_2}(\mathbf{H}) = 28$ ($k = 73 - 28 = 45$),
- exact type $(t_0, t_1) = (51, 22)$,
- all $730$ fundamental cone inequalities,
- exact secant histogram `{0: 6, 2: 26, 3: 28, 4: 6, 5: 4, 6: 3}` (0 unisecants, 32 odd-weight lines),
- connectivity of the 2-secant graph $G_2(S)$ (proving $\dim \ker(\text{tight equalities}) = 1$ over $\mathbb{R}$),
- exact scaled membership $\frac{1}{3}\mathbf{1}_S \in \mathcal{P}(\mathbf{H})$ (using denominator $12$ in pure integers), impossibility of any $2$-cover realization of $2\mathbf{1}_S$, and explicit $3$-cover edge permutations $\pi_{\ell, i} \in S_3$ realizing $2\mathbf{1}_S$ with even parity on all $3 \times 73 = 219$ lifted check nodes.
