# Classical Oracles Relative to Which $\mathsf{SZK} \not\subset \mathsf{BQP/qpoly}$ and $\mathsf{NP}\cap\mathsf{coNP} \not\subset \mathsf{BQP/qpoly}$

*(Affirmative resolution of Scott Aaronson, `arXiv:quant-ph/0402095v5` §6, ll. 2048–2053; *Theory of Computing* **1**(1):1–28, 2005, `doi:10.4086/toc.2005.v001a001`.)*

## Main Theorem

Let $\mathsf{BQP}^A/\mathsf{qpoly}$ denote the class of languages decided by polynomial-size (possibly nonuniform, arbitrary-gate) quantum oracle circuits $\{C_n^A\}_{n \ge 1}$ given polynomial-size quantum advice states $\{|\psi_n\rangle\}_{n \ge 1}$ (with no requirement on bad advice states, matching `quant-ph/0402095v5` Definition `qpolydef`).

**Theorem.** *There exists a classical Boolean oracle $A : \{0,1\}^* \to \{0,1\}$ (in fact, a measure-$1$ set under an explicit product distribution) such that simultaneously:*
1. *$\mathsf{SZK}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$, and*
2. *$\mathsf{UP}^A \cap \mathsf{coUP}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$ (hence $\mathsf{NP}^A \cap \mathsf{coNP}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$).*

*Dependencies:* The core reduction (Lemma 1 + Lemma 2) is **completely self-contained** (adapting the alternating-measurement technique of Liu 2023 `arXiv:2210.06693` and the salted purification idea of Chung–Guo–Liu–Qian 2020 `arXiv:2006.05650`, without requiring Zhandry's compressed oracle). External classical theorems invoked:
- For (1): **Sahai–Vadhan (2003)** (*J. ACM* **50**(2):196–249, Theorem 4.1: Statistical Difference $\mathrm{SD}^{2/3,1/3} \in \mathsf{SZK}$, relativizing) and **Zhandry (2015)** (`arXiv:1312.1027v3` / *QIC* **15**(7–8):557–567, Theorem 4.1: any $q$-query quantum algorithm distinguishes Set Equality on $[N] \to [2N]$ with advantage $\le C_{\mathrm{Z}} q^3 / N$ for an absolute constant $C_{\mathrm{Z}} > 0$).
- For (2): completely self-contained (BBBV 1997 hybrid argument proved inline).
- For nonuniform arbitrary-gate circuits: the **Solovay–Kitaev theorem** (Kitaev 1997; Dawson–Nielsen 2006).

*(Prior overlap transparency: Chen–Morimae–Yamakawa, "Quantum Pessiland", Aug 2026 `arXiv:2608.29493`, separately constructs a classical oracle where $\mathsf{UP}\cap\mathsf{coUP}$ is hard on average against $\mathsf{BQP/qpoly}$; our result (1) for $\mathsf{SZK}$ has no published or preprint prior proof.)*

---

## 1. Self-Contained Salted Quantum-Advice Lower Bound

Let $K \ge 1$ be the salt-space size, $R \ge 2$ a finite seed-space size, and let $\mathcal{S} : \mathbb{Z}_R \to \mathcal{O}$ be any sampler mapping a seed $r \in \mathbb{Z}_R$ to an instance oracle $h_r \in \mathcal{O}$ together with a label bit $b(r) \in \{0, 1\}$. Let $H = (r_1, \dots, r_K)$ be drawn uniformly at random from $\mathbb{Z}_R^K$.

Consider a quantum algorithm $\mathcal{A}$ taking a salt $s \in [K]$ and an $S$-qubit advice register (plus $L$ workspace qubits initialized to $|0^L\rangle$), making at most $T$ quantum queries to a block-indexed Boolean oracle $O_H$ of the form
$$O_H |s', a, w\rangle = |s', a, w \oplus h_{r_{s'}}(a)\rangle \qquad (s' \in [K],\; a \in \mathcal{I},\; w \in \{0,1\}).$$
*(Any query to addresses outside $[K] \times \mathcal{I}$ is answered independently of $H$, e.g. by a fixed table.)* For each $H \in \mathbb{Z}_R^K$, define the optimal success probability (averaged over a uniform salt $s \in [K]$) using $S$ qubits of advice:
$$X(H) := \max_{\|\sigma\| = 1} \frac{1}{K} \sum_{s=1}^K \Pr\bigl[\mathcal{A}^H(s, |\sigma\rangle) = b(r_s)\bigr],$$
where $|\sigma\rangle$ ranges over unit vectors in $\mathbb{C}^{2^S}$ (attained since the sphere is compact and $X(H)$ is the largest eigenvalue of the compression $(I_S \otimes \langle 0^L|) P_H (I_S \otimes |0^L\rangle)$ on $\mathbb{C}^{2^S}$).

Let $\nu_{\mathrm{unif}}(Q)$ denote the maximum probability that a *uniform* (no-advice) quantum algorithm making at most $Q$ queries to a single instance oracle $h_r$ (for $r \leftarrow \mathbb{Z}_R$ chosen uniformly at random) outputs $b(r)$.

**Lemma 1 (Alternating-Measurement Reduction to Two-Phase Uniform Game).**
*Assume $\mathbb{E}_H[X(H)] > 0$. For every odd integer $k = 2m + 1 \ge 1$, letting $P := m(2T + 2) = (k - 1)(T + 1)$, there exists a uniform quantum algorithm $f$ making at most $P$ queries to $O_H$ (plus controlled checks of $b(r_s)$), outputting a bit $\mathrm{ok} \in \{0, 1\}$ with $\Pr[\mathrm{ok} = 1] > 0$ and a residual register $\mathcal{A}$, such that conditioned on $\mathrm{ok} = 1$, running $\mathcal{A}$'s online unitary on a fresh uniform salt $s \leftarrow [K]$ outputs $b(r_s)$ with probability $\epsilon_{\mathrm{unif}}^{(k)}$ satisfying*
$$\mathbb{E}_H[X(H)] \le 2^{S/k} \cdot \epsilon_{\mathrm{unif}}^{(k)}.$$

*Proof.* For each $H \in \mathbb{Z}_R^K$ and $s \in [K]$, let $U_s^H$ be the unitary executed by $\mathcal{A}^H$ on input $s$ (making at most $T$ queries to $O_H$), let $\Pi_{\mathrm{out} = b}$ project onto the output qubit equaling $b \in \{0, 1\}$, and set
$$P_s^H := (U_s^H)^\dagger \Pi_{\mathrm{out} = b(r_s)} U_s^H, \qquad P_H := \frac{1}{K} \sum_{s=1}^K P_s^H.$$
Then $P_H$ is Hermitian with $0 \preceq P_H \preceq I$. Let $\{|\phi_{H, j}\rangle\}_j$ be an orthonormal eigenbasis of $P_H$ on $\mathbb{C}^{2^S} \otimes \mathbb{C}^{2^L}$ with eigenvalues $p_{H, j} \in [0, 1]$.

On register $\mathcal{R} \otimes \mathcal{A}$ (with $\mathcal{R} = \mathbb{C}^K$ initialized to $|\mathbbm{1}_K\rangle := K^{-1/2} \sum_{s=1}^K |s\rangle$), define the two Hermitian projectors
$$\Pi_0^H := \sum_{s=1}^K |s\rangle\langle s|_{\mathcal{R}} \otimes P_s^H, \qquad \Pi_1 := |\mathbbm{1}_K\rangle\langle\mathbbm{1}_K|_{\mathcal{R}} \otimes I_{\mathcal{A}}.$$
For every eigenvector $|\phi_{H, j}\rangle$, note that $\Pi_1 \Pi_0^H (|\mathbbm{1}_K\rangle |\phi_{H, j}\rangle) = |\mathbbm{1}_K\rangle \otimes (\frac{1}{K}\sum_s P_s^H |\phi_{H,j}\rangle) = p_{H, j} |\mathbbm{1}_K\rangle |\phi_{H, j}\rangle$. Hence by induction, for any initial unit state $|\psi\rangle = \sum_j \alpha_{H, j} |\phi_{H, j}\rangle \in \mathcal{A}$ and any $m \ge 0$:
$$(\Pi_1 \Pi_0^H)^m (|\mathbbm{1}_K\rangle |\psi\rangle) = |\mathbbm{1}_K\rangle \otimes \sum_j \alpha_{H, j} p_{H, j}^m |\phi_{H, j}\rangle.$$
Its squared norm is $\sum_j |\alpha_{H, j}|^2 p_{H, j}^{2m}$. Applying $\Pi_0^H$ once more gives squared norm
$$\|\Pi_0^H (\Pi_1 \Pi_0^H)^m (|\mathbbm{1}_K\rangle |\psi\rangle)\|^2 = \sum_{j, j'} \overline{\alpha_{H, j'}} \alpha_{H, j} p_{H, j'}^m p_{H, j}^m \langle \phi_{H, j'} | P_H | \phi_{H, j} \rangle = \sum_j |\alpha_{H, j}|^2 p_{H, j}^{2m + 1},$$
using orthonormality of $\{|\phi_{H,j}\rangle\}$.

For any distribution over initial states $|\psi_H\rangle$ and any integer $t \ge 1$, let $M_t := \mathbb{E}_H[\sum_j |\alpha_{H, j}|^2 p_{H, j}^t]$ (with $M_0 = 1$). Notice $M_t$ is the probability of obtaining outcome `1` in all $t$ rounds of the alternating projective measurement $\{\Pi_0^H, I - \Pi_0^H\}, \{\Pi_1, I - \Pi_1\}, \Pi_0^H, \dots$! Define $\epsilon^{(t)} := M_t / M_{t-1}$ (whenever $M_{t-1} > 0$). By Cauchy–Schwarz,
$$M_t^2 = \Bigl(\mathbb{E}_H \sum_j |\alpha_{H, j}|^2 p_{H, j}^{(t-1)/2} p_{H, j}^{(t+1)/2}\Bigr)^2 \le M_{t-1} M_{t+1},$$
so $\epsilon^{(1)} \le \epsilon^{(2)} \le \cdots \le \epsilon^{(k)}$ whenever $M_{k-1} > 0$, whence $M_k = \prod_{t=1}^k \epsilon^{(t)} \le (\epsilon^{(k)})^k$.

First, take $|\psi_H\rangle = |\sigma_H\rangle |0^L\rangle$, where $|\sigma_H\rangle$ maximizes $\langle \sigma, 0^L | P_H | \sigma, 0^L \rangle = X(H)$. Applying Jensen's inequality twice to the convex map $x \mapsto x^k$ on $[0, 1]$ gives
$$M_k^{\mathrm{adv}} = \mathbb{E}_H\Bigl[\sum_j |\alpha_{H,j}|^2 p_{H,j}^k\Bigr] \ge \mathbb{E}_H\bigl[X(H)^k\bigr] \ge \bigl(\mathbb{E}_H[X(H)]\bigr)^k.$$
*(If $\mathbb{E}_H[X(H)] = 0$, the lemma holds trivially; otherwise $M_k^{\mathrm{adv}} > 0$.)*

Next, let $f$ initialize $\mathcal{A}$ in the *uniform* (oracle-independent!) state $\rho_{\mathrm{unif}} := 2^{-S} I_S \otimes |0^L\rangle\langle 0^L|$ (purified by preparing $S$ EPR pairs and ignoring the purifying register — or sampling a uniform $S$-bit string in the computational basis!) and run the first $k - 1 = 2m$ rounds of alternating measurements $(\Pi_0^H, \Pi_1, \dots, \Pi_0^H, \Pi_1)$, setting $\mathrm{ok} = 1$ iff all $2m$ outcomes are `1`. Since $I_S \succeq |\sigma_H\rangle\langle\sigma_H|$ for *every* $H$ simultaneously and each alternating-measurement branch is a positive operator $Q_k^H = ((\Pi_1 \Pi_0^H)^m)^\dagger \Pi_0^H (\Pi_1 \Pi_0^H)^m \succeq 0$, linearity of trace gives
$$M_k^{\mathrm{unif}} = \mathbb{E}_H\bigl[\mathrm{Tr}(Q_k^H (|\mathbbm{1}_K\rangle\langle\mathbbm{1}_K| \otimes \rho_{\mathrm{unif}}))\bigr] \ge 2^{-S} M_k^{\mathrm{adv}} \ge 2^{-S} \bigl(\mathbb{E}_H[X(H)]\bigr)^k > 0.$$
In particular, $\Pr[\mathrm{ok} = 1] = M_{k-1}^{\mathrm{unif}} \ge M_k^{\mathrm{unif}} > 0$, and monotonicity yields
$$\mathbb{E}_H[X(H)] \le 2^{S/k} (M_k^{\mathrm{unif}})^{1/k} \le 2^{S/k} \cdot \epsilon_{\mathrm{unif}}^{(k)},$$
where $\epsilon_{\mathrm{unif}}^{(k)} = M_k^{\mathrm{unif}} / M_{k-1}^{\mathrm{unif}}$.

Moreover, each $\Pi_0^H$ is implemented by: (i) applying the controlled unitary $U^H = \sum_s |s\rangle\langle s| \otimes U_s^H$ ($T$ queries to $O_H$), (ii) computing $[\mathrm{out} = b(r_s)]$ into a fresh ancilla $|0\rangle_{\mathrm{chk}}$ (1 controlled query to $b(r_s)$), (iii) measuring `chk` (setting $\mathrm{ok} = 0$ if outcome `0`), (iv) uncomputing `chk` on surviving outcome `1` (1 controlled query to $b(r_s)$, resetting `chk` to $|0\rangle$), and (v) applying $(U^H)^\dagger$ ($T$ queries to $O_H$). Total per $\Pi_0^H$: $2T + 2$ controlled-block queries; $\Pi_1$ uses $0$ queries. Across $m$ applications of $\Pi_0^H$, $f$ makes at most $P = m(2T + 2) = (k - 1)(T + 1)$ controlled-block queries. Finally, since the last step of $f$ is $\Pi_1$, conditioned on $\mathrm{ok} = 1$ the register $\mathcal{R}$ is in $|\mathbbm{1}_K\rangle$ unentangled with $\mathcal{A}$ and $H$, so measuring $\mathcal{R}$ picks a fresh uniform $s \leftarrow [K]$ and running $U_s^H$ on the residual register $\mathcal{A}$ outputs $b(r_s)$ with probability exactly $M_k^{\mathrm{unif}} / M_{k-1}^{\mathrm{unif}} = \epsilon_{\mathrm{unif}}^{(k)}$. $\square$

---

**Lemma 2 (Salted Purified-Oracle Bound).**
*In the setting of Lemma 1, assuming $K > P$, we have*
$$\epsilon_{\mathrm{unif}}^{(k)} \le \nu_{\mathrm{unif}}(2T) + \frac{P}{K} + 2\sqrt{\frac{P}{K}} \le \nu_{\mathrm{unif}}(2T) + 3\sqrt{\frac{P}{K}}.$$

*Proof.* Purify the uniformly random oracle $H = (r_1, \dots, r_K) \in \mathbb{Z}_R^K$ as a quantum register $\mathcal{H}_{\mathrm{ora}} = \bigotimes_{s=1}^K \mathbb{C}^R$ initialized in $|\hat{0}\rangle^{\otimes K}$, where $|\hat{0}\rangle := R^{-1/2} \sum_{r=0}^{R-1} |r\rangle$. (All oracle queries and checks act diagonally in the computational basis $\{|r_1, \dots, r_K\rangle\}$, so this produces identical output probabilities on every step.) Extend $\{|\hat{0}\rangle\}$ to an orthonormal basis $\{|\hat{0}\rangle, |\hat{1}\rangle, \dots, |\widehat{R-1}\rangle\}$ of $\mathbb{C}^R$. For each $s \in [K]$, define the projector $Q_s := I - |\hat{0}\rangle\langle\hat{0}|_s$ acting on slot $s$ (and $I$ on all other registers), and define the Hermitian weight operator $W := \sum_{s=1}^K Q_s$.

Notice that:
1. Initially, the purified oracle state $|\hat{0}\rangle^{\otimes K}$ lies in the eigenspace $\mathrm{span}\{W = 0\}$.
2. Every unitary or projective measurement acting strictly on the algorithm registers (including $\Pi_1$ and measuring `chk` or purifying EPR pairs) commutes with $W$, preserving $\mathrm{span}\{W \le t\}$.
3. Every controlled-block query $O = \sum_{s=1}^K |s\rangle\langle s| \otimes O_s$ (where $O_s$ acts only on the algorithm registers and the single slot $s$, leaving all slots $s' \ne s$ untouched) maps $\mathrm{span}\{W \le t\}$ into $\mathrm{span}\{W \le t + 1\}$.

By induction over the at most $P$ controlled-block queries executed by $f$ (and noting $\Pr[\mathrm{ok} = 1] > 0$ from Lemma 1), the normalized post-selected state $|\tilde{\phi}_0\rangle$ of the algorithm registers (including $f$'s purifying register for $\rho_{\mathrm{unif}}$) and $\mathcal{H}_{\mathrm{ora}}$ conditioned on $\mathrm{ok} = 1$ lies entirely in $\mathrm{span}\{W \le P\}$. (Recall from Lemma 1 that the final $\Pi_1$ unentangles $\mathcal{R}$ in state $|\mathbbm{1}_K\rangle$.) Putting $q_s := \|Q_s |\tilde{\phi}_0\rangle\|^2$ and $\ell_s := \|(I - Q_s)|\tilde{\phi}_0\rangle\| = \sqrt{1 - q_s}$, we obtain
$$\sum_{s=1}^K q_s = \langle \tilde{\phi}_0 | W | \tilde{\phi}_0 \rangle \le P, \qquad \sum_{s=1}^K \ell_s^2 = K - \sum_{s=1}^K q_s \ge K - P > 0.$$

Now let $U_s$ be the unitary of $\mathcal{A}$ on fixed salt $s$ (acting on the algorithm registers and the purified oracle $\mathcal{H}_{\mathrm{ora}}$, making at most $T$ queries), and let $P_s := \sum_{r_s \in \mathbb{Z}_R} |r_s\rangle\langle r_s|_s \otimes \Pi_{\mathrm{out} = b(r_s)}$ project onto winning. Then $\epsilon_{\mathrm{unif}}^{(k)} = \frac{1}{K} \sum_{s=1}^K \|P_s U_s |\tilde{\phi}_0\rangle\|^2$. By the triangle inequality and $\|P_s U_s Q_s |\tilde{\phi}_0\rangle\| \le \|Q_s |\tilde{\phi}_0\rangle\| = \sqrt{q_s}$,
$$\epsilon_{\mathrm{unif}}^{(k)} \le \frac{1}{K} \sum_{s=1}^K \bigl(\sqrt{q_s} + \|P_s U_s (I - Q_s)|\tilde{\phi}_0\rangle\|\bigr)^2 \le \frac{1}{K} \sum_{s=1}^K q_s + \frac{1}{K} \sum_{s=1}^K \|P_s U_s (I - Q_s)|\tilde{\phi}_0\rangle\|^2 + \frac{2}{K} \sum_{s=1}^K \sqrt{q_s},$$
since $\|P_s U_s (I - Q_s)|\tilde{\phi}_0\rangle\| \le \|(I - Q_s)|\tilde{\phi}_0\rangle\| \le 1$. By Cauchy–Schwarz, $\frac{1}{K}\sum_{s=1}^K \sqrt{q_s} \le \sqrt{\frac{1}{K}\sum_{s=1}^K q_s} \le \sqrt{P/K}$, and $\frac{1}{K}\sum_s q_s \le P/K \le \sqrt{P/K}$ since $P < K$.

It remains to bound the middle term by $\nu_{\mathrm{unif}}(2T)$. Define the following uniform quantum algorithm $\mathcal{B}$ playing the unsalted game against an external instance oracle $h_{r^*}$ (with $r^* \leftarrow \mathbb{Z}_R$ chosen uniformly at random):
1. *(Zero external queries)* Repeat the following until it succeeds: simulate $f$ using a local purified oracle register $\mathcal{H}_{\mathrm{ora}} = \bigotimes_{s'=1}^K \mathbb{C}^R$ initialized in $|\hat{0}\rangle^{\otimes K}$; check $\mathrm{ok} = 1$; sample $s \leftarrow [K]$ uniformly at random; and measure $\{Q_s, I - Q_s\}$ on slot $s$ of $\mathcal{H}_{\mathrm{ora}}$, succeeding iff outcome is $I - Q_s$. (Each attempt succeeds with probability $\frac{1}{K} \Pr[\mathrm{ok} = 1] \sum_s \ell_s^2 > 0$, so the loop terminates w.p. $1$ and uses $0$ queries to $h_{r^*}$; equivalently, since Step 1 is completely independent of $h_{r^*}$, the resulting distribution over $(s, \frac{1}{\ell_s}(I - Q_s)|\tilde{\phi}_0\rangle)$ can be prepared directly in fixed depth without any loop.)
2. Conditioned on succeeding with salt $s$, slot $s$ of the state $\frac{1}{\ell_s}(I - Q_s)|\tilde{\phi}_0\rangle$ is $|\hat{0}\rangle_s = R^{-1/2} \sum_{r^* \in \mathbb{Z}_R} |r^*\rangle_s$, completely in product with the algorithm registers and all other slots $s' \ne s$. Discard slot $s$ and simulate running $U_s$ on the remaining state: for each query $|s', a, w\rangle$ of $U_s$,
   - answer the $s' \ne s$ branches using the internal register $\mathrm{ora}_{-s}$ (controlled on $s' \ne s$), and
   - answer the $s' = s$ branch using **2 queries** to the external oracle $h_{r^*}$ (1 query to write $h_{r^*}(a)$ into a fresh ancilla $|0\rangle$, CNOT that bit into $w$ controlled on $s' = s$, and 1 query to uncompute the ancilla).
3. Output the measured output qubit of $U_s$.

Since $h_{r^*}$ has $r^* \leftarrow \mathbb{Z}_R$ uniformly random and $P_s U_s$ is block-diagonal in the computational basis $\{|r^*\rangle_s\}$, for each fixed $s$ (with $\ell_s > 0$) the probability that $\mathcal{B}$ outputs $b(r^*)$ is exactly $\frac{1}{\ell_s^2} \|P_s U_s (I - Q_s)|\tilde{\phi}_0\rangle\|^2$. Because step 1 selects $s$ with probability $\ell_s^2 / \sum_{s'=1}^K \ell_{s'}^2$ and $\sum_{s'=1}^K \ell_{s'}^2 \le K$:
$$\nu_{\mathrm{unif}}(2T) \ge \Pr[\mathcal{B} \text{ outputs } b(r^*)] = \frac{\sum_{s=1}^K \|P_s U_s (I - Q_s)|\tilde{\phi}_0\rangle\|^2}{\sum_{s=1}^K \ell_s^2} \ge \frac{1}{K} \sum_{s=1}^K \|P_s U_s (I - Q_s)|\tilde{\phi}_0\rangle\|^2.$$
Substituting this bound completes the proof. $\square$

---

## 2. Reduction of Arbitrary-Gate $\mathsf{BQP}^A/\mathsf{qpoly}$ Circuits & Tower Diagonalization

Define the tower sequence $e(0) := 2$, $e(k + 1) := 2^{e(k)}$. For each $k \ge 1$, put $n_k := e(k)$ and $K_k := N_k := 2^{n_k}$. We define a random Boolean oracle $A : \{0,1\}^* \to \{0,1\}$ by partitioning the blocks $k = 1, 2, \dots$ into:
- **Odd $k$ ($\mathsf{SZK}$ blocks):** For each salt $s \in \{0,1\}^{n_k}$ independently, sample $r_s = (b_s, \sigma_s, \pi_s)$ uniformly at random from $\mathcal{R}_{N_k}^{\mathrm{SZK}} := \{0, 1\} \times S_{2N_k} \times S_{N_k}$ (identifying $\{0,1\}^{n_k} \cong [N_k]$ and $\{0,1\}^{n_k+1} \cong [2N_k]$). Define two injective maps $f_s, g_s : \{0,1\}^{n_k} \to \{0,1\}^{n_k + 1}$ by:
  - $f_s(z) := \sigma_s(z)$;
  - $g_s(z) := \sigma_s(\pi_s(z))$ if $b_s = 0$ (so $\mathrm{im}(f_s) = \mathrm{im}(g_s)$ identically), and $g_s(z) := \sigma_s(N_k + \pi_s(z))$ if $b_s = 1$ (so $\mathrm{im}(f_s) \cap \mathrm{im}(g_s) = \emptyset$).
  *(Check uniformity: for both $b_s = 0$ and $b_s = 1$, the map $(\sigma_s, \pi_s) \mapsto (f_s, g_s)$ is exactly $(N_k!)$-to-$1$ onto all $(2N_k)!$ pairs of injective maps $[N_k] \to [2N_k]$ with identical / disjoint ranges, respectively!)*
  Store the $j$-th bit ($0 \le j \le n_k$, written in binary of fixed length $\ell_k = \lceil \log_2(n_k + 1) \rceil$) of $f_s(z)$ (resp. $g_s(z)$) at the address $s \, 0 \, z \, \mathrm{bin}_{\ell_k}(j)$ (resp. $s \, 1 \, z \, \mathrm{bin}_{\ell_k}(j)$). Notice all addresses in block $k$ have exact length $L_k := 2 n_k + 1 + \ell_k \in (2 n_k, 3 n_k]$ (at $k = 1$, $n_1 = 4, \ell_1 = 3, L_1 = 12 = 3n_1$; for $k \ge 2$, $n_k \ge 16$ so $1 + \lceil \log_2(n_k+1)\rceil < n_k$).

- **Even $k$ ($\mathsf{UP} \cap \mathsf{coUP}$ blocks):** For each salt $s \in \{0,1\}^{n_k}$ independently, sample $r_s = (b_s, y_s)$ uniformly at random from $\mathcal{R}_{N_k}^{\mathrm{UP}} := \{0, 1\} \times \{0,1\}^{n_k}$. Set $h_s(y_s) = (1, b_s) \in \{0,1\}^2$ and $h_s(z) = (0, 0)$ for all $z \ne y_s$. Store bit $j \in \{0, 1\}$ of $h_s(z)$ at the address $s \, 0 \, z \, j$ (length $2n_k + 2$).

- All addresses not belonging to any block $k$ are mapped to $0$. Because $n_{k+1} = 2^{n_k} > 3 n_k$ for all $k \ge 1$ (check: $n_1 = 4, n_2 = 16 > 12$), all block address lengths are **strictly disjoint** and uniquely determine $k, s, c, z, j$.

Define the two languages:
$$\begin{aligned}
L_{\mathrm{SZK}}(A) &:= \bigl\{ s \in \{0,1\}^{n_k} : k \ge 1 \text{ odd and } b_s = 1 \bigr\}, \\
L_{\mathrm{UP}}(A) &:= \bigl\{ s \in \{0,1\}^{n_k} : k \ge 1 \text{ even and } b_s = 1 \bigr\}.
\end{aligned}$$

### Step 1: Class Memberships (for *every* $A$ in the support)

1. **$L_{\mathrm{SZK}}(A) \in \mathsf{SZK}^A$:** On input $s$ of length $n$, check in $O(\log n)$ time whether $n = n_k = e(k)$ for an odd $k \ge 1$; if not, reject. Otherwise, define the two polynomial-time probabilistic oracle circuits $C_0^A(z) = f_s(z)$ and $C_1^A(z) = g_s(z)$ (for $z \leftarrow \{0,1\}^{n_k}$, each making $n_k + 1$ queries to $A$ to read all bits of $f_s(z)$ or $g_s(z)$). When $b_s = 1$, their ranges are disjoint so the statistical distance is $\Delta(C_0^A(U_{n_k}), C_1^A(U_{n_k})) = 1 \ge 2/3$; when $b_s = 0$, both are uniform on the same set $\mathrm{im}(f_s)$ so $\Delta(C_0^A(U_{n_k}), C_1^A(U_{n_k})) = 0 \le 1/3$. Thus $L_{\mathrm{SZK}}(A)$ reduces in deterministic polynomial time to the relativized promise problem $\mathrm{SD}^A$ (Statistical Difference with threshold $(2/3, 1/3)$). Since Sahai–Vadhan (2003, Theorem 4.1) proves $\mathrm{SD} \in \mathsf{SZK}$ by a protocol and simulator that treat the sampling circuits $C_0, C_1$ strictly as black boxes (while the unbounded prover has full access to $A$), it relativizes verbatim: $\mathrm{SD}^A \in \mathsf{SZK}^A$, so $L_{\mathrm{SZK}}(A) \in \mathsf{SZK}^A$.

2. **$L_{\mathrm{UP}}(A) \in \mathsf{UP}^A \cap \mathsf{coUP}^A \subseteq \mathsf{NP}^A \cap \mathsf{coNP}^A$:** On input $s$ of length $n$, check in $O(\log n)$ time whether $n = n_k = e(k)$ for an even $k \ge 1$. For membership in $\mathsf{UP}^A$, reject if not; else guess $z \in \{0,1\}^{n_k}$ and accept iff $A(s0z0) = 1 \land A(s0z1) = 1$ (unique accepting witness $z = y_s$ when $b_s = 1$; zero when $b_s = 0$). For membership in $\mathsf{coUP}^A$, accept if not; else guess $z \in \{0,1\}^{n_k}$ and accept iff $A(s0z0) = 1 \land A(s0z1) = 0$ (unique accepting witness $z = y_s$ when $b_s = 0$; zero when $b_s = 1$).

### Step 2: Unconditional Unsalt Lower Bounds $\nu_{\mathrm{unif}}(Q)$

1. **Odd $k$ (Set Equality):** Given a single instance $(f, g) : [N_k] \to [2N_k]$ drawn uniformly conditioned on $\mathrm{im}(f) = \mathrm{im}(g)$ ($b = 0$) or $\mathrm{im}(f) \cap \mathrm{im}(g) = \emptyset$ ($b = 1$), each query to the Boolean oracle bit $f(z)_j$ or $g(z)_j$ is answered by 1 query to $(f, g)$ (or 2 queries if uncomputing the remaining bits of the evaluation). Thus any $Q$-query quantum algorithm outputting $b$ yields a $2Q$-query distinguisher for Set Equality with $M = 2N_k$. By Zhandry (2015, `arXiv:1312.1027v3`, Theorem 4.1), its advantage is at most $C_{\mathrm{Z}} (2Q)^3 / N_k$, so
   $$\nu_{\mathrm{unif}}^{\mathrm{SZK}}(Q) \le \frac{1}{2} + \frac{4 C_{\mathrm{Z}} Q^3}{N_k}.$$
   Applying Lemma 2 with $Q = 2T$ gives $\nu_{\mathrm{unif}}^{\mathrm{SZK}}(2T) \le \frac{1}{2} + \frac{32 C_{\mathrm{Z}} T^3}{N_k}$.

2. **Even $k$ (Unique Marked Element, inline BBBV 1997 proof):** Let $h_{y, b} : \{0,1\}^{n_k} \times \{0,1\} \to \{0,1\}$ encode $(1, b)$ at $(y, 0), (y, 1)$ and $0$ everywhere else, and let $h_\emptyset \equiv 0$. For any $Q$-query quantum algorithm $\mathcal{B}$ outputting a single bit, let $w_{(y, j)}$ be the total query weight of $\mathcal{B}^{h_\emptyset}$ on address $(y, j)$, so $\sum_{y \in \{0,1\}^{n_k}} (w_{(y,0)} + w_{(y,1)}) \le Q$. By the BBBV hybrid argument, $\||\psi_Q(h_{y,b})\rangle - |\psi_Q(h_\emptyset)\rangle\|_2 \le 2\sqrt{Q(w_{(y,0)} + w_{(y,1)})}$, so by the triangle inequality $\||\psi_Q(h_{y,1})\rangle - |\psi_Q(h_{y,0})\rangle\|_2 \le 4\sqrt{Q(w_{(y,0)} + w_{(y,1)})}$. Since $|\Pr[\mathcal{B}^{h_{y,1}}=1] - \Pr[\mathcal{B}^{h_{y,0}}=1]| \le \||\psi_Q(h_{y,1})\rangle - |\psi_Q(h_{y,0})\rangle\|_2$ for unit vectors, averaging over $y \leftarrow \{0,1\}^{n_k}$ and applying Cauchy–Schwarz gives
   $$\Pr[\mathcal{B}^{h_{y,b}} = b] - \frac{1}{2} = \frac{1}{2N_k} \sum_y \bigl(\Pr[\mathcal{B}^{h_{y,1}}=1] - \Pr[\mathcal{B}^{h_{y,0}}=1]\bigr) \le \frac{2\sqrt{Q}}{N_k} \sqrt{N_k Q} = \frac{2Q}{\sqrt{N_k}}.$$
   Thus $\nu_{\mathrm{unif}}^{\mathrm{UP}}(2T) \le \frac{1}{2} + \frac{4T}{\sqrt{N_k}}$.

### Step 3: Diagonalization Over All (Possibly Nonuniform, Arbitrary-Gate) $\mathsf{BQP}^A/\mathsf{qpoly}$ Families

Suppose $L_{\mathrm{SZK}}(A) \in \mathsf{BQP}^A/\mathsf{qpoly}$ (the argument for $L_{\mathrm{UP}}(A)$ is identical on even $k$). Then there exists a constant $d \ge 1$ such that for every $n \ge 1$, some quantum oracle circuit $C_n^A$ of size $\le n^d + d$ (over arbitrary 2-qubit gates in $U(4)$ plus $O_A$) and some $(n^d + d)$-qubit advice state $|\psi_n\rangle$ decide $L_{\mathrm{SZK}}(A) \cap \{0,1\}^n$ with error $\le 1/3$.

First amplify by taking $54$ parallel copies of $(C_n^A, |\psi_n\rangle)$ and outputting the majority vote (Hoeffding: error $\le e^{-2(1/6)^2 \cdot 54} = e^{-3} < 1/12$). Next, apply the **Solovay–Kitaev theorem** to approximate each non-oracle gate by gates from the finite universal set $\{H, T, \mathrm{CNOT}\}$ to operator-norm error at most $\frac{1}{100 \cdot G_0}$, where $G_0 \le 54(n^d + d) + O(1)$ is the number of non-oracle gates; this leaves the number of oracle queries unchanged ($\le 54(n^d + d)$), increases the total gate count to $O(n^d \cdot \mathrm{polylog}(n))$, and changes the acceptance probability on every input $s \in \{0,1\}^n$ by at most $1/100$ — so the resulting circuit accepts YES instances w.p. $\ge 11/12 - 1/100 > 0.90$ and NO instances w.p. $\le 1/12 + 1/100 < 0.10$.

Encoding the approximated $\{H, T, \mathrm{CNOT}, O_A\}$-circuit description as a classical bitstring $d_n$ of length $O(n^d \cdot \mathrm{polylog}(n))$ and appending it to $|\psi_n\rangle^{\otimes 54}$, there exists an integer $j \ge 1$ (depending only on $d$) such that for all sufficiently large $n$, a **fixed universal** quantum oracle algorithm $U_{n, j}^A$ (parameterized solely by $(n, j)$, using a fixed $T_j(n)$-round programmable structure on $\le n^j$ working wires with query-address register width capped at $T_j(n) := n^j$ so that even arbitrary bad advice states make $\le T_j(n)$ queries of length $\le T_j(n)$) receives an $S_j(n)$-qubit advice state $|\sigma_n\rangle = |d_n\rangle |\psi_n\rangle^{\otimes 54}$ with $S_j(n) := n^j$ and decides $L_{\mathrm{SZK}}(A) \cap \{0,1\}^n$ with success probability $\ge 0.90$ on *every* $s \in \{0,1\}^n$.

For each $j \ge 1$ and odd $k \ge 1$, let $E_{j, k}$ be the event that there exists an $S_j(n_k)$-qubit state $|\sigma\rangle$ such that $U_{n_k, j}^A(s, |\sigma\rangle)$ outputs $b_s$ w.p. $\ge 0.90$ for all $s \in \{0,1\}^{n_k}$. Set $k_j^*(n) := 2\lceil 50 S_j(n) \rceil + 1 > 100 S_j(n)$ and $P_j(n) := (k_j^*(n) - 1)(T_j(n) + 1) = O(n^{2j})$. Because $n_{k+1} = 2^{n_k}$ and $N_k = K_k = 2^{n_k}$ grow exponentially in $n_k$ while $S_j(n_k), T_j(n_k), P_j(n_k)$ are polynomial in $n_k$, there exists $k_0(j)$ such that for all odd $k \ge k_0(j)$:
1. $T_j(n_k) < 2 n_{k+1}$ (so $U_{n_k, j}^A$ can never query any block $k' > k$, whose addresses have length $> 2 n_{k'}$);
2. $K_k > P_j(n_k)$, $3\sqrt{P_j(n_k) / K_k} \le 0.01$, and $\frac{32 C_{\mathrm{Z}} T_j(n_k)^3}{N_k} \le 0.01$.

For any odd $k \ge k_0(j)$ and any fixed realization $A_{< k}$ of all blocks $k' < k$ (hardcoded into $U_{n_k, j}$ without changing $S_j$ or $T_j$), applying Lemmas 1 and 2 to block $k$ (the bound holds trivially if $\mathbb{E}_{A_k}[X_{j,k}(A_k) \mid A_{<k}] = 0$) yields (using Bernoulli's inequality $(1 + 1/100)^{100} \ge 2$, hence $2^{S_j/k_j^*} < 2^{1/100} \le 1 + 1/100$):
$$\mathbb{E}_{A_k}\bigl[X_{j, k}(A_k) \mid A_{< k}\bigr] \le \Bigl(1 + \frac{1}{100}\Bigr)\Bigl(\frac{1}{2} + 0.01 + 0.01\Bigr) = 1.01 \cdot 0.52 = 0.5252.$$
By Markov's inequality, uniformly over every $A_{< k}$:
$$\Pr_{A_k}\bigl[E_{j, k} \mid A_{< k}\bigr] \le \Pr_{A_k}\bigl[X_{j, k}(A_k) \ge 0.90 \mid A_{< k}\bigr] \le \frac{0.5252}{0.90} < \frac{3}{4}.$$
By the chain rule of conditional probability, for every $j \ge 1$ and every $k_1 \ge k_0(j)$:
$$\Pr_A\bigl[\forall \text{ odd } k \ge k_1 : E_{j, k}\bigr] \le \prod_{\substack{k \ge k_1 \\ k \text{ odd}}} \frac{3}{4} = 0.$$
By countable subadditivity over all $(j, k_1) \in \mathbb{N}^+ \times \mathbb{N}^+$, $\Pr_A[L_{\mathrm{SZK}}(A) \in \mathsf{BQP}^A/\mathsf{qpoly}] = 0$.

By the identical argument on even $k \ge k_0'(j)$ (requiring $\frac{4 T_j(n_k)}{\sqrt{N_k}} \le 0.01$), $\Pr_A[L_{\mathrm{UP}}(A) \in \mathsf{BQP}^A/\mathsf{qpoly}] = 0$. Hence with probability $1$ over $A$, both $\mathsf{SZK}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$ and $\mathsf{UP}^A \cap \mathsf{coUP}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$ (hence $\mathsf{NP}^A \cap \mathsf{coNP}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$) hold simultaneously. $\square$
