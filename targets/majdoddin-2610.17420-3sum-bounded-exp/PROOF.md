# Truly Subquadratic $3$-SUM over Every Finite Abelian Group of Bounded Exponent

## Primary Source & Exact Statement Settled

- **Verbatim Open Problem — Ruhollah Majdoddin**, *"Thin matrix products up to $D \le N^{0.172}$ and lossless reductions for 3SUM, Exact Triangle and APSP, with 3SUM over abelian groups and a dichotomy for coordinatewise problems"* (`arXiv:2610.17420v1`, Oct 12, 2026, `main.tex` §`g:sec:beyond`, L1985–1988):
  > **Problem (`g:prob:exponent`).** *Is 3SUM over every finite abelian group of bounded exponent, with $|G| \le n^{O(1)}$, solvable in time $n^{2-\delta}$ for a $\delta > 0$ that depends only on the exponent (given $\Hyp^{\det}(\eps,\gamma)$, or unconditionally)? The first open cases are $\mathbb{Z}_8^d$ and the mixed groups $\mathbb{Z}_4^d \times \mathbb{F}_2^d$ and $\mathbb{F}_2^d \times \mathbb{F}_3^d$.*
- **Classical Lineage:** Jafargholi–Viola (*CCC 2013*, `arXiv:1305.3827v1`), Abboud–Lewi–Williams (*2014*).
- **Black-Box Interface Used (`arXiv:2610.17420v1`):**
  - Let $\Hyp^{\det}(\varepsilon, \gamma)$ denote the statement that the detection version of Lopsided All-Edges Sparse Triangle $\Lop(N, D)$ with at most $N^2 / \sqrt{D}$ query pairs can be solved deterministically in time $C_{\mathcal{O}} N^2 / D^\gamma$ whenever $D \le N^\varepsilon$.
  - By `arXiv:2610.17420v1` Corollary `m:cor:explicit(b)`, $\Hyp^{\det}(1/14, 0.077)$ holds **unconditionally** (and `arXiv:2610.06783` Corollary 26 unconditionally gives $\Hyp^{\det}(1/18, 0.063)$).
  - By `arXiv:2610.17420v1` Lemma `g:lem:instance` and Lemma `g:lem:onecall`, given any finite abelian group $G$, sets $S_1, S_2, S_3 \subseteq G$ of size $\le n$, homomorphisms $\pi : G \to \Pi$ and $K : G \to \Gamma$, a subgroup $M \le \Gamma$ with $K(\ker \pi) \subseteq M \cong M_1 \times M_2$ ($|M_1| \ge |M_2|$, $D := |M| \ge 2$), block size $\sigma \ge 1$, and slot count $g' \ge |\mathfrak{B}_2|, |\mathfrak{B}_3|$ such that $D \le N^\varepsilon$ and $D^{1+\gamma} \le N$ (where $N := g' |M_1|$), there is a deterministic algorithm deciding whether there exist $x_i \in S_i$ with $x_1 + x_2 + x_3 = 0$ in $G$ (and returning a witness if so) in time
    $$O\!\left(n(T + r_G \log n) + (n|\mathfrak{B}_2| + |\Pq_0| + n|M_1|) T_M + J(C_{\mathcal{O}} N^2 / D^\gamma + N D) + (F + 1)\sigma(r_G + \log n)\right),$$
    where $|\Pq_0| \le n C_2 + (|S_2| + |S_3|) n / \sigma + Z(\pi)/\sigma^2$, $C_2 := |\pi(S_2)|$, $Z(\pi) := \#\{(x_1, x_2, x_3) \in \prod S_i : \pi(x_1+x_2+x_3)=0\}$, $F := \#\{\tau : v(\tau)\neq 0,\, K(v(\tau))=0\}$, $J := \lceil |W| / \lfloor N^2/\sqrt{D}\rfloor \rceil$ (with $|W| \le |\Pq_0|$), $T$ is the time to evaluate $\pi, K$, $T_M$ the time to add in $\Gamma$ and apply $M \cong M_1 \times M_2$, and $r_G$ is the number of cyclic factors of $G$.

*(Note: Unlike the deterministic greedy-row sketch noted in `2610.17420v1` `g:sec:beyond`, Theorem 1 below solves `g:prob:exponent` **completely, uniformly, and unconditionally** for **every** finite abelian group of bounded exponent $m$ — with zero Fourier transforms, zero small-bias sets, and a single uniform torsion-filtration lemma using randomized homomorphisms with deterministic abort caps giving zero false positives and deterministic worst-case running time!)*

---

## Main Result

**Theorem 1 (Truly Subquadratic $3$-SUM over Every Finite Abelian Group of Bounded Exponent).**
*Assume $\Hyp^{\det}(\varepsilon, \gamma)$ with $0 < \varepsilon, \gamma \le \frac{1}{2}$ (which holds unconditionally for $(\varepsilon, \gamma) = (\frac{1}{14}, 0.077)$). Fix any integer $m \ge 2$ with prime factorization $m = \prod_{i=1}^t p_i^{e_i}$ ($p_1 < \dots < p_t$ distinct primes, $e_i \ge 1$), let $E := \sum_{i=1}^t e_i = \Omega(m)$, and set*
$$\varepsilon_m \;:=\; \min\!\left(\varepsilon,\; \frac{1}{2 E}\right), \qquad \delta(m) \;:=\; \frac{\varepsilon_m \gamma}{2} \;>\; 0.$$
*For any fixed $c > 0$ and confidence constant $c_{\mathrm{conf}} \ge 1$, there exists a randomized Word-RAM algorithm that, given any finite abelian group $G$ of exponent dividing $m$ with $|G| \le n^c$ (presented as a direct product of cyclic factors $\prod_{j=1}^r \mathbb{Z}/m_j\mathbb{Z}$ with $m_j \mid m$, discarding any trivial factors $m_j = 1$ so $r \le \log_2 |G| \le c \log_2 n$, and solving $|G| = 1$ trivially in $O(n)$ time) and three lists $L_1, L_2, L_3 \subseteq G$ of size at most $n$, decides whether there exist $x_i \in L_i$ with $x_1 + x_2 + x_3 = 0$ in $G$ in **deterministic worst-case time***
$$O_{m, c, c_{\mathrm{conf}}, \varepsilon, \gamma, C_{\mathcal{O}}}\!\left(n^{2 - \delta(m)} (\log n)^5\right)$$
*(in particular, $O(n^{2 - \delta(m)/2})$, settling the literal $n^{2 - \delta}$ wording of `g:prob:exponent`!)*, *with:*
1. *(Unconditional zero false positives & explicit witness)* *Whenever the algorithm outputs `YES`, it returns a verified triple $(x_1, x_2, x_3) \in L_1 \times L_2 \times L_3$ with $x_1 + x_2 + x_3 = 0$ in $G$.*
2. *(One-sided Monte Carlo completeness)* *On every `YES` instance, the algorithm returns `YES` (with witness) with probability at least $1 - n^{-c_{\mathrm{conf}}}$ for all $n \ge n_0(m, c, c_{\mathrm{conf}}, \varepsilon, \gamma)$.*

*(In particular, with the unconditional $\Hyp^{\det}(\frac{1}{14}, 0.077)$ of `arXiv:2610.17420v1`, every finite abelian group of exponent dividing $m$ with $\Omega(m) \le 7$ — including all three explicit first open cases $\mathbb{Z}_8^d$, $\mathbb{Z}_4^d \times \mathbb{F}_2^d$, and $\mathbb{F}_2^d \times \mathbb{F}_3^d$, as well as $\mathbb{Z}_{15}^d$ and $\mathbb{Z}_{210}^d$ — is solved in unconditional deterministic worst-case time $O(n^{1.99725} (\log n)^5) \le O(n^{1.99726})$, and every $m$ with $\Omega(m) \ge 8$ in $O_m(n^{2 - 0.077/(4\Omega(m))} (\log n)^5) \le O_m(n^{2 - 0.077/(8\Omega(m))})$!)*

---

## 1. Torsion Filtration & Exact Random-Homomorphism Lemma

Decompose $G$ by the structure theorem (via CRT on each cyclic factor $\mathbb{Z}/m_j \mathbb{Z}$) as
$$G \;\cong\; \prod_{i=1}^t G_{p_i}, \qquad G_{p_i} \;\cong\; \prod_{\ell=1}^{e_i} \left(\mathbb{Z}/p_i^\ell \mathbb{Z}\right)^{d_{i, \ell}},$$
with total rank $r_G = \sum_{i, \ell} d_{i, \ell} \le \log_2 |G| \le c \log_2 n$. (If some prime $p_i \mid m$ does not divide $|G|$, $G_{p_i} = \{0\}$; drop any such prime from the product, which can only decrease $t$ and $E$ — or simply note $G_{p_i}[p_i^0] = \{0\}$ and work with the primes dividing $|G|$.) Assume without loss of generality that every $G_{p_i}$ is nontrivial ($i = 1, \dots, t$).

Let $\mathcal{A} := \prod_{i=1}^t \{0, \dots, e_i\}$ with coordinatewise order $\le$, write $|\mathbf{a}| := \sum_{i=1}^t a_i$, and put $\mathbf{0} := (0, \dots, 0)$, $\mathbf{e} := (e_1, \dots, e_t)$, and $L_G := |\mathcal{A}| - 1 = \prod_{i=1}^t (e_i + 1) - 1$. For each $\mathbf{a} \in \mathcal{A}$, define the **torsion subgroup**
$$G_{\mathbf{a}} \;:=\; \prod_{i=1}^t G_{p_i}[p_i^{a_i}], \qquad\text{where } G_{p_i}[p_i^{a_i}] := \{x \in G_{p_i} : p_i^{a_i} x = 0\}.$$
Every nonzero $v = (v_1, \dots, v_t) \in G \setminus \{0\}$ has a unique **order type** $\mathbf{a}(v) = (a_1(v), \dots, a_t(v)) \in \mathcal{A} \setminus \{\mathbf{0}\}$ such that the exact order of $v_i$ in $G_{p_i}$ is $p_i^{a_i(v)}$ (with $a_i(v) = 0 \iff v_i = 0$). Clearly $v \in G_{\mathbf{a}} \iff \mathbf{a}(v) \le \mathbf{a}$ coordinatewise.

### Lemma 1 (Exact Order-Survival Probabilities of Uniform Homomorphisms)

*Fix $i \in \{1, \dots, t\}$ and write $p := p_i$, $e := e_i$. Let $\mathcal{H}_i := \mathrm{Hom}(G_{p_i}, \mathbb{Z}/p^e \mathbb{Z})$, which is isomorphic to $\prod_{\ell=1}^e \big(p^{e-\ell} \mathbb{Z}/p^e \mathbb{Z}\big)^{d_{i,\ell}}$ (so a uniformly random $u \in \mathcal{H}_i$ chooses, independently for each coordinate of order $p^\ell$, a uniform $\tilde{\alpha} \in \mathbb{Z}/p^\ell \mathbb{Z}$ and sets $\alpha := p^{e-\ell} \tilde{\alpha} \bmod p^e$). Then:*
1. *For every $v_i \in G_{p_i}$ of exact order $p^a$ ($0 \le a \le e$), the random element $u(v_i) \in \mathbb{Z}/p^e \mathbb{Z}$ is **uniformly distributed** on $p^{e-a}(\mathbb{Z}/p^e\mathbb{Z}) \cong \mathbb{Z}/p^a \mathbb{Z}$.*
2. *Consequently, for every $r \in \{0, \dots, e\}$, $\Pr_{u \in \mathcal{H}_i}[u(v_i) \equiv 0 \pmod{p^r}] = p^{-\max(0, r - (e - a))}$. In particular:*
   - *$\Pr[u(v_i) \equiv 0 \pmod{p^e}] = p^{-a}$;*
   - *if $a \ge 1$, then $\Pr[u(v_i) \equiv 0 \pmod{p^{e-1}}] = p^{-(a-1)}$ and $\Pr[u(v_i) \equiv 0 \pmod{p^e} \mid u(v_i) \equiv 0 \pmod{p^{e-1}}] = p^{-1}$.*
3. *For every $\mathbf{s} \in \mathcal{A}$, every $y \in G_{\mathbf{s}}$, and every $r \in \{0, \dots, e\}$, the value $u(y_i) \bmod p^r$ lies in $p^{\max(0, e - s_i)}(\mathbb{Z}/p^r \mathbb{Z})$, which has cardinality $p^{\max(0, r - (e - s_i))}$ (in particular, at most $p^{s_i}$ for $r = e$, and at most $p^{\max(0, s_i - 1)}$ for $r = e - 1$).*

*Proof.* (1) Since $p^a v_i = 0$, we have $p^a u(v_i) = u(p^a v_i) = 0$ in $\mathbb{Z}/p^e\mathbb{Z}$, so $u(v_i) \in p^{e-a}(\mathbb{Z}/p^e\mathbb{Z})$ always (this settles $a = 0$). For $a \ge 1$, because $v_i$ has exact order $p^a$, $p^{a-1} v_i \neq 0$, so there exists a coordinate $j^*$ in some cyclic factor $\mathbb{Z}/p^\ell \mathbb{Z}$ with $p^a v_{i,j^*} \equiv 0 \pmod{p^\ell}$ and $p^{a-1} v_{i,j^*} \not\equiv 0 \pmod{p^\ell}$. Thus $\ell \ge a$ and $v_{i,j^*} = p^{\ell - a} w$ with $p \nmid w$. The contribution of coordinate $j^*$ to $u(v_i)$ is
$$\alpha_{j^*} v_{i,j^*} \;=\; (p^{e-\ell} \tilde{\alpha}_{j^*})(p^{\ell-a} w) \;\equiv\; p^{e-a} (\tilde{\alpha}_{j^*} w) \pmod{p^e}.$$
Since $\tilde{\alpha}_{j^*}$ is uniform on $\mathbb{Z}/p^\ell \mathbb{Z}$, its reduction mod $p^a$ is uniform on $\mathbb{Z}/p^a \mathbb{Z}$; multiplying by the unit $w \bmod p^a$ preserves uniformity. Because all other coordinates contribute elements of the subgroup $p^{e-a}(\mathbb{Z}/p^e\mathbb{Z})$ independently of $\tilde{\alpha}_{j^*}$, the total sum $u(v_i)$ is uniform on $p^{e-a}(\mathbb{Z}/p^e\mathbb{Z})$.

(2) Immediate from (1): $p^{e-a}(\mathbb{Z}/p^e\mathbb{Z})$ has $p^a$ elements, and its subgroup annihilated by reduction mod $p^r$ consists of multiples of $p^{\max(e-a, r)}$, which has size $p^{e - \max(e-a, r)} = p^{\min(a, e-r)}$; the ratio is $p^{\min(a, e-r) - a} = p^{-\max(0, r - (e-a))}$. The conditional probability follows since $u(v_i) \equiv 0 \pmod{p^e}$ implies $u(v_i) \equiv 0 \pmod{p^{e-1}}$ and $\frac{p^{-a}}{p^{-(a-1)}} = p^{-1}$.

(3) Since $y \in G_{\mathbf{s}}$, the order $p^a$ of $y_i$ satisfies $a \le s_i$, so $u(y_i) \in p^{e-a}(\mathbb{Z}/p^e\mathbb{Z}) \subseteq p^{e-s_i}(\mathbb{Z}/p^e\mathbb{Z})$; reducing mod $p^r$ maps into $p^{\min(r, e-s_i)}(\mathbb{Z}/p^r\mathbb{Z})$ of size $p^{r - \min(r, e-s_i)} = p^{\max(0, r - (e-s_i))}$. $\square$

### Lemma 2 (Heavy-Layer One-Call Solver)

*Let $\mathbf{s} \in \mathcal{A} \setminus \{\mathbf{0}\}$, let $D_* := \lfloor n^{\varepsilon_m} \rfloor \ge 2$, $g_* := \lceil D_*^{\gamma/2}\rceil$, and $\sigma_* := \lfloor \sqrt{D_* / g_*}\rfloor \ge 1$, assuming $\sigma_* D_*^{E-1} \le n^{1/2}$. Pick any $i_1 \in \{1, \dots, t\}$ with $s_{i_1} \ge 1$, put $p_* := p_{i_1}$, let $q_{i_1} := \lfloor \varepsilon_m \log_{p_*} n \rfloor$ (so $D := p_*^{q_{i_1}} \in (D_*/p_*, D_*]$), set **$\sigma := \lfloor \sqrt{D / g_*}\rfloor$** (sharing the same denominator $g_*$, so $D \le D_* \implies \sigma \le \sigma_*$ holds **unconditionally for every $n$**, $\sigma \le \sqrt{D}$, and $\sigma_* \le 2\sqrt{m}\,\sigma$ whenever $\sigma \ge 1$), and for each $i \neq i_1$ with $s_i \ge 1$ let $q_i := \lceil \log_{p_i} D \rceil$ (so $D \le p_i^{q_i} < p_i D$; set $q_i = 0$ if $s_i = 0$). Suppose $S_1, S_2, S_3 \subseteq G$ are deduplicated sets of size $\le n$ such that:*
1. *(Lower-layer lightness)* *For every $\mathbf{a} \in \mathcal{A} \setminus \{\mathbf{0}\}$ with $\mathbf{a} < \mathbf{s}$ (strictly below $\mathbf{s}$),*
   $$T(G_{\mathbf{a}}) \;:=\; \#\{(x_1, x_2, x_3) \in S_1 \times S_2 \times S_3 : 0 \neq x_1 + x_2 + x_3 \in G_{\mathbf{a}}\} \;\le\; \sigma_* D_*^{|\mathbf{a}| - 1} n^2.$$
2. *(Balanced heavy $G_{\mathbf{s}}$-cosets)* *There exist integers $s_1, s_2, s_3 \ge \sigma_* D_*^{|\mathbf{s}| - 1}$ with $s_1 = \min(s_1, s_2, s_3)$ such that every nonempty coset $S_j \cap (r + G_{\mathbf{s}})$ satisfies $s_j \le |S_j \cap (r + G_{\mathbf{s}})| < 2 s_j$ (for $j = 1, 2, 3$).*

*Then, assuming $\Hyp^{\det}(\varepsilon, \gamma)$, there is a randomized Word-RAM algorithm (making at most $\lceil (c_{\mathrm{conf}} + 1) \log_2 n \rceil$ calls to $\Hyp^{\det}$) that decides whether $S_1 + S_2 + S_3 \ni 0$ in **deterministic worst-case time** $O_{m, c, c_{\mathrm{conf}}, \varepsilon, \gamma, C_{\mathcal{O}}}(n^{2 - \delta(m)} (\log n)^2)$, with unconditional zero false positives (outputs a verified witness on `YES`) and completeness $\ge 1 - n^{-(c_{\mathrm{conf}} + 1)}$.*

*Proof.*
Let $s_{\min} := s_1$. By (2), every pair $(x_2, x_3) \in S_2 \times S_3$ has fewer than $2 s_{\min}$ elements $x_1 \in S_1$ with $x_1 + x_2 + x_3 \in G_{\mathbf{s}}$, so $T(G_{\mathbf{s}}) \le 2 s_{\min} n^2$. Also, for $j \in \{2, 3\}$, the number of nonempty $G_{\mathbf{s}}$-cosets in $S_j$ is at most $|S_j| / s_j \le n / s_{\min}$.

Set
$$k \;:=\; \left\lceil \frac{\log_{p_*}\!\big(s_{\min} / (\sigma D^{|\mathbf{s}| - 1})\big)}{s_{i_1}} \right\rceil \;\ge\; 0$$
(well-defined since $s_{\min} \ge \sigma D^{|\mathbf{s}| - 1}$). Thus $\frac{s_{\min}}{\sigma D^{|\mathbf{s}| - 1}} \le p_*^{k s_{i_1}} < p_*^{s_{i_1}} \cdot \frac{s_{\min}}{\sigma D^{|\mathbf{s}| - 1}}$.

In each independent trial (repeat up to $T_{\mathrm{rep}} := \lceil (c_{\mathrm{conf}} + 1) \log_2 n \rceil$ trials):
- Sample independently and uniformly:
  - $w_1, \dots, w_k \in \mathcal{H}_{i_1}$,
  - $u_{i, 1}, \dots, u_{i, q_i} \in \mathcal{H}_i$ for every $i \in \{1, \dots, t\}$ (taking $q_i = 0$ if $s_i = 0$).
- Define homomorphisms $\pi : G \to \Pi$ and $K : G \to \Gamma$ by:
  $$\pi(x) \;:=\; \Big(x \bmod G_{\mathbf{s}},\; \big(w_j(x_{i_1})\big)_{j=1}^k,\; \big(u_{i_1, j}(x_{i_1}) \bmod p_*^{e_{i_1}-1}\big)_{j=1}^{q_{i_1}},\; \big(u_{i, j}(x_i)\big)_{i \neq i_1,\, j=1}^{q_i}\Big),$$
  $$K(x) \;:=\; \Big(x \bmod G_{\mathbf{s}},\; \big(w_j(x_{i_1})\big)_{j=1}^k,\; \big(u_{i_1, j}(x_{i_1})\big)_{j=1}^{q_{i_1}},\; \big(u_{i, j}(x_i)\big)_{i \neq i_1,\, j=1}^{q_i}\Big),$$
  where $\Pi := (G / G_{\mathbf{s}}) \times (\mathbb{Z}/p_*^{e_{i_1}}\mathbb{Z})^k \times (\mathbb{Z}/p_*^{e_{i_1}-1}\mathbb{Z})^{q_{i_1}} \times \prod_{i \neq i_1} (\mathbb{Z}/p_i^{e_i}\mathbb{Z})^{q_i}$ and $\Gamma$ replaces $\mathbb{Z}/p_*^{e_{i_1}-1}\mathbb{Z}$ by $\mathbb{Z}/p_*^{e_{i_1}}\mathbb{Z}$.

Let us verify every requirement of `2610.17420v1` Lemma `g:lem:onecall`:

1. **Middle group $M$:** If $x \in \ker \pi$, then all components of $K(x)$ vanish except possibly $u_{i_1, j}(x_{i_1})$, which satisfy $u_{i_1, j}(x_{i_1}) \equiv 0 \pmod{p_*^{e_{i_1}-1}}$, hence lie in $p_*^{e_{i_1}-1}(\mathbb{Z}/p_*^{e_{i_1}}\mathbb{Z}) \cong \mathbb{F}_{p_*}$. Therefore $K(\ker \pi) \subseteq M := \{0\} \times \{0\} \times (p_*^{e_{i_1}-1}\mathbb{Z}/p_*^{e_{i_1}}\mathbb{Z})^{q_{i_1}} \times \{0\} \cong \mathbb{F}_{p_*}^{q_{i_1}}$, of exact cardinality $D = p_*^{q_{i_1}}$. Split $M \cong M_1 \times M_2 := \mathbb{F}_{p_*}^{\lceil q_{i_1}/2\rceil} \times \mathbb{F}_{p_*}^{\lfloor q_{i_1}/2\rfloor}$, so $\sqrt{D} \le |M_1| \le \sqrt{p_* D}$ and $|M_1| \ge |M_2|$.

2. **Number of nonempty $\pi$-classes ($C_2, C_3$):** Fix any nonempty $G_{\mathbf{s}}$-coset $z + G_{\mathbf{s}}$ in $S_j$ ($j \in \{2, 3\}$). For any $x \in z + G_{\mathbf{s}}$, writing $y := x - z \in G_{\mathbf{s}}$, $\pi(x)$ is shifted from $\pi(z)$ by the homomorphic values on $y$. By Lemma 1(3):
   - each $w_j(y_{i_1})$ takes at most $p_*^{s_{i_1}}$ values;
   - each $u_{i_1, j}(y_{i_1}) \bmod p_*^{e_{i_1}-1}$ takes at most $p_*^{s_{i_1}-1}$ values;
   - each $u_{i, j}(y_i)$ ($i \neq i_1$, $s_i \ge 1$) takes at most $p_i^{s_i}$ values.
   Hence each $G_{\mathbf{s}}$-coset splits into at most
   $$p_*^{k s_{i_1}} \cdot p_*^{q_{i_1}(s_{i_1}-1)} \cdot \prod_{i \neq i_1} p_i^{q_i s_i} \;\le\; \left(p_*^{s_{i_1}} \frac{s_{\min}}{\sigma D^{|\mathbf{s}|-1}}\right) \cdot D^{s_{i_1}-1} \cdot \prod_{i \neq i_1} (p_i D)^{s_i} \;\le\; m \cdot \frac{s_{\min}}{\sigma}$$
   $\pi$-classes! (Since $\prod_{i=1}^t p_i^{s_i} \le \prod_{i=1}^t p_i^{e_i} = m$.) Multiplying by at most $n / s_{\min}$ nonempty $G_{\mathbf{s}}$-cosets yields
   $$C_2,\; C_3 \;\le\; m \cdot \frac{n}{\sigma}.$$

3. **Expected $Z(\pi) - Z_0$ and $F$:** Every triple $\tau = (x_1, x_2, x_3)$ with $v = x_1 + x_2 + x_3 \neq 0$ and $\pi(v) = 0$ satisfies $v \in G_{\mathbf{s}} \setminus \{0\}$, so its exact order type $\mathbf{a} = \mathbf{a}(v)$ satisfies $\mathbf{0} \neq \mathbf{a} \le \mathbf{s}$. Let $Z_{\mathbf{a}}$ and $F_{\mathbf{a}}$ denote the contributions of type-$\mathbf{a}$ triples to $Z(\pi) - Z_0$ and $F$, respectively. Fix any type-$\mathbf{a}$ triple $\tau$:
   - **Case $\mathbf{a} = \mathbf{s}$ (at most $T(G_{\mathbf{s}}) \le 2 s_{\min} n^2$ triples):** By independence of all rows and Lemma 1(2),
     $$\Pr[\pi(v) = 0] \;=\; p_*^{-k s_{i_1}} \cdot p_*^{-q_{i_1}(s_{i_1}-1)} \cdot \prod_{i \neq i_1} p_i^{-q_i s_i} \;\le\; \frac{\sigma D^{|\mathbf{s}|-1}}{s_{\min}} \cdot D^{-(s_{i_1}-1)} \cdot \prod_{i \neq i_1} D^{-s_i} \;=\; \frac{\sigma}{s_{\min}},$$
     (using $p_i^{q_i} \ge D$ for all $i \neq i_1$ with $s_i \ge 1$, and $D^0 = 1$ when $s_i = 0$). Hence $\mathbb{E}[Z_{\mathbf{s}}] \le 2 \sigma n^2$. Conditioned on $\pi(v) = 0$, since $a_{i_1} = s_{i_1} \ge 1$, Lemma 1(2) gives $\Pr[K(v) = 0 \mid \pi(v) = 0] = p_*^{-q_{i_1}} = D^{-1}$, so $\mathbb{E}[F_{\mathbf{s}}] \le 2 \sigma n^2 / D$.
   - **Case $\mathbf{a} < \mathbf{s}$ with $a_{i_1} \ge 1$:** By hypothesis (1) and $\sigma_* D_*^{|\mathbf{a}|-1} \le 2 m^E \sigma D^{|\mathbf{a}|-1}$, there are at most $2 m^E \sigma D^{|\mathbf{a}|-1} n^2$ such triples. By Lemma 1(2) (ignoring the $w_j$ rows, which only lowers the probability),
     $$\Pr[\pi(v) = 0] \;\le\; p_*^{-q_{i_1}(a_{i_1}-1)} \cdot \prod_{i \neq i_1} p_i^{-q_i a_i} \;\le\; D^{-(|\mathbf{a}|-1)},$$
     giving $\mathbb{E}[Z_{\mathbf{a}}] \le 2 m^E \sigma n^2$; and conditioned on $\pi(v) = 0$, $\Pr[K(v) = 0 \mid \pi(v) = 0] = p_*^{-q_{i_1}} = D^{-1}$, giving $\mathbb{E}[F_{\mathbf{a}}] \le 2 m^E \sigma n^2 / D$.
   - **Case $\mathbf{a} < \mathbf{s}$ with $a_{i_1} = 0$:** By hypothesis (1), there are at most $2 m^E \sigma D^{|\mathbf{a}|-1} n^2$ such triples (note $|\mathbf{a}| = \sum_{i \neq i_1} a_i \ge 1$). By Lemma 1(2),
     $$\Pr[\pi(v) = 0] \;\le\; \prod_{i \neq i_1} p_i^{-q_i a_i} \;\le\; D^{-|\mathbf{a}|},$$
     giving $\mathbb{E}[F_{\mathbf{a}}] \le \mathbb{E}[Z_{\mathbf{a}}] \le 2 m^E \sigma n^2 / D \le 2 m^E \sigma n^2$.

   Summing over all $\le L_G$ types $\mathbf{0} \neq \mathbf{a} \le \mathbf{s}$ and setting $K_m := 2 m^E L_G$ yields
   $$\mathbb{E}[Z(\pi) - Z_0] \;\le\; K_m \sigma n^2, \qquad \mathbb{E}[F] \;\le\; \frac{K_m \sigma n^2}{D}.$$

4. **Deterministic abort caps & `g:lem:onecall` parameters:** Because $S_1, S_2, S_3$ are deduplicated, $Z_0 \le n^2$. By Markov's inequality, with probability at least $1 - \frac{1}{4} - \frac{1}{4} = \frac{1}{2}$, a trial satisfies both $Z(\pi) - Z_0 \le 4 K_m \sigma n^2$ and $F \le 4 K_m \sigma n^2 / D$. When the first holds, Lemma `g:lem:instance(ii)` gives
   $$|\Pq_0| \;\le\; n C_2 + \frac{2 n^2}{\sigma} + \frac{Z(\pi)}{\sigma^2} \;\le\; (m + 4 K_m + 3) \frac{n^2}{\sigma}.$$
   Set $g' := \lceil (m + 4 K_m + 3) n / \sigma \rceil$. Then $g' \ge |\mathfrak{B}_2|, |\mathfrak{B}_3|$ (since $|\mathfrak{B}_j| \le C_j + n/\sigma \le (m + 1)n/\sigma$), $N := g' |M_1| \ge n$ (since $\sigma \le \sqrt{D} \le |M_1|$), so $D \le n^{\varepsilon_m} \le N^{\varepsilon_m} \le N^\varepsilon$ and $D^{1+\gamma} \le N^{\varepsilon_m(1+\gamma)} \le N$ (as $\varepsilon_m \le \frac{1}{2}$ and $\gamma \le \frac{1}{2}$).

   In each trial, run `g:lem:onecall` with two deterministic abort guards:
   - While listing $\Pq_0$, if $|\Pq_0| > (m + 4 K_m + 3) n^2 / \sigma$, abort this trial and proceed to the next.
   - While scanning positively answered probes, if the number of **failed** probe scans (containing no solution) exceeds $\lfloor 4 K_m \sigma n^2 / D \rfloor$, abort this trial and proceed to the next.
   - Whenever a solution $(x_1, x_2, x_3)$ is found, verify $x_1 + x_2 + x_3 = 0$ in $G$ and return `YES` (with witness) immediately.

   If all $T_{\mathrm{rep}}$ trials finish without finding a solution, return `NO`.

5. **Correctness & Complexity:** Zero false positives is unconditional (verified witness). On a `YES` instance, every trial with $Z(\pi) - Z_0 \le 4 K_m \sigma n^2$ and $F \le 4 K_m \sigma n^2 / D$ never triggers either abort guard (by Lemma `g:lem:instance(ii),(iv)`) and therefore finds a solution deterministically (Lemma `g:lem:onecall`). Thus all $T_{\mathrm{rep}}$ trials fail with probability at most $2^{-T_{\mathrm{rep}}} \le n^{-(c_{\mathrm{conf}} + 1)}$.

   On every trial passing the listing guard, $|W| \le |\Pq_0| \le (m + 4 K_m + 3) n^2 / \sigma \le (m + 4 K_m + 3)^2 n^2 \sqrt{D} / \sigma^2 \le g'^2 |M_1|^2 / \sqrt{D} = N^2 / \sqrt{D}$ (using $\sigma \le \sqrt{D} \le |M_1|$), so $J = 1$ (one call to $\Hyp^{\det}$!). By `g:lem:onecall` and $D > n^{\varepsilon_m} / p_*$:
   - Call cost: $C_{\mathcal{O}} N^2 / D^\gamma = O_{m,c}(n^2 D^{1-\gamma} / \sigma^2) = O_{m,c}(n^2 g_* D^{-\gamma}) = O_{m,c}(n^2 D^{-\gamma/2}) = O_{m,c}(n^{2 - \delta(m)})$ (using $\sigma \ge \frac{1}{2} \sqrt{D/g_*}$ and $g_* = \lceil D_*^{\gamma/2}\rceil \le \lceil (m D)^{\gamma/2}\rceil \le 2 m^{\gamma/2} D^{\gamma/2}$).
   - Listing & writing: $|\Pq_0| = O_m(n^2 / \sigma) = O_m(n^2 \sqrt{g_*/D}) = O_m(n^2 D^{\gamma/4 - 1/2}) = O_m(n^2 D^{-\gamma/2})$ (since $\gamma \le \frac{1}{2} \implies \frac{1}{2} - \frac{\gamma}{4} \ge \frac{\gamma}{2}$); $n |M_1| = O_m(n \sqrt{D}) = O_m(n^{1+\varepsilon_m/2}) \le O_m(n^{2-\delta(m)})$; $N D \le N^2 / D^\gamma$.
   - Scan cost: $O(F_{\max} \sigma (r_G + \log n)) = O_{m,c}(\sigma^2 n^2 \log n / D) = O_{m,c}(n^2 \log n / g_*) = O_{m,c}(n^{2 - \delta(m)} \log n)$ (using $g_* \ge D_*^{\gamma/2} \ge D^{\gamma/2}$).
   - Evaluation & block-index lookup cost: $k, q_i = O(\log n)$, $r_G = O(c \log n)$, so $T = O_{m, c}((\log n)^2)$, $T_M = O_{m, c}(\log n)$, and each label $\beta \in \Pi$ has $O_{m,c}(\log n)$ coordinates mod $\le m$ (packing into $O_{m,c}(1)$ machine words, so binary-searching the sorted list-3 block index during $\Pq_0$-listing takes $O_{m,c}(\log n) = O(T_M)$ time per $(x_1, b_2)$ pair), giving $n T + |\Pq_0| T_M = O_{m, c}(n^{2 - \delta(m)} \log n)$.
   Across all $T_{\mathrm{rep}} = O_{c_{\mathrm{conf}}}(\log n)$ trials, total deterministic worst-case time is $O_{m, c, c_{\mathrm{conf}}, \varepsilon, \gamma, C_{\mathcal{O}}}(n^{2 - \delta(m)} (\log n)^2)$. $\square$

---

## 2. Proof of Theorem 1 (Global Subgroup-Peeling Algorithm)

Set $D_* := \lfloor n^{\varepsilon_m} \rfloor$, $g_* := \lceil D_*^{\gamma/2}\rceil$, and $\sigma_* := \lfloor \sqrt{D_* / g_*}\rfloor$. Since $\sigma_* \le \sqrt{D_*}$ and $D_* \le n^{\varepsilon_m}$ with $\varepsilon_m \le \frac{1}{2 E}$, for all sufficiently large $n$ we have
$$\sigma_* D_*^{E-1} \;\le\; D_*^{E - 1/2} \;\le\; n^{\varepsilon_m (E - 1/2)} \;\le\; n^{1/2 - 1/(4E)} \;\le\; n^{1/2}.$$
Also, for any prime $p_* \mid m$, putting $D := p_*^{\lfloor \varepsilon_m \log_{p_*} n \rfloor}$ and $\sigma := \lfloor \sqrt{D / g_*}\rfloor$, we have $D_*/p_* < D \le D_*$ (hence $D_*/m < D \le D_*$), so $\sigma \le \sigma_*$ holds **unconditionally for every $n$**, and whenever $\sigma \ge 1$ we have $\sigma_* \le \sqrt{D_*/g_*} < \sqrt{m}\sqrt{D/g_*} < \sqrt{m}(\sigma + 1) \le 2\sqrt{m}\,\sigma$.

### Algorithm

1. **Base case:** If $n < n_0(m, c, c_{\mathrm{conf}}, \varepsilon, \gamma)$ (chosen large enough that $q_i \ge 1$ and $\sigma \ge 1$ for every prime $p_* \mid m$, and $\sigma_* D_*^{E-1} \le n^{1/2}$), solve by brute force in $O_{m, c, c_{\mathrm{conf}}, \varepsilon, \gamma}(1)$ time.
2. **Decomposition & deduplication:** Discard any trivial cyclic factors $m_j = 1$; if $|G| = 1$ ($t = 0$), return `YES` iff all three lists are nonempty in $O(n)$ time. Otherwise decompose $G \cong \prod_{i=1}^t G_{p_i}$ as above (dropping trivial factors), and deduplicate $L_1, L_2, L_3$ (sorting each list in $O(n r_G \log n)$ time). If any list is empty, return `NO`.
3. **Subgroup-peeling recursion:** Order $\mathcal{A} \setminus \{\mathbf{0}\} = \{\mathbf{s}^{(1)}, \mathbf{s}^{(2)}, \dots, \mathbf{s}^{(L_G)}\}$ in non-decreasing order of $|\mathbf{s}|$ (so $\mathbf{a} < \mathbf{s}^{(u)} \implies \mathbf{a}$ precedes $\mathbf{s}^{(u)}$, and $\mathbf{s}^{(L_G)} = \mathbf{e}$).
   Define `Solve(u, U_1, U_2, U_3)` (called initially with `Solve(1, L_1, L_2, L_3)`):
   - If any $U_j$ is empty, return `NO`.
   - Set $\mathbf{s} := \mathbf{s}^{(u)}$ and $\tau_u := \sigma_* D_*^{|\mathbf{s}| - 1}$.
   - For each $j \in \{1, 2, 3\}$, partition $U_j$ by coset size modulo $G_{\mathbf{s}}$ (in $O(n r_G \log n)$ time via sorting by $x \bmod G_{\mathbf{s}}$):
     - $U_j^{(<)}$: union of all cosets $U_j \cap (r + G_{\mathbf{s}})$ of size $< \tau_u$;
     - $U_j^{(\ge)}$: union of all cosets $U_j \cap (r + G_{\mathbf{s}})$ of size $\ge \tau_u$.
   - **Heavy triple ($U_1^{(\ge)} \times U_2^{(\ge)} \times U_3^{(\ge)}$):** Partition each $U_j^{(\ge)}$ into at most $\lfloor \log_2 n \rfloor + 1$ dyadic bands $B_{j, b_j}$ consisting of all cosets with size in $[s_j, 2 s_j)$, where $s_j := \tau_u \cdot 2^{b_j} \ge \tau_u$ ($b_j \ge 0$). For every triple of nonempty bands $(B_{1, b_1}, B_{2, b_2}, B_{3, b_3})$: permute the three lists so that $s_1 = \min(s_1, s_2, s_3)$, and invoke **Lemma 2** (with $\mathbf{s}$, $D_*$, $\sigma_*$, and any $i_1$ with $s_{i_1} \ge 1$). If it returns `YES` (with verified witness, un-permuted back to $L_1 \times L_2 \times L_3$), return `YES` immediately!
   - **Light sub-instances (the $7$ triples with at least one $U_j^{(<)}$):**
     - If $u = L_G$ (so $\mathbf{s} = \mathbf{e}$ and $G_{\mathbf{e}} = G$ has only $1$ coset): in each of the $7$ triples, at least one list has size $< \tau_{L_G} = \sigma_* D_*^{E-1} \le n^{1/2}$! Solve each directly by iterating over the small list and a second list and binary-searching the third (sorted) list in $O(n^{3/2} r_G \log n)$ time; return `YES` (with verified witness) if found.
     - Otherwise ($u < L_G$): recursively call `Solve(u + 1, V_1, V_2, V_3)` on each of the $7$ triples $(V_1, V_2, V_3) \in \prod_{j=1}^3 \{U_j^{(<)}, U_j^{(\ge)}\} \setminus \{(U_1^{(\ge)}, U_2^{(\ge)}, U_3^{(\ge)})\}$. Return `YES` if any returns `YES`.
   - Return `NO`.

### Correctness & Running Time of Theorem 1

- **Partition exactness:** At every node `Solve(u, U_1, U_2, U_3)`, the union of the heavy dyadic band triples and the $7$ light triples equals $U_1 \times U_2 \times U_3$. By induction on $u$, the leaves partition $L_1 \times L_2 \times L_3$ exactly.
- **Invariant verification:** Every call `Solve(u, U_1, U_2, U_3)` satisfies $T(G_{\mathbf{a}}) \le \sigma_* D_*^{|\mathbf{a}| - 1} n^2$ for all $\mathbf{0} \neq \mathbf{a}$ appearing before $\mathbf{s}^{(u)}$:
  - At $u = 1$: vacuously true.
  - Passing from $u$ to $u + 1$ on any of the $7$ light triples $(V_1, V_2, V_3)$: for every earlier $\mathbf{a}$, $V_1 \times V_2 \times V_3 \subseteq U_1 \times U_2 \times U_3$ preserves $T(G_{\mathbf{a}}) \le \sigma_* D_*^{|\mathbf{a}| - 1} n^2$. For $\mathbf{s} = \mathbf{s}^{(u)}$, some $j^*$ has $V_{j^*} = U_{j^*}^{(<)}$, so every $G_{\mathbf{s}}$-coset of $V_{j^*}$ has size $< \tau_u = \sigma_* D_*^{|\mathbf{s}| - 1}$; fixing any pair in the other two lists determines a unique $G_{\mathbf{s}}$-coset for $x_{j^*}$, yielding $T(G_{\mathbf{s}}) < \tau_u \cdot n^2 = \sigma_* D_*^{|\mathbf{s}| - 1} n^2$.
  - Because the ordering is non-decreasing in $|\mathbf{s}|$, every $\mathbf{a} \in \mathcal{A} \setminus \{\mathbf{0}\}$ with $\mathbf{a} < \mathbf{s}^{(u)}$ appears before $\mathbf{s}^{(u)}$, so Lemma 2(1) holds at every heavy call (and Lemma 2(2) holds by construction of the bands $s_j = \tau_u 2^{b_j}$).
- **Zero false positives:** Every `YES` output comes from a verified triple in `L_1 x L_2 x L_3` (either from Lemma 2 or from the base case / direct leaf scan).
- **Completeness ($\ge 1 - n^{-c_{\mathrm{conf}}}$):** On any `YES` instance, some true triple $(x_1^*, x_2^*, x_3^*) \in L_1 \times L_2 \times L_3$ lies in **a unique** terminal sub-instance (either a direct leaf scan at $u = L_G$, which succeeds with probability $1$, or a unique Lemma 2 invocation, which succeeds with probability $\ge 1 - n^{-(c_{\mathrm{conf}} + 1)}$!). Hence the overall failure probability is at most $n^{-(c_{\mathrm{conf}} + 1)} \le n^{-c_{\mathrm{conf}}}$! *(Not even a union bound is needed!)*
- **Deterministic worst-case time:** The recursion tree has depth $L_G - 1$ and branching factor $7$, so it has at most $\sum_{u=0}^{L_G - 1} 7^u < 7^{L_G} = O_m(1)$ nodes!
  - Each node spends $O(n r_G \log n) = O_{m,c}(n (\log n)^2)$ partitioning by cosets and makes at most $(\lfloor \log_2 n \rfloor + 1)^3$ calls to Lemma 2, each taking deterministic worst-case time $O_{m, c, c_{\mathrm{conf}}, \varepsilon, \gamma, C_{\mathcal{O}}}(n^{2 - \delta(m)} (\log n)^2)$.
  - Each leaf at $u = L_G$ spends $O(n^{3/2} r_G \log n) = O_{m,c}(n^{3/2} (\log n)^2) \ll n^{2 - \delta(m)}$.
  - Total deterministic worst-case time: $O_{m, c, c_{\mathrm{conf}}, \varepsilon, \gamma, C_{\mathcal{O}}}\!\big(n^{2 - \delta(m)} (\log n)^5\big)$. $\square$

### Scope Honesty
- This proves `arXiv:2610.17420v1` Problem `g:prob:exponent` **unconditionally** in the randomized Word-RAM model (zero false positives, completeness $\ge 1 - n^{-c_{\mathrm{conf}}}$, deterministic worst-case time).
- **Deterministic** algorithms (derandomizing the uniform homomorphisms of Lemma 2 via small-bias sets and greedy exact-count selection as in `2610.17420v1` `g:thm:G`) remain a natural follow-up — note that `g:prob:exponent` itself asks *"Is 3SUM over every finite abelian group of bounded exponent, with $|G|\le n^{O(1)}$, solvable in time $n^{2-\delta}$ for a $\delta>0$ that depends only on the exponent (given $\Hyp^{\det}(\eps,\gamma)$, or unconditionally)?"* without restricting to deterministic algorithms.
- Groups of **unbounded** exponent (with unbounded number of cyclic factors) are outside `g:prob:exponent` and remain open.
