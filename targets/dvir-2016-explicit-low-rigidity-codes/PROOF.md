# Explicit Asymptotically Good $\epsilon$-Balanced Binary Linear Codes with Optimal Low Matrix Rigidity

**Target:** `targets/dvir-2016-explicit-low-rigidity-codes`  
**Status Label:** Written proof, internally audited (blind Pro audit `audit-115` Pass 1 PASS in `AUDIT.md`; independent Gate 1 exact verifier `check-75` PASS in `notes/check-75-verify.py`; Gate 5 coordinator-verified; not externally peer reviewed; unconditional affirmative deterministic derandomization of Dvir 2016 / Goldreich MC 209 Theorem 1 and Ramya 2020 §7 Open Problem 5).

---

## 0. Problem Statement and Exact Primary-Source Context

Let $M \in \mathbb{F}_2^{k \times n}$ be a binary matrix. Its *sparsity* $\operatorname{spar}(M)$ is its number of non-zero entries, and its *matrix rigidity* at rank $r \in \{0, 1, \dots, k\}$ over $\mathbb{F}_2$ is
$$R_M^{\mathbb{F}_2}(r) := \min\bigl\{\operatorname{spar}(S) : S, L \in \mathbb{F}_2^{k \times n},\; M = S + L,\; \operatorname{rk}_{\mathbb{F}_2}(L) \le r\bigr\}.$$

Systematic generator matrices $G = [I_k \mid A]$ of asymptotically good linear codes are classically known to yield high rigidity $R_A(r) = \Omega\!\left(\frac{n^2}{r}\log\frac{n}{r}\right)$ (see Friedman [Fri93] and Ramya [Ram20, §6.1, Theorem 6.3]). In October 2016, Zeev Dvir proved probabilistically that *non-systematic* generator matrices of asymptotically good (even $\epsilon$-balanced) binary linear codes can nevertheless have optimal low rigidity matching Friedman's lower bound across the entire rank spectrum. As reported verbatim in Oded Goldreich's *My Choices* (MC 209, Oct. 30, 2016) [Dvi16]:

> **Theorem 1 ([Dvi16], Goldreich MC 209, `209.pdf`):** *"For every sufficiently small constant $\epsilon > 0$, all sufficiently large $k$, and every $d \in [k/4]$, there exist an $n = O(k)$ and a $k$-by-$n$ matrix $M$ such that every non-zero linear combination of the rows of $M$ has Hamming weight $(0.5 \pm \epsilon)\cdot n$ but the matrix $M$ has rigidity at most $O(kn/d)$ with respect to rank $10 d \log(k/d)$."*

This probabilistic theorem and the open problem of explicitly derandomizing it are highlighted in C. Ramya's survey *"Recent Progress on Matrix Rigidity"* (`arXiv:2009.09460v1`, Sep. 2020) [Ram20]:

> **Remark 6.4 ([Ram20], §6.1, `rigidity-codes.tex` `\label{rem:dvir}`, L54–58):** *"Although matrices of high rigidity can be obtained from generator matrices of asymptotically good linear codes, [Dvir16] obtained a distribution $\mathcal{D}$ of matrices such that for $G \sim D$, $G$ generates a good linear code but with high probability $R_G(r) \leq O(n^2/r)$ for any $r \leq O(r \log(\frac{n}{r}))$."* *(Note: [Ram20, L57] slightly misquotes the exact parameter dependence from [Dvi16] Theorem 1 above, which gives rigidity $O(kn/d)$ at rank $r = 10 d \log_2(k/d)$, i.e., $R_M(r) = O\!\left(\frac{n^2}{r}\log\frac{n}{r}\right)$.)*
>
> **Open Problem 5 ([Ram20], §7, `discussion.tex`, L19):** *"In connection with error-correcting codes, can we obtain explicit constructions of good linear error-correcting codes whose generator matrices have low rigidity? A standard methodology is to use techniques from derandomization toolkit to derandomize the result of [Dvir16] mentioned in Remark 6.4."*

Here a code family is *explicit* if every entry of its generator matrix (indeed, the entire $k \times n$ generator matrix) can be constructed in deterministic polynomial time ([Ram20, §6.2, `rigidity-codes.tex` L85]).

### Comparison to Prior Explicit Constructions
- **Spielman [Spi96] + Valiant [Val77]:** Linear-time encodable codes ($O(n)$ size, $O(\log n)$ depth) yield only Valiant's depth-reduction bound $R_M(O(n/\log\log n)) \le n^{1+\delta}$, which neither achieves $O(n)$ rigidity at linear rank nor gives any non-trivial bound at sublinear ranks $r = n^\alpha$ ($\alpha < 1$).
- **Gál–Hansen–Koucký–Pudlák–Viola [GHKPV13]:** Probabilistic (non-explicit) constant-depth parity circuits for good linear codes.
- **Cook–Moshkovitz [CM24] (`ECCC TR24-032` Rev. 1):** Constructs an explicit random-access linear encoder running in time $n^{1+o(1)}$ and space $\operatorname{polylog}(n)$ (without addressing matrix rigidity; even turning a depth-2 / size-$s = n^{1+o(1)}$ encoder into a low-rank plus sparse decomposition loses an $n^{o(1)}$ factor over Friedman/Dvir and fails to reach $O(n)$ at linear rank or $O\!\left(\frac{n^2}{r}\log\frac{n}{r}\right)$ across the rank spectrum).
- **Friedman [Fri93]:** Any generator matrix $M$ of an asymptotically good binary linear code satisfies $R_M^{\mathbb{F}_2}(r) = \Omega\!\left(\frac{n^2}{r}\log\frac{n}{r}\right)$ for $r \le \delta_0 n$. Our explicit construction matches both Dvir [Dvi16] and Friedman [Fri93] up to a constant factor across the entire parameter range.

---

## 1. Main Theorem

For $v \in \mathbb{F}_2^m$, write $\mathrm{wt}(v) := |\{j \in [m] : v_j = 1\}|$ for its Hamming weight, and let $\log_2$ denote the base-2 logarithm. All vectors $x \in \mathbb{F}_2^k$ are row vectors, and all matrix arithmetic in code constructions is over $\mathbb{F}_2$ unless explicitly stated otherwise.

**Theorem 1 (Main Theorem — Explicit $\epsilon$-Balanced Good Binary Codes with Optimal Low Rigidity).**
*There exist universal constants $C_{\mathrm{len}}, C_{\mathrm{sp}} > 0$ and $k_0 \in \mathbb{N}$ such that for every $\epsilon \in (0, 1/4)$, every integer $k \ge k_0$, and every integer $d \in [1, \lfloor k/4 \rfloor]$, there is a deterministic algorithm running in time $\mathrm{poly}(k, 1/\epsilon)$ that outputs a binary matrix $M \in \mathbb{F}_2^{k \times n}$ of block length*
$$n \le C_{\mathrm{len}} \cdot (1/\epsilon)^{C_{\mathrm{len}}} \cdot k = O_\epsilon(k)$$
*together with an explicit decomposition $M = S_{\mathrm{final}} + L_{\mathrm{final}}$ over $\mathbb{F}_2$ such that:*
1. **($\epsilon$-Balanced Asymptotically Good Linear Code):** *Every non-zero $x \in \mathbb{F}_2^k \setminus \{0\}$ satisfies*
   $$\left(\frac{1}{2} - \epsilon\right) n \le \mathrm{wt}(x M) \le \left(\frac{1}{2} + \epsilon\right) n.$$
   *In particular, $\operatorname{rk}_{\mathbb{F}_2}(M) = k$, the code $C = \{x M : x \in \mathbb{F}_2^k\} \subseteq \mathbb{F}_2^n$ has constant rate $k/n = \Omega_\epsilon(1)$, and relative minimum distance $\ge \frac{1}{2} - \epsilon$.*
2. **(Optimal Low Rigidity matching [Dvi16] and [Fri93]):** *Setting $r := \min\bigl(k,\; \lceil 10 d \log_2(k/d) \rceil\bigr)$,*
   $$\operatorname{rk}_{\mathbb{F}_2}(L_{\mathrm{final}}) \le r \qquad\text{and}\qquad \operatorname{spar}(S_{\mathrm{final}}) \le C_{\mathrm{sp}} \cdot \log_2(1/\epsilon) \cdot \frac{k n}{d}.$$
   *Consequently, for every $d \in [1, \lfloor k/4 \rfloor]$ (with $r = \Theta(d \log_2(k/d))$ for $d \le \lfloor k/40 \rfloor$),*
   $$R_M^{\mathbb{F}_2}(r) \le C_{\mathrm{sp}} \cdot \log_2(1/\epsilon) \cdot \frac{k n}{d} = O_\epsilon\!\left(\frac{n^2}{r}\log\frac{n}{r}\right).$$

**Corollary 1 (Extreme Rank Regimes).**
- *(Linear rank, linear rigidity):* For any constant $\gamma \in (0, 1/40]$ and every $k \ge \max(k_0, \lceil 2/\gamma \rceil)$, taking $d = \lfloor \gamma k \rfloor \ge \gamma k / 2 \ge 1$ gives an explicit $\epsilon$-balanced binary linear code with $r \le \lceil 10 \gamma \log_2(2/\gamma) k \rceil = O(\gamma \log(1/\gamma) n)$ (arbitrarily small linear rank) and exact linear rigidity $R_M^{\mathbb{F}_2}(r) = O_{\epsilon, \gamma}(n)$.
- *(Polynomial sublinear rank):* For any $\theta \in (0, 1)$ and every sufficiently large $k \ge k_0$ with $1 \le \lfloor k^\theta \rfloor \le \lfloor k/40 \rfloor$, taking $d = \lfloor k^\theta \rfloor$ gives $r = \Theta(n^\theta \log n)$ and $R_M^{\mathbb{F}_2}(r) = O_\epsilon(n^{2-\theta}) = O_\epsilon\!\left(\frac{n^2}{r}\log\frac{n}{r}\right)$ (for $\theta = 1/2$, $r = \Theta(\sqrt{n}\log n)$ and $R_M^{\mathbb{F}_2}(r) = O_\epsilon(n^{3/2})$).

---

## 2. Proof Architecture and Block Reduction (Lemma 1)

We prove Theorem 1 in two modular stages:
- **Stage I (Constant-Distance Low-Rigidity Code $M_0$, Lemmas 1–6):** Construct in deterministic $\mathrm{poly}(k)$ time a generator matrix $M_0 \in \mathbb{F}_2^{k \times n_0}$ with $n_0 = \Theta(k)$ and an absolute constant relative minimum distance $\delta_0 > 0$ (independent of $k, d, \epsilon$) admitting an explicit decomposition $M_0 = S_0 + L_0$ with $\operatorname{rk}_{\mathbb{F}_2}(L_0) \le r$ and $\operatorname{spar}(S_0) = O(k n_0 / d)$.
- **Stage II (Expander-Walk Parity Balancing $M = M_{\mathrm{pad}} P_t$, Lemma 7):** Zero-pad $M_0$ to length $N_{\mathrm{bal}} = 4^q \in [2n_0, 8n_0)$ so every non-zero codeword has relative weight in $[\delta_{\mathrm{bal}}, 1/2]$, then right-multiply by the odd-$t$-vertex walk parity incidence matrix $P_t$ on a constant-degree spectral expander with $t = O(\log(1/\epsilon))$. This contracts all codeword biases to $\le 2\epsilon$, preserves $\operatorname{rk}(L_{\mathrm{pad}} P_t) \le r$, and scales $\operatorname{spar}(S_{\mathrm{pad}} P_t) / n$ by only $O(t) = O(\log(1/\epsilon))$.

Notice first that if $d \in (\lfloor k/40 \rfloor, \lfloor k/4 \rfloor]$, then since $x \mapsto 10 x \log_2(1/x)$ is strictly increasing on $(0, 1/e)$ and $1/4 < 1/e$, we have
$$10 d \log_2(k/d) > 10 \cdot \frac{k}{40} \log_2(40) = \frac{\log_2(40)}{4} k > k$$
(as $40 > 16 = 2^4$), so $r = \min(k, \lceil 10 d \log_2(k/d) \rceil) = k$. In that range, applying our construction at $d_1 := \lfloor k/40 \rfloor$ produces an explicit $\epsilon$-balanced matrix $M \in \mathbb{F}_2^{k \times n}$ whose trivial decomposition $S_{\mathrm{final}} = 0$, $L_{\mathrm{final}} = M$ already satisfies $\operatorname{rk}_{\mathbb{F}_2}(L_{\mathrm{final}}) = k = r$ and $\operatorname{spar}(S_{\mathrm{final}}) = 0 \le C_{\mathrm{sp}}\log_2(1/\epsilon)\cdot kn/d$. Hence we assume without loss of generality that
$$1 \le d \le \left\lfloor \frac{k}{40} \right\rfloor.$$

**Lemma 1 (Three-Regime Block Reduction).**
*Fix integers $k \ge k_0$ and $d \in [1, \lfloor k/40 \rfloor]$, and let $w_{\mathrm{top}} \in [1, 2k]$ be a threshold with $w_{\mathrm{top}} \ge c_{\mathrm{top}} k$ for an absolute constant $c_{\mathrm{top}} \in (0, 1)$. Suppose we have explicit binary matrices:*
1. *(Low-weight block)* $U \in \mathbb{F}_2^{k \times r}$ *with $r \le \min(k, \lceil 10 d \log_2(k/d) \rceil)$ such that $K := \ker(U^\top) \subseteq \mathbb{F}_2^k$ has minimum Hamming distance $d_{\min}(K) \ge d$, and $V_2 \in \mathbb{F}_2^{r \times n_2}$ with $n_2 \le 16 k$ such that every non-zero $z \in \mathbb{F}_2^r$ satisfies $\mathrm{wt}(z V_2) \ge c_2^* k$ (for an absolute constant $c_2^* > 0$, taking $n_2 = 0$ if $r = 0$);*
2. *(Medium-weight block, needed only when $d < w_{\mathrm{top}}$)* $S \in \mathbb{F}_2^{k \times m_{-1}}$ *with $c_S k \le m_{-1} \le C_S k$ (absolute constants $0 < c_S \le C_S$) such that every $x \in \mathbb{F}_2^k$ with $d \le \mathrm{wt}(x) < w_{\mathrm{top}}$ satisfies $\mathrm{wt}(x S) \ge \delta_S m_{-1}$ (for an absolute constant $\delta_S > 0$), and $\operatorname{spar}(S) \le C_{\mathrm{spar}} \frac{k m_{-1}}{d}$ (for an absolute constant $C_{\mathrm{spar}} > 0$).*

*Define the block concatenation $M_0 := [I_k \mid S \mid U V_2] \in \mathbb{F}_2^{k \times n_0}$ (omitting $S$ if $d \ge w_{\mathrm{top}}$), where $n_0 := k + m_{-1} + n_2 \le (1 + C_S + 16) k =: C_0 k$. Then:*
- *(Constant minimum distance):* *Every non-zero $x \in \mathbb{F}_2^k$ satisfies $\mathrm{wt}(x M_0) \ge \delta_0 n_0$, where $\delta_0 := \min(c_{\mathrm{top}},\, \delta_S c_S,\, c_2^*) / C_0 > 0$ is an absolute constant.*
- *(Low rigidity):* *Writing $M_0 = S_0 + L_0$ with $S_0 := [I_k \mid S \mid 0]$ and $L_0 := [0 \mid 0 \mid U V_2]$, we have $\operatorname{rk}_{\mathbb{F}_2}(L_0) \le r$ and*
  $$\operatorname{spar}(S_0) = k + \operatorname{spar}(S) \le (1 + C_{\mathrm{spar}}) \frac{k n_0}{d}.$$

*Proof.*
Let $x \in \mathbb{F}_2^k \setminus \{0\}$. Because the three column blocks of $M_0$ are disjoint, $\mathrm{wt}(x M_0) = \mathrm{wt}(x) + \mathrm{wt}(x S) + \mathrm{wt}(x U V_2)$ (with the middle term absent if $d \ge w_{\mathrm{top}}$).
- If $\mathrm{wt}(x) \ge w_{\mathrm{top}}$, then $\mathrm{wt}(x M_0) \ge \mathrm{wt}(x) \ge c_{\mathrm{top}} k \ge (c_{\mathrm{top}}/C_0) n_0$.
- If $d \le \mathrm{wt}(x) < w_{\mathrm{top}}$, then $\mathrm{wt}(x M_0) \ge \mathrm{wt}(x S) \ge \delta_S m_{-1} \ge \delta_S c_S k \ge (\delta_S c_S / C_0) n_0$.
- If $1 \le \mathrm{wt}(x) < d$, then $x \notin K = \ker(U^\top)$ since $d_{\min}(K) \ge d$, so $z := x U \in \mathbb{F}_2^r$ is non-zero (note $r \ge 1$ whenever $d \ge 2$), giving $\mathrm{wt}(x M_0) \ge \mathrm{wt}(z V_2) \ge c_2^* k \ge (c_2^*/C_0) n_0$.

Hence $\mathrm{wt}(x M_0) \ge \delta_0 n_0$ for all $x \neq 0$. For rigidity, $\operatorname{rk}_{\mathbb{F}_2}(L_0) = \operatorname{rk}_{\mathbb{F}_2}(U V_2) \le r$, and since $d \le k \le n_0$ and $m_{-1} \le n_0$,
$$\operatorname{spar}(S_0) = k + \operatorname{spar}(S) \le \frac{k n_0}{d} + C_{\mathrm{spar}}\frac{k m_{-1}}{d} \le (1 + C_{\mathrm{spar}})\frac{k n_0}{d}. \qquad\square$$

---

## 3. Explicit Low-Weight Block $U V_2$ Across All $d \in [1, \lfloor k/40 \rfloor]$ (Lemma 2)

A key subtlety in derandomizing [Dvi16] is that standard BCH codes have redundancy $O(d \log k)$, which exceeds $O(d \log(k/d))$ when $d = k^{1 - o(1)}$ (e.g., $d = k/\log k$ or $d = \gamma k$). We resolve the entire range $1 \le d \le \lfloor k/40 \rfloor$ cleanly by combining shortened primitive binary BCH codes for $d \le 6\sqrt{k}$ with bit-expanded **Garcia–Stichtenoth algebraic-geometric codes on Artin–Schreier intermediate subextensions** $E_j = F_{m+1}^W$ for $6\sqrt{k} < d \le \lfloor k/40 \rfloor$.

**Lemma 2 (Explicit High-Rate Parity-Check $U^\top$ and Good Code $V_2$).**
*For every integer $k \ge 10^4$ and every integer $d \in [1, \lfloor k/40 \rfloor]$:*
1. *There is a deterministic $\mathrm{poly}(k)$-time algorithm that outputs a binary matrix $U \in \mathbb{F}_2^{k \times r}$ with $r \le \min\bigl(k,\; \lceil 10 d \log_2(k/d) \rceil\bigr)$ (in fact $r < 4 d \log_2(k/d)$ for $d \ge 2$) such that $K := \ker(U^\top) \subseteq \mathbb{F}_2^k$ has minimum distance $d_{\min}(K) \ge d$.*
2. *For every integer $r \in [1, k]$, there is a deterministic $\mathrm{poly}(k)$-time algorithm that outputs a binary matrix $V_2 \in \mathbb{F}_2^{r \times n_2}$ with $n_2 \le 16 k$ such that every non-zero $z \in \mathbb{F}_2^r$ satisfies $\mathrm{wt}(z V_2) \ge \frac{1}{80} k$.*

*Proof of Part 1 (Construction of $U^\top$).*
We split into three regimes for $d \in [1, \lfloor k/40 \rfloor]$:

**Case 1a ($d = 1$).** Set $r = 0$ and let $U$ be the empty $k \times 0$ matrix; then $K = \mathbb{F}_2^k$ has $d_{\min}(K) = 1 = d$.

**Case 1b ($2 \le d \le 6\sqrt{k}$): Shortened Primitive Binary BCH Code.**
Let $t := \lceil \log_2(k + 1) \rceil$. By Shoup's deterministic algorithm [Sho90], construct an irreducible polynomial of degree $t$ over $\mathbb{F}_2$ in time $\mathrm{poly}(t) = \mathrm{poly}(\log k)$, giving explicit field arithmetic in $\mathbb{F}_{2^t}$ with $|\mathbb{F}_{2^t}^\times| = 2^t - 1 \ge k$. Fix $k$ distinct non-zero elements $\alpha_1, \dots, \alpha_k \in \mathbb{F}_{2^t}^\times$ (e.g., the first $k$ non-zero bit-strings of length $t$) and a fixed $\mathbb{F}_2$-basis of $\mathbb{F}_{2^t}$.
Let $h := \lceil (d - 2)/2 \rceil \ge 0$, and form the binary parity-check matrix $H_{\mathrm{BCH}} \in \mathbb{F}_2^{r \times k}$ with $r := 1 + h t$ rows consisting of:
- the all-ones row $(1, 1, \dots, 1) \in \mathbb{F}_2^k$ (exponent $0$), and
- for each $j \in \{1, \dots, h\}$, the $t$ binary rows expanding the $\mathbb{F}_{2^t}$-vector $(\alpha_1^{2j-1}, \dots, \alpha_k^{2j-1}) \in \mathbb{F}_{2^t}^k$.

Set $U := H_{\mathrm{BCH}}^\top$. If $x \in \ker(H_{\mathrm{BCH}}) \subseteq \mathbb{F}_2^k$, then $\sum_{i=1}^k x_i \alpha_i^0 = 0$ and $\sum_{i=1}^k x_i \alpha_i^{2j-1} = 0$ for all $1 \le j \le h$. Because $x_i \in \mathbb{F}_2$ satisfies $x_i^2 = x_i$ and $(a + b)^2 = a^2 + b^2$ in characteristic $2$, repeated squaring implies $\sum_{i=1}^k x_i \alpha_i^\ell = 0$ for every integer $\ell = 2^s(2j-1)$ with $1 \le 2j-1 \le 2h - 1$ and $s \ge 0$, which covers all integers $\ell \in \{1, 2, \dots, 2h\}$. Together with $\ell = 0$ and $2h \ge d - 2$, we obtain $\sum_{i=1}^k x_i \alpha_i^\ell = 0$ for all $d - 1$ consecutive exponents $\ell = 0, 1, \dots, d - 2$. Since $\alpha_1, \dots, \alpha_k$ are distinct, any $d - 1$ columns of the $(d-1) \times k$ Vandermonde matrix $(\alpha_i^\ell)$ are linearly independent over $\mathbb{F}_{2^t}$, so every non-zero $x \in \ker(H_{\mathrm{BCH}})$ has $\mathrm{wt}(x) \ge d$.

For the redundancy bound, since $k \ge 10^4 > 6^4 = 1296$, we have $6 < k^{1/4}$, so $d \le 6\sqrt{k}$ gives $k/d \ge \sqrt{k}/6 > k^{1/4}$, hence $\log_2(k/d) > \frac{1}{4}\log_2 k$. Also $k \ge 10^4 > 2^{13}$ implies $\log_2 k > 13$ and $t = \lceil \log_2(k+1) \rceil < \log_2 k + 2 < 2\log_2 k$. Since $h = \lceil (d-2)/2 \rceil \le (d-1)/2$ and $\log_2 k > 1$,
$$r = 1 + h t < 1 + (d - 1)\log_2 k \le d \log_2 k < 4 d \log_2(k/d) < 10 d \log_2(k/d).$$
The runtime is $\mathrm{poly}(k)$.

**Case 1c ($6\sqrt{k} < d \le \lfloor k/40 \rfloor$): Bit-Expanded Garcia–Stichtenoth AG Codes on Artin–Schreier Subextensions.**
Choose the smallest integer $a \ge 2$ such that
$$a \cdot 2^{a-1} \ge \left\lceil \frac{k}{d} \right\rceil,$$
and set $q := 2^a$ and $N := \lceil k / (2a) \rceil$. We first verify four elementary bounds:
1. *(Range of $a$ and $q$):* Since $d \le k/40$, $\lceil k/d \rceil \ge 40$, while $4 \cdot 2^3 = 32 < 40$; thus $a \ge 5$ and $q \ge 32$. By minimality of $a$, $(a - 1) 2^{a-2} < \lceil k/d \rceil$. Since $a - 1 \ge 4$, we have $q = 4 \cdot 2^{a-2} \le (a - 1) 2^{a-2} < \lceil k/d \rceil$, so as $q$ is an integer, $q \le \lceil k/d \rceil - 1 < k/d$, giving
   $$a = \log_2 q < \log_2(k/d).$$
   Moreover, $q = \frac{4}{a-1}\cdot (a-1) 2^{a-2} < \frac{4}{a-1}\lceil k/d \rceil \le \frac{4}{a-1} \cdot \frac{41}{40}\frac{k}{d}$.
2. *(Sufficiently many base splitting places, $N > n_1 := q(q-1)$):* Since $d > 6\sqrt{k}$ ($k^2/d^2 < k/36$) and $\frac{a}{(a-1)^2} \le \frac{5}{16}$ for all $a \ge 5$,
   $$2a \cdot q(q-1) < 2 a q^2 < 2 \cdot \frac{16 a}{(a-1)^2} \cdot \left(\frac{41}{40}\right)^2 \frac{k^2}{d^2} < 2 \cdot 5 \cdot \frac{1681}{1600} \cdot \frac{k}{36} = \frac{1681}{5760} k < k \le 2a N,$$
   so $n_1 = (q - 1)q < N$.
3. *(Non-trivial degree, $d < N$):* Since $a < \log_2(k/d)$, $k/d \ge 40$, and $x \mapsto \frac{\log_2 x}{x}$ is strictly decreasing on $[e, \infty)$,
   $$\frac{2 a d}{k} < \frac{2 \log_2(k/d)}{k/d} \le \frac{2 \log_2(40)}{40} < \frac{12}{40} < 1 \implies d < \frac{k}{2a} \le N.$$
4. *(Overhead ratio):* Since $q = 2^a \ge 32$, $q - 1 \ge \frac{31}{32} q = \frac{31}{16}\cdot 2^{a-1} \ge \frac{31}{16}\cdot \frac{k}{a d}$. As $2 N < \frac{k}{a} + 2$,
   $$\frac{2 N}{q - 1} < \frac{k/a}{31 k / (16 a d)} + \frac{2}{31} = \frac{16}{31} d + \frac{2}{31} \le d \qquad (\text{for all } d \ge 1).$$

Now consider the **Garcia–Stichtenoth optimal tower** [GS96] over $\mathbb{F}_{q^2}$ ($q = 2^a$): $F_1 = \mathbb{F}_{q^2}(x_1)$, and for $m \ge 1$, $F_{m+1} = F_m(x_{m+1})$ with Artin–Schreier equation
$$x_{m+1}^q + x_{m+1} = \frac{x_m^q}{x_m^{q-1} + 1}.$$
We recall its fundamental properties from [GS96, Theorem 2.10 & Section 2] and [SAKSD01, Section II]:
- The pole $P_\infty$ of $x_1$ in $F_1$ is totally ramified in $F_m$ for every $m \ge 1$; denote the unique place above $P_\infty$ in $F_m$ by $Q_\infty^{(m)}$.
- Let $\Omega_1 := \{\alpha \in \mathbb{F}_{q^2} : \alpha^q + \alpha \ne 0\}$, which has size $q^2 - q = (q - 1)q$. For every $\alpha_m \in \Omega_1$, we have $\alpha_m \ne 0$ and $\alpha_m^{q-1} + 1 = (\alpha_m^q + \alpha_m)/\alpha_m \ne 0$; moreover, $y := \alpha_m^q / (\alpha_m^{q-1} + 1) = \alpha_m^{q+1}/(\alpha_m^q + \alpha_m)$ satisfies $y^q = y \in \mathbb{F}_q^\times$, so $X^q + X = y$ has $q$ distinct roots $\alpha_{m+1} \in \mathbb{F}_{q^2}$, each satisfying $\alpha_{m+1}^q + \alpha_{m+1} = y \ne 0$ (hence $\alpha_{m+1} \in \Omega_1$). By induction, every place in $\Omega_1$ splits completely at every step of the tower, yielding a set $\mathcal{S}_m$ of $n_m := (q - 1) q^m$ distinct $\mathbb{F}_{q^2}$-rational places in $F_m$ (all disjoint from $Q_\infty^{(m)}$), explicitly indexed by tuples $(\alpha_1, \dots, \alpha_m) \in \Omega_1^m$ satisfying the recurrence.
- The genus of $F_m$ satisfies $g(F_m) = (q^{m/2} - 1)^2$ for even $m$ and $(q^{(m+1)/2} - 1)(q^{(m-1)/2} - 1)$ for odd $m$; in all cases $g(F_m) \le q^m = n_m / (q - 1)$.

Since $n_1 = (q - 1)q < N$, let $m \ge 1$ be the unique integer such that $n_m \le N < n_{m+1} = q n_m$. Because $\mathbb{F}_{q^2}$ has characteristic $2$, the roots of $T^q + T = 0$ in $\mathbb{F}_{q^2}$ are precisely $\mathbb{F}_q$. Therefore $F_{m+1} / F_m$ is a Galois extension of degree $q = 2^a$ with elementary abelian $2$-group
$$\operatorname{Gal}(F_{m+1}/F_m) = \bigl\{\sigma_\beta : x_{m+1} \mapsto x_{m+1} + \beta \;\big|\; \beta \in \mathbb{F}_q\bigr\} \cong (\mathbb{F}_q, +) \cong (\mathbb{F}_2^a, +).$$
Choose $j \in \{0, 1, \dots, a\}$ so that $2^j n_m \in [N, 2N)$ (possible since $n_m \le N < 2^a n_m$, so the smallest $j \ge 0$ with $2^j n_m \ge N$ satisfies $0 \le j \le a$ and $2^j n_m < 2N$). Fix any $\mathbb{F}_2$-subspace $W \le \mathbb{F}_q$ of dimension $a - j$ (codimension $j$; when $j = a$, $W = \{0\}$ and $E_a = F_{m+1}$) with explicit basis $\beta_1, \dots, \beta_{a-j} \in \mathbb{F}_q$, and let $E_j := F_{m+1}^W$ be the fixed field of $\{\sigma_\beta : \beta \in W\}$, so $[E_j : F_m] = 2^j$ and $[F_{m+1} : E_j] = 2^{a-j}$.
- **Splitting places of $E_j$:** Every place in $\mathcal{S}_m$ splits completely in $F_{m+1}$ into $q$ places, hence splits completely in $E_j$ into $2^j$ distinct rational places; equivalently, the places of $E_j$ above $\Omega_1$ are in bijection with the $N_{\mathrm{split}}(E_j) := 2^j n_m \in [N, 2N)$ orbits of $W$ acting freely on $\mathcal{S}_{m+1}$ by $\pi_\beta(\alpha_1, \dots, \alpha_m, \alpha_{m+1}) = (\alpha_1, \dots, \alpha_m, \alpha_{m+1} + \beta)$.
- **Genus of $E_j$:** Because $F_{m+1}/E_j$ is a Galois (hence separable) extension of degree $2^{a-j}$ with non-negative different degree, the Riemann–Hurwitz genus formula gives
  $$2 g(F_{m+1}) - 2 = 2^{a-j}\bigl(2 g(E_j) - 2\bigr) + \deg\operatorname{Diff}(F_{m+1}/E_j) \ge 2^{a-j}\bigl(2 g(E_j) - 2\bigr),$$
  whence
  $$g(E_j) - 1 \le \frac{g(F_{m+1}) - 1}{2^{a-j}} < \frac{q^{m+1}}{2^{a-j}} = 2^j q^m = \frac{N_{\mathrm{split}}(E_j)}{q - 1} < \frac{2 N}{q - 1} \le d.$$
- **Riemann–Roch space and deterministic $\mathrm{poly}(k)$-time construction:** Let $Q_\infty^{(j)}$ be the unique place of $E_j$ above $P_\infty$ (under $Q_\infty^{(m+1)}$ with ramification index $e(Q_\infty^{(m+1)} \mid Q_\infty^{(j)}) = 2^{a-j}$), and set $\alpha := N - d \ge 1$. For any $f \in F_{m+1}$, we have $f \in E_j \iff \sigma_\beta(f) = f$ for all $\beta \in W$, and for $f \in E_j \setminus \{0\}$, $v_{Q_\infty^{(m+1)}}(f) = 2^{a-j} v_{Q_\infty^{(j)}}(f)$ and the poles of $f$ in $F_{m+1}$ are precisely the places above the poles of $f$ in $E_j$. Therefore we have the exact identity of $\mathbb{F}_{q^2}$-vector spaces:
  $$\mathcal{L}_{E_j}\!\left(\alpha Q_\infty^{(j)}\right) = \mathcal{L}_{F_{m+1}}\!\left(2^{a-j}\alpha Q_\infty^{(m+1)}\right)^W.$$
  Note that since $k \ge 10^4$ and $a < \log_2(k/d) < \frac{1}{2}\log_2 k$, we have $\frac{k}{2a} > 100$ and $N = \lceil k/(2a) \rceil < \frac{k}{2a} + 1 < \frac{k}{a} \le \frac{k}{5}$; combined with $q < k/d < \sqrt{k}/6$ (from $d > 6\sqrt{k}$), this gives
  $$n_{m+1} = q n_m = 2^{a-j} N_{\mathrm{split}}(E_j) < 2 q N < 2 \cdot \frac{\sqrt{k}}{6} \cdot \frac{k}{5} = \frac{1}{15} k^{3/2} < k^{3/2}.$$
  Using the deterministic polynomial-time algorithm of **Shum–Aleshnikov–Kumar–Stichtenoth–Deolalikar** [SAKSD01, Theorem 1 & Section V] (requiring $O((n_{m+1}\log_q n_{m+1})^3) = O(k^{9/2}\log^3 k)$ operations in $\mathbb{F}_{q^2}$, hence deterministic $\mathrm{poly}(k)$ bit operations, with $\mathbb{F}_{q^2}$ constructed deterministically via [Sho90]), compute a basis $f_1, \dots, f_B$ of $\mathcal{L}_{F_{m+1}}(2^{a-j}\alpha Q_\infty^{(m+1)})$ together with the evaluation matrix $E_{\mathrm{full}} \in \mathbb{F}_{q^2}^{B \times n_{m+1}}$ whose $(s, P)$-entry is $f_s(P)$ for $P \in \mathcal{S}_{m+1}$.
  Since $\alpha = N - d < N \le N_{\mathrm{split}}(E_j)$, we have $2^{a-j}\alpha < 2^{a-j} N_{\mathrm{split}}(E_j) = n_{m+1}$, so no non-zero function in $\mathcal{L}_{F_{m+1}}(2^{a-j}\alpha Q_\infty^{(m+1)})$ can vanish on all $n_{m+1}$ places in $\mathcal{S}_{m+1}$. Hence the evaluation map $\mathrm{ev}_{\mathcal{S}_{m+1}} : \mathcal{L}_{F_{m+1}}(2^{a-j}\alpha Q_\infty^{(m+1)}) \hookrightarrow \mathbb{F}_{q^2}^{n_{m+1}}$ is injective. Furthermore, for every $\beta \in W$, $f \in \mathcal{L}_{F_{m+1}}(2^{a-j}\alpha Q_\infty^{(m+1)})$, and $P \in \mathcal{S}_{m+1}$, $(\sigma_\beta f)(P) = f(\pi_\beta(P))$. By injectivity of $\mathrm{ev}_{\mathcal{S}_{m+1}}$, a linear combination $f = \sum_{s=1}^B c_s f_s$ belongs to $\mathcal{L}_{E_j}(\alpha Q_\infty^{(j)})$ if and only if its evaluation vector $v = c E_{\mathrm{full}} \in \mathbb{F}_{q^2}^{n_{m+1}}$ satisfies $v_{\pi_{\beta_t}(P)} = v_P$ for all $t \in \{1, \dots, a-j\}$ and all $P \in \mathcal{S}_{m+1}$. Solving this explicit system of $(a-j) n_{m+1}$ homogeneous linear equations in $B \le n_{m+1}$ unknowns over $\mathbb{F}_{q^2}$ via Gaussian elimination takes time $O(a \cdot n_{m+1}^3) = \mathrm{poly}(k)$ and yields an explicit basis of the evaluation code on the $N_{\mathrm{split}}(E_j)$ $W$-orbits.
- **Bit-expansion and shortening to exact length $k$:** Select the first $N$ distinct $W$-orbits $P_1, \dots, P_N$ and restrict each basis vector to one representative per orbit. By Riemann–Roch on $E_j$, the resulting $\mathbb{F}_{q^2}$-linear code $C_{\mathrm{AG}} \subseteq \mathbb{F}_{q^2}^N$ has dimension $K_{\mathrm{AG}} = \dim \mathcal{L}_{E_j}(\alpha Q_\infty^{(j)}) \ge \alpha + 1 - g(E_j)$ (since $\alpha < N$, evaluation on $P_1, \dots, P_N$ is injective) and minimum symbol distance $\ge N - \alpha = d$, with $\mathbb{F}_{q^2}$-redundancy
  $$N - K_{\mathrm{AG}} \le (N - \alpha) + \bigl(g(E_j) - 1\bigr) < d + d = 2 d.$$
  Fix an $\mathbb{F}_2$-basis of $\mathbb{F}_{q^2}$ (dimension $2a$) and expand every $\mathbb{F}_{q^2}$-coordinate into $2a$ bits. This yields an explicit $[2a N,\, 2a K_{\mathrm{AG}}]_2$ binary linear code $C_{\mathrm{bin}}$ whose minimum Hamming distance is at least $d$ (every non-zero $\mathbb{F}_{q^2}$-symbol has binary Hamming weight at least $1$) and whose binary redundancy is $r_0 := 2a(N - K_{\mathrm{AG}}) < 4 a d$. Finally, since $0 \le 2a N - k < 2a$, *shorten* $C_{\mathrm{bin}}$ on the last $2a N - k$ coordinates (intersect with the subspace where those $2a N - k$ coordinates vanish, then delete them) to obtain an explicit binary linear code $K \subseteq \mathbb{F}_2^k$ of minimum distance $d_{\min}(K) \ge d$ and dimension $\dim K \ge 2a K_{\mathrm{AG}} - (2a N - k) = k - r_0$, hence redundancy
  $$r := k - \dim K \le r_0 < 4 a d < 4 d \log_2(k/d) < 10 d \log_2(k/d).$$
  Computing a parity-check matrix $U^\top \in \mathbb{F}_2^{r \times k}$ of $K$ by Gaussian elimination over $\mathbb{F}_2$ takes time $O(k^3) = \mathrm{poly}(k)$.

---

*Proof of Part 2 (Construction of $V_2 \in \mathbb{F}_2^{r \times n_2}$ via Explicit Justesen Codes [Jus72]).*
We first construct in deterministic $\mathrm{poly}(r)$ time an explicit $[m_2, r, d_2]_2$ binary linear code with generator matrix $G_{\mathrm{good}} \in \mathbb{F}_2^{r \times m_2}$ satisfying $m_2 \le 16 r$ and $d_2 \ge \frac{1}{40} m_2$ for every integer $r \ge 1$:
- **Small $r \in \{1, 2, 3\}$:** Take the Hadamard (all linear functionals) generator matrix $G_{\mathrm{good}} \in \mathbb{F}_2^{r \times 2^r}$ with $m_2 = 2^r \le 8 \le 8r$ and exact minimum distance $d_2 = 2^{r-1} = \frac{1}{2} m_2 > \frac{1}{40} m_2$.
- **All $r \ge 4$:** Choose the smallest integer $b \ge 4$ such that $4 \lceil r / b \rceil \le 2^b - 1$. Construct $\mathbb{F}_{2^b}$ deterministically in $\mathrm{poly}(b)$ time via [Sho90]. Set $K_{\mathrm{out}} := \lceil r / b \rceil$, $N_{\mathrm{out}} := 4 K_{\mathrm{out}} \le 2^b - 1$, and $m_2 := 2 b N_{\mathrm{out}}$. Observe:
  1. *(Length bound $m_2 \le 16 r$):* For $r = 4$, $b = 4 \le r$; since $b$ grows logarithmically in $r$, $b \le r$ holds for all $r \ge 4$ (if $b \ge 5$, minimality gives $4\lceil r/(b-1) \rceil \ge 2^{b-1} \implies r > (b-1)(2^{b-3}-1) \ge b$). Hence $m_2 = 8 b \lceil r / b \rceil < 8(r + b) \le 16 r$.
  2. *(Density bound $N_{\mathrm{out}} \ge \frac{1}{4} 2^b$):* For $b = 4$, $N_{\mathrm{out}} \ge 4 = \frac{1}{4} 2^4$. For $b \ge 5$, minimality of $b$ gives $4 \lceil r/(b-1) \rceil \ge 2^{b-1} \ge 16$, so $\lceil r/(b-1) \rceil \ge 4$, hence $\frac{r}{b-1} > 3$ and $\lceil r/(b-1) \rceil < \frac{r}{b-1} + 1 < \frac{4}{3}\frac{r}{b-1}$. Thus
     $$N_{\mathrm{out}} = 4 \lceil r/b \rceil \ge 4\frac{b-1}{b}\frac{r}{b-1} \ge \frac{16}{5} \cdot \frac{3}{4} \lceil r/(b-1) \rceil = \frac{3}{5}\cdot 4\lceil r/(b-1) \rceil \ge \frac{3}{10} 2^b > \frac{1}{4} 2^b.$$
  3. *(Encoding and distance $\ge \frac{1}{40} m_2$):* Fix $N_{\mathrm{out}}$ distinct non-zero elements $\alpha_1, \dots, \alpha_{N_{\mathrm{out}}} \in \mathbb{F}_{2^b}^\times$. Encode a message in $\mathbb{F}_{2^b}^{K_{\mathrm{out}}}$ by the $[N_{\mathrm{out}}, K_{\mathrm{out}}, N_{\mathrm{out}} - K_{\mathrm{out}} + 1]_{2^b}$ Reed–Solomon evaluation code at $\alpha_1, \dots, \alpha_{N_{\mathrm{out}}}$, producing $(y_1, \dots, y_{N_{\mathrm{out}}}) \in \mathbb{F}_{2^b}^{N_{\mathrm{out}}}$, and apply the Wozencraft inner map $y_i \mapsto (y_i,\, \alpha_i y_i) \in \mathbb{F}_2^{2b}$ (in a fixed $\mathbb{F}_2$-basis of $\mathbb{F}_{2^b}$). Take $G_{\mathrm{good}} \in \mathbb{F}_2^{r \times m_2}$ to be the first $r \le b K_{\mathrm{out}}$ rows of this $\mathbb{F}_2$-linear generator matrix. Every non-zero codeword has $D_{\mathrm{out}} \ge N_{\mathrm{out}} - K_{\mathrm{out}} + 1 > \frac{3}{4} N_{\mathrm{out}}$ non-zero coordinates $y_i \in \mathbb{F}_{2^b}^\times$, and the corresponding non-zero $2b$-bit vectors $(y_i, \alpha_i y_i)$ are **pairwise distinct** (as $(y_i, \alpha_i y_i) = (y_j, \alpha_j y_j)$ with $y_i \ne 0$ forces $y_i = y_j$ and $\alpha_i = \alpha_j$).
     - If $4 \le b \le 9$, each of the $> \frac{3}{4} N_{\mathrm{out}}$ non-zero blocks has Hamming weight $\ge 1$, giving total weight $> \frac{3}{4} N_{\mathrm{out}} = \frac{3}{8b} m_2 \ge \frac{1}{24} m_2 > \frac{1}{40} m_2$.
     - If $b \ge 10$, let $t := \lfloor b/10 \rfloor \ge 1$. Using the elementary binomial tail bound $\sum_{w=0}^t \binom{M}{w} \le (e M / t)^t$ (valid for all $1 \le t \le M/2$, since with $p = t/M$, $1 = (p + 1 - p)^M \ge p^t(1-p)^{M-t}\sum_{w=0}^t \binom{M}{w}$ and $(1-p)^{-(M-t)} = (1 + \frac{t}{M-t})^{M-t} < e^t$) and the monotonicity of $t \mapsto (2eb/t)^t$ on $[1, 2b]$, together with $20 e < 54.4 < 64 = 2^6$ and $b \ge 10 \implies \frac{6}{10} b \le b - 4$:
       $$\sum_{w=0}^{t} \binom{2b}{w} \le \left(\frac{2eb}{t}\right)^t \le (20 e)^{b/10} < 2^{6b/10} \le 2^{b-4} \le \frac{1}{4} N_{\mathrm{out}}.$$
       Hence at least $D_{\mathrm{out}} - \frac{1}{4} N_{\mathrm{out}} > \frac{1}{2} N_{\mathrm{out}}$ blocks have Hamming weight $\ge t + 1 > b/10$, giving total binary Hamming weight $> \frac{1}{2} N_{\mathrm{out}} \cdot \frac{b}{10} = \frac{1}{40} m_2$.

Finally, to build $V_2 \in \mathbb{F}_2^{r \times n_2}$ from $G_{\mathrm{good}} \in \mathbb{F}_2^{r \times m_2}$:
- If $m_2 \le k$, set $q_2 := \lfloor k / m_2 \rfloor \ge 1$ and let $V_2$ consist of $q_2$ side-by-side copies of $G_{\mathrm{good}}$, so $n_2 = q_2 m_2 \in (k/2, k]$ and every non-zero $z \in \mathbb{F}_2^r$ has $\mathrm{wt}(z V_2) \ge q_2 \cdot \frac{1}{40} m_2 = \frac{1}{40} n_2 > \frac{1}{80} k$.
- If $m_2 > k$ (so $k < m_2 \le 16 r \le 16 k$), set $V_2 := G_{\mathrm{good}}$ directly ($n_2 = m_2 \le 16 k$), so every non-zero $z \in \mathbb{F}_2^r$ has $\mathrm{wt}(z V_2) \ge \frac{1}{40} m_2 > \frac{1}{40} k > \frac{1}{80} k$.

In both cases $n_2 \le 16 k$, $\mathrm{wt}(z V_2) \ge \frac{1}{80} k$ for all $z \ne 0$, and $V_2$ is constructed in deterministic $\mathrm{poly}(k)$ time. $\square$

---

## 4. Spectral Expander Toolkit (Lemmas 3, 4, and 5)

For an undirected $D$-regular multigraph $G = ([N], E)$ with normalized adjacency matrix $A = \frac{1}{D} A_G \in \mathbb{R}^{N \times N}$, the uniform unit vector $u_0 := N^{-1/2}(1, \dots, 1)^\top$ satisfies $A u_0 = u_0$. Denote its two-sided second largest eigenvalue in absolute value by
$$\lambda(G) := \max_{v \perp u_0,\; \|v\|_2 = 1} \|A v\|_2 = \max_{2 \le i \le N} |\lambda_i(A)|.$$

**Lemma 3 (Explicit Margulis–Gabber–Galil Spectral Expanders [GG81, JM87, Gol11]).**
*For every integer $m \ge 1$, let $GG(m)$ be the $8$-regular undirected multigraph on vertex set $\mathbb{Z}_m \times \mathbb{Z}_m$ ($N = m^2$ vertices) in which each vertex $(x, y) \in \mathbb{Z}_m \times \mathbb{Z}_m$ has the $8$ neighbors*
$$(x + 2y,\; y),\quad (x - 2y,\; y),\quad (x + 2y + 1,\; y),\quad (x - 2y - 1,\; y),$$
$$(x,\; y + 2x),\quad (x,\; y - 2x),\quad (x,\; y + 2x + 1),\quad (x,\; y - 2x - 1) \pmod m.$$
*Then $GG(m)$ is symmetric (undirected), strongly explicit (each neighbor is computable in $O(\log m)$ time), and satisfies the uniform two-sided spectral bound*
$$\lambda\bigl(GG(m)\bigr) \le \frac{5\sqrt{2}}{8}.$$
*Consequently, for every integer $m \ge 1$:*
1. *The $6$-th power $GG(m)^6$ is $8^6 = 2^{18}$-regular and symmetric with*
   $$\lambda\bigl(GG(m)^6\bigr) = \lambda\bigl(GG(m)\bigr)^6 \le \left(\frac{5\sqrt{2}}{8}\right)^6 = \left(\frac{25}{32}\right)^3 = \frac{15625}{32768} < \frac{1}{2}.$$
2. *For every integer $p \ge 1$, the $(2p)$-th power $GG(m)^{2p}$ is $8^{2p} = 2^{6p}$-regular and symmetric with $\lambda\bigl(GG(m)^{2p}\bigr) \le (25/32)^p$.*

*Proof.*
The $8$ neighbor maps partition into $4$ mutually inverse bijections on $\mathbb{Z}_m^2$: $(x, y) \mapsto (x + 2y, y)$ inverts $(x, y) \mapsto (x - 2y, y)$; $(x, y) \mapsto (x + 2y + 1, y)$ inverts $(x, y) \mapsto (x - 2y - 1, y)$; and similarly for the $y$-shear pairs. Hence the adjacency matrix is symmetric and $8$-regular. The uniform two-sided spectral bound $\lambda(GG(m)) \le \frac{5\sqrt{2}}{8}$ for all $m \ge 1$ is established by Gabber–Galil [GG81] and Jimbo–Maruoka [JM87] (see also Goldreich [Gol11, §3.1, Footnote 7] and Hoory–Linial–Wigderson [HLW06, §8.1]). Since $A_{G^t} = A_G^t$, the eigenvalues of $GG(m)^t$ are the $t$-th powers of those of $GG(m)$, giving $\lambda(GG(m)^6) \le (50/64)^3 = 15625/32768 < 1/2$ (as $2 \cdot 15625 = 31250 < 32768$) and $\lambda(GG(m)^{2p}) \le (50/64)^p = (25/32)^p$. $\square$

Next, we prove the **Multilinear Expander-Walk Bias Lemma**, which allows us to XOR up to $s$ distinct binary vectors along an $s$-vertex expander walk while preserving constant bias separation as soon as *any single* step has relative weight bounded away from $0$ and $1$.

**Lemma 4 (Multilinear Expander-Walk Bias Bound).**
*Let $G = ([N], E)$ be a symmetric $D$-regular graph with normalized adjacency matrix $A$ satisfying $\lambda(A) \le 1/2$. Let $s \ge 1$ and let $f_0, f_1, \dots, f_{s-1} : [N] \to \{-1, +1\}$ be arbitrary sign functions. Suppose there exists an index $a^* \in \{0, 1, \dots, s - 1\}$ and a parameter $\alpha_0 \in (0, 1/2]$ such that $|\mathbb{E}_{v \sim [N]}[f_{a^*}(v)]| \le 1 - 2\alpha_0$. Then for a uniform $s$-vertex random walk $w = (v_0, v_1, \dots, v_{s-1})$ on $G$ (starting at a uniform $v_0 \in [N]$ and taking $s - 1$ independent uniform steps),*
$$\left|\mathbb{E}_{w}\!\left[\prod_{a=0}^{s-1} f_a(v_a)\right]\right| \le 1 - \frac{3}{8}\alpha_0^2.$$

*Proof.*
Let $P_a := \operatorname{diag}(f_a) \in \mathbb{R}^{N \times N}$. Since $f_a(v) \in \{-1, +1\}$, each $P_a$ is orthogonal ($\|P_a\|_2 = 1$), and $\|A\|_2 = 1$. For any vector $v \in \mathbb{R}^N$, decomposing $v = \langle u_0, v \rangle u_0 + v^\perp$ with $v^\perp \perp u_0$ and using $\lambda(A) \le 1/2$ gives the fundamental contraction inequality
$$\|A v\|_2^2 = \langle u_0, v \rangle^2 + \|A v^\perp\|_2^2 \le \langle u_0, v \rangle^2 + \frac{1}{4}\bigl(\|v\|_2^2 - \langle u_0, v \rangle^2\bigr) = \frac{3}{4}\langle u_0, v \rangle^2 + \frac{1}{4}\|v\|_2^2. \tag{4.1}$$
Because $G$ is regular and $A = A^\top$, the walk expectation equals
$$E := \mathbb{E}_w\!\left[\prod_{a=0}^{s-1} f_a(v_a)\right] = \langle u_0,\; P_0 A P_1 A \cdots A P_{s-1} u_0 \rangle = \langle L,\; P_{a^*} R \rangle,$$
where
$$L := (A P_{a^*-1} \cdots A P_0) u_0 \quad (L = u_0 \text{ if } a^* = 0), \qquad R := (A P_{a^*+1} \cdots A P_{s-1}) u_0 \quad (R = u_0 \text{ if } a^* = s - 1).$$
Note that $\|L\|_2 \le 1$, $\|R\|_2 \le 1$, and $|\langle u_0, P_{a^*} u_0 \rangle| = |\mathbb{E}[f_{a^*}]| \le 1 - 2\alpha_0$. We analyze four exhaustive cases:
- **Case 1 ($s = 1$, $a^* = 0$):** $|E| = |\langle u_0, P_0 u_0 \rangle| \le 1 - 2\alpha_0 \le 1 - \frac{3}{8}\alpha_0^2$ since $\alpha_0 \le 1/2$ implies $\frac{3}{8}\alpha_0^2 \le \frac{3}{16}\alpha_0 < 2\alpha_0$.
- **Case 2 ($s \ge 2$ and $a^* = 0$):** Here $L = u_0$ and $R = A z$ where $z := P_1 A \cdots P_{s-1} u_0$ satisfies $\|z\|_2 \le 1$. By symmetry of $A$,
  $$|E| = |\langle u_0, P_0 A z \rangle| = |\langle A P_0 u_0, z \rangle| \le \|A P_0 u_0\|_2 \cdot \|z\|_2 \le \|A P_0 u_0\|_2.$$
  By (4.1) applied to $v = P_0 u_0$ ($\|v\|_2 = 1$, $|\langle u_0, v \rangle| \le 1 - 2\alpha_0$):
  $$\|A P_0 u_0\|_2^2 \le \frac{3}{4}(1 - 2\alpha_0)^2 + \frac{1}{4} = 1 - 3\alpha_0 + 3\alpha_0^2 \le 1 - \frac{3}{4}\alpha_0^2,$$
  where the final inequality is equivalent to $\frac{15}{4}\alpha_0^2 \le 3\alpha_0 \iff \alpha_0 \le \frac{4}{5}$, which holds for all $\alpha_0 \in (0, 1/2]$. Since $\sqrt{1 - u} \le 1 - u/2$ for $u \in [0, 1]$, $|E| \le \sqrt{1 - \frac{3}{4}\alpha_0^2} \le 1 - \frac{3}{8}\alpha_0^2$.
- **Case 3 ($s \ge 2$ and $a^* = s - 1$):** Symmetric to Case 2 upon reversing the walk ($|E| = |\langle z', A P_{s-1} u_0 \rangle| \le \|A P_{s-1} u_0\|_2 \le 1 - \frac{3}{8}\alpha_0^2$).
- **Case 4 ($s \ge 3$ and $0 < a^* < s - 1$):** Write $L = A z_L$ and $R = A z_R$ with $\|z_L\|_2 \le 1$, $\|z_R\|_2 \le 1$. Decompose $z_L = c_L u_0 + z_L^\perp$ and $z_R = c_R u_0 + z_R^\perp$ ($z_L^\perp, z_R^\perp \perp u_0$), so $L = c_L u_0 + L^\perp$ and $R = c_R u_0 + R^\perp$ with $\|L^\perp\|_2 \le \frac{1}{2}\|z_L^\perp\|_2$ and $\|R^\perp\|_2 \le \frac{1}{2}\|z_R^\perp\|_2$.
  - *Subcase 4a ($\|z_L^\perp\|_2 \ge \alpha_0$ or $\|z_R^\perp\|_2 \ge \alpha_0$):* Assume without loss of generality $\|z_L^\perp\|_2 \ge \alpha_0$. By (4.1),
    $$\|L\|_2^2 = \|A z_L\|_2^2 = c_L^2 + \|A z_L^\perp\|_2^2 \le \bigl(1 - \|z_L^\perp\|_2^2\bigr) + \frac{1}{4}\|z_L^\perp\|_2^2 = 1 - \frac{3}{4}\|z_L^\perp\|_2^2 \le 1 - \frac{3}{4}\alpha_0^2,$$
    so $|E| = |\langle L, P_{a^*} R \rangle| \le \|L\|_2 \|R\|_2 \le \sqrt{1 - \frac{3}{4}\alpha_0^2} \le 1 - \frac{3}{8}\alpha_0^2$.
  - *Subcase 4b ($\|z_L^\perp\|_2 < \alpha_0$ and $\|z_R^\perp\|_2 < \alpha_0$):* Then $\|R^\perp\|_2 \le \frac{1}{2}\|z_R^\perp\|_2 < \frac{1}{2}\alpha_0$ and $|c_R| \le 1$. Hence
    $$|\langle u_0, P_{a^*} R \rangle| = |c_R \langle u_0, P_{a^*} u_0 \rangle + \langle u_0, P_{a^*} R^\perp \rangle| \le (1 - 2\alpha_0) + \frac{1}{2}\alpha_0 = 1 - \frac{3}{2}\alpha_0.$$
    Applying Cauchy–Schwarz to $|E| = |\langle z_L, A P_{a^*} R \rangle| \le \|z_L\|_2 \|A (P_{a^*} R)\|_2 \le \|A (P_{a^*} R)\|_2$ and using (4.1) on $P_{a^*} R$ ($\|P_{a^*} R\|_2 = \|R\|_2 \le 1$):
    $$|E|^2 \le \|A (P_{a^*} R)\|_2^2 \le \frac{3}{4}\left(1 - \frac{3}{2}\alpha_0\right)^2 + \frac{1}{4} = 1 - \frac{9}{4}\alpha_0 + \frac{27}{16}\alpha_0^2 \le 1 - \frac{3}{4}\alpha_0^2,$$
    where the last inequality is equivalent to $\frac{39}{16}\alpha_0^2 \le \frac{9}{4}\alpha_0 \iff \alpha_0 \le \frac{12}{13}$, which holds for all $\alpha_0 \in (0, 1/2]$. Taking square roots gives $|E| \le \sqrt{1 - \frac{3}{4}\alpha_0^2} \le 1 - \frac{3}{8}\alpha_0^2$. $\square$

Next, to fold the outputs $Y_0, Y_1, \dots, Y_L$ of our multi-scale tower bottom-up without losing a growing bias factor across $O(\log k)$ levels, we use the **bipartite double cover** of $GG(\sqrt{m_i})^{2p_i}$ and prove an exact sum-of-squares bias-preservation inequality.

**Lemma 5 (Outer Bipartite Double-Cover XOR Bias Preservation and Tower Schedule).**
*Let $m = \ell^2$ be a perfect square and $p \ge 1$ an integer. Let $H$ be the $D$-regular bipartite double cover of $GG(\ell)^{2p}$ ($D = 2^{6p}$), whose edges are explicitly indexed by $e = (v, \omega) \in [m] \times [D]$ connecting $u(e) := \mathrm{walk}_{GG(\ell)^{2p}}(v, \omega) \in [m]$ to $v(e) := v \in [m]$, and let $\sigma := \lambda(GG(\ell)^{2p}) \le (25/32)^p$. Given any binary vectors $Y, Z \in \mathbb{F}_2^m$, define their expander-XOR $Y \oplus_H Z \in \mathbb{F}_2^{m D}$ by $(Y \oplus_H Z)_e := Y_{u(e)} \oplus Z_{v(e)}$. Letting $b(W) := \bigl|\mathbb{E}_{j}[(-1)^{W_j}]\bigr| \in [0, 1]$ denote the bias of a binary vector $W$, we have:*
$$1 - b(Y \oplus_H Z)^2 \ge (1 - \sigma^2) \cdot \max\bigl(1 - b(Y)^2,\; 1 - b(Z)^2\bigr). \tag{5.1}$$
*Furthermore, define the explicit integer schedule*
$$p_i := \min\bigl\{p \in \mathbb{N}_{\ge 1} : 4^p \ge \bigl(20(i+1)^2\bigr)^3\bigr\} = \left\lceil \frac{3}{2}\log_2\!\bigl(20(i+1)^2\bigr) \right\rceil \qquad (i \ge 0),$$
*and let $\sigma_i := (25/32)^{p_i}$. Then:*
1. *$p_0 = 7$, $p_1 = 10$, $p_2 = 12$, and $0 \le p_{j+1} - p_j \le 2$ for every integer $j \ge 1$.*
2. *$\sum_{i=0}^\infty \sigma_i^2 < \frac{1}{10}$, and hence $\prod_{i=0}^{L} (1 - \sigma_i^2) > \frac{9}{10}$ for every integer $L \ge 0$.*

*Proof.*
Let $f(u) := (-1)^{Y_u}$ and $h(v) := (-1)^{Z_v}$ on $[m]$, with expectations $\mu_f = \frac{1}{m}\sum_u f(u)$ and $\mu_h = \frac{1}{m}\sum_v h(v)$, so $b_f := b(Y) = |\mu_f|$ and $b_h := b(Z) = |\mu_h|$. Decompose $f = \mu_f \mathbf{1} + f^\perp$ and $h = \mu_h \mathbf{1} + h^\perp$ with $f^\perp, h^\perp \perp \mathbf{1}$. Since $f(u)^2 = h(v)^2 = 1$, Pythagoras gives $\|f^\perp\|_2^2 = m(1 - b_f^2)$ and $\|h^\perp\|_2^2 = m(1 - b_h^2)$. Letting $A$ be the normalized adjacency matrix of $GG(\ell)^{2p}$ ($\|A v^\perp\|_2 \le \sigma \|v^\perp\|_2$), the uniform average over $e = (v, \omega) \in [m] \times [D]$ is
$$\mathbb{E}_e[f(u(e)) h(v(e))] = \frac{1}{m}\langle h, A f \rangle = \mu_f \mu_h + \frac{1}{m}\langle h^\perp, A f^\perp \rangle.$$
By Cauchy–Schwarz, $b_{\mathrm{out}} := b(Y \oplus_H Z)$ satisfies
$$b_{\mathrm{out}} \le b_f b_h + \sigma \sqrt{1 - b_f^2}\sqrt{1 - b_h^2}.$$
Let $B := b_f b_h + \sigma \sqrt{1 - b_f^2}\sqrt{1 - b_h^2}$. Because $b_f, b_h, \sigma \in [0, 1]$, we have $B \le b_f b_h + \sqrt{1 - b_f^2}\sqrt{1 - b_h^2} \le 1$ (by Cauchy–Schwarz in $\mathbb{R}^2$), so $b_{\mathrm{out}} \le B \implies 1 - b_{\mathrm{out}}^2 \ge 1 - B^2$. Now check the **exact algebraic sum-of-squares identity**:
$$\begin{aligned}
1 - B^2 - (1 - \sigma^2)(1 - b_f^2)
&= \bigl(1 - b_f^2 b_h^2 - \sigma^2(1 - b_f^2)(1 - b_h^2) - 2\sigma b_f b_h\sqrt{(1-b_f^2)(1-b_h^2)}\bigr) \\
&\qquad - \bigl(1 - b_f^2 - \sigma^2 + \sigma^2 b_f^2\bigr) \\
&= b_f^2(1 - b_h^2) - 2\sigma b_f b_h\sqrt{(1-b_f^2)(1-b_h^2)} + \sigma^2 b_h^2(1 - b_f^2) \\
&= \Bigl(b_f\sqrt{1 - b_h^2} - \sigma b_h\sqrt{1 - b_f^2}\Bigr)^2 \ge 0.
\end{aligned}$$
Hence $1 - b_{\mathrm{out}}^2 \ge (1 - \sigma^2)(1 - b_f^2)$. By symmetry between $f$ and $h$, $1 - b_{\mathrm{out}}^2 \ge (1 - \sigma^2)(1 - b_h^2)$ as well, proving (5.1).

For the schedule $p_i$: direct check gives $20^3 = 8000 \in (4^6, 4^7] \implies p_0 = 7$, $80^3 = 512000 \in (4^9, 4^{10}] \implies p_1 = 10$, and $180^3 = 5832000 \in (4^{11}, 4^{12}] \implies p_2 = 12$. Clearly $p_j$ is non-decreasing. For every $j \ge 1$, the ratio of targets satisfies
$$\frac{\bigl(20(j+2)^2\bigr)^3}{\bigl(20(j+1)^2\bigr)^3} = \left(\frac{j+2}{j+1}\right)^6 \le \left(\frac{3}{2}\right)^6 = \frac{729}{64} < 16 = 4^2,$$
so $4^{p_j + 2} = 16 \cdot 4^{p_j} > (20(j+2)^2)^3$, hence $p_{j+1} \le p_j + 2$, proving Item 1. For Item 2, since $2 \cdot 25^3 = 31250 < 32768 = 32^3$, we have $(25/32)^3 < 1/2$, so raising to power $2 p_i / 3$ yields
$$\sigma_i^2 = \left(\frac{25}{32}\right)^{2 p_i} < 2^{-2 p_i / 3} = 4^{-p_i / 3} \le \frac{1}{20(i+1)^2}.$$
Summing over $i \ge 0$ using the elementary telescoping bound $\sum_{m=1}^\infty \frac{1}{m^2} < 1 + \sum_{m=2}^\infty \frac{1}{m(m-1)} = 2$ gives
$$\sum_{i=0}^\infty \sigma_i^2 < \frac{1}{20} \cdot 2 = \frac{1}{10},$$
and Bernoulli's inequality yields $\prod_{i=0}^L (1 - \sigma_i^2) \ge 1 - \sum_{i=0}^L \sigma_i^2 > \frac{9}{10}$. $\square$

---

## 5. Multi-Scale CRVW02 Lossless-Expander Parameter Tower for $S$ (Lemma 6)

We now construct the sparse medium-weight matrix $S \in \mathbb{F}_2^{k \times m_{-1}}$ using the explicit lossless conductors of **Capalbo–Reingold–Vadhan–Wigderson** [CRVW02].

**Fact 1 (Explicit Lossless Expanders [CRVW02, Theorem 7.1]).**
*Fix $\varepsilon = 1/8$. There exist universal integer constants $C_1 \ge 1$ and $c_2 \ge 2$ such that for every integer $\widetilde{n} \ge 1$ and every integer $1 \le k_{\max} \le \widetilde{n}$ (letting $\Delta := \widetilde{n} - k_{\max} \ge 0$) in the compression regime $k_{\max} + d_B + c_2 \le \widetilde{n}$ (satisfied with wide margin in every invocation below, since $\widetilde{m}_B(\widetilde{w}) \le \nu_0 < \widetilde{n} - 18(s_0 - 1)$), there is a deterministic $\mathrm{poly}(\widetilde{n})$-time computable function (bipartite multigraph) $E : \{0,1\}^{\widetilde{n}} \times \{0,1\}^{d_B} \to \{0,1\}^{\widetilde{m}_B}$ with seed length $d_B \le C_1 (\log_2(\Delta + 2))^3$ and output length $\widetilde{m}_B = k_{\max} + d_B + c_2$ such that every subset $A \subseteq \{0,1\}^{\widetilde{n}}$ of size $|A| \le 2^{k_{\max}}$ has at least $(1 - \varepsilon) 2^{d_B} |A| = \frac{7}{8} 2^{d_B} |A|$ distinct neighbors in $\{0,1\}^{\widetilde{m}_B}$.*

*(Note: As our tower proof below relies only on $f'(x) \to 0$ for $f(x) = C_1(\log_2(x+2))^c$, the exact same argument applies verbatim for any constant exponent $c \ge 1$ in $D = \exp(O(\log^c(\Delta+2)))$; [CRVW02, Theorem 7.1] gives $c = 3$.)*

**Proposition 1 (Parity Biadjacency Matrix with Parallel-Edge Handling).**
*Let $E : \{0,1\}^{\widetilde{n}} \times \{0,1\}^{d_B} \to \{0,1\}^{\widetilde{m}_B}$ be as in Fact 1 with $k_{\max} = \widetilde{w} + 1$ ($\widetilde{w} \ge 0$), $K := 2^{\widetilde{n}}$, $D_B := 2^{d_B}$, and $M_B := 2^{\widetilde{m}_B} = 2^{c_2} D_B \cdot 2^{\widetilde{w} + 1}$. Define the $\mathbb{F}_2$-biadjacency matrix $M_{B_{\widetilde{w}}} \in \mathbb{F}_2^{K \times M_B}$ by*
$$(M_{B_{\widetilde{w}}})_{u, v} := \bigl|\{y \in \{0,1\}^{d_B} : E(u, y) = v\}\bigr| \pmod 2.$$
*Then:*
1. *For every $x \in \mathbb{F}_2^K$ with $2^{\widetilde{w}} \le \mathrm{wt}(x) < 2^{\widetilde{w}+1}$, setting $\alpha_0 := \frac{3}{2^{c_2 + 3}} \in (0, 1/4]$,*
   $$\alpha_0 \le \frac{\mathrm{wt}(x M_{B_{\widetilde{w}}})}{M_B} \le \frac{1}{2^{c_2}} \le \frac{1}{4} \le 1 - \alpha_0.$$
2. *The average column weight satisfies $\frac{\operatorname{spar}(M_{B_{\widetilde{w}}})}{M_B} \le \frac{K}{2^{c_2 + 1} \cdot 2^{\widetilde{w}}}$.*

*Proof.*
Let $A = \operatorname{supp}(x) \subseteq \{0,1\}^{\widetilde{n}}$, so $2^{\widetilde{w}} \le |A| < 2^{\widetilde{w}+1} = 2^{k_{\max}}$. For each $v \in \{0,1\}^{\widetilde{m}_B}$, let $e(A, v) := |\{(u, y) \in A \times \{0,1\}^{d_B} : E(u, y) = v\}|$ be the total edge multiplicity into $v$ (counting parallel edges). Then $(x M_{B_{\widetilde{w}}})_v \equiv e(A, v) \pmod 2$. Let $\Gamma(A) := \{v : e(A, v) \ge 1\}$ and $U_1(A) := \{v : e(A, v) = 1\}$. Every $v \in \Gamma(A) \setminus U_1(A)$ has $e(A, v) \ge 2$, so
$$D_B |A| = \sum_{v \in \Gamma(A)} e(A, v) \ge |U_1(A)| + 2\bigl(|\Gamma(A)| - |U_1(A)|\bigr) = 2|\Gamma(A)| - |U_1(A)|,$$
yielding $|U_1(A)| \ge 2|\Gamma(A)| - D_B |A| \ge (1 - 2\varepsilon) D_B |A| = \frac{3}{4} D_B |A|$. Every $v \in U_1(A)$ has $(x M_{B_{\widetilde{w}}})_v = 1$, and every $v \notin \Gamma(A)$ has $(x M_{B_{\widetilde{w}}})_v = 0$. Therefore:
$$\mathrm{wt}(x M_{B_{\widetilde{w}}}) \ge |U_1(A)| \ge \frac{3}{4} D_B \cdot 2^{\widetilde{w}} = \frac{3}{2^{c_2 + 3}} M_B = \alpha_0 M_B,$$
$$\mathrm{wt}(x M_{B_{\widetilde{w}}}) \le |\Gamma(A)| \le D_B |A| < D_B \cdot 2^{\widetilde{w}+1} = \frac{1}{2^{c_2}} M_B \le \frac{1}{4} M_B \le (1 - \alpha_0) M_B$$
(using $c_2 \ge 2 \implies 2^{-c_2} \le 1/4$ and $\alpha_0 = 3 \cdot 2^{-(c_2+3)} \le 3/32 < 3/4$). For Item 2, each row of $M_{B_{\widetilde{w}}}$ has at most $D_B$ ones, so $\operatorname{spar}(M_{B_{\widetilde{w}}}) \le K D_B$ and $\operatorname{spar}(M_{B_{\widetilde{w}}}) / M_B \le \frac{K D_B}{2^{c_2} D_B \cdot 2^{\widetilde{w}+1}} = \frac{K}{2^{c_2+1} \cdot 2^{\widetilde{w}}}$. $\square$

**Lemma 6 (Multi-Scale Parameter Tower for $S$).**
*Let $C_1, c_2$ be the universal constants of Fact 1, and set $\alpha_0 := \frac{3}{2^{c_2+3}}$, $B_1 := 868$, and $s_i := 12 p_{i+1} + B_1$ ($i \ge 0$) using Lemma 5's schedule $p_i$. There exist universal constants $k_0 \in \mathbb{N}$ and $c_{\mathrm{top}} \in (0, 1)$ such that for every integer $k \ge k_0$ and every integer $d \in [1, \lfloor k/40 \rfloor]$ with $d < w_{\mathrm{top}}$ (where $w_{\mathrm{top}} = 2^{\widetilde{w}_0 + 1} \ge c_{\mathrm{top}} k$), there is a deterministic $\mathrm{poly}(k)$-time algorithm that outputs a binary matrix $S \in \mathbb{F}_2^{k \times m_{-1}}$ with $\frac{1}{2} \cdot 2^{6 p_0} k \le m_{-1} \le 2 \cdot 2^{6 p_0} k$ ($2^{6 p_0} = 2^{42}$) such that:*
1. *Every $x \in \mathbb{F}_2^k$ with $d \le \mathrm{wt}(x) < w_{\mathrm{top}}$ satisfies $\mathrm{wt}(x S) \ge \frac{9}{80}\alpha_0^2 \, m_{-1}$.*
2. *$\operatorname{spar}(S) \le \frac{4}{2^{c_2}} \cdot \frac{k m_{-1}}{d}$.*

*Proof.*
Let $\widetilde{n} := \lceil \log_2 k \rceil$, $K := 2^{\widetilde{n}} \in [k, 2k)$, and $\widetilde{d}' := \lfloor \log_2 d \rfloor \ge 0$ (so $2^{\widetilde{d}'} \le d < 2^{\widetilde{d}' + 1}$). We build $\widetilde{S} \in \mathbb{F}_2^{K \times m_{-1}}$ and define $S \in \mathbb{F}_2^{k \times m_{-1}}$ to be the first $k$ rows of $\widetilde{S}$.

**Step 1 (Deficiency Threshold $\Delta_0$ and Monotonicity/Slope Lemma).**
Consider $f(x) := C_1 (\log_2(x + 2))^3$ for real $x \ge 0$, whose derivative is
$$f'(x) = \frac{3 C_1 (\log_2(x + 2))^2}{(x + 2)\ln 2}.$$
Because $u \mapsto \frac{(\log_2 u)^2}{u}$ is strictly decreasing on $[e^2, \infty)$ and tends to $0$, choose a universal constant integer $\Delta_0 = \Delta_0(C_1) \ge 16$ such that $f'(\Delta_0) \le \frac{1}{4}$ (and hence $f'(x) \le \frac{1}{4}$ for all $x \ge \Delta_0$). Define the integer functions
$$d^*(\Delta) := \lceil f(\Delta) \rceil, \qquad g(\Delta) := \Delta - d^*(\Delta) \qquad (\Delta \ge \Delta_0),$$
and, for integers $\widetilde{w} \le \widetilde{n} - \Delta_0$,
$$h(\widetilde{w}) := \widetilde{w} + 1 + c_2 + d^*(\widetilde{n} - \widetilde{w}) = \widetilde{n} + 1 + c_2 - g(\widetilde{n} - \widetilde{w}).$$
By the Mean Value Theorem on $f$, for any integers $\Delta_2 \ge \Delta_1 \ge \Delta_0$, we have $0 \le f(\Delta_2) - f(\Delta_1) \le \frac{1}{4}(\Delta_2 - \Delta_1)$. Since $f(\Delta) \le d^*(\Delta) < f(\Delta) + 1$,
$$d^*(\Delta_2) - d^*(\Delta_1) < \bigl(f(\Delta_2) + 1\bigr) - f(\Delta_1) \le \frac{1}{4}(\Delta_2 - \Delta_1) + 1.$$
In particular:
- When $\Delta_2 = \Delta_1 + 1$, $d^*(\Delta_1 + 1) - d^*(\Delta_1) < \frac{5}{4}$, so this integer lies in $\{0, 1\}$, whence $g(\Delta_1 + 1) \ge g(\Delta_1)$. Therefore $g(\Delta)$ is monotonically non-decreasing for $\Delta \ge \Delta_0$, and **$h(\widetilde{w})$ is monotonically non-decreasing for $\widetilde{w} \le \widetilde{n} - \Delta_0$**.
- For all integers $\Delta_2 \ge \Delta_1 \ge \Delta_0$,
  $$g(\Delta_2) - g(\Delta_1) = (\Delta_2 - \Delta_1) - \bigl(d^*(\Delta_2) - d^*(\Delta_1)\bigr) > \frac{3}{4}(\Delta_2 - \Delta_1) - 1,$$
  which rearranges to the **inverse slope bound**:
  $$\Delta_2 - \Delta_1 < \frac{4}{3}\bigl(g(\Delta_2) - g(\Delta_1) + 1\bigr). \tag{6.1}$$

**Step 2 (Exact Power-of-2 Tower Parameters and Top/Bottom Coverage).**
Define the even integers
$$\ell_0 := 2\lfloor \widetilde{n}/2 \rfloor, \qquad \ell_i := \ell_{i-1} - 6 p_i \quad (i \ge 1), \qquad \nu_i := \ell_i - 18(s_i - 1) \quad (i \ge 0).$$
Since $\ell_0$, $6 p_i$, and $18(s_i - 1)$ are all even, every $\ell_i$ and $\nu_i$ is **even**. Set $m_i := 2^{\ell_i}$ and $N_i := 2^{\nu_i}$ whenever $\nu_i > 0$, so $\sqrt{m_i} = 2^{\ell_i/2}$ and $\sqrt{N_i} = 2^{\nu_i/2}$ are exact powers of $2$, $m_i = N_i \cdot (2^{18})^{s_i - 1}$, and $m_{i-1} = m_i \cdot 2^{6 p_i}$. Also set $m_{-1} := m_0 \cdot 2^{6 p_0}$. Since $\widetilde{n} - 1 \le \ell_0 \le \widetilde{n}$ and $k \le 2^{\widetilde{n}} < 2k$, we have $\frac{1}{2} 2^{6 p_0} k \le m_{-1} \le 2 \cdot 2^{6 p_0} k$.

Choose a universal constant $C_{\mathrm{top}} \ge \Delta_0$ large enough that
$$C_{\mathrm{top}} - 1 - c_2 - d^*(C_{\mathrm{top}}) \ge 1 + 18(s_0 - 1)$$
(possible since $g(\Delta) \to \infty$ as $\Delta \to \infty$ by (6.1)), and choose $\widetilde{n}_0 \ge C_{\mathrm{top}}$ large enough that for all $\widetilde{n} \ge \widetilde{n}_0$ we have $h(0) = 1 + c_2 + d^*(\widetilde{n}) \le \widetilde{n} - 1 - 18(s_0 - 1) \le \nu_0$ (possible since $d^*(\widetilde{n}) = O((\log \widetilde{n})^3) = o(\widetilde{n})$) and $k_0 := \max(10^4,\, 2^{\widetilde{n}_0})$.

For every $i \ge 0$ with $\nu_i \ge h(0)$, define $\widetilde{w}_i$ to be the **maximal integer $\le \widetilde{n} - \Delta_0$** such that $h(\widetilde{w}_i) \le \nu_i$.
- At $i = 0$: $h(\widetilde{n} - C_{\mathrm{top}}) = \widetilde{n} - C_{\mathrm{top}} + 1 + c_2 + d^*(C_{\mathrm{top}}) \le \widetilde{n} - 1 - 18(s_0 - 1) \le \nu_0$, so $\widetilde{w}_0 \ge \widetilde{n} - C_{\mathrm{top}}$, giving $w_{\mathrm{top}} := 2^{\widetilde{w}_0 + 1} \ge 2^{1 - C_{\mathrm{top}}} K \ge 2^{1 - C_{\mathrm{top}}} k =: c_{\mathrm{top}} k$.
- Since $d < w_{\mathrm{top}} = 2^{\widetilde{w}_0 + 1}$, we have $\widetilde{d}' = \lfloor \log_2 d \rfloor \le \widetilde{w}_0$, so by monotonicity of $h$, $h(\widetilde{d}') \le h(\widetilde{w}_0) \le \nu_0$.
- Because $\ell_i$ strictly decreases by $6 p_i \ge 42$ and $s_i$ is non-decreasing, $\nu_i$ strictly decreases to $-\infty$. Let $L \ge 0$ be the **largest** integer such that $\nu_L \ge h(\widetilde{d}')$ (note $L < \widetilde{n}/6 = O(\log k)$). For every $0 \le i \le L$, $\nu_i \ge h(\widetilde{d}') \ge h(0) \ge 3 > 0$, so $N_i = 2^{\nu_i}$ is well-defined and $\widetilde{w}_i \ge \widetilde{d}'$.

We now verify the **exact step-budget condition** at every level $0 \le i \le L$:
- **Interior levels ($1 \le i \le L$, covering $[\widetilde{w}_i + 1,\, \widetilde{w}_{i-1}]$ at level $i - 1$):**
  If $\widetilde{w}_{i-1} \le \widetilde{w}_i$, the interval is empty ($0 \le s_{i-1}$ scales). Otherwise $\widetilde{w}_{i-1} \ge \widetilde{w}_i + 1$, so $\widetilde{w}_i < \widetilde{n} - \Delta_0$. By maximality of $\widetilde{w}_i$, the integer $h(\widetilde{w}_i + 1)$ satisfies $h(\widetilde{w}_i + 1) \ge \nu_i + 1$, whereas $h(\widetilde{w}_{i-1}) \le \nu_{i-1}$. Letting $\Delta_1 := \widetilde{n} - \widetilde{w}_{i-1} \ge \Delta_0$ and $\Delta_2 := \widetilde{n} - (\widetilde{w}_i + 1) \ge \Delta_1$,
  $$g(\Delta_2) - g(\Delta_1) = h(\widetilde{w}_{i-1}) - h(\widetilde{w}_i + 1) \le \nu_{i-1} - \nu_i - 1 = M_i - 1,$$
  where
  $$M_i := \nu_{i-1} - \nu_i = (\ell_{i-1} - \ell_i) + 18(s_i - s_{i-1}) = 6 p_i + 18 \cdot 12(p_{i+1} - p_i).$$
  By (6.1), $\widetilde{w}_{i-1} - (\widetilde{w}_i + 1) = \Delta_2 - \Delta_1 < \frac{4}{3} M_i \le 2 M_i$. Since both sides are integers, $\widetilde{w}_{i-1} - (\widetilde{w}_i + 1) \le 2 M_i - 1$, so the number of scales in $[\widetilde{w}_i + 1, \widetilde{w}_{i-1}]$ satisfies
  $$\widetilde{w}_{i-1} - \widetilde{w}_i \le 2 M_i = 12 p_i + 36 \cdot 12(p_{i+1} - p_i) \le 12 p_i + 36 \cdot 24 = 12 p_i + 864 < 12 p_i + B_1 = s_{i-1},$$
  using $p_{i+1} - p_i \le 2$ for all $i \ge 1$ (Lemma 5 Item 1).
- **Bottom level ($i = L$, covering $[\widetilde{d}',\, \widetilde{w}_L]$ at level $L$):**
  By maximality of $L$, the integer $\nu_{L+1} = \nu_L - M_{L+1}$ (where $M_{L+1} = 6 p_{L+1} + 18(s_{L+1} - s_L) = 6 p_{L+1} + 18 \cdot 12(p_{L+2} - p_{L+1})$) satisfies $h(\widetilde{d}') \ge \nu_{L+1} + 1$, whereas $h(\widetilde{w}_L) \le \nu_L$. Setting $\Delta_1 := \widetilde{n} - \widetilde{w}_L \ge \Delta_0$ and $\Delta_2 := \widetilde{n} - \widetilde{d}' \ge \Delta_1$,
  $$g(\Delta_2) - g(\Delta_1) = h(\widetilde{w}_L) - h(\widetilde{d}') \le \nu_L - \nu_{L+1} - 1 = M_{L+1} - 1.$$
  By (6.1), $\widetilde{w}_L - \widetilde{d}' = \Delta_2 - \Delta_1 < \frac{4}{3} M_{L+1} \le 2 M_{L+1}$, so as an integer $\widetilde{w}_L - \widetilde{d}' \le 2 M_{L+1} - 1$, and the number of scales in $[\widetilde{d}', \widetilde{w}_L]$ satisfies
  $$\widetilde{w}_L - \widetilde{d}' + 1 \le 2 M_{L+1} = 12 p_{L+1} + 36 \cdot 12(p_{L+2} - p_{L+1}) \le 12 p_{L+1} + 864 < 12 p_{L+1} + B_1 = s_L$$
  (using $p_{L+2} - p_{L+1} \le 2$ since $L + 1 \ge 1$!).

Thus the intervals $[\widetilde{d}', \widetilde{w}_L]$ and $[\widetilde{w}_i + 1, \widetilde{w}_{i-1}]$ ($1 \le i \le L$) form a **pairwise disjoint partition** of $\{\widetilde{d}', \widetilde{d}' + 1, \dots, \widetilde{w}_0\}$, and level $i$ ($0 \le i \le L$) is assigned $t_i \le s_i$ scales.

**Step 3 (Construction of $\widetilde{S}$ and $S$).**
For each level $i \in \{0, \dots, L\}$ and each assigned scale $\widetilde{w} = \widetilde{w}(i, a)$ ($0 \le a < t_i$):
- By Fact 1 and Proposition 1 with $k_{\max} = \widetilde{w} + 1$, construct the CRVW02 parity biadjacency matrix $M_{B_{\widetilde{w}}} \in \mathbb{F}_2^{K \times M_B(\widetilde{w})}$. Since $d_B \le C_1(\log_2(\widetilde{n} - \widetilde{w} - 1 + 2))^3 \le d^*(\widetilde{n} - \widetilde{w})$, its output bit-length satisfies
  $$\widetilde{m}_B(\widetilde{w}) = \widetilde{w} + 1 + d_B + c_2 \le h(\widetilde{w}) \le h(\widetilde{w}_i) \le \nu_i = \log_2 N_i.$$
  Because both $M_B(\widetilde{w}) = 2^{\widetilde{m}_B(\widetilde{w})}$ and $N_i = 2^{\nu_i}$ are powers of $2$, $M_B(\widetilde{w})$ **exactly divides** $N_i$. Repeat $M_{B_{\widetilde{w}}}$ side-by-side $N_i / M_B(\widetilde{w})$ times to obtain $\widehat{M}_{i, a} \in \mathbb{F}_2^{K \times N_i}$, which preserves both the exact relative weight of every codeword and the exact average column weight $\operatorname{spar}(\widehat{M}_{i,a})/N_i = \operatorname{spar}(M_{B_{\widetilde{w}}})/M_B(\widetilde{w}) \le \frac{K}{2^{c_2 + 1} \cdot 2^{\widetilde{w}}}$.
- For unused slots $t_i \le a < s_i$, set $\widehat{M}_{i, a} := 0 \in \mathbb{F}_2^{K \times N_i}$.

Now define the linear map $x \mapsto x \widetilde{S} \in \mathbb{F}_2^{m_{-1}}$ on $x \in \mathbb{F}_2^K$ as follows:
1. *(Inner $s_i$-walk at level $i$):* Identify $[m_i] \cong [N_i] \times ([2^{18}])^{s_i - 1}$ with the set of all $s_i$-vertex walks $u_i \leftrightarrow (v_{i,0}(u_i), \dots, v_{i, s_i - 1}(u_i))$ on $GG(2^{\nu_i/2})^6$. Define $Y_i(x) \in \mathbb{F}_2^{m_i}$ by
   $$\bigl(Y_i(x)\bigr)_{u_i} := \bigoplus_{a=0}^{s_i - 1} \bigl(x \widehat{M}_{i, a}\bigr)_{v_{i,a}(u_i)}.$$
2. *(Outer bottom-up folding):* Let $H_i$ be the bipartite double cover of $GG(2^{\ell_i/2})^{2 p_i}$ from Lemma 5 ($0 \le i \le L$, degree $2^{6 p_i}$, edge set indexed by $[m_{i-1}] = [m_i] \times [2^{6 p_i}]$). Set $Z_L(x) := 0 \in \mathbb{F}_2^{m_L}$, and recursively for $i = L, L-1, \dots, 0$:
   $$Z_{i-1}(x) := Y_i(x) \oplus_{H_i} Z_i(x) \in \mathbb{F}_2^{m_{i-1}}.$$
   Define $\widetilde{S} \in \mathbb{F}_2^{K \times m_{-1}}$ to be the $\mathbb{F}_2$-matrix of the linear map $x \mapsto Z_{-1}(x)$, and let $S \in \mathbb{F}_2^{k \times m_{-1}}$ be its first $k$ rows.

**Step 4 (Verification of Distance, Sparsity, and Runtime).**
- **Medium-weight distance:** Let $x \in \mathbb{F}_2^k$ satisfy $d \le \mathrm{wt}(x) < w_{\mathrm{top}}$, and pad to $\widetilde{x} = (x, 0^{K-k}) \in \mathbb{F}_2^K$ (so $\mathrm{wt}(\widetilde{x}) = \mathrm{wt}(x)$ and $x S = \widetilde{x}\widetilde{S} = Z_{-1}(\widetilde{x})$). Let $\widetilde{w} := \lfloor \log_2 \mathrm{wt}(\widetilde{x}) \rfloor \in [\widetilde{d}', \widetilde{w}_0]$, and let $(i^*, a^*)$ be the unique level and slot carrying scale $\widetilde{w}$. By Proposition 1, $\widetilde{x} \widehat{M}_{i^*, a^*}$ has relative Hamming weight in $[\alpha_0, 1 - \alpha_0]$, so its sign vector has bias $\le 1 - 2\alpha_0$. Since $\lambda(GG(2^{\nu_{i^*}/2})^6) < 1/2$ (Lemma 3), Lemma 4 yields
  $$b\bigl(Y_{i^*}(\widetilde{x})\bigr) \le 1 - \frac{3}{8}\alpha_0^2 \implies 1 - b\bigl(Y_{i^*}(\widetilde{x})\bigr)^2 \ge \frac{3}{4}\alpha_0^2 - \frac{9}{64}\alpha_0^4 \ge \frac{1}{2}\alpha_0^2$$
  (as $\alpha_0 \le 1/4 \implies \frac{9}{64}\alpha_0^2 < \frac{1}{4}$). Applying Lemma 5 (5.1) inductively for $i = i^*, i^* - 1, \dots, 0$:
  $$1 - b\bigl(Z_{-1}(\widetilde{x})\bigr)^2 \ge \left(\prod_{i=0}^{i^*} (1 - \sigma_i^2)\right) \cdot \bigl(1 - b(Y_{i^*}(\widetilde{x}))^2\bigr) > \frac{9}{10} \cdot \frac{1}{2}\alpha_0^2 = \frac{9}{20}\alpha_0^2.$$
  Therefore $b(Z_{-1}(\widetilde{x})) \le \sqrt{1 - \frac{9}{20}\alpha_0^2} \le 1 - \frac{9}{40}\alpha_0^2$, and hence
  $$\mathrm{wt}(x S) = \frac{1 - \mathbb{E}[(-1)^{Z_{-1}(\widetilde{x})}]}{2} m_{-1} \ge \frac{1 - b(Z_{-1}(\widetilde{x}))}{2} m_{-1} \ge \frac{9}{80}\alpha_0^2 \, m_{-1}.$$
- **Exact sparsity bound:** Unrolling the recursion $Z_{i-1}(e_i) = Y_i(u_i(e_i)) \oplus Z_i(v_i(e_i))$ from $i = 0$ to $L$ (with $e_0 := e$ and $e_{i+1} := v_i(e_i)$) associates to each column $e \in [m_{-1}]$ deterministic endpoints $\tilde u_i(e) := u_i(e_i),\, \tilde v_i(e) := v_i(e_i) \in [m_i]$ and walk vertices $v_{i,a}(\tilde u_i(e)) \in [N_i]$ such that column $e$ of $\widetilde{S}$ is the $\mathbb{F}_2$-sum
  $$\widetilde{S}_{\bullet, e} = \bigoplus_{i=0}^L \bigoplus_{a=0}^{t_i - 1} \bigl(\widehat{M}_{i, a}\bigr)_{\bullet, v_{i,a}(\tilde u_i(e))}.$$
  Because every $GG(m)$ is regular and symmetric, an immediate induction on $i$ shows that as $e$ ranges uniformly over $[m_{-1}]$, $\tilde v_i(e)$ and $\tilde u_i(e)$ are *exactly uniform* on $[m_i]$, and consequently each walk coordinate $v_{i,a}(\tilde u_i(e))$ is *exactly uniform* on $[N_i]$ (visiting every $v \in [N_i]$ exactly $m_{-1}/N_i$ times). By subadditivity of Hamming weight over $\mathbb{F}_2$,
  $$\begin{aligned}
  \operatorname{spar}(S) \le \operatorname{spar}(\widetilde{S})
  &\le \sum_{i=0}^L \sum_{a=0}^{t_i - 1} \sum_{e \in [m_{-1}]} \mathrm{wt}\!\left(\bigl(\widehat{M}_{i, a}\bigr)_{\bullet, v_{i,a}(\tilde u_i(e))}\right) \\
  &= \sum_{i=0}^L \sum_{a=0}^{t_i - 1} \frac{m_{-1}}{N_i} \operatorname{spar}(\widehat{M}_{i, a})
  \le \sum_{\widetilde{w} = \widetilde{d}'}^{\widetilde{w}_0} m_{-1} \cdot \frac{K}{2^{c_2 + 1} \cdot 2^{\widetilde{w}}} \\
  &< \frac{K m_{-1}}{2^{c_2} \cdot 2^{\widetilde{d}'}} < \frac{4 k m_{-1}}{2^{c_2} \cdot d},
  \end{aligned}$$
  using $\sum_{\widetilde{w} \ge \widetilde{d}'} 2^{-\widetilde{w}} = 2 \cdot 2^{-\widetilde{d}'}$, $2^{\widetilde{d}'} > d/2$, and $K < 2k$.
- **Deterministic $\mathrm{poly}(k)$ runtime:** There are at most $\widetilde{n} = O(\log k)$ scales $\widetilde{w}$. For each scale, evaluating $E(u, y)$ across all $u \in \{0,1\}^{\widetilde{n}}$ and $y \in \{0,1\}^{d_B}$ ($2^{d_B} = 2^{O((\log\log k)^3)} = k^{o(1)}$) takes time $k^{1+o(1)}$ and stores the sparse column lists of $M_{B_{\widetilde{w}}}$. Then for each of the $m_{-1} = O(k)$ columns $e \in [m_{-1}]$, unrolling the $L + 1 = O(\log k)$ levels and $s_i = O(\log\log k)$ walk steps takes $O(\log k \cdot \log\log k)$ arithmetic operations to locate the $\le \widetilde{n}$ queried columns of $M_{B_{\widetilde{w}}}$, and XORing them over $\mathbb{F}_2^k$ takes $O(k \log k)$ bit operations per column, for total deterministic runtime $O(k^2 \log k) = \mathrm{poly}(k)$. $\square$

---

## 6. Expander-Walk Parity Balancing (Lemma 7) and Proof of Theorem 1

**Lemma 7 (Expander-Walk Parity Balancing).**
*Let $M_0 = S_0 + L_0 \in \mathbb{F}_2^{k \times n_0}$ be an explicit binary matrix with $\mathrm{wt}(x M_0) \ge \delta_0 n_0$ for all $x \in \mathbb{F}_2^k \setminus \{0\}$ (where $\delta_0 \in (0, 1/2]$ is a constant), $\operatorname{rk}_{\mathbb{F}_2}(L_0) \le r$, and $\operatorname{spar}(S_0) \le s_0^*$. For any $\epsilon \in (0, 1/4)$, let $q \in \mathbb{N}$ be the smallest integer such that $N_{\mathrm{bal}} := 4^q \ge 2 n_0$ (so $2 n_0 \le N_{\mathrm{bal}} < 8 n_0$), set $\delta_{\mathrm{bal}} := \delta_0 / 8 \in (0, 1/16]$, and set*
$$m := \left\lceil \frac{8}{3 \delta_{\mathrm{bal}}^2} \ln\!\left(\frac{1}{2\epsilon}\right) \right\rceil, \qquad t := 2m + 1, \qquad D_{\mathrm{bal}} := 2^{18}, \qquad n := N_{\mathrm{bal}} \cdot D_{\mathrm{bal}}^{t - 1}.$$
*Zero-pad $M_0$ to $M_{\mathrm{pad}} := [M_0 \mid 0_{k \times (N_{\mathrm{bal}} - n_0)}] = S_{\mathrm{pad}} + L_{\mathrm{pad}} \in \mathbb{F}_2^{k \times N_{\mathrm{bal}}}$. Let $G_{\mathrm{bal}} := GG(2^q)^6$ (degree $D_{\mathrm{bal}} = 2^{18}$, $\lambda(G_{\mathrm{bal}}) < 1/2$), and let $P_t \in \mathbb{F}_2^{N_{\mathrm{bal}} \times n}$ be the $t$-vertex walk parity incidence matrix whose $(v, w)$-entry is $|\{j \in \{0, \dots, t-1\} : v_j = v\}| \pmod 2$ for each $t$-vertex walk $w = (v_0, \dots, v_{t-1})$ on $G_{\mathrm{bal}}$. Define $M := M_{\mathrm{pad}} P_t = S_{\mathrm{final}} + L_{\mathrm{final}}$ where $S_{\mathrm{final}} := S_{\mathrm{pad}} P_t$ and $L_{\mathrm{final}} := L_{\mathrm{pad}} P_t$. Then:*
1. *Every non-zero $x \in \mathbb{F}_2^k \setminus \{0\}$ satisfies $\bigl(\frac{1}{2} - \epsilon\bigr) n \le \mathrm{wt}(x M) \le \bigl(\frac{1}{2} + \epsilon\bigr) n$.*
2. *$\operatorname{rk}_{\mathbb{F}_2}(L_{\mathrm{final}}) \le r$ and $\operatorname{spar}(S_{\mathrm{final}}) \le t \cdot \frac{n}{N_{\mathrm{bal}}} \cdot s_0^*$.*
3. *$n \le 8 n_0 \cdot 2^{36 m} = O\!\bigl(n_0 \cdot (1/\epsilon)^{O(1/\delta_0^2)}\bigr)$, and $M, S_{\mathrm{final}}, L_{\mathrm{final}}$ are computable in deterministic time $\mathrm{poly}(k, n) = \mathrm{poly}(k, 1/\epsilon)$.*

*Proof.*
Fix any $x \in \mathbb{F}_2^k \setminus \{0\}$, and let $f_x(v) := (-1)^{(x M_{\mathrm{pad}})_v}$ for $v \in [N_{\mathrm{bal}}]$. Because $M_{\mathrm{pad}}$ pads $M_0$ with $N_{\mathrm{bal}} - n_0 \ge n_0$ zero columns, we have
$$\delta_{\mathrm{bal}} N_{\mathrm{bal}} = \frac{\delta_0}{8} N_{\mathrm{bal}} < \delta_0 n_0 \le \mathrm{wt}(x M_{\mathrm{pad}}) \le n_0 \le \frac{1}{2} N_{\mathrm{bal}},$$
so $0 \le \mathbb{E}_v[f_x(v)] = 1 - \frac{2\mathrm{wt}(x M_{\mathrm{pad}})}{N_{\mathrm{bal}}} \le 1 - 2\delta_{\mathrm{bal}}$. Let $P := \operatorname{diag}(f_x)$ and let $A$ be the normalized adjacency matrix of $G_{\mathrm{bal}}$ ($\lambda(A) < 1/2$). We first prove the operator-norm contraction bound
$$\|P A P A\|_2 \le 1 - \frac{3}{8}\delta_{\mathrm{bal}}^2. \tag{7.1}$$
Let $v \in \mathbb{R}^{N_{\mathrm{bal}}}$ be any unit vector, and decompose $v = c u_0 + v^\perp$ with $v^\perp \perp u_0$ ($c^2 + \|v^\perp\|_2^2 = 1$).
- If $\|v^\perp\|_2 \ge \delta_{\mathrm{bal}}$, then by (4.1), $\|A v\|_2^2 \le 1 - \frac{3}{4}\|v^\perp\|_2^2 \le 1 - \frac{3}{4}\delta_{\mathrm{bal}}^2$, so $\|P A P A v\|_2 \le \|A v\|_2 \le \sqrt{1 - \frac{3}{4}\delta_{\mathrm{bal}}^2} \le 1 - \frac{3}{8}\delta_{\mathrm{bal}}^2$.
- If $\|v^\perp\|_2 < \delta_{\mathrm{bal}}$, set $w := A v = c u_0 + w^\perp$ with $\|w^\perp\|_2 = \|A v^\perp\|_2 \le \frac{1}{2}\|v^\perp\|_2 < \frac{1}{2}\delta_{\mathrm{bal}}$ and $\|P w\|_2 = \|w\|_2 \le 1$. Then
  $$|\langle u_0, P w \rangle| \le |c|\cdot |\langle u_0, P u_0 \rangle| + \|P w^\perp\|_2 \le (1 - 2\delta_{\mathrm{bal}}) + \frac{1}{2}\delta_{\mathrm{bal}} = 1 - \frac{3}{2}\delta_{\mathrm{bal}}.$$
  Applying (4.1) to $P w$ gives
  $$\|P A P A v\|_2^2 = \|A (P w)\|_2^2 \le \frac{3}{4}\left(1 - \frac{3}{2}\delta_{\mathrm{bal}}\right)^2 + \frac{1}{4} = 1 - \frac{9}{4}\delta_{\mathrm{bal}} + \frac{27}{16}\delta_{\mathrm{bal}}^2 \le 1 - \frac{3}{4}\delta_{\mathrm{bal}}^2$$
  (since $\delta_{\mathrm{bal}} \le 1/16 < 12/13$), whence $\|P A P A v\|_2 \le \sqrt{1 - \frac{3}{4}\delta_{\mathrm{bal}}^2} \le 1 - \frac{3}{8}\delta_{\mathrm{bal}}^2$.

This proves (7.1). Since $(x M)_w = (x M_{\mathrm{pad}} P_t)_w = \bigoplus_{j=0}^{t-1} (x M_{\mathrm{pad}})_{v_j}$ and $t = 2m + 1$,
$$\left|\mathbb{E}_{w}\!\left[(-1)^{(x M)_w}\right]\right| = \bigl|\langle u_0,\; (P A)^{2m} P u_0 \rangle\bigr| \le \|P A P A\|_2^m \le \left(1 - \frac{3}{8}\delta_{\mathrm{bal}}^2\right)^m \le \exp\!\left(-\frac{3}{8}\delta_{\mathrm{bal}}^2 m\right) \le 2\epsilon,$$
using $1 - u \le e^{-u}$ and the definition of $m$. Since $\mathrm{wt}(x M) = \frac{1 - \mathbb{E}_w[(-1)^{(x M)_w}]}{2} n$, we obtain $\bigl(\frac{1}{2} - \epsilon\bigr) n \le \mathrm{wt}(x M) \le \bigl(\frac{1}{2} + \epsilon\bigr) n$, proving Item 1.

For Item 2: clearly $\operatorname{rk}_{\mathbb{F}_2}(L_{\mathrm{pad}} P_t) \le \operatorname{rk}_{\mathbb{F}_2}(L_{\mathrm{pad}}) = \operatorname{rk}_{\mathbb{F}_2}(L_0) \le r$. Because $G_{\mathrm{bal}}$ is $D_{\mathrm{bal}}$-regular and symmetric, for every vertex $v \in [N_{\mathrm{bal}}]$ and every step index $j \in \{0, \dots, t - 1\}$, there are *exactly* $D_{\mathrm{bal}}^{t - 1} = n / N_{\mathrm{bal}}$ walks $w$ with $v_j = v$. Hence every row of $P_t$ has Hamming weight at most $t \cdot D_{\mathrm{bal}}^{t - 1} = t \cdot \frac{n}{N_{\mathrm{bal}}}$. By subadditivity of Hamming weight over $\mathbb{F}_2$,
$$\operatorname{spar}(S_{\mathrm{pad}} P_t) \le \operatorname{spar}(S_{\mathrm{pad}}) \cdot \left(t \cdot \frac{n}{N_{\mathrm{bal}}}\right) = t \cdot \frac{n}{N_{\mathrm{bal}}} \cdot \operatorname{spar}(S_0) \le t \cdot \frac{n}{N_{\mathrm{bal}}} \cdot s_0^*.$$

For Item 3: $n = N_{\mathrm{bal}} \cdot 2^{18(2m)} < 8 n_0 \cdot 2^{36 m}$. Since $m \le 1 + \frac{8}{3\delta_{\mathrm{bal}}^2}\ln(\frac{1}{2\epsilon})$ and $\delta_{\mathrm{bal}}$ is an absolute constant, $2^{36 m} \le C' (1/\epsilon)^{C'}$ for a universal constant $C'$, so $n = O(n_0 \cdot \mathrm{poly}(1/\epsilon))$. Each column $w = (v_0, \dots, v_{t-1})$ of $S_{\mathrm{final}}$ and $L_{\mathrm{final}}$ is the XOR of at most $t$ columns of $S_{\mathrm{pad}}$ and $L_{\mathrm{pad}}$, taking $O(k t)$ bit operations per column and $O(k n t) = \mathrm{poly}(k, 1/\epsilon)$ total deterministic time. $\square$

---

*Proof of Theorem 1.*
Let $k_0, c_{\mathrm{top}}, C_1, c_2, \alpha_0$ be the universal constants from Lemma 6. Given $\epsilon \in (0, 1/4)$, $k \ge k_0$, and $d \in [1, \lfloor k/4 \rfloor]$:
- If $d > \lfloor k/40 \rfloor$, invoke the construction below at $d_1 := \lfloor k/40 \rfloor$ to obtain $M \in \mathbb{F}_2^{k \times n}$ satisfying Item 1; since $r = \min(k, \lceil 10 d \log_2(k/d) \rceil) = k$, output $S_{\mathrm{final}} := 0$ and $L_{\mathrm{final}} := M$, which trivially satisfy Item 2.
- Otherwise $1 \le d \le \lfloor k/40 \rfloor$. Combine Lemma 2 (yielding $U \in \mathbb{F}_2^{k \times r}$ with $r \le \lceil 10 d \log_2(k/d) \rceil$ and $V_2 \in \mathbb{F}_2^{r \times n_2}$ with $n_2 \le 16 k$, $c_2^* = 1/80$) and Lemma 6 (yielding $S \in \mathbb{F}_2^{k \times m_{-1}}$ with $c_S = 2^{41}$, $C_S = 2^{43}$, $\delta_S = \frac{9}{80}\alpha_0^2$, $C_{\mathrm{spar}} = 4 \cdot 2^{-c_2}$, omitted if $d \ge w_{\mathrm{top}}$) inside Lemma 1. This produces in deterministic $\mathrm{poly}(k)$ time an explicit $M_0 = S_0 + L_0 \in \mathbb{F}_2^{k \times n_0}$ with $n_0 \le C_0 k$ ($C_0 = 1 + 2^{43} + 16$), universal relative distance $\delta_0 > 0$, $\operatorname{rk}_{\mathbb{F}_2}(L_0) \le r$, and $\operatorname{spar}(S_0) \le (1 + C_{\mathrm{spar}})\frac{k n_0}{d}$.
- Apply Lemma 7 to $M_0 = S_0 + L_0$ with target bias $\epsilon \in (0, 1/4)$. This outputs in deterministic $\mathrm{poly}(k, 1/\epsilon)$ time $M = S_{\mathrm{final}} + L_{\mathrm{final}} \in \mathbb{F}_2^{k \times n}$ with $n \le C_{\mathrm{len}}(1/\epsilon)^{C_{\mathrm{len}}} k$ such that every non-zero $x \in \mathbb{F}_2^k$ has $\mathrm{wt}(x M) \in [(1/2 - \epsilon)n, (1/2 + \epsilon)n]$, $\operatorname{rk}_{\mathbb{F}_2}(L_{\mathrm{final}}) \le r$, and (using $n_0 / N_{\mathrm{bal}} \le 1/2$ and $t = 2m + 1 \le C_t \log_2(1/\epsilon)$ for a universal constant $C_t$ since $\epsilon < 1/4 \implies \log_2(1/\epsilon) > 2$)
  $$\operatorname{spar}(S_{\mathrm{final}}) \le t \cdot \frac{n}{N_{\mathrm{bal}}} \cdot (1 + C_{\mathrm{spar}})\frac{k n_0}{d} \le \frac{1 + C_{\mathrm{spar}}}{2} C_t \cdot \log_2(1/\epsilon) \cdot \frac{k n}{d} =: C_{\mathrm{sp}} \cdot \log_2(1/\epsilon) \cdot \frac{k n}{d}.$$
- Finally, for every $d \in [1, \lfloor k/40 \rfloor]$: since $\epsilon \in (0, 1/4)$ gives $\ln(1/(2\epsilon)) > \ln 2 > 0$, we have $m \ge 1$ and $N_{\mathrm{bal}} \ge 2 n_0 \ge 2 k$, whence $n = N_{\mathrm{bal}} \cdot 2^{36 m} \ge 2^{37} k$ (whether or not $S$ is omitted). Since $d \le k/40$ implies $d \log_2(k/d) \ge \log_2(40) > 5 > 1$, we have $r = \min\bigl(k,\; \lceil 10 d \log_2(k/d) \rceil\bigr) \le \lceil 10 d \log_2(k/d) \rceil \le 11 d \log_2(k/d)$. By the elementary inequality $2^{33} \sqrt{x} > \log_2 x$ for all $x \ge 1$, we obtain
  $$\frac{n}{r} \ge \frac{2^{37} k}{11 d \log_2(k/d)} > \frac{2^{33}(k/d)}{\log_2(k/d)} > \left(\frac{k}{d}\right)^{1/2} \implies \log_2\!\left(\frac{n}{r}\right) > \frac{1}{2}\log_2\!\left(\frac{k}{d}\right).$$
  Consequently $r \le 11 d \log_2(k/d) < 22 d \log_2(n/r)$, so $\frac{k n}{d} < \frac{22 k n}{r}\log_2(n/r) \le \frac{22 n^2}{r}\log_2(n/r)$, yielding $R_M^{\mathbb{F}_2}(r) = O_\epsilon\!\left(\frac{n^2}{r}\log\frac{n}{r}\right)$ (and for $d \in (\lfloor k/40 \rfloor, \lfloor k/4 \rfloor]$, $r = k$ and $R_M^{\mathbb{F}_2}(r) = 0$). This completes the proof of Theorem 1. $\square$

---

## 7. Exact Computational Verification Summary (`verify.py`)

The accompanying pure-stdlib exact rational/integer script [`verify.py`](verify.py) (zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, zero `.random()`, passing `.venv/bin/python -B -W error -u`) independently verifies all core components:
1. **Suite 1 (True Margulis–Gabber–Galil Expander, Lemma 3):** Verifies exact arithmetic $(25/32)^3 = 15625/32768 < 1/2$, symmetry and $8$-regularity on $m \in \{2, 4, 8\}$, exact integer trace certificates $\operatorname{Tr}((N A_{\mathrm{int}} - 8 J)^8) < (50 N^2)^4$ certifying $\lambda(GG(m)) < 5\sqrt{2}/8$ for $m \in \{2, 4\}$, and exact rational Rayleigh bounds on $GG(m)$ and $GG(m)^6$ for $m \in \{2, 4, 8\}$.
2. **Suite 2 (High-Rate Explicit $U^\top$ & Justesen $V_2$, Lemma 2):**
   - Verifies exact shortened primitive binary BCH parity-check matrices over $\mathbb{F}_{16}$ ($k = 12$, $d \in \{3, 4, 5\}$, exhaustive minimum distance check over all $4{,}095$ non-zero vectors);
   - Sweeps $k \in \{10^4, 10^5, 10^6, 10^9, 10^{12}\}$ across all regimes of $d \in [1, \lfloor k/4 \rfloor]$ verifying all BCH, Garcia–Stichtenoth subextension $E_j = F_{m+1}^W$ (exact $a \ge 5$, $q d < k$, $N > n_1$, $d < N$, $0 \le j \le a$, $N_{\mathrm{split}}(E_j) \in [N, 2N)$, $n_{m+1} < k^{3/2}$, $r < 4 a d < 10 d \log_2(k/d)$), and $d > \lfloor k/40 \rfloor$ ($10 d \log_2(k/d) > k$) inequalities;
   - Explicitly constructs the concrete Garcia–Stichtenoth Artin–Schreier subextension $E_1 = F_2^{\mathbb{F}_2}$ over $\mathbb{F}_{16}$ ($48 \to 24$ splitting places, $24$ orbits of size $2$, exact $\mathbb{F}_{16}$-rank $14 = \dim \mathcal{L}_{E_1}(16 Q_\infty)$, exhaustive check of all $65{,}535$ non-zero codewords of $\operatorname{span}(1, x_1, u, x_1 u)$ verifying exact symbol distance $16 \ge 15$ and binary distance $24 \ge 15$);
   - Verifies Justesen's binomial tail bound $\sum_{w=0}^{\lfloor b/10 \rfloor} \binom{2b}{w} \le 2^{b-4}$ for $b \in [10, 60]$, exact $b \le r$, $m_2 \le 16 r$, and $4 N_{\mathrm{out}} \ge 2^b$ for $r \in [4, 5000]$, plus an exhaustive check of the concrete $[32, 4]_2$ Justesen code ($d_{\min} = 9 > 32/40$).
3. **Suite 3 (Multilinear Expander-Walk Bias, Lemma 4):** Verifies all quadratic margins on a rational grid $\alpha_0 \in (0, 1/2]$ and exact rational walk expectations on $GG(2)^6$ and $GG(4)^6$ across walk lengths $s \in \{1, 2, 3, 4\}$ and all positions $a^*$.
4. **Suite 4 (Outer Bipartite Double-Cover XOR Preservation & Schedule, Lemma 5):** Verifies the exact sum-of-squares algebraic identity on rational grids, $100$ exact $GG(4)^2$ double-cover XOR tests, exact $\sigma_i^2 < \frac{1}{20(i+1)^2}$ for $i \in [0, 500]$ with telescoping tail $\sum \sigma_i^2 < 1/10$, and $0 \le p_{j+1} - p_j \le 2$ for $j \in [1, 5000]$.
5. **Suite 5 (Multi-Scale CRVW02 Parameter Tower, Lemma 6):** Uses certified pure-integer fixed-point interval squaring to simulate the exact integer tower at $\widetilde{n} = 100{,}000$ for $C_1 \in \{1, 5\}$ across target scales $\widetilde{d}' \in \{0, 1, 2, 10, 100, 1000, \lfloor \widetilde{w}_0/2 \rfloor, \widetilde{w}_0 - 10, \widetilde{w}_0 - 1, \widetilde{w}_0\}$, verifying exact evenness, monotonicity, disjoint coverage of $[\widetilde{d}', \widetilde{w}_0]$, and strict step budget $< s_i$ at every interior and bottom level $L$.
6. **Suite 6 (Expander-Walk Parity Balancing & Finite End-to-End Realization, Lemmas 1 & 7):** Verifies exact Rayleigh-quotient contraction $\|P A P A\|_2 \le 1 - \frac{3}{8}\delta^2$ on $GG(4)^6$ ($1{,}000$ tests), full finite realization $M_0 = [I_{12} \mid S \mid U V_2]$ (exhaustive check of all $4{,}095$ non-zero codewords and rigidity witness $\operatorname{rk}(L_0)=4$, $\operatorname{spar}(S_0)=60$), exact $3$-walk parity incidence matrix $M_{\mathrm{pad}} P_3$ on $GG(4)$ (max bias $1/2 \to 7/16$, max row-weight $\le 192$), and exact Lemma 7 bias contraction on $GG(4)^6$ for $t \in \{3, 5, 9\}$ (contracting below $1/6$, $1/20$, and $1/200$ respectively).
7. **Suite 7 (Self-AST Purity Audit):** Confirms pure stdlib imports only and zero `float`, `complex`, `ast.Div`, negative `ast.Pow`, negative `pow()`, or `.random()`.

---

## References

- **[CM24]** J. Cook and D. Moshkovitz, *"Explicit Time and Space Efficient Encoders Exist Only With Random Access"*, *ECCC* TR24-032 (Rev. 1, Jul. 2024).
- **[CRVW02]** M. Capalbo, O. Reingold, S. Vadhan, and A. Wigderson, *"Randomness Conductors and Constant-Degree Lossless Expanders"*, *Proc. 34th ACM STOC*, 2002, pp. 659–668. `DOI:10.1145/509907.510003`.
- **[Dvi11]** Z. Dvir, *"On Matrix Rigidity and Locally Self-Correctable Codes"*, *Computational Complexity* **20**(2):367–388, 2011. `DOI:10.1007/s00037-011-0009-1`.
- **[Dvi16]** Z. Dvir, *"On the non-rigidity of generating matrices of good codes"*, reported in O. Goldreich, *My Choices* (MC 209), *"On the rigidity of generating matrices of good codes"*, Oct. 30, 2016 (`https://www.wisdom.weizmann.ac.il/~oded/MC/209.pdf`).
- **[Fri93]** J. Friedman, *"A note on matrix rigidity"*, *Combinatorica* **13**(2):235–239, 1993. `DOI:10.1007/BF01303207`.
- **[GG81]** O. Gabber and Z. Galil, *"Explicit constructions of linear-sized superconcentrators"*, *J. Comput. Syst. Sci.* **22**(3):407–420, 1981. `DOI:10.1016/0022-0000(81)90040-4`.
- **[GHKPV13]** A. Gál, K. A. Hansen, M. Koucký, P. Pudlák, and E. Viola, *"Tight bounds on computing error-correcting codes by bounded-depth circuits with arbitrary gates"*, *IEEE Trans. Inf. Theory* **59**(10):6611–6627, 2013. `DOI:10.1109/TIT.2013.2270275`.
- **[Gol11]** O. Goldreich, *"Basic Facts about Expander Graphs"*, in *Studies in Complexity and Cryptography*, LNCS 6650, Springer, 2011, pp. 451–464. `DOI:10.1007/978-3-642-22670-0_30`.
- **[GS96]** A. Garcia and H. Stichtenoth, *"On the asymptotic behaviour of some towers of function fields over finite fields"*, *J. Number Theory* **61**(2):248–273, 1996. `DOI:10.1006/jnth.1996.0147`.
- **[HLW06]** S. Hoory, N. Linial, and A. Wigderson, *"Expander graphs and their applications"*, *Bull. Amer. Math. Soc.* **43**(4):439–561, 2006. `DOI:10.1090/S0273-0979-06-01126-8`.
- **[JM87]** S. Jimbo and A. Maruoka, *"Expanders obtained from affine transformations"*, *Combinatorica* **7**(4):343–355, 1987. `DOI:10.1007/BF02579322`.
- **[Jus72]** J. Justesen, *"A class of constructive asymptotically good algebraic codes"*, *IEEE Trans. Inf. Theory* **18**(5):652–656, 1972. `DOI:10.1109/TIT.1972.1054893`.
- **[Ram20]** C. Ramya, *"Recent Progress on Matrix Rigidity"*, `arXiv:2009.09460v1`, Sep. 2020.
- **[SAKSD01]** K. W. Shum, I. Aleshnikov, P. V. Kumar, H. Stichtenoth, and V. Deolalikar, *"A low-complexity algorithm for the construction of algebraic-geometric codes better than the Gilbert–Varshamov bound"*, *IEEE Trans. Inf. Theory* **47**(6):2225–2241, 2001. `DOI:10.1109/18.945244`.
- **[Sho90]** V. Shoup, *"New algorithms for finding irreducible polynomials over finite fields"*, *Math. Comp.* **54**(189):435–447, 1990. `DOI:10.1090/S0025-5718-1990-0993933-0`.
- **[Spi96]** D. A. Spielman, *"Linear-time encodable and decodable error-correcting codes"*, *IEEE Trans. Inf. Theory* **42**(6):1723–1731, 1996. `DOI:10.1109/18.556668`.
- **[Val77]** L. G. Valiant, *"Graph-theoretic arguments in low-level complexity"*, *Proc. MFCS 1977*, LNCS 53, Springer, 1977, pp. 162–176. `DOI:10.1007/3-540-08353-7_135`.
