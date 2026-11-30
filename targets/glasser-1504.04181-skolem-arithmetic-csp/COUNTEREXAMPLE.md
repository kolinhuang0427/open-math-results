# Counterexample to Conjecture 1 of Glaßer, Jonsson & Martin (2015/2017)

**Target:** `glasser-1504.04181-skolem-arithmetic-csp`  
**Result:** **Conjecture 1 (`arXiv:1504.04181v1`, §6, `L942–945`) is FALSE (unless $\mathsf{P} = \mathsf{NP}$).**

---

## 1. Verbatim Target Statement (`arXiv:1504.04181v1`, `main.tex` `L904`, `L942–945`)

From `tools/.arxiv_cache/eprint/1504.04181/main.tex`:
- **Minimal exponent and basis (`L904`):**
  > *"For $x \in \mathbb{N}\setminus\{0,1\}$, define its minimal exponent, $\minexp(x)$, to be the smallest $j$ such that $x$ has a factor of $p^j$, for some prime $p$, but not a factor of $p^{j+1}$. ... For a set $U \subseteq \mathbb{N}\setminus\{0,1\}$, define its basis, $\mathrm{basis}(U)$ to be the set $\{\minexp(x) : x \in U\}$."*
- **Conjecture 1 (`L942–945`):**
  > **Conjecture 1:** *"Let $U \subseteq \mathbb{N}\setminus\{0,1\}$ be fo-definable in $(\mathbb{N};\times)$, such that $\mathrm{basis}(U)$ is not finite. Then $\mathrm{CSP}(\mathbb{N};\times,U)$ is in $\mathrm{P}$."*

Here $\mathbb{N} = \{0, 1, 2, \dots\}$ (`L144`, `L161`, `L676–742`) and $\times$ is the ternary multiplication relation $\{(a,b,c) \in \mathbb{N}^3 : a \cdot b = c\}$ (`L662`).

**Primary-Source & Journal-Version Disclosure (`notes/scout-5-prior-art.md`):** This refutation targets `arXiv:1504.04181v1` (the sole arXiv version, 2015-04-16), which contains `Conjecture 1` verbatim. In the 10-page *CiE 2016* conference abstract (`10.1007/978-3-319-40189-8_33`), `min-exp(x)`, `basis(U)`, and `Theorem 6` match verbatim while §5 was condensed under page limits without stating `Conjecture 1`. The 2017 journal version (*Theoret. Comput. Sci.* **703**:18–36, `DOI:10.1016/j.tcs.2017.08.025`, PII `S0304397517306485`) could not be directly inspected here because Durham/Lund repository endpoints presented Cloudflare challenges and the Elsevier TDM API returned `400`/`429` (logged transparently without bypassing).

---

## 2. Explicit Counterexample $U_4'$ (and Powerful-Only Variant $U_{\mathrm{sq}}$)

Define:
$$U_4' := \{\, p \cdot q : p \neq q \text{ primes} \,\} \;\cup\; \{\, p^{2k+1} : p \text{ prime},\; k \ge 0 \,\} \;\subseteq\; \mathbb{N}\setminus\{0,1\}.$$

*(Variant without degree-1 factors: $U_{\mathrm{sq}} := \{ p^2 q^2 : p \neq q \text{ primes} \} \cup \{ p^{4k+2} : p \text{ prime},\; k \ge 0 \}$, which satisfies the exact same proof with one extra squaring step $p_0 \times p_0 = w_0$.)*

### Claim 1 ($U_4'$ is FO-definable in $(\mathbb{N}; \times)$ and lies in $\mathbb{N}\setminus\{0,1\}$)
In first-order logic with equality over $(\mathbb{N}; \times)$:
$$\begin{aligned}
\mathrm{Zero}(z) &\equiv \forall y \, (z \times y = z), \\
\mathrm{One}(e) &\equiv \forall y \, (e \times y = y), \\
\mathrm{Div}(a,b) &\equiv \exists c \, (a \times c = b), \\
\mathrm{Prime}(p) &\equiv \neg\mathrm{Zero}(p) \land \neg\mathrm{One}(p) \land \forall a \forall b \, \bigl((a \times b = p) \to (\mathrm{One}(a) \lor \mathrm{One}(b))\bigr), \\
\mathrm{PrimePow}(x) &\equiv \neg\mathrm{Zero}(x) \land \neg\mathrm{One}(x) \land \exists p \, \Bigl(\mathrm{Prime}(p) \land \forall r \, \bigl((\mathrm{Prime}(r) \land \mathrm{Div}(r,x)) \to r = p\bigr)\Bigr), \\
\mathrm{NonSquare}(x) &\equiv \neg\exists y \, (y \times y = x), \\
\mathrm{TwoDistinctPrimes}(x) &\equiv \exists p \exists q \, \bigl(\mathrm{Prime}(p) \land \mathrm{Prime}(q) \land \neg(p = q) \land p \times q = x\bigr), \\
U_4'(x) &\equiv \mathrm{TwoDistinctPrimes}(x) \lor \bigl(\mathrm{PrimePow}(x) \land \mathrm{NonSquare}(x)\bigr).
\end{aligned}$$

*Verification of domain & edge cases ($0, 1 \in \mathbb{N}$):*
- $\mathrm{Zero}(z) \iff z=0$ (since $0 \cdot y = 0$ for all $y \in \mathbb{N}$, whereas any $z \ge 1$ fails $z \cdot 0 = z$).
- $\mathrm{One}(e) \iff e=1$ (since $1 \cdot y = y$ for all $y \in \mathbb{N}$, whereas taking $y=1$ gives $e \cdot 1 = e \neq 1$ for every $e \in \mathbb{N}\setminus\{1\}$).
- For $p \ge 2$, any $a, b \in \mathbb{N}$ with $a \cdot b = p$ satisfy $a, b \ge 1$, so $\mathrm{Prime}(p)$ holds iff $p$ is prime.
- For $x \ge 2$, $x$ has at least one prime divisor, and $\forall r \, (\mathrm{Prime}(r) \land \mathrm{Div}(r,x) \to r = p)$ holds iff $x = p^m$ ($m \ge 1$). For $x = p^m$, $y^2 = p^m$ ($y \in \mathbb{N}$) holds iff $m$ is even, so $\mathrm{PrimePow}(x) \land \mathrm{NonSquare}(x)$ characterizes $\{p^{2k+1} : p \text{ prime}, k \ge 0\}$.
- Finally, every $x \in U_4'$ satisfies either $x = pq \ge 6$ or $x = p^{2k+1} \ge 2$, so $0, 1 \notin U_4'$ and $U_4' \subseteq \mathbb{N}\setminus\{0,1\}$.

*(For $U_{\mathrm{sq}}$, replace $\mathrm{TwoDistinctPrimes}$ by $\exists p \exists q \exists p_2 \exists q_2 \, (\mathrm{Prime}(p) \land \mathrm{Prime}(q) \land p \neq q \land p \times p = p_2 \land q \times q = q_2 \land p_2 \times q_2 = x)$ and $\mathrm{PrimePow}(x) \land \mathrm{NonSquare}(x)$ by $\exists p \exists y \exists y_2 \exists y_4 \exists p_2 \, (\mathrm{Prime}(p) \land \forall r \, ((\mathrm{Prime}(r) \land \mathrm{Div}(r,x)) \to r = p) \land \neg\mathrm{Zero}(x) \land \neg\mathrm{One}(x) \land p \times p = p_2 \land y \times y = y_2 \land y_2 \times y_2 = y_4 \land p_2 \times y_4 = x)$, noting $\neg\mathrm{Zero}(x)$ rules out $y=0$ so $y=p^k, k \ge 0$.)*

### Claim 2 ($\mathrm{basis}(U_4')$ is infinite)
For every integer $k \ge 0$, $x_k := 2^{2k+1} \in U_4'$. Its unique prime divisor is $p = 2$, which satisfies $2^{2k+1} \mid x_k$ and $2^{2k+2} \nmid x_k$, while for every $1 \le j \le 2k$ we have $2^{j+1} \mid x_k$. Hence $\minexp(2^{2k+1}) = 2k+1$, and
$$\mathrm{basis}(U_4') = \{2k+1 : k \in \mathbb{N}\} = \{1, 3, 5, 7, \dots\}$$
is infinite. (Likewise $\mathrm{basis}(U_{\mathrm{sq}}) = \{4k+2 : k \in \mathbb{N}\}$ is infinite.)

### Claim 3 (The primes $\mathbb{P}$ are pp-definable in $(\mathbb{N}; \times, U_4')$)
Define the primitive positive formula:
$$\xi(u) := \exists v \exists z \, \bigl(U_4'(u) \land U_4'(v) \land U_4'(z) \land u \times v = z\bigr).$$
Then for all $u \in \mathbb{N}$, $(\mathbb{N}; \times, U_4') \models \xi(u) \iff u \in \mathbb{P}$ (where $\mathbb{P}$ is the set of primes).

*Proof.*
- ($\Leftarrow$) If $u = p \in \mathbb{P}$, choose any prime $q \neq p$; then $v := q \in U_4'$, $z := pq \in U_4'$, and $u \cdot v = z$.
- ($\Rightarrow$) Suppose $u, v, z \in U_4'$ satisfy $u \cdot v = z$. Every element of $U_4'$ is $\ge 2$ and has either $1$ or $2$ distinct prime divisors.
  - Suppose $z$ has $1$ distinct prime divisor, say $z = p^{2k+1}$. Since $u \mid z$, $v \mid z$, and $u, v \ge 2$, both $u$ and $v$ must be powers of the same prime $p$ inside $U_4'$, hence $u = p^{2a+1}$ and $v = p^{2b+1}$ for some $a, b \ge 0$. Then $z = u \cdot v = p^{2(a+b+1)}$ has even exponent $\ge 2$, contradicting $z \in U_4'$.
  - Therefore $z$ has $2$ distinct prime divisors, so $z = p q$ for some distinct primes $p \neq q$. Since $u \cdot v = p q$ and $u, v \ge 2$, the unique prime factorization of $pq$ forces $\{u, v\} = \{p, q\}$. Thus $u \in \mathbb{P}$. $\square$

---

## 3. $\mathsf{NP}$-Completeness of $\mathrm{CSP}(\mathbb{N}; \times, U_4')$

**Theorem.** $\mathrm{CSP}(\mathbb{N}; \times, U_4')$ is $\mathsf{NP}$-complete.

*Proof.*
1. **$\mathsf{NP}$ membership:** Follows from `Proposition prop:in-NP` (`main.tex` `L664–670`) because $U_4'$ is FO-definable in $(\mathbb{N}; \times)$ and the existential theory of Skolem Arithmetic is in $\mathsf{NP}$ (Grädel 1989).
2. **$\mathsf{NP}$-hardness (direct polynomial-time many-one reduction from Positive 1-in-3-SAT):**
   Recall that **Positive 1-in-3-SAT** (monotone 3-CNF where each clause $(x_{i_c}, x_{j_c}, x_{k_c})$ requires exactly one true literal out of three, i.e., relation $\{(1,0,0),(0,1,0),(0,0,1)\}$) is $\mathsf{NP}$-complete by Schaefer's dichotomy theorem (1978).

   Given a Positive 1-in-3-SAT instance $\Phi$ with Boolean variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$ where $C_c = (x_{i_c}, x_{j_c}, x_{k_c})$, construct in linear time the $\mathrm{CSP}(\mathbb{N}; \times, U_4')$ instance $\psi_\Phi$ over variables
   $$V = \{p_0, v_0, z_0\} \cup \{x_1, \dots, x_n\} \cup \{\bar{x}_1, \dots, \bar{x}_n\} \cup \{t_1, \dots, t_m\}$$
   consisting of the conjunction of atoms:
   - $U_4'(p_0) \land U_4'(v_0) \land U_4'(z_0) \land (p_0 \times v_0 = z_0)$,
   - for each $i \in \{1, \dots, n\}$: $x_i \times \bar{x}_i = p_0$,
   - for each $c \in \{1, \dots, m\}$: $(x_{i_c} \times x_{j_c} = t_c) \land (t_c \times x_{k_c} = p_0)$.

   - **Completeness ($\Phi$ satisfiable $\implies \psi_\Phi$ satisfiable):** Let $\tau: \{1,\dots,n\} \to \{0,1\}$ satisfy $\Phi$. Define $s: V \to \mathbb{N}$ by
     $$s(p_0) = 2,\quad s(v_0) = 3,\quad s(z_0) = 6,$$
     $$s(x_i) = \begin{cases} 2 & \text{if } \tau(i) = 1,\\ 1 & \text{if } \tau(i) = 0,\end{cases} \qquad s(\bar{x}_i) = \begin{cases} 1 & \text{if } \tau(i) = 1,\\ 2 & \text{if } \tau(i) = 0,\end{cases}$$
     and $s(t_c) = s(x_{i_c}) \cdot s(x_{j_c})$. Clearly $2, 3, 6 \in U_4'$ with $2 \cdot 3 = 6$, $s(x_i) s(\bar{x}_i) = 2 = s(p_0)$, and for each clause $c$, since $\tau(i_c) + \tau(j_c) + \tau(k_c) = 1$, we have $s(t_c) s(x_{k_c}) = 2^{\tau(i_c)+\tau(j_c)+\tau(k_c)} = 2 = s(p_0)$.
   - **Soundness ($\psi_\Phi$ satisfiable over $\mathbb{N}$ $\implies \Phi$ satisfiable):** Suppose $s: V \to \mathbb{N}$ satisfies $\psi_\Phi$.
     - By Claim 3, $U_4'(s(p_0)) \land U_4'(s(v_0)) \land U_4'(s(z_0)) \land (s(p_0) s(v_0) = s(z_0))$ implies that $p := s(p_0)$ is prime (in particular $p \ge 2$).
     - For every $i \in \{1, \dots, n\}$, $s(x_i) \cdot s(\bar{x}_i) = p$. Since $p \neq 0$, neither $s(x_i)$ nor $s(\bar{x}_i)$ can be $0$; since $p$ is prime, the only divisors of $p$ in $\mathbb{N}^+$ are $1$ and $p$, so $s(x_i) \in \{1, p\}$.
     - Define $\tau(i) := 1$ if $s(x_i) = p$, and $\tau(i) := 0$ if $s(x_i) = 1$.
     - For every clause $c \in \{1, \dots, m\}$, $s(x_{i_c}) s(x_{j_c}) s(x_{k_c}) = s(t_c) s(x_{k_c}) = s(p_0) = p$. Because each factor lies in $\{1, p\}$ and $p$ is prime, $s(x_{i_c}) s(x_{j_c}) s(x_{k_c}) = p^{\tau(i_c)+\tau(j_c)+\tau(k_c)} = p^1$, which forces $\tau(i_c) + \tau(j_c) + \tau(k_c) = 1$ (including when indices repeat inside $C_c$). Thus $\tau$ satisfies $\Phi$. $\square$

*(Remark: This yields a contradiction to Conjecture 1 under $\mathsf{P} \neq \mathsf{NP}$. The same proof shows $\mathrm{CSP}(\mathbb{N}; \times, U_{\mathrm{sq}})$ is $\mathsf{NP}$-complete by replacing the first block with $p_0 \times p_0 = w_0 \land U_{\mathrm{sq}}(w_0) \land U_{\mathrm{sq}}(v_0) \land U_{\mathrm{sq}}(z_0) \land (w_0 \times v_0 = z_0)$, which forces $s(w_0) = p^2$ and hence $s(p_0) = p$ prime.)*

---

## 4. Exact Verification Receipt (`verify.py`)

`.venv/bin/python targets/glasser-1504.04181-skolem-arithmetic-csp/verify.py` prints `PASS` (exit `0`) across all 5 suites:
- **Suite 0:** AST purity check (`0` floats, `0` `/` divisions, `0` `random` imports).
- **Suite 1:** Exact FO formula evaluation on $\{0,\dots,60\}$ for $U_4'$ and $\{0,\dots,100\}$ for $U_{\mathrm{sq}}$ matching the prime-factorization sets on every element (including $0, 1$).
- **Suite 2:** Direct $\minexp$ verification hitting $2k+1$ for $k=0..30$ (and $4k+2$ for $U_{\mathrm{sq}}$) and confirming $\{m, m^2\} \nsubseteq U_4', U_{\mathrm{sq}}$ for all $m \in [2, 500]$.
- **Suite 3:** Exhaustive factorization check up to $N = 20000$ confirming $U_4'(u) \land U_4'(v) \land U_4'(z) \land uv = z \implies u \in \mathbb{P}$ (and $u = p^2$ for $U_{\mathrm{sq}}$).
- **Suite 4:** Full exhaustive assignment enumeration over $\{0, \dots, 10\}$ (explicitly testing $0, 1$, primes, composites) on SAT and UNSAT Positive 1-in-3-SAT reductions, verifying completeness, soundness, and atom counts ($4 + n + 2m$).
