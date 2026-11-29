# Proof: Refutation of $\Sigma_2^p$-Completeness Universality and Verifier-Independence for $\mathrm{Invs}_{V,q}$ (`arXiv:cs/0410023v1`, §5)

## Preliminaries and Notation

Let $\Sigma = \{0, 1\}$. Following Definitions 2.3 and 2.5 and §2 (p. 3, p. 5) of Hemaspaandra–Hemaspaandra–Hempel (`arXiv:cs/0410023v1`), we work with a nice (polynomial-time computable and invertible) circuit encoding $c \mapsto c'$ where the input arity $q(m)$ of $c'$ is polynomial-time recoverable from $c$ and satisfies $q(m) \le |c|$ (at minimum $q(m) \le \mathrm{poly}(|c|)$, which is already required on p. 5 for $\mathrm{Invs}_{V,q} \in \Sigma_2^p$ and Proposition 2.7 $\mathrm{Invs}_{V,q} \in \mathrm{coNP}$). Because $q : \mathbb{N} \to \mathbb{N}$ is strictly monotonic ($q(n+1) > q(n)$), $q(m) \ge m$ for all $m \in \mathbb{N}$, so the unique $m \in \mathbb{N}$ (if any) with input arity $q(m)$ can be checked and found in deterministic $\mathrm{poly}(|c|)$ time by testing $q(0), q(1), \dots, q(|c|)$ (for general nice encodings where input-count $r \le \mathrm{poly}(|c|)$, testing $m \le r$).

For any string $x \in \Sigma^m$ and standard verifier $(V, q)$, write
$$\mathrm{Cert}_{V,q}(x) := \{w \in \Sigma^{q(m)} \mid V(x, w) = 1\}.$$
Note that $x \notin L(V, q) \implies \mathrm{Cert}_{V,q}(x) = \emptyset$. Thus
$$c \in \mathrm{Invs}_{V,q} \iff c \text{ encodes a valid } q(m)\text{-input circuit } c' \text{ and } \exists x \in \Sigma^m\;\big(\mathrm{Cert}_{V,q}(x) = L(c') \cap \Sigma^{q(m)}\big).$$
Let $L_{\mathrm{UNSAT}}(c) := (\forall y \in \Sigma^{q(m)})\,[c'(y) = 0]$ (for valid $q(m)$-input circuit encodings $c$), which is unconditionally in $\mathrm{coNP}$.

---

## 1. Theorem 1: Counterexamples to Universal $\Sigma_2^p$-Completeness

### Theorem 1A ($\mathrm{P}$-Printable Sparse NP Sets, Including $A = 0^*$)
*Let $A \in \mathrm{NP}$ be any infinite $\mathrm{P}$-printable sparse set (meaning there is a polynomial $p$ and a $\mathrm{FP}$ function $E_A(1^m)$ outputting $A^{=m}$ with $|A^{=m}| \le p(m)$ for all $m \in \mathbb{N}$; in particular, $A = 0^*$). Then for **every** standard verifier $(V, q)$ for $A$,*
$$\mathrm{Invs}_{V,q} \in \mathrm{coNP}.$$
*Consequently, $\mathrm{Invs}_{V,q}$ cannot be $\le_m^p$-complete (or $\le_m^p$-hard) for $\Sigma_2^p$ unless $\mathrm{coNP} = \Sigma_2^p$ (equivalently $\mathrm{PH} = \mathrm{NP} = \mathrm{coNP}$).*

*Proof.* Given input $c$, first verify in deterministic polynomial time that $c$ encodes a circuit $c'$ on $r$ inputs and that $r = q(m)$ for some $m \in \mathbb{N}$ (reject immediately if not). Compute $A^{=m} = E_A(1^m) = \{x_1, \dots, x_s\}$ in $\mathrm{poly}(m) \le \mathrm{poly}(|c|)$ time (where $s \le p(m)$). Note that $\Sigma^m \setminus A^{=m} \neq \emptyset$ if and only if $s < 2^m$, which is decidable in $\mathrm{poly}(m)$ time (comparing the integer $s$ with $2^m$, or simply checking $s < 2^m$ directly for small $m$ where $2^m \le p(m)$ and automatically true for $m$ with $p(m) < 2^m$).

Because $(V, q)$ is a standard verifier for $A$, every $x \in \Sigma^m \setminus A^{=m}$ has $\mathrm{Cert}_{V,q}(x) = \emptyset$. Therefore, $c \in \mathrm{Invs}_{V,q}$ if and only if either:
1. $s < 2^m$ **and** $\forall y \in \Sigma^{q(m)}\; [c'(y) = 0]$, **or**
2. there exists $j \in \{1, \dots, s\}$ such that $\forall y \in \Sigma^{q(m)}\; [c'(y) = V(x_j, y)]$.

For each fixed $j \in \{1, \dots, s\}$, the predicate $\forall y \in \Sigma^{q(m)}\; [c'(y) = V(x_j, y)]$ is in $\mathrm{coNP}$ (since $V$ and $c'$ run in $\mathrm{poly}(|c|)$ time). Since $s \le p(m) = \mathrm{poly}(|c|)$ and $\mathrm{coNP}$ is closed under bounded polynomial-size disjunctions ($\mathrm{OR}$ of $\mathrm{poly}(|c|)$ $\mathrm{coNP}$ predicates is in $\mathrm{coNP}$ by universally quantifying the $s+1$ witness strings $(y_0, y_1, \dots, y_s) \in (\Sigma^{q(m)})^{s+1}$ and checking that at least one disjunct holds), we conclude $\mathrm{Invs}_{V,q} \in \mathrm{coNP}$.

In particular, for $A = 0^*$, we have $E_{0^*}(1^m) = \{0^m\}$ ($s = 1$, with $1 < 2^m$ iff $m \ge 1$). If $\mathrm{Invs}_{V,q}$ were $\le_m^p$-hard for $\Sigma_2^p$, then $\Sigma_2^p \subseteq \mathrm{coNP}$, forcing $\Sigma_2^p = \Pi_2^p = \mathrm{NP} = \mathrm{coNP} = \mathrm{PH}$. $\square$

---

### Theorem 1B (Arbitrary Infinite Tally NP Sets $T \subseteq 0^*$)
*Let $T \subseteq 0^*$ be **any** infinite tally set in $\mathrm{NP}$ (not assumed to be in $\mathrm{P}$), and let $(V, q)$ be **any** standard verifier for $T$. Then*
$$\mathrm{Invs}_{V,q} \in \mathrm{coBH}_3(\mathrm{NP}) \subseteq \mathrm{BH}_4(\mathrm{NP}) \subseteq \Delta_2^p.$$
*Consequently, $\mathrm{Invs}_{V,q}$ cannot be $\le_m^p$-hard for $\Sigma_2^p$ unless $\Sigma_2^p = \mathrm{coBH}_3(\mathrm{NP}) \subseteq \Delta_2^p$ (collapsing $\mathrm{PH}$ to $\Delta_2^p$).*

*Proof.* Since $T \subseteq 0^*$, for every $m \ge 1$ we have $2^m \ge 2 > 1 = |\{0^m\}|$, so $\Sigma^m \setminus T^{=m} \supseteq \Sigma^m \setminus \{0^m\} \neq \emptyset$ unconditionally; at $m = 0$, $\Sigma^0 \setminus T^{=0} \neq \emptyset$ holds if and only if $\varepsilon \notin T$ (a fixed single bit $b_0 := \mathbf{1}[\varepsilon \notin T] \in \{0, 1\}$ hardwired into the verifier). Define the three $\mathrm{NP}$ languages $X_1, X_2, X_3$ on input $c$:
- $X_1 := \{c : c \text{ is not a valid } q(m)\text{-input circuit}\} \cup \{c : c \text{ is a valid } q(m)\text{-input circuit with } (m = 0 \land b_0 = 0)\} \cup \{c : c \text{ is a valid } q(m)\text{-input circuit and } \exists y \in \Sigma^{q(m)}\; c'(y) = 1\} \in \mathrm{NP}$.
  (So $\overline{X_1}$ is precisely the set of valid $q(m)$-input circuits $c$ with ($m \ge 1$ or $b_0 = 1$) and $c' \equiv 0$, i.e., those realized by some $x \in \Sigma^m \setminus \{0^m\}$, or by $\varepsilon$ if $m=0$ and $\varepsilon \notin T$.)
- $X_2 := \{c : c \text{ is a valid } q(m)\text{-input circuit and } 0^m \in T\} \in \mathrm{NP}$ (since $T \in \mathrm{NP}$ and $m \le |c|$).
- $X_3 := \{c : c \text{ is a valid } q(m)\text{-input circuit and } \exists y \in \Sigma^{q(m)}\; [c'(y) \neq V(0^m, y)]\} \in \mathrm{NP}$.

Verify exact equality $\mathrm{Invs}_{V,q} = \overline{X_1 \setminus (X_2 \setminus X_3)}$:
- If $c$ is not a valid $q(m)$-input circuit encoding, then $c \in X_1$ and $c \notin X_2$, so $c \in X_1 \setminus (X_2 \setminus X_3)$ and thus $c \notin \overline{X_1 \setminus (X_2 \setminus X_3)}$.
- If $c$ is a valid $q(m)$-input circuit encoding, then
  $$c \in \overline{X_1 \setminus (X_2 \setminus X_3)} \iff (c \notin X_1) \;\lor\; (c \in X_2 \land c \notin X_3).$$
  The first disjunct holds iff $\Sigma^m \setminus T^{=m} \neq \emptyset$ and $L(c') \cap \Sigma^{q(m)} = \emptyset = \mathrm{Cert}_{V,q}(x)$ for some $x \in \Sigma^m \setminus T^{=m}$; the second disjunct holds iff $0^m \in T$ and $L(c') \cap \Sigma^{q(m)} = \mathrm{Cert}_{V,q}(0^m)$. Since $T^{=m} \subseteq \{0^m\}$, these two cases exhaust $\exists x \in \Sigma^m\; [L(c') \cap \Sigma^{q(m)} = \mathrm{Cert}_{V,q}(x)]$.

By definition of the Boolean hierarchy (`[CGH+88]`), $X_1 \setminus (X_2 \setminus X_3) \in \mathrm{BH}_3(\mathrm{NP})$, so its complement satisfies $\mathrm{Invs}_{V,q} \in \mathrm{coBH}_3(\mathrm{NP}) \subseteq \mathrm{BH}_4(\mathrm{NP}) \subseteq \Delta_2^p$. If $\mathrm{Invs}_{V,q}$ were $\le_m^p$-hard for $\Sigma_2^p$, then $\Sigma_2^p \subseteq \Delta_2^p$, collapsing $\mathrm{PH}$ to $\Delta_2^p$. $\square$

---

## 2. Theorem 2: Non-Independence of the Verifier for Infinite NP Sets

### Theorem 2A (Explicit Separation on $A = \Sigma^*$)
*The infinite NP set $A = \Sigma^*$ admits both:*
1. *a standard verifier $(V_0, q_0)$ with $q_0(n) = n^2$ (or $q_0(n) = n^2 + 1$) such that $\mathrm{Invs}_{V_0, q_0}$ is $\le_m^p$-complete for $\mathrm{coNP}$, and*
2. *a standard verifier $(V_1, q_1)$ with $q_1(n) = n + 1$ such that $\mathrm{Invs}_{V_1, q_1}$ is $\le_m^p$-complete for $\Sigma_2^p$.*

*Consequently, for $A = \Sigma^*$ (and similarly for $A = 0\Sigma^*$), the complexity of $\mathrm{Invs}_{V,q}$ depends strictly on the verifier $(V, q)$ whenever $\mathrm{coNP} \neq \Sigma_2^p$ (equivalently $\mathrm{PH} \neq \mathrm{NP}$).*

*Proof.*
**(1) $\mathrm{coNP}$-complete verifier $(V_0, q_0)$:** Let $q_0(n) = n^2 + 1$ (strictly monotonic on $\mathbb{N}$: $q_0(n+1) - q_0(n) = 2n + 1 > 0$) and define $V_0(x, y) = 1 \iff |y| = |x|^2 + 1$. Clearly $(V_0, q_0)$ is a standard verifier for $\Sigma^*$. For every $m \in \mathbb{N}$ and every $x \in \Sigma^m$, $\mathrm{Cert}_{V_0, q_0}(x) = \Sigma^{m^2 + 1}$. Hence $c \in \mathrm{Invs}_{V_0, q_0}$ iff $c$ encodes a valid $(m^2 + 1)$-input circuit $c'$ with $\forall y \in \Sigma^{m^2 + 1}\; [c'(y) = 1]$, which lies in $\mathrm{coNP}$. Since $q_0(n) = n^2 + 1$ is superlinear (nonmiserly), Theorem 3.2 of `arXiv:cs/0410023v1` gives $\mathrm{coNP}$-hardness, so $\mathrm{Invs}_{V_0, q_0}$ is $\le_m^p$-complete for $\mathrm{coNP}$. (Notice $q_0(n) = n^2$ is likewise strictly monotonic on $\mathbb{N}$, since $n^2 < (n+1)^2$ for all $n \ge 0$, so $q_0(n) = n^2$ gives the same result.)

**(2) $\Sigma_2^p$-complete verifier $(V_1, q_1)$:** Using the standard $\Sigma_2^p$-complete language $\exists\forall\mathrm{3SAT}$ (`[Wra76]`, `arXiv:cs/0410023v1` p. 8), let $\mathrm{encode}(F)$ be a polynomial-time computable and invertible binary encoding of 3-DNF formulas $F$ with $2n$ variables $(x_1, \dots, x_n, y_1, \dots, y_n)$ and $\mathrm{double}(a_1 \dots a_k) = a_1 a_1 \dots a_k a_k$. Set $q_1(m) = m + 1$ (strictly monotonic, integer-coefficient) and define $V_1 : \Sigma^* \times \Sigma^* \to \{0, 1\}$ by $V_1(u, v) = 1$ iff $|v| = |u| + 1$ and **either**:
- **(a)** $v = 0^{|u|+1}$, **or**
- **(b)** $v = 1w$ where there exist $n \in \mathbb{N}$, a 3-DNF formula $F$ in $2n$ variables, and $\alpha, \beta \in \{0, 1\}^n$ such that $u = \mathrm{encode}(F)\,01\,\mathrm{double}(\alpha)$, $w = \mathrm{encode}(F)\,01\,\mathrm{double}(\beta)$, and $F(\alpha, \beta) = 1$.

Check $(V_1, q_1)$ is a standard verifier for $\Sigma^*$: $V_1$ is deterministic polynomial-time computable (since $\mathrm{encode}$ is $\mathrm{FP}$-invertible and `01` marks the unique boundary before $\mathrm{double}(\cdot) \in \{00, 11\}^*$), $V_1(u, v) = 1 \implies |v| = q_1(|u|)$, and $\forall u \in \Sigma^*\; V_1(u, 0^{|u|+1}) = 1 \implies L(V_1, q_1) = \Sigma^*$.

Upper bound $\mathrm{Invs}_{V_1, q_1} \in \Sigma_2^p$ holds for all standard verifiers (`arXiv:cs/0410023v1`, p. 5). For hardness, reduce $\exists\forall\mathrm{3SAT} \le_m^p \mathrm{Invs}_{V_1, q_1}$:
- If $F$ is a well-formed 3-DNF in $2n$ variables, let $m = |\mathrm{encode}(F)| + 2 + 2n$ and output the encoding $c_F$ of a circuit on $q_1(m) = m + 1$ inputs accepting precisely $\{0^{m+1}\} \cup \{1\,\mathrm{encode}(F)\,01\,\mathrm{double}(\beta) : \beta \in \{0,1\}^n\}$.
- Otherwise, output the encoding $c_{\mathrm{bad}}$ of the $1$-input ($q_1(0) = 1$) circuit accepting only $\{1\}$ (since $\Sigma^0 = \{\varepsilon\}$ has $\mathrm{Cert}_{V_1, q_1}(\varepsilon) = \{0\} \neq \{1\}$, we have $c_{\mathrm{bad}} \notin \mathrm{Invs}_{V_1, q_1}$).

For well-formed $F$:
- $(\Rightarrow)$ If $F \in \exists\forall\mathrm{3SAT}$, choose $\alpha \in \{0,1\}^n$ such that $\forall \beta \in \{0,1\}^n,\; F(\alpha, \beta) = 1$, and set $u = \mathrm{encode}(F)\,01\,\mathrm{double}(\alpha) \in \Sigma^m$. Then $\mathrm{Cert}_{V_1, q_1}(u) = \{0^{m+1}\} \cup \{1\,\mathrm{encode}(F)\,01\,\mathrm{double}(\beta) : \beta \in \{0,1\}^n\} = L(c_F) \cap \Sigma^{m+1}$, so $c_F \in \mathrm{Invs}_{V_1, q_1}$.
- $(\Leftarrow)$ If $c_F \in \mathrm{Invs}_{V_1, q_1}$, then some $u \in \Sigma^m$ has $\mathrm{Cert}_{V_1, q_1}(u) = L(c_F) \cap \Sigma^{m+1}$. In particular, $V_1(u, 1\,\mathrm{encode}(F)\,01\,\mathrm{double}(0^n)) = 1$, which forces Case (b) to hold for $u$, so $u = \mathrm{encode}(F)\,01\,\mathrm{double}(\alpha)$ for a unique $\alpha \in \{0,1\}^n$. Then for every $\beta \in \{0,1\}^n$, $c_F(1\,\mathrm{encode}(F)\,01\,\mathrm{double}(\beta)) = 1$ forces $V_1(u, 1\,\mathrm{encode}(F)\,01\,\mathrm{double}(\beta)) = 1$, hence $F(\alpha, \beta) = 1$. Thus $F \in \exists\forall\mathrm{3SAT}$.

Hence $\mathrm{Invs}_{V_1, q_1}$ is $\le_m^p$-complete for $\Sigma_2^p$. $\square$

---

### Theorem 2B (Generalization to $\mathrm{P}$-Embeddable NP Sets)
*Let $A \in \mathrm{NP}$ with standard verifier $(R, p)$ admit a polynomial-time length-respecting injective embedding $\iota : \Sigma^* \to A$ satisfying $|\iota(s)| = \ell(|s|)$ for some strictly monotonic integer-coefficient polynomial $\ell : \mathbb{N} \to \mathbb{N}$, such that both $\iota(\Sigma^*) \in \mathrm{P}$ and $\iota^{-1} : \iota(\Sigma^*) \to \Sigma^*$ are polynomial-time computable (for example, $A = \Sigma^*$, $A = 0\Sigma^*$ via $\iota(s) = 0s$, or $A = \mathrm{SAT}$ via fixed-length trivial satisfiable formulas). Then $A$ has a standard verifier $(V_1, q_1)$ such that $\mathrm{Invs}_{V_1, q_1}$ is $\le_m^p$-complete for $\Sigma_2^p$.*

*Proof.* Set $q_1(m) := p(m) + m + 2$, which is strictly monotonic ($q_1(m+1) > q_1(m)$) and satisfies both $q_1(m) \ge 1 + p(m) + 1$ and $q_1(m) > 1 + k$ whenever $\ell(k) = m$ (since strict monotonicity of $\ell$ gives $\ell(k) \ge k$). Define $V_1(x, v)$ to reject unless $|v| = q_1(|x|)$, in which case ($m := |x|$):
1. If $v = 0\,w\,0^{q_1(m)-1-p(m)}$ for $w \in \Sigma^{p(m)}$: accept iff ($x \in \iota(\Sigma^*)$ and $w = 0^{p(m)}$) **or** ($x \notin \iota(\Sigma^*)$ and $R(x, w) = 1$).
2. If $v = 1\,t\,0^{q_1(m)-1-k}$ where $x = \iota(s)$ for some $s \in \Sigma^k$ (so $m = \ell(k)$): parse $s = \mathrm{encode}(F)\,01\,\mathrm{double}(\alpha)$ and $t = \mathrm{encode}(F)\,01\,\mathrm{double}(\beta)$ (for a 3-DNF $F$ on $2n$ vars and $\alpha, \beta \in \{0,1\}^n$), and accept iff $F(\alpha, \beta) = 1$.
3. Otherwise reject.

Then $(V_1, q_1)$ is deterministic polynomial-time computable and satisfies $V_1(x, v) = 1 \implies |v| = q_1(|x|)$ and $L(V_1, q_1) = A$ (every $x \in \iota(\Sigma^*) \subseteq A$ accepts $0^{q_1(m)}$, while every $x \notin \iota(\Sigma^*)$ accepts iff $\exists w \in \Sigma^{p(m)}\; R(x, w) = 1 \iff x \in A$). The reduction maps valid 3-DNF $F$ ($2n$ vars, tag length $k = |\mathrm{encode}(F)| + 2 + 2n$, $m = \ell(k)$) to $c_F$ on $q_1(m)$ inputs accepting $\{0^{q_1(m)}\} \cup \{1\,\mathrm{encode}(F)\,01\,\mathrm{double}(\beta)\,0^{q_1(m)-1-k} : \beta \in \{0,1\}^n\}$, and invalid $F$ to the $q_1(0)$-input circuit accepting only $1\,0^{q_1(0)-1}$ (outside all $\mathrm{Cert}_{V_1,q_1}(x)$ for $x = \varepsilon$). By the same equivalence as Theorem 2A — since $c_F(1\dots) = 1$ excludes every $x \notin \iota(\Sigma^*)$ — $F \in \exists\forall\mathrm{3SAT} \iff c_F \in \mathrm{Invs}_{V_1, q_1}$. $\square$

---

## 3. Exact Mechanical Verification (`verify.py`)

`verify.py` (pure integer finite exhaustive checks, zero floats) independently checks:
- **Suite 1:** Exhaustive comparison of $\mathrm{Invs}_{V,q}$ against the exact $\mathrm{coNP} / \mathrm{coBH}_3$ characterization across all $2^{2^{q(m)}}$ circuit truth tables for $A = 0^*$ and $T_{\mathrm{odd}} = \{0^1, 0^3\}$ with $q(m) \in \{m+1, m^2+1\}$ ($m \le 2$, $q(m) \le 4$), including the $m = 0$ boundary where $\varepsilon \notin T_{\mathrm{odd}}$.
- **Suite 2:** Exhaustive truth-table verification of $(V_0, m^2)$ on $A = \Sigma^*$ ($m = 1, 2$) and full verification of the $\exists\forall\mathrm{3SAT} \le_m^p \mathrm{Invs}_{V_1, q_1}$ equivalence across $36$ two-clause 3-DNF formulas.
- **Suite 3:** Verification of Theorem 2B on $A = 0\Sigma^*$ with $\iota(s) = 0s$ and non-trivial $R(x, w) = [x_0 = 0 \land w = x]$ across $36$ two-clause 3-DNF formulas.
