# Proof of $\mathrm{REG} = \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$ (`arXiv:cs/0310046`, Section 7.2)

We resolve the open question in Tadaki, Yamakami, and Lin (`arXiv:cs/0310046`, `web-posting-TYL-2009.tex L2138` / *Theoretical Computer Science* 411(1), 2010, Corollary 7.7 discussion) in the **affirmative** by proving the stronger equality:

$$\mathrm{REG} \;=\; \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN}) \;=\; 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}.$$

(By `Proposition \ref{nqp-character}` of the source, $\mathrm{NQLIN}_{\mathbb{Q}} = \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$, this also yields $\mathrm{REG} = \mathrm{NQLIN}_{\mathbb{Q}} \cap \mathrm{co}\text{-}\mathrm{NQLIN}_{\mathbb{Q}}$.)

The proof is completely self-contained given the source's characterizations (`Lemma \ref{gaplin-gafrat}`, `L1836–1838`), Hilbert's Basis Theorem (proved inline below), and the Myhill–Nerode theorem. Note that the collapse $1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN} \subseteq \mathrm{REG}$ also follows as a special case over $\mathbb{Q}$ of the Restivo–Reutenauer theorem (*J. Comput. System Sci.* 29(2):153–159, 1984) on complementary supports of rational formal power series over skew fields; here we give a short, self-contained commutative-algebra proof using only Noetherianity of $\mathbb{Q}[X_1,\dots,X_d]$ and prime avoidance.

---

## 1. Inclusion $\mathrm{REG} \subseteq \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$

Let $A \subseteq \Sigma_2^*$ be any regular language over a finite nonempty alphabet $\Sigma_2$, and let $L \in (1\text{-}\mathrm{C}_{=}\mathrm{LIN})_m^A$ be a language over a finite nonempty alphabet $\Sigma_1$. By definition (`L1980`, `L2006–2010`), there exists a function $f \in (1\text{-}\mathrm{GapLIN})_m^A$ such that

$$L = \{x \in \Sigma_1^* \mid f(x) = 0\},$$

where $f$ is witnessed by a linear-time nondeterministic 1TM $M = (Q_M, \Sigma_1, \Gamma_M, \delta_M, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$: on every input $x \in \Sigma_1^*$, $M$ halts within time $\mathrm{Time}_M(x) \le c|x| + d$ (for fixed constants $c, d \ge 0$), producing on each computation path $p$ a single non-blank output block $y_p \in \Gamma_M^*$ whose leftmost symbol sits in the start cell $0$ (or $y_p = \lambda$ if cell $0$ is blank) with the tape head positioned at cell $0$ (`L984–993`), such that

$$f(x) = |\{p \mid y_p \in A\}| - |\{p \mid y_p \notin A\}|.$$

Since $A \in \mathrm{REG}$ over $\Sigma_2$, there is a complete deterministic finite automaton $D = (Q_D, \Gamma_M, \delta_D, s_0, F_D)$ recognizing $A$ as a subset of $\Gamma_M^*$ (by taking a complete DFA over $\Sigma_2$ for $A$ and routing every symbol in $\Gamma_M \setminus \Sigma_2$ to a rejecting sink state).

Define a counting 1TM $N$ over input alphabet $\Sigma_1$ as follows:

1. On input $x \in \Sigma_1^*$, $N$ runs $M$ on $x$ verbatim.
2. Whenever a computation path $p$ of $M$ reaches a halting state of $M$, instead of halting immediately, $N$ switches to simulating $D$ deterministically starting from state $s_0$ at cell $0$, moving the head rightward one cell at a time:
   - While scanning a non-blank symbol $\sigma \in \Gamma_M$, $N$ updates its simulated $D$-state via $\delta_D$ and moves right (`R`).
   - Upon scanning the first blank symbol $\square$ (including immediately at cell $0$ when $y_p = \lambda$), $N$ enters $q_{\mathrm{acc}}$ if the current simulated $D$-state lies in $F_D$, and enters $q_{\mathrm{rej}}$ otherwise.

Because $M$ places $y_p$ as a single non-blank block starting at cell $0$ with head at cell $0$, the symbols read before the first $\square$ are exactly $y_p$. Thus:

- Every computation path $p$ of $M$ extends deterministically (without branching) to a single computation path $\tilde{p}$ of $N$.
- Path $\tilde{p}$ is accepting iff $y_p \in A$, and rejecting iff $y_p \notin A$.
- Therefore, $\#N(x) - \#\overline{N}(x) = |\{p \mid y_p \in A\}| - |\{p \mid y_p \notin A\}| = f(x)$ for every $x \in \Sigma_1^*$.
- On every path $p$, $M$ starts with $|x|$ non-blank cells and runs for at most $c|x| + d$ steps, so $|y_p| \le (c+1)|x| + d$. Hence the simulation of $D$ takes at most $(c+1)|x| + d + 1$ additional steps, giving $\mathrm{Time}_N(x) \le (2c+1)|x| + 2d + 1 = O(|x|)$.

Hence $f \in 1\text{-}\mathrm{GapLIN}$ and $L \in 1\text{-}\mathrm{C}_{=}\mathrm{LIN}$. Since $L \in (1\text{-}\mathrm{C}_{=}\mathrm{LIN})_m^A$ was arbitrary, $(1\text{-}\mathrm{C}_{=}\mathrm{LIN})_m^A \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN}$, so $A \in \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$. Thus $\mathrm{REG} \subseteq \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$.

---

## 2. Inclusion $\mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN}) \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$

This is stated as part of the Lemma at `L2140–2143` of `web-posting-TYL-2009.tex`. We verify it directly from `L1980`: let $A \subseteq \Sigma^*$ lie in $\mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$, so $(1\text{-}\mathrm{C}_{=}\mathrm{LIN})_m^A \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN}$.

- If $A = \emptyset$ or $A = \Sigma^*$, then $A \in \mathrm{REG} \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$.
- Otherwise, fix strings $c \in \Sigma^* \setminus A$ and $d \in A$.
  1. Let $M_1$ be the linear-time nondeterministic 1TM that on input $x \in \Sigma^*$ branches immediately into two computation paths $p_1, p_2$:
     - On $p_1$, $M_1$ halts immediately in $q_{\mathrm{acc}}$ at cell $0$, leaving $y_{p_1} = x$ on the tape.
     - On $p_2$, $M_1$ sweeps rightward overwriting the input block with blanks while writing $c$ from cell $0$ onward, and returns the head to cell $0$ to halt with $y_{p_2} = c$.
     This takes $O(|x|)$ steps (as $|c|$ is a fixed constant), and the induced function $f_1 \in (1\text{-}\mathrm{GapLIN})_m^A$ satisfies:
     - if $x \in A$, then $y_{p_1} \in A$ and $y_{p_2} = c \notin A$, so $f_1(x) = 1 - 1 = 0$;
     - if $x \notin A$, then $y_{p_1}, y_{p_2} \notin A$, so $f_1(x) = 0 - 2 = -2 \neq 0$.
     Thus $A = \{x \mid f_1(x) = 0\} \in (1\text{-}\mathrm{C}_{=}\mathrm{LIN})_m^A \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN}$.
  2. Replacing $c$ by $d \in A$ yields $M_2$ and $f_2 \in (1\text{-}\mathrm{GapLIN})_m^A$ with $f_2(x) = 2 - 0 = 2 \neq 0$ if $x \in A$ and $f_2(x) = 1 - 1 = 0$ if $x \notin A$, so $\overline{A} = \{x \mid f_2(x) = 0\} \in (1\text{-}\mathrm{C}_{=}\mathrm{LIN})_m^A \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN}$, hence $A \in \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$.

Therefore, $\mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN}) \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$.

---

## 3. Inclusion $1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN} \subseteq \mathrm{REG}$

Let $A \subseteq \Sigma^*$ belong to $1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$.

### 3.1. Rational 1GPFA representation

By definition of $1\text{-}\mathrm{C}_{=}\mathrm{LIN}$ (`L2006–2010`), there exist functions $f, g \in 1\text{-}\mathrm{GapLIN}$ such that

$$A = \{w \in \Sigma^* \mid f(w) = 0\}, \qquad \overline{A} = \{w \in \Sigma^* \mid g(w) = 0\}.$$

By Lemma `gaplin-gafrat` (`L1836–1838` of `web-posting-TYL-2009.tex`), $1\text{-}\mathrm{GapLIN} \subsetneqq \mathrm{GAF}_{rat}$, where $\mathrm{GAF}_{rat}$ is the set of acceptance functions of rational 1GPFAs (`L573–592`, `L1831–1833`). Thus there exist rational 1GPFAs

$$N_1 = (Q_1, \Sigma, \pi_1, \{T_1(\sigma) \mid \sigma \in \Sigma\}, \eta_1), \qquad N_2 = (Q_2, \Sigma, \pi_2, \{T_2(\sigma) \mid \sigma \in \Sigma\}, \eta_2)$$

with state counts $d_1 = |Q_1| \ge 1$ and $d_2 = |Q_2| \ge 1$, row vectors $\pi_i \in \mathbb{Q}^{1 \times d_i}$, transition matrices $T_i(\sigma) \in \mathbb{Q}^{d_i \times d_i}$ (extended multiplicatively via $T_i(\lambda) = I_{d_i}$ and $T_i(\sigma_1 \cdots \sigma_k) = T_i(\sigma_1) \cdots T_i(\sigma_k)$), and column vectors $\eta_i \in \mathbb{Q}^{d_i \times 1}$, such that for every $w \in \Sigma^*$:

$$f(w) = \pi_1 T_1(w) \eta_1, \qquad g(w) = \pi_2 T_2(w) \eta_2.$$

In particular, for every $w \in \Sigma^*$:
- $w \in A \iff f(w) = 0 \iff g(w) \neq 0$,
- $w \notin A \iff g(w) = 0 \iff f(w) \neq 0$,
and therefore $f(w) g(w) = 0$ for all $w \in \Sigma^*$.

### 3.2. Algebraic preliminaries (self-contained)

We recall and prove two elementary commutative-algebra facts for $R = \mathbb{Q}[X_1, \dots, X_{d_2}, U_1, \dots, U_{d_1}]$.

**Lemma A (Hilbert's Basis Theorem for $\mathbb{Q}[X_1,\dots,X_n]$).** *Every ideal in $R$ is finitely generated (equivalently, $R$ is Noetherian: every ascending chain of ideals stabilizes, and every nonempty collection of ideals has a maximal element under inclusion).*

*Proof.* First, $\mathbb{Q}$ is a field, so its only ideals are $\{0\}$ and $\mathbb{Q}$, making $\mathbb{Q}$ Noetherian. Inductively, assume a commutative ring $B$ with unity is Noetherian and let $J \subseteq B[X]$ be any ideal. If $J = \{0\}$, it is generated by $0$. Otherwise, let $L \subseteq B$ consist of $0$ together with the leading coefficients of all nonzero polynomials in $J$. Since $J$ is closed under addition and $B[X]$-multiplication, $L$ is an ideal of $B$, hence finitely generated by nonzero elements $a_1, \dots, a_s \in L$. Pick $h_1, \dots, h_s \in J$ with leading coefficients $a_1, \dots, a_s$, and let $D = \max_{1 \le i \le s} \deg(h_i)$. For each $0 \le k < D$, let $L_k \subseteq B$ consist of $0$ together with the coefficients of $X^k$ in all polynomials of $J$ of degree $\le k$; each $L_k$ is an ideal of $B$, hence finitely generated by some $b_{k,1}, \dots, b_{k, t_k}$ realized as $X^k$-coefficients of polynomials $r_{k,1}, \dots, r_{k, t_k} \in J$ of degree $k$ (with $t_k = 0$ if $L_k = \{0\}$). Let $J' \subseteq J$ be the ideal generated by $\{h_1, \dots, h_s\} \cup \{r_{k,j} \mid 0 \le k < D,\, 1 \le j \le t_k\}$. If $J' \subsetneq J$, pick $h \in J \setminus J'$ of minimal degree $d = \deg(h)$:
- If $d \ge D$, write the leading coefficient of $h$ as $\sum_{i=1}^s c_i a_i$ ($c_i \in B$); then $h - \sum_{i=1}^s c_i X^{d - \deg(h_i)} h_i \in J \setminus J'$ has degree $< d$, contradiction.
- If $d < D$, write the leading coefficient of $h$ as $\sum_{j=1}^{t_d} c_j b_{d,j}$ ($c_j \in B$); then $h - \sum_{j=1}^{t_d} c_j r_{d,j} \in J \setminus J'$ either is $0$ (if $d=0$) or has degree $< d$, contradiction.

Thus $J = J'$ is finitely generated, and by induction on the number of variables $R$ is Noetherian. Equivalently, if $J_1 \subseteq J_2 \subseteq \cdots$ is an ascending chain of ideals in $R$, its union $J = \bigcup_{n \ge 1} J_n$ is finitely generated by elements contained in some $J_N$, so $J_n = J_N$ for all $n \ge N$; hence every nonempty family of ideals has an inclusion-maximal element (otherwise an infinite strictly ascending chain could be chosen). $\square$

**Lemma B (Finite prime decomposition of radical ideals).** *Let $I \subseteq R$ be a radical ideal (i.e., $F^k \in I$ for some $k \ge 1$ implies $F \in I$). Then there exist finitely many prime ideals $\mathfrak{p}_1, \dots, \mathfrak{p}_m \subsetneq R$ ($m \ge 0$) such that $I = \bigcap_{r=1}^m \mathfrak{p}_r$.*

*Proof.* Suppose for contradiction that the family $\mathcal{F}$ of radical ideals in $R$ not expressible as a finite intersection of proper prime ideals is nonempty. (Note $R$ itself is the empty intersection of prime ideals, so $R \notin \mathcal{F}$.) By Lemma A, $\mathcal{F}$ has an inclusion-maximal element $J \subsetneq R$. Because $J \in \mathcal{F}$, $J$ is not prime, so there exist $a, b \in R \setminus J$ with $ab \in J$. Consider the radical ideals

$$J_1 = \sqrt{J + Ra} = \{F \in R \mid \exists k \ge 1,\ F^k \in J + Ra\}, \qquad J_2 = \sqrt{J + Rb}.$$

Since $a \in J_1 \setminus J$ and $b \in J_2 \setminus J$, both $J_1$ and $J_2$ strictly contain $J$. By maximality of $J$ in $\mathcal{F}$, neither $J_1$ nor $J_2$ lies in $\mathcal{F}$, so each is a finite intersection of proper prime ideals. Moreover, $J \subseteq J_1 \cap J_2$, and for any $F \in J_1 \cap J_2$ there exist $k, \ell \ge 1$, $j_1, j_2 \in J$, and $c_1, c_2 \in R$ with $F^k = j_1 + c_1 a$ and $F^\ell = j_2 + c_2 b$, whence

$$F^{k+\ell} = (j_1 + c_1 a)(j_2 + c_2 b) = j_1 j_2 + j_1 c_2 b + j_2 c_1 a + c_1 c_2 ab \in J$$

because $j_1, j_2, ab \in J$. Since $J$ is radical, $F \in J$. Hence $J = J_1 \cap J_2$ is a finite intersection of proper prime ideals, contradicting $J \in \mathcal{F}$. $\square$

### 3.3. Myhill–Nerode collapse via evaluation prime ideals

For each $w \in \Sigma^*$, define vectors $x_w = \pi_2 T_2(w) \in \mathbb{Q}^{d_2}$ (interpreting the row vector as a $d_2$-tuple), $u_w = \pi_1 T_1(w) \in \mathbb{Q}^{d_1}$, and the point

$$p_w = (x_w, u_w) \in \mathbb{Q}^{d_2 + d_1}.$$

Define the vanishing ideal of $\{p_w \mid w \in \Sigma^*\}$ in $R = \mathbb{Q}[X_1,\dots,X_{d_2},U_1,\dots,U_{d_1}]$:

$$I = \{F \in R \mid \forall w \in \Sigma^*,\ F(p_w) = 0\}.$$

If $F^k \in I$ for $k \ge 1$, then $(F(p_w))^k = F^k(p_w) = 0$ in the field $\mathbb{Q}$ for every $w$, so $F(p_w) = 0$ and $F \in I$. Thus $I$ is a radical ideal (and $1 \notin I$ since $p_\lambda$ exists in $\mathbb{Q}^{d_2+d_1}$). By Lemma B, there exist finitely many prime ideals $\mathfrak{p}_1, \dots, \mathfrak{p}_m \subsetneq R$ ($m \ge 1$) such that

$$I = \bigcap_{r=1}^m \mathfrak{p}_r.$$

For each $w \in \Sigma^*$, consider the evaluation kernel

$$\mathfrak{m}_w = \{F \in R \mid F(p_w) = 0\}.$$

Since $F \mapsto F(p_w)$ is a ring homomorphism $R \to \mathbb{Q}$ onto a field, $\mathfrak{m}_w$ is a prime (indeed maximal) ideal of $R$, and clearly $I \subseteq \mathfrak{m}_w$. Because $\prod_{r=1}^m \mathfrak{p}_r \subseteq \bigcap_{r=1}^m \mathfrak{p}_r = I \subseteq \mathfrak{m}_w$ and $\mathfrak{m}_w$ is prime, at least one index $r(w) \in \{1, \dots, m\}$ must satisfy $\mathfrak{p}_{r(w)} \subseteq \mathfrak{m}_w$ (otherwise choosing $a_r \in \mathfrak{p}_r \setminus \mathfrak{m}_w$ for each $r$ gives $\prod_{r=1}^m a_r \in I \subseteq \mathfrak{m}_w$, contradicting primality of $\mathfrak{m}_w$).

Now fix any word $z \in \Sigma^*$. Let $y_z = T_2(z)\eta_2 \in \mathbb{Q}^{d_2}$ and $v_z = T_1(z)\eta_1 \in \mathbb{Q}^{d_1}$, and define the two homogeneous linear polynomials in $R$:

$$F_z(X, U) = \sum_{a=1}^{d_2} (y_z)_a X_a, \qquad G_z(X, U) = \sum_{b=1}^{d_1} (v_z)_b U_b.$$

For every $w \in \Sigma^*$:

$$F_z(p_w) = \pi_2 T_2(w) T_2(z) \eta_2 = \pi_2 T_2(wz) \eta_2 = g(wz),$$
$$G_z(p_w) = \pi_1 T_1(w) T_1(z) \eta_1 = \pi_1 T_1(wz) \eta_1 = f(wz).$$

Since $f(wz)g(wz) = 0$ for every $w \in \Sigma^*$, the product polynomial $F_z G_z$ vanishes at every $p_w$, meaning $F_z G_z \in I \subseteq \mathfrak{p}_r$ for every $r \in \{1, \dots, m\}$. Because each $\mathfrak{p}_r$ is prime, for every $r \in \{1, \dots, m\}$ and every $z \in \Sigma^*$:

$$\text{either } F_z \in \mathfrak{p}_r \quad \text{or} \quad G_z \in \mathfrak{p}_r.$$

Now suppose $w_1, w_2 \in \Sigma^*$ satisfy $r(w_1) = r(w_2) = r$. Let $z \in \Sigma^*$ be arbitrary:
- **Case 1 ($F_z \in \mathfrak{p}_r$):** Since $\mathfrak{p}_r \subseteq \mathfrak{m}_{w_1}$ and $\mathfrak{p}_r \subseteq \mathfrak{m}_{w_2}$, we have $F_z \in \mathfrak{m}_{w_1} \cap \mathfrak{m}_{w_2}$, so $g(w_1 z) = F_z(p_{w_1}) = 0$ and $g(w_2 z) = F_z(p_{w_2}) = 0$. Since $\overline{A} = \{u \mid g(u) = 0\}$, it follows that $w_1 z \notin A$ and $w_2 z \notin A$.
- **Case 2 ($G_z \in \mathfrak{p}_r$):** Then $G_z \in \mathfrak{m}_{w_1} \cap \mathfrak{m}_{w_2}$, so $f(w_1 z) = G_z(p_{w_1}) = 0$ and $f(w_2 z) = G_z(p_{w_2}) = 0$. Since $A = \{u \mid f(u) = 0\}$, it follows that $w_1 z \in A$ and $w_2 z \in A$.

In both cases, $w_1 z \in A \iff w_2 z \in A$. Since $z \in \Sigma^*$ was arbitrary, $w_1$ and $w_2$ lie in the same Myhill–Nerode equivalence class of $A$. Consequently, the Myhill–Nerode right congruence of $A$ has at most $m < \infty$ equivalence classes, so $A \in \mathrm{REG}$ by the Myhill–Nerode theorem.

---

## 4. Conclusion

Combining Sections 1, 2, and 3 gives the chain of inclusions:

$$\mathrm{REG} \subseteq \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN}) \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN} \subseteq \mathrm{REG},$$

and therefore

$$\mathrm{REG} = \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN}) = 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}.$$

This completely resolves the open problem in `arXiv:cs/0310046` (`web-posting-TYL-2009.tex L2138`) in the affirmative. $\blacksquare$
