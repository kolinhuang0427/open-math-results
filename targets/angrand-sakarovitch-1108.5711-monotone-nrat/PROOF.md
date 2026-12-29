# Disproof of Conjecture 7 of arXiv:1108.5711v1 (Monotonicity of $\mathbb{N}$-Rational Series Is Undecidable)

- **Source:** Pierre-Yves Angrand and Jacques Sakarovitch, *Enumerating Series of Abstract Numeration Systems* (also cited as *On the enumerating series of an abstract numeration system*, Journées Montoises 2010), `arXiv:1108.5711v1` (Aug 29, 2011; version date `100719` = July 2010).
- **Statement refuted (Conjecture 7, Section "Problems and future work"):**
  > *It is decidable whether an $\mathbb{N}$-rational series is a monotone increasing function (for a given order of letters).*
- **Result:** **FALSE (undecidable, in fact $\Pi^0_1$-complete).** Even over the binary alphabet $A = \{0, 1\}$ with $0 < 1$, under the radix (shortlex) order $\prec$ used throughout `arXiv:1108.5711v1`, and restricted to $\mathbb{N}$-rational series of **full support** $\mathrm{supp}(f) = \{0,1\}^*$ (with $f(x) \ge 1$ for all $x \in A^*$), there is a computable reduction from Post's Correspondence Problem (PCP) producing an explicit $\mathbb{N}$-weighted finite automaton (of dimension $13k + 34$ for a $k$-pair instance) such that:
  - if $\mathcal{P}$ has **no** solution, $f(x) < f(y)$ for all $x \prec y$ (strictly, hence also weakly, increasing);
  - if $\mathcal{P}$ **has** a solution, there exists $w^* \in A^+$ with $w^* 0 \prec w^* 1$ and $f(w^* 1) = f(w^* 0) - 1 < f(w^* 0)$ (neither weakly nor strictly increasing).

## 1. Preliminaries & Reduction

Let $A = \{0, 1\}$ with $0 < 1$, and let $\prec$ denote the radix order on $A^*$ ($x \prec y$ iff $|x| < |y|$, or $|x| = |y|$ and $x$ precedes $y$ lexicographically). Define the radix rank $\mathrm{rad}_2 : A^* \to \mathbb{N}$ by
$$\mathrm{rad}_2(\varepsilon) = 0, \qquad \mathrm{rad}_2(w \cdot 0) = 2\,\mathrm{rad}_2(w) + 1, \qquad \mathrm{rad}_2(w \cdot 1) = 2\,\mathrm{rad}_2(w) + 2.$$
Then $\mathrm{rad}_2$ is an order isomorphism $(A^*, \prec) \xrightarrow{\sim} (\mathbb{N}, <)$.

Define the bijective base-$3$ encoding $\mathrm{val}_3 : A^* \to \mathbb{N}$ (using digits $\{1, 2\}$) by
$$\mathrm{val}_3(\varepsilon) = 0, \qquad \mathrm{val}_3(x \cdot 0) = 3\,\mathrm{val}_3(x) + 1, \qquad \mathrm{val}_3(x \cdot 1) = 3\,\mathrm{val}_3(x) + 2.$$

**Lemma 1 (Basic properties of $\mathrm{val}_3$).**
1. $\mathrm{val}_3$ is injective on $A^*$.
2. For all $x, y \in A^*$, $\mathrm{val}_3(xy) = 3^{|y|}\,\mathrm{val}_3(x) + \mathrm{val}_3(y)$.
3. For all $x \in A^*$, $0 \le \mathrm{val}_3(x) \le 3^{|x|} - 1$.

*Proof.* (1) Reading the base-$3$ digits of $\mathrm{val}_3(x)$ from least significant recovers the last letter via remainder $1$ or $2$ modulo $3$ (and stops iff the value is $0$). (2) Immediate induction on $|y|$: for $y = \varepsilon$, $3^0\mathrm{val}_3(x) + 0 = \mathrm{val}_3(x)$; for $y = y' a$ with digit $d_a \in \{1,2\}$, $\mathrm{val}_3(xy'a) = 3(3^{|y'|}\mathrm{val}_3(x)+\mathrm{val}_3(y')) + d_a = 3^{|y'a|}\mathrm{val}_3(x) + \mathrm{val}_3(y'a)$. (3) Since each digit is at most $2$, $\mathrm{val}_3(x) \le \sum_{j=0}^{|x|-1} 2 \cdot 3^j = 3^{|x|} - 1$ (and $0 \le 3^0 - 1 = 0$ for $x = \varepsilon$). $\square$

Let $\mathcal{P} = \{(u_1, v_1), \dots, (u_k, v_k)\}$ be any instance of PCP with $k \ge 1$ and $u_i, v_i \in A^+$ (deciding whether there exist $m \ge 1$ and $i_1, \dots, i_m \in \{1, \dots, k\}$ with $u_{i_1}\cdots u_{i_m} = v_{i_1}\cdots v_{i_m}$ is undecidable by Post 1946). Set
$$M = \max_{1 \le i \le k} \max(|u_i|, |v_i|) \ge 1, \qquad B = 9^M \ge 9.$$

Encode tile indices via the prefix-free code $c(i) = 1^i 0$ ($1 \le i \le k$), and define the regular language
$$L = \{c(i_1) c(i_2) \cdots c(i_m) : m \ge 1,\; i_1, \dots, i_m \in \{1, \dots, k\}\} \subseteq A^+.$$
Because every $0$ terminates a block of $1$'s of length $i \in \{1, \dots, k\}$, every $w \in L$ has a **unique** factorization $w = c(i_1)\cdots c(i_m)$. Define $U, V : A^* \to \mathbb{N}$ by
$$U(w) = \mathrm{val}_3(u_{i_1}\cdots u_{i_m}), \quad V(w) = \mathrm{val}_3(v_{i_1}\cdots v_{i_m}) \quad \text{for } w = c(i_1)\cdots c(i_m) \in L,$$
and $U(w) = V(w) = 0$ for $w \notin L$. Now define four series $g, s, t, f : A^* \to \mathbb{N}$:
- $g(w) = 2 B^{|w|+1}(\mathrm{rad}_2(w) + 1)$,
- $s(w) = 4\,U(w)\,V(w) + \mathbf{1}_L(w)$,
- $t(w) = 2\,U(w)^2 + 2\,V(w)^2 + \mathbf{1}_{L^c}(w)$,
- $f(\varepsilon) = 1$, and for all $w \in A^*$,
  $$f(w \cdot 0) = 1 + g(w) + s(w), \qquad f(w \cdot 1) = 1 + g(w) + t(w).$$

## 2. Proof that $f$ Is Effectively $\mathbb{N}$-Rational

We exhibit explicit finite-dimensional linear representations $(\lambda, \mu, \gamma)$ with entries purely in $\mathbb{N}$ (no negative coefficients, no subtractions). Recall that the class of $\mathbb{N}$-rational series is effectively closed under sum (block-diagonal direct sum) and right-concatenation by a single letter $b \in A$ (add one sink state $d$ with initial weight $0$, final weight $1$, transitions $M'(a) = \bigl(\begin{smallmatrix} M(a) & \mathbf{1}_{a=b}\gamma \\ 0 & 0 \end{smallmatrix}\bigr)$, computing $(h \cdot b)(w a) = h(w)$ if $a = b$ and $0$ otherwise, and $(h \cdot b)(\varepsilon) = 0$).

1. **Constant series $\mathbf{1}_{A^*}$** (dimension $1$): $\lambda = (1)$, $\mu(0) = \mu(1) = (1)$, $\gamma = (1)^T$.
2. **Series $g(w) = 2 B^{|w|+1}(\mathrm{rad}_2(w)+1)$** (dimension $2$):
   $$\lambda_g = (0, 2B), \quad \mu_g(0) = \begin{pmatrix} 2B & 0 \\ B & B \end{pmatrix}, \quad \mu_g(1) = \begin{pmatrix} 2B & 0 \\ 2B & B \end{pmatrix}, \quad \gamma_g = \begin{pmatrix} 1 \\ 1 \end{pmatrix}.$$
   By induction on $|w|$, $\lambda_g \mu_g(w) = \bigl(2 B^{|w|+1}\mathrm{rad}_2(w),\; 2 B^{|w|+1}\bigr)$: the base $w = \varepsilon$ gives $(0, 2B)$, and right-multiplying by $\mu_g(0)$ (resp. $\mu_g(1)$) yields $\bigl(2B^{|w|+2}(2\mathrm{rad}_2(w)+1), 2B^{|w|+2}\bigr)$ (resp. $\bigl(2B^{|w|+2}(2\mathrm{rad}_2(w)+2), 2B^{|w|+2}\bigr)$). Dotting with $\gamma_g$ gives $g(w)$.
3. **Series $s(w)$ and $t_L(w) = 2 U(w)^2 + 2 V(w)^2$** (dimension $6(k+2)$):
   Consider the deterministic finite automaton for $L$ on $k + 2$ states $\{q_{\mathrm{init}}, q_{\mathrm{acc}}, q_1, \dots, q_k\}$ with transitions:
   - on $1$: $q_{\mathrm{init}} \to q_1$, $q_{\mathrm{acc}} \to q_1$, and $q_r \to q_{r+1}$ for $1 \le r \le k - 1$;
   - on $0$: $q_i \to q_{\mathrm{acc}}$ for $1 \le i \le k$;
   - all other transitions absent.
   This DFA has a unique path from $q_{\mathrm{init}}$ to $q_{\mathrm{acc}}$ labeled $w$ when $w \in L$ (tracing $c(i_1)\cdots c(i_m)$), and no such path when $w \notin L$.

   Replace each DFA state by a $6$-dimensional block tracking $(u^2, v^2, uv, u, v, 1)$:
   - on every $1$-transition, put the $6\times 6$ identity matrix $I_6$;
   - on each $0$-transition $q_i \to q_{\mathrm{acc}}$ ($1 \le i \le k$), put the nonnegative integer matrix (with $a = 3^{|u_i|}$, $b = 3^{|v_i|}$, $c = \mathrm{val}_3(u_i)$, $d = \mathrm{val}_3(v_i)$):
     $$B_i = \begin{pmatrix} a^2 & 0 & 0 & 0 & 0 & 0 \\ 0 & b^2 & 0 & 0 & 0 & 0 \\ 0 & 0 & ab & 0 & 0 & 0 \\ 2ac & 0 & ad & a & 0 & 0 \\ 0 & 2bd & bc & 0 & b & 0 \\ c^2 & d^2 & cd & c & d & 1 \end{pmatrix}.$$
   By Lemma 1(2), for any $(u, v) \in \mathbb{N}^2$,
   $$(u^2, v^2, uv, u, v, 1)\, B_i = \bigl((au+c)^2,\; (bv+d)^2,\; (au+c)(bv+d),\; au+c,\; bv+d,\; 1\bigr).$$
   Setting $\lambda_6 = (0,0,0,0,0,1)$ at block $q_{\mathrm{init}}$ (and $0$ elsewhere), induction over the unique accepting path shows that for $w \in L$, block $q_{\mathrm{acc}}$ of $\lambda_6 \mu_6(w)$ equals $(U(w)^2, V(w)^2, U(w)V(w), U(w), V(w), 1)$, while for $w \notin L$, block $q_{\mathrm{acc}}$ equals $(0,0,0,0,0,0)$.
   - Taking $\gamma_s = (0,0,4,0,0,1)^T$ at block $q_{\mathrm{acc}}$ yields $s(w) = 4 U(w) V(w) + \mathbf{1}_L(w)$.
   - Taking $\gamma_{t_L} = (2,2,0,0,0,0)^T$ at block $q_{\mathrm{acc}}$ yields $t_L(w) = 2 U(w)^2 + 2 V(w)^2$.
4. **Characteristic series $\mathbf{1}_{L^c}(w)$** (dimension $k+3$): Complete the DFA above with one dead sink state $q_{\mathrm{dead}}$ (capturing all absent transitions and self-looping on $0, 1$), start at $q_{\mathrm{init}}$, and assign final weight $1$ to every state except $q_{\mathrm{acc}}$. Then $t = t_L + \mathbf{1}_{L^c}$ is effectively $\mathbb{N}$-rational.
5. **Combined series $f = \mathbf{1}_{A^*} + (g + s) \cdot 0 + (g + t) \cdot 1$**: Direct sum of the representations above yields an explicit computable $\mathbb{N}$-WFA of dimension $1 + (2 + 6(k+2) + 1) + (2 + 6(k+2) + (k+3) + 1) = 13k + 34$ (sharing $g$ and $\mu_6$ would lower this further to $7k + 20$; `verify.py` uses the unshared direct sum of dimension $13k + 34$ for simplicity).

*(Dimension check: for $k=2$, $13(2)+34 = 60$; for $k=3$, $13(3)+34 = 73$, matching `verify.py`.)*

## 3. Proof of Correctness

**Lemma 2 (Growth bound on $s$ and $t$).** For all $w \in A^*$, $0 \le s(w) \le 4 B^{|w|}$ and $0 \le t(w) \le 4 B^{|w|}$.

*Proof.* If $w \notin L$, then $s(w) = 0$ and $t(w) = 1 \le 4 \le 4 B^{|w|}$. If $w = c(i_1)\cdots c(i_m) \in L$, then $|w| = \sum_{r=1}^m (i_r + 1) \ge 2m > m$, so $|u_{i_1}\cdots u_{i_m}| \le mM \le M|w|$ and $|v_{i_1}\cdots v_{i_m}| \le M|w|$. Put $R = 3^{M|w|} \ge 1$, so $R^2 = 9^{M|w|} = B^{|w|}$. By Lemma 1(3), $0 \le U(w), V(w) \le R - 1$. Therefore:
$$s(w) = 4 U(w) V(w) + 1 \le 4(R - 1)^2 + 1 = 4 R^2 - (8R - 5) \le 4 R^2 = 4 B^{|w|},$$
$$t(w) = 2 U(w)^2 + 2 V(w)^2 \le 4(R - 1)^2 < 4 R^2 = 4 B^{|w|}. \quad \square$$

Since $(A^*, \prec)$ has order type $\omega$, $f$ is strictly (resp. weakly) increasing iff $f(x) < f(x^+)$ (resp. $f(x) \le f(x^+)$) holds for every consecutive pair $(x, x^+)$ in radix order. Every consecutive pair falls into one of three exhaustive cases:

1. **$(x, x^+) = (\varepsilon, 0)$:**
   $$f(0) - f(\varepsilon) = \bigl(1 + g(\varepsilon) + s(\varepsilon)\bigr) - 1 = 2B > 0.$$
2. **$(x, x^+) = (w \cdot 0, w \cdot 1)$ for $w \in A^*$:**
   $$f(w \cdot 1) - f(w \cdot 0) = t(w) - s(w) = \begin{cases} 1 & \text{if } w \notin L, \\ 2\bigl(U(w) - V(w)\bigr)^2 - 1 & \text{if } w \in L. \end{cases}$$
   For $w \in L$, by injectivity of $\mathrm{val}_3$ (Lemma 1(1)), $U(w) = V(w)$ iff $w$ encodes a solution of $\mathcal{P}$. Thus:
   - if $w$ is a solution of $\mathcal{P}$, $f(w \cdot 1) - f(w \cdot 0) = -1 < 0$;
   - otherwise, $|U(w) - V(w)| \ge 1$, so $f(w \cdot 1) - f(w \cdot 0) \ge 2 \cdot 1^2 - 1 = 1 > 0$.
3. **$(x, x^+) = (w \cdot 1, w' \cdot 0)$ where $w' = w^+$ is the immediate radix successor of $w$:**
   We have $\mathrm{rad}_2(w') = \mathrm{rad}_2(w) + 1$ and $|w'| \ge |w|$. Hence
   $$g(w') - g(w) = 2 B^{|w'|+1}(\mathrm{rad}_2(w)+2) - 2 B^{|w|+1}(\mathrm{rad}_2(w)+1) \ge 2 B^{|w|+1}.$$
   By Lemma 2 and $B \ge 9$, $s(w') \ge 0$ and $t(w) \le 4 B^{|w|}$, so
   $$f(w' \cdot 0) - f(w \cdot 1) = g(w') - g(w) + s(w') - t(w) \ge (2B - 4) B^{|w|} \ge 14 B^{|w|} > 0.$$

(Checking that $(w \cdot 1)^+ = w^+ \cdot 0$: if $w$ contains a $0$, $w^+$ replaces the rightmost $0$ by $1$ and all trailing $1$'s by $0$, matching $(w \cdot 1)^+$; if $w = 1^r$, then $w^+ = 0^{r+1}$ and $(1^{r+1})^+ = 0^{r+2} = w^+ \cdot 0$.)

Also $f(x) \ge 1$ for all $x \in A^*$, so $\mathrm{supp}(f) = A^*$. Consequently:
- If $\mathcal{P}$ has **no** solution, $f(x) < f(x^+)$ for all $x \in A^*$, so $f$ is strictly (and weakly) increasing on $A^* = \mathrm{supp}(f)$.
- If $\mathcal{P}$ **has** a solution encoded by $w^* \in L$, then $w^* 0 \prec w^* 1$ while $f(w^* 1) = f(w^* 0) - 1 < f(w^* 0)$, so $f$ is neither weakly nor strictly increasing.

Since PCP over $A^+$ is undecidable, deciding whether an $\mathbb{N}$-rational series is monotone increasing (weakly or strictly) is undecidable (and in fact $\Pi^0_1$-complete, as non-monotonicity is semi-decidable by enumerating pairs $x \prec y$). This refutes Conjecture 7 of `arXiv:1108.5711v1`. $\square$

## 4. Independent Verification Receipt

`verify.py` (pure Python stdlib, zero floats, zero `/`, `//`, `%`, `**`, `<<`, `>>`, `&`, `|`, `^`, `~`, AST self-audited) constructs the exact nonnegative integer matrix representations $(\lambda_f, \mu_f, \gamma_f)$ and verifies nonnegativity, exact closed forms of $g, s, t, f$, growth bounds, support completeness, and all consecutive radix-order inequalities up to length $6$ ($127$ words) on:
- `YES_k2`: $u=(0,01), v=(00,1)$ (dim $60$, unique drop at $w^*=10110$ giving $f(w^*1)=f(w^*0)-1$);
- `NO_k2`: $u=(0,10), v=(1,01)$ (dim $60$, $0$ drops, strictly increasing);
- `YES_k3`: $u=(1,01,10), v=(10,1,01)$ (dim $73$, unique drop at $w^*=10110$).
