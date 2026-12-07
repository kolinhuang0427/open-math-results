# Resolution of Fortnow–Rogers (1998/1999) §4.1: A Relativized World with $\mathbf{P}=\mathbf{BPP}=\mathbf{BQP}$ and Cryptographic One-Way Functions

## 1. Exact Primary-Source Statement & Main Result

From Lance Fortnow and John D. Rogers, *"Complexity Limitations on Quantum Computation"*, `arXiv:cs/9811023v1` (*J. Comput. Syst. Sci.* 59(2):240–252, 1999; DOI `10.1006/jcss.1999.1651`), Section 4.1 (*Cryptographic One-Way Functions*, `cs_9811023v1.src` lines 818–825):

> The assumption $\mathbf{P}\neq\mathbf{UP}$ does not necessarily imply the existence of *cryptographic* one-way functions, i.e., functions not invertible on a large fraction of inputs with nonuniform polynomial-size circuits. Whether there exists a relativized world where $\mathbf{BPP}=\mathbf{BQP}$ and cryptographic one-way functions exist remains an interesting open question.

We resolve this question **in the affirmative**, obtaining a stronger collapse ($\mathbf{P}^O = \mathbf{BPP}^O = \mathbf{BQP}^O$ and $\mathbf{P}^O/\mathrm{poly} = \mathbf{BPP}^O/\mathrm{poly} = \mathbf{BQP}^O/\mathrm{poly}$) together with cryptographic one-way functions that are average-case secure against all nonuniform polynomial-size classical and quantum oracle circuits.

---

### Main Theorem (Theorem 1)

There exists an explicit probability distribution over classical oracles $O = O(R, \theta) \subseteq \{0, 1\}^*$, induced by a countable product probability measure $\mathbb{P}$ on $(R, \theta)$, such that with probability $1$ over $(R, \theta) \sim \mathbb{P}$, all of the following hold simultaneously:

1. **Deterministic & Nonuniform Quantum Collapse:**
   $$\mathbf{P}^O = \mathbf{BPP}^O = \mathbf{BQP}^O \qquad \text{and} \qquad \mathbf{P}^O/\mathrm{poly} = \mathbf{BPP}^O/\mathrm{poly} = \mathbf{BQP}^O/\mathrm{poly}.$$
2. **Cryptographic One-Way Functions ($\mathbf{P}^O/\mathrm{poly}$- and $\mathbf{BQP}^O/\mathrm{poly}$-Secure):**
   There exists a polynomial-time computable, honest, injective (one-to-one on all of $\{0, 1\}^*$) oracle function $f^O : \{0, 1\}^* \to \{0, 1\}^*$ (with $|f^O(x)| = 3|x|$) — and hence also a strictly length-preserving polynomial-time computable oracle function $g^O : \{0, 1\}^* \to \{0, 1\}^*$ ($|g^O(w)| = |w|$) — such that for every nonuniform polynomial-size classical oracle circuit family $\{C_n\}$ (and every nonuniform polynomial-size quantum oracle circuit family $\{Q_n\}$) and every constant $d \ge 1$, for all sufficiently large $n$:
   $$\Pr_{x \leftarrow \{0, 1\}^n}\Big[ f^O\big(C_n^O(f^O(x))\big) = f^O(x) \Big] < n^{-d},$$
   and similarly for $g^O$ and $Q_n^O$.

In particular, there exists a classical oracle $O$ relative to which $\mathbf{BPP}^O = \mathbf{BQP}^O$ (indeed $\mathbf{P}^O = \mathbf{BPP}^O = \mathbf{BQP}^O$) and cryptographic one-way functions exist.

---

### High-Level Proof Idea & Why Naive Constructions Fail

Fortnow and Rogers (`cs_9811023v1.src` L843–848) suggested taking $C = H_{\mathrm{PSPACE}} \oplus R$ with $H_{\mathrm{PSPACE}}$ independent of a random oracle $R$, which guarantees cryptographic one-way functions easily, but collapsing $\mathbf{BQP}^{H_{\mathrm{PSPACE}} \oplus R}$ to $\mathbf{P}^{H_{\mathrm{PSPACE}} \oplus R}$ runs directly into the open Aaronson–Ambainis conjecture.

Instead, we construct a **quadratically stratified, smoothed Bernoulli $\mathbf{BQP}$-oracle** $O = (R, H)$ where $R = \{R_n\}_{n \ge 1}$ is a length-expanding random function $R_n : \{0, 1\}^n \to \{0, 1\}^{3n}$, and $H$ answers oracle quantum Turing machine queries $\langle M_e, z, 1^t, s \rangle$ of total length $m$ **only when $t \le \lfloor \sqrt{m} \rfloor$**, returning a single independent Bernoulli bit
$$H(q) = \mathbf{1}\!\left[ \theta_q \le \frac{1}{4} + \frac{1}{2} \Pr\big[ M_e^{O_{\le t}}(z) = 1 \big] \right], \qquad \theta_q \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}[0, 1].$$

Four classical pitfalls force this exact design (all four are verified quantitatively in `verify.py`, Suite 1):
1. **Sharp thresholds leak inversions (`PP` trap):** Answering $\mathbf{1}[p(q) \ge 1/2]$ (or any discontinuous threshold at $1/3$ or $2/3$) turns $H$ into a $\mathbf{PP}$-like oracle that inverts $R_n$ bit-by-bit in $n$ queries via acceptance probabilities $\frac{1}{2} \pm 2^{-n-1}$.
2. **Unstratified amplification via slope $> 1$ or Grover:** Even with continuous random thresholds, if $t$ can grow linearly with $m$ (additive length overhead per recursive level), then either a slope-$3$ map $g(p) = \mathrm{clip}(3(p - 1/3))$ or a $2$-query Grover step ($f(p) = p(3 - 4p)^2$, $|f'(1/2)| = 3 > 1$) amplifies a $2^{-n}$ bias into $\Omega(1)$ in $O(n)$ levels of total length $\mathrm{poly}(n)$. Enforcing **quadratic stratification $t \le \lfloor \sqrt{m} \rfloor$** keeps $H$ polynomial-time accessible while bounding the nesting depth of $H$-queries reachable by any $n^C$-size circuit to a **constant** $k = \lfloor \log_2 C \rfloor + 1 = O(1)$ independent of $n$.
3. **Boundary density blowup:** If $g(p)$ ever approaches $0$ or $1$, conditioning on $H'(q) = b$ compresses $\theta_q$ into an arbitrarily tiny interval, blowing up the posterior sensitivity. Keeping $g(p) = \frac{1}{4} + \frac{1}{2} p \in [\frac{1}{4}, \frac{3}{4}]$ guarantees that conditioned on the *entire* hybrid oracle $H'_{\le k}$, every threshold $\theta_q$ remains mutually independent with conditional probability density **at most $4$ everywhere on $[0, 1]$**.
4. **Nonuniform advice ($\mathbf{P}^O/\mathrm{poly}$):** To defeat all $\le 2^{n^{2C+1}}$ circuits of size $n^C$, we evaluate a fixed circuit $C_n$ on $M = n^{2C+2}$ distinct challenges $(X_1^*, \dots, X_M^*)$ sampled without replacement and condition on the exact execution transcript $\mathcal{T}_{\ell - 1} = \tau$ of the first $\ell - 1$ runs. Crucially, for any deterministic classical circuit $C_n$, the event $\{\mathcal{T}_{\ell - 1} = \tau\}$ is **identical** to a finite pointwise constraint $\{R|_{U_R} = v,\; H|_{Q_H} = b\}$ of polynomial size $|U_R|, |Q_H| \le P = \mathrm{poly}(n)$. On a coupled single-point perturbation space $\Omega_\tau$, the exact marginal symmetry $\Pr[H|_{Q_H} = b] = \Pr[H'|_{Q_H} = b]$ yields $\Pr[G \setminus G'] = \Pr[G' \setminus G]$, converting a conditioning event of potentially tiny probability $4^{-P}$ into an *unweighted* $O((P+S) B_k)$ union bound via our inductive BBBV stratum sensitivity bound!

---

## 2. Computational Models and Oracle Construction

### 2.1. Oracle Quantum Turing Machines and Classical Oracle Circuits

Following Fortnow–Rogers (`arXiv:cs/9811023v1` §2.2–§2.3) and Bernstein–Vazirani [BV97]:
- **Well-formed oracle QTMs:** A quantum Turing machine $M$ has finite state set (including initial state $q_0$, pre-query state $q_{\mathrm{query}}$, post-query state $q_{\mathrm{ans}}$, and accepting states $Q_{\mathrm{acc}}$), finite work and query tape alphabets, and a transition table with real rational amplitudes in $\{-1, -\frac{4}{5}, -\frac{3}{5}, 0, \frac{3}{5}, \frac{4}{5}, 1\}$. Following [BV97, BBBV97], in state $q_{\mathrm{query}}$ with query string $w$ and answer bit $b$ on the query tape, the machine transitions with amplitude $1$ to $q_{\mathrm{ans}}$ with query string $w$ and answer bit $b \oplus O(w)$ without moving heads, while all transitions from states $q \ne q_{\mathrm{query}}$ are independent of $O$. Writing $\widetilde{U}_O$ for the unitary operator mapping $|q_{\mathrm{query}}, w, b, \mathrm{rest}\rangle \mapsto |q_{\mathrm{query}}, w, b \oplus O(w), \mathrm{rest}\rangle$ and acting as $I$ on all non-query configurations, the one-step transition operator satisfies the exact factorization $U_M^O = U_M^{\emptyset} \widetilde{U}_O$, where $U_{\mathrm{step}} := U_M^{\emptyset}$ is independent of $O$ and unitary. By Bernstein–Vazirani [BV97, Theorem 5.3], global unitarity of $U_M^{\emptyset}$ is equivalent to finitely checkable local syntactic conditions on $M$'s transition table; hence the set of all well-formed oracle QTMs admits a fixed effective enumeration $\{M_e\}_{e \ge 1}$. Moreover, this enumeration contains a fixed universal oracle QTM $M_{e_{\mathrm{univ}}}$ that simulates any explicit quantum oracle circuit $Q$ over the universal rational gate set $\{R = \frac{1}{5}\begin{pmatrix} 3 & -4 \\ 4 & 3 \end{pmatrix}, \mathrm{CCNOT}, X, U_O\}$ on input $y$ in polynomial time $t_{\mathrm{sim}}(|Q|, |y|)$ (preserving acceptance probability exactly). By Adleman–DeMarrais–Huang [ADH97] and Solovay–Kitaev (since $R^{-1} = X R X$ generates a dense subgroup of $SO(2)$, and $\{R, \mathrm{CCNOT}, X\}$ generates a dense subgroup of $O(2^m)$ with overhead $O(\mathrm{polylog}(S'))$ per gate, or directly $O(S')$ per gate via powers of $R$), any size-$S$ quantum oracle circuit over any fixed finite universal complex gate set (e.g. $\{H, T, \mathrm{CNOT}, U_O\}$) can first be amplified to error $\le \frac{1}{12}$ (yielding size $S' = O(S)$) and then compiled gate-by-gate to precision $\frac{1}{12 S'}$ over $\{R, \mathrm{CCNOT}, X, U_O\}$, yielding a polynomial-size rational-gate circuit whose acceptance probability lies within $\frac{1}{12}$ of the amplified circuit on every input and every oracle (preserving acceptance probability $\ge \frac{5}{6} > \frac{2}{3}$ on YES inputs and $\le \frac{1}{6} < \frac{1}{3}$ on NO inputs, i.e., avoiding the open gap $(\frac{1}{6}, \frac{5}{6}) \supset (\frac{1}{3}, \frac{2}{3})$).
- **Query length bound:** Starting with empty query tape, in $t$ steps the query-tape head moves at most $t$ cells, so every oracle string $w$ queried by $M_e^O(z)$ in $t$ steps satisfies $|w| \le t$ (even allowing a convention where the head reads an extra cell, $|w| \le t + 1$; our stratification accommodates both with room to spare).
- **Acceptance probability:** Let $|\psi_t^O\rangle = (U_M^O)^t |c_{\mathrm{init}}(z)\rangle$ be the configuration state after $t$ steps and $\Pi_{\mathrm{acc}}$ the orthogonal projector onto accepting configurations. Define
  $$p(M_e, z, t; O) := \big\| \Pi_{\mathrm{acc}} |\psi_t^O\rangle \big\|^2 \in [0, 1].$$
  A language $L$ is in $\mathbf{BQP}^O$ iff there exist $e \ge 1$ and a polynomial $t(n)$ such that for all $x \in \{0, 1\}^*$, $p(M_e, x, t(|x|); O) \ge \frac{2}{3}$ when $x \in L$ and $\le \frac{1}{3}$ when $x \notin L$.
- **Nonuniform polynomial-size classical oracle circuits ($\mathbf{P}^O/\mathrm{poly}$):** A classical oracle circuit $C$ of size $S$ on $3n$ input bits and $n$ output bits is a sequence of at most $S$ gates $g_1, \dots, g_S$ where each gate is either a fan-in-$2$ `NAND` gate or an `ORACLE` gate of arity (query length) $\ell \in \{0, 1, \dots, S\}$ taking wires from the $3n$ inputs, constants $\{0, 1\}$, and earlier gate outputs (at most $3n + 2 + S$ wires), together with $n$ output wire indices. (Note: allowing arbitrary gate arity $\ell \le S$ at unit gate cost is *more* permissive than counting wires as size, and also strictly subsumes polynomial-time deterministic oracle Turing machines with polynomial advice.) For any $C \ge 2$ and $S = n^C \ge 4n$ (all $n \ge 4$), the number of available wires is $\le 2S$, each gate has at most $(2S)^2 + \sum_{\ell=0}^S (2S)^\ell \le 2(2S)^{S+1} \le (2S)^{S+2}$ choices, and the total number of circuits of size $\le S$ is at most:
  $$\mathcal{N}_{\mathrm{circ}}(S) \;\le\; (2S)^{S(S+2) + n} \;\le\; (2S)^{2 S^2} \;\le\; 2^{2 S^2 \lceil \log_2(2S) \rceil} \;\le\; 2^{n^{2C + 1}}$$
  for all $n$ satisfying $2(C \lceil \log_2 n \rceil + 2) \le n$.

### 2.2. Prefix-Free Encoding and Oracle Partition

Define the prefix-free bit-doubling code $\mathrm{pf} : \{0, 1\}^* \to \{0, 1\}^*$ by doubling each bit of $u$ and appending `01` (so $|\mathrm{pf}(u)| = 2|u| + 2$). For integers $e \ge 1$, $t \ge 1$, and strings $x, s \in \{0, 1\}^*$, define:
$$\mathrm{enc}(e, x, t, s) := \mathrm{pf}(\mathrm{bin}(e)) \,\|\, \mathrm{pf}(x) \,\|\, 1^t 0 \,\|\, s,$$
where $\mathrm{bin}(e) \in 1\{0, 1\}^*$ is the standard binary representation of $e$. Clearly $\mathrm{enc}$ is injective and uniquely decodable in linear time, with exact length
$$|\mathrm{enc}(e, x, t, s)| = 2|\mathrm{bin}(e)| + 2|x| + t + 5 + |s| \ge 8.$$

For each $n \ge 1$, set $\ell_n := \lceil \log_2(3n) \rceil$ and $L_R(n) := 1 + n + \ell_n$. Notice that $L_R(n) > n$ for all $n \ge 1$, and $L_R(n+1) - L_R(n) = 1 + (\ell_{n+1} - \ell_n) \ge 1$, so $L_R$ is **strictly increasing** in $n$. Hence the strings
$$u(x, j) := 0 \,\|\, x \,\|\, \mathrm{bin}_{\ell_n}(j - 1) \qquad (n \ge 1,\; x \in \{0, 1\}^n,\; j \in \{1, \dots, 3n\})$$
(where $\mathrm{bin}_{\ell_n}(j-1)$ is the $\ell_n$-bit binary encoding of $j-1$) are pairwise distinct across all $(n, x, j)$, with $|u(x, j)| = L_R(n)$.

### 2.3. Definition of the Random Oracle $O = (R, H)$

Let $(\Omega, \mathcal{F}, \mathbb{P})$ be the countable product probability space
$$\Omega := \left(\prod_{n=1}^\infty \prod_{x \in \{0, 1\}^n} \prod_{j=1}^{3n} \{0, 1\}\right) \times \left(\prod_{q \in \{0, 1\}^*} [0, 1]\right)$$
equipped with the product $\sigma$-algebra and product probability measure $\mathbb{P}$ under which all bits $R_n(x)_j \sim \mathrm{Unif}(\{0, 1\})$ and all thresholds $\theta_q \sim \mathrm{Unif}[0, 1]$ are mutually independent. Write $R_n(x) := R_n(x)_1 \cdots R_n(x)_{3n} \in \{0, 1\}^{3n}$.

Define the smoothing map $g : [0, 1] \to [\frac{1}{4}, \frac{3}{4}]$ by
$$g(p) := \frac{1}{4} + \frac{1}{2} p.$$

For each $\omega = (R, \theta) \in \Omega$, we define $O = O(\omega) \subseteq \{0, 1\}^*$ by **strong recursion on string length** $L = 0, 1, 2, \dots$:
- **Empty string:** $\epsilon \notin O$.
- **`0`-part (random function $R$):** For $w = 0 \| v$ of length $L \ge 1$: if $w = u(x, j)$ for the unique $(n, x, j)$ with $L_R(n) = L$, $x \in \{0, 1\}^n$, $1 \le j \le 3n$, set $O(w) := R_n(x)_j$; otherwise set $O(w) := 0$.
- **`1`-part (stratified smoothed $\mathbf{BQP}$ oracle $H$):** For $w = 1 \| q$ of length $L = m + 1$ (so $|q| = m$):
  - If $q$ decodes to $(e, x, t, s)$ via $\mathrm{enc}$ with $e \ge 1$, $t \ge 1$, and **$t \le \lfloor \sqrt{m} \rfloor$** (equivalently $m \ge t^2$), then set
    $$p(q; O) := p(M_e, x, t; O_{\le t}) \in [0, 1], \qquad H(q) := O(1 \| q) := \mathbf{1}\!\left[ \theta_q \le g\big(p(q; O)\big) \right].$$
  - Otherwise, set $H(q) := O(1 \| q) := 0$.

#### Lemma 1 (Well-Definedness and Measurability)
For every $\omega = (R, \theta) \in \Omega$, $O(\omega)$ is uniquely defined, and for every integer $L \ge 0$, the finite prefix $O_{\le L}(\omega)$ is a measurable function of the finitely many coordinates $\{R_n(x)_j : L_R(n) \le L\}$ and $\{\theta_q : |q| < L\}$.

*Proof.* Every valid query $q = \mathrm{enc}(e, x, t, s)$ satisfies $m = |q| \ge 8$, so $t \le \lfloor \sqrt{m} \rfloor \le m - 5 < m + 1 = |1 \| q|$ (in fact $t + 1 < m + 1$). Thus $p(M_e, x, t; O_{\le t})$ depends only on $O_{\le m}$, which is already determined by the recursion hypothesis. Strong induction on $L$ gives uniqueness and finite-coordinate measurability. $\square$

---

## 3. Collapse $\mathbf{P}^O = \mathbf{BPP}^O = \mathbf{BQP}^O$ and $\mathbf{P}^O/\mathrm{poly} = \mathbf{BQP}^O/\mathrm{poly}$

#### Theorem 2 (Probability-$1$ Deterministic Collapse)
With probability $1$ over $(R, \theta) \sim \mathbb{P}$:
$$\mathbf{P}^O = \mathbf{BPP}^O = \mathbf{BQP}^O \qquad \text{and} \qquad \mathbf{P}^O/\mathrm{poly} = \mathbf{BPP}^O/\mathrm{poly} = \mathbf{BQP}^O/\mathrm{poly}.$$

*Proof.* The inclusions $\mathbf{P}^O \subseteq \mathbf{BPP}^O \subseteq \mathbf{BQP}^O$ and $\mathbf{P}^O/\mathrm{poly} \subseteq \mathbf{BPP}^O/\mathrm{poly} \subseteq \mathbf{BQP}^O/\mathrm{poly}$ hold relative to every oracle $O$.

For the reverse inclusions, fix any triple $(e, z, t) \in \mathbb{N}_{\ge 1} \times \{0, 1\}^* \times \mathbb{N}_{\ge 1}$ with $m_z := |z|$, and define the deterministic parameters:
$$K(e, m_z, t) := 1152 (m_z + e + t), \qquad r(e, m_z, t) := t^2 + m_z + e + 20.$$
Note that $2^r \ge 2^{20} \cdot 2^{m_z + e + t} > 1152(m_z + e + t) = K$, so the first $K$ strings $s_1, \dots, s_K \in \{0, 1\}^r$ (in standard $r$-bit binary order) are well-defined and pairwise distinct. For each $j \in \{1, \dots, K\}$, set $q_j := \mathrm{enc}(e, z, t, s_j)$. Every $q_j$ has the **exact same length**
$$m = 2|\mathrm{bin}(e)| + 2 m_z + t + 5 + r \ge t^2,$$
so $t \le \lfloor \sqrt{m} \rfloor < m + 1$, and all $q_1, \dots, q_K$ are distinct strings of length $m$.

Condition on the $\sigma$-algebra $\mathcal{G}_m := \sigma(R_{\le m}, \{\theta_{q'} : |q'| < m\})$. By Lemma 1, $O_{\le m}$ (and hence the acceptance probability $p := p(M_e, z, t; O_{\le t})$) is $\mathcal{G}_m$-measurable, while $\theta_{q_1}, \dots, \theta_{q_K}$ (all indexed by strings of length $m$) are i.i.d. $\mathrm{Unif}[0, 1]$ independent of $\mathcal{G}_m$. Thus conditioned on $\mathcal{G}_m$, the bits $H(q_1), \dots, H(q_K)$ are conditionally i.i.d. $\mathrm{Bernoulli}(\mu)$ with $\mu := g(p) = \frac{1}{4} + \frac{1}{2} p$.

Define the bad event
$$B_{e, z, t} := \left\{ p \notin \left(\frac{1}{3}, \frac{2}{3}\right) \;\text{ and }\; \mathbf{1}\!\left[\frac{1}{K} \sum_{j=1}^K H(q_j) > \frac{1}{2}\right] \ne \mathbf{1}\!\left[p \ge \frac{2}{3}\right] \right\}.$$
Conditioned on $\mathcal{G}_m$:
- If $p \in (\frac{1}{3}, \frac{2}{3})$, then $\Pr[B_{e, z, t} \mid \mathcal{G}_m] = 0$.
- If $p \ge \frac{2}{3}$, then $\mu \ge \frac{1}{4} + \frac{1}{3} = \frac{7}{12} = \frac{1}{2} + \frac{1}{12}$; if $p \le \frac{1}{3}$, then $\mu \le \frac{1}{4} + \frac{1}{6} = \frac{5}{12} = \frac{1}{2} - \frac{1}{12}$. In both cases, by Hoeffding's inequality:
  $$\Pr\big[B_{e, z, t} \,\big|\, \mathcal{G}_m\big] \;\le\; \exp\!\left( -2 K \left(\frac{1}{12}\right)^2 \right) = \exp\!\left( -2 \cdot 1152 (m_z + e + t) \cdot \frac{1}{144} \right) = e^{-16(m_z + e + t)}.$$
Taking expectations removes the conditioning: $\Pr[B_{e, z, t}] \le e^{-16(m_z + e + t)}$. Summing over all $(e, z, t)$:
$$\sum_{e=1}^\infty \sum_{m_z = 0}^\infty \sum_{z \in \{0, 1\}^{m_z}} \sum_{t=1}^\infty \Pr[B_{e, z, t}] \;\le\; \left(\sum_{e=1}^\infty e^{-16 e}\right) \left(\sum_{m_z = 0}^\infty (2 e^{-16})^{m_z}\right) \left(\sum_{t=1}^\infty e^{-16 t}\right) < \infty,$$
since $e > 2$ implies $2 e^{-16} < 2^{-15} < 1$. By the Borel–Cantelli lemma, with probability $1$ over $(R, \theta)$, only **finitely many** triples $(e, z, t)$ experience $B_{e, z, t}$.

Fix any oracle $O$ in this probability-$1$ event:
1. **$\mathbf{BQP}^O \subseteq \mathbf{P}^O$:** Let $L \in \mathbf{BQP}^O$ be decided by $M_e^O$ in polynomial time $t(n) \le n^c + c$ (taking $t(n) \ge n$ without loss of generality). Since $B_{e, x, t(|x|)}$ fails for only finitely many $x$, there exists $n_0$ such that for all $x$ with $|x| \ge n_0$, the deterministic majority of $H(\mathrm{enc}(e, x, t(|x|), s_1)), \dots, H(\mathrm{enc}(e, x, t(|x|), s_K))$ equals $L(x)$ exactly. Hardcoding the finitely many inputs $|x| < n_0$ yields a deterministic Turing machine deciding $L$ in time $O(K \cdot (m + 1)) = O((|x| + t(|x|))(t(|x|)^2 + |x|)) = \mathrm{poly}(|x|)$ relative to $O$. Thus $L \in \mathbf{P}^O$.
2. **$\mathbf{BQP}^O/\mathrm{poly} \subseteq \mathbf{P}^O/\mathrm{poly}$:** Let $L \in \mathbf{BQP}^O/\mathrm{poly}$ be decided by a polynomial-size quantum oracle circuit family $\{Q_n\}$ over the universal rational gate set. Feed $z = \langle Q_n, y \rangle$ (of length $m_z = \mathrm{poly}(n)$) to the fixed universal oracle QTM $M_{e_{\mathrm{univ}}}$ running in time $t_n = t_{\mathrm{sim}}(|Q_n|, n) = \mathrm{poly}(n)$. Because $B_{e_{\mathrm{univ}}, z, t_n}$ fails for only finitely many $(z, t_n)$, for all sufficiently large $n$ and **all** $y \in \{0, 1\}^n$ simultaneously, the deterministic $K(e_{\mathrm{univ}}, m_z, t_n)$-majority over $H(\mathrm{enc}(e_{\mathrm{univ}}, \langle Q_n, y \rangle, t_n, s_j))$ equals $L(y)$ exactly. Encoding $Q_n$ as polynomial advice gives a deterministic polynomial-size oracle circuit family deciding $L$. Thus $L \in \mathbf{P}^O/\mathrm{poly}$. $\square$

---

## 4. Sensitivity and Factorization Lemmas

#### Lemma 2 (Self-Contained BBBV Hybrid Bound)
Let $M_e$ be a well-formed oracle QTM running for $t$ steps on input $z$, and let $O, O' \subseteq \{0, 1\}^*$ be two oracles differing only on a set $E \subseteq \{0, 1\}^{\le t}$. For $w \in \{0, 1\}^{\le t}$, let $\Pi_w$ denote the orthogonal projector onto query-state configurations with query string $w$, and define the query magnitude
$$W_{M_e, z, t}^{O'}(w) := \sum_{s=0}^{t-1} \big\| \Pi_w |\psi_s^{O'}\rangle \big\|^2, \qquad W_{M_e, z, t}^{O'}(E) := \sum_{w \in E} W_{M_e, z, t}^{O'}(w).$$
Then $\sum_{w \in \{0, 1\}^{\le t}} W_{M_e, z, t}^{O'}(w) \le t$, and
$$\Big| p(M_e, z, t; O) - p(M_e, z, t; O') \Big| \;\le\; \big\| |\psi_t^O\rangle - |\psi_t^{O'}\rangle \big\| \;\le\; 2 \sqrt{ t \cdot W_{M_e, z, t}^{O'}(E) }.$$

*Proof.* Since $\{\Pi_w\}_{w \in \{0, 1\}^{\le t}}$ are pairwise orthogonal projectors summing to $\Pi_{\mathrm{query}} \le I$ and $|\psi_s^{O'}\rangle$ is a unit vector, $\sum_w \|\Pi_w |\psi_s^{O'}\rangle\|^2 \le 1$ at every step $s$, so $\sum_w W^{O'}(w) \le t$. Let $\Pi_E := \sum_{w \in E} \Pi_w$. Because $\widetilde{U}_O$ and $\widetilde{U}_{O'}$ are unitaries that agree on the range of $I - \Pi_E$, we have $\widetilde{U}_O - \widetilde{U}_{O'} = (\widetilde{U}_O - \widetilde{U}_{O'}) \Pi_E$ and $\|\widetilde{U}_O - \widetilde{U}_{O'}\|_{\mathrm{op}} \le 2$. By unitarity of $U_M^O$ and the telescoping identity:
$$|\psi_t^O\rangle - |\psi_t^{O'}\rangle = \sum_{s=0}^{t-1} (U_M^O)^{t - 1 - s} U_{\mathrm{step}} (\widetilde{U}_O - \widetilde{U}_{O'}) |\psi_s^{O'}\rangle,$$
taking norms and applying Cauchy–Schwarz gives:
$$\big\| |\psi_t^O\rangle - |\psi_t^{O'}\rangle \big\| \;\le\; \sum_{s=0}^{t-1} 2 \big\| \Pi_E |\psi_s^{O'}\rangle \big\| \;\le\; 2 \sqrt{ t \sum_{s=0}^{t-1} \big\| \Pi_E |\psi_s^{O'}\rangle \big\|^2 } = 2 \sqrt{ t \cdot W_{M_e, z, t}^{O'}(E) }.$$
Finally, for any two unit vectors $|\phi\rangle, |\psi\rangle$ and any orthogonal projector $\Pi_{\mathrm{acc}}$, the variational trace-distance inequality gives:
$$\Big| \|\Pi_{\mathrm{acc}} \phi\|^2 - \|\Pi_{\mathrm{acc}} \psi\|^2 \Big| \;\le\; \frac{1}{2} \big\| |\phi\rangle\langle\phi| - |\psi\rangle\langle\psi| \big\|_1 = \sqrt{1 - |\langle \phi | \psi \rangle|^2} \;\le\; \sqrt{2 - 2\,\mathrm{Re}\langle \phi | \psi \rangle} = \|\phi - \psi\|,$$
where we used $1 - |\langle \phi | \psi \rangle|^2 \le 2(1 - |\langle \phi | \psi \rangle|) \le 2(1 - \mathrm{Re}\langle \phi | \psi \rangle)$. $\square$

---

#### Lemma 3 (Strict Quadratic Stratification)
Fix integers $n \ge 2$ and $C \ge 2$, and set $S := n^C$ and $k := \lfloor \log_2 C \rfloor + 1$. Partition the `1`-part query strings $q \in \{0, 1\}^*$ of length $< n^{2^{k+1}}$ into strata:
$$\mathcal{S}_0 := \{q \in \{0, 1\}^* : |q| < n^2\}, \qquad \mathcal{S}_j := \{q \in \{0, 1\}^* : n^{2^j} \le |q| < n^{2^{j+1}}\} \quad (1 \le j \le k).$$
Then:
1. $2^k \le 2C$ and $n^{2^{k+1}} > S$, so every oracle query $1 \| q$ of length $\le S$ satisfies $q \in \bigcup_{j=0}^k \mathcal{S}_j$.
2. Every valid $q \in \mathcal{S}_0$ has step bound $t_q \le \lfloor \sqrt{|q|} \rfloor \le n - 1 < L_R(n)$ (indeed $t_q + 1 \le n < L_R(n)$), so $H|_{\mathcal{S}_0}$ does **not** depend on $R_n$.
3. For each $j \in \{1, \dots, k\}$, every valid $q \in \mathcal{S}_j$ has step bound $t_q \le \lfloor \sqrt{|q|} \rfloor \le n^{2^j} - 1 < n^{2^j} + 1 \le |1 \| q'|$ for every $q' \in \bigcup_{i \ge j} \mathcal{S}_i$ (indeed $t_q + 1 < |1 \| q'|$). Hence $p(q; O)$ depends **only** on $R_{\le n^{2^j} - 1}$ and $H|_{\mathcal{S}_0 \cup \dots \cup \mathcal{S}_{j-1}}$.

*Proof.* Since $k = \lfloor \log_2 C \rfloor + 1$, we have $\log_2 C < k \le \log_2 C + 1$, giving $C < 2^k \le 2C$ and $2^{k+1} > 2C > C$, so $n^{2^{k+1}} > n^C = S$ for all $n \ge 2$. For $q \in \mathcal{S}_0$, $|q| \le n^2 - 1 \implies \lfloor \sqrt{|q|} \rfloor \le n - 1$, while $L_R(n) = 1 + n + \lceil \log_2(3n) \rceil \ge n + 3$. For $q \in \mathcal{S}_j$, $|q| \le n^{2^{j+1}} - 1 \implies \lfloor \sqrt{|q|} \rfloor \le n^{2^j} - 1$, whereas every $q'$ in Stratum $\ge j$ has $|1 \| q'| = 1 + |q'| \ge n^{2^j} + 1$. $\square$

---

#### Lemma 4 (Coupled Perturbation Space and Exact Bayesian Factorization)
Fix $n \ge 2$, $C \ge 2$, $k = \lfloor \log_2 C \rfloor + 1$, a finite set $U_R$ of `0`-part oracle strings of length $\le \max(S, L_R(n))$ (where $S = n^C$) with a consistent bit assignment $v : U_R \to \{0, 1\}$ (i.e., $\Pr_{\mathbb{P}}[R|_{U_R} = v] > 0$, so $v(w) = 0$ for any $w \in U_R$ not of the form $u(x, j)$), and a finite set $A_{\mathrm{prev}} \subseteq \{0, 1\}^n$. Define
$$U_n := \{ x \in \{0, 1\}^n : \exists j \in \{1, \dots, 3n\},\; u(x, j) \in U_R \} \cup A_{\mathrm{prev}},$$
and assume $|U_n| \le P < 2^n$. Let $L_k := n^{2^{k+1}}$. Since $C \ge 2 \implies k \ge 2 \implies 2^{k+1} \ge 8$, we have $L_k > \max(S, L_R(n))$ for all $n \ge 2$, so every `0`-part and `1`-part string ever referenced in Strata $0, \dots, k$, in $U_R$, or by a size-$S$ circuit has length $\le L_k$ (and every `0`-part string or stratum index $q \in \bigcup_{j=0}^k \mathcal{S}_j$ has length $< L_k$).

Define the coupled finite-dimensional probability space $\Omega_\tau$ by sampling **mutually independently**:
- $R'$ uniformly at random from the nonempty finite set of all valid `0`-part assignments (on lengths $\le L_k$, assigning $0$ to strings not of the form $u(x, j)$ per Section 2.3) satisfying $R'|_{U_R} = v$;
- $X^* \sim \mathrm{Unif}(\{0, 1\}^n \setminus U_n)$;
- $Y^* \sim \mathrm{Unif}(\{0, 1\}^{3n})$;
- $\theta_{\le k} = \{\theta_q : q \in \bigcup_{j=0}^k \mathcal{S}_j\} \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}[0, 1]$.

Define $R$ to agree with $R'$ on every `0`-part string except that $R(u(X^*, j)) := Y^*_j$ for $1 \le j \le 3n$ (i.e., $R_n(X^*) := Y^*$). Let $H_{\le k} := H_{\le k}(R, \theta_{\le k})$ and $H'_{\le k} := H_{\le k}(R', \theta_{\le k})$ be generated from the **same** thresholds $\theta_{\le k}$. Then:
1. $(R, H_{\le k}, X^*, Y^*)$ has the **exact** joint distribution of $(R_{\le L_k}, H_{\le k}, X^*, R_n(X^*))$ under the original oracle measure $\mathbb{P}$ conditioned on $\{R|_{U_R} = v,\; X^* \notin U_n\}$.
2. $(R, H_{\le k})$ and $(R', H'_{\le k})$ have the **exact same** marginal distribution.
3. The environment $\mathcal{E} := (R', Y^*, H'_0, H'_1, \dots, H'_k)$ (where $H'_j := H'|_{\mathcal{S}_j}$) is a **finite-valued discrete random variable**, and every consistent realization $e$ (satisfying $H'_j(q) = 0$ on invalid $q$) has $\Pr[\mathcal{E} = e] > 0$. Conditioned on $\{\mathcal{E} = e\}$, the random variables $X^*$ and $\{\theta_q : q \in \bigcup_{j=0}^k \mathcal{S}_j\}$ are **mutually independent**, with $X^* \sim \mathrm{Unif}(\{0, 1\}^n \setminus U_n)$, and every valid $q \in \mathcal{S}_j$ has $\theta_q$ distributed uniformly on $[0, g(p'(q))]$ (if $H'_j(q) = 1$) or on $(g(p'(q)), 1]$ (if $H'_j(q) = 0$), hence with conditional Lebesgue density **at most $4$ everywhere on $[0, 1]$**.

*Proof.*
(1) Since $X^* \notin U_n$, none of the $3n$ strings $u(X^*, 1), \dots, u(X^*, 3n)$ lie in $U_R$. Thus $R|_{U_R} = R'|_{U_R} = v$ holds identically. Conditioned on any value $X^* = x \in \{0, 1\}^n \setminus U_n$, the bits of $R$ outside $U_R \cup \{u(x, j)\}_{j=1}^{3n}$ equal those of $R'$ (i.i.d. uniform on valid $u(\cdot, \cdot)$ coordinates), while the bits at $\{u(x, j)\}_{j=1}^{3n}$ equal $Y^*$ (i.i.d. uniform, independent of $R'$). Hence for every $x \notin U_n$, $(R, \theta_{\le k})$ given $X^* = x$ has the exact law of $(R_{\le L_k}, \theta_{\le k})$ under $\mathbb{P}(\cdot \mid R|_{U_R} = v)$, independent of $X^*$, and $Y^* = R_n(X^*)$.

(2) Immediate from (1): both $(R, \theta_{\le k})$ and $(R', \theta_{\le k})$ have the exact marginal distribution of $\mathbb{P}(\cdot \mid R|_{U_R} = v)$, and $H_{\le k}, H'_{\le k}$ apply the identical deterministic recursion to $(R, \theta_{\le k})$ and $(R', \theta_{\le k})$.

(3) Since $R'$, $Y^*$, and $H'_{\le k}$ take finitely many values, conditioning on $\{\mathcal{E} = e\}$ is elementary discrete conditioning. We factor the event $\{H'_{\le k} = h'_{\le k}\}$ by **string length** $m = 0, 1, \dots, L_k - 1$ using Lemma 1 (note that $\bigcup_{j=0}^k \mathcal{S}_j = \{0, 1\}^{< L_k}$): for every string $q$ of length $m$, if $q$ is valid then $t_q \le \lfloor \sqrt{m} \rfloor < m$ (Lemma 1), so $p'(q) := p(q; R', H'|_{<m})$ is a **deterministic function** of $(R', H'|_{<m})$ alone (independent of $X^*, Y^*$, and of $\{\theta_{q'} : |q'| < m\}$ given $H'|_{<m}$). Writing $I_q(r', h'|_{<m}, 1) := [0, g(p'(q))]$ and $I_q(r', h'|_{<m}, 0) := (g(p'(q)), 1]$ for valid $q$, and $I_q(r', h'|_{<m}, 0) := [0, 1]$ for invalid $q$ (with $h'(q) = 0$), strong induction on $m = 0, 1, \dots, L_k - 1$ gives the exact event identity on $\{R' = r'\}$:
$$\big\{ H'|_{< L_k} = h'|_{< L_k} \big\} \;=\; \bigcap_{m=0}^{L_k - 1} \bigcap_{|q| = m} \Big\{ \theta_q \in I_q\big(r', h'|_{<m}, h'(q)\big) \Big\}.$$
Consequently, the joint density at $(r', y^*, x^*, \theta_{\le k}, h'_{\le k})$ (discrete in $(r', y^*, x^*, h'_{\le k})$ and Lebesgue in $\theta_{\le k}$) is:
$$\Pr[R' = r'] \cdot 2^{-3n} \cdot \frac{1}{2^n - |U_n|} \cdot \prod_{m=0}^{L_k - 1} \prod_{|q| = m} \mathbf{1}\Big[ \theta_q \in I_q\big(r', h'|_{<m}, h'(q)\big) \Big].$$
Holding any consistent $e = (r', y^*, h'_{\le k})$ fixed, this expression factors completely into the uniform distribution on $x^* \in \{0, 1\}^n \setminus U_n$ times the product over all $q \in \bigcup_{j=0}^k \mathcal{S}_j$ of the indicator $\mathbf{1}[\theta_q \in I_q(r', h'|_{<m}, h'(q))]$. Normalizing each factor yields $\Pr[\mathcal{E} = e] > 0$ (since $\mathrm{Leb}(I_q) \ge \frac{1}{4}$ for every $q$) and mutual independence of $X^*$ and all $\theta_q$, with each $\theta_q \sim \mathrm{Unif}(I_q)$. Because $g(p'(q)) \in [\frac{1}{4}, \frac{3}{4}]$ for every valid $q$, $\mathrm{Leb}(I_q) \in [\frac{1}{4}, \frac{3}{4}]$, so the conditional density of $\theta_q$ is $\frac{1}{\mathrm{Leb}(I_q)} \le 4$ everywhere on $[0, 1]$. $\square$

---

#### Lemma 5 (Inductive Stratum Flip Bound)
In the setting of Lemma 4, let $N' := 2^n - |U_n| \ge 2$ and define
$$B_0 := 0, \qquad B_j := 16 \, n^{2^{j+1}} (N')^{-1 / 2^j} \quad (1 \le j \le k).$$
Then for **every** consistent realization of $\mathcal{E} = (R', Y^*, H'_0, \dots, H'_k)$, every $j \in \{0, 1, \dots, k\}$, and every $q \in \mathcal{S}_j$:
$$\Pr_{X^*, \theta_{\le k}}\Big[ H_j(q) \ne H'_j(q) \,\Big|\, \mathcal{E} \Big] \;\le\; B_j.$$

*Proof.* Fix $\mathcal{E}$ and proceed by induction on $j = 0, 1, \dots, k$.

- **Base case $j = 0$:** We prove $H_0(q) = H'_0(q)$ identically for all $q \in \mathcal{S}_0$ by **strong induction on string length $|q| \in \{0, 1, \dots, n^2 - 1\}$**. Fix $q \in \mathcal{S}_0$ of length $m < n^2$. If $q$ is invalid then $H_0(q) = H'_0(q) = 0$. If $q$ is valid, then $t_q \le \min(n - 1, m - 1)$ by Lemma 3(2) and Lemma 1 (indeed $t_q + 1 \le \min(n, m)$), so every query made by $M_e(z)$ in $t_q$ steps is either a `0`-part string of length $< L_R(n)$ (where $R$ and $R'$ agree identically, since they differ only on $R_n$ at length $L_R(n)$) or a `1`-part string $1 \| q'$ with $|q'| < m < n^2$ (hence $q' \in \mathcal{S}_0$ with $|q'| < |q|$, where $H_0(q') = H'_0(q')$ by the inner induction hypothesis). Therefore $p(q; R, H) = p(q; R', H')$, and since both use the same threshold $\theta_q$, $H_0(q) = H'_0(q)$ identically, giving flip probability $0 = B_0$.

- **Inductive step ($1 \le j \le k$):** Suppose the claim holds for all strata $0 \le i < j$. Fix any $q \in \mathcal{S}_j$. If $q$ is invalid, $H_j(q) = H'_j(q) = 0$ identically, so the flip probability is $0 \le B_j$. Assume $q = \mathrm{enc}(e, z, t_q, s)$ is valid, so $t_q < n^{2^j}$ by Lemma 3(3).

  Given $(\mathcal{E}, X^*, \theta_0, \dots, \theta_{j-1})$, both $p' := p(q; R', H'_{<j})$ and $p := p(q; R, H_{<j})$ are deterministically fixed, while by Lemma 4(3), $\theta_q$ is conditionally independent of $(X^*, \theta_0, \dots, \theta_{j-1})$ given $\mathcal{E}$ and has conditional density $\le 4$ everywhere on $[0, 1]$. Since $H_j(q) \ne H'_j(q)$ occurs only when $\theta_q$ falls strictly between $g(p')$ and $g(p)$ (an interval of length $|g(p) - g(p')| = \frac{1}{2}|p - p'|$):
  $$\Pr_{\theta_q}\Big[ H_j(q) \ne H'_j(q) \,\Big|\, \mathcal{E}, X^*, \theta_{<j} \Big] \;\le\; 4 \cdot \frac{1}{2} |p - p'| = 2 |p - p'|.$$
  On the fixed hybrid oracle $(R', H'_{<j})$, let $W_q(w) := W_{M_e, z, t_q}^{R', H'_{<j}}(w)$ be the deterministic query magnitudes from Lemma 2. Group the $3n$ bit-queries of each $x \in \{0, 1\}^n \setminus U_n$ via $W_q^{\mathrm{blk}}(x) := \sum_{r=1}^{3n} W_q(u(x, r))$. Because all strings $\{u(x, r)\}$ and $\{1 \| q' : q' \in \mathcal{S}_i,\; 1 \le i < j\}$ are pairwise distinct, Lemma 2 gives:
  $$\sum_{x \in \{0, 1\}^n \setminus U_n} W_q^{\mathrm{blk}}(x) \;+\; \sum_{i=1}^{j-1} \sum_{q' \in \mathcal{S}_i} W_q(1 \| q') \;\le\; t_q,$$
  and since $(R, H_{<j})$ and $(R', H'_{<j})$ agree on $R_m$ ($m \ne n$), on $U_R$, and on $\mathcal{S}_0$, Lemma 2 gives:
  $$|p - p'| \;\le\; 2 \sqrt{ t_q \left( W_q^{\mathrm{blk}}(X^*) \;+\; \sum_{i=1}^{j-1} \sum_{q' \in \mathcal{S}_i} W_q(1 \| q') \cdot \mathbf{1}\big[ H_i(q') \ne H'_i(q') \big] \right) }.$$
  Taking conditional expectations over $(X^*, \theta_{<j})$ given $\mathcal{E}$ and applying Jensen's inequality ($\mathbb{E}[\sqrt{Z}] \le \sqrt{\mathbb{E}[Z]}$), using $X^* \sim \mathrm{Unif}(\{0, 1\}^n \setminus U_n)$ and the induction hypothesis for $1 \le i < j$:
  $$\Pr\Big[ H_j(q) \ne H'_j(q) \,\Big|\, \mathcal{E} \Big] \;\le\; 4 \sqrt{ t_q \left( \frac{1}{N'} \sum_{x \notin U_n} W_q^{\mathrm{blk}}(x) \;+\; \sum_{i=1}^{j-1} B_i \sum_{q' \in \mathcal{S}_i} W_q(1 \| q') \right) }.$$
  Note that $\frac{1}{N'} \le B_1 \le B_2 \le \dots \le B_{j-1}$ (for $i \ge 1$, $B_i = 16 n^{2^{i+1}} (N')^{-1/2^i}$ is increasing in $i$ since $n \ge 2$ and $N' \ge 2$, and $\frac{1}{N'} \le 16 n^4 (N')^{-1/2}$). Let $\bar{B}_{j-1} := \frac{1}{N'}$ if $j = 1$ and $\bar{B}_{j-1} := B_{j-1}$ if $j \ge 2$. Since the sum of weights is $\le t_q < n^{2^j}$:
  $$\Pr\Big[ H_j(q) \ne H'_j(q) \,\Big|\, \mathcal{E} \Big] \;\le\; 4 \sqrt{ t_q^2 \cdot \bar{B}_{j-1} } \;<\; 4 n^{2^j} \sqrt{\bar{B}_{j-1}}.$$
  - For $j = 1$: $4 n^2 (N')^{-1/2} \le 16 n^4 (N')^{-1/2} = B_1$.
  - For $j \ge 2$: $4 n^{2^j} \sqrt{16 n^{2^j} (N')^{-1/2^{j-1}}} = 16 n^{3 \cdot 2^{j-1}} (N')^{-1/2^j} \le 16 n^{2^{j+1}} (N')^{-1/2^j} = B_j$.
  This completes the induction. $\square$

---

## 5. Cryptographic One-Way Function Security Against $\mathbf{P}^O/\mathrm{poly}$ and $\mathbf{BQP}^O/\mathrm{poly}$

For $n \ge 1$ and $x \in \{0, 1\}^n$, define $f^O(x) := R_n(x) \in \{0, 1\}^{3n}$, computable in deterministic $O(n \log n)$ time via the $3n$ oracle queries $u(x, 1), \dots, u(x, 3n)$. For any classical oracle circuit $C_n$ of size $S = n^C$, define its inversion advantage on $R_n$:
$$\mathrm{Adv}(C_n; O) := \frac{1}{2^n} \Big| \big\{ x \in \{0, 1\}^n : R_n\big(C_n^O(R_n(x))\big) = R_n(x) \big\} \Big|.$$

#### Lemma 6 (Transcript-Conditioned Single-Instance Security Bound)
Fix integers $C \ge 2$, $d \ge 1$, $n \ge 4$, and a deterministic classical oracle circuit $C_n$ of size $S := n^C$. Set $k := \lfloor \log_2 C \rfloor + 1$, $M := n^{2C + 2}$, and $P := M(S + 6n)$, and assume $P \le 2^{n - 1}$. Let $(X_1^*, \dots, X_M^*)$ be sampled uniformly at random from all distinct $M$-tuples in $\{0, 1\}^n$, independently of $(R, \theta) \sim \mathbb{P}$, and let
$$E_\ell := \Big\{ R_n\big(C_n^O(R_n(X_\ell^*))\big) = R_n(X_\ell^*) \Big\} \qquad (\ell = 1, \dots, M).$$
Then for every $\ell \in \{1, \dots, M\}$ with $\Pr[E_1 \land \dots \land E_{\ell - 1}] > 0$:
$$\Pr\big[ E_\ell \,\big|\, E_1 \land \dots \land E_{\ell - 1} \big] \;\le\; \delta := (P + S) B_k + \frac{P + S + 1}{2^n - P} + 2^{-2n},$$
where $B_k = 16 \, n^{2^{k+1}} (2^n - P)^{-1 / 2^k}$.

*Proof.* Fix $\ell \in \{1, \dots, M\}$. Define the finite-valued transcript random variable $\mathcal{T}_{\ell - 1}$ recording:
1. the tuple $(X_1^*, \dots, X_{\ell - 1}^*)$;
2. for each $j \in \{1, \dots, \ell - 1\}$: all $3n$ bits of $R_n(X_j^*)$, every oracle query and $1$-bit answer made by $C_n^O(R_n(X_j^*))$, and all $3n$ verification bits $R_n(\hat{x}_j)$ where $\hat{x}_j := C_n^O(R_n(X_j^*))$.

Because $C_n$ is deterministic, the event $E_1 \land \dots \land E_{\ell - 1}$ is a disjoint union of events $\{\mathcal{T}_{\ell - 1} = \tau\}$ over winning transcripts $\tau \in \mathrm{Win}_{\ell - 1}$ with $\Pr[\mathcal{T}_{\ell - 1} = \tau] > 0$. By the law of total probability:
$$\Pr\big[ E_\ell \,\big|\, E_1 \land \dots \land E_{\ell - 1} \big] \;\le\; \max_{\substack{\tau \in \mathrm{Win}_{\ell - 1} \\ \Pr[\mathcal{T}_{\ell - 1} = \tau] > 0}} \Pr\big[ E_\ell \,\big|\, \mathcal{T}_{\ell - 1} = \tau \big].$$

Fix any such winning transcript $\tau$. Let $(x_1^*, \dots, x_{\ell - 1}^*)$ be its challenge tuple, let $U_R$ be the set of all `0`-part strings queried in $\tau$ (including all $3n$ bits for each $x_j^*$ and $\hat{x}_j$) with recorded values $v : U_R \to \{0, 1\}$, and let $Q_H$ be the set of all `1`-part query strings $q$ (from queries $1 \| q$) appearing in $\tau$ with recorded values $b : Q_H \to \{0, 1\}$. Since each run makes at most $S$ oracle queries (each contributing at most $1$ element to $U_n$) plus the $3n$ challenge bits of $x_j^*$ and the $3n$ verification bits of $\hat{x}_j$ (contributing at most $2$ elements to $U_n$):
$$|Q_H| \le (\ell - 1) S < M S \le P, \qquad |U_R| \le (\ell - 1)(S + 6n) < P, \qquad |U_n| \le (\ell - 1)(S + 2) < P,$$
where $U_n := \{x \in \{0, 1\}^n : \exists r \in [3n],\; u(x, r) \in U_R\} \cup \{x_1^*, \dots, x_{\ell - 1}^*\}$. Moreover, every $1 \| q$ queried by $C_n$ has length $\le S$, so $Q_H \subseteq \bigcup_{j=0}^k \mathcal{S}_j$ by Lemma 3(1), and every `0`-part string in $U_R$ has length $\le \max(S, L_R(n)) < L_k$.

**Step 1 (Exact event equivalence):** Because $C_n$ is deterministic and any arity-$0$ oracle query to the empty string $\epsilon$ deterministically returns $0$ for every oracle $O$ (Section 2.3), tracing runs $1, \dots, \ell - 1$ step by step shows that
$$\{\mathcal{T}_{\ell - 1} = \tau\} \;=\; \Big\{ (X_1^*, \dots, X_{\ell - 1}^*) = (x_1^*, \dots, x_{\ell - 1}^*) \;\land\; R|_{U_R} = v \;\land\; H|_{Q_H} = b \Big\}.$$
Since $(X_1^*, \dots, X_M^*)$ is independent of $(R, \theta)$, conditioned on $\{\mathcal{T}_{\ell - 1} = \tau\}$ the variable $X_\ell^*$ is uniform on $\{0, 1\}^n \setminus \{x_1^*, \dots, x_{\ell - 1}^*\}$ and independent of $(R, \theta)$. Hence
$$\Pr\big[ X_\ell^* \in U_n \,\big|\, \mathcal{T}_{\ell - 1} = \tau \big] = \frac{|U_n| - (\ell - 1)}{2^n - (\ell - 1)} \le \frac{|U_n|}{2^n - M} \le \frac{P}{2^n - P},$$
and conditioned on $\{\mathcal{T}_{\ell - 1} = \tau,\; X_\ell^* \notin U_n\}$, the tuple $(R_{\le L_k}, H_{\le k}, X_\ell^*, R_n(X_\ell^*))$ has the exact distribution of $(R, H_{\le k}, X^*, Y^*)$ on the coupled space $\Omega_\tau$ of Lemma 4 (with $A_{\mathrm{prev}} := \{x_1^*, \dots, x_{\ell - 1}^*\}$) conditioned on the event $G := \{ H|_{Q_H} = b \}$.

**Step 2 (Symmetry on the coupled space $\Omega_\tau$):** On $\Omega_\tau$, define the events:
- $G := \{ H|_{Q_H} = b \}$ and $G' := \{ H'|_{Q_H} = b \}$;
- $W := \{ R_n(C_n^{R, H}(Y^*)) = Y^* \}$ and $W' := \{ R_n(C_n^{R', H'}(Y^*)) = Y^* \}$;
- $D := \{ C_n^{R, H}(Y^*) \ne C_n^{R', H'}(Y^*) \}$.

By Lemma 4(2), $(R, H_{\le k})$ and $(R', H'_{\le k})$ have identical marginal distributions on $\Omega_\tau$, so
$$\Pr[G] = \Pr[G'] \ge 4^{-|Q_H|} > 0,$$
and consequently
$$\Pr[G \setminus G'] = \Pr[G] - \Pr[G \cap G'] = \Pr[G'] - \Pr[G \cap G'] = \Pr[G' \setminus G].$$
Since $G \cap W \subseteq (G \setminus G') \cup (G' \cap D) \cup (G' \cap W')$, we obtain:
$$\Pr[G \cap W] \;\le\; \Pr[G' \setminus G] + \Pr[G' \cap D] + \Pr[G' \cap W'].$$

**Step 3 (Bounding the three terms):** Let $\mathcal{E} = (R', Y^*, H'_0, \dots, H'_k)$ as in Lemma 4(3), and let $N' := 2^n - |U_n| \ge 2^n - P$. Notice that $\mathbf{1}[G'] = \mathbf{1}[H'|_{Q_H} = b]$ is a deterministic function of $\mathcal{E}$.
- **Term 1 ($\Pr[G' \setminus G]$):** $G' \setminus G \subseteq G' \cap \{ \exists q \in Q_H : H(q) \ne H'(q) \}$. Conditioning on $\mathcal{E}$ and applying a union bound with Lemma 5 (noting $B_0 \le B_1 \le \dots \le B_k$):
  $$\Pr[G' \setminus G] \;\le\; \mathbb{E}_{\mathcal{E}}\!\left[ \mathbf{1}[G'] \sum_{q \in Q_H} \Pr\big[H(q) \ne H'(q) \,\big|\, \mathcal{E}\big] \right] \;\le\; |Q_H| B_k \cdot \Pr[G'] \;\le\; P B_k \cdot \Pr[G'].$$
- **Term 2 ($\Pr[G' \cap D]$):** Conditioned on $\mathcal{E}$, the deterministic run of $C_n^{R', H'}(Y^*)$ makes a fixed sequence of at most $S$ oracle queries: `0`-part queries $r_1, \dots, r_{S_R}$ and `1`-part queries $1 \| q'_1, \dots, 1 \| q'_{S_H}$ (with $S_R + S_H \le S$ and every $q'_a \in \bigcup_{j=0}^k \mathcal{S}_j$; any query to $\epsilon$ returns $0$ under both oracles). If $C_n^{R, H}(Y^*) \ne C_n^{R', H'}(Y^*)$, then at least one of these queries receives a different answer from $(R, H)$ than from $(R', H')$: either $X^*$ is one of the at most $S_R$ domain points $x \in \{0, 1\}^n \setminus U_n$ appearing in $\{r_1, \dots, r_{S_R}\}$ (probability $\le \frac{S_R}{N'}$ given $\mathcal{E}$), or $H(q'_a) \ne H'(q'_a)$ for some $a \in [S_H]$ (probability $\le S_H B_k$ given $\mathcal{E}$ by Lemma 5). Hence
  $$\Pr[G' \cap D] \;\le\; \left(\frac{S}{N'} + S B_k\right) \Pr[G'].$$
- **Term 3 ($\Pr[G' \cap W']$):** Let $\hat{x} := C_n^{R', H'}(Y^*)$, a deterministic function of $\mathcal{E}$. The event $W' = \{R_n(\hat{x}) = Y^*\}$ holds only if either $\hat{x} = X^*$ (probability $\le \frac{1}{N'}$ given $\mathcal{E}$), or $\hat{x} \ne X^*$ and $R'_n(\hat{x}) = Y^*$, which implies $Y^* \in R'_n(\{0, 1\}^n)$. Because $G'$ depends only on $(R', H'_{\le k})$ and is completely independent of $Y^* \sim \mathrm{Unif}(\{0, 1\}^{3n})$, and $|R'_n(\{0, 1\}^n)| \le 2^n$, we have $\Pr[Y^* \in R'_n(\{0, 1\}^n) \mid G'] \le 2^n / 2^{3n} = 2^{-2n}$. Thus
  $$\Pr[G' \cap W'] \;\le\; \left(\frac{1}{N'} + 2^{-2n}\right) \Pr[G'].$$

Dividing $\Pr[G \cap W]$ by $\Pr[G] = \Pr[G']$ and combining with $\Pr[X_\ell^* \in U_n \mid \mathcal{T}_{\ell - 1} = \tau] \le \frac{P}{2^n - P}$ (and $N' \ge 2^n - P$) yields:
$$\Pr\big[ E_\ell \,\big|\, \mathcal{T}_{\ell - 1} = \tau \big] \;\le\; \frac{P}{2^n - P} + (P + S) B_k + \frac{S + 1}{2^n - P} + 2^{-2n} = \delta. \qquad \square$$

---

#### Theorem 3 (Probability-$1$ Nonuniform $\mathbf{P}^O/\mathrm{poly}$ Security of $f^O$)
With probability $1$ over $O = (R, H) \sim \mathbb{P}$, for every pair of constants $C, d \ge 1$ and all sufficiently large $n$, every classical oracle circuit $C_n$ of size $\le n^C$ satisfies $\mathrm{Adv}(C_n; O) < n^{-d}$.

*Proof.* Without loss of generality assume $C \ge 2$ and $d \ge 1$ (since circuits of size $n$ are a subset of circuits of size $n^2$). Set $S = n^C$, $M = n^{2C + 2}$, $P = M(S + 6n)$, $k = \lfloor \log_2 C \rfloor + 1$, and $\gamma := n^{-d}$. For all sufficiently large $n \ge n_0(C, d)$:
1. $P \le 2^{n - 1}$, so $2^n - P \ge 2^{n - 1}$;
2. $\frac{M}{2^n} \le \frac{\gamma}{2}$;
3. $\mathcal{N}_{\mathrm{circ}}(S) \le 2^{n^{2C + 1}}$;
4. Since $P, S, n^{2^{k+1}}$ are fixed polynomials in $n$ while $(2^n - P)^{-1 / 2^k} \le 2^{-(n - 1)/(2C)}$ decays exponentially in $n$, we have $\delta \le \frac{\gamma}{4} = \frac{1}{4 n^d}$, so $\frac{2\delta}{\gamma} \le \frac{1}{2}$.

Fix any classical oracle circuit $C_n$ of size $\le S$. If $\mathrm{Adv}(C_n; O) \ge \gamma$, let $G_{\mathrm{inv}} := \{x \in \{0, 1\}^n : R_n(C_n^O(R_n(x))) = R_n(x)\}$ so $|G_{\mathrm{inv}}| \ge \gamma 2^n$. Sampling $M$ distinct inputs $(X_1^*, \dots, X_M^*)$ without replacement from $\{0, 1\}^n$:
$$\Pr_{X_1^*, \dots, X_M^*}\big[ E_1 \land \dots \land E_M \,\big|\, O \big] = \prod_{j=0}^{M-1} \frac{|G_{\mathrm{inv}}| - j}{2^n - j} \;\ge\; \left(\gamma - \frac{M}{2^n}\right)^M \;\ge\; \left(\frac{\gamma}{2}\right)^M.$$
Taking expectations over $O \sim \mathbb{P}$ and applying Lemma 6 via the chain rule $\Pr[E_1 \land \dots \land E_M] = \prod_{\ell=1}^M \Pr[E_\ell \mid E_1 \land \dots \land E_{\ell - 1}] \le \delta^M$:
$$\Pr_O\big[ \mathrm{Adv}(C_n; O) \ge \gamma \big] \;\le\; \left(\frac{2}{\gamma}\right)^M \Pr_{O, X_1^*, \dots, X_M^*}\big[ E_1 \land \dots \land E_M \big] \;\le\; \left(\frac{2\delta}{\gamma}\right)^M \;\le\; 2^{-M}.$$
By a union bound over all $\mathcal{N}_{\mathrm{circ}}(S) \le 2^{n^{2C + 1}}$ circuits of size $\le S = n^C$:
$$\Pr_O\big[ \exists \text{ circuit } C_n \text{ of size } \le n^C:\; \mathrm{Adv}(C_n; O) \ge n^{-d} \big] \;\le\; 2^{n^{2C + 1}} \cdot 2^{-n^{2C + 2}} \;\le\; 2^{-n}.$$
Since $\sum_{n \ge n_0} 2^{-n} < \infty$, the Borel–Cantelli lemma implies that for each fixed $(C, d) \in \mathbb{N}_{\ge 1}^2$, with probability $1$ no deterministic circuit of size $\le n^C$ achieves advantage $\ge n^{-d}$ for sufficiently large $n$. Taking the countable intersection over all $(C, d) \in \mathbb{N}_{\ge 1}^2$ completes the proof. (By averaging over random coins, any randomized nonuniform polynomial-size circuit family in $\mathbf{BPP}^O/\mathrm{poly}$ fixes a deterministic coin string achieving at least the same inversion probability, so $f^O$ is also $\mathbf{BPP}^O/\mathrm{poly}$-secure.) $\square$

---

## 6. Corollaries: Global Injectivity, Strict Length Preservation, and Post-Quantum Security

#### Corollary 1 (Injective Cryptographic OWF on All of $\{0, 1\}^*$)
For each $n \ge 1$, the probability that $R_n : \{0, 1\}^n \to \{0, 1\}^{3n}$ fails to be injective is at most $\binom{2^n}{2} 2^{-3n} < 2^{-n}$. By Borel–Cantelli, with probability $1$ there exists $n_{\mathrm{inj}}(O)$ such that $R_n$ is injective for all $n \ge n_{\mathrm{inj}}(O)$. Defining $\tilde{f}^O(x) := R_{|x|}(x)$ for $|x| \ge n_{\mathrm{inj}}(O)$ and $\tilde{f}^O(x) := x \| 0^{2|x|}$ for $|x| < n_{\mathrm{inj}}(O)$ yields a polynomial-time computable, honest ($|\tilde{f}^O(x)| = 3|x|$), globally one-to-one cryptographic one-way function relative to $O$.

#### Corollary 2 (Strictly Length-Preserving Cryptographic OWF)
Define $g^O : \{0, 1\}^* \to \{0, 1\}^*$ by $g^O(w) := w$ for $|w| < 3$, and for $|w| = N = 3n + r$ ($n = \lfloor N/3 \rfloor \ge 1$, $r \in \{0, 1, 2\}$) write $w = x \| z$ with $|x| = n$, $|z| = 2n + r$ and set
$$g^O(x \| z) := R_n(x) \,\|\, 0^r.$$
Then $|g^O(w)| = 3n + r = |w|$ for all $w \in \{0, 1\}^*$, and $g^O$ is polynomial-time computable relative to $O$. If a circuit family $\{C_N\}$ of size $N^C$ inverted $g^O$ with probability $\ge N^{-d}$ for infinitely many $N$, then taking the first $n$ output bits of $C_{3n + r}^O(y \| 0^r)$ yields a circuit family of size $\le (3n+2)^C \le n^{C+1}$ inverting $f^O = R_n$ with probability $\ge (3n+2)^{-d} \ge n^{-(d+1)}$ for infinitely many $n$, contradicting Theorem 3.

#### Corollary 3 (Post-Quantum Nonuniform $\mathbf{BQP}^O/\mathrm{poly}$ Security)
Fix any oracle $O$ in the probability-$1$ intersection of Theorem 2, Theorem 3, and Corollary 1. Suppose for contradiction that a nonuniform polynomial-size quantum oracle circuit family $\{Q_n\}$ (of size $\le n^C$ over any fixed finite universal gate set) inverts $f^O = R_n$ with average probability $\ge n^{-d}$ for infinitely many $n \ge n_{\mathrm{inj}}(O)$. For every such $n$:
1. Write $q(x) := \Pr[R_n(Q_n^O(R_n(x))) = R_n(x)]$. Since $\mathbb{E}_x[q(x)] \ge n^{-d}$, at least a $\frac{1}{2} n^{-d}$ fraction of "good" inputs $x \in \{0, 1\}^n$ satisfy $q(x) \ge \frac{1}{2} n^{-d}$.
2. Because $R_n$ is injective ($n \ge n_{\mathrm{inj}}(O)$), every $y = R_n(x)$ has a **unique** preimage $x$. Let $\widetilde{Q}_{n, i}^O(y)$ ($1 \le i \le n$) run $Q_n^O(y)$ independently $R_{\mathrm{rep}} := \lceil 2 n^{d + 1} \rceil$ times, verify each candidate $\hat{x}$ against $R_n(\hat{x}) = y$ using $3n$ oracle queries, and output the $i$-th bit of the first valid preimage (or $0$ if none is found), then compile $\widetilde{Q}_{n, i}$ to precision $\frac{1}{12}$ over the universal rational gate set $\{R, \mathrm{CCNOT}, X, U_O\}$ (Section 2.1). On every good input $x$, the compiled circuit outputs $x_i$ with probability at least
   $$1 - \left(1 - \frac{1}{2 n^d}\right)^{2 n^{d + 1}} - \frac{1}{12} \;\ge\; 1 - e^{-n} - \frac{1}{12} \;\ge\; \frac{2}{3} \qquad (n \ge 2).$$
3. By Theorem 2 (the universal QTM deterministic majority event $B_{e_{\mathrm{univ}}, \langle \widetilde{Q}_{n, i}, y \rangle, t_n}$ fails for only finitely many inputs), for all sufficiently large $n$ and every good $x \in \{0, 1\}^n$, querying $H$ on the $K = O(\mathrm{poly}(n))$ deterministic salt strings for $M_{e_{\mathrm{univ}}}$ on $(\widetilde{Q}_{n, i}, R_n(x))$ recovers the exact bit $x_i$ with probability $1$ for every $i \in \{1, \dots, n\}$.
4. Combining all $n$ bit-extractors yields a deterministic classical nonuniform polynomial-size oracle circuit $C_n^O(y)$ inverting $R_n$ on every good $x$, hence with $\mathrm{Adv}(C_n; O) \ge \frac{1}{2} n^{-d} \ge n^{-(d + 1)}$ for infinitely many $n$, contradicting Theorem 3. Moreover, by Corollary 2's reduction, any nonuniform polynomial-size quantum inverter $\{Q_N\}$ for $g^O$ immediately yields a nonuniform polynomial-size quantum inverter for $f^O = R_n$ (run $Q_{3n+r}^O(y \| 0^r)$ and keep its first $n$ output bits), contradicting post-quantum security of $f^O$; thus $g^O$ is also $\mathbf{BQP}^O/\mathrm{poly}$-secure.

Combining Theorem 2, Theorem 3, and Corollaries 1–3 establishes the Main Theorem with probability $1$ over $(R, \theta) \sim \mathbb{P}$, completely settling Fortnow–Rogers (1998/1999) §4.1. $\square$

---

## 7. Exact Mechanical Verification

The standalone exact-arithmetic verification script [`verify.py`](verify.py) (zero floating-point operations, zero `/` `ast.Div` operators, verified by AST audit and executed under `.venv/bin/python -W error`) checks:
- **Suite 1:** All four counter-traps (`PP` threshold inversion, unstratified slope-$3$ amplification, $2$-query Grover slope $-3$ amplification at $p = 1/2$, and boundary density blowup vs. $\le 4$ bound for $g(p) = \frac{1}{4} + \frac{1}{2} p$).
- **Suite 2:** Exact rational-amplitude unitary simulation over Fortnow–Rogers' gate set $\{-1, -\frac{4}{5}, -\frac{3}{5}, 0, \frac{3}{5}, \frac{4}{5}, 1\}$ and exact verification of the BBBV hybrid inequality (Lemma 2) on multi-query circuits across single-bit and multi-bit oracle perturbations.
- **Suites 3 & 4:** Complete end-to-end exact `Fraction` enumeration of a miniature $2$-stratum smoothed Bernoulli oracle with an explicit adaptive classical circuit $C^{R, H_1, H_2}$ and $M = 2$ distinct challenges, verifying Lemma 4, Lemma 5, and Lemma 6 (event equivalence, exact marginal symmetry $\Pr[G] = \Pr[G']$, $\Pr[G \setminus G'] = \Pr[G' \setminus G]$, all three term bounds, and the chain bound) across **every** winning transcript $\tau$.
- **Suite 5:** Prefix-free encoding injectivity, strict monotonicity of $L_R(n)$, strict stratum separation (Lemma 3), exact integer recurrence verification (Lemma 5), Borel–Cantelli Hoeffding exponent identity (Theorem 2), and concrete finite $n_0(C, d)$ satisfaction of all asymptotic inequalities in Theorem 3.
- **Suite 6:** Self-checking AST audit confirming zero floats, zero `ast.Div`, and zero floating-point library imports.

---

## References

- [ADH97] L. Adleman, J. DeMarrais, and M.-D. A. Huang, *Quantum computability*, SIAM J. Comput. 26(5):1524–1540, 1997.
- [BV97] E. Bernstein and U. Vazirani, *Quantum complexity theory*, SIAM J. Comput. 26(5):1411–1473, 1997.
- [BBBV97] C. H. Bennett, E. Bernstein, G. Brassard, and U. Vazirani, *Strengths and weaknesses of quantum computing*, SIAM J. Comput. 26(5):1510–1523, 1997.
- [FR99] L. Fortnow and J. D. Rogers, *Complexity limitations on quantum computation*, J. Comput. Syst. Sci. 59(2):240–252, 1999 (`arXiv:cs/9811023v1`).
