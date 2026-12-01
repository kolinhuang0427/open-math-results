# Refutation of Question `que:reducibility-needed` (`arXiv:1607.04679v3`, `schnorr_noncomp_meas.tex` `L1083–1092`)

**Verdict:** **NO (Disproved in full generality across all computable metric spaces $\mathbb{X}$ and all finite Borel measures $\mu \in \mathcal{M}_{<\infty}(\mathbb{X})$).**

We construct an explicit pair $(a, b) \in 2^{\mathbb{N}} \times 2^{\mathbb{N}}$ such that:
1. $a$ does **not** uniformly compute $b$ (in the sense of Definition~\ref{def:uniform-comp}, `schnorr_noncomp_meas.tex` `L1051–1057`), yet
2. for **every** computable metric space $\mathbb{X}$ (compact or non-compact) and **every** finite Borel measure $\mu \in \mathcal{M}_{<\infty}(\mathbb{X})$,
   $$\mathrm{SR}_\mu^a \subseteq \mathrm{SR}_\mu^b.$$

This refutes the conjecture at `L1083–1085` and answers `Question~\ref{que:reducibility-needed}` (`L1088–1092`) negatively.

---

## 1. Construction of the Separating Pair $(a, b) \in 2^{\mathbb{N}} \times 2^{\mathbb{N}}$

We build $a = \bigcup_{e=0}^{\infty} \sigma_e \in 2^{\mathbb{N}}$ and $b \in 2^{\mathbb{N}}$ inductively by stages $e = 0, 1, 2, \dots$, maintaining integer positions $0 = q_0 < q_1 < q_2 < \dots$ with $|\sigma_e| = q_e$.

Let $\{(K_e, f_e)\}_{e \in \mathbb{N}}$ enumerate all pairs consisting of an effectively closed ($\Pi^0_1$) subset $K_e \subseteq 2^{\mathbb{N}}$ and a partial computable map $f_e : 2^{\mathbb{N}} \rightharpoonup 2^{\mathbb{N}}$ (`Def~\ref{def:uniform-comp}`, `L1051–1057`; note `L1054` has the evident typo $f : K \to \mathbb{A}$ for $f : K \to \mathbb{B}$ as used in `Prop~\ref{prop:reducible-oracles}` `L1074`, and here $\mathbb{A} = \mathbb{B} = 2^{\mathbb{N}}$).

**Stage $e$:** Given $\sigma_e \in \{0,1\}^{q_e}$, set $z_e := \sigma_e 0^\omega \in 2^{\mathbb{N}}$.
- **Case 1 ($z_e \notin K_e$):** Because $K_e$ is closed, there exists $d_e \ge 1$ such that $[\sigma_e 0^{d_e}] \cap K_e = \varnothing$. Choose any such $d_e \ge 1$ and set $c_e := 0$.
- **Case 2 ($z_e \in K_e$ and $f_e$ is not total/computable on $K_e$):** Set $d_e := 1$ and $c_e := 0$.
- **Case 3 ($z_e \in K_e$ and $f_e : K_e \to 2^{\mathbb{N}}$ is computable):** Let $v_e := f_e(z_e)(q_e) \in \{0, 1\}$. By continuity of $f_e$ on $K_e$ at $z_e$, there exists $d_e \ge 1$ such that for every $a' \in K_e \cap [\sigma_e 0^{d_e}]$, $f_e(a')(q_e) = v_e$. Set $c_e := 1 - v_e$.

In all cases, define $m_e := q_e + d_e$, $\sigma_{e+1} := \sigma_e 0^{d_e} 1 c_e$, and $q_{e+1} := m_e + 2 = q_e + d_e + 2$. Put $a := \bigcup_{e=0}^\infty \sigma_e \in 2^{\mathbb{N}}$, and define $b \in 2^{\mathbb{N}}$ by:
$$b(q_e) := c_e \quad (e \ge 0), \qquad b(n) := 0 \quad (n \notin \{q_0, q_1, \dots\}).$$

### Lemma 1 ($a$ does not uniformly compute $b$)
Suppose $(K_e, f_e)$ were a witness that $a$ uniformly computes $b$, so $K_e \subseteq 2^{\mathbb{N}}$ is $\Pi^0_1$, $f_e : K_e \to 2^{\mathbb{N}}$ is computable, $a \in K_e$, and $f_e(a) = b$. At stage $e$, since $a \in [\sigma_e 0^{d_e}]$, Case 1 is impossible ($a \in K_e$), Case 2 is impossible ($f_e$ is computable on $K_e$), and in Case 3 we have $f_e(a)(q_e) = v_e \neq 1 - v_e = c_e = b(q_e)$, contradicting $f_e(a) = b$. $\square$

### Lemma 2 (Constant-width truth-table trace of size $\le 2$)
There is a computable map $(a', L) \mapsto T_L(a') \subseteq \{0,1\}^L$ (depending only on $a' \upharpoonright (L + 2)$) such that:
1. $|T_L(a')| \in \{1, 2\}$ for **all** $a' \in 2^{\mathbb{N}}$ and **all** $L \in \mathbb{N}$, and
2. $b \upharpoonright L \in T_L(a)$ for **all** $L \in \mathbb{N}$.

*Proof.* For $L = 0$, set $T_0(a') := \{\varepsilon\}$. For $L \ge 1$, scan $a' \upharpoonright (L+2)$ starting with $q = 0$ and empty prefix $p = \varepsilon$: while $q < L$, find the smallest $m \in \{q, q+1, \dots, L\}$ with $a'(m) = 1$.
- If such an $m \le L$ exists, note $m + 1 \le L + 1 < L + 2$; append bit $a'(m+1)$ followed by $\min(m+1, L-1) - q$ zeros to $p$, and update $q := m + 2$.
- If no $m \in \{q, \dots, L\}$ has $a'(m) = 1$, halt the loop and output the two strings $p \, 0 \, 0^{L-q-1}$ and $p \, 1 \, 0^{L-q-1}$ (total size $2$). If the loop finishes with $q \ge L$, output $\{p\}$ (size $1$).

To verify $b \upharpoonright L \in T_L(a)$: by induction on $e$, at the start of scanning $q = q_e < L$, all bits $a(q_e), \dots, a(m_e - 1)$ are $0$ (since $d_e \ge 1$) and $a(m_e) = 1$, $a(m_e+1) = c_e$. If $m_e \le L$, the scan finds $m = m_e$, emits $b(q_e) = c_e$ and $0$s on $(q_e, \min(m_e+1, L-1)]$, which agrees with $b$ because $q_{e+1} = m_e + 2$ and advances $q$ to $q_{e+1}$. If $m_e > L$, then $q_{e+1} = m_e + 2 > L + 2$, so $b(n) = 0$ for all $q_e < n < L$, and $b \upharpoonright L$ must equal one of the two outputs $p \, 0 \, 0^{L-q_e-1}$ or $p \, 1 \, 0^{L-q_e-1}$. $\square$

---

## 2. Proof that $\mathrm{SR}_\mu^a \subseteq \mathrm{SR}_\mu^b$ for All Spaces $\mathbb{X}$ and Measures $\mu$

Fix any computable metric space $\mathbb{X}$ (complete separable metric space with dense computable points $(x_i)_{i \in \mathbb{N}}$, `L388–404`), any $\mu_0 \in \mathcal{M}_{<\infty}(\mathbb{X})$, and any $x_0 \in \mathrm{SR}_{\mu_0}^a$. We prove $x_0 \in \mathrm{SR}_{\mu_0}^b$.

If $\mu_0 = 0$, Proposition~\ref{prop:.zero-meas} (`L761`) gives $\mathrm{SR}_0^a = \varnothing = \mathrm{SR}_0^b$, so the inclusion is vacuous. Assume $\mu_0 \neq 0$, fix $\alpha \in \mathbb{N}$ with $0 < \|\mu_0\| < \alpha$, and fix rational $r_0 > 0$ with $d(\mu_0, 0) > r_0$.

Suppose for contradiction that $x_0 \notin \mathrm{SR}_{\mu_0}^b$. Let $\{t_\nu^z\}_{z \in 2^{\mathbb{N}}, \nu \in \mathcal{M}_{<\infty}(\mathbb{X})}$ be a uniform Schnorr integral test (`Def~\ref{def:SR-noncomp-meas}`, `L690–700`) with $t_{\mu_0}^b(x_0) = \infty$.

### Step 1: Normalized increment decomposition (`lem:approx-below`)
Let $K_0' := \{\nu \in \mathcal{M}_{<\infty}(\mathbb{X}) : d(\nu, 0) \ge r_0\}$ and $K_0 := 2^{\mathbb{N}} \times K_0'$. Since $0 \notin K_0'$, by Remark~\ref{rem:normalized} (`L791–800`) we replace $t_\nu^z$ on $K_0$ with the normalized test $\tilde{t}_\nu^z(x) := (t_\nu^z(x) + 1) / \int_{\mathbb{X}} (t_\nu^z + 1)\, d\nu$, which still satisfies $\tilde{t}_{\mu_0}^b(x_0) = \infty$ (as $0 < \int_{\mathbb{X}} (t_{\mu_0}^b + 1)\, d\mu_0 < \infty$), has $\int_{\mathbb{X}} \tilde{t}_\nu^z\, d\nu = 1$, and satisfies $\tilde{t}_\nu^z(x) \ge g_0(z, \nu) > 0$ for the positive $x$-independent computable function $g_0(z, \nu) := \big(\int_{\mathbb{X}} (t_\nu^z + 1)\, d\nu\big)^{-1}$ on $K_0$. Applying the strictly increasing branch of Lemma~\ref{lem:approx-below} (`L847–889`: $f(r, z, \nu, x) = f_1(r, z, \nu, x) + (1 - 2^{-r}) g_0(z, \nu)$ with $f_1(r, z, \nu, x) \le r + 1$ by `L876`) and integral inversion $I^{-1}(r, z, \nu)$ (`L929–944`), we obtain a computable function $g : [0, 1) \times K_0 \times \mathbb{X} \to [0, \infty)$ such that $\tilde{t}_\nu^z(x) = \sup_{r \in [0, 1)} g(r, z, \nu, x)$,
$$g(r, z, \nu, x) \le I^{-1}(r, z, \nu) + 1 + g_0(z, \nu)$$
(since $1 - 2^{-I^{-1}} \le 1$), and $\int_{\mathbb{X}} g(r, z, \nu, x)\, d\nu(x) = r$ identically on $K_0$.

For $m \ge 1$ and $w \in \{0,1\}^*$, set
$$B_m(z, \nu, x) := g(1 - 2^{-2m}, z, \nu, x) - g(1 - 2^{-2(m-1)}, z, \nu, x) \ge 0, \qquad D_m(w, \nu, x) := \min_{z \in [w]} B_m(z, \nu, x),$$
and $M_m(w, \nu) := I^{-1}(1 - 2^{-2m}, w 0^\omega, \nu) + 1 + g_0(w 0^\omega, \nu) \ge 1$. Note $D_m(w, \nu, x)$ is computable on $K_0' \times \mathbb{X}$ (since $[w] \subseteq 2^{\mathbb{N}}$ is compact) and satisfies $0 \le D_m(w, \nu, x) \le B_m(w 0^\omega, \nu, x) \le M_m(w, \nu)$ (computable on $K_0'$, independent of $x$). Extending $D_m(w, \nu, x) / M_m(w, \nu) \in [0, 1]$ from the effectively closed set $K_0' \times \mathbb{X}$ to $\mathcal{M}_{<\infty}(\mathbb{X}) \times \mathbb{X}$ via Lemma~\ref{lem:Tietze} (`L893–899`, preserving values in $[0, 1]$), Lemma~\ref{lem:Portmanteau} (`\ref{enu:bounded-cont-integral}`, `L577–580` with constant bounds $0, 1$) implies $\nu \mapsto \int_{\mathbb{X}} \frac{D_m(w, \nu, x)}{M_m(w, \nu)}\, d\nu(x)$ is computable on $K_0'$; multiplying by $M_m(w, \nu)$ shows $\nu \mapsto \int_{\mathbb{X}} D_m(w, \nu, x)\, d\nu(x)$ is computable on $K_0'$ and satisfies:
$$\int_{\mathbb{X}} D_m(w, \nu, x)\, d\nu(x) \le \int_{\mathbb{X}} B_m(w 0^\omega, \nu, x)\, d\nu(x) = (1 - 2^{-2m}) - (1 - 2^{-2(m-1)}) = 3 \cdot 2^{-2m}$$
identically on $K_0'$, while $\sum_{m=1}^\infty B_m(b, \mu_0, x_0) = \tilde{t}_{\mu_0}^b(x_0) = \infty$.

### Step 2: Cauchy-name reduction (`thm:SR-name`) and compact localization
By Theorem~\ref{thm:SR-name} (`L2013–2023`, `(3) => (1)`), since $x_0 \in \mathrm{SR}_{\mu_0}^a$, there exists a Cauchy name $h_0 \in \mathbb{N}^{\mathbb{N}}$ for $(a, \mu_0) \in 2^{\mathbb{N}} \times \mathcal{M}_{<\infty}(\mathbb{X})$ such that
$$x_0 \in \mathrm{SR}_{\mu_0}^{h_0}.$$

Let $K_C \subseteq \mathbb{N}^{\mathbb{N}} \times \mathcal{M}_{<\infty}(\mathbb{X})$ be the effectively closed ($\Pi^0_1$) set of pairs $(h', \nu)$ such that $h'$ is a Cauchy name for $(a'(h'), \nu)$ (so $a'(h') \in 2^{\mathbb{N}}$, $\nu = \nu(h')$, and by computable coordinate projection a Cauchy name $\tilde{h}' \in \mathbb{N}^{\mathbb{N}}$ for $\nu$ are all computable from $h'$, cf. `Lem~\ref{lem:a.e.-basis-facts}` `L2122–2124`) and $d(\nu, 0) \ge r_0$, $\|\nu\| \le \alpha$. Clearly $(h_0, \mu_0) \in K_C$.

For each $j \ge 1$, apply Lemma~\ref{lem:a.e.-basis} (`L2099–2118`) via $\tilde{h}'$ restricted to triples $(i, q_1, q_2)$ with $0 < q_1 < q_2 \le 2^{-j}$ to obtain a computable-in-$h'$ sequence of $(h', \nu)$-basic balls $\{B_{j, i}^{h'} = B(p_{j, i}^{h'}, r_{j, i}^{h'})\}_{i \in \mathbb{N}}$ of radii $r_{j, i}^{h'} \le 2^{-j}$ covering $\mathbb{X}$ with $\nu(\partial B_{j, i}^{h'}) = 0$. By Lemma~\ref{lem:a.e.-basis-facts}(2) (`L2130–2133`) applied via $\tilde{h}'$, for each $N \in \mathbb{N}$ the quantity $m_{j,N}(h') := \nu\big(\mathbb{X} \setminus \bigcup_{i=0}^{N} \overline{B}_{j, i}^{h'}\big)$ is computable uniformly from $h'$, yielding stage-$s$ rational approximations $q_{j,N,s}(h') \in \mathbb{Q}$ with $|m_{j,N}(h') - q_{j,N,s}(h')| < 2^{-s}$. Fixing a computable enumeration of $\mathbb{N}^2$, dovetail over $(N, s) \in \mathbb{N}^2$ and let $N_j(h')$ be the component $N$ of the first pair $(N, s)$ satisfying $q_{j,N,s}(h') + 2^{-s} < 2^{-2j}$. Since $\{B_{j, i}^{h'}\}_{i \in \mathbb{N}}$ covers $\mathbb{X}$ and $\nu(\mathbb{X}) < \infty$, $\lim_{N \to \infty} m_{j,N}(h') = 0 < 2^{-2j}$, so the dovetailed search terminates on a finite prefix of $h'$ for every $(h', \nu) \in K_C$ and makes $(h', \nu) \mapsto N_j(h') \in \mathbb{N}$ computable on $K_C$ with
$$\nu\Big(\mathbb{X} \setminus \bigcup_{i=0}^{N_j(h')} \overline{B}_{j, i}^{h'}\Big) < 2^{-2j}.$$
Set $U_j^{h'} := \mathbb{X} \setminus \bigcup_{i=0}^{N_j(h')} \overline{B}_{j, i}^{h'}$. Each $U_j^{h'}$ is $\Sigma^0_1[h']$ open with $\nu(U_j^{h'}) < 2^{-2j}$ computable uniformly from $h'$, so $u_\nu^{h'}(x) := \sum_{j=1}^\infty 2^j \mathbf{1}_{U_j^{h'}}(x)$ is a uniform Schnorr integral test on $K_C$ ($\int u_\nu^{h'}\, d\nu \le \sum_{j=1}^\infty 2^{-j} = 1$, tail bounded uniformly by $2^{-J}$). By Theorem~\ref{thm:SR-over-K} (`L805–811`), $x_0 \in \mathrm{SR}_{\mu_0}^{h_0}$ gives $u_{\mu_0}^{h_0}(x_0) < \infty$, so there exists $j_0 \ge 1$ such that
$$x_0 \in C_{j_0}^{h_0} := \bigcap_{j \ge j_0} \bigcup_{i=0}^{N_j(h_0)} \overline{B}_{j, i}^{h_0}.$$

### Step 3: Computable modulus on the compact envelope $\tilde{C}_{j_0}^{h'}$
For every $(h', \nu) \in K_C$, define the $\Pi^0_1[h']$ finitely-branching tree $\mathcal{T}^{h'}$ of tuples $(i_{j_0}, \dots, i_J)$ ($0 \le i_j \le N_j(h')$) satisfying
$$d\big(p_{j, i_j}^{h'},\, p_{j+1, i_{j+1}}^{h'}\big) \le r_{j, i_j}^{h'} + r_{j+1, i_{j+1}}^{h'} \qquad (j_0 \le j < J).$$
Since $r_{j, i_j}^{h'} \le 2^{-j}$, every infinite path $(i_{j_0}, i_{j_0+1}, \dots) \in [\mathcal{T}^{h'}]$ satisfies $d(p_{J, i_J}^{h'}, p_{k, i_k}^{h'}) \le \sum_{j=J}^{k-1} 3 \cdot 2^{-j-1} < 3 \cdot 2^{-J}$ ($k > J$), hence converges in the complete metric space $\mathbb{X}$ to a limit $x \in \mathbb{X}$ with $d(x, p_{J, i_J}^{h'}) \le 3 \cdot 2^{-J}$. Let $\tilde{C}_{j_0}^{h'} \subseteq \mathbb{X}$ be the set of limits of paths in $[\mathcal{T}^{h'}]$. As the continuous image of the compact set $[\mathcal{T}^{h'}]$, $\tilde{C}_{j_0}^{h'}$ is **compact** in $\mathbb{X}$. Moreover, every $x \in C_{j_0}^{h'}$ has $i_j$ with $x \in \overline{B}_{j, i_j}^{h'}$, yielding a path in $[\mathcal{T}^{h'}]$ converging to $x$; in particular, $x_0 \in \tilde{C}_{j_0}^{h_0}$.

Fix $m \ge 1$. Uniformly from $h'$ (via computability of $B_m(\cdot, \nu(h'), \cdot)$ on $2^{\mathbb{N}} \times \mathbb{X}$), enumerate a sequence of basic open boxes $[u_t] \times B(x_{c_t}, \rho_t)$ ($u_t \in \{0,1\}^*$, $c_t \in \mathbb{N}$, $\rho_t \in \mathbb{Q}^+$) together with rationals $q_t \in \mathbb{Q}$ covering $2^{\mathbb{N}} \times \mathbb{X}$ such that $|B_m(z, \nu(h'), x) - q_t| < 2^{-m-2}$ on $[u_t] \times B(x_{c_t}, \rho_t)$ (hence oscillation $< 2^{-m-1} < 2^{-m}$). Dovetail over all 4-tuples $(L, J, J', s) \in \mathbb{N}^4$ with $J' \ge J \ge j_0$, certifying $(L, J, J', s)$ at stage $s$ iff for **every** tuple $\tau = (i_{j_0}, \dots, i_J)$ in the finite $h'$-computable product $\prod_{j=j_0}^J \{0, \dots, N_j(h')\}$ and every $w \in \{0,1\}^L$, **either**:
- **(a)** every extension $(i_{j_0}, \dots, i_J, \dots, i_{J'}) \in \prod_{j=j_0}^{J'} \{0, \dots, N_j(h')\}$ of $\tau$ is witnessed by stage-$s$ rational approximations from $h'$ to satisfy $d(p_{j, i_j}^{h'}, p_{j+1, i_{j+1}}^{h'}) > r_{j, i_j}^{h'} + r_{j+1, i_{j+1}}^{h'}$ for some $j_0 \le j < J'$ (so $\tau$ has no surviving descendants in $\mathcal{T}^{h'}$ at depth $J'$), **or**
- **(b)** there exists $t \le s$ with $u_t \preceq w$ such that $d(p_{J, i_J}^{h'}, x_{c_t}) + 4 \cdot 2^{-J} < \rho_t$ is witnessed by stage-$s$ rational approximations from $h'$ (so $[w] \times \overline{B}(p_{J, i_J}^{h'}, 3 \cdot 2^{-J}) \subseteq [u_t] \times B(x_{c_t}, \rho_t)$).

Such a certified 4-tuple exists for every $(h', \nu) \in K_C$: by compactness of $2^{\mathbb{N}} \times \tilde{C}_{j_0}^{h'}$, take a finite subcover $\{[u_{t_r}] \times B(x_r, \eta_r/2)\}_{r=1}^R$ inside the open cover $\{[u_t] \times B(x_{c_t}, \rho_t)\}$, where $\eta_r := \rho_{t_r} - d(x_r, x_{c_{t_r}}) > 0$ for points $(z_r, x_r) \in 2^{\mathbb{N}} \times \tilde{C}_{j_0}^{h'}$; choose $L := \max_r |u_{t_r}|$ and $J \ge j_0$ with $7 \cdot 2^{-J} < \frac{1}{2}\min_r \eta_r$ (so for every $(w, x) \in \{0,1\}^L \times \tilde{C}_{j_0}^{h'}$ and path $\tau$ converging to $x$, choosing $r$ with $(w 0^\omega, x) \in [u_{t_r}] \times B(x_r, \eta_r/2)$ gives $u_{t_r} \preceq w$ and $d(p_{J, i_J}^{h'}, x_{c_{t_r}}) + 4 \cdot 2^{-J} < 3 \cdot 2^{-J} + \eta_r/2 + (\rho_{t_r} - \eta_r) + 4 \cdot 2^{-J} < \rho_{t_r}$), and by König's Lemma pick $J' \ge J$ exceeding the extinction depth of every $\tau \in \prod_{j=j_0}^J \{0, \dots, N_j(h')\}$ that has no infinite path in $[\mathcal{T}^{h'}]$, then $s$ large enough to witness all conditions (a)–(b). Returning $L$ from the first certified 4-tuple $(L, J, J', s)$ defines a computable map $(h', \nu) \mapsto L_m(h') \in \mathbb{N}$ on $K_C$: for every $x \in \tilde{C}_{j_0}^{h'}$ (limit of a path in $[\mathcal{T}^{h'}]$), its depth-$J$ prefix cannot satisfy (a), so (b) holds for every $w \in \{0,1\}^{L_m(h')}$ and places $[w] \times \{x\} \subseteq [u_t] \times B(x_{c_t}, \rho_t)$, yielding
$$\forall x \in \tilde{C}_{j_0}^{h'},\ \forall z \in 2^{\mathbb{N}},\quad |B_m(z, \nu(h'), x) - D_m(z \upharpoonright L_m(h'), \nu(h'), x)| < 2^{-m}.$$

### Step 4: Contradiction via constant-width trace $T_L(a'(h'))$
Define on $K_C$:
$$s_\nu^{h'}(x) := \sum_{m=1}^\infty \sum_{w \in T_{L_m(h')}(a'(h'))} D_m(w, \nu, x).$$
By Lemma 2, $|T_{L_m(h')}(a'(h'))| \le 2$ identically on $K_C$, so for every $(h', \nu) \in K_C$ and every $m \ge 1$,
$$\int_{\mathbb{X}} \sum_{w \in T_{L_m(h')}(a'(h'))} D_m(w, \nu, x)\, d\nu(x) \le 2 \cdot 3 \cdot 2^{-2m} = 6 \cdot 2^{-2m}.$$
Because each finite partial sum is computable in $(h', \nu)$ and the tail $\sum_{m > M} 6 \cdot 2^{-2m} \le 2 \cdot 2^{-2M}$ converges uniformly on $K_C$, $(h', \nu) \mapsto \int_{\mathbb{X}} s_\nu^{h'}\, d\nu$ is computable on $K_C$, making $\{s_\nu^{h'}\}_{(h', \nu) \in K_C}$ a valid uniform Schnorr integral test restricted to $K_C$ (`Def~\ref{def:SR-unif-int-test-K}`, `L776–788`). Yet at $(h_0, \mu_0, x_0)$, since $x_0 \in \tilde{C}_{j_0}^{h_0}$ and $b \upharpoonright L_m(h_0) \in T_{L_m(h_0)}(a)$ for all $m \ge 1$,
$$s_{\mu_0}^{h_0}(x_0) \ge \sum_{m=1}^\infty D_m\big(b \upharpoonright L_m(h_0), \mu_0, x_0\big) \ge \sum_{m=1}^\infty \big(B_m(b, \mu_0, x_0) - 2^{-m}\big) = \infty.$$
By Theorem~\ref{thm:SR-over-K}, $x_0 \notin \mathrm{SR}_{\mu_0}^{h_0}$, contradicting $x_0 \in \mathrm{SR}_{\mu_0}^{h_0}$. Hence $x_0 \in \mathrm{SR}_{\mu_0}^b$. $\square$

---

## 3. Structural Context (Sharp Compact vs Non-Compact Dichotomy)

In `notes/scout-6-probe.md`, we also record why the naive $a = \emptyset$ / computably traceable candidate pair fails on all effectively compact spaces $\mathbb{X}$ (and all computable measures on arbitrary $\mathbb{X}$), yet **does** separate on the non-compact space $\mathbb{X} = \mathbb{N}^{\mathbb{N}} \times 2^{\mathbb{N}}$ with $\mu = \delta_h \times \lambda$ for an appropriate $(b, h)$ (refuting Step (3) of the Hilbert-cube pullback). Consequently, $(a, b)$ above — leveraging a constant-width truth-table trace $|T_L(a')| \le 2$ with $b \not\le_{tt} a$ rather than $\emptyset$-traceability — is essential to collapse **both** compact and non-compact spaces $\mathbb{X}$ simultaneously.
