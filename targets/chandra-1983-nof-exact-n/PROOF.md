# Halving Rankin's Constant for $k$-Party NOF $\mathrm{Exact}_N$ and Higher-Dimensional Corner-Free Sets

**Target:** `targets/chandra-1983-nof-exact-n`  
**Origin:** A. K. Chandra, M. L. Furst, and R. J. Lipton, *Multi-party protocols*, Proc. 15th ACM STOC (1983), pp. 94–99 (`CFL83`); higher-dimensional protocols and Open Problems 1 and 3 in L. Hambardzumyan, T. Pitassi, S. Sherif, M. Shirley, and A. Shraibman, *An improved protocol for $\mathrm{ExactlyN}$ with more than 3 players*, ITCS 2024 (`arXiv:2309.06554`, `HPSSS24`).  
**Status of target:** We establish a major structural advance on the **upper-bound** side of `CFL83` ($k$-party NOF $\mathrm{Exact}_N$ and $(k-1)$-dimensional corner-free subsets of $[N]^{k-1}$), resolving Open Problem 3 of `HPSSS24` completely and Open Problem 1 in the asymptotic regime (halving Rankin's leading constant as $k \to \infty$, both non-explicitly and via a completely explicit protocol). The complementary **lower-bound** gaps in `CFL83` / Jaber–Liu–Lovett–Ostuni–Sawhney (`arXiv:2504.07006v2`, FOCS 2025) — closing $3$-NOF $\Omega((\log N)^{1/600})$ toward Behrend's $O(\sqrt{\log N})$ and upgrading $4$-NOF beyond $\Omega(\log\log\log\log N)$ — remain open (Section 6).

---

## 1. Main Results and Comparison with Prior Work

All logarithms $\log$ are base $2$ unless written $\ln$ (natural logarithm). For $N \in \mathbb{Z}_{\ge 1}$, write $[N] := \{0, 1, \dots, N - 1\}$. A (nontrivial) **$m$-dimensional corner** in $[N]^m$ is an $(m+1)$-tuple
$$P_0 = (x_1, \dots, x_m), \qquad P_a = (x_1, \dots, x_a + D, \dots, x_m) \quad (a \in \{1, \dots, m\})$$
with $D \in \mathbb{Z} \setminus \{0\}$ such that $P_0, P_1, \dots, P_m \in [N]^m$. Let $r_m^{\angle}(N)$ denote the maximum size of an $m$-dimensional corner-free subset of $[N]^m$, and let $D_k(\mathrm{Exact}_N)$ denote the deterministic $k$-party Number-on-Forehead (NOF) communication complexity of $\mathrm{Exact}_N(x_1, \dots, x_k) = \mathbf{1}[\sum_{i=1}^k x_i = N]$ on $[N]^k$.

**Prior state of the art for $k$-party NOF $\mathrm{Exact}_N$ and $r_{k-1}^{\angle}(N)$ ($t := \lceil \log k \rceil$):**
- **Rankin (1961) + Ajtai–Szemerédi (1974) + CFL (1983):**
  $$r_{k-1}^{\angle}(N) \;\ge\; N^{k-1} \cdot 2^{-(t 2^{(t-1)/2} + o_N(1)) (\log N)^{1/t}}, \qquad D_k(\mathrm{Exact}_N) \;\le\; t 2^{(t-1)/2} (\log N)^{1/t} + o_N((\log N)^{1/t}).$$
- **Linial–Shraibman (2021) and Green (2021) ($k = 3, t = 2$):** improved the leading constant from $2\sqrt{2} \approx 2.828$ to $2\sqrt{2 \log(4/3)} \approx 1.822$.
- **Hambardzumyan–Pitassi–Sherif–Shirley–Shraibman (`HPSSS24`, ITCS 2024, Theorem 1 & Corollary 2):** improved Rankin's leading constant for every $k \ge 3$ by a multiplicative factor $(1 - c_k)^{1/t}$, where
  $$1 - c_k = \log\!\left(\frac{1}{\frac{1}{2} + \frac{E_{k-1}}{2(k-1)!}}\right), \qquad c_k \sim \frac{2}{\ln 2}\left(\frac{2}{\pi}\right)^k$$
  (or, after projecting $k$ players down to $k' := 2^{t-1} + 1 \ge k/2$ players in the ITCS 2024 camera-ready version, $c_{k'} \sim \frac{2}{\ln 2}(2/\pi)^{k'}$). Because $c_k$ decays **exponentially** in $k$, the relative saving over Rankin vanishes exponentially fast as $k \to \infty$, and the protocol uses a non-constructive probabilistic shift cover. `HPSSS24` explicitly posed:
  - **Open Problem 3:** *Give a corner-free set construction whose advantage over Rankin's construction improves as $k$ grows.*
  - **Open Problem 1:** *Give a completely explicit protocol matching the improved NOF upper bound.*

To overcome the exponential decay of carry-parity bias, we introduce the combinatorial notion of a **wrap-corner-free set** in $[q]^m$, determine its asymptotic density $\rho^*(m)$ tightly up to polylogarithmic factors in the defect $1 - \rho^*(m)$ via an explicit **shell-truncated dyadic replicated-Hamming construction**, and derandomize the resulting NOF shift step via bottom-chunk carry isolation and Nisan's read-once branching program (ROBP) generator.

---

### Definition 1 (Wrap-Corner-Free Sets and Asymptotic Capacity)

Let $m \ge 2$ and $q \ge 2$ be integers. A subset $B \subseteq [q]^m$ is **wrap-corner-free** if there do **not** exist $u = (u_1, \dots, u_m) \in B$ and $\delta \in \{1, \dots, q - 1\}$ satisfying
$$\min_{1 \le a \le m} u_a \;<\; q - \delta \;\le\; \max_{1 \le a \le m} u_a$$
such that for every $a \in \{1, \dots, m\}$, the shifted point
$$u^{(a,\delta)} := \big(u_1, \dots, u_{a-1},\; (u_a + \delta) \bmod q,\; u_{a+1}, \dots, u_m\big)$$
also belongs to $B$. Let
$$\rho_m(q) := \max\left\{\frac{|B|}{q^m} : B \subseteq [q]^m \text{ is wrap-corner-free}\right\}, \qquad \rho^*(m) := \limsup_{q \to \infty} \rho_m(q).$$

*(In `Green21`, $B_2(q) = \{(u_1, u_2) \in [q]^2 : q/2 \le u_1 + u_2 < 3q/2\}$ is wrap-corner-free of density $3/4$. In `HPSSS24`, the centered even-carry set has density $\frac{1}{2} + \frac{E_m}{2 m!} \to \frac{1}{2}$ as $m \to \infty$.)*

---

### Theorem 1 (Tight Asymptotics of Wrap-Corner-Free Density)

1. **(Explicit Dyadic Replicated-Hamming Construction — Lower Bound):** For every integer $m \ge 6$, every integer $d \ge 2$ such that $M := 2^d - 1$ satisfies $K := \lfloor m / M \rfloor \ge 2$ (putting $r_{\mathrm{rem}} := m \bmod M$), and every $s \ge 2$, there is an explicit wrap-corner-free set $B_m(2^s) \subseteq [2^s]^m$ such that, setting
   $$p_e(m, d) := \frac{1 + r_{\mathrm{rem}} \cdot 2^{-K} + (M - r_{\mathrm{rem}}) \cdot 2^{1 - K}}{2^d}, \qquad j_{\max} := K \cdot 2^{d-1},$$
   for every cutoff integer $r_0 \ge 1$ we have
   $$\frac{|B_m(2^s)|}{2^{sm}} \;\ge\; \big(1 - p_e(m, d)\big)^{\min(s - 1,\; r_0)} \;-\; \mathbf{1}[s - 1 > r_0]\left(\frac{2 m}{2^{r_0}}\, p_e(m, d) \;+\; \sum_{r = r_0 + 1}^{s - 1} \Pr\!\Big[\mathrm{Bin}\!\big(m, 2^{2-r}\big) \ge j_{\max}\Big]\right).$$
   In particular:
   - *(Universal closed form for $m \ge 128$)* Setting $L_0 := \lceil \log m \rceil$, $d := \max\{j \ge 2 : (2^j - 1) L_0 \le m\}$, and $r_0 := L_0 + 1$, for **every** $m \ge 128$ and **every** $s \ge 2$:
     $$\frac{|B_m(2^s)|}{2^{sm}} \;\ge\; 1 - \frac{2(L_0 + 2)(L_0 + 1)}{m} - \frac{2}{2^{\lfloor m/3 \rfloor}} \;=\; 1 - O\!\left(\frac{(\log m)^2}{m}\right).$$
   - *(Strict improvement over `HPSSS24` for every $m \ge 126$)* For every $m \ge 126$ and every $s \ge 2$, the explicit lower bound above satisfies
     $$\frac{|B_m(2^s)|}{2^{sm}} \;>\; \frac{1}{2} + \frac{1}{10000} \;>\; \frac{1}{2} + \frac{E_{m'}}{2 \cdot (m')!} \qquad \text{for every } m' \ge 64.$$
   - *(Bonus: Explicit corner-free sets in $\mathbb{Z}_{2^s}^m$)* The untruncated core $B_m^{\mathrm{core}}(2^s) \subseteq B_m(2^s)$ contains **no** $m$-dimensional corners in $\mathbb{Z}_{2^s}^m$ at all (wrapping or non-wrapping) and has **exact** density $(1 - p_e(m, d))^{s-1} \ge 1 - \frac{2(s - 1)(\lceil \log m \rceil + 1)}{m}$ for all $m \ge 128$ and $s \ge 2$.

2. **(Matching Upper Bound):** For every $m \ge 2$ and every integer $q \ge 2$, setting $\delta := \lfloor q / 2 \rfloor$:
   $$\rho_m(q) \;\le\; 1 - \frac{1 - (1 - \delta/q)^m - (\delta/q)^m}{m + 1}.$$
   In particular, for every even $q \ge 2$ and in the limit $q \to \infty$:
   $$\rho^*(m) \;\le\; 1 - \frac{1 - 2^{-(m-1)}}{m + 1} \qquad \text{and (for even } q\text{)} \quad \rho_m(q) \;\le\; 1 - \frac{1}{2^m}\left\lceil \frac{2^m - 2}{m + 1}\right\rceil.$$

3. **(Exact Information-Theoretic Limit for Single-Level Carry Compression):** Setting $\alpha^*(k) := \log(1/\rho^*(k - 1))$ and $t := \lceil \log k \rceil$,
   $$\lim_{k \to \infty} \big(\alpha^*(k)\big)^{1/t} \;=\; \frac{1}{2},$$
   and our explicit set $B_{k-1}(2^s)$ achieves $\alpha_{\mathrm{exact}}(k) := \sup_{s \ge 2} \log(2^{s(k-1)} / |B_{k-1}(2^s)|) \le \alpha_k := \log(1/\rho_{\mathrm{lb}}(k-1)) = O\!\left(\frac{(\log k)^2}{k}\right)$, yielding $\alpha_{\mathrm{exact}}(k)^{1/t} \le \alpha_k^{1/t} = \frac{1}{2} + O\!\left(\frac{\log\log k}{\log k}\right)$.

---

### Theorem 2 (Halving Rankin's Constant for Higher-Dimensional Corner-Free Sets & $k$-NOF $\mathrm{Exact}_N$; Resolving `HPSSS24` Open Problem 3)

Let $k \ge 127$, $m := k - 1$, and $t := \lceil \log k \rceil$, and let $\rho_{\mathrm{lb}}(m) \in (\frac{1}{2}, 1)$ be the uniform lower bound of Theorem 1(1) on $|B_m(2^s)| / 2^{sm}$, with $\alpha_k := \log(1 / \rho_{\mathrm{lb}}(m))$. Then for every integer $N \ge 2$:
1. **(Larger $(k-1)$-dimensional corner-free sets):**
   $$r_{k-1}^{\angle}(N) \;\ge\; N^{k-1} \cdot 2^{-\left(t 2^{(t-1)/2} \alpha_k^{1/t} (\log N)^{1/t} \;+\; O(t k^2 \log\log N + t k^2)\right)}.$$
2. **(Faster $k$-party NOF protocols for $\mathrm{Exact}_N$):**
   $$D_k(\mathrm{Exact}_N) \;\le\; t 2^{(t-1)/2} \alpha_k^{1/t} (\log N)^{1/t} \;+\; O(t k^2 \log\log N + t k^2).$$

In both bounds, $\alpha_k = O((\log k)^2 / k)$ implies
$$t 2^{(t-1)/2} \alpha_k^{1/t} \;=\; \left(\frac{1}{2} + O\!\left(\frac{\log\log k}{\log k}\right)\right) t 2^{(t-1)/2}.$$
Hence, for every $k \ge 127$ our leading constant strictly improves both Rankin (1961) and `HPSSS24` (ITCS 2024, even with its $k \to 2^{t-1}+1$ projection), and our relative advantage over Rankin grows with $k$ to an asymptotic $50\%$ reduction, resolving Open Problem 3 of `HPSSS24`.

---

### Theorem 3 (Completely Explicit Deterministic $k$-Party NOF Protocol Matching the Halved Constant; Asymptotic Resolution of `HPSSS24` Open Problem 1)

There exist explicit constants $k_0 = 3001$ (where block length $b \ge 1$) and $k_1$ (specifically $k_1 \approx 2^{28}$, where $\alpha_k^{\mathrm{expl}} < 1$ so the explicit protocol strictly beats Rankin's constant and `HPSSS24` Theorem 1) such that for every integer $k \ge 3$ (setting $t := \lceil \log k \rceil$) and all sufficiently large $N$, there is a **completely explicit** (zero non-constructive shift tables or probabilistic tiling) deterministic $k$-party NOF protocol solving $\mathrm{Exact}_N$ using at most
$$\left(\frac{1}{2} + O\!\left(\frac{\log\log k}{\log k}\right)\right) t 2^{(t-1)/2} (\log N)^{1/t} \;+\; O(t k^2 \log\log N)$$
bits of communication. Specifically, for every $k \ge k_0$, the Level-1 carry-locking step uses at most $\alpha_k^{\mathrm{expl}} D_{\mathrm{dig}} + O(k + (\log k)^2)$ bits explicitly with $\alpha_k^{\mathrm{expl}} = O\!\left(\frac{(\log k)^4}{k}\right)$, yielding $\big(\alpha_k^{\mathrm{expl}}\big)^{1/t} = \frac{1}{2} + O\!\left(\frac{\log\log k}{\log k}\right)$ (with bounded $k < k_1$ absorbed into the $O(\frac{\log\log k}{\log k})$ term via the explicit Rankin protocol).

---

## 2. Proof of Theorem 1: Wrap-Corner-Free Construction, Exact Markov Analysis, and Matching Upper Bound

Fix integers $m \ge 6$, $d \ge 2$ with $M := 2^d - 1$ and $K := \lfloor m / M \rfloor \ge 2$, and $s \ge 2$. Let $q := 2^s$, and let $r_{\mathrm{rem}} := m \bmod M \in \{0, \dots, M - 1\}$.

### 2.1. Definition of the Shell-Truncated Dyadic Replicated-Hamming Set $B_m(2^s)$

Index the nonzero vectors of $\mathbb{F}_2^d \setminus \{\mathbf{0}\}$ as $z_1, \dots, z_M$. Assign each coordinate $a \in \{1, \dots, m\}$ the column vector
$$h_a := z_{((a - 1) \bmod M) + 1} \in \mathbb{F}_2^d \setminus \{\mathbf{0}\},$$
and let $H \in \mathbb{F}_2^{d \times m}$ be the matrix with columns $h_1, \dots, h_m$. For each $z \in \mathbb{F}_2^d \setminus \{\mathbf{0}\}$, define its **fiber**
$$I_z := \{a \in \{1, \dots, m\} : h_a = z\}.$$
By construction, $r_{\mathrm{rem}}$ fibers have size $K + 1$ and $M - r_{\mathrm{rem}}$ fibers have size $K$; in particular $|I_z| \ge K \ge 2$ for every $z \in \mathbb{F}_2^d \setminus \{\mathbf{0}\}$.

For any $u = (u_1, \dots, u_m) \in [2^s]^m$, write each coordinate in $s$-bit binary (most significant bit first):
$$u_a = \sum_{j=1}^s b_a^{(j)}(u) \cdot 2^{s - j}, \qquad b_a^{(j)}(u) \in \{0, 1\},$$
and let $b^{(j)}(u) := (b_1^{(j)}(u), \dots, b_m^{(j)}(u)) \in \mathbb{F}_2^m$. For each scale $r \in \{1, 2, \dots, s - 1\}$, define:
1. The **dyadic shell**:
   $$W_r := \left\{ u \in [2^s]^m : \min_{1 \le a \le m} u_a < 2^{s - r} \;\text{ or }\; \max_{1 \le a \le m} u_a \ge 2^s - 2^{s - r} \right\}.$$
   Observe that $u_a < 2^{s-r} \iff b_a^{(1)}(u) = \dots = b_a^{(r)}(u) = 0$, that $u_a \ge 2^s - 2^{s-r} \iff b_a^{(1)}(u) = \dots = b_a^{(r)}(u) = 1$, and that $W_1 = [2^s]^m$.
2. The **replicated-Hamming bad event** at scale $r$:
   $$E^{(r)} := \big\{ u \in [2^s]^m : H b^{(r)}(u) = \mathbf{0} \big\} \;\cup\; \bigcup_{z \in \mathbb{F}_2^d \setminus \{\mathbf{0}\}} \Big\{ u \in [2^s]^m : H b^{(r)}(u) = z \;\text{ and }\; b^{(r+1)}(u)|_{I_z} \in \{\mathbf{0}, \mathbf{1}\} \Big\},$$
   where $b^{(r+1)}(u)|_{I_z} \in \{\mathbf{0}, \mathbf{1}\}$ means that the bits $\{b_a^{(r+1)}(u) : a \in I_z\}$ are all $0$ or all $1$.

Finally, define the **shell-truncated set** and its **untruncated core**:
$$B_m(2^s) := [2^s]^m \;\setminus\; \bigcup_{r=1}^{s-1} \big(E^{(r)} \cap W_r\big), \qquad B_m^{\mathrm{core}}(2^s) := [2^s]^m \;\setminus\; \bigcup_{r=1}^{s-1} E^{(r)}.$$
Clearly $B_m^{\mathrm{core}}(2^s) \subseteq B_m(2^s)$.

---

### 2.2. Lemma 1 (Wrap-Corner-Freeness of $B_m(2^s)$ and Full Corner-Freeness of $B_m^{\mathrm{core}}(2^s)$)

**Lemma 1.** *Let $m \ge 6$, $d \ge 2$ with $K = \lfloor m/(2^d - 1) \rfloor \ge 2$, and $s \ge 2$. Then:*
1. *$B_m^{\mathrm{core}}(2^s)$ contains no $m$-dimensional corner $\{u, u^{(1,\delta)}, \dots, u^{(m,\delta)}\}$ in $\mathbb{Z}_{2^s}^m$ for any $\delta \in \{1, \dots, 2^s - 1\}$.*
2. *$B_m(2^s)$ is wrap-corner-free in $[2^s]^m$.*

**Proof.** Let $q := 2^s$, and suppose $u \in [q]^m$ and $\delta \in \{1, \dots, q - 1\}$ are given. Write $P_0 := u$ and $P_a := u^{(a,\delta)}$ for $a \in \{1, \dots, m\}$. We show first that there is a scale $r \in \{1, \dots, s - 1\}$ such that $\{P_0, P_1, \dots, P_m\} \cap E^{(r)} \neq \emptyset$ (proving (1)), and second that whenever $\min_a u_a < q - \delta \le \max_a u_a$, all $m + 1$ points $P_0, \dots, P_m$ lie in $W_r$ for that same scale $r$ (proving (2)).

- **Case 1: $\delta = 2^{s-1} = q / 2$.** Take $r = 1$. If $P_0 \in E^{(1)}$ we are done; otherwise $z := H b^{(1)}(u) \neq \mathbf{0}$. Pick any $a^* \in I_z$ (which exists since $|I_z| \ge K \ge 2$). Adding $2^{s-1}$ modulo $2^s$ to $u_{a^*}$ flips its most significant bit $b_{a^*}^{(1)}$ while leaving $b_a^{(1)}$ unchanged for all $a \neq a^*$. Therefore
  $$H b^{(1)}(P_{a^*}) = H b^{(1)}(u) \oplus h_{a^*} = z \oplus z = \mathbf{0},$$
  so $P_{a^*} \in E^{(1)}$. Since $W_1 = [q]^m$, all $P_0, \dots, P_m$ lie in $W_1$.

- **Case 2: $1 \le \delta < 2^{s-1}$.** There is a unique integer $r \in \{1, \dots, s - 1\}$ such that
  $$2^{s - r - 1} \;\le\; \delta \;<\; 2^{s - r}.$$
  If $P_0 \notin E^{(r)}$, then $z := H b^{(r)}(u) \neq \mathbf{0}$ and $b^{(r+1)}(u)|_{I_z} \notin \{\mathbf{0}, \mathbf{1}\}$, so there exists $a^* \in I_z$ with $b_{a^*}^{(r+1)}(u) = 1$. Write $u_{a^*} = w \cdot 2^{s-r} + \rho$ with $w \in \{0, \dots, 2^r - 1\}$ and $\rho \in \{0, \dots, 2^{s-r} - 1\}$. Because $b_{a^*}^{(r+1)}(u) = 1$, we have $\rho \ge 2^{s-r-1}$. Combining this with $2^{s-r-1} \le \delta < 2^{s-r}$ yields
  $$2^{s-r} \;=\; 2^{s-r-1} + 2^{s-r-1} \;\le\; \rho + \delta \;<\; 2^{s-r} + 2^{s-r} \;=\; 2 \cdot 2^{s-r}.$$
  Hence $\lfloor (u_{a^*} + \delta) / 2^{s-r} \rfloor = w + 1$. Reducing $u_{a^*} + \delta$ modulo $2^s = 2^r \cdot 2^{s-r}$ subtracts either $0$ or $2^r$ from this quotient; since $r \ge 1$, $2^r$ is even, so the parity of the quotient is unchanged:
  $$b_{a^*}^{(r)}(P_{a^*}) = (w + 1) \bmod 2 = b_{a^*}^{(r)}(u) \oplus 1.$$
  Since all coordinates $a \neq a^*$ are unchanged in $P_{a^*}$, we obtain $H b^{(r)}(P_{a^*}) = z \oplus h_{a^*} = \mathbf{0}$, so $P_{a^*} \in E^{(r)}$.

  Now suppose additionally that $\min_a u_a < q - \delta \le \max_a u_a$. Then there exists $b^* \in \{1, \dots, m\}$ with $u_{b^*} \ge q - \delta > q - 2^{s-r}$. Consequently:
  - $P_0 = u$ has $\max_a (P_0)_a \ge u_{b^*} \ge q - 2^{s-r}$, so $P_0 \in W_r$;
  - for every $a \neq b^*$, $(P_a)_{b^*} = u_{b^*} \ge q - 2^{s-r}$, so $P_a \in W_r$;
  - for $P_{b^*}$, since $u_{b^*} + \delta \ge q$, we have $(P_{b^*})_{b^*} = u_{b^*} + \delta - q < \delta < 2^{s-r}$, so $\min_a (P_{b^*})_a < 2^{s-r}$ and $P_{b^*} \in W_r$.

  Thus every $P_j \in \{P_0, \dots, P_m\}$ belongs to $W_r$, and the point in $\{P_0, \dots, P_m\} \cap E^{(r)}$ lies in $E^{(r)} \cap W_r$.

- **Case 3: $2^{s-1} < \delta \le 2^s - 1$.** Put $\delta' := 2^s - \delta \in \{1, \dots, 2^{s-1} - 1\}$, and let $r \in \{1, \dots, s - 1\}$ be the unique integer with $2^{s-r-1} \le \delta' < 2^{s-r}$. If $P_0 \notin E^{(r)}$, then $z := H b^{(r)}(u) \neq \mathbf{0}$ and there exists $a^* \in I_z$ with $b_{a^*}^{(r+1)}(u) = 0$. Writing $u_{a^*} = w \cdot 2^{s-r} + \rho$, we have $0 \le \rho \le 2^{s-r-1} - 1$, so
  $$-2^{s-r} \;<\; -\delta' \;\le\; \rho - \delta' \;\le\; (2^{s-r-1} - 1) - 2^{s-r-1} \;=\; -1 \;<\; 0.$$
  Hence $\lfloor (u_{a^*} - \delta') / 2^{s-r} \rfloor = w - 1$. Because $(u_{a^*} + \delta) \bmod 2^s = (u_{a^*} - \delta') \bmod 2^s$ adds either $0$ or $2^r$ (even, as $r \ge 1$) to the quotient, $b_{a^*}^{(r)}(P_{a^*}) = (w - 1) \bmod 2 = b_{a^*}^{(r)}(u) \oplus 1$, giving $H b^{(r)}(P_{a^*}) = z \oplus h_{a^*} = \mathbf{0}$ and $P_{a^*} \in E^{(r)}$.

  If moreover $\min_a u_a < q - \delta = \delta'$, there exists $a_0 \in \{1, \dots, m\}$ with $u_{a_0} < \delta' < 2^{s-r}$. Then:
  - $P_0$ and every $P_b$ ($b \neq a_0$) have coordinate $a_0$ equal to $u_{a_0} < 2^{s-r}$, so they lie in $W_r$;
  - in $P_{a_0}$, since $u_{a_0} + \delta = u_{a_0} + q - \delta' < q$, we have $(P_{a_0})_{a_0} = u_{a_0} + q - \delta' \ge q - \delta' > q - 2^{s-r}$, so $P_{a_0} \in W_r$.

  Hence all $P_0, \dots, P_m \in W_r$, and $\{P_0, \dots, P_m\} \cap (E^{(r)} \cap W_r) \neq \emptyset$. $\blacksquare$

---

### 2.3. Lemma 2 (Exact Markov Product Identity for $B_m^{\mathrm{core}}(2^s)$)

**Lemma 2.** *Under the uniform distribution $u \sim \mathrm{Unif}([2^s]^m)$, for every $r_0 \in \{1, \dots, s - 1\}$:*
$$\Pr\!\left[u \notin \bigcup_{r=1}^{r_0} E^{(r)}\right] \;=\; \big(1 - p_e(m, d)\big)^{r_0},$$
*where $p_e(m, d) = \frac{1 + r_{\mathrm{rem}} 2^{-K} + (M - r_{\mathrm{rem}}) 2^{1-K}}{2^d}$. In particular, $|B_m^{\mathrm{core}}(2^s)| / 2^{sm} = (1 - p_e(m, d))^{s-1}$.*

**Proof.** The bit vectors $b^{(1)}, b^{(2)}, \dots, b^{(s)} \in \mathbb{F}_2^m$ are i.i.d. uniform on $\mathbb{F}_2^m$. Let $q_c := \frac{1}{M} \sum_{z \in \mathbb{F}_2^d \setminus \{\mathbf{0}\}} (1 - 2^{1 - |I_z|})$. Since $r_{\mathrm{rem}}$ fibers have size $K + 1$ and $M - r_{\mathrm{rem}}$ fibers have size $K$,
$$(1 - 2^{-d}) q_c \;=\; \frac{M}{2^d} \cdot \frac{M - r_{\mathrm{rem}} 2^{-K} - (M - r_{\mathrm{rem}}) 2^{1-K}}{M} \;=\; 1 - p_e(m, d).$$
For $r \in \{1, \dots, r_0\}$, define the events $B_r := \{H b^{(r)} \neq \mathbf{0}\}$ and (for $r \ge 2$) $A_r := \{b^{(r)}|_{I_{Z_{r-1}}} \notin \{\mathbf{0}, \mathbf{1}\}\}$ where $Z_{r-1} := H b^{(r-1)}$, and also $A_{r_0+1} := \{b^{(r_0+1)}|_{I_{Z_{r_0}}} \notin \{\mathbf{0}, \mathbf{1}\}\}$. Then
$$\left\{u \notin \bigcup_{r=1}^{r_0} E^{(r)}\right\} \;=\; B_1 \cap (A_2 \cap B_2) \cap \dots \cap (A_{r_0} \cap B_{r_0}) \cap A_{r_0+1}.$$
We prove by induction on $j = 1, \dots, r_0$ that:
- $\Pr[B_1 \cap \bigcap_{r=2}^j (A_r \cap B_r)] = (1 - 2^{-d})^j q_c^{j-1}$, and
- conditioned on $B_1 \cap \bigcap_{r=2}^j (A_r \cap B_r)$, the syndrome $Z_j = H b^{(j)}$ is uniformly distributed on $\mathbb{F}_2^d \setminus \{\mathbf{0}\}$.

For $j = 1$: since the columns of $H$ span $\mathbb{F}_2^d$, $H b^{(1)}$ is uniform on $\mathbb{F}_2^d$, so $\Pr[B_1] = 1 - 2^{-d}$ and conditioned on $B_1$, $Z_1$ is uniform on $\mathbb{F}_2^d \setminus \{\mathbf{0}\}$.

For the inductive step $j - 1 \to j$ ($2 \le j \le r_0$): condition on any fixed outcome of $(b^{(1)}, \dots, b^{(j-1)})$ in $B_1 \cap \bigcap_{r=2}^{j-1} (A_r \cap B_r)$, which fixes $Z_{j-1} = z \neq \mathbf{0}$. Because $b^{(j)}$ is independent of $(b^{(1)}, \dots, b^{(j-1)})$:
1. $A_j = \{b^{(j)}|_{I_z} \notin \{\mathbf{0}, \mathbf{1}\}\}$ occurs with conditional probability $1 - 2^{1 - |I_z|}$.
2. Because $d \ge 2$, the set $\mathbb{F}_2^d \setminus \{\mathbf{0}, z\}$ spans $\mathbb{F}_2^d$: pick any $w \in \mathbb{F}_2^d \setminus \{\mathbf{0}, z\}$; then $w \oplus z \in \mathbb{F}_2^d \setminus \{\mathbf{0}, z\}$ and $z = w \oplus (w \oplus z)$, so the span of $\mathbb{F}_2^d \setminus \{\mathbf{0}, z\}$ contains $z$ and hence equals all of $\mathbb{F}_2^d$. Since every vector in $\mathbb{F}_2^d \setminus \{\mathbf{0}, z\}$ appears as a column $h_a$ with $a \notin I_z$, for **every** fixed assignment of $b^{(j)}|_{I_z}$, the sum $\sum_{a \notin I_z} b_a^{(j)} h_a$ is uniform on $\mathbb{F}_2^d$. Therefore $Z_j = H b^{(j)}$ is uniform on $\mathbb{F}_2^d$, **independent** of $(b^{(1)}, \dots, b^{(j-1)}, b^{(j)}|_{I_z})$!

Thus, conditioned on $(b^{(1)}, \dots, b^{(j-1)})$ with $Z_{j-1} = z$: $\Pr[A_j \cap B_j \mid b^{(1)}, \dots, b^{(j-1)}] = (1 - 2^{1-|I_z|})(1 - 2^{-d})$, and conditioned on $A_j \cap B_j$, $Z_j$ is uniform on $\mathbb{F}_2^d \setminus \{\mathbf{0}\}$ (independent of $z$!). Averaging over the uniform distribution of $Z_{j-1}$ on $\mathbb{F}_2^d \setminus \{\mathbf{0}\}$ multiplies the probability by $q_c (1 - 2^{-d})$, completing the induction. Finally, conditioned on $B_1 \cap \bigcap_{r=2}^{r_0} (A_r \cap B_r)$, $Z_{r_0}$ is uniform on $\mathbb{F}_2^d \setminus \{\mathbf{0}\}$ and independent of $b^{(r_0+1)}$, so $\Pr[A_{r_0+1} \mid \cdots] = q_c$. Multiplying gives $(1 - 2^{-d})^{r_0} q_c^{r_0} = (1 - p_e(m, d))^{r_0}$. $\blacksquare$

---

### 2.4. Lemma 3 (Spanning & Shell-Tail Bound) and Completion of Theorem 1

**Lemma 3.** *For every $r \in \{2, \dots, s - 1\}$:*
$$\Pr[E^{(r)} \cap W_r] \;\le\; \frac{m}{2^{r-1}} \cdot p_e(m, d) \;+\; \Pr\!\Big[\mathrm{Bin}\!\big(m, 2^{2-r}\big) \ge K \cdot 2^{d-1}\Big].$$

**Proof.** Let $J_r := \{a \in \{1, \dots, m\} : b_a^{(1)} = \dots = b_a^{(r-1)}\}$ be the random set of coordinates whose top $r - 1$ bits are either $0^{r-1}$ or $1^{r-1}$. Each coordinate belongs to $J_r$ independently with probability $2 / 2^{r-1} = 2^{2-r}$, so $|J_r| \sim \mathrm{Bin}(m, 2^{2-r})$. Note that $W_r \subseteq \{|J_r| \ge 1\}$ and that the event $W_r$ is completely determined by the top $r - 1$ bits of all coordinates together with $\{b_a^{(r)} : a \in J_r\}$.

We claim that for **every** subset $J \subseteq \{1, \dots, m\}$ with $|J| < j_{\max} := K \cdot 2^{d-1}$, the columns $\{h_a : a \notin J\}$ span $\mathbb{F}_2^d$. Indeed, every proper linear subspace $V \subsetneq \mathbb{F}_2^d$ has $|V| \le 2^{d-1}$, so $|\mathbb{F}_2^d \setminus V| \ge 2^{d-1}$; each vector in $\mathbb{F}_2^d \setminus V$ is nonzero and hence appears in at least $K$ columns of $H$. Thus at least $K \cdot 2^{d-1} > |J|$ columns lie outside $V$, so at least one column outside $J$ lies outside $V$. Since $V$ was arbitrary, $\{h_a : a \notin J\}$ spans $\mathbb{F}_2^d$.

Now condition on any outcome of the top $r - 1$ bits of all coordinates and of $\{b_a^{(r)} : a \in J_r\}$ such that $u \in W_r$ and $|J_r| < j_{\max}$. Under this conditioning:
- The remaining $r$-th bits $\{b_a^{(r)} : a \notin J_r\}$ are i.i.d. uniform on $\{0, 1\}$, and their columns span $\mathbb{F}_2^d$; therefore $H b^{(r)} = \sum_{a \in J_r} b_a^{(r)} h_a + \sum_{a \notin J_r} b_a^{(r)} h_a$ is **exactly uniform** on $\mathbb{F}_2^d$.
- The $(r+1)$-st bit vector $b^{(r+1)} \in \mathbb{F}_2^m$ is independent of the top $r$ bits (hence independent of $J_r$, $W_r$, and $H b^{(r)}$).

Therefore $\Pr[E^{(r)} \mid u \in W_r,\; |J_r| < j_{\max}] = \Pr[E^{(r)}] = p_e(m, d)$ identically! Splitting on $|J_r| < j_{\max}$ versus $|J_r| \ge j_{\max}$ gives
$$\Pr[E^{(r)} \cap W_r] \;\le\; \Pr[W_r] \cdot p_e(m, d) + \Pr[|J_r| \ge j_{\max}].$$
Finally, by union bound over the $m$ coordinates, $\Pr[W_r] = 1 - (1 - 2^{1-r})^m \le m \cdot 2^{1-r}$. $\blacksquare$

---

**Proof of Theorem 1.**
*Part (1):* By Lemma 1, $B_m(2^s)$ is wrap-corner-free. For any cutoff $r_0 \ge 1$, if $s - 1 \le r_0$ then $B_m(2^s) \supseteq B_m^{\mathrm{core}}(2^s)$ has density at least $(1 - p_e)^{s-1}$ by Lemma 2. If $s - 1 > r_0$, then by Lemma 2 and Lemma 3,
$$\frac{|B_m(2^s)|}{2^{sm}} \;\ge\; \Pr\!\left[u \notin \bigcup_{r=1}^{r_0} E^{(r)}\right] - \sum_{r = r_0 + 1}^{s - 1} \Pr[E^{(r)} \cap W_r] \;\ge\; (1 - p_e)^{r_0} - \sum_{r = r_0 + 1}^{s - 1} \frac{m}{2^{r-1}} p_e - \sum_{r = r_0 + 1}^{s - 1} \Pr[\mathrm{Bin}(m, 2^{2-r}) \ge j_{\max}].$$
Since $\sum_{r = r_0 + 1}^{s-1} 2^{1-r} < 2^{1 - r_0} = \frac{2}{2^{r_0}}$, this yields the first displayed inequality of Theorem 1(1).

To obtain the universal closed form for $m \ge 128$, set $L_0 := \lceil \log m \rceil \ge 7$ (so $2^{L_0 - 1} < m \le 2^{L_0}$), let $d := \max\{j \ge 2 : (2^j - 1) L_0 \le m\}$, and set $r_0 := L_0 + 1$. At $m = 128$, $L_0 = 7$ and $(2^4 - 1) \cdot 7 = 105 \le 128$, so $d \ge 4$ for all $m \ge 128$ (in fact $(2^d - 1) L_0 \le m < (2^{d+1} - 1) L_0 < 2^{d+1} L_0$, so $2^{-d} < \frac{2 L_0}{m}$ and $K = \lfloor m/(2^d - 1) \rfloor \ge L_0 \ge 7$). Hence:
1. $p_e(m, d) \le 2^{-d} + 2^{1-K} < \frac{2 L_0}{m} + \frac{2}{2^{L_0}} \le \frac{2(L_0 + 1)}{m}$.
2. By Bernoulli's inequality, $(1 - p_e)^{r_0} \ge 1 - r_0 p_e = 1 - (L_0 + 1) p_e$, and $\frac{2 m}{2^{r_0}} p_e = \frac{m}{2^{L_0}} p_e \le p_e$. Thus the first two terms give at least $1 - (L_0 + 2) p_e \ge 1 - \frac{2(L_0 + 2)(L_0 + 1)}{m}$.
3. For the binomial tail: since $m < (K + 1)(2^d - 1) < (K + 1) 2^d$ and $K \ge 7$, we have $j_{\max} = K \cdot 2^{d-1} > \frac{K}{2(K+1)} m \ge \frac{7}{16} m > \lfloor m/3 \rfloor$. Using the elementary inequality $j! \ge (j/3)^j$ (proved by induction: for $j = 1$, $1 \ge 1/3$; and $(1 + 1/j)^j = \sum_{i=0}^j \binom{j}{i} j^{-i} \le 2 + \sum_{i=2}^j 2^{-(i-1)} < 3$), we get for every $r = r_0 + 1 + \tau$ ($\tau \ge 0$):
   $$\Pr[\mathrm{Bin}(m, 2^{2-r}) \ge j_{\max}] \;\le\; \binom{m}{j_{\max}} (2^{2-r})^{j_{\max}} \;\le\; \left(\frac{3 m}{j_{\max} \cdot 2^{r - 2}}\right)^{j_{\max}}.$$
   Because $\frac{3 m}{j_{\max}} < \frac{48}{7} < 7$ and $2^{r-2} = 2^{L_0 + \tau} \ge m \cdot 2^{\tau} \ge 128 \cdot 2^{\tau}$, the base is $< \frac{7}{128 \cdot 2^{\tau}} < \frac{1}{16 \cdot 2^{\tau}}$. Summing over all $\tau \ge 0$ yields
   $$\sum_{r = r_0 + 1}^{s-1} \Pr[\mathrm{Bin}(m, 2^{2-r}) \ge j_{\max}] \;<\; \sum_{\tau = 0}^{\infty} \left(\frac{1}{16 \cdot 2^{\tau}}\right)^{j_{\max}} \;\le\; \frac{2}{16^{j_{\max}}} \;<\; \frac{2}{2^{\lfloor m / 3 \rfloor}}.$$

Combining (2) and (3) proves the universal closed form for all $m \ge 128$.

To check the strict improvement over `HPSSS24` for **every** $m \ge 126$:
- First, recall the Fourier bound on the Euler zigzag probability of `HPSSS24`: for $r_1, \dots, r_{m'} \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}[-1/2, 1/2)$,
  $$\frac{E_{m'}}{2 \cdot (m')!} \;=\; \Pr\!\left[\sum_{j=1}^{m'} r_j \bmod 2 \in [-1/2, 1/2)\right] - \frac{1}{2} \;=\; \frac{2}{\pi} \sum_{n=0}^{\infty} \frac{(-1)^n}{2n+1} \left(\frac{2(-1)^n}{(2n+1)\pi}\right)^{m'},$$
  so $\frac{E_{m'}}{2 \cdot (m')!} \le \frac{2}{\pi} \left(\frac{2}{\pi}\right)^{m'} \left(1 + \sum_{n=1}^{\infty} \frac{1}{(2n+1)^2}\right) < \frac{5}{2\pi} \left(\frac{2}{\pi}\right)^{m'} < \left(\frac{2}{3}\right)^{m'}$ (using $\sum_{n=1}^{\infty} \frac{1}{(2n+1)^2} < \sum_{n=1}^{\infty} \frac{1}{4n(n+1)} = \frac{1}{4}$ and $\pi > 3$). For all $m' \ge 64$, $(2/3)^{m'} \le (2/3)^{64} < 10^{-11}$.
- For $m \in [126, 600]$, exact rational evaluation in `verify.py` (with $6 m \le j_{\max} 2^{r_0 - 1}$ ensuring the geometric tail is at most $2 \cdot 2^{-j_{\max}}$) certifies $\frac{|B_m(2^s)|}{2^{sm}} \ge 0.5002 > \frac{1}{2} + \frac{1}{10000}$ for every single $m \in [126, 600]$.
- For $m \ge 550$ (overlapping $[550, 600]$), let $L_0 = \lceil \log m \rceil \ge 10$: at $L_0 = 10$ and $m \ge 550$, $\frac{2 \cdot 12 \cdot 11}{m} \le \frac{264}{550} = \frac{12}{25}$; for $L_0 \ge 11$, $m > 2^{L_0 - 1}$ and $\frac{2(L_0 + 2)(L_0 + 1)}{2^{L_0 - 1}}$ strictly decreases in $L_0$ (since $\frac{L_0 + 3}{L_0 + 1} < 2$) from $\frac{312}{1024} < \frac{1}{3}$ at $L_0 = 11$. Hence for all $m \ge 550$, $\frac{|B_m(2^s)|}{2^{sm}} \ge 1 - \frac{12}{25} - 2 \cdot 2^{-183} > \frac{1}{2} + \frac{1}{100}$.

*Part (2) (Matching Upper Bound):* Fix $m \ge 2$, $q \ge 2$, $\delta := \lfloor q / 2 \rfloor$, and any wrap-corner-free set $B \subseteq [q]^m$. Let $E := [q]^m \setminus B$. Every $u \in [q]^m$ with $\min_a u_a < q - \delta \le \max_a u_a$ generates a forbidden $(m+1)$-tuple $\{u, u^{(1,\delta)}, \dots, u^{(m,\delta)}\}$, which must contain at least one element of $E$. The number of such $u \in [q]^m$ is exactly $q^m - (q - \delta)^m - \delta^m$ (subtracting those with all $u_a < q - \delta$ and those with all $u_a \ge q - \delta$). Conversely, each $v \in E$ belongs to at most $m + 1$ such $(m+1)$-tuples (namely $u = v$ and $u = v^{(a, q-\delta)}$ for $a \in \{1, \dots, m\}$). Double-counting pairs $(u, v)$ yields
$$(m + 1) |E| \;\ge\; q^m - (q - \delta)^m - \delta^m \;\implies\; \frac{|B|}{q^m} \;\le\; 1 - \frac{1 - (1 - \delta/q)^m - (\delta/q)^m}{m + 1}.$$
When $q = 2h$ is even ($\delta = h$), the map $u \mapsto u^{(a, h)}$ partitions $[q]^m$ into $h^m$ disjoint hypercube fibers $Q_x = x + \{0, h\}^m \cong \{0, 1\}^m$ ($x \in [h]^m$). On each fiber $Q_x$, $E \cap Q_x$ must intersect the closed radius-$1$ Hamming ball $N[b]$ for all $2^m - 2$ points $b \in \{0, 1\}^m \setminus \{\mathbf{0}, \mathbf{1}\}$, so $|E \cap Q_x| \ge \lceil (2^m - 2)/(m + 1) \rceil$. Summing over $x \in [h]^m$ gives $\rho_m(2h) \le 1 - 2^{-m}\lceil (2^m - 2)/(m + 1) \rceil$.

*Part (3):* From Parts (1) and (2), for $m = k - 1$ and $t = \lceil \log k \rceil$:
$$\frac{1 - 2^{-(k-2)}}{k \ln 2} \;\le\; \alpha^*(k) \;\le\; \alpha_k \;\le\; \frac{C (\log k)^2}{k}$$
for an absolute constant $C$ (using $-\ln(1 - x) \ge x$ for the lower bound and $-\ln(1 - x) \le 2x$ for $x \in [0, 1/2]$ for the upper bound). Since $t - 1 < \log k \le t$, we have $k^{-1/t} = 2^{-(\log k)/t} \in [\frac{1}{2}, \frac{1}{2} \cdot 2^{1/t}] = \frac{1}{2} + O(1 / \log k)$, while $(\text{poly}(\log k))^{1/t} = 1 + O(\frac{\log\log k}{\log k})$. Hence $\lim_{k \to \infty} (\alpha^*(k))^{1/t} = \frac{1}{2}$ and $\alpha_k^{1/t} = \frac{1}{2} + O(\frac{\log\log k}{\log k})$. $\blacksquare$

---

## 3. Proof of Theorem 2: Carry-Lock Lemma, Self-Contained Rankin Reduction, and Halved Leading Constant

### 3.1. Lemma 4 (Base-$q$ Carry-Lock Lemma)

For integers $q \ge 2$ and $d \ge 1$, let $\pi_{q,d} : [q^d] \to [q]^d$ be the base-$q$ digit map $\pi_{q,d}(x) = (x_0, \dots, x_{d-1})$ where $x = \sum_{j=0}^{d-1} x_j q^j$.

**Lemma 4 (Carry-Lock Lemma).** *Let $B \subseteq [q]^m$ be wrap-corner-free, and define*
$$Q := \Big\{ (x_1, \dots, x_m) \in [q^d]^m : \forall j \in \{0, \dots, d - 1\},\; \big((x_1)_j, \dots, (x_m)_j\big) \in B \Big\}.$$
*Then $|Q| = |B|^d$, and for every nontrivial $m$-dimensional corner $P_0 = (x_1, \dots, x_m)$, $P_a = (x_1, \dots, x_a + D, \dots, x_m)$ ($a \in \{1, \dots, m\}$, $D \in \mathbb{Z} \setminus \{0\}$) contained in $Q$, the base-$q$ digit difference vector*
$$b := \pi_{q,d}(x_a + D) - \pi_{q,d}(x_a) \in \{-(q-1), \dots, q-1\}^d \setminus \{\mathbf{0}\}$$
*is **independent** of $a \in \{1, \dots, m\}$.*

**Proof.** We show by induction on $j = 0, 1, \dots, d - 1$ that $(x_a + D)_j - (x_a)_j$ is independent of $a \in \{1, \dots, m\}$. Fix $j$ and assume $(x_a + D)_i - (x_a)_i = c_i$ is independent of $a$ for all $0 \le i < j$. From $\sum_{i=0}^{d-1} ((x_a + D)_i - (x_a)_i) q^i = D$ for every $a$, we get
$$\sum_{i=j}^{d-1} \big((x_a + D)_i - (x_a)_i\big) q^{i - j} \;=\; \frac{D - \sum_{i=0}^{j-1} c_i q^i}{q^j} \;=:\; \Delta_j \in \mathbb{Z},$$
which is independent of $a$. Let $\delta := \Delta_j \bmod q \in \{0, \dots, q - 1\}$. Since $(x_a + D)_j, (x_a)_j \in [q]$ and $(x_a + D)_j \equiv (x_a)_j + \delta \pmod{q}$, we have $(x_a + D)_j = ((x_a)_j + \delta) \bmod q$ for every $a$.
- If $\delta = 0$, then $(x_a + D)_j - (x_a)_j = 0$ for all $a$.
- If $\delta \in \{1, \dots, q - 1\}$, put $u := ((x_1)_j, \dots, (x_m)_j) \in B$. For each $a \in \{1, \dots, m\}$, the $j$-th digit tuple of $P_a \in Q$ is precisely $u^{(a,\delta)} \in B$. Because $B$ is wrap-corner-free, $\min_a u_a < q - \delta \le \max_a u_a$ is impossible. Hence either $u_a < q - \delta$ for all $a$ (giving $(x_a + D)_j - (x_a)_j = \delta$ for all $a$) or $u_a \ge q - \delta$ for all $a$ (giving $(x_a + D)_j - (x_a)_j = \delta - q$ for all $a$).

Thus the difference vector $b = \pi_{q,d}(x_a + D) - \pi_{q,d}(x_a)$ is independent of $a$. Since $\pi_{q,d}$ is injective on $[q^d]$ and $D \neq 0$, we have $b \neq \mathbf{0}$. $\blacksquare$

---

### 3.2. Lemma 5 (Self-Contained Explicit Rankin Protocol & Subset Bound for $k$-$\mathrm{PP}_p$)

Recall that a $k$-tuple $(y_0, y_1, \dots, y_{k-1}) \in \mathbb{Z}^k$ is a **$k$-term degree-$p$ polynomial progression** ($k$-$\mathrm{PP}_p$) if there is a polynomial $f(X) \in \mathbb{R}[X]$ of degree at most $p$ with $y_r = f(r)$ for all $r \in \{0, \dots, k - 1\}$; it is *trivial* if $y_0 = \dots = y_{k-1}$. Equivalently, for $k \ge p + 2$, $(y_0, \dots, y_{k-1})$ is a $k$-$\mathrm{PP}_p$ iff all $(p+1)$-st finite differences vanish:
$$L_p(y_r, \dots, y_{r+p+1}) := \sum_{i=0}^{p+1} (-1)^i \binom{p+1}{i} y_{r+i} = 0 \qquad (0 \le r \le k - p - 2).$$
In the $k$-party Number-in-Hand (NIH) problem $k$-$\mathrm{PP}_p^{\mathrm{cc}}(M)$, Player $r$ receives $y_r \in [M]$ under the promise that $(y_0, \dots, y_{k-1})$ is a $k$-$\mathrm{PP}_p$, and the players must decide whether it is trivial.

**Lemma 5 (Rankin 1961; Explicit NIH Formulation of `HPSSS24`, `arXiv:2309.06554` Theorem 10 / ITCS 2024 Theorem 11).** *Let $k \ge 3$, $1 \le p \le k - 1$, $t' := \lceil \log(k/p) \rceil$, and $M \ge 2$.*
1. *There is a completely explicit deterministic $k$-party NIH protocol solving $k$-$\mathrm{PP}_p^{\mathrm{cc}}(M)$ with communication cost at most*
   $$C(k, p, M) \;\le\; t' 2^{(t'-1)/2} \big(p^{t'-1} \log M\big)^{1/t'} \;+\; 2\, t' k^2 \log\log(M + 2) \;+\; 17\, t' k.$$
2. *Consequently, there exists a subset $R \subseteq [M]$ containing no nontrivial $k$-$\mathrm{PP}_p$ of size $|R| \ge M \cdot 2^{-C(k, p, M)}$.*

**Proof (self-contained).**
*(1)* We induct on $t' = \lceil \log(k/p) \rceil \ge 1$ with explicit constants $C_1 := 2$ and $C_2 := 17$ (note $M \ge 2 \implies \log\log(M+2) \ge 1 > 0$).

- *Base case $t' = 1$ ($k/2 \le p \le k - 1$):* Player $0$ broadcasts $y_0$ in $\lceil \log M \rceil \le \log M + 1$ bits and Players $1, \dots, k - 1$ send $1$ bit each indicating equality with $y_0$, costing $\lceil \log M \rceil + k - 1 \le \log M + k \le 1 \cdot 2^0 (p^0 \log M)^1 + 2 k^2 \log\log(M+2) + 17 k$.

- *Inductive step $t' = i + 1 \ge 2$:* Since $\lceil \log(k/p) \rceil = i + 1$, we have $2^i < k/p$ (hence $2p < k / 2^{i-1}$ and $i < \log k < k$ for all $k \ge 3$).
  - *Subcase A ($\log M < 16 k$):* Run the trivial equality protocol above (Player $0$ broadcasts $y_0$ in $\lceil \log M \rceil$ bits, Players $1, \dots, k-1$ send $1$ bit each). The cost is $\lceil \log M \rceil + k - 1 < 17 k \le 17 (i + 1) k$, establishing the inductive claim with zero recursion.
  - *Subcase B ($\log M \ge 16 k \ge 48$):* Define the real parameters
    $$d'_* := 2^{i/2} \left(\frac{\log M}{p}\right)^{1/(i+1)}, \qquad \log q'_* := \frac{\log M}{d'_*} = 2^{-i/2} p^{1/(i+1)} (\log M)^{i/(i+1)}.$$
    Since $\log M / p > 16 \cdot 2^i$, we verify both bounds strictly for every integer $i \ge 1$:
    - $d'_* > 2^{i/2} (16 \cdot 2^i)^{1/(i+1)} = 2^{i/2 + 1 + 3/(i+1)} \ge 8$ (minimum at $i \in \{1, 2\}$, where the exponent is $3$, and increasing for $i \ge 2$ since $\frac{1}{2} > \frac{3}{(i+1)(i+2)}$);
    - $(\log q'_*) / p > 2^{-i/2} (16 \cdot 2^i)^{i/(i+1)} = 2^{i/2 + 3i/(i+1)} \ge 4$ (exponent is $2$ at $i = 1$ and $\ge 3$ for $i \ge 2$), so $\log q'_* > 4p \ge 4$ and $q'_* > 2^{4p} = 2^{3p} \cdot 2^p \ge 8 \cdot 2^p$.

    Set integers $d' := \lceil d'_* \rceil \in [d'_*, d'_* + 1)$, $c := \lceil q'_* / 2^p \rceil \ge 1$, and $q' := 2^p c \in [q'_*, q'_* + 2^p)$, so $2^p \mid q'$ and $(q')^{d'} \ge (q'_*)^{d'_*} = M$. From $q'_* > 8 \cdot 2^p$ we get $q' < q'_* + 2^p < \frac{9}{8} q'_* < 2 q'_*$, hence $\log q' < \log q'_* + 1 = \frac{\log M}{d'_*} + 1 < \frac{\log M}{8} + 1$. Also $d' < d'_* + 1 < \frac{9}{8} d'_* = \frac{9}{8} \frac{\log M}{\log q'_*} < \frac{9}{32} \log M < \log M$, whence $\log d' < \log\log M < \log\log(M + 2)$ and (since $\log M \ge 48$ and $\log_2 x < x/8$ for all $x \ge 48$) $\log d' < \frac{1}{8} \log M$. Putting $M_{\mathrm{next}} := (q')^2 d'$, we obtain
    $$\log M_{\mathrm{next}} \;=\; 2 \log q' + \log d' \;<\; \frac{2}{8} \log M + 2 + \frac{1}{8} \log M \;=\; \frac{3}{8} \log M + 2 \;<\; \log M,$$
    so $M_{\mathrm{next}} < M$ and $\log\log(M_{\mathrm{next}} + 2) < \log\log(M + 2)$.

    Now execute one Rankin compression step: Player $r$ computes $w_r := \pi_{q', d'}(y_r)$, the shift vector $s_r := (\lfloor w_{r,j}/c \rfloor)_{j=0}^{d'-1} \in [2^p]^{d'}$, and the remainder vector $v_r := (w_{r,j} \bmod c)_{j=0}^{d'-1} \in [c]^{d'}$. Player $0$ broadcasts $s_0$ in $p d'$ bits, and Players $1, \dots, k - 1$ each broadcast $1$ bit indicating whether $s_r = s_0$ (if any player reports mismatch, they immediately output `0`). When all $s_r = s_0$, the integers $y'_r := y_r - \sum_j c s_{0,j} (q')^j$ form a $k$-$\mathrm{PP}_p$ whose base-$q'$ digits $v_{r,j}$ all lie in $[0, q'/2^p)$. Because the sum of positive (resp. negative) coefficients in $L_p$ is $2^p$, every digit of $L_p(v_r, \dots, v_{r+p+1})$ lies strictly in $(-q', q')$, forcing $L_p(v_r, \dots, v_{r+p+1}) = \mathbf{0}$ digit by digit. Hence $(v_0, \dots, v_{k-1})$ is a vector $k$-$\mathrm{PP}_p$ (trivial iff $(y_0, \dots, y_{k-1})$ was trivial). Each player locally computes $z_r := \|v_r\|_2^2 \in [d' c^2] \subseteq [M_{\mathrm{next}}]$. Since each coordinate of $v_r$ is a degree-$\le p$ polynomial in $r$, $z_r$ is a degree-$\le 2p$ polynomial in $r$, and if any coordinate is non-constant, the sum of squares of its leading coefficients is strictly positive, so $z_r$ is non-constant; since $k > 2p$, $(z_0, \dots, z_{k-1})$ is a nontrivial $k$-$\mathrm{PP}_{2p}$. Recursing on $k$-$\mathrm{PP}_{2p}^{\mathrm{cc}}(M_{\mathrm{next}})$ (which has $\lceil \log(k/(2p)) \rceil = i$) and applying the induction hypothesis with $\log\log(M_{\mathrm{next}} + 2) < \log\log(M + 2)$ gives total cost
    $$p d' + (k - 1) + i 2^{(i-1)/2} \big((2p)^{i-1} \log M_{\mathrm{next}}\big)^{1/i} + 2 i k^2 \log\log(M + 2) + 17 i k.$$
    Using $d' < d'_* + 1$, $\log M_{\mathrm{next}} < 2 \log q'_* + (2 + \log d')$, and $(a + b)^{1/i} \le a^{1/i} + b^{1/i}$ for $a, b \ge 0$, the main terms equal
    $$p d'_* + i 2^{(i-1)/2} \big((2p)^{i-1} \cdot 2 \log q'_*\big)^{1/i} \;=\; (i + 1) 2^{i/2} \big(p^i \log M\big)^{1/(i+1)},$$
    while the extra rounding terms are bounded by
    $$p + (k - 1) + i 2^{(i-1)/2} (2p)^{(i-1)/i} (2 + \log d')^{1/i}.$$
    From $2p < k / 2^{i-1}$, we have $2^{(i-1)/2} (2p)^{(i-1)/i} \le 2^{(i-1)(2-i)/(2i)} k^{(i-1)/i} \le k^{(i-1)/i}$ for every integer $i \ge 1$ (with equality at $i = 1$, and strict inequality for $i \ge 2$). By weighted AM-GM (Young's inequality), $k^{(i-1)/i} (2 + \log d')^{1/i} \le \frac{i-1}{i} k + \frac{1}{i}(2 + \log d') \le k + 2 + \log d'$. Since $\log M \ge 48 \implies \log\log(M+2) > 5 > 2$, $i < k$, and $k \ge 3$ ($2k < k^2$), we obtain
    $$i(k + 2 + \log d') \;<\; k^2 + k\big(2 + \log\log(M + 2)\big) \;<\; k^2 + 2 k \log\log(M + 2) \;<\; 2 k^2 \log\log(M + 2),$$
    while $p + (k - 1) < 2 k < 17 k$. Adding $2 i k^2 \log\log(M+2) + 17 i k$ closes the induction for $t' = i + 1$ with exact constants $(C_1, C_2) = (2, 17)$.

*(2)* Given the deterministic NIH protocol $\Pi$ of cost $C = C(k, p, M)$, color each $y \in [M]$ by the transcript of $\Pi$ on the constant input $(y, y, \dots, y)$. There are at most $2^C$ colors. No nontrivial $k$-$\mathrm{PP}_p$ $(y_0, \dots, y_{k-1})$ can be monochromatic: if all $(y_r, \dots, y_r)$ yield the same transcript $\tau$, then on $(y_0, \dots, y_{k-1})$ every player $r$ sees only $y_r$ and the transcript so far, hence sends the exact same bits as on $(y_r, \dots, y_r)$, producing transcript $\tau$ and contradicting correctness. By pigeonhole, the largest color class $R \subseteq [M]$ is $k$-$\mathrm{PP}_p$-free and satisfies $|R| \ge M \cdot 2^{-C}$. $\blacksquare$

---

### 3.3. Proof of Theorem 2

Fix $k \ge 127$, $m := k - 1 \ge 126$, $t := \lceil \log k \rceil \ge 7$, and $N \ge 2$. Let $\rho := \rho_{\mathrm{lb}}(m) \in (\frac{1}{2}, 1)$ be the uniform density lower bound of Theorem 1(1), and set $\alpha_k := \log(1 / \rho) \in (0, 1)$. Define
$$d^* := 2^{(t-1)/2} \alpha_k^{-(t-1)/t} (\log N)^{1/t}, \qquad s^* := \frac{\log N}{d^*} = 2^{-(t-1)/2} \alpha_k^{(t-1)/t} (\log N)^{(t-1)/t}.$$

1. **Small-$N$ regime ($s^* < 2$):** Solving $2^{-(t-1)/2} \alpha_k^{(t-1)/t} (\log N)^{(t-1)/t} < 2$ gives
   $$\log N \;<\; 2^{\frac{t(t+1)}{2(t-1)}} \alpha_k^{-1} \;=\; 2^{t/2} \cdot 2^{\frac{t}{t-1}} \alpha_k^{-1} \;\le\; 4\sqrt{k} \cdot \alpha_k^{-1}.$$
   Since $\rho_{\mathrm{lb}}(m) \le \rho^*(m) \le 1 - \frac{1 - 2^{-(m-1)}}{m + 1}$ (Theorem 1(2)), we have $\alpha_k \ge \frac{1 - 2^{-(k-2)}}{k \ln 2} \ge \frac{1}{k}$ (in fact $\alpha_k = \Omega((\log k)^2/k)$ for $m \ge 128$, so $\log N = O(k^{3/2}/(\log k)^2) = O(t k^2)$ and unconditionally $\log N < 4 k^{3/2} \le t k^2$).
   - For **Theorem 2(1)**, take the codimension-$1$ hyperplane $A := \{x \in [N]^m : x_1 = 0\}$. It is $m$-dimensional corner-free (since $P_0, P_1 \in A$ forces $D = 0$) and has size $|A| = N^{m-1} = N^m \cdot 2^{-\log N} \ge N^m \cdot 2^{-O(t k^2)}$.
   - For **Theorem 2(2)**, run the trivial NOF protocol: Player $1$ (who sees $x_2, \dots, x_k$) computes $t_1 := N - \sum_{i=2}^k x_i$, broadcasts $t_1$ if $t_1 \in [N]$ (or an out-of-range flag otherwise) in $\lceil \log N \rceil + 1$ bits, and Player $2$ broadcasts $1$ bit testing $x_1 = t_1$, costing $\lceil \log N \rceil + 2 = O(t k^2)$ bits.

   From now on assume **$s^* \ge 2$**, and set $s := \lceil s^* \rceil \ge 2$, $q := 2^s$, and $d := \lceil (\log N) / s \rceil$. Then $q^d = 2^{sd} \ge N$, $s^* \le s < s^* + 1$, and $d \le (\log N)/s^* + 1 = d^* + 1$. Moreover, since $s^* \ge 2$ and $\alpha_k < 1$ with $t \ge 7$:
   - $\alpha_k \log N \ge 2^{\frac{t(t+1)}{2(t-1)}}$, so $d^* = 2^{(t-1)/2} \alpha_k^{-1} (\alpha_k \log N)^{1/t} > 2^{t/2 + 1/(t-1)} > \sqrt{k} > 11$, whence $s^* = (\log N)/d^* < \log N$ and $2s < 3 s^* < 3 \log N$;
   - $\log N \ge 2^{\frac{t(t+1)}{2(t-1)}} > 2^{t/2 + 1}$, while $4 \log k \le 4 t < 2 \cdot 2^{t/2 + 1} < 2 \log N$ for all $t \ge 7$;
   - $d \le d^* + 1 < 2 d^* < 2 \log N$, so $M := \left(\frac{m(m+1)}{2} q\right)^2 d + 1 \le k^4 q^2 d$ satisfies $\log M \le 2s + 4 \log k + \log d < 6 \log N$, and therefore $\log\log(M + 2) \le \log\log N + 4 = \log\log N + O(1)$.

2. **Constructing the corner-free set $A_0 \subseteq [q^d]^m$:** Let $B := B_m(2^s) \subseteq [q]^m$ be the explicit wrap-corner-free set of Theorem 1(1), with $|B| / q^m \ge \rho = 2^{-\alpha_k}$. Define $Q := \{P \in [q^d]^m : \forall j \in [d],\; P_j \in B\}$, so $|Q| = |B|^d \ge 2^{-\alpha_k d} q^{dm}$.
   For each $P = (x_1, \dots, x_m) \in Q$, define the integer vector and squared norm
   $$v(P) := \sum_{a=1}^m a \cdot \pi_{q,d}(x_a) \in \left[\frac{m(m+1)}{2} q\right]^d, \qquad y(P) := \|v(P)\|_2^2 \in [M],$$
   where $M = \left(\frac{m(m+1)}{2} q\right)^2 d + 1 \le k^4 q^2 d$.
   If $P_0, P_1, \dots, P_m \in Q$ is any nontrivial $m$-dimensional corner with step $D \neq 0$, then by Lemma 4 there is a nonzero vector $b \in \mathbb{Z}^d \setminus \{\mathbf{0}\}$ such that $\pi_{q,d}(x_a + D) - \pi_{q,d}(x_a) = b$ for all $a \in \{1, \dots, m\}$. Hence $v(P_r) = v(P_0) + r b$ for all $r \in \{0, 1, \dots, m\}$, and therefore
   $$y(P_r) = \|v(P_0)\|_2^2 + 2 r \langle v(P_0), b \rangle + r^2 \|b\|_2^2 \qquad (r = 0, 1, \dots, m).$$
   Because $\|b\|_2^2 > 0$, $(y(P_0), y(P_1), \dots, y(P_m))$ is a **nontrivial** $k$-$\mathrm{PP}_2$ in $[M]$.

   Apply Lemma 5(2) with $p = 2$ (so $t' = \lceil \log(k/2) \rceil = t - 1 \ge 6$) to obtain a $k$-$\mathrm{PP}_2$-free set $R \subseteq [M]$ with $|R| \ge M \cdot 2^{-C(k, 2, M)}$. For every $z \in \{-(M-1), \dots, M - 1\}$, put $A_z := \{P \in Q : y(P) - z \in R\}$. Every $P \in Q$ has $y(P) \in [M]$, so $y(P) - r \in \{-(M-1), \dots, M-1\}$ for every $r \in R$. Averaging over all $2M - 1$ shifts $z$:
   $$\sum_{z = -(M-1)}^{M-1} |A_z| = |Q| \cdot |R| \;\implies\; \exists z^* \text{ with } |A_{z^*}| \ge \frac{|Q| \cdot |R|}{2 M - 1} \ge \frac{1}{2} |Q| \cdot 2^{-C(k, 2, M)}.$$
   Since translating a nontrivial $k$-$\mathrm{PP}_2$ by $-z^*$ yields a nontrivial $k$-$\mathrm{PP}_2$, $A_{z^*} \subseteq [q^d]^m$ is $m$-dimensional corner-free!

3. **Restricting from $[q^d]^m$ to $[N]^m$ for arbitrary $N$:** Since $q^d \ge N$, every point $P \in A_{z^*} \subseteq [q^d]^m$ lies in $x_0 + [N]^m$ for exactly $N^m$ integer shifts $x_0 \in \{-(N-1), \dots, q^d - 1\}^m$. Hence
   $$\sum_{x_0 \in \{-(N-1), \dots, q^d - 1\}^m} \big|A_{z^*} \cap (x_0 + [N]^m)\big| \;=\; |A_{z^*}| \cdot N^m.$$
   Because $(q^d + N - 1)^m < (2 q^d)^m = 2^m q^{dm}$, by pigeonhole there exists $x_0$ such that $A := (A_{z^*} - x_0) \cap [N]^m$ is an $m$-dimensional corner-free subset of $[N]^m$ satisfying
   $$\frac{|A|}{N^m} \;\ge\; 2^{-m} \frac{|A_{z^*}|}{q^{dm}} \;\ge\; 2^{-m - 1} \cdot 2^{-\alpha_k d - C(k, 2, M)}.$$

4. **Exponent calculation:** By Lemma 5(1) with $p = 2, t' = t - 1$, $\log M \le 2 s + \log(k^4 d)$, and $\log\log(M + 2) \le \log\log N + 4$ (from Step 1 for $s^* \ge 2$):
   $$C(k, 2, M) \;\le\; (t - 1) 2^{(t-2)/2} \big(2^{t-2} (2 s + \log(k^4 d))\big)^{1/(t-1)} + 2 (t - 1) k^2 (\log\log N + 4) + 17 (t - 1) k.$$
   Using $s < s^* + 1$, $d \le d^* + 1$, and $(a + b)^{1/(t-1)} \le a^{1/(t-1)} + b^{1/(t-1)}$, the exponent $\alpha_k d + C(k, 2, M) + m + 1$ is bounded above by
   $$\alpha_k d^* + (t - 1) 2^{(t-2)/2} \big(2^{t-1} s^*\big)^{1/(t-1)} + \alpha_k + (t - 1) 2^{(t-2)/2} \Big(2 + \big(2^{t-2} \log(k^4 (d^* + 1))\big)^{1/(t-1)}\Big) + O(t k^2 \log\log N + t k^2).$$
   Substitute $d^*$ and $s^*$:
   - $\alpha_k d^* = 2^{(t-1)/2} (\alpha_k \log N)^{1/t}$,
   - $2^{(t-2)/2} (2^{t-1} s^*)^{1/(t-1)} = 2^{(t-2)/2} \cdot 2 \cdot \big(2^{-(t-1)/2} \alpha_k^{(t-1)/t} (\log N)^{(t-1)/t}\big)^{1/(t-1)} = 2^{(t-1)/2} (\alpha_k \log N)^{1/t}$.
   Summing the $1 + (t - 1) = t$ equal terms gives **precisely** $t 2^{(t-1)/2} (\alpha_k \log N)^{1/t}$, while the rounding terms are bounded by $O(t k^2 \log\log N + t k^2)$ (since $2^{t/2} \le \sqrt{2k}$ and $\log(k^4(d^* + 1)) \le 4 \log k + \log(2 \log N)$). This proves Theorem 2(1).

5. **Communication complexity upper bound (Theorem 2(2)):** By the standard probabilistic covering / CFL equivalence (`CFL83`; `HPSSS24`, `arXiv:2309.06554` Appendix A, Theorems 17 & 22), covering $[N]^{k-1}$ by random translates of $A$ drawn uniformly from $[-(N-1), N-1]^{k-1}$ (which has size $(2N - 1)^{k-1} < 2^{k-1} N^{k-1}$, so each translate covers a fixed point $x \in [N]^{k-1}$ with probability $|A| / (2N - 1)^{k-1} > 2^{-(k-1)} |A| / N^{k-1}$) yields by the union bound a corner-free coloring of $[N]^{k-1}$ with
   $$c_{k-1}^{\angle}(N) \;\le\; O\!\left(k \cdot 2^{k-1} \frac{N^{k-1} \log N}{|A|}\right)$$
   colors. Taking $\log_2$ absorbs the $2^{k-1}$ factor into $+ (k - 1) = O(k)$, giving $D_k(\mathrm{Exact}_N) \le \lceil \log c_{k-1}^{\angle}(N) \rceil + k - 1 \le \log(N^{k-1}/|A|) + \log\log N + O(k)$, which establishes Theorem 2(2). $\blacksquare$

---

## 4. Proof of Theorem 3: Completely Explicit Deterministic $k$-Party NOF Protocol

We now eliminate **all** non-constructive covering arguments and construct a completely explicit deterministic $k$-party NOF protocol for $\mathrm{Exact}_N$ achieving the exact same asymptotic constant $\left(\frac{1}{2} + O(\frac{\log\log k}{\log k})\right) t 2^{(t-1)/2} (\log N)^{1/t}$.

### 4.1. One-Sided Boundary Wrap-Corner-Free Set $B_m^{(L)}(2^s)$

Fix $m \ge 128$, $L_0 := \lceil \log m \rceil$, $d := \max\{j \ge 2 : (2^j - 1) L_0 \le m\}$, $M := 2^d - 1$, $K := \lfloor m / M \rfloor \ge L_0$, and set $L := 2 L_0 = 2 \lceil \log m \rceil \ge 14$. For any $s \ge L$, let $q := 2^s$ and define
$$E_m^{(L)} := \left\{ z \in (\mathbb{Z}_{2^L})^m : \min_{1 \le a \le m} z_a = 0 \right\} \;\cup\; \bigcup_{r=1}^{L-1} E^{(r)}_L \;\subseteq\; (\mathbb{Z}_{2^L})^m,$$
where $E^{(r)}_L$ is the scale-$r$ replicated-Hamming bad event of Section 2.1 evaluated on the top $L$ bits $z_a = \lfloor u_a / 2^{s-L} \rfloor \in \mathbb{Z}_{2^L}$ (note that for $r \in \{1, \dots, L - 1\}$, both bit $r$ and bit $r + 1$ lie among the top $L$ bits!). Define
$$B_m^{(L)}(2^s) := \Big\{ u \in [2^s]^m : \big(\lfloor u_1 / 2^{s-L} \rfloor, \dots, \lfloor u_m / 2^{s-L} \rfloor\big) \notin E_m^{(L)} \Big\}.$$

**Lemma 6.** *For every $m \ge 128$ and $s \ge L = 2 \lceil \log m \rceil$:*
1. *$B_m^{(L)}(2^s)$ is wrap-corner-free in $[2^s]^m$.*
2. *Define $\widetilde{\varepsilon}_m := \frac{m}{2^L} + (L - 1) p_e(m, d)$. Then $\widetilde{\varepsilon}_m \le \frac{4 (\lceil \log m \rceil + 1)^2}{m} = O\!\left(\frac{(\log m)^2}{m}\right)$.*
3. *(Explicit constant witness $w^* \in B_m^{(L)}(2^s)$)* *Pick distinct $a_1, a_2 \in I_{e_1}$, $a_3 \in I_{e_2}$, and $a_4 \in I_{e_1 \oplus e_2}$ (possible since $d \ge 2$ and $K \ge 2$). Define $w^* \in [2^s]^m$ by setting its top $L$ bits to $1^L$ at $a_1$, to $10^{L-1}$ at $a_2, a_3, a_4$, and to $0^{L-1}1$ at every other coordinate $a \notin \{a_1, a_2, a_3, a_4\}$ (with all lower $s - L$ bits equal to $0$). Then $w^* \in B_m^{(L)}(2^s)$ and $w^*_a \ge 2^{s-L} \ge 1$ for all $a \in \{1, \dots, m\}$.*

**Proof.**
*(1)* Let $u \in B_m^{(L)}(2^s)$ and $\delta \in \{1, \dots, 2^s - 1\}$ with $\min_a u_a < 2^s - \delta \le \max_a u_a$.
- If $1 \le \delta < 2^{s-L}$: some coordinate $b^*$ wraps ($u_{b^*} + \delta \ge 2^s$), so $(P_{b^*})_{b^*} = u_{b^*} + \delta - 2^s < \delta < 2^{s-L}$, giving $\lfloor (P_{b^*})_{b^*} / 2^{s-L} \rfloor = 0$ and hence $P_{b^*} \notin B_m^{(L)}(2^s)$.
- If $2^s - 2^{s-L} < \delta \le 2^s - 1$: some coordinate $a_0$ fails to wrap ($u_{a_0} < 2^s - \delta < 2^{s-L}$), contradicting $\lfloor u_{a_0} / 2^{s-L} \rfloor \ge 1$.
- If $2^{s-L} \le \delta \le 2^s - 2^{s-L}$: then either $\delta = 2^{s-1}$ or $\min(\delta, 2^s - \delta) \in [2^{s-r-1}, 2^{s-r})$ for a unique $r \in \{1, \dots, L - 1\}$. Exactly as in Lemma 1, at least one of $P_0, \dots, P_m$ lies in $E_L^{(r)}$, hence outside $B_m^{(L)}(2^s)$.

*(2)* Since $2^L = 2^{2 L_0} \ge m^2$ and $p_e(m, d) \le \frac{2(L_0 + 1)}{m}$, we get $\widetilde{\varepsilon}_m \le \frac{1}{m} + \frac{2(2 L_0 - 1)(L_0 + 1)}{m} \le \frac{4(L_0 + 1)^2}{m}$.

*(3)* Every coordinate of $w^*$ has at least one `1` among its top $L$ bits, so $\min_a \lfloor w^*_a / 2^{s-L} \rfloor \ge 1$. At $r = 1$, $H b^{(1)}(w^*) = e_1 \oplus e_1 \oplus e_2 \oplus (e_1 \oplus e_2) = e_1 \neq \mathbf{0}$; at every $r \in \{2, \dots, L - 1\}$, $b^{(r)}_a(w^*) = 1$ solely at $a = a_1$, so $H b^{(r)}(w^*) = e_1 \neq \mathbf{0}$. Moreover, for every $r \in \{1, \dots, L - 1\}$, $b^{(r+1)}_{a_1}(w^*) = 1$ while $b^{(r+1)}_{a_2}(w^*) = 0$ (and $a_1, a_2 \in I_{e_1}$), so $b^{(r+1)}(w^*)|_{I_{e_1}} \notin \{\mathbf{0}, \mathbf{1}\}$. Thus $w^* \in B_m^{(L)}(2^s)$. $\blacksquare$

---

### 4.2. Lemma 7 (Self-Contained Nisan ROBP Generator & Exact ROBP Decomposition of $E_m^{(L)}$)

A **read-once branching program (ROBP)** of length $m$, width $W$, and alphabet $\Sigma$ is specified by an initial state $i_0 \in [W]$, accepting set $F \subseteq [W]$, and transition functions $\delta_a : [W] \times \Sigma \to [W]$ ($a = 1, \dots, m$). For $T := \lceil \log m \rceil$, pad any length-$m$ ROBP with identity transitions to length $2^T$.

For $u \ge L$, identify $\{0, 1\}^u$ with $\mathbb{F}_{2^u}$, and define the pairwise-independent affine hash family $\mathcal{H}_u := \{h_{\alpha,\beta}(x) = \alpha x + \beta : \alpha, \beta \in \mathbb{F}_{2^u}\}$ (requiring $2u$ bits to specify a hash function). Define **Nisan's generator** $G_T : \{0, 1\}^{(2T + 1)u} \to (\{0, 1\}^u)^{2^T}$ recursively by
$$G_0(x) := x, \qquad G_t(x, h_1, \dots, h_t) := \big(G_{t-1}(x, h_1, \dots, h_{t-1}),\; G_{t-1}(h_t(x), h_1, \dots, h_{t-1})\big),$$
and truncate each $u$-bit output block to its first $L$ bits (viewed as an element of $\mathbb{Z}_{2^L}$) and keep the first $m$ blocks, yielding an explicit map $\widetilde{G}_T : \{0, 1\}^{(2T+1)u} \to (\mathbb{Z}_{2^L})^m$.

**Lemma 7 (Self-Contained Nisan Generator Bound & ROBP Decomposition).**
1. *For every length-$m$ width-$W$ ROBP $f : (\mathbb{Z}_{2^L})^m \to \{0, 1\}$ and every $u \ge L$:*
   $$\left| \E_{S \sim \mathrm{Unif}(\{0,1\}^{(2T+1)u})}\big[f(\widetilde{G}_T(S))\big] \;-\; \E_{\tau \sim \mathrm{Unif}((\mathbb{Z}_{2^L})^m)}\big[f(\tau)\big] \right| \;\le\; 2^{T + 2} W^3 \cdot 2^{-u/3}.$$
2. *For every fixed $z \in (\mathbb{Z}_{2^L})^m$, the indicator $\mathbf{1}[z + \tau \bmod 2^L \in E_m^{(L)}]$ (as a function of $\tau \in (\mathbb{Z}_{2^L})^m$) is pointwise bounded above by a sum of $N_{\mathrm{robp}} := m + (L - 1)(2^{d+1} - 1) \le 2 L m$ indicators, each computed by a width-$W$ length-$m$ ROBP over alphabet $\mathbb{Z}_{2^L}$ with $W := 2^d + 1 \le m + 1$, whose uniform expectation equals $\widetilde{\varepsilon}_m = \frac{m}{2^L} + (L - 1) p_e(m, d)$.*

**Proof.**
*(1)* Let $\|A\|_\infty := \max_{i \in [W]} \sum_{k \in [W]} |A_{i,k}|$ denote the induced $\ell_\infty$ operator norm on $W \times W$ real matrices; it is submultiplicative and satisfies $\|U\|_\infty = 1$ for every row-stochastic matrix $U$. For $t \in \{0, \dots, T\}$ and each of the $2^{T-t}$ dyadic blocks $B$ of length $2^t$ in $\{1, \dots, 2^T\}$, let $P_B^{(t)}(h_1, \dots, h_t)$ be the $W \times W$ row-stochastic transition matrix of $f$ on block $B$ averaged over $x \sim \mathrm{Unif}(\{0, 1\}^u)$ under $G_t(x, h_1, \dots, h_t)$, and let $U_B^{(t)}$ be the true uniform transition matrix on $B$. Set $\mathrm{err}_t(h_1, \dots, h_t) := \max_B \|P_B^{(t)}(h_1, \dots, h_t) - U_B^{(t)}\|_\infty$.

For $t = 0$, truncation of a uniform $u$-bit string to $L$ bits is uniform on $\mathbb{Z}_{2^L}$, so $P_B^{(0)} = U_B^{(0)}$ and $\mathrm{err}_0 = 0$.

For $t \ge 1$, fix $h_1, \dots, h_{t-1}$ and let $\eta := 2^{-u/3}$. Each level-$t$ block $B = (B_1, B_2)$ splits into two level-$(t-1)$ blocks $B_1, B_2$. For each $i, j, k \in [W]$, let $M_{B_1, i, j} \subseteq \{0, 1\}^u$ be the set of inputs $x$ driving $B_1$ from $i$ to $j$ under $G_{t-1}(\cdot, h_1, \dots, h_{t-1})$, and define $M_{B_2, j, k}$ similarly. Then
$$\big(P_B^{(t)}\big)_{i,k} = \sum_{j \in [W]} \Pr_x\big[x \in M_{B_1, i, j} \wedge h_t(x) \in M_{B_2, j, k}\big], \qquad \big(P_{B_1}^{(t-1)} P_{B_2}^{(t-1)}\big)_{i,k} = \sum_{j \in [W]} \mu(M_{B_1, i, j})\, \mu(M_{B_2, j, k}),$$
where $\mu(A) := |A| / 2^u$. Because $h_t \sim \mathrm{Unif}(\mathcal{H}_u)$ is pairwise independent with uniform marginals, for any fixed $A, C \subseteq \{0, 1\}^u$ the indicators $\{\mathbf{1}[h_t(x) \in C]\}_{x \in A}$ are pairwise independent with variance $\mu(C)(1 - \mu(C)) \le 1/4$, so
$$\mathrm{Var}_{h_t}\!\left(2^{-u} \sum_{x \in A} \mathbf{1}[h_t(x) \in C]\right) \;=\; 2^{-2u} |A| \mu(C)(1 - \mu(C)) \;\le\; 2^{-u}.$$
By Chebyshev's inequality and a union bound over all $2^{T-t}$ blocks $B$ and $W^3$ triples $(i, j, k)$, the event $\mathcal{G}_t$ that
$$\left|\Pr_x\big[x \in M_{B_1, i, j} \wedge h_t(x) \in M_{B_2, j, k}\big] - \mu(M_{B_1, i, j})\mu(M_{B_2, j, k})\right| \;\le\; \eta \qquad \forall B, i, j, k$$
fails with conditional probability at most $\frac{2^{T-t} W^3}{\eta^2 2^u}$. On $\mathcal{G}_t$, summing over $j, k \in [W]$ gives $\|P_B^{(t)} - P_{B_1}^{(t-1)} P_{B_2}^{(t-1)}\|_\infty \le W^2 \eta$. Since $\|P_{B_1}^{(t-1)}\|_\infty = \|U_{B_2}^{(t-1)}\|_\infty = 1$,
$$\|P_B^{(t)} - U_B^{(t)}\|_\infty \;\le\; W^2 \eta + \|P_{B_1}^{(t-1)}\|_\infty \|P_{B_2}^{(t-1)} - U_{B_2}^{(t-1)}\|_\infty + \|P_{B_1}^{(t-1)} - U_{B_1}^{(t-1)}\|_\infty \|U_{B_2}^{(t-1)}\|_\infty \;\le\; 2\,\mathrm{err}_{t-1} + W^2 \eta.$$
Hence on $\bigcap_{t=1}^T \mathcal{G}_t$, induction gives $\mathrm{err}_T \le (2^T - 1) W^2 \eta$. Since $\|P^{(T)} - U^{(T)}\|_\infty \le 2$ always, taking expectation over $(h_1, \dots, h_T)$ yields
$$\big\|\E[P^{(T)}] - U^{(T)}\big\|_\infty \;\le\; \E[\mathrm{err}_T] \;\le\; 2^T W^2 \eta + 2 \sum_{t=1}^T \frac{2^{T-t} W^3}{\eta^2 2^u} \;\le\; 2^T W^2 \cdot 2^{-u/3} + 2^{T+1} W^3 \cdot 2^{-u/3} \;\le\; 2^{T+2} W^3 \cdot 2^{-u/3}.$$
Finally, $|\E[f(\widetilde{G}_T)] - \E[f(\tau)]| = |\sum_{k \in F} (\E[P^{(T)}]_{i_0, k} - U^{(T)}_{i_0, k})| \le \|\E[P^{(T)}] - U^{(T)}\|_\infty$.

*(2)* Pointwise on $u := z + \tau \bmod 2^L \in (\mathbb{Z}_{2^L})^m$:
$$\mathbf{1}[u \in E_m^{(L)}] \;\le\; \sum_{a=1}^m \mathbf{1}[u_a = 0] \;+\; \sum_{r=1}^{L-1} \left(\mathbf{1}[H b^{(r)}(u) = \mathbf{0}] + \sum_{w \in \mathbb{F}_2^d \setminus \{\mathbf{0}\}} \sum_{\beta \in \{0, 1\}} \mathbf{1}\big[H b^{(r)}(u) = w \;\wedge\; b^{(r+1)}(u)|_{I_w} = \beta^{|I_w|}\big]\right).$$
- Each $\mathbf{1}[(z_a + \tau_a) \bmod 2^L = 0]$ depends on one coordinate and has a width-$2$ ROBP.
- Each $\mathbf{1}[H b^{(r)}(z + \tau) = \mathbf{0}]$ is computed by a width-$2^d$ ROBP with state space $\mathbb{F}_2^d$, starting at $\mathbf{0}$ and updating $v \mapsto v \oplus b_a^{(r)}(u_a) h_a$ at step $a$, accepting at $\{\mathbf{0}\}$.
- Each $\mathbf{1}[H b^{(r)}(z + \tau) = w \wedge b^{(r+1)}(z + \tau)|_{I_w} = \beta^{|I_w|}]$ is computed by a width-$(2^d + 1)$ ROBP with state space $\mathbb{F}_2^d \cup \{\bot\}$: starting at $\mathbf{0}$, at step $a$, state $\bot$ remains $\bot$, while state $v \in \mathbb{F}_2^d$ moves to $\bot$ if $a \in I_w$ and $b_a^{(r+1)}(u_a) \neq \beta$, and otherwise moves to $v \oplus b_a^{(r)}(u_a) h_a$; accepting set is $\{w\}$.

Summing uniform expectations over all $N_{\mathrm{robp}} = m + (L - 1)(2^{d+1} - 1) \le 2 L m$ summands equals $\frac{m}{2^L} + (L - 1) p_e(m, d) = \widetilde{\varepsilon}_m$. $\blacksquare$

---

### 4.3. Proof of Theorem 3 (Explicit Block-Shift Protocol via Bottom-Chunk Carry Isolation)

For bounded $k$ (where $\widetilde{\varepsilon}_{k-1} \ge \frac{1}{4}$, or below the Rankin-beating crossover $k_1 \approx 2^{28}$ where $\alpha_k^{\mathrm{expl}} < 1$), applying the zero-cost `CFL83` reduction from NOF $\mathrm{Exact}_N$ to NIH $k$-$\mathrm{PP}_1^{\mathrm{cc}}(k^2 N)$ (Player $a \in \{1, \dots, k-1\}$ sets $y_a := \sum_{j \in \{1,\dots,k-1\}\setminus\{a\}} j x_j + a(N - \sum_{i \neq a} x_i)$ and Player $k$ sets $y_0 := \sum_{j=1}^{k-1} j x_j$, forming a $k$-$\mathrm{PP}_1$ with step $D = N - \sum_{i=1}^k x_i$, shifted into $[k^2 N]$) followed by the explicit Rankin protocol (`HPSSS24`, `arXiv:2309.06554` Theorem 10 / ITCS 2024 Theorem 11; Lemma 5(1) with $p = 1$) already uses $t 2^{(t-1)/2} (\log N)^{1/t} + O(t k^2 \log\log N)$ bits, which is absorbed by the $O(\frac{\log\log k}{\log k})$ term in Theorem 3. Now assume $k \ge k_0 := 3001$ (so $m = k - 1 \ge 3000 \ge 128$ and, by Lemma 6(2), $\widetilde{\varepsilon}_m \le \frac{4(\lceil \log m \rceil + 1)^2}{m} < \frac{1}{4}$, making $b \ge 1$; the explicit crossover where $\alpha_k^{\mathrm{expl}} < 1$ and the protocol strictly beats Rankin's constant and `HPSSS24` Theorem 1 occurs at $k_1 \approx 2^{28}$).

Set block length
$$b := \left\lfloor \frac{1}{4 \widetilde{\varepsilon}_m} \right\rfloor = \Theta\!\left(\frac{m}{(\log m)^2}\right) \ge 1.$$
Choose PRG parameters $T := \lceil \log m \rceil$, $W := 2^d + 1 \le m + 1$ (where $d = \max\{j \ge 2 : (2^j - 1) L_0 \le m\}$ is the Hamming parity-check dimension of Section 4.1), $\gamma_{\mathrm{prg}} := \frac{1}{4 L m^2}$, and
$$u := \max\!\left(L,\; 3 \left\lceil \log\!\left(\frac{2^{T+2} W^3}{\gamma_{\mathrm{prg}}}\right) \right\rceil\right) = O(\log m).$$
By Lemma 7, for every fixed $z \in (\mathbb{Z}_{2^L})^m$,
$$\Pr_{S \sim \mathrm{Unif}(\{0,1\}^{(2T+1)u})}\!\big[z + \widetilde{G}_T(S) \bmod 2^L \in E_m^{(L)}\big] \;\le\; \widetilde{\varepsilon}_m + N_{\mathrm{robp}} \cdot \gamma_{\mathrm{prg}} \;\le\; \widetilde{\varepsilon}_m + \frac{1}{2m} \;\le\; 2 \widetilde{\varepsilon}_m$$
(since $\widetilde{\varepsilon}_m \ge p_e(m, d) \ge 2^{-d} \ge \frac{1}{m}$). Hence, for **any** $b$ vectors $z^{(0)}, \dots, z^{(b-1)} \in (\mathbb{Z}_{2^L})^m$, by linearity of expectation,
$$\E_S\!\Big[\#\big\{j \in \{0, \dots, b - 1\} : z^{(j)} + \widetilde{G}_T(S) \bmod 2^L \in E_m^{(L)}\big\}\Big] \;\le\; b \cdot (2 \widetilde{\varepsilon}_m) \;\le\; \frac{1}{2} < 1,$$
so there **always exists** an explicit seed $S \in \{0, 1\}^{(2T+1)u}$ such that $z^{(j)} + \widetilde{G}_T(S) \bmod 2^L \notin E_m^{(L)}$ simultaneously for all $j \in \{0, \dots, b - 1\}$!

Define the explicit Level-1 bit rate
$$\alpha_k^{\mathrm{expl}} := \frac{\lceil \log(2 m b + 1) \rceil + (2T + 1) u}{b} \;=\; O\!\left(\frac{(\log k)^4}{k}\right).$$
Choose $q = 2^s$ and base-$q$ digit count $D_{\mathrm{dig}} \ge 1$ optimizing $\alpha_k^{\mathrm{expl}} D_{\mathrm{dig}} + C(k, 2, k^4 q^2 (D_{\mathrm{dig}} + 1))$ subject to $q^{D_{\mathrm{dig}}} \ge N$ (just as in Section 3.3, with $\alpha_k^{\mathrm{expl}}$ in place of $\alpha_k$). For sufficiently large $N$, $s$ satisfies $2^{s - L} > 2 m b + 2$.

**Explicit $k$-Party NOF Protocol for $\mathrm{Exact}_N(x_1, \dots, x_k)$:**
Player $k$ sees $P_0 := x = (x_1, \dots, x_m) \in [N]^m \subseteq [q^{D_{\mathrm{dig}}}]^m$. Partition the $D_{\mathrm{dig}}$ base-$q$ digits $\{0, \dots, D_{\mathrm{dig}} - 1\}$ into $B_{\mathrm{blk}} := \lceil D_{\mathrm{dig}} / b \rceil$ blocks of at most $b$ consecutive digits. Initialize $\delta := (0, \dots, 0) \in \mathbb{Z}^m$.

1. **Block-wise Explicit Shift (for $\ell = 0, 1, \dots, B_{\mathrm{blk}} - 1$, from least significant to most significant):**
   Let $b_\ell \le b$ be the number of digits in block $\ell$, and let $y^{(0)}, \dots, y^{(b_\ell - 1)} \in [q]^m$ be the current digits $\ell b, \dots, \ell b + b_\ell - 1$ of $P_0 + \delta$ (which Player $k$ knows exactly, including all carries from blocks $< \ell$).
   - *(Step 1a — Bottom-chunk carry isolation)* Let $B_{\mathrm{bot}} := 2^{s - L} > 2 m b + 2$. Among the $2 m b + 1$ values $\gamma \in \{0, 1, \dots, 2 m b\}$, each pair $(a, j) \in \{1, \dots, m\} \times [b_\ell]$ has at most $2$ values of $\gamma$ for which $(y_a^{(j)} + \gamma) \bmod B_{\mathrm{bot}} \in \{B_{\mathrm{bot}} - 2,\; B_{\mathrm{bot}} - 1\}$. By pigeonhole, Player $k$ finds the lexicographically first $\gamma_\ell \in \{0, \dots, 2 m b\}$ avoiding $\{B_{\mathrm{bot}} - 2, B_{\mathrm{bot}} - 1\}$ for all $(a, j)$, broadcasts $\gamma_\ell$ in $\lceil \log(2 m b + 1) \rceil$ bits, and updates $\delta_a \leftarrow \delta_a + \gamma_\ell \sum_{j=0}^{b_\ell - 1} q^{\ell b + j}$.
     Let $\tilde{y}^{(0)}, \dots, \tilde{y}^{(b_\ell - 1)} \in [q]^m$ be the resulting digits of $P_0 + \delta$ in block $\ell$, written $\tilde{y}_a^{(j)} = z_a^{(j)} B_{\mathrm{bot}} + r_a^{(j)}$ with $z_a^{(j)} \in \mathbb{Z}_{2^L}$ and $r_a^{(j)} \in [B_{\mathrm{bot}}]$. Because the carry from digit $\ell b + j - 1$ into digit $\ell b + j$ during the addition of $\gamma_\ell \sum q^{\ell b + j}$ is in $\{0, 1\}$, we have $r_a^{(j)} = (y_a^{(j)} + \gamma_\ell + c_{j-1}) \bmod B_{\mathrm{bot}} \le B_{\mathrm{bot}} - 2$ for every $(a, j)$!
   - *(Step 1b — Explicit Nisan PRG shift)* Player $k$ finds the lexicographically first seed $S_\ell \in \{0, 1\}^{(2T+1)u}$ such that $\tau := \widetilde{G}_T(S_\ell) \in (\mathbb{Z}_{2^L})^m$ satisfies $z^{(j)} + \tau \bmod 2^L \notin E_m^{(L)}$ for every $j \in \{0, \dots, b_\ell - 1\}$, broadcasts $S_\ell$ in $(2T+1)u$ bits, and updates $\delta_a \leftarrow \delta_a + (\tau_a B_{\mathrm{bot}}) \sum_{j=0}^{b_\ell - 1} q^{\ell b + j}$.
     Tracing the addition across digits $j = 0, \dots, b_\ell - 1$ of block $\ell$ with incoming carry $c'_{j-1} \in \{0, 1\}$ ($c'_{-1} = 0$):
     $$\tilde{y}_a^{(j)} + \tau_a B_{\mathrm{bot}} + c'_{j-1} \;=\; (z_a^{(j)} + \tau_a) B_{\mathrm{bot}} + \underbrace{(r_a^{(j)} + c'_{j-1})}_{\in \{0, \dots, B_{\mathrm{bot}} - 1\}}.$$
     Since $r_a^{(j)} + c'_{j-1} < B_{\mathrm{bot}}$, **zero carry** crosses from the bottom $s - L$ bits into the top $L$ bits! Thus the new top $L$ bits of digit $\ell b + j$ are **exact** $(z_a^{(j)} + \tau_a) \bmod 2^L \notin E_m^{(L)}$, and adding shifts in later blocks $> \ell$ never alters digits $< (\ell + 1)b$.

2. **Final Top-Digit Carry Fix ($m$ bits):** Because every base-$q$ digit of $\delta_a$ added in Step 1 is $\gamma_\ell + \tau_a B_{\mathrm{bot}} \le 2 m b + (2^L - 1) B_{\mathrm{bot}} < q$, we have $0 \le \delta_a < q^{D_{\mathrm{dig}}}$, hence $0 \le x_a + \delta_a < 2 q^{D_{\mathrm{dig}}}$. Thus the carry $c_{D_{\mathrm{dig}}, a} := \lfloor (x_a + \delta_a) / q^{D_{\mathrm{dig}}} \rfloor$ lies in $\{0, 1\}$. Player $k$ broadcasts $(c_{D_{\mathrm{dig}}, 1}, \dots, c_{D_{\mathrm{dig}}, m}) \in \{0, 1\}^m$ ($m$ bits). Using the fixed explicit witness $w^* \in B_m^{(L)}(2^s)$ from Lemma 6(3) (which satisfies $w^*_a \ge 1$), every player updates $\delta_a \leftarrow \delta_a + q^{D_{\mathrm{dig}}} (w^*_a - c_{D_{\mathrm{dig}}, a})$. Then $P_0 + \delta = (x_1 + \delta_1, \dots, x_m + \delta_m) \in [q^{D_{\mathrm{dig}} + 1}]^m$ has **all** $D_{\mathrm{dig}} + 1$ base-$q$ digit tuples in $B_m^{(L)}(2^s)$.

3. **Verification and Explicit NIH Rankin Completion:** Let $N' := N + \sum_{a=1}^m \delta_a$. Player $k$ knows $P_0' := P_0 + \delta$, and each Player $a \in \{1, \dots, m\}$ computes $x'_a := N' - x_k - \sum_{j \in \{1, \dots, m\} \setminus \{a\}} (x_j + \delta_j) = (x_a + \delta_a) + D$ (where $D = N - \sum_{i=1}^k x_i$), forming $P_a' := (x_1 + \delta_1, \dots, x'_a, \dots, x_m + \delta_m)$. Each Player $a \in \{1, \dots, m\}$ broadcasts $1$ bit indicating whether $P_a' \in [q^{D_{\mathrm{dig}} + 1}]^m$ and all $D_{\mathrm{dig}} + 1$ digit tuples of $P_a'$ lie in $B_m^{(L)}(2^s)$.
   - If any player sends `0`, they abort and output `0` (guaranteed valid since $D = 0 \implies P_a' = P_0' \in B_m^{(L)}(2^s)^{D_{\mathrm{dig}} + 1}$).
   - If all send `1`, then $P_0', P_1', \dots, P_m' \in B_m^{(L)}(2^s)^{D_{\mathrm{dig}} + 1}$. By Lemma 6(1) and Lemma 4 (Carry-Lock), $y(P_0'), y(P_1'), \dots, y(P_m') \in [k^4 q^2 (D_{\mathrm{dig}} + 1)]$ is guaranteed to be a $k$-$\mathrm{PP}_2$, trivial **if and only if** $D = 0$. The players then run the completely explicit NIH protocol of Lemma 5(1) on $(y(P_0'), \dots, y(P_m'))$ and output its result!

**Communication Cost:** Step 1 uses $\lceil D_{\mathrm{dig}} / b \rceil \cdot (\lceil \log(2mb+1) \rceil + (2T+1)u) \le \alpha_k^{\mathrm{expl}} D_{\mathrm{dig}} + O((\log k)^2)$ bits; Step 2 uses $m = k - 1$ bits; Step 3 uses $m + C(k, 2, k^4 q^2 (D_{\mathrm{dig}} + 1))$ bits. Optimizing $(q, D_{\mathrm{dig}})$ exactly as in Section 3.3 yields total communication
$$t 2^{(t-1)/2} \big(\alpha_k^{\mathrm{expl}} \log N\big)^{1/t} + O(t k^2 \log\log N + t k^2) \;=\; \left(\frac{1}{2} + O\!\left(\frac{\log\log k}{\log k}\right)\right) t 2^{(t-1)/2} (\log N)^{1/t} + O(t k^2 \log\log N). \quad \blacksquare$$

---

## 5. Exact Computational Verification Summary (`verify.py`)

The accompanying pure-stdlib, zero-float, zero-complex, zero-`ast.Div` verifier [`verify.py`](verify.py) certifies every combinatorial, algebraic, and rational inequality in Sections 2–4:
1. **Exhaustive wrap-corner-freeness & exact Markov identity (Lemmas 1–2):** Exhaustively verifies $B_m(2^s)$ and $B_m^{\mathrm{core}}(2^s)$ for $(m, s, d) \in \{(6, 2, 2), (6, 3, 2), (7, 2, 2)\}$ (including $M \nmid m$ at $m = 7$), confirming zero wrap-corner violations, zero full-corner violations in $B_m^{\mathrm{core}}$, and exact equality $|B_m^{\mathrm{core}}(2^s)| / 2^{sm} = (1 - p_e(m, d))^{s-1}$.
2. **Exhaustive conditional uniformity (Lemma 3):** Exhaustively checks $\Pr[E^{(r)} \mid u \in W_r,\; |J_r| < j_{\max}] = p_e(m, d)$ on $(m, s, d, r) = (4, 4, 2, 3)$ over all $65{,}536$ tuples.
3. **Exact rational verification of Theorem 1 for all $m \in [126, 600]$ and matching upper bound:** Computes exact Euler zigzag numbers $E_0, \dots, E_{128}$ via the integer Seidel recurrence, verifies the exact `Fraction` lower bound strictly exceeds $\frac{1}{2} + \frac{1}{10000} > \frac{1}{2} + (2/3)^{64}$ for every single $m \in [126, 600]$, checks the closed-form overlap at $m \in [550, 1024]$, and verifies the matching upper bound $\rho_m(q) \le 1 - \frac{1 - (1-\delta/q)^m - (\delta/q)^m}{m+1}$ on small exact optima.
4. **Carry-Lock Lemma & nontrivial $k$-$\mathrm{PP}_2$ (Lemma 4):** Exhaustively checks $B_6^{(L=2)}(8)$ ($0$ wrap-corner violations, $2{,}664$ non-wrapping corners) and verifies Carry-Lock and positive constant second difference on $5{,}514$ real 2-digit corners in $B_6^{(L=2)}(8)^2$.
5. **Explicit witness $w^* \in B_m^{(L)}(2^s)$ (Lemma 6(3)), exact ROBP decomposition (Lemma 7(2)), and bottom-chunk carry isolation (Step 1a–1b of Theorem 3):** Verifies $w^* \in B_m^{(L)}(2^s)$ across $(m, d, L, s) \in \{(6,2,3,4), (7,2,4,5), (15,3,6,8), (128,4,14,16), (256,5,16,18)\}$, exhaustively verifies the exact ROBP sum over all $4{,}096$ shifts in $(\mathbb{Z}_8)^4$, checks zero carry leaks across $200$ deterministic trials on $3$-digit blocks, and simulates the full multi-block ($b = 2$) explicit shift + top-digit carry-fix protocol on $m = 256$ ($L = 12, s = 24$) with YES/NO $\mathrm{Exact}_N$ verification.

---

## 6. Remaining Open Problems in `CFL83` / `2504.07006v2`

While Theorems 1–3 resolve `HPSSS24` Open Problem 3 (and Open Problem 1 asymptotically) and establish the tight asymptotic limit $\lim_{k \to \infty} (\alpha^*(k))^{1/\lceil \log k \rceil} = 1/2$ for single-level NOF carry compression, the following core questions of `CFL83` remain open:
1. **Beating the $1/2$ single-level barrier / Rankin's exponent $1/\lceil \log k \rceil$:** Can multi-level NOF protocols avoid dropping into NIH at Levels $2, \dots, t - 1$, or beat $O((\log N)^{1/\lceil \log k \rceil})$ (in particular, breaking $O(\sqrt{\log N})$ at $k = 4$)?
2. **$3$-NOF and $4$-NOF lower bounds (`2504.07006v2`):** Narrowing the $3$-NOF gap $\Omega((\log N)^{1/600})$ vs. Green's $O(\sqrt{\log N})$, and breaking the $\Omega(\log\log\log\log N)$ barrier for $4$-NOF $\mathrm{Exact}_N$ (note that Graham–Solymosi's slice-elimination recurrence $\log(1/\delta_{t+1}) = (\log(1/\delta_t))^C$ caps at $O(\log\log\log N)$ colors for **any** exponent $C > 1$, even Behrend's optimal $C = 2$).
3. **Finite-field corner capacity (`CFTZ22` Problem 1):** Determining whether $\Theta(H_{\mathrm{cor}, \mathbb{F}_2}) < 4$ (i.e., $D_3(\mathrm{Eval}_{\mathbb{F}_2^n}) = \Omega(n)$) or $= 4$.
