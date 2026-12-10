# Tight $\Omega(N)$ Lower Bound for Quantum Random Access Coding with a Quantum Witness

## 1. Problem Statement and Main Results

### 1.1 Exact Primary-Source Problem Statement

In Scott Aaronson, *"$\mathsf{QMA/qpoly}$ Is Contained In $\mathsf{PSPACE/poly}$: De-Merlinizing Quantum Protocols"*, *Proc. 21st Annual IEEE Conference on Computational Complexity (CCC 2006)*, pp. 261–273 (`DOI:10.1109/CCC.2006.36`; `arXiv:quant-ph/0510230v3`, `qmaqpoly.tex`), §Conclusions and Open Problems (L1186–1189), Aaronson poses the following open problem:

> "Can we tighten the $\Omega\left(N/\log^{2}N\right)$ lower bound of Theorem `\ref{qraclb}` to $\Omega\left(N\right)$? One approach would be to tighten Lemma `\ref{doubleamp}`, by generalizing the in-place $\mathsf{QMA}$ amplification of Marriott and Watrous `\cite{mw}`."

Here Theorem `\ref{qraclb}` (`qmaqpoly.tex` L604–611) states:

> "If there exists a quantum $(a, w)$ protocol for RAC, then
> $$a(w+1) = \Omega\!\left(\frac{N}{\log^{2} N}\right).$$"

This lower bound was derived in Aaronson (2006) by combining Nayak's (1999) lower bound $\operatorname{Q}^1(\operatorname{RAC}_N) = \Omega(N)$ with the De-Merlinization Theorem (Theorem `\ref{demerlin}`, `qmaqpoly.tex` L506–518):
$$\operatorname{Q}^1(f) = O\!\left(\operatorname{QMA}_w^1(f) \cdot w \log^2 w\right) \qquad (w \ge 2),$$
which in turn relied on Lemma `\ref{doubleamp}` (`qmaqpoly.tex` L989–996: amplifying soundness to $5^{-W}$ while keeping completeness error $\le 1/3$ using $A = O(a w \log^2 w)$ advice qubits and $W = O(w \log w)$ witness qubits). Subsequent work by Harrow, Lin, and Montanaro (*SODA 2017*, pp. 1598–1611, `DOI:10.1137/1.9781611974782.105`; `arXiv:1607.03236v3`, Theorem 8) corrected an error in Aaronson's proof of the Quantum OR Bound (Lemma `\ref{orbound}`) caused by sequential measurement disturbance, but retained the same $O(\operatorname{QMA}_w^1(f) \cdot w \log^2 w)$ bound and left Lemma `\ref{doubleamp}` and Theorem `\ref{qraclb}` unchanged.

### 1.2 Formal Definitions

Throughout this document, for any finite-dimensional complex Hilbert space $\mathcal{H}$, $\mathcal{L}(\mathcal{H})$ denotes the space of linear operators on $\mathcal{H}$, $\mathrm{Pos}(\mathcal{H}) = \{X \in \mathcal{L}(\mathcal{H}) : X \succeq 0\}$ the cone of positive semidefinite operators, and $\mathcal{D}(\mathcal{H}) = \{\rho \in \mathrm{Pos}(\mathcal{H}) : \operatorname{Tr}(\rho) = 1\}$ the set of density operators (quantum states). For a linear operator $X : \mathcal{H}_1 \to \mathcal{H}_2$, $\|X\|_\infty := \sup_{\|v\|=1} \|Xv\|$ denotes its operator (spectral) norm. For an integer $m \ge 0$, $\mathcal{H}_{2^m} := (\mathbb{C}^2)^{\otimes m}$ denotes the $m$-qubit Hilbert space (with $\mathcal{H}_{2^0} = \mathbb{C}$).

**Definition 1 (Quantum $(a, w)$ one-way protocol, `qmaqpoly.tex` §2.2 L422–453).**
Let $f : \mathcal{D} \to \{0, 1\}$ be a (partial or total) Boolean function on a domain $\mathcal{D} \subseteq \mathcal{X} \times \mathcal{Y}$, and let $a, w \ge 0$ be integers. A *quantum $(a, w)$ protocol* for $f$ (with completeness $c$ and soundness $s$, where $0 \le s < c \le 1$; by default $c = 2/3$ and $s = 1/3$) consists of:
1. For each $X \in \mathcal{X}$, an $a$-qubit quantum advice state $\rho_X \in \mathcal{D}(\mathcal{H}_{2^a})$ (pure or mixed; Aaronson assumes pure states $|\psi_X\rangle\langle\psi_X|$, which is a special case).
2. For each $Y \in \mathcal{Y}$, a $2$-outcome POVM $\{M_Y, I - M_Y\}$ on $\mathcal{H}_{2^a} \otimes \mathcal{H}_{2^w}$ (i.e., $0 \preceq M_Y \preceq I$), representing Bob's verification measurement on Alice's $a$-qubit message and Merlin's $w$-qubit witness.

The protocol *computes* $f$ if for every $(X, Y) \in \mathcal{D}$:
- *(Completeness)* If $f(X, Y) = 1$, there exists a $w$-qubit witness state $\sigma \in \mathcal{D}(\mathcal{H}_{2^w})$ such that $\operatorname{Tr}\!\big(M_Y(\rho_X \otimes \sigma)\big) \ge c$.
- *(Soundness)* If $f(X, Y) = 0$, then for every $w$-qubit state $\sigma \in \mathcal{D}(\mathcal{H}_{2^w})$, $\operatorname{Tr}\!\big(M_Y(\rho_X \otimes \sigma)\big) \le s$.

We write $\operatorname{QMA}_w^1(f)$ for the minimum integer $a \ge 0$ such that there exists a quantum $(a, w)$ protocol computing $f$ with $c = 2/3, s = 1/3$ (with pure advice states, matching `qmaqpoly.tex` L414 and L447–453), and $\operatorname{Q}^1(f) := \operatorname{QMA}_0^1(f)$ for the bounded-error one-way quantum communication complexity of $f$.

**Definition 2 (Random Access Coding, `qmaqpoly.tex` §3.1 L522–532).**
For an integer $N \ge 1$, the *Random Access Coding* function $\operatorname{RAC}_N : \{0, 1\}^N \times \{1, \dots, N\} \to \{0, 1\}$ is defined by $\operatorname{RAC}_N(X, i) = x_i$ for $X = (x_1, \dots, x_N) \in \{0, 1\}^N$ and $i \in \{1, \dots, N\}$.

*(Remark on $\mathsf{QMA}$ vs. $\mathsf{QMA} \cap \mathsf{coQMA}$ formulation.)* As noted in `qmaqpoly.tex` footnote 6 (L425–430), requiring Merlin to prove only $x_i = 1$ (and Bob to reject when $x_i = 0$) is strictly less restrictive on Alice and Merlin than the two-sided formulation in `qmaqpoly.tex` §1 (L118–125). Hence every lower bound proved under Definition 1–2 immediately implies the identical lower bound for the two-sided formulation as well. Likewise, allowing arbitrary mixed advice states $\rho_X \in \mathcal{D}(\mathcal{H}_{2^a})$ strictly generalizes pure advice states $|\psi_X\rangle$.

### 1.3 Summary of Main Results

We completely resolve Aaronson's open problem unconditionally by proving an exact non-commutative Chernoff amplification theorem with **zero witness blowup** ($W = w$) and combining it with a **one-shot spectral witness elimination** lemma that bypasses sequential measurement disturbance entirely.

- **Theorem 1 (Single-Witness Non-Commutative Chernoff Amplification).** Let $0 \preceq M \preceq I$ on $\mathcal{H}_A \otimes \mathcal{H}_W$ and let $0 \le s < \theta < c \le 1$. For any integer $k \ge 1$, define on $\mathcal{H}_A^{\otimes k} \otimes \mathcal{H}_W$ the average operator $\overline{M}_k := \frac{1}{k}\sum_{t=1}^k M^{(t)}$ (where $M^{(t)}$ applies $M$ to the $t$-th advice copy and the *single* shared witness register $\mathcal{H}_W$) and its spectral projector $P_{\ge \theta} := \mathbf{1}(\overline{M}_k \ge \theta)$. Then for every $\rho \in \mathcal{D}(\mathcal{H}_A)$:
  1. *(Completeness)* If $\exists \sigma \in \mathcal{D}(\mathcal{H}_W)$ with $\operatorname{Tr}(M(\rho \otimes \sigma)) \ge c$, then $\operatorname{Tr}(P_{\ge \theta}(\rho^{\otimes k} \otimes \sigma)) \ge \frac{c - \theta}{1 - \theta}$.
  2. *(Soundness)* If $\forall \sigma \in \mathcal{D}(\mathcal{H}_W)$, $\operatorname{Tr}(M(\rho \otimes \sigma)) \le s$, then for all $\sigma \in \mathcal{D}(\mathcal{H}_W)$,
     $$\operatorname{Tr}\!\big(P_{\ge \theta}(\rho^{\otimes k} \otimes \sigma)\big) \le e^{-k D(\theta \| s)} \qquad (s > 0),$$
     and $\operatorname{Tr}(P_{\ge \theta}(\rho^{\otimes k} \otimes \sigma)) = 0$ if $s = 0$, where $D(\theta \| s) := \theta \ln\frac{\theta}{s} + (1 - \theta)\ln\frac{1 - \theta}{1 - s} > 0$. In particular, at $c = 2/3, s = 1/3, \theta = 1/2$, completeness is $\ge 1/3$ and soundness is $\le (8/9)^{k/2}$, using $A = ka$ advice qubits and **$W = w$ witness qubits**.

- **Corollary 1 (Tightening of Aaronson's Lemma `\ref{doubleamp}` to $A = O(a(w+1))$, $W = O(w)$).** From any quantum $(a, w)$ protocol with completeness $2/3$ and soundness $1/3$, prepending $9$-fold parallel majority amplification ($W = 9w$) before Theorem 1 yields a protocol using $W = 9w$ witness qubits and $A = 54 a \max(9w, 1) = O(a(w+1))$ advice qubits with completeness $> 2/3$ and soundness $< 5^{-W}$, eliminating all $\log w$ factors from Aaronson's Lemma `\ref{doubleamp}` ($A = O(aw\log^2 w), W = O(w\log w)$).

- **Lemma 2 (One-Shot Spectral Witness Elimination).** For any $0 \preceq P \preceq I$ on $\mathcal{H}_B \otimes \mathcal{H}_W$ ($\dim \mathcal{H}_W = 2^w$), define $R := 2^{-w}\operatorname{Tr}_W(P) \in \mathrm{Pos}(\mathcal{H}_B)$ and $\Pi := \mathbf{1}(R \ge \tau)$ for $\tau > 0$. For every $\omega \in \mathcal{D}(\mathcal{H}_B)$:
  1. If $\exists \sigma \in \mathcal{D}(\mathcal{H}_W)$ with $\operatorname{Tr}(P(\omega \otimes \sigma)) \ge \eta$ and $\tau \le \eta / 2^w$, then $\operatorname{Tr}(\Pi \omega) \ge (\sqrt{\eta} - \sqrt{2^w \tau})^2$.
  2. If $\forall \sigma \in \mathcal{D}(\mathcal{H}_W)$, $\operatorname{Tr}(P(\omega \otimes \sigma)) \le \varepsilon$, then $\operatorname{Tr}(\Pi \omega) \le \varepsilon / \tau$.

- **Theorem 2 (Optimal Information-Theoretic De-Merlinization — Tightening of Theorem `\ref{demerlin}`).** For every (partial or total) Boolean function $f$ and every integer $w \ge 0$,
  $$\operatorname{Q}^1(f) \le 156(w + 10)\operatorname{QMA}_w^1(f) \le 1560(w + 1)\operatorname{QMA}_w^1(f).$$
  This removes the entire $\log^2 w$ loss from both Aaronson (2006, Theorem `\ref{demerlin}`) and Harrow–Lin–Montanaro (*SODA 2017*, Theorem 8). For protocols with mixed $a$-qubit advice, the resulting witness-free protocol uses mixed advice of $156(w + 10)a$ qubits (or pure advice of $312(w + 10)a$ qubits by purification).

- **Theorem 3 (Optimal $\Omega(N)$ Lower Bound for Quantum $(a, w)$ Random Access Coding — Resolution of Aaronson L1186–1189).** For all integers $N \ge 1$ and $a, w \ge 0$, if there exists a quantum $(a, w)$ protocol (with pure or mixed $a$-qubit advice states, completeness $2/3$, soundness $1/3$) computing $\operatorname{RAC}_N$, then
  $$a(w + 10) \ge \frac{15125}{49545216}\, N > \frac{N}{3276}, \qquad\text{and hence}\qquad a(w + 1) \ge \frac{3025}{99090432}\, N > \frac{N}{32758}.$$
  In particular, $a(w + 1) = \Omega(N)$ unconditionally (matching Aaronson's classical lower bound Theorem `\ref{tight}` and classical protocol Theorem `\ref{protocol}` up to a constant factor).

---

## 2. Proof of Theorem 1: Single-Witness Non-Commutative Chernoff Amplification

We first prove the core operator-norm factorization for pure advice states, then deduce Theorem 1 for arbitrary mixed advice states via purification.

### 2.1 Setup and Notation

Let $\mathcal{H}_A$ and $\mathcal{H}_W$ be finite-dimensional Hilbert spaces, and let $M \in \mathcal{L}(\mathcal{H}_A \otimes \mathcal{H}_W)$ satisfy $0 \preceq M \preceq I_{AW}$. Fix an integer $k \ge 1$, and denote the $k$ copies of the advice register by $\mathcal{H}_{A_1}, \dots, \mathcal{H}_{A_k}$ (each isomorphic to $\mathcal{H}_A$). On the total space $\mathcal{H}_{A_{[k]}} \otimes \mathcal{H}_W := \mathcal{H}_{A_1} \otimes \dots \otimes \mathcal{H}_{A_k} \otimes \mathcal{H}_W$, for each $t \in [k] := \{1, \dots, k\}$ let $M^{(t)}$ be the operator that acts as $M$ on $\mathcal{H}_{A_t} \otimes \mathcal{H}_W$ and as the identity on $\bigotimes_{j \in [k] \setminus \{t\}} \mathcal{H}_{A_j}$. Define
$$S_k := \sum_{t=1}^k M^{(t)}, \qquad \overline{M}_k := \frac{1}{k} S_k.$$
Since each $M^{(t)}$ satisfies $0 \preceq M^{(t)} \preceq I$, the Hermitian operator $\overline{M}_k$ satisfies $0 \preceq \overline{M}_k \preceq I$. For any threshold $\theta \in (0, 1)$, let $P_{\ge \theta} := \mathbf{1}(\overline{M}_k \ge \theta)$ denote the orthogonal spectral projector of $\overline{M}_k$ onto the direct sum of eigenspaces with eigenvalue at least $\theta$. Then $P_{\ge \theta} = P_{\ge \theta}^\dagger = P_{\ge \theta}^2$ and $\{P_{\ge \theta}, I - P_{\ge \theta}\}$ is a valid $2$-outcome projective POVM on $\mathcal{H}_{A_{[k]}} \otimes \mathcal{H}_W$.

### 2.2 Register-Lifetime Factorization Lemma

**Lemma 1 (Register-Lifetime Operator-Norm Bound).**
*Let $|\psi\rangle \in \mathcal{H}_A$ be a unit vector and $0 \preceq M \preceq I$ on $\mathcal{H}_A \otimes \mathcal{H}_W$. Suppose the reduced operator $Q := (\langle \psi| \otimes I_W) M (|\psi\rangle \otimes I_W) \in \mathrm{Pos}(\mathcal{H}_W)$ satisfies $Q \preceq s I_W$ for some $s \in [0, 1]$. For any integer $m \ge 0$ and any tuple $T = (t_1, \dots, t_m) \in [k]^m$, define the reduced word operator on $\mathcal{H}_W$:*
$$E_T := \big(\langle \psi|^{\otimes k} \otimes I_W\big)\, M^{(t_1)} M^{(t_2)} \cdots M^{(t_m)} \,\big(|\psi\rangle^{\otimes k} \otimes I_W\big) \in \mathcal{L}(\mathcal{H}_W)$$
*(with $E_\emptyset := I_W$ when $m = 0$). Letting $D(T) := \{t_1, \dots, t_m\} \subseteq [k]$ be the set of distinct advice-register indices appearing in $T$, we have*
$$\|E_T\|_\infty \le s^{|D(T)|}$$
*(with the convention $0^0 = 1$).*

**Proof.**
If $m = 0$, then $E_\emptyset = I_W$ and $|D(\emptyset)| = 0$, so $\|E_\emptyset\|_\infty = 1 = s^0$. Fix $m \ge 1$ and $T = (t_1, \dots, t_m) \in [k]^m$.

For every subset $U \subseteq [k]$, denote the labeled Hilbert space $\mathcal{H}_U := \big(\bigotimes_{j \in U} \mathcal{H}_{A_j}\big) \otimes \mathcal{H}_W$ (with $\mathcal{H}_\emptyset = \mathcal{H}_W$). For any $U \subseteq [k]$ and any $i \in [k] \setminus U$, let $\iota_i : \mathcal{H}_U \to \mathcal{H}_{U \cup \{i\}}$ denote the linear isometry that inserts $|\psi\rangle$ into subsystem $A_i$, and let $\iota_i^\dagger : \mathcal{H}_{U \cup \{i\}} \to \mathcal{H}_U$ denote its adjoint (contracting subsystem $A_i$ with $\langle \psi|$). Because subsystems with distinct indices act on disjoint tensor factors, these maps obey the following exact commutation relations whenever $i \ne j$ and $t \ne j$:
$$\iota_i \iota_j = \iota_j \iota_i, \qquad \iota_i^\dagger \iota_j^\dagger = \iota_j^\dagger \iota_i^\dagger, \qquad \iota_j^\dagger \iota_i = \iota_i \iota_j^\dagger, \qquad \iota_j^\dagger M^{(t)} = M^{(t)} \iota_j^\dagger, \qquad M^{(t)} \iota_j = \iota_j M^{(t)}.$$

Since no operator $M^{(t_r)}$ acts on any register $j \in [k] \setminus D(T)$ and $\langle \psi | \psi \rangle = 1$, tracing out the untouched registers $j \notin D(T)$ yields
$$E_T = \left(\prod_{j \in D(T)} \iota_j^\dagger\right) M^{(t_1)} M^{(t_2)} \cdots M^{(t_m)} \left(\prod_{j \in D(T)} \iota_j\right) : \mathcal{H}_\emptyset \to \mathcal{H}_\emptyset.$$

For each $i \in D(T)$, define its leftmost (first) and rightmost (last) positions in $T$:
$$l(i) := \min\{r \in \{1, \dots, m\} : t_r = i\}, \qquad u(i) := \max\{r \in \{1, \dots, m\} : t_r = i\}.$$
For each cut index $r \in \{0, 1, \dots, m\}$, partition the registers touched to the right of cut $r$ into two disjoint subsets of $D(T)$:
$$J_r := \{j \in D(T) : r < l(j)\}, \qquad S_r := \{j \in D(T) : l(j) \le r < u(j)\}.$$
Thus $J_r$ consists of registers appearing *only* in $\{t_{r+1}, \dots, t_m\}$, while $S_r$ consists of *active* registers appearing both in $\{t_1, \dots, t_r\}$ and in $\{t_{r+1}, \dots, t_m\}$. Observe:
1. For every $r' \in \{r + 1, \dots, m\}$, the index $j := t_{r'} \in D(T)$ satisfies $u(j) \ge r' > r$, so either $r < l(j)$ (giving $j \in J_r$) or $l(j) \le r < u(j)$ (giving $j \in S_r$). Hence $\{t_{r+1}, \dots, t_m\} \subseteq J_r \cup S_r$.
2. At the boundaries, $J_m = S_m = \emptyset$, while $J_0 = D(T)$ and $S_0 = \emptyset$.

For each $r \in \{0, 1, \dots, m\}$, define the linear operator $B_r : \mathcal{H}_\emptyset \to \mathcal{H}_{S_r}$ by
$$B_r := \left(\prod_{j \in J_r} \iota_j^\dagger\right) M^{(t_{r+1})} \cdots M^{(t_m)} \left(\prod_{j \in J_r \cup S_r} \iota_j\right)$$
(with the empty product of $M$'s equal to $I_W$ when $r = m$). By property (1), $M^{(t_{r+1})} \cdots M^{(t_m)}$ acts on $\mathcal{H}_{J_r \cup S_r}$, and since $J_r \cap S_r = \emptyset$, $\prod_{j \in J_r} \iota_j^\dagger$ maps $\mathcal{H}_{J_r \cup S_r} \to \mathcal{H}_{S_r}$, so $B_r$ is well-defined. Moreover, $B_m = I_W$ and $B_0 = E_T$.

Define the linear map $K : \mathcal{H}_W \to \mathcal{H}_A \otimes \mathcal{H}_W$ by $K|\varphi\rangle := M(|\psi\rangle \otimes |\varphi\rangle)$. Since $0 \preceq M \preceq I_{AW}$, every eigenvalue $\lambda$ of $M$ lies in $[0, 1]$, so $\lambda^2 \le \lambda$, yielding the operator inequality $0 \preceq M^2 \preceq M$. Consequently,
$$0 \preceq K^\dagger K = (\langle \psi| \otimes I_W) M^2 (|\psi\rangle \otimes I_W) \preceq (\langle \psi| \otimes I_W) M (|\psi\rangle \otimes I_W) = Q \preceq s I_W,$$
which implies
$$\|K\|_\infty = \|K^\dagger\|_\infty = \sqrt{\|K^\dagger K\|_\infty} \le \sqrt{s}.$$

Now fix any $r \in \{1, \dots, m\}$ and set $i := t_r \in D(T)$. Since $t_r = i$, we have $l(i) \le r \le u(i)$; in particular, $i \notin J_r$ always. Furthermore, no index $j \ne i$ can have $l(j) = r$ or $u(j) = r$, so only $i$ can change membership between $(J_r, S_r)$ and $(J_{r-1}, S_{r-1})$. Specifically, $i \in J_{r-1} \iff r = l(i)$ and $i \in S_{r-1} \iff l(i) < r \le u(i)$, while $i \in S_r \iff r < u(i)$. We obtain an exact operator $F_r : \mathcal{H}_{S_r} \to \mathcal{H}_{S_{r-1}}$ satisfying $B_{r-1} = F_r B_r$ in each of the four exhaustive cases:

- **Case 1 ($r = l(i) = u(i)$, singleton occurrence of $i$).** Here $i \notin J_r \cup S_r$, $J_{r-1} = J_r \cup \{i\}$, $S_{r-1} = S_r$, and $i \notin \{t_{r+1}, \dots, t_m\}$. Thus $\iota_i$ commutes left past $M^{(t_{r+1})} \cdots M^{(t_m)}$, and since $i \notin J_r$, $\prod_{j \in J_r} \iota_j^\dagger$ commutes right past $\iota_i^\dagger M^{(i)} \iota_i$. Hence
  $$B_{r-1} = \iota_i^\dagger \left(\prod_{j \in J_r} \iota_j^\dagger\right) M^{(i)} M^{(t_{r+1})} \cdots M^{(t_m)} \iota_i \left(\prod_{j \in J_r \cup S_r} \iota_j\right) = (\iota_i^\dagger M^{(i)} \iota_i) B_r =: F_r B_r.$$
  Here $F_r = I_{A_{S_r}} \otimes Q$, so $\|F_r\|_\infty = \|Q\|_\infty \le s$.

- **Case 2 ($l(i) < r = u(i)$, rightmost occurrence / creation of $A_i$).** Here $i \notin J_r \cup S_r$, $J_{r-1} = J_r$, $S_{r-1} = S_r \cup \{i\}$, and $i \notin \{t_{r+1}, \dots, t_m\}$. Moving $\iota_i$ left past $M^{(t_{r+1})} \cdots M^{(t_m)}$ and $\prod_{j \in J_r} \iota_j^\dagger$ right past $M^{(i)} \iota_i$ (as $i \notin J_r$) gives
  $$B_{r-1} = \left(\prod_{j \in J_r} \iota_j^\dagger\right) M^{(i)} \iota_i M^{(t_{r+1})} \cdots M^{(t_m)} \left(\prod_{j \in J_r \cup S_r} \iota_j\right) = (M^{(i)} \iota_i) B_r =: F_r B_r.$$
  Here $F_r$ acts as $K$ from $\mathcal{H}_W$ to $\mathcal{H}_{A_i} \otimes \mathcal{H}_W$ and as identity on $\bigotimes_{j \in S_r} \mathcal{H}_{A_j}$, so $\|F_r\|_\infty = \|K\|_\infty \le \sqrt{s}$.

- **Case 3 ($r = l(i) < u(i)$, leftmost occurrence / annihilation of $A_i$).** Here $i \in S_r$, $i \notin J_r$, $J_{r-1} = J_r \cup \{i\}$, and $S_{r-1} = S_r \setminus \{i\}$, so $J_{r-1} \cup S_{r-1} = J_r \cup S_r$. Moving $\prod_{j \in J_r} \iota_j^\dagger$ right past $M^{(i)}$ (as $i \notin J_r$) gives
  $$B_{r-1} = \iota_i^\dagger \left(\prod_{j \in J_r} \iota_j^\dagger\right) M^{(i)} M^{(t_{r+1})} \cdots M^{(t_m)} \left(\prod_{j \in J_r \cup S_r} \iota_j\right) = (\iota_i^\dagger M^{(i)}) B_r =: F_r B_r.$$
  Here $F_r$ acts as $K^\dagger$ from $\mathcal{H}_{A_i} \otimes \mathcal{H}_W$ to $\mathcal{H}_W$ and as identity on $\bigotimes_{j \in S_{r-1}} \mathcal{H}_{A_j}$, so $\|F_r\|_\infty = \|K^\dagger\|_\infty \le \sqrt{s}$.

- **Case 4 ($l(i) < r < u(i)$, intermediate occurrence of $i$).** Here $i \in S_r$, $i \notin J_r$, $J_{r-1} = J_r$, and $S_{r-1} = S_r$. Moving $\prod_{j \in J_r} \iota_j^\dagger$ right past $M^{(i)}$ gives $B_{r-1} = M^{(i)} B_r =: F_r B_r$, with $\|F_r\|_\infty = \|M\|_\infty \le 1$.

By backward induction from $r = m$ down to $r = 0$, we obtain the exact factorization
$$E_T = B_0 = F_1 F_2 \cdots F_m.$$
By submultiplicativity of the operator norm, $\|E_T\|_\infty \le \prod_{r=1}^m \|F_r\|_\infty$. For each distinct index $i \in D(T)$:
- if $i$ appears once in $T$ ($l(i) = u(i)$), its single position falls in Case 1 and contributes a factor $\le s$;
- if $i$ appears at least twice in $T$ ($l(i) < u(i)$), position $u(i)$ falls in Case 2 ($\le \sqrt{s}$), position $l(i)$ falls in Case 3 ($\le \sqrt{s}$), and all remaining occurrences fall in Case 4 ($\le 1$), contributing a product $\le \sqrt{s} \cdot \sqrt{s} \cdot 1 = s$.

Multiplying over all $i \in D(T)$ yields $\|E_T\|_\infty \le s^{|D(T)|}$. $\square$

### 2.3 Proof of Theorem 1

**Theorem 1 (Single-Witness Non-Commutative Chernoff Amplification).**
*Let $\mathcal{H}_A, \mathcal{H}_W$ be finite-dimensional Hilbert spaces, $0 \preceq M \preceq I$ on $\mathcal{H}_A \otimes \mathcal{H}_W$, $k \ge 1$ an integer, and $0 \le s < \theta < c \le 1$. With $\overline{M}_k = \frac{1}{k}\sum_{t=1}^k M^{(t)}$ and $P_{\ge \theta} = \mathbf{1}(\overline{M}_k \ge \theta)$ on $\mathcal{H}_A^{\otimes k} \otimes \mathcal{H}_W$, for every (pure or mixed) state $\rho \in \mathcal{D}(\mathcal{H}_A)$:*
1. *(Completeness)* *If there exists $\sigma \in \mathcal{D}(\mathcal{H}_W)$ with $\operatorname{Tr}(M(\rho \otimes \sigma)) \ge c$, then*
   $$\operatorname{Tr}\!\big(P_{\ge \theta}(\rho^{\otimes k} \otimes \sigma)\big) \ge \frac{c - \theta}{1 - \theta}.$$
2. *(Soundness)* *If $\operatorname{Tr}(M(\rho \otimes \sigma)) \le s$ for all $\sigma \in \mathcal{D}(\mathcal{H}_W)$, then for all $\sigma \in \mathcal{D}(\mathcal{H}_W)$:*
   $$\operatorname{Tr}\!\big(P_{\ge \theta}(\rho^{\otimes k} \otimes \sigma)\big) \le \begin{cases} e^{-k D(\theta \| s)} & \text{if } s > 0, \\ 0 & \text{if } s = 0, \end{cases}$$
   *where $D(\theta \| s) := \theta \ln\frac{\theta}{s} + (1 - \theta)\ln\frac{1 - \theta}{1 - s} > 0$. In particular, for $c = 2/3, s = 1/3, \theta = 1/2$, completeness is $\ge 1/3$ and soundness is $\le (8/9)^{k/2}$.*

**Proof.**
*Part 1 (Completeness).* Because $\operatorname{Tr}_{A_{[k] \setminus \{t\}}}(\rho^{\otimes k} \otimes \sigma) = \rho_{A_t} \otimes \sigma_W$ for each $t \in [k]$, linearity of trace gives
$$\operatorname{Tr}\!\big(\overline{M}_k(\rho^{\otimes k} \otimes \sigma)\big) = \frac{1}{k}\sum_{t=1}^k \operatorname{Tr}\!\big(M^{(t)}(\rho^{\otimes k} \otimes \sigma)\big) = \operatorname{Tr}\!\big(M(\rho \otimes \sigma)\big) \ge c.$$
Since $0 \preceq \overline{M}_k \preceq I$ and $P_{\ge \theta} = \mathbf{1}(\overline{M}_k \ge \theta)$, every eigenvalue $\lambda \in [0, 1]$ of $\overline{M}_k$ satisfies $\lambda \le \theta + (1 - \theta)\mathbf{1}_{\lambda \ge \theta}$ (indeed, if $\lambda < \theta$ the RHS is $\theta > \lambda$; if $\lambda \ge \theta$ the RHS is $1 \ge \lambda$). By spectral calculus,
$$\overline{M}_k \preceq \theta I + (1 - \theta) P_{\ge \theta}.$$
Taking the trace against the density matrix $\rho^{\otimes k} \otimes \sigma \in \mathcal{D}(\mathcal{H}_A^{\otimes k} \otimes \mathcal{H}_W)$ yields $c \le \theta + (1 - \theta)\operatorname{Tr}(P_{\ge \theta}(\rho^{\otimes k} \otimes \sigma))$, and rearranging gives $\operatorname{Tr}(P_{\ge \theta}(\rho^{\otimes k} \otimes \sigma)) \ge \frac{c - \theta}{1 - \theta}$. At $c = 2/3, \theta = 1/2$, this equals $\frac{2/3 - 1/2}{1 - 1/2} = \frac{1}{3}$.

*Part 2 (Soundness).* First, reduce mixed $\rho$ to a pure state via purification: let $\mathcal{H}_E$ be a finite-dimensional purifying space and $|\psi\rangle \in \mathcal{H}_E \otimes \mathcal{H}_A$ a unit vector such that $\operatorname{Tr}_E(|\psi\rangle\langle\psi|) = \rho$. Define $\widetilde{\mathcal{H}}_A := \mathcal{H}_E \otimes \mathcal{H}_A$ and $\widetilde{M} := I_E \otimes M$ on $\widetilde{\mathcal{H}}_A \otimes \mathcal{H}_W = \mathcal{H}_E \otimes \mathcal{H}_A \otimes \mathcal{H}_W$. Then:
- $0 \preceq \widetilde{M} \preceq I$;
- identifying $\widetilde{\mathcal{H}}_A^{\otimes k} \otimes \mathcal{H}_W \cong \mathcal{H}_E^{\otimes k} \otimes (\mathcal{H}_A^{\otimes k} \otimes \mathcal{H}_W)$, we have $\overline{\widetilde{M}}_k = I_{E^{\otimes k}} \otimes \overline{M}_k$, whence $\widetilde{P}_{\ge \theta} := \mathbf{1}(\overline{\widetilde{M}}_k \ge \theta) = I_{E^{\otimes k}} \otimes P_{\ge \theta}$;
- for every $\sigma \in \mathcal{D}(\mathcal{H}_W)$, $\operatorname{Tr}(\widetilde{P}_{\ge \theta}(|\psi\rangle\langle\psi|^{\otimes k} \otimes \sigma)) = \operatorname{Tr}(P_{\ge \theta}(\rho^{\otimes k} \otimes \sigma))$;
- the reduced operator $\widetilde{Q} := (\langle \psi| \otimes I_W)\widetilde{M}(|\psi\rangle \otimes I_W) \in \mathrm{Pos}(\mathcal{H}_W)$ satisfies, for every unit $|\varphi\rangle \in \mathcal{H}_W$,
  $$\langle \varphi | \widetilde{Q} | \varphi \rangle = \operatorname{Tr}_{EAW}\!\big((I_E \otimes M)(|\psi\rangle\langle\psi| \otimes |\varphi\rangle\langle\varphi|)\big) = \operatorname{Tr}_{AW}\!\big(M(\rho \otimes |\varphi\rangle\langle\varphi|)\big) \le s,$$
  so $\widetilde{Q} \preceq s I_W$.

Thus, replacing $(\mathcal{H}_A, M, \rho)$ by $(\widetilde{\mathcal{H}}_A, \widetilde{M}, |\psi\rangle\langle\psi|)$, we assume without loss of generality that $\rho = |\psi\rangle\langle\psi|$ is pure and $Q := (\langle \psi| \otimes I_W) M (|\psi\rangle \otimes I_W) \preceq s I_W$.

Fix any $\alpha > 0$. Since $\overline{M}_k = \frac{1}{k} S_k$ is Hermitian and $\mathbf{1}_{\lambda \ge \theta} \le e^{\alpha k(\lambda - \theta)}$ for all $\lambda \in \mathbb{R}$, spectral calculus yields the exact operator inequality
$$P_{\ge \theta} \preceq e^{-\alpha k \theta} \exp(\alpha S_k).$$
In finite dimensions, the exponential power series $\exp(\alpha S_k) = \sum_{m=0}^\infty \frac{\alpha^m}{m!} S_k^m$ converges absolutely in operator norm. Hence for any unit vector $|\varphi\rangle \in \mathcal{H}_W$,
$$\langle \psi^{\otimes k}, \varphi | \exp(\alpha S_k) | \psi^{\otimes k}, \varphi \rangle = \sum_{m=0}^\infty \frac{\alpha^m}{m!} \langle \psi^{\otimes k}, \varphi | S_k^m | \psi^{\otimes k}, \varphi \rangle = \sum_{m=0}^\infty \frac{\alpha^m}{m!} \sum_{T \in [k]^m} \langle \varphi | E_T | \varphi \rangle.$$
By Lemma 1, $|\langle \varphi | E_T | \varphi \rangle| \le \|E_T\|_\infty \le s^{|D(T)|}$ for every $m \ge 0$ and every $T \in [k]^m$. Therefore,
$$\langle \psi^{\otimes k}, \varphi | \exp(\alpha S_k) | \psi^{\otimes k}, \varphi \rangle \le \sum_{m=0}^\infty \frac{\alpha^m}{m!} \sum_{T \in [k]^m} s^{|D(T)|}.$$

*Case $s = 0$:* Every term with $m \ge 1$ has $|D(T)| \ge 1$, so $0^{|D(T)|} = 0$, leaving only the $m = 0$ term ($1$). Thus $\langle \psi^{\otimes k}, \varphi | P_{\ge \theta} | \psi^{\otimes k}, \varphi \rangle \le e^{-\alpha k \theta}$ for every $\alpha > 0$. Letting $\alpha \to \infty$ gives $\langle \psi^{\otimes k}, \varphi | P_{\ge \theta} | \psi^{\otimes k}, \varphi \rangle = 0$ for all unit $|\varphi\rangle$, and by convexity $\operatorname{Tr}(P_{\ge \theta}(|\psi\rangle\langle\psi|^{\otimes k} \otimes \sigma)) = 0$ for all $\sigma \in \mathcal{D}(\mathcal{H}_W)$.

*Case $s > 0$:* Group tuples $T \in [k]^m$ by their multiplicity vector $(n_1, \dots, n_k) \in \mathbb{Z}_{\ge 0}^k$ with $\sum_{i=1}^k n_i = m$, where $n_i$ counts occurrences of $i$ in $T$. There are $\frac{m!}{n_1! \cdots n_k!}$ tuples with multiplicity vector $(n_1, \dots, n_k)$, and for each such tuple $s^{|D(T)|} = \prod_{i=1}^k w(n_i)$ where $w(0) = 1$ and $w(n) = s$ for all $n \ge 1$. Since all terms are nonnegative and $\sum_{m=0}^\infty \frac{\alpha^m}{m!} \sum_{T \in [k]^m} s^{|D(T)|} \le \sum_{m=0}^\infty \frac{(\alpha k)^m}{m!} = e^{\alpha k} < \infty$, rearranging the sum is justified:
$$\sum_{m=0}^\infty \frac{\alpha^m}{m!} \sum_{T \in [k]^m} s^{|D(T)|} = \sum_{n_1, \dots, n_k \ge 0} \prod_{i=1}^k \frac{\alpha^{n_i}}{n_i!} w(n_i) = \left( \sum_{n=0}^\infty \frac{\alpha^n}{n!} w(n) \right)^k = \big(1 - s + s e^\alpha\big)^k.$$
Consequently, for every unit $|\varphi\rangle \in \mathcal{H}_W$ and every $\alpha > 0$,
$$\langle \psi^{\otimes k}, \varphi | P_{\ge \theta} | \psi^{\otimes k}, \varphi \rangle \le \Big(e^{-\alpha \theta}(1 - s + s e^\alpha)\Big)^k.$$
Since this holds for all unit $|\varphi\rangle \in \mathcal{H}_W$, we have $(\langle \psi^{\otimes k}| \otimes I_W) P_{\ge \theta} (|\psi^{\otimes k}\rangle \otimes I_W) \preceq \big(e^{-\alpha \theta}(1 - s + s e^\alpha)\big)^k I_W$, and taking the trace against any $\sigma \in \mathcal{D}(\mathcal{H}_W)$ gives
$$\operatorname{Tr}\!\big(P_{\ge \theta}(\rho^{\otimes k} \otimes \sigma)\big) \le \Big(e^{-\alpha \theta}(1 - s + s e^\alpha)\Big)^k.$$
Finally, since $0 < s < \theta < 1$, we have $\frac{\theta(1-s)}{s(1-\theta)} > 1$, so $\alpha^* := \ln\frac{\theta(1-s)}{s(1-\theta)} > 0$. Substituting $e^{\alpha^*} = \frac{\theta(1-s)}{s(1-\theta)}$ gives
$$1 - s + s e^{\alpha^*} = (1 - s)\!\left(1 + \frac{\theta}{1 - \theta}\right) = \frac{1 - s}{1 - \theta},$$
and therefore
$$e^{-\alpha^* \theta}(1 - s + s e^{\alpha^*}) = \left(\frac{s(1-\theta)}{\theta(1-s)}\right)^\theta \frac{1 - s}{1 - \theta} = \left(\frac{s}{\theta}\right)^\theta \left(\frac{1 - s}{1 - \theta}\right)^{1 - \theta} = e^{-D(\theta \| s)}.$$
Since $D(\theta \| s) > 0$ for $\theta \ne s$ (by strict concavity of $\ln$), this proves the soundness bound. In the special case $s = 1/3$ and $\theta = 1/2$, we have $e^{\alpha^*} = 2$, $e^{-\alpha^*/2} = 2^{-1/2}$, and $1 - \frac{1}{3} + \frac{2}{3} = \frac{4}{3}$, so $e^{-D(1/2 \| 1/3)} = \frac{4}{3\sqrt{2}} = \sqrt{8/9}$, giving soundness $\le (8/9)^{k/2}$. $\square$

### 2.4 Corollary 1: Direct Tightening of Aaronson's Lemma `\ref{doubleamp}`

While Theorem 1 already suffices for optimal De-Merlinization with *zero* witness blowup ($W = w$, completeness $1/3$), we also record the exact tightening of Aaronson's Lemma `\ref{doubleamp}` (`qmaqpoly.tex` L989–996), which requires completeness $\ge 2/3$ and soundness $\le 5^{-W}$.

**Corollary 1 (Tightening of Lemma `\ref{doubleamp}`).**
*Given any quantum $(a, w)$ protocol with completeness $2/3$ and soundness $1/3$ ($a, w \ge 0$), there is an amplified protocol using $W := 9w$ witness qubits and $A := 54 a \max(9w, 1) = O(a(w+1))$ advice qubits that achieves completeness $> 2/3$ and soundness $< 5^{-W}$ (for $w = 0$, soundness $< 1/5$).*

**Proof.**
First apply $9$-fold parallel majority repetition: Alice sends $\rho^{\otimes 9}$ ($9a$ qubits), Merlin sends a $W$-qubit witness $\Sigma \in \mathcal{D}(\mathcal{H}_{2^w}^{\otimes 9})$ ($W = 9w$), and Bob applies the majority POVM
$$M_{\mathrm{maj}} := \sum_{\substack{b \in \{0,1\}^9 \\ |b| \ge 5}} \bigotimes_{j=1}^9 M_{b_j}^{(j)}, \qquad M_1 := M,\; M_0 := I - M,$$
acting on the $9$ disjoint pairs of advice and witness registers $(A_j, W_j)$.
- *Completeness:* If $\operatorname{Tr}(M(\rho \otimes \sigma)) = p \ge 2/3$, then on $\rho^{\otimes 9} \otimes \sigma^{\otimes 9}$ the $9$ outcomes are i.i.d. $\mathrm{Bern}(p)$, so
  $$\operatorname{Tr}\!\big(M_{\mathrm{maj}}(\rho^{\otimes 9} \otimes \sigma^{\otimes 9})\big) = \Pr[\mathrm{Bin}(9, p) \ge 5] \ge \Pr[\mathrm{Bin}(9, 2/3) \ge 5] = 1 - \Pr[\mathrm{Bin}(9, 1/3) \ge 5].$$
  Direct exact summation gives
  $$\Pr[\mathrm{Bin}(9, 1/3) \ge 5] = \frac{\binom{9}{5}2^4 + \binom{9}{6}2^3 + \binom{9}{7}2^2 + \binom{9}{8}2^1 + \binom{9}{9}}{3^9} = \frac{2016 + 672 + 144 + 18 + 1}{19683} = \frac{2851}{19683} < \frac{1}{6},$$
  since $6 \cdot 2851 = 17106 < 19683$. Hence $c_1 := 1 - \frac{2851}{19683} = \frac{16832}{19683} > \frac{5}{6}$.
- *Soundness (against arbitrary entangled witnesses $\Sigma$):* Let $Q := \operatorname{Tr}_A(M(\rho \otimes I_W)) \preceq \frac{1}{3} I_W$, and diagonalize $Q = \sum_\mu \lambda_\mu |\mu\rangle\langle\mu|$ with $0 \le \lambda_\mu \le \frac{1}{3}$. Since the $9$ registers $(A_j, W_j)$ are pairwise disjoint,
  $$\operatorname{Tr}\!\big(M_{\mathrm{maj}}(\rho^{\otimes 9} \otimes \Sigma)\big) = \operatorname{Tr}_{W^{\otimes 9}}\!\left(\Sigma \sum_{|b| \ge 5} \bigotimes_{j=1}^9 Q_{b_j}\right), \qquad Q_1 := Q,\; Q_0 := I_W - Q.$$
  The operator $\sum_{|b| \ge 5} \bigotimes_{j=1}^9 Q_{b_j}$ is diagonal in the product eigenbasis $|\mu_1, \dots, \mu_9\rangle$, with eigenvalue $\Pr[\sum_{j=1}^9 \mathrm{Bern}(\lambda_{\mu_j}) \ge 5] \le \Pr[\mathrm{Bin}(9, 1/3) \ge 5] = \frac{2851}{19683} < \frac{1}{6}$ by stochastic dominance (each $\lambda_{\mu_j} \le 1/3$). Thus soundness is $s_1 \le \frac{1}{6}$.

Now apply Theorem 1 to $M_{\mathrm{maj}}$ (on $9a$-qubit advice and $W$-qubit witness) with $\theta = 1/2$ and $k := 6 \max(W, 1)$, using $A = 9a k = 54 a \max(9w, 1)$ advice qubits and still $W = 9w$ witness qubits:
- *Completeness:* $\ge \frac{c_1 - 1/2}{1 - 1/2} = 2 c_1 - 1 = \frac{13981}{19683} > \frac{2}{3}$ (since $3 \cdot 13981 = 41943 > 39366 = 2 \cdot 19683$).
- *Soundness:* $\le e^{-k D(1/2 \| 1/6)} = \left(\sqrt{\frac{1/6}{1/2} \cdot \frac{5/6}{1/2}}\right)^k = \left(\frac{5}{9}\right)^{k/2} = \left(\frac{125}{729}\right)^{\max(W, 1)} < 5^{-\max(W, 1)} \le 5^{-W}$, since $5 \cdot 125 = 625 < 729$. $\square$

---

## 3. Proof of Lemma 2: One-Shot Spectral Witness Elimination

Instead of invoking Aaronson's sequential Quantum OR Bound (which required a subtle fix in Harrow–Lin–Montanaro, *SODA 2017*), we eliminate the $w$-qubit witness in a **single projective measurement** on the amplified advice register.

**Lemma 2 (One-Shot Spectral Witness Elimination).**
*Let $\mathcal{H}_B$ and $\mathcal{H}_W$ be finite-dimensional Hilbert spaces with $d_W := \dim \mathcal{H}_W = 2^w$ ($w \ge 0$), and let $0 \preceq P \preceq I$ on $\mathcal{H}_B \otimes \mathcal{H}_W$. Define the Hermitian operator*
$$R := \frac{1}{d_W} \operatorname{Tr}_W(P) \in \mathrm{Pos}(\mathcal{H}_B),$$
*and for any threshold $\tau > 0$, let $\Pi := \mathbf{1}(R \ge \tau)$ be its spectral projector onto eigenvalues $\ge \tau$. Then for every state $\omega \in \mathcal{D}(\mathcal{H}_B)$:*
1. *(Completeness)* *If there exists $\sigma \in \mathcal{D}(\mathcal{H}_W)$ with $\operatorname{Tr}(P(\omega \otimes \sigma)) \ge \eta > 0$ and $\tau \le \eta / d_W$, then*
   $$\operatorname{Tr}(\Pi \omega) \ge \big(\sqrt{\eta} - \sqrt{d_W \tau}\big)^2.$$
2. *(Soundness)* *If $\operatorname{Tr}(P(\omega \otimes \sigma)) \le \varepsilon$ for all $\sigma \in \mathcal{D}(\mathcal{H}_W)$, then*
   $$\operatorname{Tr}(\Pi \omega) \le \frac{\varepsilon}{\tau}.$$

**Proof.**
*Part 1 (Completeness).* Writing $\sigma = \sum_\ell q_\ell |\varphi_\ell\rangle\langle\varphi_\ell|$ as a convex combination of pure states, $\eta \le \operatorname{Tr}(P(\omega \otimes \sigma)) = \sum_\ell q_\ell \operatorname{Tr}(P(\omega \otimes |\varphi_\ell\rangle\langle\varphi_\ell|))$, so there exists a unit vector $|\varphi\rangle \in \mathcal{H}_W$ satisfying $\operatorname{Tr}(P(\omega \otimes |\varphi\rangle\langle\varphi|)) \ge \eta$.

Let $\mathcal{H}_F$ be a finite-dimensional purifying space and $|\Psi\rangle \in \mathcal{H}_F \otimes \mathcal{H}_B$ a unit vector with $\operatorname{Tr}_F(|\Psi\rangle\langle\Psi|) = \omega$. Work on the ordered composite space $\mathcal{H}_F \otimes \mathcal{H}_B \otimes \mathcal{H}_W$. Define the orthogonal decomposition $|\Psi\rangle = |\Psi_+\rangle + |\Psi_-\rangle$ in $\mathcal{H}_F \otimes \mathcal{H}_B$ by
$$|\Psi_+\rangle := (I_F \otimes \Pi)|\Psi\rangle, \qquad |\Psi_-\rangle := \big(I_F \otimes (I_B - \Pi)\big)|\Psi\rangle.$$
Because $0 \preceq P \preceq I_{BW}$, its positive square root $P^{1/2}$ satisfies $0 \preceq P^{1/2} \preceq I_{BW}$, so $\|I_F \otimes P^{1/2}\|_\infty \le 1$. Furthermore,
$$\big\|(I_F \otimes P^{1/2})(|\Psi\rangle \otimes |\varphi\rangle)\big\|^2 = \langle \Psi, \varphi | (I_F \otimes P) | \Psi, \varphi \rangle = \operatorname{Tr}_{BW}\!\big(P(\omega \otimes |\varphi\rangle\langle\varphi|)\big) \ge \eta.$$
By the triangle inequality in $\mathcal{H}_F \otimes \mathcal{H}_B \otimes \mathcal{H}_W$,
$$\sqrt{\eta} \le \big\|(I_F \otimes P^{1/2})(|\Psi_+\rangle \otimes |\varphi\rangle)\big\| + \big\|(I_F \otimes P^{1/2})(|\Psi_-\rangle \otimes |\varphi\rangle)\big\|.$$

We upper-bound the two terms separately:
- *First term:* Using $\|I_F \otimes P^{1/2}\|_\infty \le 1$, $\||\varphi\rangle\| = 1$, and $\Pi^2 = \Pi$,
  $$\big\|(I_F \otimes P^{1/2})(|\Psi_+\rangle \otimes |\varphi\rangle)\big\| \le \||\Psi_+\rangle\| = \sqrt{\langle \Psi | (I_F \otimes \Pi) | \Psi \rangle} = \sqrt{\operatorname{Tr}(\Pi \omega)}.$$
- *Second term:* Extend $|\varphi_1\rangle := |\varphi\rangle$ to an orthonormal basis $\{|\varphi_1\rangle, \dots, |\varphi_{d_W}\rangle\}$ of $\mathcal{H}_W$, and expand $|\Psi_-\rangle = \sum_\beta |\beta\rangle_F \otimes |u_\beta\rangle_B$ in an orthonormal basis $\{|\beta\rangle_F\}$ of $\mathcal{H}_F$ (where $|u_\beta\rangle_B \in \mathcal{H}_B$ are unnormalized). Since $P \succeq 0$, every term $\langle u_\beta, \varphi_j | P | u_\beta, \varphi_j \rangle \ge 0$, so
  $$\begin{aligned}
  \big\|(I_F \otimes P^{1/2})(|\Psi_-\rangle \otimes |\varphi\rangle)\big\|^2
  &= \sum_\beta \langle u_\beta, \varphi_1 | P | u_\beta, \varphi_1 \rangle \\
  &\le \sum_\beta \sum_{j=1}^{d_W} \langle u_\beta, \varphi_j | P | u_\beta, \varphi_j \rangle \\
  &= \sum_\beta \langle u_\beta | \operatorname{Tr}_W(P) | u_\beta \rangle \\
  &= d_W \sum_\beta \langle u_\beta | R | u_\beta \rangle = d_W \langle \Psi_- | (I_F \otimes R) | \Psi_- \rangle.
  \end{aligned}$$
  Since $\Pi = \mathbf{1}(R \ge \tau)$ and $R \succeq 0$, spectral calculus yields $(I_B - \Pi) R (I_B - \Pi) \preceq \tau (I_B - \Pi) \preceq \tau I_B$. Hence
  $$d_W \langle \Psi_- | (I_F \otimes R) | \Psi_- \rangle = d_W \langle \Psi | \big(I_F \otimes (I_B - \Pi) R (I_B - \Pi)\big) | \Psi \rangle \le d_W \tau \langle \Psi | \Psi \rangle = d_W \tau.$$

Combining the two bounds gives $\sqrt{\eta} \le \sqrt{\operatorname{Tr}(\Pi \omega)} + \sqrt{d_W \tau}$. Because $\tau \le \eta / d_W$, we have $\sqrt{\eta} - \sqrt{d_W \tau} \ge 0$, so squaring yields $\operatorname{Tr}(\Pi \omega) \ge (\sqrt{\eta} - \sqrt{d_W \tau})^2$.

*Part 2 (Soundness).* Since the maximally mixed state $\tau_W := d_W^{-1} I_W$ belongs to $\mathcal{D}(\mathcal{H}_W)$,
$$\operatorname{Tr}(R \omega) = \operatorname{Tr}_{BW}\!\big(P(\omega \otimes \tau_W)\big) \le \varepsilon.$$
Because $R \succeq 0$ and $\Pi = \mathbf{1}(R \ge \tau)$, spectral calculus gives $\tau \Pi \preceq R$. Taking the trace against $\omega \succeq 0$ yields $\tau \operatorname{Tr}(\Pi \omega) \le \operatorname{Tr}(R \omega) \le \varepsilon$, so $\operatorname{Tr}(\Pi \omega) \le \varepsilon / \tau$. $\square$

---

## 4. Proof of Theorem 2: Optimal De-Merlinization

**Theorem 2 (Optimal Information-Theoretic De-Merlinization).**
*Let $f : \mathcal{D} \to \{0, 1\}$ ($\mathcal{D} \subseteq \mathcal{X} \times \mathcal{Y}$) be any partial or total Boolean function, and let $a, w \ge 0$ be integers. If there exists a quantum $(a, w)$ protocol computing $f$ (with completeness $2/3$ and soundness $1/3$, using pure or mixed $a$-qubit advice states $\rho_X$), then:*
1. *(Single-shot constant-gap witness-free protocol)* *With $k := 12(w + 10)$, there exist $2$-outcome projective POVMs $\{\Pi_Y, I - \Pi_Y\}$ on $\mathcal{H}_{2^a}^{\otimes k}$ ($Y \in \mathcal{Y}$) such that for every $(X, Y) \in \mathcal{D}$:*
   - *if $f(X, Y) = 1$, then $\operatorname{Tr}(\Pi_Y \rho_X^{\otimes k}) \ge \frac{1}{12}$;*
   - *if $f(X, Y) = 0$, then $\operatorname{Tr}(\Pi_Y \rho_X^{\otimes k}) \le \frac{3}{256}$.*
2. *(Standard $(2/3, 1/3)$ witness-free protocol)* *Taking $13$ independent copies of $\rho_X^{\otimes k}$ (total $13ka = 156(w + 10)a$ advice qubits) yields a witness-free quantum one-way protocol computing $f$ with completeness $> 2/3$ and soundness $< 1/3$. In particular, for all partial or total Boolean functions $f$ and all integers $w \ge 0$,*
   $$\operatorname{Q}^1(f) \le 156(w + 10)\operatorname{QMA}_w^1(f) \le 1560(w + 1)\operatorname{QMA}_w^1(f).$$

**Proof.**
*Part 1.* Fix $k := 12(w + 10)$ and $\tau := \frac{1}{12 \cdot 2^w}$. For each $Y \in \mathcal{Y}$, apply Theorem 1 to Bob's POVM element $M_Y$ on $\mathcal{H}_{2^a} \otimes \mathcal{H}_{2^w}$ with $c = 2/3, s = 1/3, \theta = 1/2$, obtaining the spectral projector $P_Y := \mathbf{1}(\overline{M}_{Y, k} \ge 1/2)$ on $\mathcal{H}_{2^a}^{\otimes k} \otimes \mathcal{H}_{2^w}$. Next apply Lemma 2 to $P_Y$ with $\mathcal{H}_B := \mathcal{H}_{2^a}^{\otimes k}$, $d_W = 2^w$, and $\tau = \frac{1}{12 \cdot 2^w}$, obtaining $R_Y := 2^{-w}\operatorname{Tr}_W(P_Y)$ and the projective POVM element $\Pi_Y := \mathbf{1}(R_Y \ge \tau)$ on $\mathcal{H}_{2^a}^{\otimes k}$.

Observe the exact integer inequality
$$\left(\frac{8}{9}\right)^6 = \frac{262144}{531441} < \frac{1}{2} \qquad \text{(since } 2 \cdot 262144 = 524288 < 531441\text{)}.$$
Therefore, for any $(X, Y) \in \mathcal{D}$:
- If $f(X, Y) = 1$: Theorem 1 gives $\exists \sigma \in \mathcal{D}(\mathcal{H}_{2^w})$ with $\operatorname{Tr}(P_Y(\rho_X^{\otimes k} \otimes \sigma)) \ge \eta := \frac{1}{3}$. Since $2^w \tau = \frac{1}{12} \le \frac{1}{3}$, Lemma 2 yields
  $$\operatorname{Tr}(\Pi_Y \rho_X^{\otimes k}) \ge \left(\frac{1}{\sqrt{3}} - \frac{1}{\sqrt{12}}\right)^2 = \left(\frac{1}{\sqrt{3}} - \frac{1}{2\sqrt{3}}\right)^2 = \frac{1}{12}.$$
- If $f(X, Y) = 0$: Theorem 1 gives, for all $\sigma \in \mathcal{D}(\mathcal{H}_{2^w})$,
  $$\operatorname{Tr}(P_Y(\rho_X^{\otimes k} \otimes \sigma)) \le \left(\frac{8}{9}\right)^{k/2} = \left(\left(\frac{8}{9}\right)^6\right)^{w+10} < 2^{-(w+10)} = \frac{1}{1024 \cdot 2^w}.$$
  By Lemma 2,
  $$\operatorname{Tr}(\Pi_Y \rho_X^{\otimes k}) < \frac{1/(1024 \cdot 2^w)}{1/(12 \cdot 2^w)} = \frac{12}{1024} = \frac{3}{256}.$$

*Part 2.* Let Alice send $\rho_X^{\otimes (13k)} = (\rho_X^{\otimes k})^{\otimes 13}$ (which is a pure $156(w + 10)a$-qubit state whenever $\rho_X$ is pure, and a mixed $156(w + 10)a$-qubit state in general). Given $Y \in \mathcal{Y}$, Bob performs the logical-OR projective measurement
$$\widetilde{\Pi}_Y := I - (I - \Pi_Y)^{\otimes 13}$$
on $(\mathcal{H}_{2^a}^{\otimes k})^{\otimes 13}$, accepting iff at least one of the $13$ independent measurements $\{\Pi_Y, I - \Pi_Y\}$ accepts. Then
$$\operatorname{Tr}\!\big(\widetilde{\Pi}_Y \rho_X^{\otimes (13k)}\big) = 1 - \big(1 - \operatorname{Tr}(\Pi_Y \rho_X^{\otimes k})\big)^{13}.$$
- If $f(X, Y) = 1$, then $\operatorname{Tr}(\Pi_Y \rho_X^{\otimes k}) \ge \frac{1}{12}$, so
  $$\operatorname{Tr}\!\big(\widetilde{\Pi}_Y \rho_X^{\otimes (13k)}\big) \ge 1 - \left(\frac{11}{12}\right)^{13} > \frac{2}{3},$$
  since $3 \cdot 11^{13} = 103568136431793 < 106993205379072 = 12^{13}$.
- If $f(X, Y) = 0$, then $\operatorname{Tr}(\Pi_Y \rho_X^{\otimes k}) \le \frac{3}{256}$, so by Bernoulli's inequality $(1 - x)^{13} \ge 1 - 13x$ (for $x \in [0, 1]$),
  $$\operatorname{Tr}\!\big(\widetilde{\Pi}_Y \rho_X^{\otimes (13k)}\big) \le 1 - \left(1 - \frac{3}{256}\right)^{13} \le 13 \cdot \frac{3}{256} = \frac{39}{256} < \frac{1}{3},$$
  since $3 \cdot 39 = 117 < 256$.

Finally, for every integer $w \ge 0$, $w + 10 \le 10(w + 1)$, so $156(w + 10) \le 1560(w + 1)$, proving $\operatorname{Q}^1(f) \le 156(w + 10)\operatorname{QMA}_w^1(f) \le 1560(w + 1)\operatorname{QMA}_w^1(f)$. (Note that if $\operatorname{QMA}_w^1(f) = 0$, Alice's state lies in $\mathcal{H}_{2^0} = \mathbb{C}$, so $\rho_X^{\otimes (13k)}$ is still a $0$-qubit state and the bound $0 \le 0$ holds verbatim.) $\square$

*(Remark on general one-way communication complexity.)* Substituting Theorem 2 into Aaronson's Theorem `\ref{dqthm}` (`qmaqpoly.tex` L642–652; $\operatorname{D}^1(f) = O(M \operatorname{Q}^1(f) \log \operatorname{Q}^1(f))$ for $f : \{0,1\}^N \times \{0,1\}^M \to \{0,1\}$) immediately sharpens Aaronson's bound in §3.2 (L659–663) from $O(M w \log^3 w \cdot \operatorname{QMA}_w^1(f)\log \operatorname{QMA}_w^1(f))$ to $O\big(M (w+1)\operatorname{QMA}_w^1(f) \log((w+1)\operatorname{QMA}_w^1(f))\big)$.

---

## 5. Proof of Theorem 3: Tight $\Omega(N)$ Lower Bound for Quantum $(a, w)$ RAC

We obtain Theorem 3 both directly (with an explicit constant and self-contained proof working for arbitrary mixed advice states) and as an immediate corollary of Theorem 2 plus Nayak (1999).

### 5.1 Elementary Binary Pinsker Lemma

**Lemma 3 (Binary Pinsker Inequality).**
*For all $u \in [0, 1]$ and $v \in (0, 1)$, let $d(u \| v) := u \ln\frac{u}{v} + (1 - u)\ln\frac{1 - u}{1 - v}$ (with $0\ln 0 := 0$). Then*
$$d(u \| v) \ge 2(u - v)^2.$$

**Proof.**
Fix $u \in [0, 1]$ and consider $g(v) := d(u \| v) - 2(u - v)^2$ on $v \in (0, 1)$. Differentiating with respect to $v$:
$$g'(v) = -\frac{u}{v} + \frac{1 - u}{1 - v} + 4(u - v) = \frac{v - u}{v(1 - v)} - 4(v - u) = \frac{(v - u)(1 - 2v)^2}{v(1 - v)}.$$
Since $(1 - 2v)^2 \ge 0$ and $v(1 - v) > 0$ on $(0, 1)$, we have $g'(v) \le 0$ for all $v \in (0, u)$ and $g'(v) \ge 0$ for all $v \in (u, 1)$. If $u \in (0, 1)$, then $g(v) \ge g(u) = 0$ for all $v \in (0, 1)$. If $u = 0$, then $g'(v) \ge 0$ on $(0, 1)$ and $\lim_{v \to 0^+} g(v) = 0$, so $g(v) \ge 0$; symmetrically, if $u = 1$, then $g'(v) \le 0$ on $(0, 1)$ and $\lim_{v \to 1^-} g(v) = 0$, so $g(v) \ge 0$. $\square$

### 5.2 Proof of Theorem 3

**Theorem 3 (Tight $\Omega(N)$ Lower Bound for Quantum $(a, w)$ Random Access Coding).**
*Let $N \ge 1$ and $a, w \ge 0$ be integers. If there exists a quantum $(a, w)$ protocol (with pure or mixed $a$-qubit advice states, completeness $2/3$, soundness $1/3$) computing $\operatorname{RAC}_N$, then*
$$a(w + 10) \ge \frac{15125}{49545216}\, N > \frac{N}{3276}, \qquad\text{and hence}\qquad a(w + 1) \ge \frac{3025}{99090432}\, N > \frac{N}{32758}.$$
*In particular, $a \ge 1$ and $a(w + 1) = \Omega(N)$.*

**Proof.**
Set $k := 12(w + 10)$. By Theorem 2 (Part 1), there exist $2$-outcome projective measurements $\{\Pi_i, I - \Pi_i\}$ on $\mathcal{H}_{2^a}^{\otimes k}$ ($i \in \{1, \dots, N\}$) such that for all $X = (x_1, \dots, x_N) \in \{0, 1\}^N$ and all $i \in \{1, \dots, N\}$:
$$\operatorname{Tr}(\Pi_i \rho_X^{\otimes k}) \ge p_1 := \frac{1}{12} \quad \text{if } x_i = 1, \qquad\text{and}\qquad \operatorname{Tr}(\Pi_i \rho_X^{\otimes k}) \le p_0 := \frac{3}{256} \quad \text{if } x_i = 0.$$

For every $j \in \{0, 1, \dots, N\}$ and every prefix $y \in \{0, 1\}^j$, define the averaged $ka$-qubit state
$$\sigma_y := \frac{1}{2^{N - j}} \sum_{z \in \{0,1\}^{N - j}} \rho_{yz}^{\otimes k} \in \mathcal{D}(\mathcal{H}_{2^a}^{\otimes k}).$$
In particular, $\sigma_\emptyset = 2^{-N}\sum_{X \in \{0,1\}^N} \rho_X^{\otimes k}$, $\sigma_X = \rho_X^{\otimes k}$ for $X \in \{0, 1\}^N$, and $\sigma_y = \frac{1}{2}\sigma_{y0} + \frac{1}{2}\sigma_{y1}$ for every $y \in \{0, 1\}^{i-1}$ ($1 \le i \le N$).

Let $S(\sigma) := -\operatorname{Tr}(\sigma \log_2 \sigma)$ be the von Neumann entropy in bits (with $0\log_2 0 := 0$). Because $\sigma_\emptyset$ acts on a Hilbert space of dimension $2^{ka}$, we have $S(\sigma_\emptyset) \le \log_2(2^{ka}) = ka$, while $S(\rho_X^{\otimes k}) \ge 0$ for every $X$. Setting $T_j := 2^{-j}\sum_{y \in \{0,1\}^j} S(\sigma_y)$ for $0 \le j \le N$, note that $T_0 = S(\sigma_\emptyset)$, $T_N = 2^{-N}\sum_X S(\rho_X^{\otimes k}) \ge 0$, and $T_i = 2^{-(i-1)}\sum_{y \in \{0,1\}^{i-1}} \frac{1}{2}\big(S(\sigma_{y0}) + S(\sigma_{y1})\big)$. Telescoping yields
$$k a \ge T_0 - T_N = \sum_{i=1}^N (T_{i-1} - T_i) = \sum_{i=1}^N \frac{1}{2^{i-1}} \sum_{y \in \{0,1\}^{i-1}} \chi(\mathcal{E}_{i, y}),$$
where $\chi(\mathcal{E}_{i, y}) := S(\sigma_y) - \frac{1}{2} S(\sigma_{y0}) - \frac{1}{2} S(\sigma_{y1})$ is the Holevo quantity of the equiprobable two-state ensemble $\mathcal{E}_{i, y} = \{(\frac{1}{2}, \sigma_{y0}), (\frac{1}{2}, \sigma_{y1})\}$.

Fix any $i \in \{1, \dots, N\}$ and any prefix $y \in \{0, 1\}^{i-1}$. Let $B \sim \mathrm{Unif}(\{0, 1\})$, prepare $\sigma_{y B}$, and measure it with $\{\Pi_i, I - \Pi_i\}$ to produce a classical bit $\hat{B} \in \{0, 1\}$. By Holevo's theorem (Holevo 1973), $\chi(\mathcal{E}_{i, y}) \ge I(B : \hat{B})$, where $I(B : \hat{B})$ is the classical Shannon mutual information in bits. Let
$$q_0 := \Pr[\hat{B} = 1 \mid B = 0] = \operatorname{Tr}(\Pi_i \sigma_{y0}), \qquad q_1 := \Pr[\hat{B} = 1 \mid B = 1] = \operatorname{Tr}(\Pi_i \sigma_{y1}), \qquad \bar{q} := \frac{q_0 + q_1}{2}.$$
By linearity of trace and the per-string guarantees above,
$$q_0 = \frac{1}{2^{N - i}} \sum_{z' \in \{0,1\}^{N-i}} \operatorname{Tr}(\Pi_i \rho_{y 0 z'}^{\otimes k}) \le p_0 = \frac{3}{256}, \qquad q_1 = \frac{1}{2^{N - i}} \sum_{z' \in \{0,1\}^{N-i}} \operatorname{Tr}(\Pi_i \rho_{y 1 z'}^{\otimes k}) \ge p_1 = \frac{1}{12}.$$
In particular, $0 < \frac{1}{24} \le \bar{q} \le \frac{1 + 3/256}{2} < 1$, so $\bar{q} \in (0, 1)$, and $q_1 - q_0 \ge p_1 - p_0 = \frac{1}{12} - \frac{3}{256} = \frac{55}{768}$. Writing $I(B : \hat{B})$ in terms of binary KL divergences and applying Lemma 3 with $|q_0 - \bar{q}| = |q_1 - \bar{q}| = \frac{q_1 - q_0}{2}$:
$$I(B : \hat{B}) = \frac{1}{2 \ln 2}\big(d(q_0 \| \bar{q}) + d(q_1 \| \bar{q})\big) \ge \frac{1}{2 \ln 2}\left(2\left(\frac{q_1 - q_0}{2}\right)^2 + 2\left(\frac{q_1 - q_0}{2}\right)^2\right) = \frac{(q_1 - q_0)^2}{2 \ln 2} \ge \frac{(55/768)^2}{2 \ln 2}.$$

Now bound $\ln 2$ from above using the first four positive terms of the Taylor series of $e^{7/10}$:
$$e^{7/10} > 1 + \frac{7}{10} + \frac{1}{2}\left(\frac{7}{10}\right)^2 + \frac{1}{6}\left(\frac{7}{10}\right)^3 = 1 + \frac{7}{10} + \frac{49}{200} + \frac{343}{6000} = \frac{12013}{6000} > 2,$$
whence $\ln 2 < \frac{7}{10}$ and $2 \ln 2 < \frac{7}{5}$. Therefore, for every $i \in \{1, \dots, N\}$ and every $y \in \{0, 1\}^{i-1}$,
$$\chi(\mathcal{E}_{i, y}) \ge I(B : \hat{B}) > \frac{(55/768)^2}{7/5} = \frac{3025 \cdot 5}{589824 \cdot 7} = \frac{15125}{4128768}.$$
Averaging over $y \in \{0, 1\}^{i-1}$ and summing over $i = 1, \dots, N$ yields
$$12(w + 10) a = k a > \frac{15125}{4128768}\, N.$$
Dividing by $12$ gives
$$a(w + 10) > \frac{15125}{49545216}\, N > \frac{N}{3276} \qquad (\text{since } 3276 \cdot 15125 = 49549500 > 49545216).$$
Finally, since $w + 10 \le 10(w + 1)$ for all integers $w \ge 0$, dividing by $10$ gives
$$a(w + 1) > \frac{3025}{99090432}\, N > \frac{N}{32758} \qquad (\text{since } 32758 \cdot 3025 = 99092950 > 99090432).$$
(In particular, since $N \ge 1$, this automatically forces $a \ge 1$.) $\square$

*(Alternative short derivation via Nayak 1999.)* For pure advice states, combining Theorem 2 ($\operatorname{Q}^1(\operatorname{RAC}_N) \le 1560(w + 1)\operatorname{QMA}_w^1(\operatorname{RAC}_N)$) directly with Nayak's lower bound $\operatorname{Q}^1(\operatorname{RAC}_N) \ge (1 - H_2(2/3)) N$ (where $H_2(p) := -p\log_2 p - (1 - p)\log_2(1 - p)$ is the binary Shannon entropy) immediately yields $a(w + 1) \ge \frac{1 - H_2(2/3)}{1560} N = \Omega(N)$ as well.

---

## 6. Tightness, Scope Boundaries, and What Is Not Established

1. **Optimality:** Aaronson's Theorem `\ref{protocol}` (`qmaqpoly.tex` L544–568) constructs, for all $a, w \ge 1$ with $aw \ge N$, a classical randomized $(a + O(\log N), w)$ protocol for $\operatorname{RAC}_N$, while a counting argument (`qmaqpoly.tex` L628–630) gives $a = \Omega(\log N)$ unconditionally. Thus Theorem 3 ($a(w + 1) = \Omega(N)$) is tight up to a constant factor across all $w = O(N / \log N)$, and together with $a = \Omega(\log N)$ pins down the asymptotic tradeoff between $a$ and $w$ for quantum $(a, w)$ protocols for $\operatorname{RAC}_N$ completely, matching the classical tradeoff of Theorem `\ref{tight}`.
2. **What is not established (computational complexity):** The spectral projectors $P_{\ge \theta}$ in Theorem 1 and $\Pi_Y$ in Lemma 2 / Theorem 2 are information-theoretic POVMs without circuit-size or space-complexity guarantees. This matches the exact communication-complexity definitions of $\operatorname{Q}^1(f)$, $\operatorname{QMA}_w^1(f)$, and quantum $(a, w)$ protocols for $\operatorname{RAC}_N$ in Aaronson (`qmaqpoly.tex` §2.2, §3.1, §Conclusions L1186–1189), and fully resolves the open problem at L1186–1189. We do **not** claim an improvement to the gate-count/space bounds in the second sentence of Aaronson's Theorem `\ref{demerlin}` ($C \cdot S^{O(S)}$ gates and $O(S^2 \log^2 S)$ qubits) or to the complexity-class containment $\mathsf{QMA/qpoly} \subseteq \mathsf{PSPACE/poly}$.
3. **Computational verification:** All exact algebraic identities, register-lifetime operator factorizations $E_T = F_1 \cdots F_m$, operator-norm bounds $\|E_T\|_\infty \le s^{|D(T)|}$ on explicit real and complex ($\mathbb{Q}(i)$) non-commuting POVMs and mixed-state purifications, multinomial generating-function coefficients, exact spectral-projector completeness/soundness checks for Theorem 1 and Lemma 2, and every rational constant inequality in Corollary 1, Theorem 2, and Theorem 3 are verified in pure-stdlib exact `int`/`Fraction` arithmetic in `verify.py`.

---

## References

- **Aaronson (2006):** Scott Aaronson, *"$\mathsf{QMA/qpoly}$ Is Contained In $\mathsf{PSPACE/poly}$: De-Merlinizing Quantum Protocols"*, *Proc. 21st Annual IEEE Conference on Computational Complexity (CCC 2006)*, pp. 261–273, `DOI:10.1109/CCC.2006.36`; `arXiv:quant-ph/0510230v3`.
- **Harrow–Lin–Montanaro (2017):** Aram W. Harrow, Cedric Yen-Yu Lin, and Ashley Montanaro, *"Sequential measurements, disturbance and property testing"*, *Proc. 28th Annual ACM–SIAM Symposium on Discrete Algorithms (SODA 2017)*, pp. 1598–1611, `DOI:10.1137/1.9781611974782.105`; `arXiv:1607.03236v3`.
- **Holevo (1973):** Alexander S. Holevo, *"Bounds for the quantity of information transmitted by a quantum communication channel"*, *Problemy Peredachi Informatsii* 9(3):3–11 (1973).
- **Marriott–Watrous (2005):** Chris Marriott and John Watrous, *"Quantum Arthur–Merlin games"*, *Computational Complexity* 14(2):122–152 (2005).
- **Nayak (1999):** Ashwin Nayak, *"Optimal lower bounds for quantum automata and random access codes"*, *Proc. 40th Annual IEEE Symposium on Foundations of Computer Science (FOCS 1999)*, pp. 369–376; `arXiv:quant-ph/9904093`.
