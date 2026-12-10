# Tight Bottom Fan-in Hierarchy Theorems for Depth-4 Arithmetic Formulas ($\Sigma\Pi\Sigma\Pi^{[t]}$ vs $\Sigma\Pi\Sigma\Pi^{[t-1]}$ and $\Sigma\Pi\Sigma\Pi^{[2]}$ vs Depth-3)

**Target:** `targets/kumar-saraf-1311.6716-spsp2-vs-depth3`
**Source:** Mrinal Kumar and Shubhangi Saraf, *"The Limits of Depth Reduction for Arithmetic Formulas: It's all about the top fan-in"*, *Proc. STOC 2014*, pp. 136–145 (`DOI:10.1145/2591796.2591827`) / *SIAM J. Comput.* 44(6):1601–1625 (2015), `DOI:10.1137/140999220` (`arXiv:1311.6716v1`, `ECCC:TR13-153`, `formula-stoc.tex` §3 L426–442 & §6 *Discussion and future directions* L1048).

---

## 1. Exact Problem Statement and Scope

In §6 (*Discussion and future directions*, `formula-stoc.tex` L1048), Kumar and Saraf pose the following open problem:

> "One corollary of our results is a hierarchy theorem for $\Sigma\Pi\Sigma\Pi^{[t]}$ formulas. A very interesting question that we don't know how to answer is if there is a tighter hierarchy theorem. We believe that for every $t$, polynomial sized $\Sigma\Pi\Sigma\Pi^{[t]}$ formulas should be able to compute a much richer class of polynomials than polynomial sized $\Sigma\Pi\Sigma\Pi^{[t-1]}$ formulas. A special case that we do not know how to answer is the relative complexity of $\Sigma\Pi\Sigma\Pi^{[2]}$ formulas versus $\Sigma\Pi\Sigma\Pi^{[1]}$ formulas (which are basically depth 3 formulas)."

Following §3 (*Preliminaries*, `formula-stoc.tex` L426–442):
- A **(general / non-homogeneous) depth-4 circuit of bottom fan-in at most $a$**, denoted $\Sigma\Pi\Sigma\Pi^{[a]}$, computes a polynomial of the form
  $$C(\mathbf{x}) = \sum_{i=1}^{S_{\mathrm{top}}} \prod_{j=1}^{M_i} G_{i,j}(\mathbf{x}),$$
  where each $G_{i,j}(\mathbf{x}) \in \mathbb{F}[\mathbf{x}]$ is computed by a depth-2 $\Sigma\Pi^{[a]}$ subcircuit (a linear combination of monomials of degree at most $a$; hence $\deg(G_{i,j}) \le a$). For $a = 1$, $\Sigma\Pi\Sigma\Pi^{[1]}$ is precisely the class of general (non-homogeneous) depth-3 ($\Sigma\Pi\Sigma$) circuits/formulas.
- A **homogeneous $\Sigma\Pi\Sigma\Pi^{[a]}$ circuit** additionally requires every gate to compute a homogeneous polynomial, so each $G_{i,j}$ is homogeneous of degree $d_{i,j} \le a$ and $\sum_{j=1}^{M_i} d_{i,j} = \deg(C)$ for every $i$ (for nonzero summands).
- The **size** of a formula (respectively, circuit) is the total number of gates and wires in its underlying tree (respectively, directed acyclic graph). In particular, for any circuit of size $S$, both the top fan-in $S_{\mathrm{top}}$ and the maximum layer-2 product fan-in $M_{\max} := \max_i M_i$ satisfy $S_{\mathrm{top}} \le S$ and $M_{\max} \le S$.

### Explicit Scope Disclosure
1. In Kumar–Saraf (`Theorem 2.4`, `\label{thm:hierarchy}`), the hierarchy separates *homogeneous* $\Sigma\Pi\Sigma\Pi^{[t]}$ from *homogeneous* $\Sigma\Pi\Sigma\Pi^{[t']}$ only when $\omega(\log n) \le t \le \epsilon n$ and $t' < t/20$.
2. For *homogeneous* $\Sigma\Pi\Sigma\Pi^{[2]}$ versus *homogeneous* $\Sigma\Pi\Sigma\Pi^{[1]}$ (= homogeneous $\Sigma\Pi\Sigma$), Nisan and Wigderson (*FOCS 1995* / *CC 1997*) already yield an exponential separation via partial derivatives.
3. The separate sentence at the end of L1048 regarding general constant depth $d$ vs $d+1$ was later settled in characteristic $0$ by Limaye, Srinivasan, and Tavenas (*FOCS 2021* / *JACM 2025*, Theorem 5) and is not claimed here.
4. **What we prove:** We resolve **both** the genuinely open **non-homogeneous** tight bottom-fan-in hierarchy (for every $t \ge 2$, including the highlighted special case **non-homogeneous $\Sigma\Pi\Sigma\Pi^{[2]}$ formulas vs general non-homogeneous depth-3 $\Sigma\Pi\Sigma$ circuits** over $\mathbb{C}$ and large characteristic) AND the genuinely open **homogeneous** tight bottom-fan-in hierarchy (for every constant $t \ge 2$, and in particular every $t \ge 3$, exponentially over **every** field $\mathbb{F}$ of arbitrary characteristic).

---

## 2. Main Theorems

### Theorem 1 (Tight Non-Homogeneous Bottom Fan-in Hierarchy: $\Sigma\Pi\Sigma\Pi^{[t]}$ vs $\Sigma\Pi\Sigma\Pi^{[t-1]}$)
Let $t \ge 2$ be an integer, let $c \ge 1$ be any real constant (e.g. $c = 1$), and let $N$ be a sufficiently large integer satisfying
$$t \le \frac{(\log_2 N)^{1/3}}{C_0 (\log_2 \log_2 N)^{2/3}}$$
for a sufficiently large constant $C_0 = C_0(c)$ (in particular, this holds for every fixed $t \ge 2$ and all sufficiently large $N$). Set
$$\tau := \left\lfloor \sqrt{\frac{\log_2 N}{c(t-1)}} \right\rfloor, \qquad K := \left\lceil \frac{\tau}{2} \right\rceil, \qquad m := \left\lfloor \left(\frac{N}{2 K \tau}\right)^{\frac{1}{(t-1)\tau + 1}} \right\rfloor, \qquad d := K(t\tau + 1).$$
There exists an explicit set-multilinear $\{0,1\}$-coefficient polynomial $P_{N,t} \in \mathbb{Z}[\mathbf{x}, \mathbf{y}]$ of degree $d$ in $N_{\mathrm{used}} \le N$ variables such that:
1. **(Polynomial-size non-homogeneous $\Sigma\Pi\Sigma\Pi^{[t]}$ upper bound):** Over any field $\mathbb{F}$ such that $\mathrm{char}(\mathbb{F}) = 0$ or $\mathrm{char}(\mathbb{F}) > \tau + 1$, $\mathbb{F}$ contains a primitive $(\tau+1)$-th root of unity $\zeta$, and $|\mathbb{F}| > t K (\tau+1) m^\tau$ (in particular, over $\mathbb{F} = \mathbb{C}$, over any algebraically closed field of characteristic $0$ or $> d$, and over infinitely many finite fields $\mathbb{F}_p$), $P_{N,t}$ is computed by a **non-homogeneous $\Sigma\Pi\Sigma\Pi^{[t]}$ formula** of size (total gates, leaves, and wires) at most
   $$30 \cdot 2^d \cdot K^2 t^2 \tau^3 m^{(t+1)\tau} \;=\; O\!\left(N^{\frac{t+1}{t-1} + \frac{t}{2c(t-1)} + o(1)}\right).$$
   In particular, for $c = 1$ the formula size is $O\!\left(N^{\frac{3t+2}{2(t-1)} + o(1)}\right) \le O(N^{4 + o(1)})$ for all $t \ge 2$; for any fixed $\epsilon > 0$, choosing $c = \lceil \frac{t}{(t-1)\epsilon} \rceil$ gives formula size $O\!\left(N^{\frac{t+1}{t-1} + \epsilon}\right)$ (so $O(N^{3+\epsilon})$ for $t = 2$).
2. **(Superpolynomial lower bound against non-homogeneous $\Sigma\Pi\Sigma\Pi^{[t-1]}$ circuits):** Over **any** field $\mathbb{K}$ of characteristic $0$ or $> d$, every representation
   $$P_{N,t} = \sum_{i=1}^{S_{\mathrm{top}}} \prod_{j=1}^{M_i} G_{i,j}$$
   with $G_{i,j} \in \mathbb{K}[\mathbf{x},\mathbf{y}]$ of degree $\deg(G_{i,j}) \le t - 1$ and $M_i \le M_{\max}$ (in particular, every non-homogeneous $\Sigma\Pi\Sigma\Pi^{[t-1]}$ circuit, and even every non-homogeneous depth-5 $\Sigma\Pi\Sigma\Pi^{[t-1]}\Sigma$ circuit, of size $S$) satisfies
   $$S_{\mathrm{top}} \cdot M_{\max} \;\ge\; \frac{m^{\tau^2 / 4}}{(d+1) \cdot 2^{2d - 1} \cdot d!},$$
   and hence
   $$S \;\ge\; \sqrt{S_{\mathrm{top}} \cdot M_{\max}} \;\ge\; 2^{\frac{c}{16}\tau^3} \;=\; N^{\Omega\!\left(\frac{\sqrt{\log_2 N}}{\sqrt{c}\,(t-1)^{3/2}}\right)}.$$

**Corollary 1 (Non-Homogeneous $\Sigma\Pi\Sigma\Pi^{[2]}$ Formulas vs General Depth-3 $\Sigma\Pi\Sigma$ Circuits).**
Setting $t = 2$ in Theorem 1: over $\mathbb{C}$ (and any algebraically closed field of characteristic $0$), for every $\epsilon > 0$ there is an explicit family $\{P_{N,2}\}$ of set-multilinear $\{0,1\}$-polynomials in at most $N$ variables of degree $d = O(\log N)$ that is computed by $O(N^{3+\epsilon})$-size **non-homogeneous $\Sigma\Pi\Sigma\Pi^{[2]}$ formulas**, yet every **non-homogeneous depth-3 ($\Sigma\Pi\Sigma$) circuit** computing $P_{N,2}$ has size at least $N^{\Omega_\epsilon(\sqrt{\log N})}$.

### Proposition 1 (Necessity of Non-Homogeneity in the Low-Degree Regime)
Over $\mathbb{C}$ (or any algebraically closed field of characteristic $0$), every *homogeneous* $\Sigma\Pi\Sigma\Pi$ circuit (with unrestricted bottom fan-in) of size $s$ computing a degree-$d$ ($d \ge 1$) polynomial $f$ can be simulated by a *non-homogeneous* $\Sigma\Pi\Sigma$ circuit of size $2^{O(d)} \cdot \mathrm{poly}(s)$. Consequently, for $d = O(\log N)$, every polynomial computed by polynomial-size homogeneous $\Sigma\Pi\Sigma\Pi$ circuits already admits polynomial-size non-homogeneous $\Sigma\Pi\Sigma$ circuits; the non-homogeneous cancellation used in the upper bound of Theorem 1 is structurally essential at degree $O(\log N)$.

### Theorem 2 (Exponential Tight Homogeneous Bottom Fan-in Hierarchy over Every Field)
Let $\mathbb{F}$ be **any field** (arbitrary characteristic, including $\mathbb{F}_2$). For integers $t \ge 2$, $k \ge 1$, and $m \ge 2$, define the explicit set-multilinear $\{0,1\}$-coefficient polynomial
$$P^{\mathrm{hom}}_{k,m,t} \;:=\; \prod_{j=1}^{k} \left( \sum_{\mathbf{a}=(a_2,\dots,a_t) \in [m]^{t-1}} x_{j,1,\mathbf{a}} \cdot \prod_{r=2}^{t} x_{j,r,a_r} \right)$$
of degree $d = kt$ in $N_{\mathrm{used}} = k\big(m^{t-1} + (t-1)m\big)$ pairwise distinct variables. Then:
1. **(Linear-size homogeneous $\Pi\Sigma\Pi^{[t]}$ upper bound):** $P^{\mathrm{hom}}_{k,m,t}$ is computed by a homogeneous (in fact set-multilinear, regular, top fan-in $1$) $\Pi\Sigma\Pi^{[t]}$ formula of size $O(t N_{\mathrm{used}})$.
2. **(Exponential lower bound against homogeneous $\Sigma\Pi\Sigma\Pi^{[t-1]}$ circuits):** Every homogeneous $\Sigma\Pi\Sigma\Pi^{[t-1]}$ circuit computing $P^{\mathrm{hom}}_{k,m,t}$ over $\mathbb{F}$ has top fan-in (and hence size) at least
   $$S_{\mathrm{top}} \;\ge\; \frac{m^k}{\binom{(t+1)k}{k} \cdot (k(t-1))^{(t-2)k}} \;\ge\; \left(\frac{m}{e(t+1)\,(k(t-1))^{t-2}}\right)^k.$$
   In particular, for every sufficiently large $N$:
   - For $t = 2$ (taking $k = m = \lfloor \sqrt{N/2} \rfloor$): $N_{\mathrm{used}} \le N$ and $S_{\mathrm{top}} \ge 2^{\Omega(\sqrt{N}\log N)}$ (recovering Nisan–Wigderson 1995/1997).
   - For every fixed $t \ge 3$ (taking $m = \lfloor N^{\frac{t-2}{(t-1)(t-2)+1}} \rfloor$ and $k = \lfloor \frac{m^{1/(t-2)}}{24t} \rfloor$): $N_{\mathrm{used}} \le N$ and $S_{\mathrm{top}} \ge 2^k = \exp\!\left(\Omega_t\!\left(N^{\frac{1}{(t-1)(t-2)+1}}\right)\right)$.

---

## 3. Proof of Theorem 1

### 3.1. Construction of $P_{N,t}$ and Parameter Feasibility

Fix $t \ge 2$, $c \ge 1$, and $N$ large enough that $\tau = \lfloor \sqrt{\frac{\log_2 N}{c(t-1)}} \rfloor \ge 5$ (and $t \le \frac{(\log_2 N)^{1/3}}{C_0(\log_2\log_2 N)^{2/3}}$ for the asymptotic conclusion). Recall $K = \lceil \tau / 2 \rceil$ and $m = \lfloor A \rfloor$, where
$$A := \left(\frac{N}{2 K \tau}\right)^{\frac{1}{(t-1)\tau + 1}}.$$
Set the unbalanced weight parameters
$$\alpha := (t - 1)\tau + 1, \qquad \beta := \tau.$$
Note that $\gcd(\alpha, \beta) = \gcd((t-1)\tau + 1, \tau) = 1$.

**Claim 3.1 (Exact Parameter Bounds).** For all $t \ge 2$, $c \ge 1$, and $\tau \ge 5$:
1. $\log_2 m > c\tau - c - 3 \ge 1$, so $m \ge 2$;
2. $N_{\mathrm{used}} := K\big(\tau m^\alpha + \alpha m^\beta\big) \le 2 K \tau m^\alpha \le N$;
3. $d := K(t\tau + 1) \le t \tau^2$.

*Proof.*
1. Let $R := \sqrt{\frac{\log_2 N}{c(t-1)}} \ge \tau \ge 5$, so $\log_2 N = c(t-1)R^2$. Since $\tau \ge 5$, $K = \lceil \tau/2 \rceil \le \tau$, so $2 K \tau \le 2\tau^2 \le 2^{2\tau}$ (as $2\tau^2 \le 4^\tau$ for all $\tau \ge 2$). Hence
   $$\frac{\log_2(2K\tau)}{(t-1)\tau + 1} \le \frac{2\tau}{\tau} = 2.$$
   Moreover, since $\tau \le R$,
   $$\frac{\log_2 N}{(t-1)\tau + 1} \ge \frac{c(t-1)R^2}{(t-1)R + 1} = cR - \frac{cR}{(t-1)R + 1} > cR - \frac{c}{t-1} \ge c\tau - c.$$
   Therefore $\log_2 A = \frac{\log_2 N - \log_2(2K\tau)}{(t-1)\tau + 1} > c\tau - c - 2 = c(\tau - 1) - 2 \ge 2$ (as $c \ge 1$ and $\tau \ge 5$). Thus $A > 4$, so $m = \lfloor A \rfloor > A/2$, giving $\log_2 m > \log_2 A - 1 > c\tau - c - 3 \ge 1$, and hence $m \ge 2$.
2. We verify $\alpha m^\beta \le \tau m^\alpha$, i.e., $(t-1)\tau + 1 \le \tau m^{(t-2)\tau + 1}$:
   - If $t = 2$: $\tau + 1 \le 2\tau \le m \tau$ (since $\tau \ge 1$ and $m \ge 2$).
   - If $t \ge 3$: $(t-1)\tau + 1 \le t\tau$, while $m^{(t-2)\tau + 1} \ge 2^{5(t-2) + 1} = 2^{5t - 9} \ge t$ (since $2^{5t-9} \ge 64 > 3$ at $t=3$ and grows by a factor of $32$ per unit step in $t$).
   Hence $N_{\mathrm{used}} = K(\tau m^\alpha + \alpha m^\beta) \le 2 K \tau m^\alpha \le 2 K \tau \cdot A^\alpha = N$.
3. Since $\tau \ge 5$ and $t \ge 2$:
   $$d = \left\lceil \frac{\tau}{2} \right\rceil (t\tau + 1) \le \frac{\tau + 1}{2}(t\tau + 1) \le \frac{6\tau}{10} \cdot \frac{11 t\tau}{10} = \frac{66}{100} t\tau^2 < t\tau^2. \qquad \square$$

Now define the variable partition $\mathcal{C} = \bigsqcup_{u=1}^{K} \mathcal{C}_u$ of total size $|\mathcal{C}| = K(t\tau + 1) = d$. For each block $u \in [K]$, introduce $t\tau + 1$ pairwise disjoint variable sets:
- $\tau$ **positive** variable sets $X^{(u)}_1, \dots, X^{(u)}_\tau$, each of cardinality $m^\alpha = m^{(t-1)\tau + 1}$, indexed by pairs $(\mathbf{a}_e, b_e) \in ([m]^\tau)^{t-1} \times [m]$:
  $$X^{(u)}_e := \left\{ x^{(u)}_{e, (\mathbf{a}_e, b_e)} : \mathbf{a}_e = (a_{e,2}, \dots, a_{e,t}) \in ([m]^\tau)^{t-1},\; b_e \in [m] \right\} \qquad (e \in [\tau]);$$
- $\tau(t-1)$ **negative** variable sets $Y^{(u)}_{e,r}$ ($e \in [\tau]$, $r \in \{2, \dots, t\}$), each of cardinality $m^\beta = m^\tau$:
  $$Y^{(u)}_{e,r} := \left\{ y^{(u)}_{e, r, a} : a \in [m]^\tau \right\};$$
- one additional **negative** variable set $Y^{(u)}_0$ of cardinality $m^\beta = m^\tau$, indexed by $\tau$-tuples $\mathbf{b} = (b_1, \dots, b_\tau) \in [m]^\tau$:
  $$Y^{(u)}_0 := \left\{ y^{(u)}_{0, \mathbf{b}} : \mathbf{b} = (b_1, \dots, b_\tau) \in [m]^\tau \right\}.$$
The total number of variables is $K(\tau m^\alpha + (\tau(t-1) + 1) m^\beta) = K(\tau m^\alpha + \alpha m^\beta) = N_{\mathrm{used}} \le N$.

For each $u \in [K]$, $e \in [\tau]$, and $b_e \in [m]$, define the homogeneous degree-$t$ polynomial
$$q^{(u)}_{e, b_e} \;:=\; \sum_{\mathbf{a}_e = (a_{e,2}, \dots, a_{e,t}) \in ([m]^\tau)^{t-1}} x^{(u)}_{e, (\mathbf{a}_e, b_e)} \cdot \prod_{r=2}^{t} y^{(u)}_{e, r, a_{e,r}}.$$
Notice that $q^{(u)}_{e, b_e}$ is set-multilinear over the $t$ variable sets $\{X^{(u)}_e, Y^{(u)}_{e,2}, \dots, Y^{(u)}_{e,t}\}$ and contains $m^{(t-1)\tau}$ monomials. For each $u \in [K]$, define the block polynomial
$$H^{(u)} \;:=\; \sum_{\mathbf{b} = (b_1, \dots, b_\tau) \in [m]^\tau} y^{(u)}_{0, \mathbf{b}} \cdot \prod_{e=1}^{\tau} q^{(u)}_{e, b_e},$$
and define the target polynomial
$$P_{N,t} \;:=\; \prod_{u=1}^{K} H^{(u)}.$$
Clearly $P_{N,t} \in \mathbb{Z}[\mathbf{x}, \mathbf{y}]$ is an explicit set-multilinear polynomial of degree $d = K(t\tau + 1)$ over $\mathcal{C}$ with $\{0,1\}$ coefficients.

---

### 3.2. Polynomial-Size Non-Homogeneous $\Sigma\Pi\Sigma\Pi^{[t]}$ Upper Bound

Let $\mathbb{F}$ be a field such that $\mathrm{char}(\mathbb{F}) = 0$ or $\mathrm{char}(\mathbb{F}) > \tau + 1$, $\mathbb{F}$ contains a primitive $(\tau+1)$-th root of unity $\zeta$, and $|\mathbb{F}| > t D$ where $D := K(\tau+1) m^\tau$.

For each $u \in [K]$ and $\mathbf{b} = (b_1, \dots, b_\tau) \in [m]^\tau$, define the degree-$t$ polynomial
$$Q_{u, \mathbf{b}} \;:=\; \sum_{e=1}^{\tau} q^{(u)}_{e, b_e}.$$
Notice $Q_{u, \mathbf{b}}$ is a sum of $\tau m^{(t-1)\tau}$ monomials of degree $t$. Define the single product polynomial
$$F(\mathbf{x}, \mathbf{y}) \;:=\; \prod_{u=1}^{K} \prod_{\mathbf{b} \in [m]^\tau} \prod_{r=0}^{\tau} \Big( 1 - \zeta^r \big( y^{(u)}_{0, \mathbf{b}} + Q_{u, \mathbf{b}} \big) \Big).$$
Let $\mathrm{SM} : \mathbb{F}[\mathbf{x}, \mathbf{y}] \to \mathbb{F}[\mathbf{x}, \mathbf{y}]$ denote the $\mathbb{F}$-linear projection onto the subspace spanned by set-multilinear monomials with respect to $\mathcal{C}$ (monomials containing exactly one variable from each $V_c$, $c \in \mathcal{C}$), and similarly let $\mathrm{SM}_u$ denote the set-multilinear projection for block $\mathcal{C}_u$.

**Lemma 3.2 (Roots-of-Unity Set-Multilinear Extraction Identity).**
$$\mathrm{SM}(F) \;=\; \big(-(\tau + 1)!\big)^K \cdot P_{N,t}.$$

*Proof.* Since $\zeta$ is a primitive $(\tau+1)$-th root of unity, $\prod_{r=0}^{\tau} (1 - \zeta^r Z) = 1 - Z^{\tau+1}$ in $\mathbb{F}[Z]$. Applying this to $Z = y^{(u)}_{0, \mathbf{b}} + Q_{u, \mathbf{b}}$ gives $F = \prod_{u=1}^K R_u$, where
$$R_u \;:=\; \prod_{\mathbf{b} \in [m]^\tau} \Big( 1 - \big(y^{(u)}_{0, \mathbf{b}} + Q_{u, \mathbf{b}}\big)^{\tau+1} \Big).$$
Because the blocks $\mathcal{C}_1, \dots, \mathcal{C}_K$ are pairwise disjoint and $R_u$ depends only on variables in $\mathcal{C}_u$, we have $\mathrm{SM}(F) = \prod_{u=1}^K \mathrm{SM}_u(R_u)$. Fix $u \in [K]$ and expand $R_u$ over subsets $T \subseteq [m]^\tau$:
$$R_u = \sum_{T \subseteq [m]^\tau} (-1)^{|T|} \prod_{\mathbf{b} \in T} \big(y^{(u)}_{0, \mathbf{b}} + Q_{u, \mathbf{b}}\big)^{\tau + 1}.$$
A set-multilinear monomial on $\mathcal{C}_u$ has degree $1$ in $Y^{(u)}_0$ and total degree $t\tau$ in $\mathcal{C}_u \setminus \{Y^{(u)}_0\}$. Consider a subset $T \subseteq [m]^\tau$:
- If $|T| = 0$: the term is $1$, which has degree $0$ in $Y^{(u)}_0$, so its $\mathrm{SM}_u$-projection is $0$.
- If $|T| \ge 2$: expand $\prod_{\mathbf{b} \in T} \sum_{j_{\mathbf{b}} = 0}^{\tau + 1} \binom{\tau+1}{j_{\mathbf{b}}} (y^{(u)}_{0,\mathbf{b}})^{j_{\mathbf{b}}} Q_{u,\mathbf{b}}^{\tau + 1 - j_{\mathbf{b}}}$. Any summand having degree $1$ in $Y^{(u)}_0$ must satisfy $\sum_{\mathbf{b} \in T} j_{\mathbf{b}} = 1$. Since every monomial of $Q_{u,\mathbf{b}}$ has degree $t$ in $\mathcal{C}_u \setminus \{Y^{(u)}_0\}$, its total degree in $\mathcal{C}_u \setminus \{Y^{(u)}_0\}$ is
  $$t \sum_{\mathbf{b} \in T} (\tau + 1 - j_{\mathbf{b}}) = t\big(|T|(\tau + 1) - 1\big) \ge t(2\tau + 1) > t\tau.$$
  Hence no term with $|T| \ge 2$ contributes to $\mathrm{SM}_u(R_u)$.
- If $|T| = 1$, say $T = \{\mathbf{b}\}$: in $-\big(y^{(u)}_{0,\mathbf{b}} + Q_{u,\mathbf{b}}\big)^{\tau+1}$, the unique term of degree $1$ in $Y^{(u)}_0$ is $-(\tau+1)\, y^{(u)}_{0,\mathbf{b}}\, Q_{u,\mathbf{b}}^{\tau}$. Expanding $Q_{u,\mathbf{b}}^{\tau} = \left(\sum_{e=1}^{\tau} q^{(u)}_{e, b_e}\right)^{\tau}$, recall that the $q^{(u)}_{e, b_e}$ ($e = 1, \dots, \tau$) are set-multilinear on pairwise disjoint $t$-tuples of color sets partitioning $\mathcal{C}_u \setminus \{Y^{(u)}_0\}$. Therefore a product $q^{(u)}_{e_1, b_{e_1}} \cdots q^{(u)}_{e_\tau, b_{e_\tau}}$ is set-multilinear on $\mathcal{C}_u \setminus \{Y^{(u)}_0\}$ if and only if $(e_1, \dots, e_\tau)$ is a permutation of $[\tau]$. All $\tau!$ permutations yield $\prod_{e=1}^{\tau} q^{(u)}_{e, b_e}$, so
  $$\mathrm{SM}_u\!\Big(-(\tau+1)\, y^{(u)}_{0,\mathbf{b}}\, Q_{u,\mathbf{b}}^{\tau}\Big) = -(\tau+1)\cdot \tau! \cdot y^{(u)}_{0,\mathbf{b}} \prod_{e=1}^{\tau} q^{(u)}_{e, b_e} = -(\tau+1)! \cdot y^{(u)}_{0,\mathbf{b}} \prod_{e=1}^{\tau} q^{(u)}_{e, b_e}.$$
Summing over $\mathbf{b} \in [m]^\tau$ gives $\mathrm{SM}_u(R_u) = -(\tau+1)!\, H^{(u)}$, and taking the product over $u \in [K]$ yields $\mathrm{SM}(F) = (-(\tau+1)!)^K P_{N,t}$. $\square$

**Explicit Non-Homogeneous $\Sigma\Pi\Sigma\Pi^{[t]}$ Formula for $P_{N,t}$.**
Introduce a scalar parameter $\lambda$. In $F(\lambda\mathbf{x}, \lambda\mathbf{y})$, each of the $D = K(\tau+1)m^\tau$ factors is
$$1 - \zeta^r \lambda y^{(u)}_{0,\mathbf{b}} - \zeta^r \lambda^t Q_{u,\mathbf{b}},$$
which has degree $t$ in $\lambda$. Hence $F(\lambda\mathbf{x}, \lambda\mathbf{y})$ has degree at most $tD$ in $\lambda$. Choosing $tD + 1$ distinct field elements $\lambda_0, \dots, \lambda_{tD} \in \mathbb{F}$ (possible since $|\mathbb{F}| > tD$), Lagrange interpolation yields scalars $c_0, \dots, c_{tD} \in \mathbb{F}$ such that the degree-$d$ homogeneous component of $F$ is
$$F^{[d]}(\mathbf{x}, \mathbf{y}) = [\lambda^d]\, F(\lambda\mathbf{x}, \lambda\mathbf{y}) = \sum_{i=0}^{tD} c_i\, F(\lambda_i\mathbf{x}, \lambda_i\mathbf{y}).$$
Next, for every $S \subseteq \mathcal{C}$, let $\pi_S : \mathbb{F}[\mathbf{x}, \mathbf{y}] \to \mathbb{F}[\mathbf{x}, \mathbf{y}]$ be the substitution setting all variables outside $\bigcup_{c \in S} V_c$ to $0$. Every monomial $\mu$ in $F^{[d]}$ has total degree $d = |\mathcal{C}|$, so its set of active colors $A(\mu) := \{c \in \mathcal{C} : \mu \text{ contains a variable from } V_c\}$ satisfies $|A(\mu)| \le d$, with equality $A(\mu) = \mathcal{C}$ if and only if $\mu$ is set-multilinear with respect to $\mathcal{C}$. Since $\pi_S(\mu) = \mu$ when $A(\mu) \subseteq S$ and $0$ otherwise,
$$\sum_{S \subseteq \mathcal{C}} (-1)^{d - |S|} \pi_S(\mu) = \mu \sum_{A(\mu) \subseteq S \subseteq \mathcal{C}} (-1)^{d - |S|} = \begin{cases} \mu & \text{if } A(\mu) = \mathcal{C}, \\ 0 & \text{if } A(\mu) \subsetneq \mathcal{C}. \end{cases}$$
Because every set-multilinear monomial has degree $d$, $\mathrm{SM}(F) = \mathrm{SM}(F^{[d]})$. Since $\mathrm{char}(\mathbb{F}) = 0$ or $> \tau + 1$, $(-(\tau+1)!)^K \neq 0$ in $\mathbb{F}$, so Lemma 3.2 yields
$$P_{N,t}(\mathbf{x}, \mathbf{y}) = \big(-(\tau+1)!\big)^{-K} \sum_{S \subseteq \mathcal{C}} (-1)^{d - |S|} \sum_{i=0}^{tD} c_i\, \pi_S\!\big(F(\lambda_i \mathbf{x}, \lambda_i \mathbf{y})\big).$$

**Formula Structure and Size Check.**
Applying $\pi_S$ to a single factor $1 - \zeta^r \lambda_i y^{(u)}_{0,\mathbf{b}} - \zeta^r \lambda_i^t Q_{u,\mathbf{b}}$ merely zeroes out a subset of its monomials; every surviving monomial still has degree $0$, $1$, or $t$ (product of at most $t$ variables). Thus the expression above is a **non-homogeneous $\Sigma\Pi\Sigma\Pi^{[t]}$ formula** with:
- Top $\Sigma$ fan-in: $2^d (tD + 1) \le 2^d \cdot 3 t K \tau m^\tau$;
- Layer-2 $\Pi$ fan-in: $D = K(\tau+1)m^\tau \le 2 K \tau m^\tau$;
- Each layer-3 $\Sigma$ gate (together with its outgoing wire into its parent layer-2 $\Pi$ gate) has at most $2 + \tau m^{(t-1)\tau}$ inputs: the constant $1$ ($1$ leaf + $1$ wire), the variable $y^{(u)}_{0,\mathbf{b}}$ ($1$ leaf + $1$ wire), and at most $\tau m^{(t-1)\tau}$ degree-$t$ monomials (each requiring $1$ layer-4 $\Pi$ gate, $t$ variable leaves, $t$ wires into $\Pi$, and $1$ wire out of $\Pi$, i.e., $2t + 2$ gates+leaves+wires). Including the $\Sigma$ gate and its outgoing wire ($+2$), each layer-3 subformula has size at most $6 + (2t + 2)\tau m^{(t-1)\tau} \le 4 t \tau m^{(t-1)\tau}$ (for all $t \ge 2, \tau \ge 2, m \ge 2$, since $(2t-2)\tau m^{(t-1)\tau} \ge 2 \cdot 2 \cdot 4 = 16 > 6$).
Therefore the total formula size (all gates, leaves, and wires, with no sharing) is at most
$$1 + 2^d (tD + 1)\Big(2 + D \cdot 4 t \tau m^{(t-1)\tau}\Big) \;\le\; 30 \cdot 2^d \cdot K^2 t^2 \tau^3 m^{(t+1)\tau}$$
(using $tD + 1 \le 3 t K \tau m^\tau$, $D \le 2 K \tau m^\tau$, and $24 K^2 t^2 \tau^3 m^{(t+1)\tau} + \text{lower-order terms} \le 30 K^2 t^2 \tau^3 m^{(t+1)\tau}$).
Using $m^\alpha \le N / (2K\tau) \le N$, we have
$$m^{(t+1)\tau} = (m^\alpha)^{\frac{(t+1)\tau}{(t-1)\tau + 1}} \le N^{\frac{t+1}{t-1}},$$
and since $d \le \frac{\tau+1}{2}(t\tau+1) = \frac{t}{2}\tau^2 + \frac{t+1}{2}\tau + \frac{1}{2}$ with $\tau^2 \le \frac{\log_2 N}{c(t-1)}$,
$$2^d \;\le\; N^{\frac{t}{2c(t-1)}} \cdot 2^{\frac{t+1}{2}\tau + 1}.$$
For $t = o(\log N)$, $30 K^2 t^2 \tau^3 \cdot 2^{\frac{t+1}{2}\tau + 1} = 2^{O(\sqrt{t \log N})} = N^{o(1)}$, giving formula size $O\!\left(N^{\frac{t+1}{t-1} + \frac{t}{2c(t-1)} + o(1)}\right)$. For $c = 1$, this is $O\!\left(N^{\frac{3t+2}{2(t-1)} + o(1)}\right) \le O(N^{4 + o(1)})$; for any fixed $\epsilon > 0$, choosing $c = \lceil \frac{t}{(t-1)\epsilon} \rceil$ gives $O\!\left(N^{\frac{t+1}{t-1} + \epsilon}\right)$.

---

### 3.3. Unbalanced Relative Rank and Imbalance Lemmas

Let $\mathbb{K}$ be any field. Assign to each color $c \in \mathcal{C}$ the nonzero integer weight
$$w_c := \begin{cases} +\alpha = +(t-1)\tau + 1 & \text{if } c \text{ is a positive set } X^{(u)}_e, \\ -\beta = -\tau & \text{if } c \text{ is a negative set } Y^{(u)}_{e,r} \text{ or } Y^{(u)}_0, \end{cases}$$
so every variable set $V_c$ has size $|V_c| = m^{|w_c|}$. For any subset $A \subseteq \mathcal{C}$, let $A_+ := \{c \in A : w_c > 0\}$, $A_- := \{c \in A : w_c < 0\}$, and $w_A := \sum_{c \in A} w_c = |A_+|\alpha - |A_-|\beta$. Note that for each block $\mathcal{C}_u$, $w_{\mathcal{C}_u} = \tau\alpha - (\tau(t-1)+1)\beta = \tau((t-1)\tau+1) - ((t-1)\tau+1)\tau = 0$, so $w_{\mathcal{C}} = 0$.

For any subset $A \subseteq \mathcal{C}$ and any set-multilinear polynomial $f$ over $A$, let $M_{w|_A}(f)$ be the matrix over $\mathbb{K}$ whose rows are indexed by set-multilinear monomials over $A_+$ (count $m^{\alpha |A_+|}$), whose columns are indexed by set-multilinear monomials over $A_-$ (count $m^{\beta |A_-|}$), and whose $(\mu_+, \mu_-)$-entry is the coefficient of $\mu_+ \mu_-$ in $f$. Define the **relative rank** (following Limaye–Srinivasan–Tavenas):
$$\mathrm{relrk}_{w|_A}(f) \;:=\; \frac{\mathrm{rank}_{\mathbb{K}}\!\big(M_{w|_A}(f)\big)}{\sqrt{m^{\alpha |A_+|} \cdot m^{\beta |A_-|}}} \;=\; \frac{\mathrm{rank}_{\mathbb{K}}\!\big(M_{w|_A}(f)\big)}{m^{\frac{1}{2}(\alpha |A_+| + \beta |A_-|)}}.$$

**Lemma 3.3 (Properties of Relative Rank).**
1. *(Imbalance bound)* For every $A \subseteq \mathcal{C}$ and every set-multilinear $f$ over $A$, $\mathrm{relrk}_{w|_A}(f) \le m^{-\frac{1}{2}|w_A|} \le 1$.
2. *(Subadditivity)* $\mathrm{relrk}_{w|_A}(f + g) \le \mathrm{relrk}_{w|_A}(f) + \mathrm{relrk}_{w|_A}(g)$.
3. *(Multiplicativity)* If $A = A_1 \sqcup \dots \sqcup A_r$ and $f_j$ is set-multilinear over $A_j$, then $\mathrm{relrk}_{w|_A}\!\left(\prod_{j=1}^r f_j\right) = \prod_{j=1}^r \mathrm{relrk}_{w|_{A_j}}(f_j)$.
4. *(Full rank of $P_{N,t}$)* Over every field $\mathbb{K}$, $\mathrm{relrk}_w(P_{N,t}) = 1$.

*Proof.*
1. $\mathrm{rank}_{\mathbb{K}}(M_{w|_A}(f)) \le \min(m^{\alpha |A_+|}, m^{\beta |A_-|}) = m^{\frac{1}{2}(\alpha |A_+| + \beta |A_-|) - \frac{1}{2}|\alpha|A_+| - \beta|A_-||}$; dividing by $m^{\frac{1}{2}(\alpha |A_+| + \beta |A_-|)}$ yields $m^{-\frac{1}{2}|w_A|} \le 1$.
2. Follows directly from $M_{w|_A}(f+g) = M_{w|_A}(f) + M_{w|_A}(g)$ and subadditivity of matrix rank.
3. Since $A_1, \dots, A_r$ are pairwise disjoint, $M_{w|_A}(\prod_j f_j) = \bigotimes_{j=1}^r M_{w|_{A_j}}(f_j)$ (Kronecker product), and both matrix rank and the normalization denominator are multiplicative.
4. For a single block $u$, the monomials of $H^{(u)}$ are in exact bijection with tuples $(\mathbf{a}_1, \dots, \mathbf{a}_\tau, b_1, \dots, b_\tau) \in (([m]^\tau)^{t-1})^\tau \times [m]^\tau$: each tuple determines a unique row monomial $\prod_{e=1}^\tau x^{(u)}_{e,(\mathbf{a}_e, b_e)}$ and a unique column monomial $y^{(u)}_{0,\mathbf{b}} \prod_{e=1}^\tau \prod_{r=2}^t y^{(u)}_{e,r,a_{e,r}}$, with coefficient $1$. Both row count and column count equal $m^{\tau\alpha}$, so under natural ordering $M_{w|_{\mathcal{C}_u}}(H^{(u)}) = I_{m^{\tau\alpha}}$, which has rank $m^{\tau\alpha}$ over every field $\mathbb{K}$. Thus $\mathrm{relrk}_{w|_{\mathcal{C}_u}}(H^{(u)}) = 1$, and by (3), $\mathrm{relrk}_w(P_{N,t}) = \prod_{u=1}^K \mathrm{relrk}_{w|_{\mathcal{C}_u}}(H^{(u)}) = 1$. $\square$

Next we establish the two elementary arithmetic imbalance bounds driving the separation.

**Lemma 3.4 (Lemma A — Small Factors of Size $\le t-1$).**
For every nonempty subset $C \subseteq \mathcal{C}$ with $1 \le |C| \le t - 1$,
$$|w_C| \;\ge\; \tau.$$

*Proof.* Let $p := |C_+|$ and $q := |C_-|$, so $1 \le p + q \le t - 1$.
- If $p = 0$, then $q \ge 1$, so $|w_C| = q\tau \ge \tau$.
- If $p \ge 1$, then $q \le t - 1 - p$, so
  $$w_C = p\big((t-1)\tau + 1\big) - q\tau \ge p(t-1)\tau + p - (t - 1 - p)\tau = \big((p-1)t + 1\big)\tau + p \ge \tau + 1 > \tau. \qquad \square$$

**Lemma 3.5 (Lemma B — Medium Factors of Size $< \frac{t\tau}{2}$).**
For every nonempty subset $B \subseteq \mathcal{C}$ with $1 \le |B| < \frac{t\tau}{2}$,
$$|w_B| \;\ge\; \frac{|B|}{t}.$$

*Proof.* Let $p := |B_+|$ and $q := |B_-|$, so $1 \le p + q = |B| < \frac{t\tau}{2}$. Write $w_B = p((t-1)\tau + 1) - q\tau = (p(t-1) - q)\tau + p$.
- If $p(t-1) = q$: then $p \ge 1$ (else $p = q = 0$) and $|B| = p + q = tp$, so $|w_B| = p = |B| / t$.
- If $p(t-1) > q$: then $p(t-1) - q \ge 1$, so $w_B \ge \tau + p > \tau > \frac{2|B|}{t} > \frac{|B|}{t}$.
- If $p(t-1) < q$: then $q - p(t-1) \ge 1$, and moreover $tp = p + p(t-1) < p + q = |B| < \frac{t\tau}{2}$, so $p < \frac{\tau}{2}$. Therefore
  $$-w_B = \big(q - p(t-1)\big)\tau - p \ge \tau - p > \frac{\tau}{2} > \frac{|B|}{t}. \qquad \square$$

---

### 3.4. Exact Homogenization and Lower Bound Against Non-Homogeneous $\Sigma\Pi\Sigma\Pi^{[t-1]}$ Circuits

Let $\mathbb{K}$ be any field with $\mathrm{char}(\mathbb{K}) = 0$ or $\mathrm{char}(\mathbb{K}) > d$, and suppose
$$P_{N,t}(\mathbf{x}, \mathbf{y}) = \sum_{i=1}^{S_{\mathrm{top}}} T_i, \qquad T_i = \prod_{j=1}^{M_i} G_{i,j}(\mathbf{x}, \mathbf{y}),$$
where every $G_{i,j} \in \mathbb{K}[\mathbf{x}, \mathbf{y}]$ has $\deg(G_{i,j}) \le t - 1$ and $M_i \le M_{\max}$. Discard any summand $T_i$ with $M_i = 0$ (constant, whose degree-$d$ homogeneous part is $0$ since $d \ge 1$) or having a factor $G_{i,j} \equiv 0$. Since $P_{N,t} \not\equiv 0$, at least one summand survives, so $S_{\mathrm{top}} \ge 1$ and $M_{\max} \ge 1$.

**Lemma 3.6 (Exact Homogenization of a Single Product Gate).**
Let $T = \prod_{j=1}^M G_j$ with $1 \le M \le M_{\max}$ and $\deg(G_j) \le t - 1$ over $\mathbb{K}$ ($\mathrm{char}(\mathbb{K}) = 0$ or $> d$). Then the degree-$d$ homogeneous component $T^{[d]}$ is a $\mathbb{K}$-linear combination of at most $(d + 1) \cdot 2^d$ products of the form
$$U = \left(\prod_{j \in I_0} g_{j, e_j}\right)\left(\prod_{b=1}^{q} L_{\lambda_b}\right)$$
such that:
1. $1 \le e_j \le t - 1$ for all $j \in I_0$, $1 \le \lambda_b \le d$ for all $b \in [q]$, and $\sum_{j \in I_0} e_j + \sum_{b=1}^q \lambda_b = d$;
2. Each $g_{j, e_j}$ is homogeneous of degree $e_j$;
3. Each $L_a$ ($1 \le a \le d$) is homogeneous of degree $a$ and is a $\mathbb{K}$-linear combination of at most $M \cdot 2^{a-1}$ products $\tilde{g}_{j, f_1} \cdots \tilde{g}_{j, f_s}$ ($1 \le s \le a$) of homogeneous polynomials with $1 \le f_h \le t - 1$ and $f_1 + \dots + f_s = a$.

*Proof.* Write each $G_j = \alpha_j + g_j$ where $\alpha_j = G_j(\mathbf{0}) \in \mathbb{K}$ and $g_j(\mathbf{0}) = 0$, and decompose $g_j = \sum_{e=1}^{t-1} g_{j,e}$ into homogeneous components. Partition $[M] = I_0 \sqcup I_1$ where $I_0 := \{j \in [M] : \alpha_j = 0\}$ and $I_1 := \{j \in [M] : \alpha_j \ne 0\}$.

- If $|I_0| > d$: every monomial in $\prod_{j \in I_0} g_j$ has degree at least $|I_0| > d$, so $T^{[d]} = 0$, which is an empty ($0 \le (d+1)2^d$) linear combination.
- Assume $r := |I_0| \le d$. Let $c := \prod_{j \in I_1} \alpha_j \neq 0$ and $\tilde{g}_j := \alpha_j^{-1} g_j = \sum_{e=1}^{t-1} \tilde{g}_{j,e}$ for $j \in I_1$ (note that if $g_j \equiv 0$, then $\tilde{g}_j \equiv 0$). Introduce a formal indeterminate $z$ and work in $\mathbb{K}[\mathbf{x}, \mathbf{y}][z] / (z^{d+1})$:
  $$T(z\mathbf{x}, z\mathbf{y}) = c \cdot \left(\prod_{j \in I_0} g_j(z\mathbf{x}, z\mathbf{y})\right) \cdot \left(\prod_{j \in I_1} \big(1 + \tilde{g}_j(z\mathbf{x}, z\mathbf{y})\big)\right).$$
  Consider the truncated formal power series
  $$\log_{\le d}(1 + u) := \sum_{s=1}^{d} \frac{(-1)^{s-1}}{s} u^s, \qquad \exp_{\le d}(v) := \sum_{m=0}^{d} \frac{1}{m!} v^m.$$
  In $\mathbb{Q}[X_1, \dots, X_{|I_1|}][z]/(z^{d+1})$, the standard formal identity
  $$\prod_{j \in I_1} (1 + z X_j) \;\equiv\; \exp_{\le d}\!\left(\sum_{j \in I_1} \log_{\le d}(1 + z X_j)\right) \pmod{z^{d+1}}$$
  has all coefficients in $\mathbb{Z}[1/d!]$ (all denominators divide $d!$). Because $\mathrm{char}(\mathbb{K}) = 0$ or $\mathrm{char}(\mathbb{K}) > d$, the canonical homomorphism $\mathbb{Z}[1/d!] \to \mathbb{K}$ is well-defined; substituting $z X_j \mapsto \tilde{g}_j(z\mathbf{x}, z\mathbf{y}) \in z\,\mathbb{K}[\mathbf{x},\mathbf{y}][z]$ yields
  $$\prod_{j \in I_1} \big(1 + \tilde{g}_j(z\mathbf{x}, z\mathbf{y})\big) \;\equiv\; \exp_{\le d}\!\left(\sum_{a=1}^{d} z^a L_a(\mathbf{x}, \mathbf{y})\right) \pmod{z^{d+1}},$$
  where for each $1 \le a \le d$,
  $$L_a(\mathbf{x}, \mathbf{y}) := \sum_{j \in I_1} \sum_{s=1}^{a} \frac{(-1)^{s-1}}{s} \sum_{\substack{(f_1,\dots,f_s) \in [t-1]^s \\ f_1 + \dots + f_s = a}} \tilde{g}_{j, f_1} \cdots \tilde{g}_{j, f_s}.$$
  (If $I_1 = \emptyset$, then $L_a \equiv 0$ for all $a \ge 1$ and $\exp_{\le d}(0) = 1$, which remains exact.) For each fixed $j \in I_1$, the tuples $(f_1, \dots, f_s)$ across all $s \in [a]$ form a subset of all ordered compositions of $a$ into positive integers, of which there are exactly $2^{a-1}$. Since $|I_1| \le M$, $L_a$ is a linear combination of at most $M \cdot 2^{a-1}$ products, proving (3).

  Next, for every $k \in \{0, 1, \dots, d\}$, extracting $[z^k]$ from $\exp_{\le d}\!\left(\sum_{a=1}^d z^a L_a\right)$ gives
  $$[z^k]\, \exp_{\le d}\!\left(\sum_{a=1}^{d} z^a L_a\right) = \sum_{\substack{(m_1, \dots, m_k) \in \mathbb{Z}_{\ge 0}^k \\ \sum_{a=1}^k a m_a = k}} \left(\prod_{a=1}^{k} \frac{1}{m_a!}\right) \prod_{a=1}^{k} L_a^{m_a},$$
  where each term is a product of $q = \sum_{a=1}^k m_a$ factors $L_{\lambda_1}, \dots, L_{\lambda_q}$ with $\sum_{b=1}^q \lambda_b = k$. The number of summands is the partition number $p(k) \le 2^k$ (for $k = 0$, $p(0) = 1 = 2^0$; for $k \ge 1$, every partition of $k$ corresponds to a distinct non-increasing composition of $k$, so $p(k) \le 2^{k-1} < 2^k$).

  Finally, expanding $\prod_{j \in I_0} g_j(z\mathbf{x}, z\mathbf{y}) = \sum_{(e_j)_{j \in I_0} \in [t-1]^{I_0}} z^{\sum e_j} \prod_{j \in I_0} g_{j, e_j}$ and taking $[z^d] T(z\mathbf{x}, z\mathbf{y})$ groups terms by $k_0 := \sum_{j \in I_0} e_j \in \{0, 1, \dots, d\}$. For a fixed $k_0$:
  - If $r = 0$ ($I_0 = \emptyset$): only $k_0 = 0$ occurs, with $1 = 2^0$ empty tuple.
  - If $r \ge 1$: only $k_0 \ge r$ occurs, and the number of positive integer $r$-tuples summing to $k_0$ is $\binom{k_0 - 1}{r - 1} \le 2^{k_0 - 1} < 2^{k_0}$.
  Multiplying by $p(d - k_0) \le 2^{d - k_0}$ gives at most $2^{k_0} \cdot 2^{d - k_0} = 2^d$ summands $U$ for each $k_0 \in \{0, \dots, d\}$. Summing over $k_0 = 0, \dots, d$ yields at most $(d + 1) \cdot 2^d$ summands $U$. $\square$

**Lemma 3.7 (Relative Rank Bound for a Single Homogenized Term $U$).**
For every summand $U = \left(\prod_{j \in I_0} g_{j, e_j}\right)\left(\prod_{b=1}^q L_{\lambda_b}\right)$ from Lemma 3.6,
$$\mathrm{relrk}_w\big(\mathrm{SM}(U)\big) \;\le\; M_{\max} \cdot 2^{d - 1} \cdot d! \cdot m^{-\frac{\tau^2}{4}}.$$

*Proof.* Since $U$ is a product of homogeneous polynomials whose degrees sum to $d = |\mathcal{C}|$, projecting onto the set-multilinear subspace $\mathrm{SM}$ decomposes $U$ over all ordered partitions of $\mathcal{C}$ matching the factor degrees:
$$\mathrm{SM}(U) = \sum_{\substack{(A_j)_{j \in I_0},\, (B_b)_{b \in [q]} \text{ partition } \mathcal{C} \\ |A_j| = e_j,\; |B_b| = \lambda_b}} \left(\prod_{j \in I_0} (g_{j, e_j})_{A_j}\right) \left(\prod_{b=1}^{q} (L_{\lambda_b})_{B_b}\right),$$
where for a homogeneous polynomial $h$ of degree $\delta$ and $A \subseteq \mathcal{C}$ of size $\delta$, $h_A$ denotes the sum of all terms of $h$ that are set-multilinear with respect to $A$. The number of ordered partitions in this sum is precisely the multinomial coefficient
$$N_{\mathrm{part}} := \frac{d!}{\left(\prod_{j \in I_0} e_j!\right)\left(\prod_{b=1}^q \lambda_b!\right)}.$$
We split into two cases:

- **Case 1: There exists $b^* \in [q]$ with $\lambda_{b^*} \ge \frac{t\tau}{2}$.**
  Fix any ordered partition $(A_j), (B_b)$ in the sum, so $|B_{b^*}| = \lambda_{b^*}$. By Lemma 3.6(3), $L_{\lambda_{b^*}}$ is a linear combination of at most $M \cdot 2^{\lambda_{b^*} - 1}$ products $\tilde{g}_{j, f_1} \cdots \tilde{g}_{j, f_s}$ with $1 \le f_h \le t - 1$ and $\sum_{h=1}^s f_h = \lambda_{b^*}$. Projecting one such product onto set-multilinear monomials over $B_{b^*}$ yields
  $$\big(\tilde{g}_{j, f_1} \cdots \tilde{g}_{j, f_s}\big)_{B_{b^*}} = \sum_{\substack{C_1 \sqcup \dots \sqcup C_s = B_{b^*} \\ |C_h| = f_h}} \prod_{h=1}^{s} (\tilde{g}_{j, f_h})_{C_h}.$$
  There are $\frac{\lambda_{b^*}!}{f_1! \cdots f_s!} \le \lambda_{b^*}!$ ordered partitions $(C_1, \dots, C_s)$ of $B_{b^*}$. In each summand, every $C_h$ satisfies $1 \le |C_h| = f_h \le t - 1$, so by Lemma 3.4 (Lemma A), $|w_{C_h}| \ge \tau$. Moreover, since $\sum_{h=1}^s f_h = \lambda_{b^*}$ and $f_h \le t - 1$, we have $s \ge \frac{\lambda_{b^*}}{t - 1}$. By Lemma 3.3(1),(3),
  $$\mathrm{relrk}_{w|_{B_{b^*}}}\!\left(\prod_{h=1}^{s} (\tilde{g}_{j, f_h})_{C_h}\right) \le \prod_{h=1}^{s} m^{-\frac{1}{2}|w_{C_h}|} \le m^{-\frac{1}{2} s \tau} \le m^{-\frac{\lambda_{b^*} \tau}{2(t-1)}} \le m^{-\frac{t \tau^2}{4(t-1)}} < m^{-\frac{\tau^2}{4}}.$$
  By subadditivity (Lemma 3.3(2)),
  $$\mathrm{relrk}_{w|_{B_{b^*}}}\!\big((L_{\lambda_{b^*}})_{B_{b^*}}\big) \le M \cdot 2^{\lambda_{b^*} - 1} \cdot \lambda_{b^*}! \cdot m^{-\frac{\tau^2}{4}}.$$
  All other factors in the product have relative rank at most $1$ (Lemma 3.3(1)), so by multiplicativity (Lemma 3.3(3)) and subadditivity over all $N_{\mathrm{part}}$ outer partitions:
  $$\mathrm{relrk}_w\big(\mathrm{SM}(U)\big) \le N_{\mathrm{part}} \cdot M \cdot 2^{\lambda_{b^*} - 1} \cdot \lambda_{b^*}! \cdot m^{-\frac{\tau^2}{4}}.$$
  Crucially, the factor $\lambda_{b^*}!$ cancels directly against the denominator of $N_{\mathrm{part}}$:
  $$N_{\mathrm{part}} \cdot \lambda_{b^*}! = \frac{d!}{\left(\prod_{j \in I_0} e_j!\right)\left(\prod_{b \ne b^*} \lambda_b!\right)} \le d!.$$
  Since $M \le M_{\max}$ and $\lambda_{b^*} \le d$, this gives $\mathrm{relrk}_w(\mathrm{SM}(U)) \le M_{\max} \cdot 2^{d-1} \cdot d! \cdot m^{-\frac{\tau^2}{4}}$.

- **Case 2: Every $b \in [q]$ satisfies $\lambda_b < \frac{t\tau}{2}$.**
  Fix any ordered partition $(A_j), (B_b)$ of $\mathcal{C}$.
  - For every $j \in I_0$: $1 \le |A_j| = e_j \le t - 1$, so by Lemma 3.4 (Lemma A), $|w_{A_j}| \ge \tau \ge 1 > \frac{t-1}{t} \ge \frac{|A_j|}{t}$.
  - For every $b \in [q]$: $1 \le |B_b| = \lambda_b < \frac{t\tau}{2}$, so by Lemma 3.5 (Lemma B), $|w_{B_b}| \ge \frac{|B_b|}{t}$.
  Summing over all factors in the partition gives
  $$\sum_{j \in I_0} |w_{A_j}| + \sum_{b=1}^{q} |w_{B_b}| \ge \frac{1}{t}\left(\sum_{j \in I_0} |A_j| + \sum_{b=1}^{q} |B_b|\right) = \frac{d}{t} = \frac{K(t\tau + 1)}{t} > K\tau \ge \frac{\tau^2}{2}.$$
  Hence by Lemma 3.3(1),(3), each summand has relative rank at most $m^{-\frac{1}{2} \cdot \frac{\tau^2}{2}} = m^{-\frac{\tau^2}{4}}$. Summing over all $N_{\mathrm{part}} \le d!$ partitions gives
  $$\mathrm{relrk}_w\big(\mathrm{SM}(U)\big) \le d! \cdot m^{-\frac{\tau^2}{4}} \le M_{\max} \cdot 2^{d-1} \cdot d! \cdot m^{-\frac{\tau^2}{4}}$$
  (using $M_{\max} \ge 1$ and $d \ge 1$). $\square$

**Completion of Proof of Theorem 1.**
Since $P_{N,t} = \mathrm{SM}(P_{N,t}^{[d]}) = \sum_{i=1}^{S_{\mathrm{top}}} \mathrm{SM}(T_i^{[d]})$, combining Lemma 3.3(2),(4), Lemma 3.6, and Lemma 3.7 yields
$$1 = \mathrm{relrk}_w(P_{N,t}) \le S_{\mathrm{top}} \cdot (d + 1) \cdot 2^d \cdot M_{\max} \cdot 2^{d - 1} \cdot d! \cdot m^{-\frac{\tau^2}{4}},$$
whence
$$S_{\mathrm{top}} \cdot M_{\max} \;\ge\; \frac{m^{\tau^2 / 4}}{(d + 1) \cdot 2^{2d - 1} \cdot d!}.$$
Taking base-2 logarithms and using Claim 3.1 ($\log_2 m > c\tau - c - 3$, $d < t\tau^2$) together with $\log_2((d+1) \cdot 2^{2d-1} \cdot d!) \le d(\log_2 d + 3)$ (valid for all $d \ge 2$ since $d! \le d^d$ and $\log_2(d+1) - 1 \le d$):
$$\log_2(S_{\mathrm{top}} \cdot M_{\max}) \;\ge\; \frac{c}{4}\tau^3 - \frac{c+3}{4}\tau^2 - t\tau^2\big(\log_2(t\tau^2) + 3\big).$$
Since $\tau = \lfloor \sqrt{\frac{\log_2 N}{c(t-1)}} \rfloor$, whenever $t \le \frac{(\log_2 N)^{1/3}}{C_0(\log_2\log_2 N)^{2/3}}$ for a sufficiently large constant $C_0 = C_0(c)$ (and $N$ sufficiently large), we have $\frac{c}{8}\tau^3 \ge \frac{c+3}{4}\tau^2 + t\tau^2(\log_2(t\tau^2) + 3)$, and therefore
$$\log_2 S \;\ge\; \frac{1}{2} \log_2(S_{\mathrm{top}} \cdot M_{\max}) \;\ge\; \frac{c}{16}\tau^3 \;=\; \Omega\!\left(\frac{(\log_2 N)^{3/2}}{\sqrt{c}\,(t-1)^{3/2}}\right),$$
i.e., $S \ge N^{\Omega(\sqrt{\log_2 N} / (\sqrt{c}(t-1)^{3/2}))}$. This completes the proof of Theorem 1 and Corollary 1. $\blacksquare$

---

## 4. Proof of Proposition 1 (Why Non-Homogeneity is Essential at Degree $O(\log N)$)

Let $C = \sum_{i=1}^S \prod_{j=1}^{k_i} Q_{i,j}$ be a homogeneous $\Sigma\Pi\Sigma\Pi$ circuit of size $s$ computing a degree-$d$ polynomial $f$ over $\mathbb{C}$, where each $Q_{i,j}$ is homogeneous of degree $d_{i,j} \ge 1$ with $\sum_{j=1}^{k_i} d_{i,j} = d$ and has at most $s$ monomials.
1. By Fischer's identity, every degree-$e$ monomial $x_{a_1} \cdots x_{a_e}$ satisfies
   $$x_{a_1} \cdots x_{a_e} = \frac{1}{2^{e-1}\, e!} \sum_{\epsilon \in \{\pm 1\}^{e-1}} \left(\prod_{r=1}^{e-1} \epsilon_r\right)\left(x_{a_1} + \sum_{r=2}^{e} \epsilon_{r-1} x_{a_r}\right)^e.$$
   Hence each $Q_{i,j}$ can be written as $Q_{i,j} = \sum_{a=1}^{s_{i,j}} \gamma_{i,j,a} \ell_{i,j,a}^{d_{i,j}}$ with $s_{i,j} \le s \cdot 2^{d_{i,j}-1}$, where each $\ell_{i,j,a}$ is a linear form. Rescaling $\ell_{i,j,a}$ by a $d_{i,j}$-th root of $\gamma_{i,j,a}$ over $\mathbb{C}$ absorbs $\gamma_{i,j,a}$ into $\ell_{i,j,a}^{d_{i,j}}$.
2. Let $\omega_{i,j} := e^{2\pi i / d_{i,j}} \in \mathbb{C}$, and for a scalar parameter $u$ define
   $$R_{i,j}(u) := \prod_{a=1}^{s_{i,j}} \prod_{r=0}^{d_{i,j}-1} \big(1 - \omega_{i,j}^r u\, \ell_{i,j,a}\big) = \prod_{a=1}^{s_{i,j}} \big(1 - u^{d_{i,j}} \ell_{i,j,a}^{d_{i,j}}\big) = 1 - u^{d_{i,j}} Q_{i,j} + \sum_{m \ge 2} u^{m d_{i,j}} H_{i,j,m}.$$
3. For each $A \subseteq [k_i]$, let $F_{i,A}(u) := \prod_{j \in A} R_{i,j}(u)$. Consider $[u^d] \sum_{A \subseteq [k_i]} (-1)^{k_i - |A|} F_{i,A}(u)$. Expanding each $R_{i,j}(u)$ chooses an integer multiplicity $m_j \ge 0$ for each $j \in A$ (and $m_j = 0$ for $j \notin A$) with $\sum_{j=1}^{k_i} m_j d_{i,j} = d$. By inclusion-exclusion over $A \subseteq [k_i]$, a tuple $(m_1, \dots, m_{k_i})$ survives if and only if $m_j \ge 1$ for every $j \in [k_i]$. Since $\sum_{j=1}^{k_i} d_{i,j} = d$ and $d_{i,j} \ge 1$, the unique surviving tuple is $m_1 = \dots = m_{k_i} = 1$, which gives
   $$[u^d] \sum_{A \subseteq [k_i]} (-1)^{k_i - |A|} F_{i,A}(u) = (-1)^{k_i} \prod_{j=1}^{k_i} Q_{i,j}.$$
4. Each $F_{i,A}(u)$ is a product of at most $\sum_{j=1}^{k_i} d_{i,j} s_{i,j} \le d s 2^d$ affine linear forms and has degree at most $d s 2^d$ in $u$. Extracting $[u^d] F_{i,A}(u)$ via Lagrange interpolation over $d s 2^d + 1$ points and summing over all $i \in [S]$ and $A \subseteq [k_i]$ ($2^{k_i} \le 2^d$ subsets) produces a non-homogeneous $\Sigma\Pi\Sigma$ circuit of size $O(S \cdot 2^d \cdot (d s 2^d)^2) = 2^{O(d)} \mathrm{poly}(s)$. $\blacksquare$

---

## 5. Proof of Theorem 2 (Homogeneous Bottom Fan-in Hierarchy over Every Field)

Let $\mathbb{F}$ be an arbitrary field (no restriction on characteristic or field size), and let $t \ge 2$, $k \ge 1$, $m \ge 2$. Recall
$$P^{\mathrm{hom}}_{k,m,t} = \prod_{j=1}^{k} \left( \sum_{\mathbf{a}=(a_2,\dots,a_t) \in [m]^{t-1}} x_{j,1,\mathbf{a}} \cdot \prod_{r=2}^{t} x_{j,r,a_r} \right).$$

**Upper bound.** The defining expression is a homogeneous, set-multilinear, regular $\Pi\Sigma\Pi^{[t]}$ formula (top fan-in $1$, layer-2 $\Pi$ fan-in $k$, $k$ layer-3 $\Sigma$ gates of fan-in $m^{t-1}$, $k m^{t-1}$ layer-4 $\Pi$ gates of fan-in $t$), of total size $O(k t m^{t-1}) = O(t N_{\mathrm{used}})$, where $N_{\mathrm{used}} = k(m^{t-1} + (t-1)m)$.

**Lower bound via bi-homogeneous rank.** Partition the $N_{\mathrm{used}}$ variables into two disjoint sets:
$$X_L := \bigcup_{j=1}^{k} \{x_{j,1,\mathbf{a}} : \mathbf{a} \in [m]^{t-1}\}, \qquad X_R := \bigcup_{j=1}^{k} \bigcup_{r=2}^{t} \{x_{j,r,a} : a \in [m]\},$$
so $|X_L| = k m^{t-1}$ and $|X_R| = k(t-1)m$. For integers $a, b \ge 0$, let $\mathcal{M}_a(X_L)$ (resp. $\mathcal{M}_b(X_R)$) be the set of monic monomials of degree $a$ in $X_L$ (resp. degree $b$ in $X_R$). For any bi-homogeneous polynomial $h(X_L, X_R) \in \mathbb{F}[X_L, X_R]$ of bi-degree $(a, b)$, let $M_{a,b}(h)$ be the $|\mathcal{M}_a(X_L)| \times |\mathcal{M}_b(X_R)|$ matrix over $\mathbb{F}$ whose $(\mu, \nu)$-entry is the coefficient of $\mu \cdot \nu$ in $h$, and define $\rho(h) := \mathrm{rank}_{\mathbb{F}}(M_{a,b}(h))$.

**Lemma 5.1 (Bi-Homogeneous Rank Submultiplicativity).**
If $h_1, \dots, h_r \in \mathbb{F}[X_L, X_R]$ are bi-homogeneous of bi-degrees $(\ell_1, r_1), \dots, (\ell_r, r_r)$ with $\sum_{u=1}^r \ell_u = a$ and $\sum_{u=1}^r r_u = b$, then over every field $\mathbb{F}$,
$$\rho\!\left(\prod_{u=1}^{r} h_u\right) \;\le\; \prod_{u=1}^{r} \rho(h_u).$$

*Proof.* By definition of matrix rank, each $h_u$ admits a rank-$\rho(h_u)$ decomposition $h_u(X_L, X_R) = \sum_{\gamma = 1}^{\rho(h_u)} A_{u,\gamma}(X_L)\, B_{u,\gamma}(X_R)$ where $A_{u,\gamma}$ is homogeneous of degree $\ell_u$ in $X_L$ and $B_{u,\gamma}$ is homogeneous of degree $r_u$ in $X_R$. Multiplying out gives
$$\prod_{u=1}^{r} h_u(X_L, X_R) = \sum_{(\gamma_1,\dots,\gamma_r) \in \prod_{u=1}^r [\rho(h_u)]} \left(\prod_{u=1}^{r} A_{u,\gamma_u}(X_L)\right)\left(\prod_{u=1}^{r} B_{u,\gamma_u}(X_R)\right).$$
Each summand is a product of a homogeneous degree-$a$ polynomial in $X_L$ and a homogeneous degree-$b$ polynomial in $X_R$, hence contributes a matrix of rank at most $1$ to $M_{a,b}(\prod_{u=1}^r h_u)$. By subadditivity of matrix rank over $\mathbb{F}$, $\rho(\prod_{u=1}^r h_u) \le \prod_{u=1}^r \rho(h_u)$. $\square$

**Lemma 5.2 (Monomial Count Inequality).** For all integers $M \ge 1$ and $r \ge 0$, $|\mathcal{M}_r(M \text{ variables})| = \binom{M + r - 1}{r} \le M^r$.

*Proof.* For $r = 0$, $\binom{M-1}{0} = 1 = M^0$. For $r \ge 1$, $\binom{M+r-1}{r} = \prod_{j=0}^{r-1} \frac{M+j}{j+1} \le M^r$, since for every $j \ge 0$ and $M \ge 1$, $M + j \le M(j+1) \iff j \le Mj$. $\square$

Now let $C = \sum_{i=1}^{S_{\mathrm{top}}} \prod_{u=1}^{r_i} g_{i,u}$ be any homogeneous $\Sigma\Pi\Sigma\Pi^{[t-1]}$ circuit computing $P^{\mathrm{hom}}_{k,m,t}$ over $\mathbb{F}$. Dropping any summand with a $0$ factor and absorbing any nonzero degree-$0$ constant factor by scalar multiplication into a positive-degree factor (valid since $d = kt \ge 2$), we may assume without loss of generality that every factor $g_{i,u}$ is homogeneous of degree $d_{i,u} \in \{1, \dots, t - 1\}$ with $\sum_{u=1}^{r_i} d_{i,u} = kt$; in particular, $r_i \le kt$.

1. **Lower bound on $\rho(P^{\mathrm{hom}}_{k,m,t})$:** $P^{\mathrm{hom}}_{k,m,t}$ is bi-homogeneous of bi-degree $(k, (t-1)k)$. Restricting $M_{k, (t-1)k}(P^{\mathrm{hom}}_{k,m,t})$ to the $m^{(t-1)k}$ rows $\prod_{j=1}^k x_{j,1,\mathbf{a}^{(j)}}$ and the $m^{(t-1)k}$ columns $\prod_{j=1}^k \prod_{r=2}^t x_{j,r,a^{(j)}_r}$ (as $(\mathbf{a}^{(1)},\dots,\mathbf{a}^{(k)})$ ranges over $([m]^{t-1})^k$) yields the $m^{(t-1)k} \times m^{(t-1)k}$ identity matrix $I_{m^{(t-1)k}}$. Therefore $\rho(P^{\mathrm{hom}}_{k,m,t}) \ge m^{(t-1)k}$ over every field $\mathbb{F}$.
2. **Upper bound on each product gate:** Projecting $T_i = \prod_{u=1}^{r_i} g_{i,u}$ onto the $(k, (t-1)k)$-bi-homogeneous subspace (a $\mathbb{F}$-linear projection) yields
   $$T_i^{(k, (t-1)k)} = \sum_{\substack{(\ell_1,\dots,\ell_{r_i}) \in \mathbb{Z}_{\ge 0}^{r_i} \\ 0 \le \ell_u \le d_{i,u},\; \sum_u \ell_u = k}} \prod_{u=1}^{r_i} g_{i,u}^{(\ell_u, d_{i,u} - \ell_u)}.$$
   By stars-and-bars and $r_i \le kt$, the number of tuples in this sum is at most $\binom{r_i + k - 1}{k} \le \binom{kt + k - 1}{k} \le \binom{(t+1)k}{k}$.
   Fix any summand $\prod_{u=1}^{r_i} h_u$ where $h_u := g_{i,u}^{(\ell_u, r_u)}$ has bi-degree $(\ell_u, r_u)$ with $\ell_u + r_u = d_{i,u} \le t - 1$ and $\sum_{u=1}^{r_i} \ell_u = k$:
   - If $\ell_u = 0$, then $|\mathcal{M}_0(X_L)| = 1$, so $\rho(h_u) \le 1$.
   - If $\ell_u \ge 1$, then by Lemma 5.2, $\rho(h_u) \le |\mathcal{M}_{r_u}(X_R)| = \binom{|X_R| + r_u - 1}{r_u} \le |X_R|^{r_u}$; moreover,
     $$(t - 2)\ell_u - r_u \ge (t - 2)\ell_u - (t - 1 - \ell_u) = (t - 1)(\ell_u - 1) \ge 0,$$
     so $r_u \le (t - 2)\ell_u$.
   Summing over $\{u \in [r_i] : \ell_u \ge 1\}$ gives $\sum_{u:\,\ell_u \ge 1} r_u \le (t - 2) \sum_{u=1}^{r_i} \ell_u = (t - 2)k$. Hence by Lemma 5.1,
   $$\rho\!\left(\prod_{u=1}^{r_i} h_u\right) \le \prod_{u:\,\ell_u \ge 1} |X_R|^{r_u} \le |X_R|^{(t-2)k} = \big(k(t-1)m\big)^{(t-2)k}.$$
3. **Combining via subadditivity of rank:**
   $$m^{(t-1)k} \le \rho(P^{\mathrm{hom}}_{k,m,t}) \le S_{\mathrm{top}} \cdot \binom{(t+1)k}{k} \cdot \big(k(t-1)m\big)^{(t-2)k},$$
   which simplifies directly to
   $$S_{\mathrm{top}} \;\ge\; \frac{m^k}{\binom{(t+1)k}{k} \cdot (k(t-1))^{(t-2)k}} \;\ge\; \left(\frac{m}{e(t+1)\,(k(t-1))^{t-2}}\right)^k,$$
   using $\binom{(t+1)k}{k} \le \frac{((t+1)k)^k}{k!} \le (e(t+1))^k$ (from $e^k \ge k^k / k!$).

**Asymptotic Instantiation for Every Sufficiently Large $N$.**
- For $t = 2$: take $k = m = \lfloor \sqrt{N/2} \rfloor$. Then $N_{\mathrm{used}} = 2m^2 \le N$ and $S_{\mathrm{top}} \ge (m/(3e))^m = 2^{\Omega(\sqrt{N}\log N)}$.
- For any fixed $t \ge 3$: take $m := \left\lfloor N^{\frac{t-2}{(t-1)(t-2)+1}} \right\rfloor$ and $k := \left\lfloor \frac{m^{1/(t-2)}}{24t} \right\rfloor$. For $N$ large enough that $m \ge (24t)^{t-2}$ (which also implies $m^{t-2} \ge 24t > t - 1$), we have $k \ge 1$,
  $$N_{\mathrm{used}} = k\big(m^{t-1} + (t-1)m\big) \le 2 k m^{t-1} \le \frac{2}{24t} m^{t - 1 + \frac{1}{t-2}} = \frac{1}{12t} m^{\frac{(t-1)(t-2)+1}{t-2}} < N,$$
  and $k(t-1) < \frac{m^{1/(t-2)}}{24}$, so $(k(t-1))^{t-2} < \frac{m}{24^{t-2}}$. Therefore
  $$\frac{m}{e(t+1)(k(t-1))^{t-2}} > \frac{24^{t-2}}{e(t+1)} > 2$$
  for every $t \ge 3$ (at $t = 3$, $\frac{24}{4e} = \frac{6}{e} > 2.2 > 2$; for $t \mapsto t+1$, the LHS multiplies by $24 \cdot \frac{t+1}{t+2} > 18$). Hence $S_{\mathrm{top}} \ge 2^k = \exp\!\left(\Omega_t\!\left(N^{\frac{1}{(t-1)(t-2)+1}}\right)\right)$. $\blacksquare$

---

## 6. Verification Summary

The accompanying pure-stdlib exact-arithmetic verification script [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/kumar-saraf-1311.6716-spsp2-vs-depth3/verify.py) (zero floating-point operations; passes `.venv/bin/python -B -W error -u`) mechanically checks:
1. Exhaustive exact verification of Lemmas 3.4 and 3.5 (Lemmas A & B) for all $2 \le t \le 15$, $2 \le \tau \le 35$, and all $p, q \ge 0$;
2. Exact matrix verification that each single block satisfies $M_{w|_{\mathcal{C}_u}}(H^{(u)}) = I_{m^{\tau\alpha}}$ (whose $K$-fold Kronecker power is $M_w(P_{N,t}) = I_{m^{K\tau\alpha}}$) for small $(t, \tau, m, K)$;
3. Exact finite-field mod-$p$ verification (zero rounding error) of the Theorem 1 non-homogeneous $\Sigma\Pi\Sigma\Pi^{[t]}$ formula (roots-of-unity factorization + Lagrange/DFT interpolation + inclusion-exclusion + bottom fan-in $\le t$ check) for $(t,\tau,m,K) \in \{(2,2,2,1), (3,2,2,1), (2,3,2,1), (2,2,2,2)\}$;
4. Exact verification of Lemma 3.6 (homogenization via $\exp_{\le d}(\sum \log_{\le d}(1+\tilde{g}_j))$) over both $\mathbb{F}_{101}$ and $\mathbb{Q}$ (`Fraction`) across all edge cases ($I_0 = \emptyset$, $I_1 = \emptyset$, $|I_0| > d$, mixed $I_0/I_1$, constant factors $g_j \equiv 0$, outer term count $\le (d+1)2^d$, $L_a$ composition count $\le M\cdot 2^{a-1}$);
5. Exact integer verification of Claim 3.1 and concrete non-asymptotic Theorem 1 separation bounds (confirming lower bound strictly exceeds upper bound for explicit large $N$ at $t = 2, 3, 4$);
6. Exact mod-$p$ verification of Proposition 1 (Fischer + roots-of-unity + inclusion-exclusion simulation of homogeneous $\Sigma\Pi\Sigma\Pi$ by non-homogeneous $\Sigma\Pi\Sigma$);
7. Exact verification of Theorem 2 over $\mathbb{F}_2$ and $\mathbb{Q}$ (`Fraction`): identity submatrix of $M_{k,(t-1)k}(P^{\mathrm{hom}}_{k,m,t})$, Lemma 5.1 rank submultiplicativity, Lemma 5.2, $\frac{24^{t-2}}{e(t+1)} > 2$ (with $e < \frac{272}{100}$), and concrete non-asymptotic parameter feasibility.
