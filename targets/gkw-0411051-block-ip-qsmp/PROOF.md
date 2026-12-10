# Unconditional Quantum SMP Lower Bound for the Block-IP Promise Function

**Target:** `targets/gkw-0411051-block-ip-qsmp`  
**Primary Source:** Dmitry Gavinsky, Julia Kempe, and Ronald de Wolf, *"Quantum Communication Cannot Simulate a Public Coin"*, `arXiv:quant-ph/0411051` (8 Nov 2004), §1 (L166–170) & §4 (`\label{secfpcharacterization}`, L525–546); cf. *CCC 2006* (`quant-ph/0603173`, DOI `10.1109/ccc.2006.39`).

---

## Executive Summary

In `arXiv:quant-ph/0411051` (§4), Gavinsky, Kempe, and de Wolf introduced the two-party **block inner product** (`block-IP`) promise Boolean function $f_{m,d}$ on $n = md$ input bits per player ($d = \log_2 n$, $m = n / \log_2 n$), where Alice receives $x = (x^1, \dots, x^m) \in (\{0,1\}^d)^m$, Bob receives $y = (y^1, \dots, y^m) \in (\{0,1\}^d)^m$, and the promise guarantees that there exists $b \in \{0,1\}$ with $\mathrm{IP}_d(x^i, y^i) = b$ for at least $\frac{2}{3}m$ blocks $i \in [m]$. They observed that $R^{\parallel,\mathrm{pub}}(f) \le 2\log_2 n$, proved that every *repeated quantum fingerprinting* protocol requires $\Omega(n)$ qubits (via Forster's margin bound), and conjectured that *all* unentangled, no-public-coin quantum simultaneous message passing (SMP) protocols require $Q^\parallel(f) = \Omega(\sqrt{n})$ qubits.

Whereas `quant-ph/0511013` (*STOC 2006*) established an exponential separation $R^{\parallel,\mathrm{pub}}$ vs $Q^\parallel$ for a *relational* problem, Gavinsky–Ito–Wang (*CCC 2013*, `arXiv:1210.1535`) established a promise-function separation only for $k \ge 3$ players (explicitly remarking that the two-player promise-function case *"remains wide open"*), and Arunachalam–Girish (*CCC 2023*, `arXiv:2306.01233`) separated *entanglement-assisted* $R^{\parallel,*}$ from $Q^{\parallel,*}$, the two-party `block-IP` promise function and the two-party $R^{\parallel,\mathrm{pub}}$ vs $Q^\parallel$ separation for a promise Boolean function remained open for 22 years.

We prove an unconditional, completely self-contained lower bound for arbitrary bounded-error quantum SMP protocols (arbitrary mixed states, arbitrary joint referee POVM, no public coin, no shared entanglement):

- **Main Theorem (Theorem 1):** For all integers $m \ge 1$ and $d \ge 2$, every promise threshold $\theta \in (\frac{1}{2}, 1)$, and every quantum SMP protocol computing $f_{m,d,\theta}$ with worst-case error $\varepsilon \in [0, \frac{1}{2})$ using Hilbert spaces of dimensions $d_A, d_B \ge 1$ ($q_A := \log_2 d_A$, $q_B := \log_2 d_B$ qubits),
  $$1 - 2\varepsilon \;\le\; (6 + 4\sqrt{2})(\ln 2)\sqrt{\frac{q_A q_B}{2^{d-2}}} \;+\; \frac{(\ln 2)^2}{1 - \theta}\cdot \frac{q_A q_B}{m}.$$
- **Corollary 1 (`quant-ph/0411051` §4 parameters: $\theta = \frac{2}{3}$, $\varepsilon = \frac{1}{3}$, $d = \log_2 n \ge 2$, $m = n/\log_2 n$):**
  $$Q^\parallel_{1/3}(f) \;\ge\; \min\!\left(\frac{\sqrt{n}}{6(6+4\sqrt{2})\ln 2},\; \frac{\sqrt{2}}{3\ln 2}\sqrt{\frac{n}{\log_2 n}}\right) = \Omega\!\left(\sqrt{\frac{n}{\log n}}\right).$$
  This establishes an unconditional **exponential separation** $R^{\parallel,\mathrm{pub}}(f) \le 2\log_2 n$ vs $Q^\parallel(f) = \Omega(\sqrt{n/\log n})$ for Gavinsky–Kempe–de Wolf's explicit two-party promise Boolean function `block-IP`.

**Scope transparency:** Theorem 1 resolves the exponential separation $R^{\parallel,\mathrm{pub}}(f) = O(\log n)$ vs $Q^\parallel(f) = \tilde{\Omega}(\sqrt{n})$ for `block-IP`, matching Gavinsky–Kempe–de Wolf's conjectured $\Omega(\sqrt{n})$ bound up to a single $\sqrt{\log n}$ factor (and the classical private-coin birthday upper bound $O(\sqrt{n\log n})$ up to a $\log n$ factor). In Section 6 (Proposition 6), we prove an explicit classical single-block barrier explaining precisely why any proof that decouples via single-block mutual information $(\delta, \eta, D)$ hits $\sqrt{n/\log n}$, leaving the removal of the final $\sqrt{\log n}$ factor cleanly isolated.

---

## 1. Formal Model, Problem Statement, and Main Results

### 1.1 The Block-IP Promise Function

For an integer $d \ge 1$, the binary inner product function $\mathrm{IP}_d : \{0,1\}^d \times \{0,1\}^d \to \{0,1\}$ is defined by
$$\mathrm{IP}_d(a, b) := \langle a, b \rangle := \sum_{j=1}^d a_j b_j \bmod 2.$$

**Definition 1 (`block-IP` promise function $f_{m,d,\theta}$).** Let $m \ge 1$ and $d \ge 2$ be integers and let $\theta \in (\frac{1}{2}, 1)$. Inputs are $x = (x^1, \dots, x^m) \in (\{0,1\}^d)^m$ for Alice and $y = (y^1, \dots, y^m) \in (\{0,1\}^d)^m$ for Bob (total input length $n = md$ bits per party). The promise domain $\mathcal{D}_{m,d,\theta} = \mathcal{D}^{(0)}_{m,d,\theta} \sqcup \mathcal{D}^{(1)}_{m,d,\theta} \subseteq (\{0,1\}^d)^m \times (\{0,1\}^d)^m$ is given by
$$\mathcal{D}^{(b)}_{m,d,\theta} := \left\{ (x, y) : \bigl|\{i \in [m] : \mathrm{IP}_d(x^i, y^i) = b\}\bigr| \ge \theta m \right\} \qquad (b \in \{0,1\}),$$
and $f_{m,d,\theta}(x, y) := b$ for $(x, y) \in \mathcal{D}^{(b)}_{m,d,\theta}$. Since $\theta > \frac{1}{2}$, $\mathcal{D}^{(0)}_{m,d,\theta} \cap \mathcal{D}^{(1)}_{m,d,\theta} = \emptyset$, so $f_{m,d,\theta}$ is well-defined.

In `arXiv:quant-ph/0411051` §4 (L528–531), $\theta = \frac{2}{3}$, $d = \log_2 n$, and $m = n / \log_2 n$. (For arbitrary integers $n \ge 4$ not satisfying $d = \log_2 n \mid n$, one takes $d = \lfloor \log_2 n \rfloor \ge 2$ and $m = \lfloor n / d \rfloor \ge 1$, padding unused bits arbitrarily.)

### 1.2 The Quantum SMP Model ($Q^\parallel_\varepsilon$)

A **quantum simultaneous message passing (SMP) protocol** $\Pi$ (without shared randomness or prior entanglement) with message dimensions $d_A, d_B \in \mathbb{Z}_{\ge 1}$ consists of:
- an encoding $x \mapsto \rho_x \in \mathcal{D}(\mathcal{H}_A)$ by Alice into density operators on a complex Hilbert space $\mathcal{H}_A$ with $\dim \mathcal{H}_A = d_A$ (communicating $q_A := \log_2 d_A$ qubits; when $d_A = 2^{k_A}$, $q_A = k_A$ qubits),
- an encoding $y \mapsto \sigma_y \in \mathcal{D}(\mathcal{H}_B)$ by Bob into density operators on $\mathcal{H}_B$ with $\dim \mathcal{H}_B = d_B$ (communicating $q_B := \log_2 d_B$ qubits), and
- a two-outcome POVM $\{M, I - M\}$ ($0 \preceq M \preceq I$) on $\mathcal{H}_A \otimes \mathcal{H}_B$ performed by the referee, outputting $1$ with probability $\operatorname{Tr}(M (\rho_x \otimes \sigma_y))$ and $0$ with probability $1 - \operatorname{Tr}(M (\rho_x \otimes \sigma_y))$.

Note that private randomness of Alice and Bob is already subsumed by allowing $\rho_x, \sigma_y$ to be arbitrary *mixed* states. The protocol $\Pi$ computes $f_{m,d,\theta}$ with **worst-case error at most $\varepsilon \in [0, \frac{1}{2})$** if
$$\operatorname{Tr}\bigl(M (\rho_x \otimes \sigma_y)\bigr) \le \varepsilon \quad \forall (x, y) \in \mathcal{D}^{(0)}_{m,d,\theta}, \qquad \operatorname{Tr}\bigl(M (\rho_x \otimes \sigma_y)\bigr) \ge 1 - \varepsilon \quad \forall (x, y) \in \mathcal{D}^{(1)}_{m,d,\theta}.$$
The total communication cost of $\Pi$ is $q_A + q_B$, and $Q^\parallel_\varepsilon(f_{m,d,\theta})$ denotes the infimum of $q_A + q_B$ over all such protocols.

### 1.3 Main Theorem and Corollaries

**Theorem 1 (Main Quantum SMP Lower Bound for `block-IP`).** *Let $m \ge 1$, $d \ge 2$, $\theta \in (\frac{1}{2}, 1)$, and $\varepsilon \in [0, \frac{1}{2})$. Every unentangled, no-public-coin quantum SMP protocol computing $f_{m,d,\theta}$ with worst-case error at most $\varepsilon$ using message spaces of dimensions $d_A, d_B \ge 1$ ($q_A = \log_2 d_A$, $q_B = \log_2 d_B$) satisfies*
$$1 - 2\varepsilon \;\le\; (6 + 4\sqrt{2})(\ln 2)\sqrt{\frac{q_A q_B}{2^{d-2}}} \;+\; \frac{(\ln 2)^2}{1 - \theta}\cdot \frac{q_A q_B}{m}.$$

**Corollary 1 (Exact `quant-ph/0411051` §4 Parameters).** *Set $\theta = \frac{2}{3}$ and $\varepsilon = \frac{1}{3}$. For every $n \ge 4$ with $d = \log_2 n \in \mathbb{Z}_{\ge 2}$ and $m = n / \log_2 n \in \mathbb{Z}_{\ge 1}$,*
$$Q^\parallel_{1/3}(f_{m,d,2/3}) \;\ge\; \min\!\left(\frac{\sqrt{n}}{6(6 + 4\sqrt{2})\ln 2},\; \frac{\sqrt{2}}{3\ln 2}\sqrt{\frac{n}{\log_2 n}}\right) \;\ge\; \min\!\left(\frac{206}{10000}\sqrt{n},\; \frac{680}{1000}\sqrt{\frac{n}{\log_2 n}}\right) = \Omega\!\left(\sqrt{\frac{n}{\log n}}\right).$$
*In contrast, $R^{\parallel,\mathrm{pub}}_{1/3}(f_{m,d,2/3}) \le 2\log_2 n$ (Alice and Bob pick a uniformly random $i \in [m]$ via the public coin and send $x^i$ and $y^i$). Thus `block-IP` yields an exponential separation between $R^{\parallel,\mathrm{pub}}$ and $Q^\parallel$ for a two-party promise Boolean function.*

**Corollary 2 (General Integer $n \ge 4$ with Floor Rounding).** *For every integer $n \ge 4$, setting $d = \lfloor \log_2 n \rfloor \ge 2$, $m = \lfloor n / d \rfloor \ge 1$, $\theta = \frac{2}{3}$, and $\varepsilon = \frac{1}{3}$ (so $2^d > n/2$ and $m \ge \frac{n}{2\log_2 n}$ for $n \ge 8$, while $m \ge 1$ for $4 \le n \le 7$),*
$$Q^\parallel_{1/3}(f_{m,d,2/3}) \;\ge\; \min\!\left(\frac{\sqrt{n}}{6\sqrt{2}(6 + 4\sqrt{2})\ln 2},\; \frac{\sqrt{2}}{3\ln 2}\sqrt{m}\right) = \Omega\!\left(\sqrt{\frac{n}{\log n}}\right).$$

---

## 2. Preliminaries and Quantum Information Lemmas

Throughout, for a linear operator $A$ on a finite-dimensional complex Hilbert space $\mathcal{H}$, we use:
- the **trace norm** $\|A\|_1 := \operatorname{Tr}\sqrt{A^\dagger A} = \sum_k s_k(A)$,
- the **Hilbert–Schmidt (Frobenius) norm** $\|A\|_2 := \sqrt{\operatorname{Tr}(A^\dagger A)} = \sqrt{\sum_k s_k(A)^2}$, and
- the **operator norm** $\|A\|_{\mathrm{op}} := \max_k s_k(A)$,

where $s_k(A)$ are the singular values of $A$. Note that $\|A \otimes B\|_1 = \|A\|_1 \|B\|_1$ and that if $A \succeq 0$ then $\|A\|_1 = \operatorname{Tr}(A)$.

We record two elementary operator inequalities (proved in two lines each for completeness):
1. **Trace–operator duality:** For any operators $E, A$ on $\mathcal{H}$, let $A = U|A|$ be a polar decomposition ($U$ unitary, $|A| = \sqrt{A^\dagger A} = \sum_k s_k |v_k\rangle\langle v_k|$). Then
   $$|\operatorname{Tr}(E A)| = \left|\sum_k s_k \langle v_k| E U |v_k\rangle\right| \le \sum_k s_k \|E U\|_{\mathrm{op}} = \|E\|_{\mathrm{op}} \|A\|_1.$$
2. **Schatten Cauchy–Schwarz:** For any operators $A, B$ on $\mathcal{H}$, taking a polar decomposition $AB = U|AB|$ and applying Cauchy–Schwarz to the Hilbert–Schmidt inner product $\langle X, Y \rangle_{\mathrm{HS}} := \operatorname{Tr}(X^\dagger Y)$ gives
   $$\|AB\|_1 = \operatorname{Tr}(U^\dagger A B) = \langle A^\dagger U, B \rangle_{\mathrm{HS}} \le \|A^\dagger U\|_2 \|B\|_2 = \|A\|_2 \|B\|_2.$$

To avoid carrying $\ln 2$ factors until the final step, we work internally in **nats**: for density operators $\rho, \sigma \in \mathcal{D}(\mathcal{H})$, define the von Neumann entropy $S_{\mathrm{nats}}(\rho) := -\operatorname{Tr}(\rho \ln \rho)$ (with $0 \ln 0 := 0$) and quantum relative entropy
$$D_{\mathrm{nats}}(\rho \| \sigma) := \begin{cases} \operatorname{Tr}(\rho(\ln \rho - \ln \sigma)) & \text{if } \operatorname{supp}(\rho) \subseteq \operatorname{supp}(\sigma), \\ +\infty & \text{otherwise.} \end{cases}$$
In bits, $S_{\mathrm{bits}} = S_{\mathrm{nats}} / \ln 2$ and $D_{\mathrm{bits}} = D_{\mathrm{nats}} / \ln 2$.

### Lemma 1 (Quantum Hellinger–Relative Entropy Inequality)

*For any density operators $\rho, \sigma \in \mathcal{D}(\mathcal{H})$ with $\operatorname{supp}(\rho) \subseteq \operatorname{supp}(\sigma)$,*
$$0 \;\le\; \|\sqrt{\rho} - \sqrt{\sigma}\|_2^2 \;=\; 2\bigl(1 - \operatorname{Tr}(\sqrt{\rho}\sqrt{\sigma})\bigr) \;\le\; \min\bigl(2,\; D_{\mathrm{nats}}(\rho \| \sigma)\bigr).$$

*Proof.* First, since $\sqrt{\rho}, \sqrt{\sigma} \succeq 0$ and $\operatorname{Tr}(\rho) = \operatorname{Tr}(\sigma) = 1$,
$$\|\sqrt{\rho} - \sqrt{\sigma}\|_2^2 = \operatorname{Tr}\bigl((\sqrt{\rho} - \sqrt{\sigma})^2\bigr) = \operatorname{Tr}(\rho) + \operatorname{Tr}(\sigma) - 2\operatorname{Tr}(\sqrt{\rho}\sqrt{\sigma}) = 2\bigl(1 - \operatorname{Tr}(\sqrt{\rho}\sqrt{\sigma})\bigr).$$
Because $\operatorname{Tr}(\sqrt{\rho}\sqrt{\sigma}) = \operatorname{Tr}(\rho^{1/4}\sigma^{1/2}\rho^{1/4}) = \|\sigma^{1/4}\rho^{1/4}\|_2^2 \ge 0$, we immediately have $0 \le \|\sqrt{\rho} - \sqrt{\sigma}\|_2^2 \le 2$.

For the relative entropy bound, let $N := \dim \mathcal{H}$, let $\rho = \sum_{i=1}^N p_i |e_i\rangle\langle e_i|$ and $\sigma = \sum_{j=1}^N q_j |f_j\rangle\langle f_j|$ be spectral decompositions in orthonormal bases $\{|e_i\rangle\}$ and $\{|f_j\rangle\}$ of $\mathcal{H}$, and set $U_{ij} := |\langle e_i | f_j \rangle|^2 \ge 0$. Because both bases are orthonormal, $\sum_j U_{ij} = 1$ for all $i$ and $\sum_i U_{ij} = 1$ for all $j$. Define the Nussbaum–Szkoła classical distributions on $[N] \times [N]$:
$$P(i, j) := U_{ij} p_i \ge 0, \qquad Q(i, j) := U_{ij} q_j \ge 0.$$
Then $\sum_{i,j} P(i,j) = \sum_i p_i = 1$ and $\sum_{i,j} Q(i,j) = \sum_j q_j = 1$. Whenever $P(i,j) > 0$, we have $p_i > 0$ and $\langle e_i | f_j \rangle \neq 0$; since $\operatorname{supp}(\rho) \subseteq \operatorname{supp}(\sigma)$, this forces $q_j > 0$ and hence $Q(i,j) > 0$, with $Q(i,j)/P(i,j) = q_j/p_i$. Directly evaluating both traces in these eigenbases gives
$$\operatorname{Tr}(\sqrt{\rho}\sqrt{\sigma}) = \sum_{i,j} U_{ij}\sqrt{p_i q_j} = \sum_{i,j} \sqrt{P(i,j)Q(i,j)},$$
$$D_{\mathrm{nats}}(\rho \| \sigma) = \sum_{i: p_i > 0} p_i \ln p_i - \sum_{i: p_i > 0} \sum_{j: U_{ij} > 0} U_{ij} p_i \ln q_j = \sum_{(i,j): P(i,j) > 0} P(i,j) \ln \frac{P(i,j)}{Q(i,j)}.$$
Now apply the elementary inequality $\ln r \le r - 1$ (valid for all $r > 0$) to $r = \sqrt{Q(i,j)/P(i,j)}$ for each pair with $P(i,j) > 0$:
$$\frac{1}{2} \ln \frac{Q(i,j)}{P(i,j)} = \ln \sqrt{\frac{Q(i,j)}{P(i,j)}} \;\le\; \sqrt{\frac{Q(i,j)}{P(i,j)}} - 1.$$
Multiplying both sides by $2 P(i,j) > 0$ and rearranging yields
$$2 P(i,j) - 2\sqrt{P(i,j)Q(i,j)} \;\le\; P(i,j) \ln \frac{P(i,j)}{Q(i,j)}.$$
Notice that for pairs with $P(i,j) = 0$, the left-hand side is $0 - 0 = 0$ and the right-hand side is $0$ (by convention $0 \ln(0/Q) = 0$). Summing over all $(i,j) \in [N] \times [N]$ gives
$$2\bigl(1 - \operatorname{Tr}(\sqrt{\rho}\sqrt{\sigma})\bigr) = \sum_{i,j} \bigl(2P(i,j) - 2\sqrt{P(i,j)Q(i,j)}\bigr) \;\le\; \sum_{(i,j): P(i,j) > 0} P(i,j)\ln\frac{P(i,j)}{Q(i,j)} = D_{\mathrm{nats}}(\rho \| \sigma). \qquad \square$$

### Lemma 2 (Chain Rule and Superadditivity for Independent Classical Inputs)

*Let $Z = (Z^1, \dots, Z^m)$ be mutually independent finite classical random variables and let $z \mapsto \rho_z \in \mathcal{D}(\mathcal{H}_A)$ map $Z$ to a quantum register $A$ of dimension $d_A \ge 1$. For any subset $T \subseteq [m]$ and realization $z_T$ of $Z_T$, define the conditional marginal state $\bar{\rho}_{z_T} := \mathbb{E}_{Z_{[m]\setminus T}}[\rho_{z_T, Z_{[m]\setminus T}}]$ (with $\bar{\rho}_\emptyset := \mathbb{E}_Z[\rho_Z]$). For any disjoint subsets $S, R \subseteq [m]$, define the conditional quantum mutual information in nats by*
$$I_{\mathrm{nats}}(Z_R : A \mid Z_S) := \mathbb{E}_{z_S, z_R}\!\left[ D_{\mathrm{nats}}\bigl(\bar{\rho}_{z_{S \cup R}} \,\big\|\, \bar{\rho}_{z_S}\bigr) \right],$$
*and write $I_{\mathrm{nats}}(Z^j : A \mid Z_S) := I_{\mathrm{nats}}(Z_{\{j\}} : A \mid Z_S)$. Then:*
1. *(Holevo / chain rule for any ordered list $G = (i_1, \dots, i_{m'})$ of distinct indices in $[m]$):*
   $$\sum_{t=1}^{m'} I_{\mathrm{nats}}\bigl(Z^{i_t} : A \,\big|\, Z_{S_{<t}}\bigr) = I_{\mathrm{nats}}(Z_G : A) \;\le\; \ln d_A, \qquad \text{where } S_{<t} := \{i_1, \dots, i_{t-1}\}.$$
2. *(Superadditivity over any remaining set $R \subseteq [m] \setminus S$):*
   $$\sum_{j \in R} I_{\mathrm{nats}}(Z^j : A \mid Z_S) \;\le\; I_{\mathrm{nats}}(Z_R : A \mid Z_S) \;\le\; \ln d_A.$$

*Proof.* First observe the Holevo $\chi$-identity: for any classical-quantum ensemble $\{p(w), \tau_w\}$ with average $\bar{\tau} = \sum_w p(w)\tau_w$, since $\operatorname{supp}(\tau_w) \subseteq \operatorname{supp}(\bar{\tau})$ whenever $p(w) > 0$,
$$\sum_w p(w) D_{\mathrm{nats}}(\tau_w \| \bar{\tau}) = \sum_w p(w)\operatorname{Tr}(\tau_w \ln \tau_w) - \operatorname{Tr}\!\left(\Bigl(\sum_w p(w)\tau_w\Bigr)\ln\bar{\tau}\right) = S_{\mathrm{nats}}(\bar{\tau}) - \sum_w p(w) S_{\mathrm{nats}}(\tau_w).$$
Applying this to $I_{\mathrm{nats}}(Z^{i_t} : A \mid Z_{S_{<t}})$ gives $\mathbb{E}_{z_{S_{<t}}}[S_{\mathrm{nats}}(\bar{\rho}_{z_{S_{<t}}})] - \mathbb{E}_{z_{S_{\le t}}}[S_{\mathrm{nats}}(\bar{\rho}_{z_{S_{\le t}}})]$, where $S_{\le t} = S_{<t} \cup \{i_t\}$. Summing over $t = 1, \dots, m'$ telescopes directly to
$$S_{\mathrm{nats}}(\bar{\rho}_\emptyset) - \mathbb{E}_{z_G}[S_{\mathrm{nats}}(\bar{\rho}_{z_G})] = I_{\mathrm{nats}}(Z_G : A).$$
Since $S_{\mathrm{nats}}(\bar{\rho}_{z_G}) \ge 0$ and every density operator on $\mathcal{H}_A$ satisfies $S_{\mathrm{nats}}(\bar{\rho}_\emptyset) \le \ln d_A$ (by Jensen's inequality on the concave function $x \mapsto -x \ln x$ applied to the $d_A$ eigenvalues of $\bar{\rho}_\emptyset$), we obtain (1).

For (2), enumerate $R = \{j_1, \dots, j_r\}$ and set $R_{<s} := \{j_1, \dots, j_{s-1}\}$. By the exact same telescoping sum conditioned on each $z_S$,
$$I_{\mathrm{nats}}(Z_R : A \mid Z_S) = \sum_{s=1}^r I_{\mathrm{nats}}(Z^{j_s} : A \mid Z_{S \cup R_{<s}}) = \mathbb{E}_{z_S}[S_{\mathrm{nats}}(\bar{\rho}_{z_S})] - \mathbb{E}_{z_{S \cup R}}[S_{\mathrm{nats}}(\bar{\rho}_{z_{S \cup R}})] \le \ln d_A.$$
Fix $s \in [r]$ and any realization $(z_S, z^{j_s})$. Because $Z^{j_s}$ and $Z_{R_{<s}}$ are independent, $\bar{\rho}_{z_{S \cup \{j_s\}}} = \mathbb{E}_{z_{R_{<s}}}[\bar{\rho}_{z_{S \cup R_{<s} \cup \{j_s\}}}]$ and $\bar{\rho}_{z_S} = \mathbb{E}_{z_{R_{<s}}}[\bar{\rho}_{z_{S \cup R_{<s}}}]$. By **joint convexity of quantum relative entropy** (Lieb 1973; Lieb–Ruskai 1973; Nielsen–Chuang Theorem 11.12),
$$D_{\mathrm{nats}}\bigl(\bar{\rho}_{z_{S \cup \{j_s\}}} \,\big\|\, \bar{\rho}_{z_S}\bigr) = D_{\mathrm{nats}}\!\left(\mathbb{E}_{z_{R_{<s}}}\bigl[\bar{\rho}_{z_{S \cup R_{<s} \cup \{j_s\}}}\bigr] \,\Big\|\, \mathbb{E}_{z_{R_{<s}}}\bigl[\bar{\rho}_{z_{S \cup R_{<s}}}\bigr]\right) \;\le\; \mathbb{E}_{z_{R_{<s}}}\!\left[ D_{\mathrm{nats}}\bigl(\bar{\rho}_{z_{S \cup R_{<s} \cup \{j_s\}}} \,\big\|\, \bar{\rho}_{z_{S \cup R_{<s}}}\bigr) \right].$$
Taking the expectation over $z_S$ and $z^{j_s}$ gives $I_{\mathrm{nats}}(Z^{j_s} : A \mid Z_S) \le I_{\mathrm{nats}}(Z^{j_s} : A \mid Z_{S \cup R_{<s}})$. Summing over $s = 1, \dots, r$ proves (2). $\square$

---

## 3. Two-Bit Balanced Masking and Exact Maximal Correlation

Fix $d \ge 2$ and write $d'' := d - 2 \ge 0$ and $D := 2^{d''} \ge 1$. (When $d = 2$, $d'' = 0$, $\{0,1\}^0 = \{\emptyset\}$ has size $D = 1$, and the empty inner product is $\langle \emptyset, \emptyset \rangle := 0$.)

### 3.1 Two-Bit Masked Input Space and Block Distributions

Restrict Alice's and Bob's $d$-bit blocks to the structured subspaces
$$\mathcal{X}_1 := \bigl\{ (1, s, a) : s \in \{0,1\},\; a \in \{0,1\}^{d''} \bigr\}, \qquad \mathcal{Y}_1 := \bigl\{ (r, 1, c) : r \in \{0,1\},\; c \in \{0,1\}^{d''} \bigr\},$$
each identified bijectively with $\{0,1\} \times \{0,1\}^{d''}$ of cardinality $2D$. For every $x^i = (1, s, a) \in \mathcal{X}_1$ and $y^i = (r, 1, c) \in \mathcal{Y}_1$, the $d$-bit inner product is
$$\mathrm{IP}_d(x^i, y^i) = (1 \cdot r) \oplus (s \cdot 1) \oplus \langle a, c \rangle = s \oplus r \oplus \langle a, c \rangle.$$
For each $b \in \{0,1\}$, define the single-block distribution $\pi_b$ on $\mathcal{X}_1 \times \mathcal{Y}_1$ by sampling $s \in \{0,1\}$ and $a, c \in \{0,1\}^{d''}$ independently and uniformly at random, and setting $r := b \oplus s \oplus \langle a, c \rangle$. Let $U_{\mathrm{block}}$ denote the uniform product distribution on $\mathcal{X}_1 \times \mathcal{Y}_1$.

**Proposition 1 (Exact Masking Identities).** *For every $d \ge 2$ and $b \in \{0,1\}$:*
1. *(Exact support):* $\mathrm{IP}_d(x^i, y^i) = b$ for every $(x^i, y^i) \in \operatorname{supp}(\pi_b)$.
2. *(Exact probability mass and Fourier difference):* For all $(s, a) \in \mathcal{X}_1$ and $(r, c) \in \mathcal{Y}_1$,
   $$\pi_b\bigl((s,a),(r,c)\bigr) = \frac{1}{2D^2}\mathbf{1}\bigl[s \oplus r \oplus \langle a, c \rangle = b\bigr] = \frac{1}{4D^2}\Bigl(1 + (-1)^{b + s + r + \langle a, c \rangle}\Bigr),$$
   and hence
   $$\pi_b\bigl((s,a),(r,c)\bigr) - U_{\mathrm{block}}\bigl((s,a),(r,c)\bigr) = \frac{(-1)^b}{4D^2}(-1)^{s + r + \langle a, c \rangle}.$$
3. *(Exact uniform marginals, including at $0^{d''}$):* The marginal of $(s, a)$ under $\pi_b$ is uniform on $\mathcal{X}_1$, and the marginal of $(r, c)$ under $\pi_b$ is uniform on $\mathcal{Y}_1$.

*Proof.* Property (1) is immediate from $s \oplus r \oplus \langle a, c \rangle = b$. For (2), $1 + (-1)^{b + s + r + \langle a, c \rangle}$ equals $2$ when $s \oplus r \oplus \langle a, c \rangle = b$ and $0$ otherwise; dividing by $4D^2 = |\mathcal{X}_1||\mathcal{Y}_1|$ yields the probability mass of $\pi_b$, and subtracting $U_{\mathrm{block}} = \frac{1}{4D^2}$ gives the Fourier difference. For (3), summing $\pi_b((s,a),(r,c))$ over $(r, c)$ uses $\sum_{r \in \{0,1\}} (-1)^r = 0$, yielding $\frac{2D}{4D^2} = \frac{1}{2D}$ for every $(s, a)$ (including $a = 0^{d''}$); symmetrically, summing over $(s, a)$ uses $\sum_{s \in \{0,1\}} (-1)^s = 0$, yielding $\frac{1}{2D}$ for every $(r, c)$ (including $c = 0^{d''}$). $\square$

*(Remark: Fixing one bit to $1$ on Alice's side and one bit to $1$ on Bob's side is essential: fixing only one bit would leave $r = b$ deterministic at $c = 0^{d''}$, breaking uniform marginals and introducing a $c = 0$ bias term. Two-bit masking makes both marginals identically uniform for all $d \ge 2$.)*

### 3.2 Exact Spectral Decomposition of $T_b^\top T_b$ and Tensor Maximal Correlation

For $b \in \{0,1\}$, let $L_2(\mathcal{X}_1)$ and $L_2(\mathcal{Y}_1)$ be equipped with the uniform expectation inner product $\langle f, g \rangle := \mathbb{E}[f g]$, and define the conditional expectation operator $T_b : L_2(\mathcal{X}_1) \to L_2(\mathcal{Y}_1)$ by
$$(T_b h)(r, c) := \mathbb{E}_{(s,a) \sim \pi_b(\cdot \mid r, c)}[h(s, a)] = \mathbb{E}_{s, a}\!\left[\bigl(1 + (-1)^{b + s + r + \langle a, c \rangle}\bigr) h(s, a)\right].$$
Its adjoint $T_b^\top : L_2(\mathcal{Y}_1) \to L_2(\mathcal{X}_1)$ is $(T_b^\top g)(s, a) = \mathbb{E}_{r, c}\!\left[\bigl(1 + (-1)^{b + s + r + \langle a, c \rangle}\bigr) g(r, c)\right]$. Define two orthogonal projections on $L_2(\mathcal{X}_1)$:
$$(J_{2D} h)(s, a) := \mathbb{E}_{s', a'}[h(s', a')], \qquad (P_{\mathrm{odd}} h)(s, a) := (-1)^s \cdot \frac{h(0, a) - h(1, a)}{2}.$$

**Lemma 3 (Exact Tensor Maximal Correlation of $\pi_b^{\otimes k}$).** *Let $d \ge 2$, $D = 2^{d-2} \ge 1$, and $b \in \{0,1\}$.*
1. *On $L_2(\mathcal{X}_1)$, the projections $J_{2D}$ and $P_{\mathrm{odd}}$ are orthogonal ($J_{2D}^2 = J_{2D}$, $P_{\mathrm{odd}}^2 = P_{\mathrm{odd}}$, $J_{2D} P_{\mathrm{odd}} = P_{\mathrm{odd}} J_{2D} = 0$, self-adjoint), and*
   $$T_b^\top T_b \;=\; J_{2D} + \frac{1}{D} P_{\mathrm{odd}}.$$
   *In particular, the singular values of $T_b$ are $1$ (multiplicity $1$, on constant functions), $D^{-1/2}$ (multiplicity $D$, on $\operatorname{im}(P_{\mathrm{odd}})$), and $0$ (multiplicity $D - 1$).*
2. *For every integer $k \ge 1$ and any functions $f \in L_2(\mathcal{X}_1^k)$ and $g \in L_2(\mathcal{Y}_1^k)$,*
   $$\left| \mathbb{E}_{(X, Y) \sim \pi_b^{\otimes k}}[f(X) g(Y)] - \mathbb{E}[f(X)] \mathbb{E}[g(Y)] \right| \;\le\; \frac{1}{\sqrt{D}} \sqrt{\operatorname{Var}(f(X)) \cdot \operatorname{Var}(g(Y))},$$
   *where all expectations and variances of $f(X)$ and $g(Y)$ alone are under the uniform marginals.*
3. *Consequently, for every integer $k \ge 0$ and any functions $u : \mathcal{X}_1^k \to [0, 2]$ and $v : \mathcal{Y}_1^k \to [0, 2]$,*
   $$\mathbb{E}_{(X, Y) \sim \pi_b^{\otimes k}}[u(X) v(Y)] \;\le\; \mathbb{E}[u(X)] \mathbb{E}[v(Y)] \;+\; \frac{2}{\sqrt{D}} \sqrt{\mathbb{E}[u(X)] \cdot \mathbb{E}[v(Y)]}.$$

*Proof.* For (1), decompose any $h \in L_2(\mathcal{X}_1)$ as $h(s, a) = h_+(a) + (-1)^s h_-(a)$, where $h_+(a) := \frac{1}{2}(h(0, a) + h(1, a))$ and $h_-(a) := \frac{1}{2}(h(0, a) - h(1, a))$. Clearly $J_{2D} h = \mathbb{E}_a[h_+(a)]$ and $P_{\mathrm{odd}} h = (-1)^s h_-(a)$; since $\mathbb{E}_s[(-1)^s] = 0$, $J_{2D}$ and $P_{\mathrm{odd}}$ are self-adjoint projections with $J_{2D} P_{\mathrm{odd}} = P_{\mathrm{odd}} J_{2D} = 0$. Computing $(T_b h)(r, c)$ using $\mathbb{E}_s[(-1)^s] = 0$ gives
$$(T_b h)(r, c) = \mathbb{E}_a[h_+(a)] + (-1)^{b+r} \mathbb{E}_a\!\left[(-1)^{\langle a, c \rangle} h_-(a)\right] = \mathbb{E}_a[h_+(a)] + (-1)^{b+r} \widehat{h_-}(c),$$
where $\widehat{h_-}(c) := \frac{1}{D}\sum_{a \in \{0,1\}^{d''}} (-1)^{\langle a, c \rangle} h_-(a)$. Applying $T_b^\top$ and using $\mathbb{E}_r[(-1)^r] = 0$ yields
$$(T_b^\top T_b h)(s, a) = \mathbb{E}_{a'}[h_+(a')] + (-1)^s \mathbb{E}_c\!\left[(-1)^{\langle a, c \rangle} \widehat{h_-}(c)\right].$$
By Fourier inversion on $\{0,1\}^{d''}$,
$$\mathbb{E}_c\!\left[(-1)^{\langle a, c \rangle} \widehat{h_-}(c)\right] = \frac{1}{D^2} \sum_{a' \in \{0,1\}^{d''}} h_-(a') \underbrace{\sum_{c \in \{0,1\}^{d''}} (-1)^{\langle a \oplus a', c \rangle}}_{= D \cdot \mathbf{1}[a' = a]} = \frac{1}{D} h_-(a).$$
Hence $T_b^\top T_b h = J_{2D} h + \frac{1}{D} P_{\mathrm{odd}} h$ for all $h$, proving (1). (This identity holds verbatim even at $d = 2, D = 1$, where $\operatorname{im}(P_{\mathrm{odd}}) = \mathbb{R}(-1)^s$ has dimension $1$, $D - 1 = 0$, and $T_b^\top T_b = J_2 + P_{\mathrm{odd}} = I_2$.)

For (2), let $k \ge 1$. Under $\pi_b^{\otimes k}$, the conditional expectation operator is $T_b^{\otimes k}$, and by (1),
$$(T_b^{\otimes k})^\top (T_b^{\otimes k}) = \left(J_{2D} + \frac{1}{D} P_{\mathrm{odd}}\right)^{\otimes k} = \sum_{J \subseteq [k]} \frac{1}{D^{|J|}} Q_J,$$
where $Q_J := \bigotimes_{t=1}^k \bigl(P_{\mathrm{odd}} \text{ if } t \in J \text{ else } J_{2D}\bigr)$. Since $J_{2D}$ and $P_{\mathrm{odd}}$ are orthogonal projections with $J_{2D} P_{\mathrm{odd}} = 0$, the $2^k$ operators $\{Q_J\}_{J \subseteq [k]}$ are pairwise orthogonal projections ($Q_J Q_{J'} = \delta_{J,J'} Q_J$), with $Q_\emptyset = J_{(2D)^k}$ projecting onto constant functions. Let $\tilde{f} := f - \mathbb{E}[f]$ and $\tilde{g} := g - \mathbb{E}[g]$. Then $Q_\emptyset \tilde{f} = 0$, so
$$\|T_b^{\otimes k} \tilde{f}\|_2^2 = \langle \tilde{f}, (T_b^{\otimes k})^\top T_b^{\otimes k} \tilde{f} \rangle = \sum_{\emptyset \ne J \subseteq [k]} \frac{1}{D^{|J|}} \|Q_J \tilde{f}\|_2^2 \;\le\; \frac{1}{D} \sum_{\emptyset \ne J \subseteq [k]} \|Q_J \tilde{f}\|_2^2 \;\le\; \frac{1}{D} \|\tilde{f}\|_2^2.$$
Because $\pi_b^{\otimes k}$ has uniform marginals on $\mathcal{X}_1^k$ and $\mathcal{Y}_1^k$,
$$\mathbb{E}_{\pi_b^{\otimes k}}[f(X) g(Y)] - \mathbb{E}[f(X)]\mathbb{E}[g(Y)] = \mathbb{E}_{\pi_b^{\otimes k}}[\tilde{f}(X) \tilde{g}(Y)] = \langle T_b^{\otimes k} \tilde{f}, \tilde{g} \rangle.$$
By Cauchy–Schwarz, $|\langle T_b^{\otimes k} \tilde{f}, \tilde{g} \rangle| \le \|T_b^{\otimes k} \tilde{f}\|_2 \|\tilde{g}\|_2 \le D^{-1/2} \|\tilde{f}\|_2 \|\tilde{g}\|_2 = D^{-1/2}\sqrt{\operatorname{Var}(f)\operatorname{Var}(g)}$, proving (2).

For (3), if $k = 0$ then $u, v \in [0, 2]$ are constants and $\mathbb{E}[uv] = uv = \mathbb{E}[u]\mathbb{E}[v]$, so the inequality holds trivially. If $k \ge 1$, since $u(x) \in [0, 2]$ implies $u(x)^2 \le 2 u(x)$ pointwise, we have
$$0 \;\le\; \operatorname{Var}(u) = \mathbb{E}[u^2] - (\mathbb{E}[u])^2 \;\le\; \mathbb{E}[u^2] \;\le\; 2 \mathbb{E}[u],$$
and similarly $0 \le \operatorname{Var}(v) \le 2\mathbb{E}[v]$ (holding even when $\mathbb{E}[u] = 0$ or $\mathbb{E}[v] = 0$). Substituting these bounds into (2) yields
$$\mathbb{E}_{\pi_b^{\otimes k}}[u v] \;\le\; \mathbb{E}[u]\mathbb{E}[v] + \frac{1}{\sqrt{D}}\sqrt{(2\mathbb{E}[u])(2\mathbb{E}[v])} = \mathbb{E}[u]\mathbb{E}[v] + \frac{2}{\sqrt{D}}\sqrt{\mathbb{E}[u]\mathbb{E}[v]}. \qquad \square$$

---

## 4. Single-Block Quantum Inner-Product Trace-Norm Lemma

**Lemma 4 (Single-Block Quantum IP Trace-Norm Bound).** *Let $d \ge 2$, $d'' = d - 2 \ge 0$, and $D = 2^{d''} \ge 1$. Let $\{\rho_{s, a}\}_{(s,a) \in \mathcal{X}_1} \subset \mathcal{D}(\mathcal{H}_A)$ and $\{\sigma_{r, c}\}_{(r,c) \in \mathcal{Y}_1} \subset \mathcal{D}(\mathcal{H}_B)$ be arbitrary families of density operators, with averages $\bar{\rho} := \mathbb{E}_{s, a}[\rho_{s, a}]$ and $\bar{\sigma} := \mathbb{E}_{r, c}[\sigma_{r, c}]$. Define the Hellinger deviations*
$$\Delta_{s, a} := \sqrt{\rho_{s, a}} - \sqrt{\bar{\rho}}, \qquad \Gamma_{r, c} := \sqrt{\sigma_{r, c}} - \sqrt{\bar{\sigma}},$$
*and their mean squared Hilbert–Schmidt norms*
$$u := \mathbb{E}_{s, a}\!\left[\|\Delta_{s, a}\|_2^2\right] \in [0, 2], \qquad v := \mathbb{E}_{r, c}\!\left[\|\Gamma_{r, c}\|_2^2\right] \in [0, 2].$$
*Then the single-block correlation operator*
$$W := \mathbb{E}_{s, a, r, c}\!\left[(-1)^{s + r + \langle a, c \rangle} \, \rho_{s, a} \otimes \sigma_{r, c}\right]$$
*satisfies*
$$\|W\|_1 \;\le\; (4 + 4\sqrt{2})\sqrt{\frac{u v}{D}} \;+\; u v.$$

*Proof.* By Lemma 1, $\|\Delta_{s,a}\|_2^2 \in [0, 2]$ and $\|\Gamma_{r,c}\|_2^2 \in [0, 2]$ pointwise, so $u, v \in [0, 2]$. Averaging over $s$ and $r$ first gives
$$W = \mathbb{E}_{a, c \in \{0,1\}^{d''}}\!\left[(-1)^{\langle a, c \rangle} \, \phi_a \otimes \tau_c\right],$$
where $\phi_a := \frac{1}{2}(\rho_{0,a} - \rho_{1,a})$ and $\tau_c := \frac{1}{2}(\sigma_{0,c} - \sigma_{1,c})$.

From $\sqrt{\rho_{s,a}} = \sqrt{\bar{\rho}} + \Delta_{s,a}$, squaring yields the exact algebraic identity
$$\rho_{s, a} - \bar{\rho} = \sqrt{\bar{\rho}}\,\Delta_{s, a} + \Delta_{s, a}\sqrt{\bar{\rho}} + \Delta_{s, a}^2.$$
Subtracting $s = 1$ from $s = 0$ and dividing by $2$ (the $\bar{\rho}$ terms cancel) gives
$$\phi_a = \underbrace{\bigl(\sqrt{\bar{\rho}}\,\Delta_a + \Delta_a\sqrt{\bar{\rho}}\bigr)}_{=: L_a} + \Xi_a, \qquad \text{where } \Delta_a := \frac{\Delta_{0,a} - \Delta_{1,a}}{2},\quad \Xi_a := \frac{\Delta_{0,a}^2 - \Delta_{1,a}^2}{2}.$$
Symmetrically, on Bob's side,
$$\tau_c = \underbrace{\bigl(\sqrt{\bar{\sigma}}\,\Gamma_c + \Gamma_c\sqrt{\bar{\sigma}}\bigr)}_{=: L'_c} + \Lambda_c, \qquad \text{where } \Gamma_c := \frac{\Gamma_{0,c} - \Gamma_{1,c}}{2},\quad \Lambda_c := \frac{\Gamma_{0,c}^2 - \Gamma_{1,c}^2}{2}.$$

Define $f_a := \frac{1}{2}(\|\Delta_{0,a}\|_2^2 + \|\Delta_{1,a}\|_2^2) \in [0, 2]$ and $g_c := \frac{1}{2}(\|\Gamma_{0,c}\|_2^2 + \|\Gamma_{1,c}\|_2^2) \in [0, 2]$, so $\mathbb{E}_a[f_a] = u$ and $\mathbb{E}_c[g_c] = v$. Observe four pointwise bounds:
1. By the parallelogram law $\|X - Y\|_2^2 \le 2(\|X\|_2^2 + \|Y\|_2^2)$,
   $$\|\Delta_a\|_2^2 = \frac{1}{4}\|\Delta_{0,a} - \Delta_{1,a}\|_2^2 \le \frac{1}{2}\bigl(\|\Delta_{0,a}\|_2^2 + \|\Delta_{1,a}\|_2^2\bigr) = f_a, \qquad \|\Gamma_c\|_2^2 \le g_c.$$
2. Since $\Delta_{s,a}$ is Hermitian, $\Delta_{s,a}^2 \succeq 0$ satisfies $\|\Delta_{s,a}^2\|_1 = \operatorname{Tr}(\Delta_{s,a}^2) = \|\Delta_{s,a}\|_2^2$; hence by the triangle inequality,
   $$\|\Xi_a\|_1 \le \frac{1}{2}\bigl(\|\Delta_{0,a}^2\|_1 + \|\Delta_{1,a}^2\|_1\bigr) = f_a, \qquad \|\Lambda_c\|_1 \le g_c.$$
3. Since $f_a, g_c \in [0, 2]$, $f_a^2 \le 2 f_a$ and $g_c^2 \le 2 g_c$, so $\mathbb{E}_a[f_a^2] \le 2u$ and $\mathbb{E}_c[g_c^2] \le 2v$.
4. Define the operator-valued Fourier transforms on $\{0,1\}^{d''}$:
   $$\widehat{\Delta}(c) := \mathbb{E}_a\!\left[(-1)^{\langle a, c \rangle} \Delta_a\right], \qquad \widehat{\Gamma}(a) := \mathbb{E}_c\!\left[(-1)^{\langle a, c \rangle} \Gamma_c\right].$$
   By operator Parseval's identity,
   $$\mathbb{E}_c\!\left[\|\widehat{\Delta}(c)\|_2^2\right] = \frac{1}{D^3}\sum_{a, a' \in \{0,1\}^{d''}} \operatorname{Tr}(\Delta_a^\dagger \Delta_{a'}) \underbrace{\sum_{c \in \{0,1\}^{d''}} (-1)^{\langle a \oplus a', c \rangle}}_{= D \cdot \mathbf{1}[a = a']} = \frac{1}{D}\mathbb{E}_a\!\left[\|\Delta_a\|_2^2\right] \le \frac{u}{D},$$
   and symmetrically $\mathbb{E}_a[\|\widehat{\Gamma}(a)\|_2^2] \le \frac{v}{D}$.

Also note that for any operator $X$ on $\mathcal{H}_A$, Schatten Cauchy–Schwarz and $\|\sqrt{\bar{\rho}}\|_2 = \sqrt{\operatorname{Tr}(\bar{\rho})} = 1$ give
$$\|\sqrt{\bar{\rho}}\,X + X\sqrt{\bar{\rho}}\|_1 \le \|\sqrt{\bar{\rho}}\,X\|_1 + \|X\sqrt{\bar{\rho}}\|_1 \le 2\|\sqrt{\bar{\rho}}\|_2 \|X\|_2 = 2\|X\|_2,$$
and identically $\|\sqrt{\bar{\sigma}}\,Y + Y\sqrt{\bar{\sigma}}\|_1 \le 2\|Y\|_2$ for any operator $Y$ on $\mathcal{H}_B$.

Now expand $W = W_{LL} + W_{LQ} + W_{QL} + W_{QQ}$ according to $\phi_a = L_a + \Xi_a$ and $\tau_c = L'_c + \Lambda_c$, and bound each of the four terms using the triangle inequality for $\|\cdot\|_1$ and scalar Cauchy–Schwarz:

- **Term 1 ($L \otimes L'$):** Summing over $a$ inside gives $W_{LL} = \mathbb{E}_c\bigl[(\sqrt{\bar{\rho}}\widehat{\Delta}(c) + \widehat{\Delta}(c)\sqrt{\bar{\rho}}) \otimes L'_c\bigr]$, so
  $$\|W_{LL}\|_1 \le \mathbb{E}_c\!\left[\bigl(2\|\widehat{\Delta}(c)\|_2\bigr)\bigl(2\|\Gamma_c\|_2\bigr)\right] \le 4\sqrt{\mathbb{E}_c[\|\widehat{\Delta}(c)\|_2^2] \cdot \mathbb{E}_c[\|\Gamma_c\|_2^2]} \le 4\sqrt{\frac{u v}{D}}.$$
- **Term 2 ($L \otimes Q'$):** Summing over $a$ inside gives $W_{LQ} = \mathbb{E}_c\bigl[(\sqrt{\bar{\rho}}\widehat{\Delta}(c) + \widehat{\Delta}(c)\sqrt{\bar{\rho}}) \otimes \Lambda_c\bigr]$, so
  $$\|W_{LQ}\|_1 \le \mathbb{E}_c\!\left[2\|\widehat{\Delta}(c)\|_2 \cdot g_c\right] \le 2\sqrt{\mathbb{E}_c[\|\widehat{\Delta}(c)\|_2^2] \cdot \mathbb{E}_c[g_c^2]} \le 2\sqrt{\frac{u}{D} \cdot 2v} = 2\sqrt{2}\sqrt{\frac{u v}{D}}.$$
- **Term 3 ($Q \otimes L'$):** Summing over $c$ inside gives $W_{QL} = \mathbb{E}_a\bigl[\Xi_a \otimes (\sqrt{\bar{\sigma}}\widehat{\Gamma}(a) + \widehat{\Gamma}(a)\sqrt{\bar{\sigma}})\bigr]$, so
  $$\|W_{QL}\|_1 \le \mathbb{E}_a\!\left[f_a \cdot 2\|\widehat{\Gamma}(a)\|_2\right] \le 2\sqrt{\mathbb{E}_a[f_a^2] \cdot \mathbb{E}_a[\|\widehat{\Gamma}(a)\|_2^2]} \le 2\sqrt{2u \cdot \frac{v}{D}} = 2\sqrt{2}\sqrt{\frac{u v}{D}}.$$
- **Term 4 ($Q \otimes Q'$):** Directly by the triangle inequality over $(a, c)$,
  $$\|W_{QQ}\|_1 \le \mathbb{E}_{a, c}\!\left[\|\Xi_a\|_1 \|\Lambda_c\|_1\right] \le \mathbb{E}_a[f_a]\,\mathbb{E}_c[g_c] = u v.$$

Summing the four bounds via $\|W\|_1 \le \|W_{LL}\|_1 + \|W_{LQ}\|_1 + \|W_{QL}\|_1 + \|W_{QQ}\|_1$ yields
$$\|W\|_1 \;\le\; (4 + 4\sqrt{2})\sqrt{\frac{u v}{D}} \;+\; u v. \qquad \square$$

---

## 5. Greedy Block Ordering, Hybrid Telescoping, and Proof of Theorem 1

### 5.1 Protocol-Dependent Greedy Block Selection

Consider any quantum SMP protocol $\Pi = (\{\rho_x\}, \{\sigma_y\}, M)$ computing $f_{m,d,\theta}$ with worst-case error $\varepsilon \in [0, \frac{1}{2})$, with message dimensions $d_A, d_B \ge 1$. Restrict Alice's inputs to $\mathcal{X}_1^m$ and Bob's inputs to $\mathcal{Y}_1^m$, and let $U := U_{\mathrm{block}}^{\otimes m}$ be the uniform product distribution on $\mathcal{X}_1^m \times \mathcal{Y}_1^m$, under which Alice's blocks $X = (X^1, \dots, X^m)$ and Bob's blocks $Y = (Y^1, \dots, Y^m)$ are mutually independent and uniform.

Let $Q_A := \ln d_A = (\ln 2) q_A \ge 0$ and $Q_B := \ln d_B = (\ln 2) q_B \ge 0$.

**Degenerate case ($Q_A = 0$ or $Q_B = 0$):** If $d_A = 1$, then $\rho_x \equiv [1]$ is constant for all $x \in \mathcal{X}_1^m$. Fixing $G = \{1, \dots, m'\}$ with $m' = \lceil \theta m \rceil$ and defining $\mu_b$ by $\pi_b$ on $G$ and $U_{\mathrm{block}}$ on $[m] \setminus G$, every $(x, y) \in \operatorname{supp}(\mu_b)$ lies in $\mathcal{D}^{(b)}_{m,d,\theta}$ (Proposition 1(1)), yet Bob's marginal under $\mu_0$ and $\mu_1$ is identically uniform on $\mathcal{Y}_1^m$ (Proposition 1(3)), so $\mathbb{E}_{\mu_0}[\rho_x \otimes \sigma_y] = [1] \otimes \mathbb{E}_{Y \sim \mathrm{unif}}[\sigma_Y] = \mathbb{E}_{\mu_1}[\rho_x \otimes \sigma_y]$, contradicting $\varepsilon < \frac{1}{2}$. The case $d_B = 1$ is symmetric. Thus $Q_A > 0$ and $Q_B > 0$.

**Lemma 5 (Greedy Block Ordering).** *Assume $Q_A > 0$ and $Q_B > 0$, and set $m' := \lceil \theta m \rceil \in \{1, \dots, m\}$. There exists an ordered tuple $G = (i_1, i_2, \dots, i_{m'})$ of $m'$ distinct indices in $[m]$ such that, letting $S_{<t} := \{i_1, \dots, i_{t-1}\}$, $\bar{\delta}_t := I_{\mathrm{nats}}(X^{i_t} : A \mid X_{S_{<t}})$, and $\bar{\eta}_t := I_{\mathrm{nats}}(Y^{i_t} : B \mid Y_{S_{<t}})$ under $U$, we have:*
$$\sum_{t=1}^{m'} \bar{\delta}_t \;\le\; Q_A, \qquad \sum_{t=1}^{m'} \bar{\eta}_t \;\le\; Q_B, \qquad \text{and} \qquad \sum_{t=1}^{m'} \bar{\delta}_t \bar{\eta}_t \;\le\; \frac{Q_A Q_B}{(1 - \theta) m}.$$

*Proof.* Construct $i_1, \dots, i_{m'}$ sequentially. At step $t \in \{1, \dots, m'\}$, given $S_{<t} = \{i_1, \dots, i_{t-1}\}$, let $R_t := [m] \setminus S_{<t}$. Because $m \in \mathbb{Z}$, we have $m - \lceil \theta m \rceil = \lfloor (1 - \theta) m \rfloor$, and hence
$$|R_t| = m - (t - 1) \ge m - m' + 1 = \lfloor (1 - \theta) m \rfloor + 1 > (1 - \theta) m.$$
By Lemma 2(2),
$$\sum_{j \in R_t} I_{\mathrm{nats}}(X^j : A \mid X_{S_{<t}}) \le Q_A, \qquad \sum_{j \in R_t} I_{\mathrm{nats}}(Y^j : B \mid Y_{S_{<t}}) \le Q_B.$$
Dividing by $Q_A > 0$ and $Q_B > 0$ respectively and summing yields
$$\sum_{j \in R_t} \left( \frac{I_{\mathrm{nats}}(X^j : A \mid X_{S_{<t}})}{Q_A} + \frac{I_{\mathrm{nats}}(Y^j : B \mid Y_{S_{<t}})}{Q_B} \right) \;\le\; 2.$$
Choose $i_t \in R_t$ minimizing the summand. Setting $x_t := \bar{\delta}_t / Q_A \ge 0$, $y_t := \bar{\eta}_t / Q_B \ge 0$, and $c := \frac{2}{(1-\theta)m}$, we obtain
$$x_t + y_t \;\le\; \frac{2}{|R_t|} \;<\; \frac{2}{(1 - \theta) m} = c \qquad \forall t \in \{1, \dots, m'\}.$$
By Lemma 2(1), $\sum_{t=1}^{m'} x_t \le 1$ and $\sum_{t=1}^{m'} y_t \le 1$, establishing the first two bounds. For the third bound, for every $t \in \{1, \dots, m'\}$, AM–GM ($4 x_t y_t \le (x_t + y_t)^2$) combined with $x_t + y_t \le c$ gives
$$x_t y_t \;\le\; \frac{(x_t + y_t)^2}{4} \;\le\; \frac{c}{4}(x_t + y_t).$$
Summing over $t = 1, \dots, m'$ yields
$$\sum_{t=1}^{m'} x_t y_t \;\le\; \frac{c}{4}\left(\sum_{t=1}^{m'} x_t + \sum_{t=1}^{m'} y_t\right) \;\le\; \frac{c}{4}(1 + 1) = \frac{c}{2} = \frac{1}{(1 - \theta) m}.$$
Multiplying both sides by $Q_A Q_B$ completes the proof. $\square$

*(Remark on the exact constant: The factor $1$ in $\frac{Q_A Q_B}{(1-\theta)m}$ is tight under the constraints $x_t, y_t \ge 0$, $x_t + y_t \le c$, $\sum x_t \le 1$, $\sum y_t \le 1$: if $x_t = y_t = c/2$ on $2/c$ steps and $0$ elsewhere, then $\sum x_t y_t = (2/c)(c^2/4) = c/2 = \frac{1}{(1-\theta)m}$.)*

### 5.2 Hard Distributions, Hybrid Telescoping, and Completion of Theorem 1

Fix the greedy ordering $G = (i_1, \dots, i_{m'})$ from Lemma 5, and let $\bar{G} := [m] \setminus \{i_1, \dots, i_{m'}\}$. For each $b \in \{0, 1\}$ and $t \in \{0, 1, \dots, m'\}$, define the **hybrid distribution** $\nu_t^{(b)}$ on $\mathcal{X}_1^m \times \mathcal{Y}_1^m$ as the product distribution over the $m$ blocks in which:
- blocks $i_1, \dots, i_t$ are drawn independently from $\pi_b$, and
- all remaining blocks $S_{>t} := [m] \setminus \{i_1, \dots, i_t\}$ (i.e., $i_{t+1}, \dots, i_{m'}$ and all $j \in \bar{G}$) are drawn independently from $U_{\mathrm{block}}$.

Define $\mu_b := \nu_{m'}^{(b)}$, and notice that $\nu_0^{(b)} = U$ for both $b \in \{0, 1\}$.

**Zero promise violation:** By Proposition 1(1), every $(x, y) \in \operatorname{supp}(\mu_b)$ satisfies $\mathrm{IP}_d(x^i, y^i) = b$ for all $i \in G$. Since $|G| = m' = \lceil \theta m \rceil \ge \theta m$, we have $\operatorname{supp}(\mu_b) \subseteq \mathcal{D}^{(b)}_{m,d,\theta}$ with probability $1$.

Let $\Omega_t^{(b)} := \mathbb{E}_{(x, y) \sim \nu_t^{(b)}}[\rho_x \otimes \sigma_y]$, $\Omega_U := \Omega_0^{(b)}$, and $\Omega_b := \Omega_{m'}^{(b)}$. Let $E := 2M - I$; since $0 \preceq M \preceq I$, we have $-I \preceq E \preceq I$ and hence $\|E\|_{\mathrm{op}} \le 1$. Because $\Pi$ has worst-case error $\le \varepsilon$ on $\mathcal{D}_{m,d,\theta}$,
$$\operatorname{Tr}(M \Omega_1) \ge 1 - \varepsilon, \qquad \operatorname{Tr}(M \Omega_0) \le \varepsilon,$$
and therefore, since $\operatorname{Tr}(\Omega_1) = \operatorname{Tr}(\Omega_0) = 1$ (so $\operatorname{Tr}(E(\Omega_1 - \Omega_0)) = 2\operatorname{Tr}(M(\Omega_1 - \Omega_0))$), trace–operator duality and the triangle inequality give
$$2(1 - 2\varepsilon) \;\le\; 2\bigl(\operatorname{Tr}(M \Omega_1) - \operatorname{Tr}(M \Omega_0)\bigr) = \operatorname{Tr}\bigl(E(\Omega_1 - \Omega_0)\bigr) = \operatorname{Tr}\bigl(E(\Omega_1 - \Omega_U)\bigr) - \operatorname{Tr}\bigl(E(\Omega_0 - \Omega_U)\bigr)$$
$$\le\; \|\Omega_1 - \Omega_U\|_1 + \|\Omega_0 - \Omega_U\|_1. \tag{1}$$

Now fix $b \in \{0, 1\}$. Telescoping along the hybrid path $\nu_0^{(b)}, \nu_1^{(b)}, \dots, \nu_{m'}^{(b)}$ gives
$$\|\Omega_b - \Omega_U\|_1 \;\le\; \sum_{t=1}^{m'} \|\Omega_t^{(b)} - \Omega_{t-1}^{(b)}\|_1. \tag{2}$$

Fix $t \in \{1, \dots, m'\}$, and partition $[m] = S_{<t} \sqcup \{i_t\} \sqcup S_{>t}$. Under both $\nu_t^{(b)}$ and $\nu_{t-1}^{(b)}$:
1. the three block groups $(X_{S_{<t}}, Y_{S_{<t}})$, $(X^{i_t}, Y^{i_t})$, and $(X_{S_{>t}}, Y_{S_{>t}})$ are mutually independent;
2. $(X_{S_{<t}}, Y_{S_{<t}}) \sim \pi_b^{\otimes (t-1)}$; and
3. $(X_{S_{>t}}, Y_{S_{>t}}) \sim U_{\mathrm{block}}^{\otimes |S_{>t}|}$, so $X_{S_{>t}}$ and $Y_{S_{>t}}$ are independent of each other and uniformly distributed.

Averaging out $(X_{S_{>t}}, Y_{S_{>t}})$ separately on Alice's and Bob's registers yields, for every fixed realization $(x_{<t}, y_{<t}) \in \mathcal{X}_1^{t-1} \times \mathcal{Y}_1^{t-1}$ and every $(s, a) \in \mathcal{X}_1$, $(r, c) \in \mathcal{Y}_1$, the exact product states
$$\rho^{(t)}_{x_{<t}}(s, a) := \mathbb{E}_{X_{S_{>t}}}\!\left[\rho_{x_{<t}, (s,a), X_{S_{>t}}}\right] \in \mathcal{D}(\mathcal{H}_A), \qquad \sigma^{(t)}_{y_{<t}}(r, c) := \mathbb{E}_{Y_{S_{>t}}}\!\left[\sigma_{y_{<t}, (r,c), Y_{S_{>t}}}\right] \in \mathcal{D}(\mathcal{H}_B).$$
By Proposition 1(2), the distribution difference on block $i_t$ is $\pi_b - U_{\mathrm{block}} = (-1)^b (4D^2)^{-1} (-1)^{s + r + \langle a, c \rangle}$. Summing over all $4D^2$ pairs $((s,a),(r,c)) \in \mathcal{X}_1 \times \mathcal{Y}_1$ therefore gives the exact identity
$$\Omega_t^{(b)} - \Omega_{t-1}^{(b)} = (-1)^b \, \mathbb{E}_{(x_{<t}, y_{<t}) \sim \pi_b^{\otimes (t-1)}} \left[ W^{(t)}_{x_{<t}, y_{<t}} \right],$$
where
$$W^{(t)}_{x_{<t}, y_{<t}} := \mathbb{E}_{s, a, r, c}\!\left[ (-1)^{s + r + \langle a, c \rangle} \, \rho^{(t)}_{x_{<t}}(s, a) \otimes \sigma^{(t)}_{y_{<t}}(r, c) \right].$$
For each $(x_{<t}, y_{<t})$, let $\bar{\rho}^{(t)}_{x_{<t}} := \mathbb{E}_{s,a}[\rho^{(t)}_{x_{<t}}(s,a)]$ and $\bar{\sigma}^{(t)}_{y_{<t}} := \mathbb{E}_{r,c}[\sigma^{(t)}_{y_{<t}}(r,c)]$, and define
$$u_t(x_{<t}) := \mathbb{E}_{s, a}\!\left[\bigl\|\sqrt{\rho^{(t)}_{x_{<t}}(s, a)} - \sqrt{\bar{\rho}^{(t)}_{x_{<t}}}\bigr\|_2^2\right] \in [0, 2], \qquad v_t(y_{<t}) := \mathbb{E}_{r, c}\!\left[\bigl\|\sqrt{\sigma^{(t)}_{y_{<t}}(r, c)} - \sqrt{\bar{\sigma}^{(t)}_{y_{<t}}}\bigr\|_2^2\right] \in [0, 2].$$
Applying the triangle inequality and Lemma 4 pointwise for each $(x_{<t}, y_{<t})$ gives
$$\|\Omega_t^{(b)} - \Omega_{t-1}^{(b)}\|_1 \;\le\; \mathbb{E}_{(X_{<t}, Y_{<t}) \sim \pi_b^{\otimes(t-1)}}\!\left[ (4 + 4\sqrt{2})\sqrt{\frac{u_t(X_{<t}) v_t(Y_{<t})}{D}} \;+\; u_t(X_{<t}) v_t(Y_{<t}) \right]. \tag{3}$$

Now bound both expectations on the right-hand side of (3):
- For the first term, Cauchy–Schwarz holds for any joint distribution of $(u_t, v_t) \ge 0$ and depends only on the marginals of $X_{<t}$ and $Y_{<t}$, which under $\pi_b^{\otimes(t-1)}$ are identically uniform (Proposition 1(3)):
  $$\mathbb{E}_{\pi_b^{\otimes(t-1)}}\!\left[\sqrt{u_t(X_{<t}) v_t(Y_{<t})}\right] \;\le\; \sqrt{\mathbb{E}[u_t] \cdot \mathbb{E}[v_t]}.$$
- For the second term, since $u_t, v_t \in [0, 2]$, Lemma 3(3) (with $k = t - 1 \ge 0$) gives
  $$\mathbb{E}_{\pi_b^{\otimes(t-1)}}\!\left[u_t(X_{<t}) v_t(Y_{<t})\right] \;\le\; \mathbb{E}[u_t]\mathbb{E}[v_t] + \frac{2}{\sqrt{D}}\sqrt{\mathbb{E}[u_t]\mathbb{E}[v_t]}.$$

Next, relate $\mathbb{E}[u_t]$ and $\mathbb{E}[v_t]$ to $\bar{\delta}_t$ and $\bar{\eta}_t$. Because $\rho^{(t)}_{x_{<t}}(s, a)$ is the exact conditional state of Alice's register $A$ under $U$ given $X_{S_{<t}} = x_{<t}$ and $X^{i_t} = (s, a)$, Lemma 1 applied pointwise yields
$$\mathbb{E}[u_t] = \mathbb{E}_{x_{<t}, s, a}\!\left[\bigl\|\sqrt{\rho^{(t)}_{x_{<t}}(s, a)} - \sqrt{\bar{\rho}^{(t)}_{x_{<t}}}\bigr\|_2^2\right] \;\le\; \mathbb{E}_{x_{<t}, s, a}\!\left[D_{\mathrm{nats}}\bigl(\rho^{(t)}_{x_{<t}}(s, a) \,\big\|\, \bar{\rho}^{(t)}_{x_{<t}}\bigr)\right] = I_{\mathrm{nats}}(X^{i_t} : A \mid X_{S_{<t}}) = \bar{\delta}_t,$$
and symmetrically $\mathbb{E}[v_t] \le \bar{\eta}_t$.

Combining these estimates in (3) and summing over $t = 1, \dots, m'$ in (2), we obtain
$$\|\Omega_b - \Omega_U\|_1 \;\le\; (6 + 4\sqrt{2})\frac{1}{\sqrt{D}} \sum_{t=1}^{m'} \sqrt{\bar{\delta}_t \bar{\eta}_t} \;+\; \sum_{t=1}^{m'} \bar{\delta}_t \bar{\eta}_t.$$
By Cauchy–Schwarz and Lemma 5,
$$\sum_{t=1}^{m'} \sqrt{\bar{\delta}_t \bar{\eta}_t} \;\le\; \sqrt{\Bigl(\sum_{t=1}^{m'} \bar{\delta}_t\Bigr)\Bigl(\sum_{t=1}^{m'} \bar{\eta}_t\Bigr)} \;\le\; \sqrt{Q_A Q_B}, \qquad \sum_{t=1}^{m'} \bar{\delta}_t \bar{\eta}_t \;\le\; \frac{Q_A Q_B}{(1 - \theta)m}.$$
Hence for both $b \in \{0, 1\}$,
$$\|\Omega_b - \Omega_U\|_1 \;\le\; (6 + 4\sqrt{2})\sqrt{\frac{Q_A Q_B}{D}} \;+\; \frac{Q_A Q_B}{(1 - \theta) m}.$$
Substituting into (1), dividing by $2$, and recalling $D = 2^{d-2}$, $Q_A = (\ln 2) q_A$, and $Q_B = (\ln 2) q_B$ gives
$$1 - 2\varepsilon \;\le\; (6 + 4\sqrt{2})(\ln 2)\sqrt{\frac{q_A q_B}{2^{d-2}}} \;+\; \frac{(\ln 2)^2}{1 - \theta}\cdot \frac{q_A q_B}{m},$$
completing the proof of Theorem 1. $\square$

### 5.3 Proof of Corollaries 1 and 2

Let $q := q_A + q_B$. By AM–GM, $\sqrt{q_A q_B} \le q/2$ and $q_A q_B \le q^2/4$. Setting $\theta = \frac{2}{3}$ and $\varepsilon = \frac{1}{3}$ (so $1 - 2\varepsilon = \frac{1}{3}$ and $\frac{1}{1-\theta} = 3$) in Theorem 1 yields
$$\frac{1}{3} \;\le\; \frac{(6 + 4\sqrt{2})\ln 2}{2} \cdot \frac{q}{\sqrt{2^{d-2}}} \;+\; \frac{3(\ln 2)^2}{4} \cdot \frac{q^2}{m}.$$
At least one of the two terms on the right-hand side must be at least $\frac{1}{6}$:
- If the first term is $\ge \frac{1}{6}$, then (using $\sqrt{2^{d-2}} = \frac{1}{2}\sqrt{2^d}$)
  $$q \;\ge\; \frac{1}{6(6 + 4\sqrt{2})\ln 2}\sqrt{2^d}.$$
- If the second term is $\ge \frac{1}{6}$, then $q^2 \ge \frac{2m}{9(\ln 2)^2}$ and hence
  $$q \;\ge\; \frac{\sqrt{2}}{3\ln 2}\sqrt{m}.$$

For Corollary 1 ($2^d = n$, $m = n/\log_2 n$), using the exact bounds $\frac{1414213}{1000000} < \sqrt{2} < \frac{1414214}{1000000}$ and $\ln 2 < \frac{693148}{1000000}$ (certified in `verify.py`), we obtain
$$\frac{1}{6(6 + 4\sqrt{2})\ln 2} > \frac{206}{10000}, \qquad \frac{\sqrt{2}}{3\ln 2} > \frac{680}{1000}.$$
For Corollary 2 ($d = \lfloor \log_2 n \rfloor \ge 2$, $m = \lfloor n / d \rfloor \ge 1$), $2^d > n / 2$ implies $\sqrt{2^d} > \sqrt{n / 2}$, yielding the stated bound. $\square$

---

## 6. Classical Single-Block Barrier and the $\sqrt{\log n}$ Factor

It is natural to ask whether the $\sqrt{\log n}$ gap between Corollary 1 ($\Omega(\sqrt{n/\log n})$) and Gavinsky–Kempe–de Wolf's conjectured $\Omega(\sqrt{n})$ can be closed by improving Lemma 4 to a single-block bound of the form $\|W\|_1 \le C\bigl(\sqrt{\delta\eta / D} + \delta\eta / \log_2 D\bigr)$ (which would immediately yield $\Omega(\sqrt{n})$ via Lemma 5). The following explicit classical construction proves that **no** single-block bound purely in terms of $(\delta, \eta, D)$ can improve the $\delta\eta$ term even by an $\omega(1)$ factor alongside $\sqrt{\delta\eta / D}$.

**Proposition 6 (Classical Single-Block Barrier).** *Let $d'' \ge 2$, $D = 2^{d''}$, let $\ell \in \{1, \dots, d''\}$, let $k := d'' - \ell$, and let $p_B \in (0, 1]$. There exists a classical single-block SMP protocol on $\mathcal{X}_1 \times \mathcal{Y}_1$ (sending $(\ell+1)$-bit randomized messages $Z, W \in \{0,1\}^{\ell+1}$, represented as diagonal density operators $\rho_{s,a}, \sigma_{r,c}$) with bit mutual informations*
$$\delta := I_{\mathrm{bits}}(S, A : Z) = \frac{2^\ell(\ell + 1)}{D}, \qquad \eta := I_{\mathrm{bits}}(R, C : W) \le p_B(\ell + 1)$$
*(with equality $\eta = \ell + 1$ when $p_B = 1$), and distinguishing bias for $W_{\mathrm{corr}} := \mathbb{E}_{\pi_0}[\rho_{s,a}\otimes\sigma_{r,c}] - \mathbb{E}_{U_{\mathrm{block}}}[\rho_{s,a}\otimes\sigma_{r,c}]$ (the operator $W$ of Lemma 4)*
$$\|W_{\mathrm{corr}}\|_1 \;\ge\; \frac{2^\ell}{D} p_B \;\ge\; \frac{\delta \eta}{(\ell + 1)^2}.$$
*In particular, taking $p_B = 1$ and $\ell = \lceil 2\log_2 d'' \rceil$ (for $d'' \ge 16$) gives $\frac{\|W_{\mathrm{corr}}\|_1}{\sqrt{\delta\eta/D}} \ge \frac{2^{\ell/2}}{\ell+1} > \frac{d''}{2\log_2 d'' + 2} \to \infty$ while $\frac{\|W_{\mathrm{corr}}\|_1}{\delta\eta/d''} \ge \frac{d''}{(\ell+1)^2} \to \infty$. Even requiring $\delta, \eta \to 0$ simultaneously, taking $p_B = (d'')^{-10}$ and $\ell = \lceil 30\log_2 d'' \rceil$ (for $d''$ large enough that $\ell \le d''$) gives $\delta, \eta \to 0$ while $\|W_{\mathrm{corr}}\|_1 \gg \max\bigl(\sqrt{\delta\eta/D},\; \delta\eta/d''\bigr)$.*

*Proof.* Partition $a = (a_{\mathrm{pre}}, a_{\mathrm{suf}}) \in \{0,1\}^k \times \{0,1\}^\ell$ and $c = (c_{\mathrm{pre}}, c_{\mathrm{suf}}) \in \{0,1\}^k \times \{0,1\}^\ell$. Define:
- **Alice's message $Z \in \{0,1\}^{\ell+1}$:** If $a_{\mathrm{pre}} = 0^k$ (event $E_A$, probability $\mu := 2^{-k} = 2^\ell / D$), send $Z = (s, a_{\mathrm{suf}})$; otherwise send an independent uniformly random string $Z \in \{0,1\}^{\ell+1}$.
- **Bob's message $W \in \{0,1\}^{\ell+1}$:** Independently of $(r, c)$, with probability $p_B$ send $W = (r, c_{\mathrm{suf}})$, and with probability $1 - p_B$ send an independent uniformly random string $W \in \{0,1\}^{\ell+1}$.

Because $(s, a_{\mathrm{suf}})$ is uniform and independent of $E_A$, the marginal of $Z$ is uniform on $\{0,1\}^{\ell+1}$ ($H_{\mathrm{bits}}(Z) = \ell + 1$), while $H_{\mathrm{bits}}(Z \mid S, A)$ equals $0$ on $E_A$ and $\ell + 1$ on $E_A^c$. Hence $\delta = H_{\mathrm{bits}}(Z) - H_{\mathrm{bits}}(Z \mid S, A) = \mu(\ell + 1) = \frac{2^\ell(\ell+1)}{D}$.

On Bob's side, the marginal of $W$ is likewise uniform on $\{0,1\}^{\ell+1}$ ($H_{\mathrm{bits}}(W) = \ell + 1$). For every fixed $(r, c)$, the conditional distribution of $W$ is the convex mixture $p_B \delta_{(r, c_{\mathrm{suf}})} + (1 - p_B) U_{\{0,1\}^{\ell+1}}$. By concavity of Shannon entropy,
$$H_{\mathrm{bits}}(W \mid R = r, C = c) \;\ge\; p_B \cdot 0 + (1 - p_B)(\ell + 1) = (1 - p_B)(\ell + 1),$$
with equality when $p_B = 1$. Therefore $\eta = H_{\mathrm{bits}}(W) - H_{\mathrm{bits}}(W \mid R, C) \le p_B(\ell + 1)$, with equality when $p_B = 1$.

Finally, parsing $Z = (\hat{s}, \hat{a})$ and $W = (\hat{r}, \hat{c})$, the referee outputs $h(Z, W) := \hat{s} \oplus \hat{r} \oplus \langle \hat{a}, \hat{c} \rangle$:
- When $a_{\mathrm{pre}} = 0^k$ and Bob outputs $(r, c_{\mathrm{suf}})$ (probability $\mu p_B = \frac{2^\ell}{D} p_B$), we have $\langle a, c \rangle = \langle a_{\mathrm{suf}}, c_{\mathrm{suf}} \rangle$, so $h(Z, W) = s \oplus r \oplus \langle a, c \rangle = b$ with probability $1$.
- In all remaining cases, at least one of $\hat{s}, \hat{r}$ is an independent uniform bit, so $h(Z, W)$ is uniformly distributed on $\{0,1\}$ regardless of $b$.

Letting $E_{\mathrm{ref}}$ be the diagonal $\pm 1$ observable corresponding to $(-1)^{h(Z, W)}$ ($\|E_{\mathrm{ref}}\|_{\mathrm{op}} = 1$), we obtain
$$\|W_{\mathrm{corr}}\|_1 \;\ge\; \operatorname{Tr}(E_{\mathrm{ref}} W_{\mathrm{corr}}) = \mathbb{E}_{\pi_0}\bigl[(-1)^{h(Z,W)}\bigr] - \mathbb{E}_{U_{\mathrm{block}}}\bigl[(-1)^{h(Z,W)}\bigr] = \mu p_B = \frac{2^\ell}{D} p_B \;\ge\; \frac{\delta \eta}{(\ell + 1)^2}.$$
Substituting $(\ell, p_B) = (\lceil 2\log_2 d'' \rceil, 1)$ or $(\lceil 30\log_2 d'' \rceil, (d'')^{-10})$ immediately yields $\frac{2^\ell p_B / D}{\sqrt{\delta\eta / D}} \ge \frac{\sqrt{2^\ell p_B}}{\ell + 1} \to \infty$ and $\frac{2^\ell p_B / D}{\delta\eta / d''} \ge \frac{d''}{(\ell+1)^2} \to \infty$. $\square$

*(Remark: Notice that in the multi-block greedy setting, both $\bar{\delta}_t \le \frac{6 q_A}{m}$ and $\bar{\eta}_t \le \frac{6 q_B}{m}$ are simultaneously $O(\frac{\log n}{\sqrt{n}})$ when $q_A = q_B = \Theta(\sqrt{n})$, whereas the barrier above with $\delta, \eta = o(1)$ is asymmetric ($\delta \ll D^{-1/2} \ll \eta$). Closing the remaining $\sqrt{\log n}$ factor between $\Omega(\sqrt{n/\log n})$ and Gavinsky–Kempe–de Wolf's $\Omega(\sqrt{n})$ conjecture therefore requires exploiting the **joint** upper bound $\max(\delta, \eta) \le D^{-1/4}$ — or a multi-block argument — rather than an unconstrained single-block bound in $(\delta, \eta, D)$.)*

---

## 7. Verification Summary & References

The accompanying pure-stdlib exact rational verifier `verify.py` (using only `int` and `fractions.Fraction`; zero `float`, `complex`, `/`, negative powers, or `random`) certifies:
1. **Suite 1 (Two-Bit Masking & Promise):** Exhaustive verification of $\mathrm{IP}_d = s \oplus r \oplus \langle a, c \rangle$, exact uniform marginals (including $0^{d''}$), exact Fourier difference $\pi_b - U_{\mathrm{block}}$, and zero promise violation + $|R_t| > (1-\theta)m$ across $d \in \{2, 3, 4, 5\}$ and $m \in \{1, \dots, 30\}$.
2. **Suite 2 (Exact Maximal Correlation):** Exact matrix verification of $T_b^\top T_b = J_{2D} + \frac{1}{D} P_{\mathrm{odd}}$ for $d \in \{2, 3, 4\}$, exact LDL$^T$ PSD certification of $D((T_b^{\otimes k})^\top T_b^{\otimes k} - J_{(2D)^k}) \preceq I_{(2D)^k} - J_{(2D)^k}$ for $k = 2, 3$, and exact verification of $\operatorname{Var}(u) \le 2\mathbb{E}[u]$ on $[0, 2]$.
3. **Suite 3 (Single-Block Quantum IP Lemma & Hellinger Inequality):** Exact algebraic verification of $\phi_a = \sqrt{\bar{\rho}}\Delta_a + \Delta_a\sqrt{\bar{\rho}} + \Xi_a$, matrix Parseval, Schatten Cauchy–Schwarz, and the full single-block bound $|\operatorname{Tr}(EW)| \le (4+4\sqrt{2})\sqrt{uv/D} + uv$ on non-commuting rational and $\mathbb{Q}(i)$ Hermitian ensembles (including coherent superpositions), plus exact rational verification of $\ln r \le r - 1$ and the Nussbaum–Szkoła construction.
4. **Suite 4 (Greedy Constant, Corollary Numerical Constants, & Barrier):** Exact verification of $\sum x_t y_t \le \frac{1}{(1-\theta)m}$ (including tightness), exact rational bounds on $\ln 2$ and $\sqrt{2}$ certifying the explicit constants $0.0206$ and $0.680$ in Corollary 1, and exact verification of the Proposition 6 classical single-block barrier.

### References
- D. Gavinsky, J. Kempe, and R. de Wolf, *"Quantum Communication Cannot Simulate a Public Coin"*, `arXiv:quant-ph/0411051` (2004).
- D. Gavinsky, J. Kempe, O. Regev, and R. de Wolf, *"Bounded-Error Quantum State Identification and Exponential Separations in Communication Complexity"*, *STOC 2006* / *SIAM J. Comput.* **39**(1):1–24 (2009), `arXiv:quant-ph/0511013`.
- D. Gavinsky, J. Kempe, and R. de Wolf, *"Strengths and Weaknesses of Quantum Fingerprinting"*, *CCC 2006*, pp. 288–298, DOI `10.1109/ccc.2006.39`, `arXiv:quant-ph/0603173`.
- D. Gavinsky, T. Ito, and G. Wang, *"Shared Randomness and Quantum Communication in the Multi-Party Model"*, *CCC 2013*, pp. 34–43, DOI `10.1109/CCC.2013.13`, `arXiv:1210.1535`.
- S. Arunachalam and U. Girish, *"Trade-Offs Between Entanglement and Communication"*, *CCC 2023*, LIPIcs vol. 264, pp. 25:1–25:23, DOI `10.4230/LIPIcs.CCC.2023.25`, `arXiv:2306.01233`.
- E. H. Lieb, *"Convex trace functions and the Wigner–Yanase–Dyson conjecture"*, *Adv. Math.* **11**(3):267–288 (1973).
- E. H. Lieb and M. B. Ruskai, *"Proof of the strong subadditivity of quantum-mechanical entropy"*, *J. Math. Phys.* **14**(12):1938–1941 (1973).
- M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, Cambridge University Press (2000).
