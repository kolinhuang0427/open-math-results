# Proof: $\#\mathrm{ABD}(\mathrm{M}, \mathcal{F})$ is $\#\cdot\mathrm{coNP}$-Complete

**Status:** Complete proof via a parsimonious polynomial-time reduction with zero-float mechanical verification ([`verify.py`](verify.py)).

## 1. Theorem Statement

Let $B$ be any finite basis for the clone $\mathrm{M}$ of all monotone Boolean functions ($[B] = \mathrm{M}$, e.g., $B = \{\land, \lor, 0, 1\}$, or any basis with $\mathrm{M}_2 = [\{\land, \lor\}] \subseteq [B] \subseteq \mathrm{M}$ over $\{\land, \lor\}$-formulae). Then counting full explanations for symmetric propositional abduction with $B$-formula manifestations, $\#\mathrm{ABD}(B, \mathcal{F})$ (and specifically $\#\mathrm{ABD}(\mathrm{M}, \mathcal{F})$), is **$\#\cdot\mathrm{coNP}$-complete** under parsimonious polynomial-time reductions.

This resolves the open problem in Creignou, Schmidt, and Thomas (`arXiv:1006.4923v1` `abduction.tex` `L1587–1590` / *J. Logic and Computation* **22**(5):1145–1170, 2012).

## 2. Membership in $\#\cdot\mathrm{coNP}$

As noted in `arXiv:1006.4923v1` (`L1503–1504`), an explanation $E \subseteq \mathrm{Lits}(A)$ with $\mathrm{Vars}(E) = A$ has polynomial length $|A|$, and verifying whether $\Gamma \land E$ is satisfiable and $\Gamma \land E \models \varphi$ lies in $\mathrm{P}^{\mathrm{NP}} = \Delta_2^p$ (in fact directly in $\mathrm{coNP}$ for monotone $\Gamma, \varphi$, since $\Gamma \land E$ is satisfiable iff setting all $V \setminus A$ variables to $1$ satisfies $\Gamma$, which is in $\mathrm{P}$, while $\Gamma \land E \models \varphi$ is a $\mathrm{coNP}$ tautology check). Since $\#\cdot\Delta_2^p = \#\cdot\mathrm{coNP}$ (Hemaspaandra–Vollmer 1995), $\#\mathrm{ABD}(\mathrm{M}, \mathcal{F}) \in \#\cdot\mathrm{coNP}$.

## 3. Parsimonious Reduction from $\#\text{-}\forall\text{-}\mathrm{DNF}$

Let an arbitrary instance of the $\#\cdot\mathrm{coNP}$-complete problem $\#\text{-}\forall\text{-}\mathrm{DNF}$ (Durand–Hermann–Kolaitis 2005; `arXiv:1006.4923v1` `L1506–1508`) be given by
$$\psi(x_1,\dots,x_n) = \forall y_1 \cdots \forall y_m\, \phi(x_1,\dots,x_n, y_1,\dots,y_m),$$
where $\phi = \bigvee_{k \in I} T_k$ is a DNF formula over variables $x_1,\dots,x_n, y_1,\dots,y_m$. We want to count the number of assignments $x \in \{0,1\}^n$ such that $\forall y \in \{0,1\}^m,\; \phi(x, y) = 1$.

### Construction
Introduce fresh pairwise distinct propositional variables:
- $x_1, \dots, x_n, x'_1, \dots, x'_n$ (forming the hypothesis set $A := \{x_1,\dots,x_n, x'_1,\dots,x'_n\}$ of size $2n$),
- $r_1, \dots, r_n, r'_1, \dots, r'_n, y_1, \dots, y_m, y'_1, \dots, y'_m$, and a switch variable $s$ (forming the non-hypothesis varied variables $V \setminus A$, disjoint from $A$).

Obtain a purely monotone DNF $\phi^+(r, r', y, y')$ from $\phi(x, y)$ by replacing every positive literal $x_i$ with $r_i$, every negative literal $\neg x_i$ with $r'_i$, every positive literal $y_j$ with $y_j$, and every negative literal $\neg y_j$ with $y'_j$ (assuming $n \ge 1$ and replacing any empty tautological term with $(r_1 \lor r'_1)$, which evaluates to $1$ whenever $\Gamma = 1$ and $x' = \neg x$).

Define the abduction instance $\mathcal{P} = (\Gamma, A, \varphi)$ by:
$$\Gamma := \left\{\left[ \left(\bigwedge_{i=1}^n (x_i \lor x'_i)\right) \land \left(\bigwedge_{i=1}^n ((x_i \land r_i) \lor (x'_i \land r'_i))\right) \land \left(\bigwedge_{j=1}^m (y_j \lor y'_j)\right) \land s \right] \lor \bigvee_{i=1}^n (x_i \land x'_i) \right\},$$
$$\varphi := s \land \left[ \left(\bigvee_{i=1}^n (r_i \land r'_i)\right) \lor \left(\bigvee_{j=1}^m (y_j \land y'_j)\right) \lor \phi^+(r, r', y, y') \right].$$
Notice:
1. Both $\Gamma$ and $\varphi$ use only $\land$ and $\lor$ ($\in \mathrm{M}_2 \subseteq \mathrm{M}$), with size linear in $|\phi| + n + m$.
2. $\mathrm{Vars}(\varphi) \subseteq \{r, r', y, y', s\} = \mathrm{Vars}(\Gamma) \setminus A$, matching the exact definition of $\mathrm{ABD}(B, \mathcal{F})$ (`1006.4923` `L430`).
3. For any finite basis $B$ generating $\mathrm{M}$ ($[B] = \mathrm{M}$), $0, 1 \in [B]$ have constant-size representations; furthermore, selecting a minimal prime implicant of size $\ge 2$ from some $g_1 \in B$ (with remaining variables fixed to $0,1$) yields a $B$-representation of $u \land v$ in which each of $u, v$ appears **once**, and dually a minimal prime implicate of size $\ge 2$ from some $g_2 \in B$ yields a $B$-representation of $u \lor v$ in which each of $u, v$ appears **once**. Replacing each $\land, \lor$ node in $\Gamma, \varphi$ locally preserves polynomial size (linear blowup, zero exponential blowup) for every finite basis $B$ with $[B] = \mathrm{M}$.

### Proof of Parsimonious Equivalence
Identify each full explanation $E \subseteq \mathrm{Lits}(A)$ ($\mathrm{Vars}(E) = A$) with the Boolean vector $(x, x') \in \{0,1\}^{2n}$ assigning $x_i = 1$ iff $x_i \in E$ and $x'_i = 1$ iff $x'_i \in E$. Check all three cases for $(x, x')$:

- **Case 1: $(x_i, x'_i) = (1, 1)$ for at least one $i \in \{1,\dots,n\}$.**
  Then $\bigvee_{i=1}^n (x_i \land x'_i) = 1$, so $\Gamma \land E \equiv 1$ identically over $V \setminus A$. Setting $s = 0$ (with arbitrary $r, r', y, y'$) satisfies $\Gamma \land E$ while making $\varphi = 0$. Hence $\Gamma \land E \not\models \varphi$, so no such $E$ is an explanation.

- **Case 2: $(x_\ell, x'_\ell) \neq (1, 1)$ for all $\ell$, and $(x_i, x'_i) = (0, 0)$ for at least one $i$.**
  Then $\bigvee_{\ell=1}^n (x_\ell \land x'_\ell) = 0$ and $(x_i \lor x'_i) = 0$, so $\Gamma \land E$ simplifies to $0$ (unsatisfiable). Hence no such $E$ is an explanation.

- **Case 3: $(x_i, x'_i) \in \{(1, 0), (0, 1)\}$ for every $i \in \{1,\dots,n\}$ (i.e., $x' = \neg x$).**
  Here $\bigvee_{i=1}^n (x_i \land x'_i) = 0$ and $\bigwedge_{i=1}^n (x_i \lor x'_i) = 1$.
  - *Satisfiability:* Setting $s = 1$ and $r_i = r'_i = y_j = y'_j = 1$ satisfies every conjunct of $\Gamma$, so $\Gamma \land E$ is always satisfiable.
  - *Entailment ($\Gamma \land E \models \varphi$):* Any assignment $w = (r, r', y, y', s) \in \{0,1\}^{2n+2m+1}$ satisfies $\Gamma \land E$ iff:
    $$s = 1, \qquad (\forall i:\; (x_i = 1 \implies r_i = 1) \land (x_i = 0 \implies r'_i = 1)), \qquad (\forall j:\; y_j \lor y'_j = 1).$$
    If for any $i$ we have $r_i = r'_i = 1$, or for any $j$ we have $y_j = y'_j = 1$, then together with $s = 1$ we obtain $\varphi(w) = 1$ immediately. Thus $\Gamma \land E \models \varphi$ holds if and only if $\varphi(w) = 1$ for all $w$ with $s = 1$, $r = x$, $r' = \neg x$, and $y' = \neg y$, on which all $(r_i \land r'_i)$ and $(y_j \land y'_j)$ vanish and $\varphi(w) = \phi^+(x, \neg x, y, \neg y) = \phi(x, y)$.

Therefore $E$ is a full explanation of $\mathcal{P}$ if and only if $x' = \neg x$ and $\forall y \in \{0,1\}^m,\; \phi(x, y) = 1$. Consequently,
$$\#\mathrm{ABD}(B, \mathcal{F})(\mathcal{P}) = \#\{x \in \{0,1\}^n : \forall y \in \{0,1\}^m,\; \phi(x, y) = 1\}.$$
Hence $\#\mathrm{ABD}(B, \mathcal{F})$ is $\#\cdot\mathrm{coNP}$-complete via a parsimonious polynomial-time reduction. $\square$
