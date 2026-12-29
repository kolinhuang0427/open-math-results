# Counterexample: Fixed-Height Extensions of Gurevič's Class $\mathcal{L}$ Are Not Finitely Axiomatizable

## 1. Exact Definitions

In `arXiv:1401.2567v1` (`sumaxioms.tex` §3, L266–274), with $S = \{1\}$, Gurevič's class $\mathcal{L}$ and its base class $\Lambda$ are defined by:
$$\mathcal{L} \ni f, g ::= 1 \mid x_i \mid f + g \mid f g \mid l^f \quad (l \in \Lambda),$$
$$\Lambda \ni f, g ::= 1 \mid x_i \mid f + g \mid f g \mid l_0^f \quad (l_0 \in \Lambda \text{ closed, i.e., no variables}).$$

Note that in $\mathcal{L}$, a base $l \in \Lambda$ may contain variables under $+, \times$ (hence any nonzero polynomial in $\mathbb{N}^+[x_1, \dots, x_k]$ lies in $\Lambda$, writing $x^j$ as repeated multiplication $x \cdot x \cdots x$) and may contain $l_0^f$ with closed base $l_0$ (e.g., $2^x := (1 + 1)^x \in \Lambda$), but **no** variable may appear inside the base of an exponentiation inside $l$.

Define the **variable-in-base nesting depth** $\mathrm{bvd}(e) \in \mathbb{N}$ of an expression $e \in \mathcal{E}$ inductively:
- $\mathrm{bvd}(1) = \mathrm{bvd}(x_i) = 0$;
- $\mathrm{bvd}(f + g) = \mathrm{bvd}(f g) = \max(\mathrm{bvd}(f), \mathrm{bvd}(g))$;
- $\mathrm{bvd}(b^e) = \begin{cases} \mathrm{bvd}(e) & \text{if } b \text{ contains no variables,} \\ \max(1 + \mathrm{bvd}(b),\; \mathrm{bvd}(e)) & \text{if } b \text{ contains at least one variable.} \end{cases}$

Check that:
- $e \in \Lambda \iff \mathrm{bvd}(e) = 0$! (Indeed, $1, x_i$ have $\mathrm{bvd}=0$; $+, \times$ preserve $\mathrm{bvd}=0$; and $b^e$ has $\mathrm{bvd}=0$ iff either $b$ has no variables and $\mathrm{bvd}(e)=0$.)
- $e \in \mathcal{L} \iff \mathrm{bvd}(e) \le 1$, and moreover every subexpression used as a base of a variable-containing exponentiation in $\mathcal{L}$ has $\mathrm{bvd}(b) = 0$!

Define the height-$n$ hierarchy extending $\mathcal{L}$ by allowing bases of exponentiation to contain variables in their bases up to depth $n$:
$$\Lambda_0 := \Lambda, \qquad \Lambda_{k+1} \ni f, g ::= 1 \mid x_i \mid f + g \mid f g \mid l^f \quad (l \in \Lambda_k),$$
$$\mathcal{L}_n \ni f, g ::= 1 \mid x_i \mid f + g \mid f g \mid l^f \quad (l \in \Lambda_n).$$
Equivalently, $\Lambda_k = \{e \in \mathcal{E} : \mathrm{bvd}(e) \le k\}$ and $\mathcal{L}_n = \{e \in \mathcal{E} : \mathrm{bvd}(e) \le n + 1\}$.
(Under the alternative inclusive-height indexing $\mathcal{L}_{\mathrm{inc}, n} := \{e \in \mathcal{E} : \mathrm{bvd}(e) \le n\}$, we have $\mathcal{L}_{\mathrm{inc}, 1} = \mathcal{L}$ and $\mathcal{L}_{\mathrm{inc}, n+1} = \mathcal{L}_n$.)

Observe:
- For $n = 0$ (inclusive $n = 1$): $\mathcal{L}_0 = \mathcal{L}$, for which $\mathsf{HSI}$ is complete (Gurevič 1993, Theorem `fac:L:complete`).
- The **very first** extension is $\mathcal{L}_1 = \{e \in \mathcal{E} : \mathrm{bvd}(e) \le 2\}$ (inclusive $n = 2$), which allows a base $l \in \Lambda_1$ to contain variable-bearing bases of depth $1$ (i.e., elements of $\Lambda_0$).

---

## 2. Theorem (Negative Answer for Every $n \ge 1$, Inclusive $n \ge 2$)

**Theorem.** For every fixed integer $n \ge 1$ (equivalently, for $\mathcal{L}_{\mathrm{inc}, n}$ with every fixed $n \ge 2$):
1. The equational theory of $\mathcal{L}_n$ over $\mathbb{N}^+$ — and the type-isomorphism theory of $\mathcal{L}_n$ (both for finite-set base types and for general base types) — is **not** completely axiomatized by $\mathsf{HSI}$.
2. In fact, neither theory is finitely axiomatizable by **any** finite set $T$ of equations valid in $\mathbb{N}^+$ (in particular, by no finite extension $T$ of $\mathsf{HSI}$).

**Proof.**

Since $\mathcal{L}_1 \subseteq \mathcal{L}_n$ for every $n \ge 1$, it suffices to prove both claims for $\mathcal{L}_1 = \{e \in \mathcal{E} : \mathrm{bvd}(e) \le 2\}$.

### Part 1: Incompleteness of $\mathsf{HSI}$ (via Wilkie's equation)

Consider Wilkie's equation (`arXiv:1401.2567v1`, `eq:wilkie`):
$$W:\quad (A^x + B^x)^y (C^y + D^y)^x \;=\; (A^y + B^y)^x (C^x + D^x)^y,$$
where
$$A = 1 + x, \quad B = 1 + x + x^2, \quad C = 1 + x^3, \quad D = 1 + x^2 + x^4,$$
writing $x^2 = x \cdot x$, $x^3 = x \cdot x \cdot x$, $x^4 = x \cdot x \cdot x \cdot x$ as pure multiplication terms in $\mathcal{E}$.

**Syntactic membership in $\mathcal{L}_1$:**
- $A, B, C, D$ use only $1, x, +, \times$, so $\mathrm{bvd}(A) = \mathrm{bvd}(B) = \mathrm{bvd}(C) = \mathrm{bvd}(D) = 0$, i.e., $A, B, C, D \in \Lambda_0$.
- Since $A, B, C, D$ contain $x$ and $\mathrm{bvd}(x) = \mathrm{bvd}(y) = 0$, we have $\mathrm{bvd}(A^x) = \mathrm{bvd}(B^x) = \mathrm{bvd}(C^y) = \mathrm{bvd}(D^y) = 1$, and likewise with $x \leftrightarrow y$.
- Hence $A^x + B^x, C^y + D^y, A^y + B^y, C^x + D^x \in \Lambda_1$ (all have $\mathrm{bvd} = 1$).
- Raising them to $y$ or $x$ yields $(A^x + B^x)^y, (C^y + D^y)^x, (A^y + B^y)^x, (C^x + D^x)^y \in \mathcal{L}_1$ (all have $\mathrm{bvd} = 2$).
- Multiplying gives $W_{\mathrm{lhs}}, W_{\mathrm{rhs}} \in \mathcal{L}_1$.

**Semantic validity:** In $\mathbb{Q}(x)$,
$$A \cdot D = (1 + x)(1 + x^2 + x^4) = 1 + x + x^2 + x^3 + x^4 + x^5 = (1 + x + x^2)(1 + x^3) = B \cdot C.$$
Setting $\lambda = B/A = D/C > 0$ for every $x \in \mathbb{N}^+$, we have $A^u + B^u = A^u(1 + \lambda^u)$ and $C^u + D^u = C^u(1 + \lambda^u)$ for all $u \in \mathbb{N}^+$, so
$$W_{\mathrm{lhs}} = A^{xy}(1+\lambda^x)^y C^{xy}(1+\lambda^y)^x = A^{xy} C^{xy}(1+\lambda^x)^y(1+\lambda^y)^x = W_{\mathrm{rhs}}.$$
Thus $\mathbb{N}^+ \vDash W$. By Wilkie (2000) (`eq:wilkie` in `1401.2567`), $\mathsf{HSI} \nvdash W$. By `1401.2567` Theorem `thm:hsistar:sound`, Theorem `thm:wilkie`, and Corollary `cor:hsistar:complete`, $\llbracket W_{\mathrm{lhs}} \rrbracket_\rho \cong \llbracket W_{\mathrm{rhs}} \rrbracket_\rho$ for every finite-set interpretation $\rho$ (since $\mathbb{N}^+ \vDash W \implies \mathsf{HSI}^* \vdash W \implies \llbracket W_{\mathrm{lhs}} \rrbracket_\rho \cong \llbracket W_{\mathrm{rhs}} \rrbracket_\rho$), yet $\mathsf{HSI} \nvdash W$. (Moreover, $W$ is the $m = 3$ specialization of Gurevič's family with $2^x$ replaced by $y$; Part 2 below gives non-finite-axiomatizability for *all* base types as well.)

### Part 2: Non-Finite-Axiomatizability (via Gurevič's infinite family $(G_m)$)

For every odd integer $m > 3$, consider Gurevič's equation (`arXiv:1401.2567v1`, `eq:gurevic`):
$$G_m:\quad (A^{2^x} + B_m^{2^x})^x (C_m^x + D_m^x)^{2^x} \;=\; (A^x + B_m^x)^{2^x} (C_m^{2^x} + D_m^{2^x})^x,$$
where $2^x := (1 + 1)^x$ and (using pure multiplication for $x^j$):
$$A = 1 + x, \quad B_m = \sum_{j=0}^{m-1} x^j, \quad C_m = 1 + x^m, \quad D_m = \sum_{j=0}^{m-1} x^{2j}.$$

**Syntactic membership in $\mathcal{L}_1$ (for every $m \ge 1$):**
- $A, B_m, C_m, D_m$ contain only $1, x, +, \times$, so $\mathrm{bvd} = 0$ (all lie in $\Lambda_0$).
- $1 + 1$ contains **no** variables, so $\mathrm{bvd}(2^x) = \mathrm{bvd}((1+1)^x) = \mathrm{bvd}(x) = 0$, hence $2^x \in \Lambda_0$!
- Therefore $A^{2^x}, B_m^{2^x}, C_m^x, D_m^x, A^x, B_m^x, C_m^{2^x}, D_m^{2^x}$ all have $\mathrm{bvd} = 1$, so the four sums $A^{2^x} + B_m^{2^x}$, $C_m^x + D_m^x$, $A^x + B_m^x$, $C_m^{2^x} + D_m^{2^x}$ all lie in $\Lambda_1$ ($\mathrm{bvd} = 1$).
- Raising each to $x$ or $2^x$ (both having $\mathrm{bvd} = 0$) gives four terms with $\mathrm{bvd} = 2$, so both $G_{m,\mathrm{lhs}}$ and $G_{m,\mathrm{rhs}}$ lie in $\mathcal{L}_1$ (and hence in $\mathcal{L}_n$ for every $n \ge 1$, and in $\mathcal{L}_{\mathrm{inc}, n}$ for every $n \ge 2$).

**Semantic validity in $\mathbb{N}^+$:** Over $\mathbb{Q}[x]$,
$$(1 - x) A D_m = (1 - x^2) \sum_{j=0}^{m-1} x^{2j} = 1 - x^{2m} = (1 - x^m)(1 + x^m) = (1 - x) B_m C_m,$$
so $A D_m = B_m C_m$ as polynomials in $\mathbb{N}[x]$! Setting $\lambda = B_m / A = D_m / C_m > 0$ for every $x \in \mathbb{N}^+$ and letting $u = x$, $v = 2^x$:
$$G_{m,\mathrm{lhs}} = (A^v(1+\lambda^v))^u (C_m^u(1+\lambda^u))^v = A^{uv} C_m^{uv} (1+\lambda^v)^u (1+\lambda^u)^v = G_{m,\mathrm{rhs}}.$$
Thus $\mathbb{N}^+ \vDash G_m$ for every $m \ge 1$.

**Validity as type isomorphisms:** As cited in `arXiv:1401.2567v1` (L225), Fiore, Di Cosmo, and Balat (2006) proved that Gurevič's equations $(G_m)$ are valid type isomorphisms $\llbracket G_{m,\mathrm{lhs}} \rrbracket \cong \llbracket G_{m,\mathrm{rhs}} \rrbracket$ in $\mathcal{E}$ (for general base types; and for finite-set base types this also follows immediately from $\mathbb{N}^+ \vDash G_m$ + `1401.2567` Theorem `thm:hsistar:sound` + `thm:wilkie`).

**Non-finite-axiomatizability:** Suppose for contradiction that some finite set $T$ of equations valid in $\mathbb{N}^+$ (in particular, any finite extension of $\mathsf{HSI}$, or any finite set of valid type-isomorphism axioms) derived all equations true in $\mathbb{N}^+$ (resp. all valid type isomorphisms) between terms of $\mathcal{L}_n$ ($n \ge 1$). Since $G_{m,\mathrm{lhs}}, G_{m,\mathrm{rhs}} \in \mathcal{L}_1 \subseteq \mathcal{L}_n$ and $\mathbb{N}^+ \vDash G_m$ (and $\llbracket G_{m,\mathrm{lhs}} \rrbracket \cong \llbracket G_{m,\mathrm{rhs}} \rrbracket$) for every odd $m > 3$, the finite set $T$ would derive $G_m$ for every odd $m > 3$. (Even if $T$ is required to contain $\mathsf{HSI}$, $T \cup \mathsf{HSI}$ is still finite!) This contradicts Gurevič (1990) (stated verbatim in `arXiv:1401.2567v1`, L218–223): for every finite extension $T'$ of $\mathsf{HSI}$ (valid in $\mathbb{N}^+$), there exists an odd $m > 3$ such that $T' \nvdash G_m$. $\square$

---

## 3. Exact Caveat Check

What if a reader interprets "allow bases of exponentiation to contain variables in their bases of exponentiation up to height $n$" as extending **Henson–Rubel's $\mathcal{L}(S)$** (only allowing $x_i^f$, forbidding sums like $1+x$ inside inner bases) rather than **Gurevič's $\mathcal{L}$** (which already allows all polynomials in $\Lambda$)? Our proof explicitly targets the verbatim question in `1401.2567` §4.1, which immediately follows a discussion of extending **Gurevič's $\mathcal{L}$** (`"the class $\mathcal{L}$ can be further extended"`). Note that even in `1401.2567` Example `example2`, the authors explicitly identify $\mathcal{L}$'s prohibition as `"bases of exponentiation are not allowed to contain bases of exponentiation that contain variables"` — the exact condition relaxed by $\mathcal{L}_1$, which already contains both $W$ and every $G_m$.
