# Strict Size Hierarchy for Real-Time Deterministic Vector Automata (OP1 of Salehi–Yakaryılmaz–Say, arXiv:1303.6129v1)

- **Target:** `targets/salehi-1303.6129-rtva-hierarchy-blind/` (Salehi, Yakaryılmaz, and Say, *Real-Time Vector Automata*, `arXiv:1303.6129v1`, *FCT* 2013, `doi:10.1007/978-3-642-40164-0_28`).
- **Scope & Status:** **SOLVES Open Question 1** (`varxiv.tex:868`) affirmatively for general deterministic real-time vector automata (`rtDVA`) by proving the exact one-step strict hierarchy
  $$\mathfrak{L}(\mathrm{rtDVASIZE}(i-1)) \subsetneq \mathfrak{L}(\mathrm{rtDVASIZE}(i)) \qquad \text{for every } i > 1.$$
  - *Not claimed here:* (i) the witness languages $K_N$ use growing finite alphabets $\Sigma_N$ of size $N + 2^N$ (with $N \le 32(i-1)^2 - 1$), whereas Theorem `\ref{thm:hier}` uses the unary witness $\mathtt{MOD}_i$ (which cannot separate $\mathrm{rtDVASIZE}(i)$ above size $4$ since $\mathtt{MOD}_i \in \mathfrak{L}(\mathrm{rtDVASIZE}(4))$ for all $i \ge 2$); whether the hierarchy holds over a fixed unary or binary alphabet remains open; (ii) the `rtNVA` size hierarchy (`rtNVASIZE`) and **Open Question 2** (`rtNVA` vs. `rtNBVA`, `varxiv.tex:869`) remain open (see Section 5 on why regular witnesses cannot separate `rtNVASIZE` above size $4$).
  - *Gate 2 residual:* Quick web searches found no resolution, and Salehi's 2019 Ph.D. thesis (*Extended Models of Finite Automata*, Boğaziçi University) remains to be verified directly at Gate 2 if promoted.
- **Verification script:** `verify.py` (exact `fractions.Fraction` arithmetic, zero floats; tests Lemma 1 on randomized multi-state `rtDVA(k)` instances with/without `¢` and with $Q_a = \emptyset$, verifies Lemma 2 on $K_1$ up to length $7$, tests the $p$-adic lifting Lemma 4 for $K_1 \to K_2$ exhaustively up to length $5$ and $K_2 \to K_3$ exhaustively up to length $4$ plus random words of length up to $14$, tests lifting a collapsed 2-state `rtDVA(1)` for $K_1$ to $K_2$, checks the Sauer–Shelah bound and explicit inequality $2^m > (m+1)^{3d}$ for $1 \le d \le 50$, checks a negative control where $p$ divides a denominator, and sanity-checks Remark 2 on a 4-state DFA).

---

## 1. Model and Exact Conventions (`varxiv.tex`)

Following `varxiv.tex:86–103, 166–183, 607–633, 717–728`:

1. An input string $w \in \Sigma^*$ is written on the tape between endmarkers as $\cent w \dollar$.
2. A *real-time deterministic vector automaton of dimension $k \ge 1$*, $\mathrm{rtDVA}(k)$, is a 6-tuple
   $$\mathcal{V} = (Q, \Sigma, \delta, q_1, Q_a, v_0),$$
   where $Q = \{q_1, \dots, q_m\}$ ($m \ge 1$) is a finite set of states, $q_1 \in Q$ is the start state, $Q_a \subseteq Q$ is the set of accept states, $\Sigma$ is a finite input alphabet (disjoint from $\{\cent, \dollar\}$), $v_0 \in \mathbb{Q}^k$ is an initial row vector, and (with $\widetilde{\Sigma} = \Sigma \cup \{\cent, \dollar\}$ and $\Omega = \{=, \neq\}$)
   $$\delta : Q \times \widetilde{\Sigma} \times \Omega \to Q \times \mathbb{Q}^{k \times k}.$$
   In state $q$ with row vector $v = (v[1], \dots, v[k]) \in \mathbb{Q}^k$ scanning $\sigma \in \widetilde{\Sigma}$, let $\omega(v) \in \Omega$ be `$=$` if $v[1] = 1$ and `$\neq$` if $v[1] \neq 1$. If $\delta(q, \sigma, \omega(v)) = (q', M)$, the machine transitions to $(q', vM)$ and advances one cell to the right. An input $w \in \Sigma^*$ is accepted iff, after scanning $\cent w \dollar$, the final configuration $(q_{\mathrm{fin}}, v_{\mathrm{fin}})$ satisfies $q_{\mathrm{fin}} \in Q_a$ and $v_{\mathrm{fin}}[1] = 1$.
   *(Remark on $\cent$ and $\dollar$: `varxiv.tex:180–183, 616–617` explicitly require a transition matrix step on $\dollar$. If one uses the variant in which $\cent$ is skipped without applying a matrix—i.e., $\widetilde{\Sigma} = \Sigma \cup \{\dollar\}$—simply omit the $\cent$-transitions in every construction below; all proofs carry over verbatim.)*
3. Analogously to `rtDBVASIZE(i)` (`varxiv.tex:717–719`), define the **size** of an $m$-state $\mathrm{rtDVA}(k)$ to be $mk$, and for every integer $i \ge 1$ let $\mathfrak{L}(\mathrm{rtDVASIZE}(i))$ denote the class of languages (over arbitrary finite alphabets) recognized by some $\mathrm{rtDVA}$ of size $i$ (equivalently, some $m$-state $\mathrm{rtDVA}(k)$ with $m, k \ge 1$ and $mk = i$).

*(Note on $Q_a = Q$ when $m = 1$: `varxiv.tex:87` writes $Q_a \subset Q$ for non-strict inclusion, as confirmed by the one-state automata in Theorem `\ref{s=}` at `varxiv.tex:614–618` and Theorem `\ref{thm:hier}` at `varxiv.tex:742–743`.)*

---

## 2. Main Theorem

**Theorem 1.** *For every integer $i > 1$,*
$$\mathfrak{L}(\mathrm{rtDVASIZE}(i-1)) \subsetneq \mathfrak{L}(\mathrm{rtDVASIZE}(i)).$$

The proof consists of four elementary lemmas:
1. **One-state collapse & monotonicity:** every size-$s$ $\mathrm{rtDVA}$ collapses to a $1$-state $\mathrm{rtDVA}(s)$ with $Q_a = \{q_0\}$, yielding $\mathfrak{L}(\mathrm{rtDVASIZE}(i-1)) \subseteq \mathfrak{L}(\mathrm{rtDVASIZE}(i))$.
2. **Test languages $K_N$ and base case $K_1$:** an explicit family of regular languages $K_N \subseteq \Sigma_N^*$ ($N \ge 1$) with $K_1 \in \mathfrak{L}(\mathrm{rtDVASIZE}(1))$.
3. **Finite capacity bound:** if $K_N \in \mathfrak{L}(\mathrm{rtDVASIZE}(d))$, then $N \le 32 d^2 - 2$ (via VC-dimension / Sauer–Shelah on three affine hyperplanes).
4. **Unit-size lifting ($p$-adic isolation):** for all $d, N \ge 1$, if $K_N \in \mathfrak{L}(\mathrm{rtDVASIZE}(d))$, then $K_{N+1} \in \mathfrak{L}(\mathrm{rtDVASIZE}(d+1))$.

Setting $N^*(d) := \max\{N \ge 1 : K_N \in \mathfrak{L}(\mathrm{rtDVASIZE}(d))\}$, Lemmas 2–3 show $1 \le N^*(d) \le 32 d^2 - 2$, and Lemma 4 gives $K_{N^*(d)+1} \in \mathfrak{L}(\mathrm{rtDVASIZE}(d+1)) \setminus \mathfrak{L}(\mathrm{rtDVASIZE}(d))$ for every $d = i - 1 \ge 1$.

---

## 3. Proofs of the Lemmas

### Lemma 1 (One-State Collapse and Monotonicity)
*For every integer $s \ge 1$, a language $L \subseteq \Sigma^*$ belongs to $\mathfrak{L}(\mathrm{rtDVASIZE}(s))$ if and only if $L$ is recognized by a $1$-state $\mathrm{rtDVA}(s)$ with $Q = Q_a = \{q_0\}$. Consequently, $\mathfrak{L}(\mathrm{rtDVASIZE}(i-1)) \subseteq \mathfrak{L}(\mathrm{rtDVASIZE}(i))$ for every $i > 1$.*

*Proof.* The "if" direction is immediate since $1 \cdot s = s$. For "only if", let $\mathcal{U} = (Q, \Sigma, \delta, q_1, Q_a, v_0)$ be an $m$-state $\mathrm{rtDVA}(k)$ with $Q = \{q_1, \dots, q_m\}$, $mk = s$, recognizing $L$.

Index the $s = mk$ coordinates of $\mathbb{Q}^s$ lexicographically by pairs $(a, r) \in [m] \times [k]$ (so coordinate $1$ is $(1, 1)$, corresponding to the first entry of block $1$). For $a \in [m]$ and $w \in \mathbb{Q}^k$, let $\iota_a(w) \in \mathbb{Q}^s$ be the row vector equal to $w$ in block $a$ and $0$ in all other blocks. Define the $s \times s$ integer matrix
$$P = I_s + \sum_{a=2}^{m} E_{(a,1),(1,1)},$$
where $E_{\alpha, \beta}$ has $1$ in entry $(\alpha, \beta)$ and $0$ elsewhere (for $m = 1$, $P = I_k$). Since $(E_{(a,1),(1,1)})(E_{(b,1),(1,1)}) = 0$ for all $a, b \ge 2$, $P$ is invertible over $\mathbb{Z}$ with inverse
$$P^{-1} = I_s - \sum_{a=2}^{m} E_{(a,1),(1,1)}.$$
For every $a \in [m]$ and every $w = (w[1], \dots, w[k]) \in \mathbb{Q}^k$, we have $\iota_a(w) P = \iota_a(w)$ if $a = 1$ and $\iota_a(w) P = \iota_a(w) + w[1]\, e_{(1,1)}$ if $a \ge 2$; in both cases,
$$(\iota_a(w) P)[1] = w[1], \qquad\text{so}\qquad \omega(\iota_a(w) P) = \omega(w). \tag{1}$$

Define a $1$-state $\mathrm{rtDVA}(s)$ $\mathcal{V} = (\{q_0\}, \Sigma, \delta', q_0, \{q_0\}, v_0')$ as follows:
- Set $v_0' = \iota_1(v_0) P$.
- For each $\sigma \in \Sigma \cup \{\cent\}$ (omitting $\cent$ if skipped) and $\omega \in \Omega$, let $B_{\sigma, \omega} \in \mathbb{Q}^{s \times s}$ be the $m \times m$ block matrix of $k \times k$ blocks whose $a$-th block row is defined from $\delta(q_a, \sigma, \omega) = (q_{j}, M_{a,\sigma,\omega})$ by setting block $(a, j)$ equal to $M_{a,\sigma,\omega}$ and all other blocks $(a, b)$ ($b \neq j$) equal to $0_{k \times k}$. Set
  $$\delta'(q_0, \sigma, \omega) = (q_0,\, P^{-1} B_{\sigma, \omega} P).$$
- For $\sigma = \dollar$ and $\omega \in \Omega$, define $B_{\dollar, \omega} \in \mathbb{Q}^{s \times s}$ in the same way, except that whenever $\delta(q_a, \dollar, \omega) = (q_j, M_{a,\dollar,\omega})$ has $q_j \notin Q_a$, we set the *entire* $a$-th block row of $B_{\dollar, \omega}$ to $0_{k \times k}$. Set
  $$\delta'(q_0, \dollar, \omega) = (q_0,\, P^{-1} B_{\dollar, \omega} P).$$

By induction on prefix length, for every prefix $u$ of $\cent w$, if $\mathcal{U}$ reaches $(q_a, w_u)$ after reading $u$, then $\mathcal{V}$ holds $\iota_a(w_u) P$: the base case is $v_0' = \iota_1(v_0) P$, and on the next symbol $\sigma \in \Sigma \cup \{\cent\}$, by (1) both machines evaluate the same $\omega = \omega(w_u)$, so $\mathcal{V}$ updates to
$$(\iota_a(w_u) P)(P^{-1} B_{\sigma, \omega} P) = \iota_a(w_u) B_{\sigma, \omega} P = \iota_j(w_u M_{a,\sigma,\omega}) P.$$
Upon scanning $\dollar$ from $(q_a, w_u)$ (with $\omega = \omega(w_u)$) and letting $\delta(q_a, \dollar, \omega) = (q_j, M_{a,\dollar,\omega})$:
- if $q_j \in Q_a$, $\mathcal{V}$ ends at $\iota_j(w_u M_{a,\dollar,\omega}) P$, whose first entry is $(w_u M_{a,\dollar,\omega})[1]$ by (1), so $\mathcal{V}$ accepts iff $\mathcal{U}$ accepts;
- if $q_j \notin Q_a$, $\mathcal{V}$ ends at $0_s P = 0_s$, whose first entry is $0 \neq 1$, so $\mathcal{V}$ rejects, matching $\mathcal{U}$.

Thus $\mathfrak{L}(\mathcal{V}) = L$ (including when $Q_a = \emptyset$). For monotonicity, given $i > 1$ and a $1$-state $\mathrm{rtDVA}(i-1)$ $\mathcal{V}$ with $Q_a = \{q_0\}$ and matrices $M_{\sigma,\omega}$, pad the initial vector to $(v_0, 0) \in \mathbb{Q}^i$ and each matrix to $\mathrm{diag}(M_{\sigma,\omega}, 0) \in \mathbb{Q}^{i \times i}$. Since $i - 1 \ge 1$, coordinate $1$ is unchanged at every step, giving a $1$-state $\mathrm{rtDVA}(i)$ recognizing the same language. $\square$

---

### Definition of the Test Languages $K_N$ and Lemma 2 (Base Case)

For each integer $N \ge 1$, write $[N] = \{1, \dots, N\}$ and define the finite alphabet
$$\Sigma_N = \{\pi_s : s \in [N]\} \cup \{f_T : T \subseteq [N]\}$$
of $N + 2^N$ pairwise distinct symbols. For each $s \in [N]$, set $\Delta_{N,s} = \{f_T : T \subseteq [N],\, s \in T\}$, and define
$$K_N = \bigcup_{s=1}^{N} \Delta_{N,s}^*\, \pi_s\, \Delta_{N,s}^*.$$
Equivalently, $w \in K_N$ iff there exists $s \in [N]$ such that $\pi_s$ occurs **exactly once** in $w$, no $\pi_t$ ($t \neq s$) occurs in $w$, and every $f_T$ occurring in $w$ satisfies $s \in T$. Note in particular that $\varepsilon \notin K_N$, $\pi_1 \in K_N$, and for all $s \in [N]$ and $T \subseteq [N]$,
$$\pi_s f_T \in K_N \iff s \in T. \tag{2}$$
Also each $K_N$ is regular.

### Lemma 2 (Base Case)
*$K_1 \in \mathfrak{L}(\mathrm{rtDVASIZE}(1))$.*

*Proof.* Here $\Sigma_1 = \{\pi_1, f_\emptyset, f_{\{1\}}\}$ and $K_1 = f_{\{1\}}^* \pi_1 f_{\{1\}}^*$. Define a $1$-state $\mathrm{rtDVA}(1)$ $\mathcal{V}_1 = (\{q_0\}, \Sigma_1, \delta, q_0, \{q_0\}, [2])$ with $1 \times 1$ transition matrices (and $M_{\cent, =} = M_{\cent, \neq} = [1]$ if $\cent$ is processed):
- $M_{f_{\{1\}}, =} = M_{f_{\{1\}}, \neq} = [1]$,
- $M_{f_\emptyset, =} = M_{f_\emptyset, \neq} = [0]$,
- $M_{\pi_1, =} = [0]$, $M_{\pi_1, \neq} = [\tfrac{1}{2}]$,
- $M_{\dollar, =} = [1]$, $M_{\dollar, \neq} = [0]$.

By a direct induction on $|w|$, after scanning $\cent w$ ($w \in \Sigma_1^*$), the scalar vector equals $[2]$ if $w \in f_{\{1\}}^*$, $[1]$ if $w \in f_{\{1\}}^* \pi_1 f_{\{1\}}^*$, and $[0]$ otherwise (if $f_\emptyset$ occurs or $\pi_1$ occurs at least twice). Scanning $\dollar$ maps $[1] \mapsto [1]$ and $[2], [0] \mapsto [0]$, so $\mathcal{V}_1$ accepts iff $w \in K_1$. $\square$

---

### Lemma 3 (Finite Capacity Bound)
*For every integer $d \ge 1$ and $N \ge 1$, if $K_N \in \mathfrak{L}(\mathrm{rtDVASIZE}(d))$, then $N \le 32 d^2 - 2$.*

*Proof.* By Lemma 1, let $\mathcal{V} = (\{q_0\}, \Sigma_N, \delta, q_0, \{q_0\}, v_0)$ be a $1$-state $\mathrm{rtDVA}(d)$ recognizing $K_N$, writing $\delta(q_0, \sigma, \omega) = (q_0, M_{\sigma, \omega})$.

For each $s \in [N]$, let $v_s \in \mathbb{Q}^d$ be the row vector of $\mathcal{V}$ immediately after reading $\cent \pi_s$ (just before the next symbol). Partition $[N]$ into
$$A_= = \{s \in [N] : v_s[1] = 1\}, \qquad A_{\neq} = \{s \in [N] : v_s[1] \neq 1\}.$$
Pick $\omega_0 \in \{=, \neq\}$ such that $A := A_{\omega_0}$ has size $m_0 := |A| \ge \lceil N/2 \rceil$ (so $N \le 2 m_0$).

Let $e_1 = (1, 0, \dots, 0) \in \mathbb{Q}^{1 \times d}$. For every subset $T \subseteq A$, put $M_T = M_{f_T, \omega_0} \in \mathbb{Q}^{d \times d}$ and define three column vectors in $\mathbb{Q}^d$:
$$u_{T,0} = M_T e_1^\top, \qquad u_{T,1} = M_T M_{\dollar, =} e_1^\top, \qquad u_{T,2} = M_T M_{\dollar, \neq} e_1^\top.$$
For every $s \in A$, on input $\pi_s f_T$, $\mathcal{V}$ holds $v_s$ when scanning $f_T$, evaluates $\omega(v_s) = \omega_0$, and moves to $v_s M_T$, whose first entry is $v_s u_{T,0}$. On $\dollar$, the final first entry is $v_s u_{T,1}$ if $v_s u_{T,0} = 1$, and $v_s u_{T,2}$ if $v_s u_{T,0} \neq 1$. Defining $H(u) := \{s \in A : v_s u = 1\}$ for each $u \in \mathbb{Q}^d$, equivalence (2) gives
$$T = \bigl(H(u_{T,0}) \cap H(u_{T,1})\bigr) \cup \bigl((A \setminus H(u_{T,0})) \cap H(u_{T,2})\bigr). \tag{3}$$

Let $\mathcal{F} = \{H(u) : u \in \mathbb{Q}^d\} \subseteq 2^A$. We claim $\mathcal{F}$ shatters no subset $B \subseteq A$ of size $d + 1$ (i.e., $\{S \cap B : S \in \mathcal{F}\} \neq 2^B$). Suppose for contradiction that $B \subseteq A$ has $|B| = d + 1$ and is shattered by $\mathcal{F}$. Then there exists $u_* \in \mathbb{Q}^d$ with $v_s u_* = 1$ for all $s \in B$. Because $|B| = d + 1 > \dim \mathbb{Q}^d$, there exist scalars $c_s \in \mathbb{Q}$, not all zero, such that $\sum_{s \in B} c_s v_s = 0$. Choose $s_0 \in B$ with $c_{s_0} \neq 0$. Since $B$ is shattered, there exists $u \in \mathbb{Q}^d$ with $H(u) \cap B = B \setminus \{s_0\}$. Put $\Delta = u - u_* \in \mathbb{Q}^d$; then $v_s \Delta = 0$ for all $s \in B \setminus \{s_0\}$ and $v_{s_0} \Delta = v_{s_0} u - 1 \neq 0$. Multiplying $\sum_{s \in B} c_s v_s = 0$ on the right by $\Delta$ yields $c_{s_0} (v_{s_0} \Delta) = 0$, a contradiction.

By the Sauer–Shelah lemma (for any set system $\mathcal{F} \subseteq 2^A$ on $|A| = m_0$ elements shattering no $(r+1)$-subset, $|\mathcal{F}| \le \sum_{j=0}^{r} \binom{m_0}{j}$, proved by induction on $m_0 + r$ via splitting on $a \in A$ into $\mathcal{F}_0 = \{S \setminus \{a\} : S \in \mathcal{F}\}$ and $\mathcal{F}_1 = \{S \subseteq A \setminus \{a\} : S, S \cup \{a\} \in \mathcal{F}\}$ and applying Pascal's identity), together with $\binom{m_0}{j} \le m_0^j \le \binom{d}{j} m_0^j$ for $0 \le j \le d$,
$$|\mathcal{F}| \le \sum_{j=0}^{d} \binom{m_0}{j} \le \sum_{j=0}^{d} \binom{d}{j} m_0^j = (m_0 + 1)^d.$$
By (3), the map $\mathcal{F}^3 \to 2^A$, $(X_0, X_1, X_2) \mapsto (X_0 \cap X_1) \cup ((A \setminus X_0) \cap X_2)$, is surjective, so
$$2^{m_0} \le |\mathcal{F}|^3 \le (m_0 + 1)^{3d}. \tag{4}$$

Finally, we verify $2^m > (m+1)^{3d}$ for all integers $m \ge 16 d^2$:
- *Base $m = 16 d^2$:* We have $17 d^2 < 2^{5d}$ for all $d \ge 1$ (for $d = 1$, $17 < 32$; if $17 d^2 < 2^{5d}$, then $17(d+1)^2 \le 17 \cdot 4 d^2 < 4 \cdot 2^{5d} < 2^{5(d+1)}$). Hence $16 d^2 + 1 \le 17 d^2 < 2^{5d}$, so $(16 d^2 + 1)^{3d} < 2^{15 d^2} < 2^{16 d^2}$.
- *Step $m \to m+1$ ($m \ge 16 d^2$):* By Bernoulli's inequality (since $0 < \frac{1}{m+2} < 1$ and $3d \ge 1$),
  $$\left(\frac{m+1}{m+2}\right)^{3d} = \left(1 - \frac{1}{m+2}\right)^{3d} \ge 1 - \frac{3d}{m+2} > 1 - \frac{3d}{16 d^2} \ge \frac{13}{16} > \frac{1}{2},$$
  so $\left(\frac{m+2}{m+1}\right)^{3d} < 2$, and therefore $(m+2)^{3d} < 2(m+1)^{3d} < 2^{m+1}$.

Comparing with (4) gives $m_0 \le 16 d^2 - 1$, hence $N \le 2 m_0 \le 32 d^2 - 2$. $\square$

---

### Lemma 4 (Unit-Size Lifting via $p$-Adic Isolation)
*For all integers $d \ge 1$ and $N \ge 1$, if $K_N \in \mathfrak{L}(\mathrm{rtDVASIZE}(d))$, then $K_{N+1} \in \mathfrak{L}(\mathrm{rtDVASIZE}(d+1))$.*

*Proof.* By Lemma 1, let $\mathcal{V} = (\{q_0\}, \Sigma_N, \delta, q_0, \{q_0\}, v_0)$ be a $1$-state $\mathrm{rtDVA}(d)$ recognizing $K_N$, with $\delta(q_0, \sigma, \omega) = (q_0, M_{\sigma, \omega})$ for $\sigma \in \widetilde{\Sigma}_N$ and $\omega \in \Omega$.

Because $\widetilde{\Sigma}_N$ is finite, only finitely many rational entries appear in $v_0$ and in the matrices $\{M_{\sigma, \omega} : \sigma \in \widetilde{\Sigma}_N,\, \omega \in \Omega\}$. Choose a prime number $p \ge 2$ that divides none of their denominators (when written in lowest terms). Then all entries of $v_0$ and of every $M_{\sigma, \omega}$ belong to the subring
$$\mathbb{Z}_{(p)} = \left\{\frac{a}{b} \in \mathbb{Q} : a, b \in \mathbb{Z},\, p \nmid b\right\} \subseteq \mathbb{Q}.$$
Because $\mathbb{Z}_{(p)}$ is closed under addition and multiplication, every vector reached during any computation of $\mathcal{V}$ (including after $\dollar$) lies in $\mathbb{Z}_{(p)}^d$.

Write elements of $\mathbb{Q}^{d+1}$ as $(x, y)$ with $x \in \mathbb{Q}^d$ and $y \in \mathbb{Q}$, and write $e_1 = (1, 0, \dots, 0) \in \mathbb{Q}^{1 \times d}$ and $0_d = (0, \dots, 0) \in \mathbb{Q}^{1 \times d}$. Construct a $1$-state $\mathrm{rtDVA}(d+1)$ $\widetilde{\mathcal{V}} = (\{q_0\}, \Sigma_{N+1}, \widetilde{\delta}, q_0, \{q_0\}, \widetilde{v}_0)$ with $\widetilde{\delta}(q_0, \sigma, \omega) = (q_0, \widetilde{M}_{\sigma, \omega})$ as follows:
1. Initial vector: $\widetilde{v}_0 = (v_0, 1)$. (If $\cent$ is processed, set $\widetilde{M}_{\cent, \omega} = \mathrm{diag}(M_{\cent, \omega}, 1)$ for $\omega \in \Omega$.)
2. For each $T \subseteq [N+1]$, put $T' = T \cap [N]$ and $\beta_T = 1$ if $N+1 \in T$, else $\beta_T = 0$. For $\omega \in \Omega$, set
   $$\widetilde{M}_{f_T, \omega} = \begin{pmatrix} M_{f_{T'}, \omega} & 0_d^\top \\ 0_d & \beta_T \end{pmatrix}.$$
3. For each $s \in [N]$ and $\omega \in \Omega$, set
   $$\widetilde{M}_{\pi_s, \omega} = \begin{pmatrix} M_{\pi_s, \omega} & 0_d^\top \\ 0_d & 0 \end{pmatrix}.$$
4. For $\pi_{N+1}$ and $\omega \in \Omega$, set
   $$\widetilde{M}_{\pi_{N+1}, \omega} = \begin{pmatrix} 0_{d \times d} & 0_d^\top \\ 0_d & p \end{pmatrix}.$$
5. For $\dollar$, set
   $$\widetilde{M}_{\dollar, =} = \begin{pmatrix} M_{\dollar, =} & 0_d^\top \\ 0_d & 0 \end{pmatrix}, \qquad \widetilde{M}_{\dollar, \neq} = \begin{pmatrix} M_{\dollar, \neq} & 0_d^\top \\ p^{-1} e_1 & 0 \end{pmatrix}.$$

Let $\Sigma' = \Sigma_{N+1} \setminus \{\pi_{N+1}\}$, and let $h : (\Sigma')^* \to \Sigma_N^*$ be the homomorphism defined by $h(f_T) = f_{T \cap [N]}$ and $h(\pi_s) = \pi_s$ ($s \in [N]$). Notice that for any $u \in (\Sigma')^*$, we have $u \in K_{N+1} \iff h(u) \in K_N$ (since $u$ contains no $\pi_{N+1}$, and for $s \in [N]$ we have $s \in T \iff s \in T \cap [N]$).

**Claim.** *For every $u \in (\Sigma')^*$, after scanning $\cent u$, $\widetilde{\mathcal{V}}$ holds $(x_u, y_u)$, where $x_u \in \mathbb{Z}_{(p)}^d$ is the vector of $\mathcal{V}$ after scanning $\cent h(u)$, and $y_u = 1$ if $u \in \Delta_{N+1, N+1}^*$ while $y_u = 0$ otherwise.*

*Proof of Claim.* Straightforward induction on $|u|$, since $d \ge 1$ ensures the first entry of $(x, y)$ is $x[1]$, so $\widetilde{\mathcal{V}}$ always evaluates $\omega(x)$. On $u = \varepsilon$, $\widetilde{v}_0 = (v_0, 1)$ (and $\widetilde{M}_{\cent, \omega} = \mathrm{diag}(M_{\cent, \omega}, 1)$ if $\cent$ is processed), giving $(x_\varepsilon, 1)$, matching $\varepsilon \in \Delta_{N+1, N+1}^*$. Appending $f_T$ sends $(x_u, y_u) \mapsto (x_u M_{f_{T'}, \omega(x_u)}, \beta_T y_u) = (x_{u f_T}, y_{u f_T})$; appending $\pi_s$ ($s \in [N]$) sends $(x_u, y_u) \mapsto (x_u M_{\pi_s, \omega(x_u)}, 0) = (x_{u \pi_s}, y_{u \pi_s})$. $\triangleleft$

Now take an arbitrary word $w \in \Sigma_{N+1}^*$.

- **Case 1: $w$ does not contain $\pi_{N+1}$ (so $w \in (\Sigma')^*$).**
  After $\cent w$, $\widetilde{\mathcal{V}}$ holds $(x_w, y_w)$ by the Claim. Set $\omega = \omega(x_w)$ and $x_{\mathrm{end}} = x_w M_{\dollar, \omega} \in \mathbb{Z}_{(p)}^d$, the final vector of $\mathcal{V}$ on $h(w)$.
  - *Subcase 1a: $y_w = 0$ or $x_w[1] = 1$.* Then scanning $\dollar$ yields $(x_w, y_w) \widetilde{M}_{\dollar, \omega} = (x_{\mathrm{end}}, 0)$, whose first entry is $x_{\mathrm{end}}[1]$. Hence $\widetilde{\mathcal{V}}$ accepts $w$ iff $x_{\mathrm{end}}[1] = 1$ iff $h(w) \in K_N$ iff $w \in K_{N+1}$.
  - *Subcase 1b: $y_w = 1$ and $x_w[1] \neq 1$.* By the Claim, $w \in \Delta_{N+1, N+1}^*$, so $w$ contains no $\pi$-symbol and thus $w \notin K_{N+1}$. On the other hand, $\omega = \text{`$\neq$`}$, so scanning $\dollar$ yields
    $$(x_w, 1) \widetilde{M}_{\dollar, \neq} = \bigl(x_{\mathrm{end}} + p^{-1} e_1,\, 0\bigr),$$
    whose first entry is $x_{\mathrm{end}}[1] + p^{-1}$. If this equaled $1$, then $p^{-1} = 1 - x_{\mathrm{end}}[1] \in \mathbb{Z}_{(p)}$, impossible (writing $p^{-1} = a/b$ with $p \nmid b$ gives $b = pa$, contradiction). Thus $\widetilde{\mathcal{V}}$ rejects $w$.

- **Case 2: $w$ contains $\pi_{N+1}$.**
  Factor $w = u \pi_{N+1} z$ with $u \in (\Sigma')^*$ and $z \in \Sigma_{N+1}^*$. By the Claim, after $\cent u$ the vector is $(x_u, y_u)$ with $y_u = 1$ iff $u \in \Delta_{N+1, N+1}^*$ (else $y_u = 0$). Scanning $\pi_{N+1}$ produces $(0_d, p y_u)$ regardless of $\omega(x_u)$.
  - *Subcase 2a: $y_u = 0$.* The vector is $0_{d+1}$ and remains $0_{d+1}$ through $z \dollar$, so $\widetilde{\mathcal{V}}$ rejects $w$. Since $w$ contains $\pi_{N+1}$ while $u \notin \Delta_{N+1, N+1}^*$, we have $w \notin K_{N+1}$.
  - *Subcase 2b: $y_u = 1$ (so $u \in \Delta_{N+1, N+1}^*$).* After $\cent u \pi_{N+1}$, the vector is $(0_d, p)$. For every $c \in \mathbb{Q}$, since $d \ge 1$, $(0_d, c)[1] = 0 \neq 1$, so scanning any symbol of $\Sigma_{N+1}$ uses $\omega = \text{`$\neq$`}$ and satisfies:
    $$(0_d, c)\widetilde{M}_{f_T, \neq} = (0_d, \beta_T c), \qquad (0_d, c)\widetilde{M}_{\pi_s, \neq} = (0_d, 0) \;\; (s \in [N]), \qquad (0_d, c)\widetilde{M}_{\pi_{N+1}, \neq} = (0_d, pc).$$
    By induction on $|z|$, after scanning $\cent u \pi_{N+1} z$:
    - if $z$ contains any symbol outside $\Delta_{N+1, N+1} \cup \{\pi_{N+1}\}$, the vector is $(0_d, 0)$, so after $\dollar$ it is $0_{d+1}$ and $\widetilde{\mathcal{V}}$ rejects $w$; indeed $w \notin K_{N+1}$;
    - otherwise, $z \in (\Delta_{N+1, N+1} \cup \{\pi_{N+1}\})^*$ and the vector is $(0_d, p^{1+r})$, where $r \ge 0$ is the number of occurrences of $\pi_{N+1}$ in $z$. Since $(0_d, p^{1+r})[1] = 0 \neq 1$, scanning $\dollar$ gives $(p^r e_1, 0)$, whose first entry is $p^r$. Since $p \ge 2$, $p^r = 1$ iff $r = 0$, iff $z \in \Delta_{N+1, N+1}^*$, iff $w \in K_{N+1}$.

Hence $\mathfrak{L}(\widetilde{\mathcal{V}}) = K_{N+1}$, and $\widetilde{\mathcal{V}}$ has size $1 \cdot (d+1) = d+1$. $\square$

---

## 4. Proof of Theorem 1

Let $i > 1$ and put $d = i - 1 \ge 1$. Inclusion $\mathfrak{L}(\mathrm{rtDVASIZE}(d)) \subseteq \mathfrak{L}(\mathrm{rtDVASIZE}(d+1))$ holds by Lemma 1.

Consider the set $S_d = \{N \ge 1 : K_N \in \mathfrak{L}(\mathrm{rtDVASIZE}(d))\}$. By Lemma 2 and repeated application of monotonicity in Lemma 1, $1 \in S_d$, so $S_d \neq \emptyset$. By Lemma 3, every $N \in S_d$ satisfies $N \le 32 d^2 - 2$, so $S_d$ is finite. Let $N^*(d) = \max S_d$. Then:
- $K_{N^*(d)+1} \notin \mathfrak{L}(\mathrm{rtDVASIZE}(d))$ by maximality of $N^*(d)$;
- $K_{N^*(d)+1} \in \mathfrak{L}(\mathrm{rtDVASIZE}(d+1))$ by Lemma 4 applied to $N = N^*(d)$.

Therefore $\mathfrak{L}(\mathrm{rtDVASIZE}(d)) \subsetneq \mathfrak{L}(\mathrm{rtDVASIZE}(d+1))$, i.e., $\mathfrak{L}(\mathrm{rtDVASIZE}(i-1)) \subsetneq \mathfrak{L}(\mathrm{rtDVASIZE}(i))$. $\square$

---

## 5. Remarks on Open Variants (Not Claimed Solved)

1. **Contrast with `rtDBVASIZE` and alphabet size:** Unlike $\mathrm{rtDBVASIZE}$, a $1$-state $\mathrm{rtDVA}(d)$ can simulate every $2d$-state DFA (assign $d$ states to a basis of $\mathbb{Q}^d$ with first entry $1$, e.g. $e_1, e_1+e_2, \dots, e_1+e_d$, and $d$ states to a basis with first entry $\neq 1$, e.g. $2e_1, e_2, \dots, e_d$; each transition matrix $M_{\sigma,=}$ and $M_{\sigma,\neq}$ maps its basis independently to the target state vectors). Furthermore, $\mathtt{MOD}_k \in \mathfrak{L}(\mathrm{rtDVASIZE}(4))$ for all $k \ge 2$. Our witness $K_{N^*(i-1)+1}$ avoids $\mathtt{MOD}_k$ by using a regular language over a finite alphabet $\Sigma_N$ with $i \le N \le 32(i-1)^2 - 1$ (since $N^*(1) \ge 1$ and Lemma 4 yields $N^*(d+1) \ge N^*(d)+1$). Whether a strict $\mathrm{rtDVASIZE}$ hierarchy holds over a **fixed** unary or binary alphabet remains open.
2. **Nondeterministic size hierarchy (`rtNVASIZE`) and OP2:** Because $\mathrm{rtNVA}(k)$ and $\mathrm{rtNBVA}(k)$ allow arbitrarily large finite transition sets $\delta(q, \sigma, \omega) \subseteq Q \times \mathbb{Q}^{k \times k}$, every regular language is recognized by a $1$-state $\mathrm{rtNBVA}(4)$: encode state $q \in \{1, \dots, m\}$ together with a sum-of-squares consistency accumulator $S$ in the row vector $(S, q, q^2, 1)$ (initially $(0, q_0, q_0^2, 1)$), on each symbol $\sigma$ nondeterministically pick a valid transition $q \xrightarrow{\sigma} q'$ and update $S \leftarrow S + (q_{\mathrm{cur}} - q)^2 = S + q_{\mathrm{cur}}^2 - 2q\, q_{\mathrm{cur}} + q^2$ and $(q_{\mathrm{cur}}, q_{\mathrm{cur}}^2) \leftarrow (q', q'^2)$ (a single linear map in $(S, q_{\mathrm{cur}}, q_{\mathrm{cur}}^2, 1)$!), and on $\dollar$ pick $q_a \in Q_a$ and move $S + (q_{\mathrm{cur}} - q_a)^2 + 1$ into coordinate $1$. Since $(S, q_{\mathrm{cur}}, q_{\mathrm{cur}}^2, 1) \in \mathbb{Q}^4$ and every term is a rational square, coordinate $1$ equals $1$ iff $q_{\mathrm{cur}} = q$ at every step and $q_{\mathrm{cur}} = q_a$ at the end. Thus regular witnesses like $K_N$ all lie in $\mathfrak{L}(\mathrm{rtNBVASIZE}(4))$ and cannot separate $\mathrm{rtNVASIZE}$ above size $4$; proving or refuting a strict $\mathrm{rtNVASIZE}$ hierarchy, as well as OP2 ($\mathrm{rtNVA}$ vs. $\mathrm{rtNBVA}$), remains open.
