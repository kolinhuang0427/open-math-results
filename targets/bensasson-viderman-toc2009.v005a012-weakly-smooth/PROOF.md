# Separation of Weakly Smooth Codes and Smooth Codes (and Smoothness of Unique-Neighbor Expanders)

**Target problem:** Eli Ben-Sasson and Michael Viderman, *"Tensor Products of Weakly Smooth Codes are Robust"*, *Theory of Computing*, Volume **5** (2009), pp. 239–255, Section 1 (p. 240):

> "We are not aware of codes that are weakly smooth but not smooth, although we conjecture such codes do exist."

**Answer:** **Yes.** We prove the conjecture affirmatively (Theorem 1): for every sufficiently large $n \in \mathbb{N}$, there exists a binary linear code $C \subseteq \mathbb{F}_2^n$ of constant rate ($\ge \frac{1}{2} - \frac{2}{n}$) and constant relative distance ($> 2^{-16}$) that is $(\alpha_1, \alpha_1', \alpha_2, d^*)$-weakly smooth (Definition 3.4, with fixed constants $\alpha_1 = 0.4 \cdot 2^{-15}$, $\alpha_1' = 0.65 \cdot 2^{-15}$, $\alpha_2 = 0.25 \cdot 2^{-15}$, $d^* = 24^{11}$ independent of $n$), yet is **not** $(d, \alpha, \beta, \delta)$-smooth (Definition 5.1) for **any** $d \le \lfloor n / 16 \rfloor$ (hence for no constant $d \in \mathbb{N}$) and **any** $\alpha, \beta, \delta \in [0, 1]$.

In addition, we prove a complementary structural result (Theorem 2): every $(c, d, \gamma, \delta_0)$-unique-neighbor expander code ($\gamma < 1/2$) is in fact **already** $(d, \alpha, \beta, \delta)$-smooth (Definition 5.1), correcting the impression in §1 (p. 240) and §3.1 (p. 244) that $\gamma \in [1/6, 1/2)$ might separate the two definitions.

---

## 1. Exact Definitions (from Ben-Sasson and Viderman, 2009)

For a linear code $C \subseteq F^n$ over a finite field $F$: $\mathrm{supp}(x) = \{i \in [n] \mid x_i \ne 0\}$, $\mathrm{wt}(x) = |\mathrm{supp}(x)|$, $\mathrm{d}(C) = \min_{c \in C \setminus \{0\}} \mathrm{wt}(c)$ (with $\mathrm{d}(\{0\}) = +\infty$), $\delta(C) = \mathrm{d}(C)/n$, $C^\perp = \{u \in F^n \mid \forall c \in C,\, \langle u, c \rangle = 0\}$, and $C_{\le t}^\perp = \{u \in C^\perp \mid \mathrm{wt}(u) \le t\}$. For $S \subseteq [n]$, $C|_S = \{c|_S \mid c \in C\}$.

1. **Check graph (Definition 2.2, p. 242).** A *check graph* $([n], [m], E, e)$ consists of a bipartite graph $([n], [m], E)$ ($E \subseteq [n] \times [m]$) and edge weights $e : E \to F \setminus \{0\}$, defining $C \subseteq F^n$ via
   $$x \in C \iff (\forall j \in [m]) \left(\sum_{i \in N(j)} x_i \cdot e(i, j) = 0\right).$$
   Over $F = \mathbb{F}_2$, $e(i, j) = 1$ identically, so if $u_j \in \mathbb{F}_2^n$ is the indicator vector of $N(j)$, then $C = (\mathrm{span}\{u_j : j \in [m]\})^\perp$, equivalently $\mathrm{span}\{u_j : j \in [m]\} = C^\perp$, and every $u_j$ satisfies $\mathrm{wt}(u_j) = |N(j)|$.
2. **Expander code (Definition 2.3, p. 243).** A bipartite graph $(L, R, E)$ is a $(c, d)$-regular $(\gamma, \delta)$-expander if every $\ell \in L$ has degree $c$, every $r \in R$ has degree $d$, and every $L' \subseteq L$ with $|L'| \le \delta |L|$ satisfies $|N(L')| \ge (1 - \gamma) c |L'|$. A code $C \subseteq F^n$ is a $(c, d, \gamma, \delta)$-expander code if it admits a check graph that is a $(c, d)$-regular $(\gamma, \delta)$-expander.
3. **Weakly smooth codes (Definition 3.4, p. 245).** Let $0 \le \alpha_1 \le \alpha_1' < 1$, $0 < \alpha_2 < 1$, $d^*$ be constants. A code $C \subseteq F^n$ is *$(\alpha_1, \alpha_1', \alpha_2, d^*)$-weakly smooth* if for every $I \subseteq [n]$ of size $|I| < \alpha_1 n$, letting
   $$\mathrm{Constr}_{(I)}(C) := \{u \in C_{\le d^*}^\perp \mid \mathrm{supp}(u) \cap I = \emptyset\} \qquad \text{and} \qquad C' := (\mathrm{Constr}_{(I)}(C))^\perp,$$
   there exists $I' \subseteq [n]$ with $I \subseteq I'$ and $|I'| < \alpha_1' n$ such that $\mathrm{d}(C'|_{[n] \setminus I'}) \ge \alpha_2 n$.
4. **Smooth codes (Definition 5.1, p. 248).** A code $C \subseteq \mathbb{F}_2^n$ is *$(d, \alpha, \beta, \delta)$-smooth* if it has a parity-check graph $B = (L, R, E)$ ($L = [n]$) where every right vertex has degree $d$, every left vertex has degree $c = d|R|/|L|$, and for every $R_0 \subseteq R$ with $|R_0| \le \alpha |R|$, there exists $L_0 \subseteq L$ with $|L_0| \le \beta |L|$ such that $C(R_0)|_{[n] \setminus L_0}$ has relative distance at least $\delta$ (i.e., distance $\ge \delta n$, matching the proof of Claim 5.2, p. 248). Here $C(R_0)$ is the code defined by the checks in $R \setminus R_0$.

---

## 2. Existence of a Weakly Smooth Constant-Rate Expander Code

**Lemma 1 (Existence of $(12, 24, 1/4, 2^{-15})$-expander codes).** Set $c_0 = 12$, $d_0 = 24$, $\gamma_0 = 1/4$, and $\delta_0 = 2^{-15}$. For every sufficiently large even integer $n$, there exists a simple $(c_0, d_0)$-regular $(\gamma_0, \delta_0)$-expander bipartite graph $B_0 = (L, R_0, E_0)$ with $|L| = n$ and $|R_0| = n/2$. Consequently, the binary code $C_0 \subseteq \mathbb{F}_2^n$ defined by $B_0$ satisfies $\dim(C_0) \ge n/2$, $|C_0^\perp| \le 2^{n/2}$, and $\mathrm{d}(C_0) > \delta_0 n$.

*Proof.* Sample a uniformly random bijection (configuration-model pairing) $\pi$ from $c_0 n = 12n$ left stubs ($L \times [12]$) to $d_0 (n/2) = 12n$ right stubs ($R_0 \times [24]$). By the standard asymptotic enumeration of simple regular bipartite graphs (Bollobás 1980; McKay–Wormald 1991), the probability that $\pi$ yields a simple graph converges as $n \to \infty$ (through even integers) to $\exp(-(c_0 - 1)(d_0 - 1)/2) = \exp(-253/2) > 0$, a strictly positive constant independent of $n$.

We bound the probability that $\pi$ fails the expansion condition $|N(L')| \ge (1 - \gamma_0) c_0 |L'| = 9|L'|$ on some subset $L' \subseteq L$ with $1 \le |L'| \le \delta_0 n$ (restricted to simple graphs):
- If $|L'| = 1$, simplicity forces $|N(L')| = c_0 = 12 \ge 9$, so failure is impossible.
- For any integer $s$ with $2 \le s \le \delta_0 n$, if some $L' \subseteq L$ of size $s$ has $|N(L')| < 9s$, then there exists $R' \subseteq R_0$ of size $9s$ (note $9s \le 9 \delta_0 n < n/2$) such that all $12s$ stubs incident to $L'$ are mapped by $\pi$ into the $24 \cdot 9s = 216s$ stubs incident to $R'$. For a fixed pair $(L', R')$, since $12s \le 216s \le 12n$ (because $18s \le 18 \delta_0 n < n$), each factor satisfies $\frac{216s - j}{12n - j} \le \frac{216s}{12n} = \frac{18s}{n}$ for $0 \le j < 12s$, so this event has probability
  $$\prod_{j=0}^{12s-1} \frac{216s - j}{12n - j} \le \left(\frac{18s}{n}\right)^{12s}.$$
  By the union bound and the standard inequality $\binom{N}{k} \le (eN/k)^k$, the probability $p_s$ that some bad $L'$ of size $s$ exists satisfies
  $$p_s \le \binom{n}{s} \binom{n/2}{9s} \left(\frac{18s}{n}\right)^{12s} \le \left(\frac{en}{s}\right)^s \left(\frac{en}{18s}\right)^{9s} \left(\frac{18s}{n}\right)^{12s} = \left(e^{10} \cdot 18^3 \cdot \frac{s^2}{n^2}\right)^s.$$
  Since $e < 272/100$ and $(272)^{10} \cdot 5832 < 2^{27} \cdot (100)^{10}$ (exact integer verification in `verify.py`), we have $e^{10} \cdot 18^3 < 2^{27}$. For all $2 \le s \le \delta_0 n = 2^{-15} n$, we have $2^{27} (s/n)^2 \le 2^{27} \cdot 2^{-30} = 1/8$; moreover, for $2 \le s \le \sqrt{n}$, we have $2^{27} (s/n)^2 \le 2^{27} / n$. Therefore, for all even $n \ge 2^{28}$ (so $2^{27}/n \le 1/2$),
  $$\sum_{s=2}^{\lfloor \delta_0 n \rfloor} p_s \le \sum_{s=2}^{\lfloor \sqrt{n} \rfloor} \left(\frac{2^{27}}{n}\right)^s + \sum_{s=\lfloor \sqrt{n} \rfloor + 1}^{\infty} 8^{-s} \le 2\left(\frac{2^{27}}{n}\right)^2 + \frac{8}{7} \cdot 8^{-\sqrt{n}} \xrightarrow{n \to \infty} 0.$$

Hence for all sufficiently large even $n$, $\Pr[\pi \text{ is simple}] > \Pr[\pi \text{ fails expansion}]$, so there exists a simple $(12, 24)$-regular $(1/4, \delta_0)$-expander $B_0 = (L, R_0, E_0)$. The binary code $C_0$ defined by $B_0$ has $C_0^\perp = \mathrm{span}(R_0)$, so $\dim(C_0^\perp) \le |R_0| = n/2$, $\dim(C_0) = n - \dim(C_0^\perp) \ge n/2$, and $|C_0^\perp| \le 2^{n/2}$. Finally, $\mathrm{d}(C_0) > \delta_0 n$ by Proposition 2.4 of Ben-Sasson–Viderman (if $0 < \mathrm{wt}(x) \le \delta_0 n$, then $|N(\mathrm{supp}(x))| \ge \frac{3}{4} c_0 \mathrm{wt}(x) > \frac{c_0}{2} \mathrm{wt}(x)$, forcing a unique neighbor $r \in R_0$ with $\langle r, x \rangle = 1$). $\square$

---

**Lemma 2 (Self-contained weak smoothness of $C_0$).** Let $C_0 \subseteq \mathbb{F}_2^n$ be any $(12, 24, 1/4, \delta_0)$-expander code with $\delta_0 \in (0, 1)$, and set $d^* := 24^{11}$. Then $C_0$ is $(0.5 \delta_0, 0.6 \delta_0, 0.3 \delta_0, d^*)$-weakly smooth.

*(Note: This reproduces the argument of Claim 6.4, Corollary 6.5, and Claim 6.2 of Ben-Sasson–Viderman, fixing three harmless minor typos in the paper: replacing $C_{< d^j}^\perp$ by $C_{\le d^j}^\perp$ in Claim 6.4, replacing $S \subseteq C$ by $S \subseteq C'|_{[n] \setminus I}$ in Claim 6.2, and replacing $0.28\delta n < |J_{S'}| < 0.3\delta n$ by $0.2\delta n < |J_{S'}| < 0.3\delta n$ in Claim 6.2.)*

*Proof.* Put $c_0 = 12, d_0 = 24, \gamma_0 = 1/4$.
1. **Unique-neighbor isolation (after Claim 6.4).** Let $I \subseteq [n]$ satisfy $0 < |I| \le \delta_0 n$. We construct a chain $I = I_1 \supseteq I_2 \supseteq \dots \supseteq I_{12}$ such that for every $j \in \{1, \dots, 11\}$:
   - $|I_{j+1}| \le \frac{3}{4} |I_j|$, and
   - for every $i \in I_j \setminus I_{j+1}$, there exists $u_i \in (C_0)_{\le d_0^j}^\perp$ with $\mathrm{supp}(u_i) \cap I = \{i\}$.

   Given $I_j$ (with $|I_j| \le |I| \le \delta_0 n$), if $I_j = \emptyset$ set $I_{j+1} = \emptyset$. Otherwise, expansion gives $|N(I_j)| \ge \frac{3}{4} c_0 |I_j|$. Letting $N_1(I_j)$ be the right vertices with exactly $1$ neighbor in $I_j$ and $N_{\ge 2}(I_j)$ those with $\ge 2$, we have $|N_1(I_j)| + 2|N_{\ge 2}(I_j)| \le c_0 |I_j|$ and $|N_1(I_j)| + |N_{\ge 2}(I_j)| \ge \frac{3}{4} c_0 |I_j|$, so $|N_1(I_j)| \ge \frac{1}{2} c_0 |I_j| \ge \frac{1}{4} c_0 |I_j|$. (Indeed $2 \cdot \frac{3}{4} - 1 = \frac{1}{2}$!) Since each vertex in $I_j$ has degree $c_0$, at least $\frac{1}{4} |I_j|$ vertices $i \in I_j$ possess a unique neighbor $u_i^{(0)} \in (C_0)_{\le d_0}^\perp$ satisfying $\mathrm{supp}(u_i^{(0)}) \cap I_j = \{i\}$. Define $I_{j+1} \subseteq I_j$ to be the remaining vertices, so $|I_{j+1}| \le \frac{3}{4}|I_j|$ (in fact even $\le \frac{1}{2}|I_j|$!). For each $i \in I_j \setminus I_{j+1}$, every $\ell \in \mathrm{supp}(u_i^{(0)}) \cap (I \setminus I_j)$ belongs to $I_f \setminus I_{f+1}$ for a unique $f < j$, so by induction there exists $u_\ell \in (C_0)_{\le d_0^f}^\perp$ with $\mathrm{supp}(u_\ell) \cap I = \{\ell\}$. Setting $u_i := u_i^{(0)} + \sum_{\ell \in \mathrm{supp}(u_i^{(0)}) \cap (I \setminus I_j)} u_\ell \in C_0^\perp$ yields $\mathrm{supp}(u_i) \cap I = \{i\}$ (since each $u_\ell$ cancels $\ell$ and introduces no other element of $I$). If $j = 1$, the sum is empty and $\mathrm{wt}(u_i) \le d_0 = d_0^1$. If $j \ge 2$, at most $d_0 - 1$ vectors $u_\ell$ are added, each cancelling $\ell$ (reducing weight by at least $2$ from $\mathrm{wt}(u_\ell) \le d_0^{j-1}$), so $\mathrm{wt}(u_i) \le d_0 + (d_0 - 1)(d_0^{j-1} - 2) = d_0^j - d_0^{j-1} - d_0 + 2 \le d_0^j$.

   Since $20 \cdot 3^{11} < 4^{11}$ (exact check: $20 \cdot 177147 = 3{,}542{,}940 < 4{,}194{,}304$), we get $|I_{12}| \le (3/4)^{11} |I| < 0.05 |I|$. Hence at least $0.95 |I|$ indices $i \in I$ possess $u_i \in (C_0)_{\le d^*}^\perp$ with $\mathrm{supp}(u_i) \cap I = \{i\}$.

2. **Gap property (after Corollary 6.5).** Fix any $J \subseteq [n]$ with $|J| < 0.5 \delta_0 n$, and put $C' = (\mathrm{Constr}_{(J)}(C_0))^\perp$ (using $d^* = 24^{11}$). Write $\delta := 0.5 \delta_0$. Suppose for contradiction that some $w \in C'|_{[n] \setminus J}$ satisfies $0.1 \delta n \le \mathrm{wt}(w) \le 0.8 \delta n$. Pad $w$ with zeros on $J$ to $\tilde{w} \in C'$, and set $I := J \cup \mathrm{supp}(\tilde{w})$. Then $0 < |I| = |J| + \mathrm{wt}(w) < 0.5 \delta_0 n + 0.4 \delta_0 n = 0.9 \delta_0 n < \delta_0 n$. Also, $\mathrm{wt}(w) \ge 0.05 \delta_0 n > 0.05 |I|$. By step 1, at least $0.95 |I|$ indices of $I$ are isolated by constraints in $(C_0)_{\le d^*}^\perp$, so some $i \in \mathrm{supp}(\tilde{w})$ has $u_i \in (C_0)_{\le d^*}^\perp$ with $\mathrm{supp}(u_i) \cap I = \{i\}$. Because $J \subseteq I$ and $i \notin J$, we have $\mathrm{supp}(u_i) \cap J = \emptyset$ (so $u_i \in \mathrm{Constr}_{(J)}(C_0)$), yet $\langle u_i, \tilde{w} \rangle = 1 \ne 0$, contradicting $\tilde{w} \in C'$. Thus every $w \in C'|_{[n] \setminus J}$ satisfies either $\mathrm{wt}(w) < 0.1 \delta n$ or $\mathrm{wt}(w) > 0.8 \delta n$.

3. **Weak smoothness (after Claim 6.2).** For any $I \subseteq [n]$ with $|I| < 0.5 \delta_0 n$, put $C' = (\mathrm{Constr}_{(I)}(C_0))^\perp$, $\delta = 0.5 \delta_0$, and let $S := \{c \in C'|_{[n] \setminus I} \mid 0 < \mathrm{wt}(c) < 0.1 \delta n\}$, $J_S := \bigcup_{c \in S} \mathrm{supp}(c) \subseteq [n] \setminus I$. We claim $|J_S| \le 0.2 \delta n$. Otherwise, pick codewords $c_1, \dots, c_t \in S$ sequentially, stopping at the first $t$ such that $T := \bigcup_{r=1}^t \mathrm{supp}(c_r)$ satisfies $|T| > 0.2 \delta n$. Since $|T \setminus \mathrm{supp}(c_t)| \le 0.2 \delta n$ and $\mathrm{wt}(c_t) < 0.1 \delta n$, we have $0.2 \delta n < |T| < 0.3 \delta n$. For i.i.d. uniform $a_1, \dots, a_t \in \mathbb{F}_2$, the linear combination $w = \sum_{r=1}^t a_r c_r \in C'|_{[n] \setminus I}$ vanishes outside $T$ and satisfies $\Pr[w_i = 1] = 1/2$ for every $i \in T$ (since some $c_r$ has $(c_r)_i = 1$). Thus $\mathbb{E}[\mathrm{wt}(w)] = \frac{1}{2}|T| > 0.1 \delta n$, so there exists $w \in C'|_{[n] \setminus I}$ with $0.1 \delta n < \mathrm{wt}(w) \le |T| < 0.3 \delta n < 0.8 \delta n$, contradicting step 2.

   Set $I' := I \cup J_S$. Then $I \subseteq I'$ and $|I'| = |I| + |J_S| < 0.5 \delta_0 n + 0.2(0.5 \delta_0) n = 0.6 \delta_0 n$. Let $u \in C'|_{[n] \setminus I'}$ be any nonzero codeword, and lift it to $c \in C'|_{[n] \setminus I}$. If $\mathrm{wt}(u) < 0.3 \delta_0 n = 0.6 \delta n$, then $0 < \mathrm{wt}(c) \le |J_S| + \mathrm{wt}(u) < 0.2 \delta n + 0.6 \delta n = 0.8 \delta n$. By step 2, $\mathrm{wt}(c) < 0.1 \delta n$, so $c \in S$ and $\mathrm{supp}(c) \subseteq J_S \subseteq I'$, forcing $u = c|_{[n] \setminus I'} = 0$, a contradiction. Therefore $\mathrm{d}(C'|_{[n] \setminus I'}) \ge 0.3 \delta_0 n$. $\square$

---

## 3. Main Theorem: Weakly Smooth Codes That Are Not Smooth

**Lemma 3 (Hamming-ball counting bound).** For every integer $n \ge 32$,
$$\sum_{j=0}^{\lfloor n/16 \rfloor} \binom{n}{j} < 2^{(n-1)/2}.$$

*Proof.* Set $m = \lfloor n/16 \rfloor$. Since $4^{m - j} \ge 1$ for all $0 \le j \le m$,
$$\sum_{j=0}^{m} \binom{n}{j} \le 4^m \sum_{j=0}^{m} \binom{n}{j} \left(\frac{1}{4}\right)^j \le 4^{n/16} \left(1 + \frac{1}{4}\right)^n = \left(2^{1/8} \cdot \frac{5}{4}\right)^n.$$
We have $2 \cdot 5^8 = 781{,}250$ and $16 \cdot 4^8 = 1{,}048{,}576$, so $\left(\frac{2^{1/8} \cdot 5/4}{\sqrt{2}}\right)^8 = \frac{781{,}250}{1{,}048{,}576}$. Therefore,
$$\frac{\sum_{j=0}^{m} \binom{n}{j}}{2^{n/2}} \le \left(\frac{781{,}250}{1{,}048{,}576}\right)^{n/8} \le \left(\frac{781{,}250}{1{,}048{,}576}\right)^4 < \frac{1}{2} < \frac{1}{\sqrt{2}}$$
for all $n \ge 32$, since $2 \cdot (781{,}250)^4 < (1{,}048{,}576)^4$ (exact integer check in `verify.py`). Multiplying by $2^{n/2}$ gives $\sum_{j=0}^{\lfloor n/16 \rfloor} \binom{n}{j} < 2^{(n-1)/2}$. $\square$

---

**Theorem 1 (Separating Definition 3.4 from Definition 5.1).** Let $\delta_0 = 2^{-15}$, $\alpha_1 = 0.4 \delta_0$, $\alpha_1' = 0.65 \delta_0$, $\alpha_2 = 0.25 \delta_0$, and $d^* = 24^{11}$. For every sufficiently large integer $n \in \mathbb{N}$ (both even and odd), there exists a binary linear code $C \subseteq \mathbb{F}_2^n$ such that:
1. (*Good parameters*) $\dim(C) \ge \frac{n}{2} - 2$ and $\mathrm{d}(C) > 2^{-16} n$ (in particular, constant rate $\ge \frac{1}{2} - o(1)$ and constant relative distance $> 2^{-16}$).
2. (*Weakly smooth*) $C$ is $(\alpha_1, \alpha_1', \alpha_2, d^*)$-weakly smooth (Definition 3.4).
3. (*Not smooth*) $C$ is **not** $(d, \alpha, \beta, \delta)$-smooth (Definition 5.1) for **any** integer $d \le \lfloor n / 16 \rfloor$ (hence for no constant $d \in \mathbb{N}$) and **any** $\alpha, \beta, \delta \in [0, 1]$. In fact, $C$ admits no parity-check graph of maximum right degree $\le \lfloor n / 16 \rfloor$ at all.

*Proof.* Let $n \ge \max\{n_{\mathrm{exp}}, 20 \cdot 2^{15}, 32\}$ be sufficiently large that Lemma 1 applies to the largest even integer $n_0 \in \{n - 1, n\}$.
- If $n$ is even ($n_0 = n$), let $C_0 \subseteq \mathbb{F}_2^n$ be the $(12, 24, 1/4, \delta_0)$-expander code from Lemma 1, and set $C_1 := C_0$. Then $|C_1^\perp| = |C_0^\perp| \le 2^{n/2} \le 2^{(n+1)/2}$, $\dim(C_1) \ge n/2$, and $\mathrm{d}(C_1) > \delta_0 n$.
- If $n$ is odd ($n_0 = n - 1$), let $C_0 \subseteq \mathbb{F}_2^{n-1}$ be the $(12, 24, 1/4, \delta_0)$-expander code from Lemma 1, and set $C_1 := C_0 \oplus \{0\} = \{(x, 0) \mid x \in C_0\} \subseteq \mathbb{F}_2^n$. Then $C_1^\perp = C_0^\perp \oplus \mathbb{F}_2$, so $|C_1^\perp| = 2 |C_0^\perp| \le 2 \cdot 2^{(n-1)/2} = 2^{(n+1)/2}$, $\dim(C_1) = \dim(C_0) \ge (n-1)/2$, and $\mathrm{d}(C_1) = \mathrm{d}(C_0) > \delta_0 (n - 1) > 2^{-16} n$.

Now let $B_n := \{v \in \mathbb{F}_2^n \mid \mathrm{wt}(v) \le \lfloor n/16 \rfloor\}$ be the Hamming ball of radius $\lfloor n/16 \rfloor$. By Lemma 3,
$$|C_1^\perp + B_n| \le |C_1^\perp| \cdot |B_n| \le 2^{(n+1)/2} \sum_{j=0}^{\lfloor n/16 \rfloor} \binom{n}{j} < 2^{(n+1)/2} \cdot 2^{(n-1)/2} = 2^n.$$
Therefore, there exists a vector $w \in \mathbb{F}_2^n \setminus (C_1^\perp + B_n)$. In particular, $w \notin C_1^\perp$ (since $0 \in B_n$), and for every $v \in C_1^\perp$, we have $w + v \notin B_n$, i.e.,
$$\mathrm{wt}(w + v) > \lfloor n/16 \rfloor.$$
Define the binary linear code
$$C := C_1 \cap \{x \in \mathbb{F}_2^n \mid \langle w, x \rangle = 0\} = \big(C_1^\perp + \mathrm{span}(w)\big)^\perp.$$
We verify properties (1)–(3):

1. **Parameters.** Since $w \notin C_1^\perp$, we have $C^\perp = C_1^\perp + \mathrm{span}(w)$ and $\dim(C^\perp) = \dim(C_1^\perp) + 1$, so $\dim(C) = \dim(C_1) - 1 \ge \frac{n-1}{2} - 1 = \frac{n}{2} - \frac{3}{2} \ge \frac{n}{2} - 2$. Since $C \subseteq C_1$, $\mathrm{d}(C) \ge \mathrm{d}(C_1) > 2^{-16} n$.

2. **Weak smoothness (Definition 3.4).** Let $I \subseteq [n]$ satisfy $|I| < \alpha_1 n = 0.4 \delta_0 n$, and put $I_0 := I \cap [n_0]$. Since $n_0 \ge n - 1 \ge \frac{4}{5} n$ (as $n \ge 5$), we have $|I_0| \le |I| < 0.4 \delta_0 n \le 0.5 \delta_0 n_0$. Applying Lemma 2 to $C_0 \subseteq \mathbb{F}_2^{n_0}$ yields $I_0' \subseteq [n_0]$ with $I_0 \subseteq I_0'$ and $|I_0'| < 0.6 \delta_0 n_0$ such that
   $$\mathrm{d}\!\left(C_0'|_{[n_0] \setminus I_0'}\right) \ge 0.3 \delta_0 n_0, \qquad C_0' := (\mathrm{Constr}_{(I_0)}(C_0))^\perp.$$
   Define $I' := I_0' \cup ([n] \setminus [n_0])$ (so $I' = I_0'$ when $n$ is even, and $I' = I_0' \cup \{n\}$ when $n$ is odd). Then $I \subseteq I'$, and because $0.05 \delta_0 n \ge 1$ (for $n \ge 20 \cdot 2^{15}$),
   $$|I'| \le |I_0'| + 1 < 0.6 \delta_0 n_0 + 1 \le 0.6 \delta_0 n + 0.05 \delta_0 n = 0.65 \delta_0 n = \alpha_1' n.$$
   Every constraint $u \in \mathrm{Constr}_{(I_0)}(C_0)$ (padded with $0$ on coordinate $n$ if $n$ is odd) lies in $(C_1)_{\le d^*}^\perp \subseteq C_{\le d^*}^\perp$ and satisfies $\mathrm{supp}(u) \cap I = \mathrm{supp}(u) \cap I_0 = \emptyset$, so $u \in \mathrm{Constr}_{(I)}(C)$. (In fact, for $n > 16 d^*$, every vector in $w + C_1^\perp$ has weight $> \lfloor n/16 \rfloor \ge d^*$, so $C_{\le d^*}^\perp = (C_1)_{\le d^*}^\perp$.) Taking duals, every $c \in C' := (\mathrm{Constr}_{(I)}(C))^\perp$ satisfies $c|_{[n_0]} \in C_0'$, and hence $c|_{[n] \setminus I'} = c|_{[n_0] \setminus I_0'} \in C_0'|_{[n_0] \setminus I_0'}$. Therefore
   $$\mathrm{d}\!\left(C'|_{[n] \setminus I'}\right) \ge \mathrm{d}\!\left(C_0'|_{[n_0] \setminus I_0'}\right) \ge 0.3 \delta_0 n_0 \ge 0.25 \delta_0 n = \alpha_2 n$$
   (since $n_0 \ge n - 1 \ge \frac{5}{6} n$ for $n \ge 6$). Thus $C$ is $(\alpha_1, \alpha_1', \alpha_2, d^*)$-weakly smooth.

3. **Failure of smoothness (Definition 5.1).** Suppose for contradiction that $C$ admits a parity-check graph $B = (L, R, E)$ ($L = [n]$) in which every right vertex $r \in R$ has degree $d \le \lfloor n / 16 \rfloor$. Let $u_r \in \mathbb{F}_2^n$ be the indicator vector of $N(r)$ for each $r \in R$. By Definition 2.2, $C = (\mathrm{span}\{u_r : r \in R\})^\perp$, so $\mathrm{span}\{u_r : r \in R\} = C^\perp$, and in particular each $u_r$ belongs to $C^\perp = C_1^\perp \cup (w + C_1^\perp)$ and has $\mathrm{wt}(u_r) = d \le \lfloor n / 16 \rfloor$. Since every vector in the coset $w + C_1^\perp$ has weight strictly greater than $\lfloor n / 16 \rfloor$, it follows that $u_r \in C_1^\perp$ for every $r \in R$. Consequently,
   $$\mathrm{span}\{u_r : r \in R\} \subseteq C_1^\perp \subsetneq C_1^\perp + \mathrm{span}(w) = C^\perp,$$
   a contradiction. Hence $C$ is not $(d, \alpha, \beta, \delta)$-smooth for any $d \le \lfloor n / 16 \rfloor$ and any $\alpha, \beta, \delta \in [0, 1]$. $\square$

---

## 4. Complementary Result: All Unique-Neighbor Expanders Are Already Smooth

In §1 (p. 240) and §3.1 (p. 244), Ben-Sasson and Viderman motivate weakly smooth codes by noting that unique-neighbor expander codes ($\gamma < 1/2$) were not known to be smooth (only $\gamma < 1/6$ was known from Dinur–Sudan–Wigderson 2006). We observe that the random-linear-combination argument of Claim 6.2 actually proves directly that **all** unique-neighbor expander codes with $\gamma < 1/2$ are already smooth (Definition 5.1):

**Theorem 2.** Let $C \subseteq \mathbb{F}_2^n$ be a $(c, d, \gamma, \delta_0)$-expander code with $c, d \in \mathbb{N}$, $\delta_0 \in (0, 1)$, and $0 < \gamma < 1/2$. Then $C$ is $(d, \alpha, \beta, \delta)$-smooth (Definition 5.1) with
$$\alpha := \min\!\left\{\frac{1}{2},\, \frac{d(1 - 2\gamma)\delta_0}{8}\right\} > 0, \qquad \beta := \frac{\delta_0}{4} \in \left(0, \frac{1}{4}\right), \qquad \delta := \frac{3\delta_0}{4} \in \left(0, \frac{3}{4}\right).$$

*Proof.* Let $B = (L, R, E)$ ($L = [n]$) be the $(c, d)$-regular $(\gamma, \delta_0)$-expander check graph of $C$. Note $c |L| = d |R|$, so $|R| = \frac{c}{d} n$ and $c = d|R|/|L|$. For any $S \subseteq L$ with $|S| \le \delta_0 n$, let $N_1(S)$ be the unique neighbors of $S$ in $R$ and $N_{\ge 2}(S)$ the neighbors with at least $2$ edges to $S$. Then $|N_1(S)| + 2|N_{\ge 2}(S)| \le c|S|$ and $|N_1(S)| + |N_{\ge 2}(S)| \ge (1 - \gamma) c |S|$, so
$$|N_1(S)| \ge (1 - 2\gamma) c |S|.$$

Now fix any $R_0 \subseteq R$ with $|R_0| \le \alpha |R| \le \frac{c(1 - 2\gamma)\delta_0}{8} n$. Define
$$L_0 := \bigcup \big\{\mathrm{supp}(w) \mid w \in C(R_0),\, 0 < \mathrm{wt}(w) < \delta_0 n\big\}.$$
Note that for every $w \in C(R_0)$ and every $r \in N_1(\mathrm{supp}(w))$, we have $\langle r, w \rangle = 1 \ne 0$, so $N_1(\mathrm{supp}(w)) \subseteq R_0$ and hence $|R_0| \ge |N_1(\mathrm{supp}(w))|$.

We claim $|L_0| \le \frac{\delta_0}{4} n = \beta |L|$. Suppose for contradiction that $|L_0| > \frac{\delta_0}{4} n$.
- *Case 1:* There exists $w \in C(R_0)$ with $\frac{\delta_0}{4} n \le \mathrm{wt}(w) < \delta_0 n$. Then $|R_0| \ge |N_1(\mathrm{supp}(w))| \ge (1 - 2\gamma) c \cdot \frac{\delta_0}{4} n > \frac{c(1 - 2\gamma)\delta_0}{8} n \ge \alpha |R|$, a contradiction.
- *Case 2:* Every $w \in C(R_0)$ with $0 < \mathrm{wt}(w) < \delta_0 n$ satisfies $\mathrm{wt}(w) < \frac{\delta_0}{4} n$. Add such codewords $w_1, w_2, \dots$ sequentially until the first index $t$ such that $T := \bigcup_{j=1}^t \mathrm{supp}(w_j)$ satisfies $|T| > \frac{\delta_0}{4} n$. Since $|T \setminus \mathrm{supp}(w_t)| \le \frac{\delta_0}{4} n$ and $\mathrm{wt}(w_t) < \frac{\delta_0}{4} n$, we have $\frac{\delta_0}{4} n < |T| < \frac{\delta_0}{2} n < \delta_0 n$. Let $a_1, \dots, a_t \in \mathbb{F}_2$ be i.i.d. uniform, and set $w := \sum_{j=1}^t a_j w_j \in C(R_0)$. Every $i \in T$ satisfies $\Pr[w_i = 1] = 1/2$, and $w_i = 0$ for $i \notin T$, so $\mathbb{E}[\mathrm{wt}(w)] = \frac{1}{2}|T| > \frac{\delta_0}{8} n$. Thus there exists $w \in C(R_0)$ with $\frac{\delta_0}{8} n < \mathrm{wt}(w) \le |T| < \delta_0 n$, yielding $|R_0| \ge |N_1(\mathrm{supp}(w))| \ge (1 - 2\gamma) c \cdot \mathrm{wt}(w) > \frac{c(1 - 2\gamma)\delta_0}{8} n \ge \alpha |R|$, a contradiction.

Therefore $|L_0| \le \beta |L|$. Finally, if $u \in C(R_0)|_{[n] \setminus L_0}$ is nonzero, lift it to $w' \in C(R_0)$. Since $u \ne 0$, $\mathrm{supp}(w') \not\subseteq L_0$, so by definition of $L_0$ we must have $\mathrm{wt}(w') \ge \delta_0 n$. Hence $\mathrm{wt}(u) \ge \mathrm{wt}(w') - |L_0| \ge \delta_0 n - \frac{\delta_0}{4} n = \frac{3\delta_0}{4} n = \delta n$. (If $C(R_0)|_{[n] \setminus L_0} = \{0\}$, its distance is $+\infty \ge \delta n$.) Notice also that $\beta = \delta_0 / 4 < \delta(C) / 2$ (by Proposition 2.4). $\square$

*(Remark: Theorem 2 extends identically to arbitrary finite fields $F$, since for $i \in T$ a uniform linear combination satisfies $\Pr[w_i \ne 0] = 1 - 1/|F| \ge 1/2$, and every edge weight $e(i, r) \in F \setminus \{0\}$ preserves non-vanishing on unique neighbors.)*

---

## 5. Scope and Non-Claims

- Theorem 1 resolves Ben-Sasson and Viderman's §1 (p. 240) conjecture affirmatively under the exact stated definitions (Definitions 2.2, 3.4, and 5.1), producing constant-rate, constant-distance binary linear codes that are weakly smooth and fail smoothness for every $d \le \lfloor n / 16 \rfloor$ and all $\alpha, \beta, \delta \in [0, 1]$.
- **Non-claims:**
  - Theorem 1 uses a non-LDPC subcode $C = C_1 \cap w^\perp$ (where $C^\perp \ne \mathrm{span}(C_{\le d^*}^\perp)$) and does **not** resolve the stronger restricted question of whether there exists a weakly smooth *LDPC* code ($C^\perp = \mathrm{span}(C_{\le d^*}^\perp)$) that fails to be smooth for all constant $d, \alpha, \beta, \delta$.
  - Theorem 1 is existential/probabilistic (neither $B_0$ nor $w$ is constructed explicitly in polynomial time), and relies on the classic peer-reviewed configuration-model simplicity asymptotic (Bollobás 1980 / McKay–Wormald 1991).
  - Theorem 1 does not construct better locally testable codes or improve tensor robustness constants.
  - This proof is **not externally peer-reviewed and not formalized in Lean 4**.
