# Deterministic Public Table $T$ for Feige–Kilian (Theorem 2 / Lemma 2)

**Target:** Uriel Feige and Joe Kilian, *On Limited versus Polynomial Nondeterminism*, *Chicago Journal of Theoretical Computer Science* **1997**, Article 1 (`1997-03-12`, `doi:10.4086/cjtcs.1997.001`), §4.1-1 (printed p. 13 / PDF p. 15):

> *"Our reduction in this case is randomized (specifically, the choice of table $T$ in Theorem 2), and we do not know if it can be replaced by a deterministic reduction."*

---

## 1. Main Theorem and Scope

Recall **Challenge 2** (Feige–Kilian 1997, §3.2-3, printed p. 8 / PDF p. 10): design a randomized algorithm distinguishing (with probability at least $2/3$) between $n$-vertex graphs with maximum clique $\omega(G) \le k_C(n)$ and those with $\omega(G) \ge 2 k_C(n)$ in time $O(n^{k_C(n)^{1-\epsilon}})$, where $k_C(n) = \Theta((\log n)^c)$ for some real constants $c > 0$ and $\epsilon > 0$. (Note that changing the logarithm base only rescales the hidden constant in $\Theta((\log n)^c)$, and assuming $\epsilon \in (0, 1)$ is without loss of generality since a faster algorithm for $\epsilon \ge 1$ also meets Challenge 2 for $\epsilon = 1/2$.)

**Theorem 1 (Deterministic Table $T$ Reduction).** Suppose Challenge 2 holds for some **rational** $c = p_c / q_c \in \mathbb{Q}_{>0}$ ($p_c, q_c \in \mathbb{N}_{\ge 1}$), $\epsilon \in (0, 1)$, and threshold function $k_C(n) = \lfloor \gamma (\log_2 n)^c \rfloor$ with an arbitrary fixed **real** constant $\gamma > 0$ (no rationality or computability assumption on $\gamma$ is required). Then there exist a constant $\epsilon' > 0$ and a **deterministic** reduction running in time $O(2^{m^{1-\epsilon'}})$ that maps any pair $(x, C)$ (input $x$, nondeterministic circuit $C$ of size $m > |x|$) to a simple graph $G'$ on $N'$ vertices such that:
1. If $C(x)$ accepts, then $\omega(G') \ge 2 k_C(N')$;
2. If $C(x)$ rejects, then $\omega(G') < k_C(N')$;
3. Running Challenge 2's algorithm on $G'$ takes time $O(2^{m^{1-\epsilon'}})$.

*(Remark on irrational/uncomputable $c$ in deterministic many-one reductions.)* No deterministic *many-one* reduction can satisfy $(\log_2 N')^c = \Theta(k)$ (say $\alpha_1 k \le (\log_2 N')^c \le \alpha_2 k$ for fixed $0 < \alpha_1 \le \alpha_2$) when $c > 0$ is an arbitrary uncomputable real: taking logarithms gives $|c - \frac{\ln k}{\ln \log_2 N'}| \le \frac{\max(|\ln \alpha_1|, |\ln \alpha_2|)}{\ln \log_2 N'} = O(1/\ln k)$ for $N' \ge 4$, so running the reduction on trivial circuits with $k \to \infty$ would compute $c$ to arbitrary precision. By contrast, Corollary 1 below works for **any** real $c > 0$ and $0 < \gamma_1 \le \gamma_2$ (even uncomputable) whenever $k_C : \mathbb{N} \to \mathbb{N}$ is computable in deterministic $\mathrm{poly}(n)$ time.

The same conclusion holds (**Corollary 1**, §4) for **any** real constants $c > 0$, $\epsilon \in (0, 1)$, $0 < \gamma_1 \le \gamma_2$, and **any** fixed integer-valued threshold function $k_C : \mathbb{N} \to \mathbb{N}$ computable in deterministic $\mathrm{poly}(n)$ time (which in particular covers $\mathrm{poly}(\log n)$-time-computable functions) satisfying $\gamma_1 (\log_2 n)^c \le k_C(n) \le \gamma_2 (\log_2 n)^c$ for all sufficiently large $n$ (even non-monotone or oscillating), using exact power-of-two sizing $N' = 2^L$ and the $t$-fold graph join $G^{\vee t} \sqcup \overline{K_{N' - tN}}$.

In particular, the random choice of public table $T$ in Feige–Kilian (1997, Lemma 2 / Theorem 2) is replaced by a **deterministic** algorithm, eliminating all randomness from the reduction $(x, C) \mapsto G'$. Consequently, if Challenge 2 is strengthened to a deterministic algorithm and the circuit generator $A$ is deterministic (running in time $O(2^{S_{A,x}^{1-\epsilon_A}})$ for some $\epsilon_A > 0$, per Feige–Kilian Definition 1), Goal 2 upgrades to a **deterministic uniform** subexponential simulation $\mathrm{DTIME}(2^{S_{A,x}^{1-\min(\epsilon_A, \epsilon')}})$ (equivalently $\mathrm{DTIME}(2^{S_{A,x}^{1-\epsilon'}})$ when $A$ runs in polynomial time and $S_{A,x} > |x|$).

### Scope Disclosures and Background Credits
- **Black-box $r = \mathrm{poly}(m)$ vs. quasilinear PCP:** In §3.3-1, Feige–Kilian list a weak black-box verifier interface allowing $r$ to be *any* polynomial in $m$ (while remarking in §3.3-2 that Polishchuk–Spielman 1994 achieves stronger bounds). For an arbitrary black-box verifier with, say, $r = m^2$ ($R = 2^{m^2} \gg 3l$), *no* proof-oblivious table $T$ of $O(l)$ entries can be a $(k/4, R/2)$-disperser (setting $B = \bigcup_{i,j}\{t_{ij}\}$ gives $|B| \le O(l) \ll R/2$ and covers all $k$ rows). Our theorem instantiates the holographic proof system with **Dinur (2007)** ($r = \log_2(m \cdot \mathrm{polylog}(m))$, $q_0 = O(1)$), and works for any non-adaptive PCP with $R = 2^r \le m^{1+o(1)}$, $q_0 = m^{o(1)}$, completeness $1$, and soundness $\le 1/2$.
- **Post-1997 PCP dependency:** Our instantiation relies on Dinur (2007) (*J. ACM* **54**(3), Art. 12, combining gap amplification with Ben-Sasson–Sudan 2008 short PCPs). Conceptually, once a quasilinear PCP with $R = m \cdot \mathrm{polylog}(m)$ is available, replacing $T$ with an explicit disperser is the natural strategy; Lemma A supplies a completely self-contained, elementary disperser proof with explicit constants for all real $c > 0$, without invoking heavy extractors or Ramanujan graphs.
- **Reduction vs. Challenge 2 randomness:** This theorem removes all randomness from the *reduction* $(x, C) \mapsto G'$ (answering §4.1-1 verbatim). If Challenge 2 itself remains randomized, the composed decision algorithm uses randomness solely inside Challenge 2.
- **Related background:** Classical derandomization/sampling tools include Alon–Feige–Wigderson–Zuckerman (1995), Zuckerman (1996, *SIAM J. Comput.* **25**(6):1293–1304), Goldreich (1997, *ECCC TR97-020*), and Guruswami–Umans–Vadhan (2009, *J. ACM* **56**(4):20). Note that Zuckerman (2007, *Theory of Computing* **3**:103–128) derandomizes Feige–Kilian (**1998**, *Chromatic Number*) and Håstad (1999) rather than Feige–Kilian (1997, Theorem 2).

---

## 2. Lemma A — Explicit Vandermonde Subspace Disperser

**Lemma A.** Let $a, b \in \mathbb{N}_{\ge 1}$, set $D = \lfloor (a + b - 1) / b \rfloor \in \mathbb{N}_{\ge 1}$, and set $C = 5 D$. Let $q$ be any prime with $q > C b$, and let $R \in \mathbb{N}_{\ge 1}$ satisfy $M := q^{a+b} \ge 10 R$.

Choose $C b$ distinct elements $\{t_{j, i} : 1 \le j \le C,\, 1 \le i \le b\} = \{1, \dots, C b\} \subset \mathbb{F}_q$. For each $j \in [C]$, let $M_j \in \mathbb{F}_q^{b \times (a+b)}$ be the Vandermonde matrix $(M_j)_{i, \ell} = t_{j, i}^\ell$ ($1 \le i \le b$, $0 \le \ell \le a + b - 1$), and define the subspace
$$W_j = \{y M_j : y \in \mathbb{F}_q^b\} \subset \mathbb{F}_q^{a+b}.$$
Set $U = \{0\}^b \times \mathbb{F}_q^a$ ($|U| = q^a$), $L = [C] \times U$ ($k := |L| = C q^a$), $s := q^b$, and $R_0 = \mathbb{F}_q^{a+b}$ ($|R_0| = M$). Define the **simple** bipartite graph $G_{\mathrm{disp}} = (L, R_0, E)$ connecting each $(j, u) \in L$ to $\Gamma(j, u) = u + W_j \subseteq R_0$, and define $\phi : R_0 \to \{0, \dots, R - 1\}$ by $\phi(z) = \mathrm{idx}(z) \bmod R$, where $\mathrm{idx} : \mathbb{F}_q^{a+b} \xrightarrow{\sim} \{0, \dots, M - 1\}$ is base-$q$ encoding.

Then:
1. $G_{\mathrm{disp}}$ is constructible in deterministic time $\mathrm{poly}(M, C)$ and is left-$s$-regular, right-$C$-regular.
2. For **every** subset $B \subseteq \{0, \dots, R - 1\}$ with $|B| \le R/2$, strictly fewer than $k/4$ vertices $(j, u) \in L$ satisfy $\phi(\Gamma(j, u)) \subseteq B$.

*(Note: composing $\Gamma(j, u)$ with $\phi$ may yield repeated entries within a row; such duplicates preserve both completeness and soundness in §4.)*

### Proof

**(1) Degrees and coset structure.**
For each $j \in [C]$, the leading $b \times b$ submatrix $M_j^{(1)}$ of $M_j$ is a Vandermonde matrix on the distinct nodes $t_{j,1}, \dots, t_{j,b} \in \mathbb{F}_q$, so $\det M_j^{(1)} = \prod_{1 \le i_1 < i_2 \le b} (t_{j, i_2} - t_{j, i_1}) \neq 0$ and $M_j^{(1)}$ is invertible. Hence $\dim(W_j) = b$, $|W_j| = q^b = s$, and every $(j, u) \in L$ has exactly $s$ distinct neighbors in $R_0$. Moreover, every $z = (z_1, z_2) \in \mathbb{F}_q^b \times \mathbb{F}_q^a = R_0$ decomposes uniquely as $z = u + y M_j$ with $y = z_1 (M_j^{(1)})^{-1} \in \mathbb{F}_q^b$ and $u = z - y M_j \in U$, so every $z \in R_0$ has exactly $C$ distinct neighbors in $L$ (one for each $j \in [C]$). Thus $G_{\mathrm{disp}}$ is a simple left-$s$-regular, right-$C$-regular bipartite graph, constructible in deterministic time $\mathrm{poly}(M, C)$.

**(2) Spectral bound $\sigma_2(A) \le \sqrt{D s}$.**
Let $A : \mathbb{C}^{R_0} \to \mathbb{C}^L$ be the biadjacency operator $(A f)(j, u) = \sum_{y \in W_j} f(u + y)$. Fix any $f : R_0 \to \mathbb{C}$ with $\sum_{z \in R_0} f(z) = 0$. Since $q$ is prime, let $\omega = e^{2\pi i / q}$ and expand $f$ in the additive Fourier basis on $\mathbb{F}_q^{a+b}$:
$$f(z) = \sum_{w \in \mathbb{F}_q^{a+b}} \widehat{f}(w)\, \omega^{w \cdot z}, \qquad \widehat{f}(w) = \frac{1}{M} \sum_{z \in R_0} f(z)\, \omega^{-w \cdot z}.$$
Then $\widehat{f}(0) = 0$, and by Parseval's identity, $\sum_{w \neq 0} M |\widehat{f}(w)|^2 = \|f\|_2^2$.

For each $j \in [C]$ and $u \in U$, character orthogonality on the additive subgroup $W_j$ gives $\sum_{y \in W_j} \omega^{w \cdot y} = q^b = s$ if $w \in W_j^\perp$ (where $W_j^\perp = \{w \in \mathbb{F}_q^{a+b} : M_j w = 0\}$) and $0$ otherwise. Therefore
$$(A f)(j, u) = s \sum_{w \in W_j^\perp \setminus \{0\}} \widehat{f}(w)\, \omega^{w \cdot u}.$$
The characters $u \mapsto \omega^{w \cdot u}$ on $U = \{0\}^b \times \mathbb{F}_q^a$ are pairwise distinct for distinct $w \in W_j^\perp$: if $w = (w_1, w_2)$ and $\tilde{w} = (\tilde{w}_1, \tilde{w}_2)$ lie in $W_j^\perp$ with $w_2 = \tilde{w}_2$, then $w - \tilde{w} = (w_1 - \tilde{w}_1, 0) \in W_j^\perp$, forcing $M_j^{(1)}(w_1 - \tilde{w}_1) = 0$ and hence $w_1 = \tilde{w}_1$ by invertibility of $M_j^{(1)}$. By Parseval's identity on $U$ (of size $q^a$),
$$\sum_{u \in U} |(A f)(j, u)|^2 = s^2 q^a \sum_{w \in W_j^\perp \setminus \{0\}} |\widehat{f}(w)|^2 = s \sum_{w \in W_j^\perp \setminus \{0\}} M |\widehat{f}(w)|^2.$$
Summing over $j = 1, \dots, C$:
$$\|A f\|_2^2 = s \sum_{w \in \mathbb{F}_q^{a+b} \setminus \{0\}} \bigl|\{j \in [C] : w \in W_j^\perp\}\bigr| \cdot M |\widehat{f}(w)|^2.$$
Each nonzero $w = (w_0, \dots, w_{a+b-1}) \in \mathbb{F}_q^{a+b} \setminus \{0\}$ defines a nonzero univariate polynomial $P_w(T) = \sum_{\ell=0}^{a+b-1} w_\ell T^\ell \in \mathbb{F}_q[T]$ of degree at most $a + b - 1$. We have $w \in W_j^\perp \iff M_j w = 0 \iff P_w(t_{j, i}) = 0$ for all $1 \le i \le b$. Since $P_w$ has at most $a + b - 1$ roots in $\mathbb{F}_q$ and the $b$-element sets $\{t_{j,1}, \dots, t_{j,b}\}$ are pairwise disjoint, at most $\lfloor (a + b - 1)/b \rfloor = D$ indices $j \in [C]$ satisfy $w \in W_j^\perp$. Hence
$$\|A f\|_2^2 \le D s \sum_{w \neq 0} M |\widehat{f}(w)|^2 = D s\, \|f\|_2^2, \qquad \text{so } \|A f\|_2 \le \sqrt{D s}\, \|f\|_2.$$

**(3) Bipartite Expander Mixing Lemma and mod-$R$ rounding.**
Fix any $B \subseteq \{0, \dots, R - 1\}$ with $|B| \le R/2$, and let $\widetilde{B} = \phi^{-1}(B) \subseteq R_0$. Writing $M = q_{\mathrm{div}} R + r_{\mathrm{div}}$ with $0 \le r_{\mathrm{div}} < R$ and $q_{\mathrm{div}} \ge 10$ (since $M \ge 10 R$), every element of $B$ has at most $q_{\mathrm{div}} + 1$ preimages under $\phi$, so
$$|\widetilde{B}| \le (q_{\mathrm{div}} + 1) |B| \le \frac{(q_{\mathrm{div}} + 1) R}{2} = \frac{M - r_{\mathrm{div}} + R}{2} \le \frac{M + R}{2} \le \frac{11}{20} M.$$
Write $\beta := |\widetilde{B}|/M \le \frac{11}{20}$, and let $S = \{(j, u) \in L : \phi(\Gamma(j, u)) \subseteq B\} = \{(j, u) \in L : \Gamma(j, u) \subseteq \widetilde{B}\}$. Clearly $|E(S, \widetilde{B})| = s |S|$. Suppose for contradiction that $|S| \ge k/4$ (so $s |S| \ge \frac{1}{4} s k = \frac{C}{4} M > 0$). Decompose $\mathbf{1}_{\widetilde{B}} = \beta \mathbf{1}_{R_0} + f$, where $\sum_{z \in R_0} f(z) = 0$ and $\|f\|_2^2 = M \beta (1 - \beta) \le M/4$. Since $A \mathbf{1}_{R_0} = s \mathbf{1}_L$, Cauchy–Schwarz and Part (2) give
$$s |S| = \langle \mathbf{1}_S, A \mathbf{1}_{\widetilde{B}} \rangle = \beta s |S| + \langle \mathbf{1}_S, A f \rangle \le \beta s |S| + \sqrt{|S|} \cdot \sqrt{D s} \cdot \sqrt{M/4}.$$
Dividing by $s |S|$ and substituting $\beta \le \frac{11}{20}$ and $s |S| \ge \frac{C}{4} M$:
$$1 \le \frac{11}{20} + \sqrt{\frac{D M}{4 s |S|}} \le \frac{11}{20} + \sqrt{\frac{D}{C}}.$$
Since $C = 5 D$, we have $\frac{D}{C} = \frac{1}{5} = \frac{81}{405} < \frac{81}{400} = \left(\frac{9}{20}\right)^2$, yielding $\frac{11}{20} + \sqrt{\frac{D}{C}} < 1$, a contradiction. Therefore $|S| < k/4$. $\square$

---

## 3. Quasilinear PCP and PSD Expander-Walk Soundness Boost

Given a nondeterministic circuit $C$ of size $m$ and input $x$ of length $n < m$, standard unsimplified Tseitin transformation yields in deterministic $\mathrm{poly}(m)$ time a 3-SAT formula $\phi_{C, x}$ of size $\Theta(m)$ (with $\Omega(m)$ clauses) that is satisfiable iff $C(x)$ accepts.

By **Dinur (2007)** (*J. ACM* **54**(3), Art. 12, combining gap amplification with **Ben-Sasson–Sudan 2008**, *SIAM J. Comput.* **38**(2):551–607), there is a uniform deterministic polynomial-time **non-adaptive** verifier $V_0$ for $\phi_{C,x}$ with:
- proof length $l = m \cdot (\log_2 m)^{O(1)}$,
- coin space $\{0, \dots, R_0' - 1\}$ of size $R_0' = m \cdot (\log_2 m)^{O(1)}$ with $R_0' = \Omega(m)$ (note $R_0'$ need not be a power of $2$; sampling directly from $\{0, \dots, R_0' - 1\}$ uses $\log_2 m + O(\log\log m)$ random bits),
- query complexity $q_0 = O(1)$ bits (fixed coordinates determined solely by the coin value $w \in \{0, \dots, R_0' - 1\}$),
- completeness $1$, and soundness $1 - \delta_0$ for an explicit absolute constant $\delta_0 \in (0, 1)$.

*(Soundness boost from $1 - \delta_0$ to $\le 1/2$ with $O(1)$ query blowup and $O(1)$ extra random bits — also included for completeness if starting from Dinur's 2-query CSP version:)*

Set $n_E = \lceil \sqrt{10 R_0' / \delta_0} \rceil$, so $N_E := n_E^2 = \Theta(R_0') = m \cdot (\log_2 m)^{O(1)}$ and $N_E \ge 10 R_0'$. Map the first $\lfloor N_E / R_0' \rfloor R_0'$ vertices of $\mathbb{Z}_{n_E}^2$ evenly onto $\{0, \dots, R_0' - 1\}$ and the remaining $< R_0'$ vertices to $0$. For every false proof $h' \in \{0, 1\}^l$, at least $\delta_0 R_0'$ coins reject, so at least $\delta_0 \lfloor N_E / R_0' \rfloor R_0' \ge \delta_0 (N_E - R_0') \ge \frac{9}{10}\delta_0 N_E = \delta' N_E$ vertices reject (where $\delta' := \frac{9}{10}\delta_0$). Thus the accepting vertex set $B \subseteq \mathbb{Z}_{n_E}^2$ has density $\mu = |B|/N_E \le 1 - \delta'$.

Let $W_{\mathrm{GG}}$ be the normalized adjacency matrix of the explicit 8-regular Gabber–Galil multigraph on $\mathbb{Z}_{n_E}^2$ connecting $(x, y)$ to $(x \pm 2y, y)$, $(x \pm (2y+1), y)$, $(x, y \pm 2x)$, and $(x, y \pm (2x+1)) \pmod{n_E}$. By **Gabber–Galil (1981)** and **Jimbo–Maruoka (1987)** (valid for all $n_E \ge 1$), $W_{\mathrm{GG}}$ is symmetric and satisfies $\|W_{\mathrm{GG}}|_{\mathbf{1}^\perp}\|_2 \le \frac{5\sqrt{2}}{8}$. Set $W := W_{\mathrm{GG}}^6$, which is symmetric, **positive semidefinite** ($W \succeq 0$), of degree $8^6 = 262{,}144 = O(1)$, and satisfies
$$\|W|_{\mathbf{1}^\perp}\|_2 \le \left(\frac{5\sqrt{2}}{8}\right)^6 = \frac{125{,}000}{262{,}144} < \frac{1}{2}.$$
Let $P_B$ be the diagonal projection onto $B$. For any unit vector $u$ supported on $B$, write $u = \alpha \mathbf{1}/\sqrt{N_E} + u_\perp$ with $u_\perp \perp \mathbf{1}$. By Cauchy–Schwarz, $\alpha^2 = \langle u, P_B \mathbf{1}/\sqrt{N_E} \rangle^2 \le \mu$, so
$$\langle u, W u \rangle = \alpha^2 + \langle u_\perp, W u_\perp \rangle \le \alpha^2 + \frac{1}{2}(1 - \alpha^2) = \frac{1}{2}(1 + \alpha^2) \le \frac{1}{2}(1 + \mu) \le 1 - \frac{\delta'}{2}.$$
Since $W \succeq 0$, we have $P_B W P_B \succeq 0$ and therefore $\|P_B W P_B\|_2 \le 1 - \frac{\delta'}{2}$. Setting $t = \lceil 2 \ln 2 / \delta' \rceil = O(1)$, the probability that a uniformly random $(t+1)$-vertex walk $(v_0, \dots, v_t)$ on $W$ stays entirely inside $B$ is
$$\frac{1}{N_E} \langle \mathbf{1}, (P_B W)^t P_B \mathbf{1} \rangle = \frac{1}{N_E} \langle P_B \mathbf{1}, (P_B W P_B)^t P_B \mathbf{1} \rangle \le \|P_B W P_B\|_2^t \cdot \frac{\|P_B \mathbf{1}\|_2^2}{N_E} \le \left(1 - \frac{\delta'}{2}\right)^t \le e^{-\delta' t / 2} \le \frac{1}{2}.$$
Define the non-adaptive verifier $V$ to pick one of the $R := N_E \cdot (8^6)^t = m \cdot (\log_2 m)^{O(1)}$ walks uniformly at random (note $R \ge N_E \ge 10 R_0' = \Omega(m)$) and accept iff $V_0$ accepts at all $t + 1$ vertices. Then $V$ runs in deterministic $\mathrm{poly}(m)$ time, queries $q_V := (t + 1) q_0 = O(1)$ proof bits (fixed by the walk index), and has completeness $1$ and soundness $\le 1/2$.

---

## 4. Proof of Theorem 1 and Corollary 1

Pick positive integers $a, b \in \mathbb{N}_{\ge 1}$ such that
$$c < \frac{a}{b} < c + \frac{c^2 \epsilon}{2},$$
and write $\delta := \frac{a}{b} - c \in \left(0, \frac{c^2 \epsilon}{2}\right)$. Set $D = \lfloor (a + b - 1)/b \rfloor$, $C = 5 D$, and $\epsilon' := \frac{c\epsilon}{4(1 + c + \delta)} > 0$.

Let $V$ be the non-adaptive quasilinear PCP verifier from §3 with parameters $(l, R, q_V)$ where $l, R = m \cdot (\log_2 m)^{O(1)}$, $R = \Omega(m)$, and $q_V = O(1)$. Fix a threshold $m_0$ (depending on $c, \epsilon, \tilde{\gamma}$ in Theorem 1, or on $c, \epsilon, \gamma_1, \gamma_2, n_0, k_C$ in Corollary 1) large enough that all asymptotic inequalities below hold for every $m \ge m_0$. Also fix an integer $n_{\mathrm{fix}} \ge 2$ large enough that $k_C(n_{\mathrm{fix}}) \ge 2$ and $n_{\mathrm{fix}} \ge 2 k_C(n_{\mathrm{fix}})$ (which exists since $k_C(n) = \Theta((\log_2 n)^c) = o(n)$ and $k_C(n) \to \infty$), together with the fixed simple gadget graphs $G_{\mathrm{yes}} := K_{2 k_C(n_{\mathrm{fix}})} \sqcup \overline{K_{n_{\mathrm{fix}} - 2 k_C(n_{\mathrm{fix}})}}$ ($\omega = 2 k_C(n_{\mathrm{fix}})$) and $G_{\mathrm{no}} := \overline{K_{n_{\mathrm{fix}}}}$ ($\omega = 1 < k_C(n_{\mathrm{fix}})$). For the finitely many $m < m_0$ (noting $m > |x| \ge 0$, so $m \ge 1$), decide $C(x)$ deterministically by brute force over all at most $2^{2m} = O(1)$ witness assignments (a fan-in-$\le 2$ circuit of $m$ gates has at most $m + 1 \le 2m$ connected nondeterministic input wires, or at most $2m$ including disconnected gates) and output $G_{\mathrm{yes}}$ or $G_{\mathrm{no}}$.

For $m \ge m_0$:

1. **Deterministic prime selection.** Let $x := (10 R)^{1/(a+b)}$. Because $R = \Omega(m)$, we have $x \to \infty$ as $m \to \infty$; choose $m_0$ so that $x \ge C b + 2$. By Bertrand's postulate, there is a prime $q$ strictly between $\lceil x \rceil$ and $2\lceil x \rceil$; find the smallest such prime $q$ by deterministic trial division in $O(q^{3/2}) \le \mathrm{poly}(m)$ time. Then $q > C b$, $M := q^{a+b} > 10 R$, and since $q \le 2\lceil x \rceil - 1 < 2x + 1 \le 3x$, we have
   $$10 R < M \le 3^{a+b} \cdot 10 R = O(R) = m \cdot (\log_2 m)^{O(1)}.$$
   Set
   $$s := q^b = \Theta\!\left(m^{\frac{b}{a+b}} (\log_2 m)^{O(1)}\right), \qquad k := C q^a = \Theta\!\left(m^{\frac{a}{a+b}} (\log_2 m)^{O(1)}\right),$$
   noting that $k \to \infty$ as $m \to \infty$ (since $R = \Omega(m)$).

2. **Deterministic table $T$.** Construct the Vandermonde Subspace Disperser $G_{\mathrm{disp}} = (L, R_0, E)$ of Lemma A in deterministic time $\mathrm{poly}(m)$. Let $T$ have $k$ rows indexed by $i = (j, u) \in L = [C] \times U$, where row $i$ lists the $s$ coin values $\{\phi(u + y) : y \in W_j\} \subseteq \{0, \dots, R - 1\}$ (keeping all $s$ entries as a tuple even if $\phi$ produces duplicates).

3. **Deterministic $k$-partite graph $G$.** Construct the simple $k$-partite graph $G$ with parts indexed by $L$. Because $V$ is non-adaptive, each row $i \in L$ determines a fixed list of $q_V s$ proof coordinates queried across the $s$ simulations of $V$ on row $i$. Include a vertex in part $i$ for every answer tuple $\alpha \in \{0, 1\}^{q_V s}$ that (i) assigns identical bits to all repeated occurrences of the same proof coordinate within row $i$, and (ii) causes $V$ to accept in all $s$ simulations on row $i$. Connect two vertices in distinct parts by an edge iff they assign identical bits to every shared proof coordinate.
   - *Size & construction time:* $N := |V(G)| \le k \cdot 2^{q_V s}$, so $\log_2 \max(N, 1) \le \log_2 k + q_V s = O\bigl(m^{\frac{b}{a+b}} (\log_2 m)^{O(1)}\bigr)$ (covering $N = 0$). Checking consistency across all $\binom{N}{2}$ pairs takes deterministic time $\mathrm{poly}(m, k, 2^{q_V s}) = 2^{O(q_V s)}$.
   - *Completeness:* If $C(x)$ accepts, let $h \in \{0, 1\}^l$ be an accepting proof. For each row $i \in L$, restricting $h$ to row $i$'s queried coordinates produces a vertex satisfying (i) and (ii); all $k$ vertices agree on every shared coordinate and thus form a $k$-clique. Hence $\omega(G) = k$ (and in particular $N \ge k \ge 1$).
   - *Soundness:* If $C(x)$ rejects, let $Q$ be any clique in $G$. Since $G$ is $k$-partite, the vertices of $Q$ occupy $|Q|$ distinct parts. By condition (i) within each vertex and pairwise adjacency across distinct parts, all vertices in $Q$ agree on every proof coordinate queried by any vertex of $Q$. Completing this partial assignment with $0$s on all unqueried coordinates yields a single proof $h' \in \{0, 1\}^l$ accepted by $V$ on all $s$ entries of every row $i$ represented in $Q$. Thus $\phi(\Gamma(i)) \subseteq B_{h'} := \{w \in \{0, \dots, R - 1\} : V(x, C, h', w) = 1\}$ for all $|Q|$ such rows. Since $|B_{h'}| \le R/2$, Lemma A yields $|Q| < k/4$. Hence $\omega(G) < k/4$.

4. **Exact power-of-two sizing and graph-join amplification (no universal vertices, no real-analytic rounding).**
   For rational $c = p_c / q_c \in \mathbb{Q}_{>0}$ ($p_c, q_c \in \mathbb{N}_{\ge 1}$) and arbitrary fixed real $\gamma > 0$, hardcode in the reduction one fixed rational constant $\tilde{\gamma} = g_1 / g_2 \in \mathbb{Q}_{>0}$ ($g_1, g_2 \in \mathbb{N}_{\ge 1}$) satisfying
   $$\gamma < \tilde{\gamma} < \frac{5}{4}\gamma \iff \frac{4}{5}\tilde{\gamma} < \gamma < \tilde{\gamma}.$$
   (Such a $\tilde{\gamma}$ exists by density of $\mathbb{Q}$ in $\mathbb{R}$, and since it is a single fixed constant, no computability assumption on $\gamma$ is needed.)

   Compute deterministically the smallest positive integer $L \in \mathbb{N}_{\ge 1}$ satisfying
   $$L^{p_c} \cdot g_1^{q_c} \ge (3 k g_2)^{q_c}, \qquad \text{i.e., } L = \left\lceil \left(\frac{3k}{\tilde{\gamma}}\right)^{q_c/p_c} \right\rceil.$$
   Using exact integer arithmetic (doubling $\ell = 1, 2, 4, \dots$ until $\ell^{p_c} g_1^{q_c} \ge (3 k g_2)^{q_c}$, followed by binary search on $(\ell/2, \ell]$), every tested integer has bit-length $O((p_c + q_c) \log(k g_2)) = O(\log k)$, so $L$ is computed exactly in deterministic time $\mathrm{poly}(\log k) \le \mathrm{poly}(m)$ with zero floating-point operations and zero Table-Maker's Dilemma.

   Set $N' := 2^L$ (so $\log_2 N' = L$ is exact) and $t := 7$.
   - *Bounds on $k_C(N') = \lfloor \gamma L^{p_c/q_c} \rfloor$:* From $L^{p_c/q_c} \ge 3k / \tilde{\gamma}$ and $\gamma > \frac{4}{5}\tilde{\gamma}$, we get $\gamma L^{p_c/q_c} > \frac{12}{5} k$, so $k_C(N') > \frac{12}{5} k - 1 \ge \frac{23}{10} k = 2.3 k$ for all $k \ge 10$. Conversely, by minimality of $L$, $(L - 1)^{p_c/q_c} < 3k / \tilde{\gamma}$, so (using $\gamma < \tilde{\gamma}$)
     $$k_C(N') \le \gamma L^{p_c/q_c} < \tilde{\gamma} L^{p_c/q_c} < 3k \left(1 + \left(\frac{\tilde{\gamma}}{3k}\right)^{q_c/p_c}\right)^{p_c/q_c} \le \frac{31}{10} k = 3.1 k$$
     for all $m \ge m_0$ (since $k \to \infty$ implies $\bigl(1 + (\tilde{\gamma}/(3k))^{q_c/p_c}\bigr)^{p_c/q_c} \to 1 < 31/30$; equivalently, $10^{q_c} g_1^{q_c} L^{p_c} \le (31 k g_2)^{q_c}$). In particular, $2.3 k \le k_C(N') \le 3.1 k$ and $k_C(N') \ge 23 \ge 2$. (Notice the reduction never needs to evaluate $k_C(N')$ itself.)
   - *Enough room $7N \le N'$:* Since $\frac{a}{c(a+b)} = \frac{b + b\delta/c}{a+b} > \frac{b}{a+b}$, we have
     $$\log_2 N' = L \ge \left(\frac{3k}{\tilde{\gamma}}\right)^{1/c} = \Theta\!\left(m^{\frac{b + b\delta/c}{a+b}}(\log_2 m)^{O(1)}\right) \gg \log_2 7 + \log_2 \max(N, 1),$$
     so $7N \le 2^L = N'$ for all $m \ge m_0$.
   - *Graph-join construction:* Let $G^{\vee t}$ denote the $t$-fold graph join of $G$ (consisting of $t$ vertex-disjoint copies $G_1, \dots, G_t$ of $G$, with all edges placed between $V(G_i)$ and $V(G_j)$ for all $1 \le i < j \le t$). Clearly $G^{\vee t}$ is a simple graph on $tN$ vertices with $\omega(G^{\vee t}) = t \cdot \omega(G)$ (every clique $Q$ satisfies $|Q| = \sum_{i=1}^t |Q \cap V(G_i)| \le t \omega(G)$, and taking $t$ copies of a maximum clique attains $t \omega(G)$; when $N = 0$, $G^{\vee t} = \emptyset$ and $\omega(G^{\vee t}) = 0$). Form the simple $N'$-vertex graph by taking the disjoint union with $N' - 7N$ isolated vertices:
     $$G' := G^{\vee 7} \sqcup \overline{K_{N' - 7N}}.$$
     Then $|V(G')| = N'$ and $\omega(G') = \max\bigl(7\omega(G),\, \mathbf{1}_{N' > 7N}\bigr)$:
     - YES instance: $C(x)$ accepts, so $\omega(G) = k \ge 1$ (hence $N \ge k \ge 1$) and
       $$\omega(G') = 7k > 6.2k \ge 2 k_C(N');$$
     - NO instance: $\omega(G) < k/4$. If $N = 0$, then $\omega(G') = 1 < 23 \le 2.3 k \le k_C(N')$; if $N \ge 1$, then $\omega(G') = 7\omega(G) < \frac{7}{4} k = 1.75 k < 2.3 k \le k_C(N')$.

5. **Running time.** Computing $L$ takes deterministic time $\mathrm{poly}(\log k) \le \mathrm{poly}(m)$, and constructing $T$, $G$, and $G' = G^{\vee 7} \sqcup \overline{K_{N' - 7N}}$ deterministically takes time $\mathrm{poly}(N') = 2^{O(L)} = 2^{O(k^{1/c})} = 2^{m^{\frac{1+\delta/c}{1+c+\delta} + o(1)}}$. Running Challenge 2's algorithm on $G'$ takes time
   $$O\!\left((N')^{k_C(N')^{1-\epsilon}}\right) = 2^{O(L \cdot k^{1-\epsilon})} = 2^{O(k^{1/c + 1 - \epsilon})} = 2^{m^{\alpha + o(1)}},$$
   where
   $$\alpha = \frac{a}{a+b}\!\left(\frac{1}{c} + 1 - \epsilon\right) = \frac{b(c+\delta)}{b(1+c+\delta)} \cdot \frac{1 + c - c\epsilon}{c} = 1 - \frac{c\epsilon - \delta/c + \delta\epsilon}{1 + c + \delta}.$$
   Since $0 < \delta < c^2 \epsilon / 2$, we have $\delta/c < c\epsilon/2$, so $c\epsilon - \delta/c + \delta\epsilon > c\epsilon/2$ and hence $\alpha < 1 - \frac{c\epsilon}{2(1+c+\delta)} = 1 - 2\epsilon'$. Moreover $\frac{1+\delta/c}{1+c+\delta} < \alpha$ because $1 - \epsilon > 0$. Thus both the deterministic reduction and the Challenge 2 call run in time $O(2^{m^{1-\epsilon'}})$. $\square$

**Corollary 1 (Arbitrary real $c, \gamma_1, \gamma_2 > 0$ and $\mathrm{poly}(n)$-time-computable $k_C : \mathbb{N} \to \mathbb{N}$).**
Let $c > 0$, $\epsilon \in (0, 1)$, and $0 < \gamma_1 \le \gamma_2$ be **arbitrary real constants** (even uncomputable), and let $k_C : \mathbb{N} \to \mathbb{N}$ be any fixed **integer-valued** function computable in deterministic $\mathrm{poly}(n)$ time (which includes $\mathrm{poly}(\log n)$-time-computable functions) satisfying $\gamma_1 (\log_2 n)^c \le k_C(n) \le \gamma_2 (\log_2 n)^c$ for all $n \ge n_0$ (possibly non-monotone or oscillating). Note that Steps 1–3 above depend only on fixed integers $a, b$ satisfying $c < a/b < c + c^2 \epsilon / 2$ and require no computability of $c, \gamma_1, \gamma_2$. Replacing Step 4 of Theorem 1 by the following deterministic search gives the exact same conclusions:
- Choose $m_0$ large enough that for all $m \ge m_0$: (i) $k \ge 10$ and $k > \max_{n < n_0} k_C(n)$; (ii) setting $L_1 := \lceil (k / \gamma_1)^{1/c} \rceil$, we have $2^{L_1} \ge n_0$ and $\bigl(1 + (\gamma_1 / k)^{1/c}\bigr)^c \le 2$; and (iii) setting $T_{\max} := \lceil 4\gamma_2 / \gamma_1 \rceil = O(1)$, we have $L_1 \ge \log_2 \max(T_{\max} N, 1)$ (possible because $\log_2 \max(T_{\max} N, 1) = O(m^{\frac{b}{a+b}}(\log_2 m)^{O(1)}) \ll (k/\gamma_1)^{1/c} = \Theta(m^{\frac{b + b\delta/c}{a+b}}(\log_2 m)^{O(1)})$).
- **Deterministic $L$-search:** Evaluate $k_C(2^\ell)$ sequentially for $\ell = 1, 2, 3, \dots$ in deterministic time $\mathrm{poly}(2^\ell)$ (making zero use of $c, \gamma_1, \gamma_2$, or $n_0$). For each $\ell$, compute the exact integer $t_\ell := \lceil 2 k_C(2^\ell) / k \rceil = \lfloor (2 k_C(2^\ell) + k - 1) / k \rfloor$ and halt at the **first** integer $L \ge 1$ satisfying both
  $$k_C(2^L) \ge k \qquad \text{and} \qquad 2^L \ge t_L \cdot N.$$
- *Guaranteed termination at $L \le L_1$:* At $\ell = L_1$, since $2^{L_1} \ge n_0$ and $L_1 \ge (k/\gamma_1)^{1/c}$, we have $k_C(2^{L_1}) \ge \gamma_1 L_1^c \ge k$. Moreover, $k_C(2^{L_1}) \le \gamma_2 L_1^c \le \gamma_2 \bigl((k/\gamma_1)^{1/c} + 1\bigr)^c = \frac{\gamma_2}{\gamma_1} k \bigl(1 + (\gamma_1/k)^{1/c}\bigr)^c \le \frac{2\gamma_2}{\gamma_1} k$, so $t_{L_1} = \lceil 2 k_C(2^{L_1}) / k \rceil \le \lceil 4\gamma_2 / \gamma_1 \rceil = T_{\max}$, whence $2^{L_1} \ge T_{\max} N \ge t_{L_1} N$. Thus the search halts at some $L \le L_1 = \Theta(k^{1/c})$.
- *Bounds on $k_C(N')$ and $t$:* Set $N' := 2^L$ and $t := t_L = \lceil 2 k_C(N') / k \rceil$. Since $k_C(N') \ge k > \max_{n < n_0} k_C(n)$, we automatically have $N' \ge n_0$, and hence (as $L \le L_1$)
  $$k \le k_C(N') \le \gamma_2 L^c \le \gamma_2 L_1^c \le \frac{2\gamma_2}{\gamma_1} k = O(k), \qquad 2 \le t \le T_{\max} = O(1), \qquad k_C(N') \ge 10 \ge 2.$$
- *Graph-join construction:* Output the simple $N'$-vertex graph $G' := G^{\vee t} \sqcup \overline{K_{N' - tN}}$ (well-defined since $2^L \ge t N$). Then $\omega(G') = \max\bigl(t \omega(G),\, \mathbf{1}_{N' > tN}\bigr)$:
  - YES instance: $\omega(G) = k \ge 1$ (so $N \ge k \ge 1$), hence $\omega(G') = t k \ge 2 k_C(N')$;
  - NO instance: $\omega(G) < k/4$. If $N = 0$, then $\omega(G') = 1 < 10 \le k \le k_C(N')$; if $N \ge 1$, then $t < \frac{2 k_C(N')}{k} + 1$ and $k \le k_C(N')$ give
    $$\omega(G') = t \omega(G) < \frac{t k}{4} < \frac{2 k_C(N') + k}{4} \le \frac{3}{4} k_C(N') < k_C(N').$$
- *Running time:* Since computing $k_C(2^\ell)$ takes time $\le C_0 (2^\ell)^d$ for constants $C_0, d$, summing over $\ell = 1, \dots, L$ takes time $\sum_{\ell=1}^L \mathrm{poly}(2^\ell) = \mathrm{poly}(2^L) = \mathrm{poly}(N')$ (checking $k_C(2^\ell) \ge k$ and $2^\ell \ge t_\ell N$ takes time $\mathrm{poly}(L, \log \max(N, 1)) \le \mathrm{poly}(N')$ since $k_C(2^\ell) \le \max(\max_{n < n_0} k_C(n), \gamma_2 L_1^c) = O(k)$). Constructing $G'$ takes time $\mathrm{poly}(N') = 2^{O(L)} \le 2^{O(L_1)} = 2^{O(k^{1/c})}$. Because $k_C(N') = O(k)$ and $L \le L_1 = O(k^{1/c})$, the Challenge 2 call takes time $O\bigl((N')^{k_C(N')^{1-\epsilon}}\bigr) = 2^{O(L_1 \cdot k^{1-\epsilon})} = 2^{m^{\alpha + o(1)}} = O(2^{m^{1-\epsilon'}})$. $\square$

---

## 5. References

- N. Alon, U. Feige, A. Wigderson, and D. Zuckerman (1995), *Derandomized graph products*, Comput. Complexity **5**(1):60–75.
- E. Ben-Sasson and M. Sudan (2008), *Short PCPs with polylog query complexity*, SIAM J. Comput. **38**(2):551–607.
- I. Dinur (2007), *The PCP theorem by gap amplification*, J. ACM **54**(3), Art. 12.
- U. Feige and J. Kilian (1997), *On limited versus polynomial nondeterminism*, Chicago J. Theor. Comput. Sci. **1997**, Art. 1 (`doi:10.4086/cjtcs.1997.001`).
- O. Gabber and Z. Galil (1981), *Explicit constructions of linear-sized superconcentrators*, J. Comput. System Sci. **22**(3):407–420.
- O. Goldreich (1997), *A sample of samplers — a computational perspective on sampling*, ECCC TR97-020.
- V. Guruswami, C. Umans, and S. Vadhan (2009), *Unbalanced expanders and randomness extractors from Parvaresh–Vardy codes*, J. ACM **56**(4), Art. 20.
- S. Jimbo and A. Maruoka (1987), *Expanders obtained from affine transformations*, Combinatorica **7**(4):343–355.
- A. Polishchuk and D. A. Spielman (1994), *Nearly-linear size holographic proofs*, Proc. 26th STOC, pp. 194–203.
- D. Zuckerman (1996), *Simulating BPP using a general weak random source*, Algorithmica **16**(4–5):367–391 (and *Randomness-optimal oblivious sampling*, Random Struct. Algorithms **11**(4):345–367, 1997; *On unapproximable versions of NP-complete problems*, SIAM J. Comput. **25**(6):1293–1304, 1996).
- D. Zuckerman (2007), *Linear degree extractors and the inapproximability of max clique and chromatic number*, Theory of Computing **3**:103–128 (derandomizes Feige–Kilian 1998 *Chromatic Number*, not Feige–Kilian 1997).
