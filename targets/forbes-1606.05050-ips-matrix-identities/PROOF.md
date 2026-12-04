# Proof: Determinant Is Not Intrinsic to IPS Refutations of $\{XY - I_n, YX - 2I_n\}$

## 1. Statement & Answer

**Target Question (`arXiv:1606.05050v1` §7 Item 4 / *ToC* 2021 `v017a010` §8 Item 4, pp. 69–70):**
For $n \times n$ symbolic matrices $X = (x_{ij})$, $Y = (y_{ij})$ and the unsatisfiable polynomial system
$$\mathcal{F}_n = \big\{ (XY - I_n)_{ij} = 0,\ (YX - 2I_n)_{ij} = 0 \;\big|\; 1 \le i,j \le n \big\},$$
is computing the determinant $\det_n$ intrinsic to Ideal Proof System (`IPS`) refutations of $\mathcal{F}_n$?

**Answer:** **NO.** We exhibit two explicit, polynomial-size, constant-depth, linear-in-axioms ($\mathrm{IPS}_{\mathrm{LIN}}$) refutations of $\mathcal{F}_n$ that have constant total degree ($\le 4$, independent of $n$) and do not compute or reduce to $\det_n$:
1. **Universal, characteristic-free, noncommutative refutation (`Theorem 1`):** Valid over **every** unital ring $R$ (commutative or noncommutative, in every characteristic including $\mathbb{F}_2$ and $\mathbb{Z}$) and in $\mathrm{ncIPS}_{\mathrm{LIN}}$, of size $O(n^2)$, depth $4$ ($\Sigma\Pi\Sigma\Pi$, factored) / depth $2$ ($\Sigma\Pi$, expanded $2n^2 + 1$ monomials), and total degree $3$ in $(X, Y, Z, W)$ (uncancelled substituted degree $4$ in $(X, Y)$).
2. **Trace refutation (`Theorem 2`):** Valid whenever $\mathrm{char}(\mathbb{F}) \nmid n$, of size $2n + 1$, depth $1$ ($\Sigma$, trivially $\subseteq \Sigma\Pi$), Nullstellensatz degree $2$ in $(X, Y)$, and $0$ multiplications involving $X$ or $Y$.

We also establish (`Theorem 3`) why $\{XY - I_n, YX - 2I_n\}$ collapses while the Soltys–Cook / Grochow–Pitassi **Inversion Principle** $\{XY - I_n = 0, (YX)_{11} = 0\}$ ($n \ge 2$) genuinely blocks both noncommutative `ncIPS` proofs (admitting an explicit $V \cong V \oplus V$ split-shift operator model for $\mathcal{G}_n = \{XY - I_n, YX - (I_n - E_{11})\}$) and naive trace comparisons, whereas over any field $\mathbb{F}$ (or unital ring $R$ where $M^2 - M$ has a unit entry), any full-matrix system $\{XY - I_n, YX - M\}$ with $M^2 \ne M$ (such as $M = I_n + E_{12}$ over every $R$, or $M = 2I_n$ when $2 \in R^\times$) collapses in degree-$4$ $\mathrm{ncIPS}_{\mathrm{LIN}}$.

---

## 2. Preliminaries (`IPS`, `IPS_{LIN}`, and `ncIPS_{LIN}`)

Let $R$ be any unital ring (e.g. $\mathbb{Z}$ or a field $\mathbb{F}$). Let $Z = (Z_{ij})_{1\le i,j\le n}$ and $W = (W_{ij})_{1\le i,j\le n}$ be formal placeholder variables for the $2n^2$ axioms $A_{ij} := (XY - I_n)_{ij}$ and $B_{ij} := (YX - 2I_n)_{ij}$.

An algebraic circuit (respectively noncommutative circuit) $C(X, Y, Z, W)$ is an **$\mathrm{IPS}$ refutation** (resp. **$\mathrm{ncIPS}$ refutation**) of $\mathcal{F}_n$ over $R$ if as formal polynomials in $R[X, Y, Z, W]$ (resp. $R\langle X, Y, Z, W\rangle$):
1. $C(X, Y, 0, 0) \equiv 0$, and
2. $C(X, Y, XY - I_n, YX - 2I_n) \equiv 1$.

If additionally $C(X, Y, Z, W)$ is homogeneous of degree $1$ in the placeholder variables $(Z, W)$ (i.e., $C = \sum_{i,j} P_{ij}(X,Y) Z_{ij} + \sum_{i,j} Q_{ij}(X,Y) W_{ij}$ in the commutative case, or $\sum_{i,j} P_{ij} Z_{ij} P'_{ij} + \sum_{i,j} Q_{ij} W_{ij} Q'_{ij}$ in the noncommutative case), it is an **$\mathrm{IPS}_{\mathrm{LIN}}$** (resp. **$\mathrm{ncIPS}_{\mathrm{LIN}}$**) refutation. Note that `IPS` certificates here do not even require Boolean axioms $X^2 - X = 0$ or $Y^2 - Y = 0$.

---

## 3. Theorem 1: Universal Constant-Degree Determinant-Free $\mathrm{ncIPS}_{\mathrm{LIN}}$ Refutation

**Theorem 1.** *For every $n \ge 1$ and every unital ring $R$ (commutative or noncommutative, of arbitrary characteristic), define the polynomial*
$$C_n(X, Y, Z, W) := \big(X(Y Z - W Y) - Z\big)_{1,1} = \sum_{k=1}^n \sum_{\ell=1}^n x_{1k} y_{k\ell} Z_{\ell 1} - \sum_{k=1}^n \sum_{\ell=1}^n x_{1k} W_{k\ell} y_{\ell 1} - Z_{11}.$$
*Then:*
1. *$C_n$ is a valid $\mathrm{ncIPS}_{\mathrm{LIN}}$ (and hence $\mathrm{IPS}_{\mathrm{LIN}}$ and $\mathrm{IPS}$) refutation of $\mathcal{F}_n = \{XY - I_n, YX - 2I_n\}$ over $R$.*
2. *$C_n$ is computed by a factored depth-$4$ ($\Sigma\Pi\Sigma\Pi$, product-depth $2$) algebraic formula of size $O(n^2)$ ($4n^2 + n$ binary arithmetic operations, $7n^2 + 3n + 3$ formula nodes), a depth-$2$ ($\Sigma\Pi$, hence $\subseteq \Sigma\Pi\Sigma$) sparse formula of $2n^2 + 1$ monomials, and a read-once oblivious ABP (`roABP`) of linear width $2n + 1 = O(n)$ ($O(n^3)$ vertices; $O(n^5)$ in FSTW `Def. \ref{def:roABP}` $N \cdot r \cdot d \cdot D$ size) in column-major $Y$ order $(X, W, Y_{\mathrm{col}}, Z)$ (whereas row-major $Y$ order $(X, W, Y_{\mathrm{row}}, Z)$ has width $3n - 1$ for $n \ge 3$ and block order $(X,Y) \mid (Z,W)$ has Hankel rank $n^2 + n = \Theta(n^2)$). Its total degree is $3$ in $(X, Y, Z, W)$, and its substituted Nullstellensatz degree (maximum degree of the uncancelled summands upon substituting $Z \leftarrow XY - I_n, W \leftarrow YX - 2I_n$) is $4$ in $(X, Y)$.*
3. *Computing $\det_n$ is NOT intrinsic to $C_n$: for all $n \ge 5$, both $\deg(C_n) = 3$ and the uncancelled substituted Nullstellensatz degree $4$ lie strictly below $\deg(\det_n) = n$; over fields of characteristic $0$, $\det_n$ requires superpolynomial size in constant-depth circuits (Limaye–Srinivasan–Tavenas 2022) and has $n!$ monomials, whereas $C_n$ lies in $O(n^2)$-size sparse-$\mathrm{IPS}_{\mathrm{LIN}}$ ($2n^2 + 1$ monomials, depth-$2$ $\Sigma\Pi$ and depth-$4$ $\Sigma\Pi\Sigma\Pi$) and $O(n)$-width $\mathrm{roABP\text{-}IPS}_{\mathrm{LIN}}$.*

**Proof.**
*Condition 1:* Every term in $C_n(X, Y, Z, W)$ has degree exactly $1$ in the $(Z, W)$ variables, so $C_n(X, Y, 0, 0) \equiv 0$ identically in $R\langle X, Y\rangle$.

*Condition 2:* Working in the noncommutative matrix ring $M_n(R\langle X, Y\rangle)$ (where associativity holds without commutativity of entries):
Substitute $Z \leftarrow XY - I_n$ and $W \leftarrow YX - 2I_n$. First compute the inner expression:
$$Y(XY - I_n) - (YX - 2I_n)Y = Y(XY) - Y - (YX)Y + 2Y = (YXY - YXY) + (2Y - Y) = Y.$$
Multiplying on the left by $X$ and subtracting $XY - I_n$ yields:
$$X\big(Y(XY - I_n) - (YX - 2I_n)Y\big) - (XY - I_n) = XY - (XY - I_n) = I_n.$$
Taking the $(1, 1)$ matrix entry gives:
$$C_n(X, Y, XY - I_n, YX - 2I_n) = (I_n)_{1,1} = 1$$
identically in $R\langle X, Y\rangle$, and hence also in the commutative polynomial ring $R[X, Y]$. (Indeed, any $(i,i)$ entry works identically, and any linear combination of diagonal entries with sum $1$ works as well.)

*Size, Depth, `roABP` Width, & Degree:* Writing $C_n$ in factored form,
$$C_n(X, Y, Z, W) = \sum_{k=1}^n x_{1k} \left( \sum_{\ell=1}^n y_{k\ell} Z_{\ell 1} - \sum_{\ell=1}^n W_{k\ell} y_{\ell 1} \right) - Z_{11},$$
gives a depth-$4$ ($\Sigma\Pi\Sigma\Pi$, product-depth $2$) noncommutative formula with $4n^2 + n$ binary arithmetic operations ($7n^2 + 3n + 3$ formula nodes). Expanded into monomials (`L33`), $C_n$ has $2n^2 + 1$ monomials of degree $\le 3$ (a depth-$2$ $\Sigma\Pi$ formula, hence sparse-$\mathrm{IPS}_{\mathrm{LIN}}$ and trivially inside $\Sigma\Pi\Sigma$ of size $O(n^2)$). Under substitution $Z \leftarrow XY - I_n$, $W \leftarrow YX - 2I_n$, every uncancelled summand in $x_{1k} y_{k\ell} Z_{\ell 1}$ and $x_{1k} W_{k\ell} y_{\ell 1}$ has degree at most $4$ in $(X, Y)$ (whereas $\deg(\det_n) = n$ and $\deg(\det_n(X)\det_n(Y)) = 2n$).

For the `roABP` width in column-major $Y$ order $(X, W, Y_{\mathrm{col}}, Z)$ (reading $y_{11},\dots,y_{n1}$ before columns $2,\dots,n$ of $Y$): by Nisan's characterization (`1606.05050` Lemma 3.6 / `res:roABP-width_eq_dim-coeffs`), the minimal `roABP` width at any prefix$\mid$suffix cut equals the dimension of the coefficient space across the cut:
- *Inside or right after $X$:* prefix polynomials lie in $\mathrm{span}\{1, x_{11}, \dots, x_{1n}\}$ ($\dim \le n + 1 \le 2n + 1$).
- *Inside $W$ (after reading $W_{\mathrm{pre}} \subseteq [n]^2$):* $C_n = -1 \cdot Z_{11} + \sum_{k=1}^n x_{1k}\big(\sum_\ell y_{k\ell} Z_{\ell 1} - \sum_{\ell:(k,\ell)\notin W_{\mathrm{pre}}} W_{k\ell} y_{\ell 1}\big) - \sum_{\ell=1}^n \big(\sum_{k:(k,\ell)\in W_{\mathrm{pre}}} x_{1k} W_{k\ell}\big) y_{\ell 1}$, giving rank $\le 1 + n + n = 2n + 1$.
- *Inside column $1$ of $Y$ (after reading $y_{11},\dots,y_{s1}$, $0 \le s \le n$):* the terms with $\ell=1$ and $k \le s$ combine with $-Z_{11}$ into $(\sum_{k=1}^s x_{1k} y_{k1} - 1) Z_{11}$, while completed $-x_{1k} W_{k\ell} y_{\ell 1}$ terms ($\ell \le s$) lie in $(\dots) \cdot 1$ (`0` such terms at $s=0$); the remaining terms are $\sum_{k=1}^n x_{1k} (\text{remaining } y_{k\ell} Z_{\ell 1})$ and $-\sum_{\ell=s+1}^n (\sum_{k=1}^n x_{1k} W_{k\ell}) y_{\ell 1}$, giving rank $\le \mathbf{1}[s\ge 1] + 1 + n + (n-s) \le 2n + 1$ (and equality $2n + 1$ at $s = 1$ for $n \ge 2$).
- *Inside columns $c \ge 2$ of $Y$ (after reading $y_{1c},\dots,y_{rc}$):* all $-x_{1k} W_{k\ell} y_{\ell 1}$ terms sit in $(\dots)\cdot 1$, finished/active $Z_{\ell 1}$ terms ($1 \le \ell \le c$) take $\le c$ slots, and remaining $x_{1k}(\dots)$ terms take $\le n$ slots, giving rank $\le 1 + c + n \le 2n + 1$.
- *Inside $Z$:* suffix lies in $\mathrm{span}\{1, Z_{11}, \dots, Z_{n1}\}$ ($\dim \le n + 1 \le 2n + 1$).
Hence the exact `roABP` width in $(X, W, Y_{\mathrm{col}}, Z)$ order is $2n + 1$ ($O(n^3)$ vertices on $N = 2n^2 + 2n$ active variables, and $O(n^5)$ under FSTW's `Def. \ref{def:roABP}` product measure $N \cdot r \cdot d \cdot D$). By contrast, across the block cut $(X, Y) \mid (Z, W)$, the $n^2 + n$ suffix coefficients of $Z_{\ell 1}$ ($\sum_k x_{1k} y_{k\ell} - \delta_{\ell 1}$) and $W_{k\ell}$ ($-x_{1k} y_{\ell 1}$) are linearly independent (uniquely supported on $y_{k\ell}$ for $\ell \ge 2$, unique monomials $x_{1k} y_{\ell 1}$ for $W_{k\ell}$, and unique constant term $-1$ in $Z_{11}$), giving exact Hankel rank $n^2 + n = \Theta(n^2)$ (and for row-major $Y$ order $(X, W, Y_{\mathrm{row}}, Z)$, reading row $1$ of $Y$ leaves $n$ $Z_{\ell 1}$ terms, $n-1$ $x_{1k}(\dots)$ terms for $k\ge 2$, $1$ constant term, and $n-1$ $y_{\ell 1}$ terms for $\ell\ge 2$, giving exact rank $3n - 1$ for $n \ge 3$).

*Non-determinant conclusion:* Since $\det_n$ is homogeneous of degree $n$ with $n!$ monomials while $C_n$ has total degree $3$, uncancelled substituted Nullstellensatz degree $4$, $2n^2 + 1$ sparse monomials, and constant-depth size $O(n^2)$, $C_n$ does not compute $\det_n$, nor can $\det_n$ reduce via constant-depth or low-degree oracle reductions to $C_n$ (and $C_n$ belongs to sparse-$\mathrm{IPS}_{\mathrm{LIN}}$, depth-$2$ $\Sigma\Pi$ / depth-$4$ $\Sigma\Pi\Sigma\Pi$ $\mathrm{IPS}_{\mathrm{LIN}}$, and linear-width $(2n+1)$ $\mathrm{roABP\text{-}IPS}_{\mathrm{LIN}}$). $\blacksquare$

---

## 4. Theorem 2: Even Simpler Trace Refutation when $\mathrm{char}(\mathbb{F}) \nmid n$

**Theorem 2.** *Over any commutative ring $R$ in which $n \cdot 1_R$ is a unit (in particular over any field $\mathbb{F}$ with $\mathrm{char}(\mathbb{F}) \nmid n$, such as $\mathbb{Q}, \mathbb{R}, \mathbb{C}$):*
$$C_{\mathrm{tr}}(Z, W) := \frac{1}{n} \left( \sum_{i=1}^n Z_{ii} - \sum_{i=1}^n W_{ii} \right)$$
*is a depth-$1$ ($\Sigma$, trivially $\subseteq \Sigma\Pi$), purely linear $\mathrm{IPS}_{\mathrm{LIN}}$ refutation of $\mathcal{F}_n$ of size $2n + 1$ ($2n$ additive terms and $1$ scaling by $1/n$), degree $1$ in $(Z,W)$, Nullstellensatz degree $2$ in $(X, Y)$, using zero occurrences of the $(X,Y)$ variables.*

**Proof.** Clearly $C_{\mathrm{tr}}(0,0) = 0$. Since $\mathrm{Tr}(XY) = \sum_{i=1}^n \sum_{k=1}^n x_{ik} y_{ki} = \sum_{k=1}^n \sum_{i=1}^n y_{ki} x_{ik} = \mathrm{Tr}(YX)$ in $R[X,Y]$, substituting $Z = XY - I_n$ and $W = YX - 2I_n$ yields
$$C_{\mathrm{tr}}(XY - I_n, YX - 2I_n) = \frac{1}{n}\big((\mathrm{Tr}(XY) - n) - (\mathrm{Tr}(YX) - 2n)\big) = \frac{n}{n} = 1.$$
Note that $C_{\mathrm{tr}}$ fails when $\mathrm{char}(\mathbb{F}) \mid n$ (e.g. $\mathbb{F}_2$ for even $n$), whereas Theorem 1's $C_n$ holds unconditionally for all $n$ and all characteristics. $\blacksquare$

---

## 5. Theorem 3: Exact Diagnosis vs. the Soltys–Cook Inversion Principle

Why did FSTW (`1606.05050` §7 Item 4 / *ToC 2021* §8 Item 4) expect $\{XY - I_n, YX - 2I_n\}$ to require the determinant?

The classical "Hard Matrix Identities" of Cook–Rackoff and Soltys–Cook (2004) are variants of the **Inversion Principle**:
$$XY = I_n \implies YX = I_n.$$
1. **Noncommutative obstruction for $n \ge 2$:** Replacing $2I_n$ by $I_n - E_{11}$ (where $E_{11}$ has $1$ at $(1,1)$ and $0$ elsewhere) yields $\mathcal{G}_n = \{XY - I_n = 0,\ YX - (I_n - E_{11}) = 0\}$, asserting $XY = I_n \land (YX)_{11} = 0 \land (YX)_{ij} = \delta_{ij}$ otherwise. For every **$n \ge 2$**, $\mathcal{G}_n$ **cannot** be refuted in $\mathrm{ncIPS}$ (or noncommutative Nullstellensatz) over any field $\mathbb{F}$: let $V = \mathbb{F}[t]$ and split $V \cong V \oplus V$ into even and odd coefficients via
   $$P_{\mathrm{even}}\!\left(\sum_{m\ge 0} a_m t^m\right) = \sum_{m\ge 0} a_{2m} t^m, \qquad P_{\mathrm{odd}}\!\left(\sum_{m\ge 0} a_m t^m\right) = \sum_{m\ge 0} a_{2m+1} t^m,$$
   $$E_{\mathrm{even}}(g)(t) = g(t^2), \qquad E_{\mathrm{odd}}(g)(t) = t\,g(t^2),$$
   which satisfy $P_{\mathrm{even}} E_{\mathrm{even}} = P_{\mathrm{odd}} E_{\mathrm{odd}} = \mathrm{id}_V$, $P_{\mathrm{even}} E_{\mathrm{odd}} = P_{\mathrm{odd}} E_{\mathrm{even}} = 0$, and $E_{\mathrm{even}} P_{\mathrm{even}} + E_{\mathrm{odd}} P_{\mathrm{odd}} = \mathrm{id}_V$. Setting the top-left $2 \times 2$ blocks of $X, Y \in M_n(\mathrm{End}_\mathbb{F}(V))$ to
   $$X_{[1..2],[1..2]} = \begin{pmatrix} 0 & P_{\mathrm{even}} \\ 0 & P_{\mathrm{odd}} \end{pmatrix}, \qquad Y_{[1..2],[1..2]} = \begin{pmatrix} 0 & 0 \\ E_{\mathrm{even}} & E_{\mathrm{odd}} \end{pmatrix}$$
   and $\mathrm{id}_V$ on diagonal entries $(3,3), \dots, (n,n)$ ($0$ elsewhere) yields
   $$(XY)_{[1..2],[1..2]} = \begin{pmatrix} \mathrm{id}_V & 0 \\ 0 & \mathrm{id}_V \end{pmatrix}, \qquad (YX)_{[1..2],[1..2]} = \begin{pmatrix} 0 & 0 \\ 0 & E_{\mathrm{even}} P_{\mathrm{even}} + E_{\mathrm{odd}} P_{\mathrm{odd}} \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & \mathrm{id}_V \end{pmatrix},$$
   so $XY = I_n$ and $YX = I_n - E_{11}$ identically in $M_n(\mathrm{End}_\mathbb{F}(V))$. Since $\mathbb{F}\langle X, Y\rangle$ evaluates homomorphically into $\mathrm{End}_\mathbb{F}(V)$ with $1 \ne 0$, $1 \notin \langle XY - I_n, YX - (I_n - E_{11})\rangle_{\mathbb{F}\langle X,Y\rangle}$ (and hence likewise over $R\langle X,Y\rangle$ whenever $R$ maps homomorphically to a field $\mathbb{F}$, in particular $R = \mathbb{Z}$). (By contrast, at **$n = 1$**, $\mathcal{G}_1 = \{xy - 1, yx\}$ *is* refutable in degree-$3$ $\mathrm{ncIPS}_{\mathrm{LIN}}$ over $\mathbb{Z}\langle x,y\rangle$ via $x w y - (1 + xy) z \equiv x(yx)y - (1+xy)(xy-1) = 1$, where $z = xy - 1$ and $w = yx$.)
2. **Trace and idempotence separation:** While $\mathcal{G}_n$ still collapses to the trace refutation $\mathrm{Tr}(Z) - \mathrm{Tr}(W) = -1$ because all diagonal entries of $YX$ are pinned, the partial Inversion Principle system $\mathcal{I}_n = \{XY - I_n = 0,\ (YX)_{11} = 0\}$ ($n \ge 2$, leaving $(YX)_{ij}$ for $(i,j) \ne (1,1)$ unconstrained) is satisfied by the same split-shift $(X,Y)$ (blocking $\mathrm{ncIPS}$) and leaves $\mathrm{Tr}(YX)$ unconstrained (blocking the $\mathcal{G}_n$-trace shortcut). Conversely, for **any** constant matrix $M \in M_n(R)$, $XY = I_n$ implies $(YX)^2 = Y(XY)X = YX$ in $M_n(R\langle X,Y\rangle)$, yielding the universal identity
   $$Y Z X - Y X W - W(M - I_n) \equiv M^2 - M \qquad (Z = XY - I_n,\ W = YX - M).$$
   Thus over any **field $\mathbb{F}$**, every non-idempotent $M \in M_n(\mathbb{F})$ ($M^2 \ne M$) has a nonzero (hence invertible) entry $c = (M^2 - M)_{ij} \in \mathbb{F}^\times$, yielding the degree-$4$, $O(n^2)$-size $\mathrm{ncIPS}_{\mathrm{LIN}}$ refutation $c^{-1}(YZX - YXW - W(M - I_n))_{ij} \equiv 1$. Over a general unital ring $R$, the same identity yields a degree-$4$ $\mathrm{ncIPS}_{\mathrm{LIN}}$ refutation whenever some entry of $M^2 - M$ lies in $R^\times$ (or its entries generate the unit ideal $R$: e.g., $M = I_n + E_{12}$ has $(M^2 - M)_{12} = 1_R$ over every unital ring $R$, giving $(YZX - YXW - W E_{12})_{1,2} \equiv 1$ in $\mathbb{Z}\langle X,Y\rangle$ despite $\mathrm{Tr}(M)=n$ and $\det_n(M)=1$). By contrast, for $M = 2I_n$, $M^2 - M = 2I_n$ requires $2 \in R^\times$ (failing over $R = \mathbb{Z}$ and $\mathbb{F}_2$), and for $M = 3I_n$ over $R = \mathbb{Z}$, $M^2 - M = 6I_n \ne 0$ yet $\{XY - I_n, YX - 3I_n\}$ is satisfiable modulo $2$ ($X = Y = I_n \pmod 2$), proving that non-idempotence alone suffices over fields rather than arbitrary rings — whereas Theorem 1's $C_n$ handles $M = 2I_n$ over every unital ring $R$.

Thus, the literal system $\{XY - I_n, YX - 2I_n\}$ posed in FSTW (`1606.05050` §7 Item 4 / *ToC 2021* §8 Item 4, pp. 69–70) is solved in constant degree ($\le 4$) and $O(n^2)$ size without determinants, leaving open the analogous question for the commutative-only Inversion Principle $\mathcal{I}_n$ / $(XY = I_n \implies YX = I_n)$.
