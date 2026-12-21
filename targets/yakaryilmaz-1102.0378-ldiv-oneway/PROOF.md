# Proof: $L_{div} \notin \mathrm{one\text{-}way\text{-}PrQSPACE}(1)$ and $\mathrm{one\text{-}way\text{-}PrQSPACE}(1) \subsetneq \mathrm{PrQSPACE}(1)$

## Main Results

Let $\Sigma = \{a, b\}$, and for each fixed integer $c \ge 0$ define
$$L^{(c)} := \{a^{n-c} b a^{kn} \mid n, k \in \mathbb{Z}^+,\; n > c\}.$$
In particular, $L^{(0)} = L_{div} = \{a^n b a^{kn} \mid k, n \in \mathbb{Z}^+\}$ (`arXiv:1102.0378v1`, line 3124), and $L^{(1)} = L_{YS} = \{a^{n-1} b a^{kn} \mid n > 1,\; k > 0\}$ (`arXiv:1007.3624v2`, line 1474).

**Theorem 1.** *For every integer $c \ge 0$, $L^{(c)} \notin \mathrm{one\text{-}way\text{-}PrQSPACE}(1)$. This holds over arbitrary complex transition amplitudes $\mathbb{C}$ and for every strict or nonstrict cutpoint $\lambda \in \mathbb{R}$, for general strongly $O(1)$-space-bounded one-way QTMs (and hence also for `Wa98`-QTMs, `Wa03`-QTMs, `CQTM`s, `uni-QTM`s, and `1KWQFA`s).*

**Corollary 2 (answers `1102.0378v1` Open Problem at lines 3156–3158: NO).** $L_{div} \notin \mathrm{one\text{-}way\text{-}PrQSPACE}(1)$.

**Corollary 3 (answers `1102.0378v1` Open Problem at lines 3160–3162: YES).** $\mathrm{one\text{-}way\text{-}PrQSPACE}(1) \subsetneq \mathrm{PrQSPACE}(1)$.

*Proof of Corollary 3.* Every one-way QTM is a two-way QTM, so $\mathrm{one\text{-}way\text{-}PrQSPACE}(1) \subseteq \mathrm{PrQSPACE}(1)$. Strictness follows from Theorem 1 with $c = 1$ ($L_{YS} \notin \mathrm{one\text{-}way\text{-}PrQSPACE}(1)$) together with $L_{YS} \in \mathrm{PrQSPACE}(1)$, established by the explicit unitary 2KWQFA of Yakaryılmaz and Say (`arXiv:1007.3624v2`, lines 1472–1592), which we also verify explicitly in Section 6 below. $\square$

*(Remark on `1102.0378v1` line 3122: the sketch in the thesis states $L_{div} \in \mathrm{PrQSPACE}(1)$ by having $\mathsf{path}_1$ bounce between $b$ and $\cent$ with period $2n$, whereas on $\cent a^n b$ the round trip between $b$ and $\cent$ takes $2(n+1)$ steps. The journal version `1007.3624v2` resolves this cleanly by taking $L_{YS} = \{a^{n-1} b a^{kn} \mid n > 1, k > 0\}$, where the round trip between $b$ and $\cent$ takes exactly $2n$ steps. Corollary 3 therefore rests on the completely rigorous $L_{YS}$ construction.)*

---

## Proof of Theorem 1

Fix $c \ge 0$ and suppose for contradiction that a strongly $O(1)$-space-bounded one-way QTM $\mathcal{M} = (Q, \Sigma, \Gamma, \Omega, \delta, q_1, \Delta)$ (with $\Delta = \{n, a, r\}$, $\Omega = \Omega_n \sqcup \Omega_a \sqcup \Omega_r$, arbitrary amplitudes in $\mathbb{C}$, input head moves in $\{\downarrow, \rightarrow\}$) recognizes $L^{(c)}$ with either strict cutpoint $\lambda \in \mathbb{R}$ ($f_{\mathcal{M}}(w) > \lambda \iff w \in L^{(c)}$) or nonstrict cutpoint $\lambda \in \mathbb{R}$ ($f_{\mathcal{M}}(w) \ge \lambda \iff w \in L^{(c)}$).

Since $f_{\mathcal{M}}(w) \in [0, 1]$ for all $w \in \Sigma^*$ and $\emptyset \neq L^{(c)} \neq \Sigma^*$, we immediately exclude:
- $\lambda < 0$ (both modes give $\Sigma^*$),
- $\lambda = 0$ nonstrict (gives $\Sigma^*$),
- $\lambda > 1$ (both modes give $\emptyset$),
- $\lambda = 1$ strict (gives $\emptyset$).

In all remaining cases (namely $\lambda \in (0, 1)$ strict or nonstrict, $\lambda = 0$ strict, or $\lambda = 1$ nonstrict), for every integer $p \ge 1$ with $q := p + c \ge 2$, the real sequence
$$g_p(m) := f_{\mathcal{M}}(a^p b a^m) - \lambda \qquad (m \in \mathbb{Z}_{\ge 0})$$
satisfies $|g_p(m)| \le 1$ for all $m \ge 0$, and for every $k \in \mathbb{Z}_{\ge 1}$ we have $a^p b a^{kq} \in L^{(c)}$ and $a^p b a^{kq+1} \notin L^{(c)}$ (since $q \ge 2 \implies q \nmid (kq+1)$). In every remaining mode:
- strict cutpoint with $\lambda \in [0, 1)$: $g_p(kq) > 0$ for all $k \ge 1$, and $g_p(m) \le 0$ for all $m$ with $q \nmid m$;
- nonstrict cutpoint with $\lambda \in (0, 1]$: $g_p(kq+1) < 0$ for all $k \ge 1$, and $g_p(m) \ge 0$ for all $m$ with $q \mid m$ ($m \ge 1$).

Therefore, for every $p \ge 1$ with $q = p + c \ge 2$, the generating function
$$G_p(w) := \sum_{m=0}^\infty g_p(m) w^m$$
is **not a polynomial**, and its radius of convergence $R_p$ satisfies $R_p \ge 1$ (since $|g_p(m)| \le 1$).

---

### Step 1: Reduction to a Finite-State One-Way Model and Trapping-Subspace Quotient

#### 1.1 Folding the $O(1)$ work tape
Because $\mathcal{M}$ is strongly $C$-space-bounded for some constant $C \in \mathbb{N}$ independent of the input $w$ (`1102.0378v1` lines 1442–1450), on every input $w$ every nonhalting configuration with nonzero amplitude has work-tape head in $[-C, C]$ and non-blank work-tape symbols only in $[-C, C]$. (Any halting configuration reached in one step from $[-C, C]$ has work-tape head and modified symbols in $[-(C+1), C+1]$.) Let $Q'$ be the finite set of tuples `(internal state, work-tape contents on [-C, C], work-head position in [-C, C])`, of size $d := |Q'| = |Q| \cdot |\Gamma|^{2C+1} \cdot (2C+1)$, and let $Q'_{\mathrm{ext}}$ be the finite set of tuples on $[-(C+1), C+1]$, of size $d_{\mathrm{ext}}$. (Note: the same reduction applies to `Wa03`-QTMs by including the classical internal state and classical work tape in $Q'$.)

Write $\tilde{\Sigma} := \{\cent, a, b, \dollar\}$. For each $\sigma \in \tilde{\Sigma}$ and $\omega \in \Omega$, the transition function induces:
- for $\omega \in \Omega_n$: matrices $S_{\sigma, \omega}, R_{\sigma, \omega} \in \mathbb{C}^{d \times d}$ (restricted to $Q' \times Q'$), giving the amplitudes of staying ($\downarrow$) or moving right ($\rightarrow$) on the input tape (with $R_{\dollar, \omega} = 0$ since the head cannot pass $\dollar$);
- for $\omega \in \Omega_a \cup \Omega_r$: matrices $S_{\sigma, \omega}, R_{\sigma, \omega} \in \mathbb{C}^{d_{\mathrm{ext}} \times d}$ (allowing halting transitions to step to work-tape cell $\pm(C+1)$).

For any input $w \in \Sigma^*$ of length $L$, let $\tilde{w} = \cent w \dollar$ occupy cells $0, 1, \dots, N-1$ where $N := L + 2$, and set
$$E_\omega := \sum_{h=0}^{N-1} \big(|h\rangle\langle h| \otimes S_{\tilde{w}_h, \omega} + |h+1\rangle\langle h| \otimes R_{\tilde{w}_h, \omega}\big)$$
(with the convention that for $\omega \in \Omega_n$ the $|h+1\rangle\langle h|$ term is omitted at $h = N-1$, and for $\omega \in \Omega_a \cup \Omega_r$ the target space allows cell $N$ if $R_{\dollar,\omega} \neq 0$ and work-tape space $\mathbb{C}^{d_{\mathrm{ext}}}$). Because $\mathcal{M}$ is strongly $C$-space-bounded, dropping nonhalting configurations outside $[-C, C]$ leaves the entire nonhalting evolution and all halting probabilities identical to those of $\mathcal{M}$. By well-formedness of $\mathcal{M}$ ($\sum_{\omega \in \Omega} E_{\mathrm{full},\omega}^\dagger E_{\mathrm{full},\omega} = I$), projecting onto the subspace $Q'$ gives the operator inequality
$$\sum_{\omega \in \Omega_n} \big(S_{\sigma,\omega}^\dagger S_{\sigma,\omega} + R_{\sigma,\omega}^\dagger R_{\sigma,\omega}\big) + \sum_{\omega \in \Omega_a \cup \Omega_r} \big(S_{\sigma,\omega}^\dagger S_{\sigma,\omega} + R_{\sigma,\omega}^\dagger R_{\sigma,\omega}\big) \preceq I_d \qquad (\forall \sigma \in \tilde{\Sigma}). \tag{1}$$
In particular, letting $P_{\mathrm{box}}$ be the orthogonal projection onto $\mathbb{C}^N \otimes \mathbb{C}^d$, we have $E_\omega = P_{\mathrm{box}} E_{\mathrm{full},\omega} P_{\mathrm{box}}$ for $\omega \in \Omega_n$, so projecting global well-formedness gives $\sum_{\omega \in \Omega_n} E_\omega^\dagger E_\omega = P_{\mathrm{box}}\big(\sum_{\omega \in \Omega_n} E_{\mathrm{full},\omega}^\dagger P_{\mathrm{box}} E_{\mathrm{full},\omega}\big) P_{\mathrm{box}} \preceq P_{\mathrm{box}}\big(\sum_{\omega \in \Omega} E_{\mathrm{full},\omega}^\dagger E_{\mathrm{full},\omega}\big) P_{\mathrm{box}} = I$ on $\mathbb{C}^N \otimes \mathbb{C}^d$.

The initial nonhalting density matrix is $\rho(0) = |0\rangle\langle 0| \otimes |q_1'\rangle\langle q_1'|$ (where $q_1' \in Q'$ corresponds to initial state $q_1$, blank work tape, and work head at $0$). For $t \ge 0$,
$$\rho(t+1) = \sum_{\omega \in \Omega_n} E_\omega \rho(t) E_\omega^\dagger,$$
and the acceptance probability is
$$f_{\mathcal{M}}(w) = \sum_{t=0}^\infty \sum_{\omega \in \Omega_a} \operatorname{Tr}\!\big(E_\omega \rho(t) E_\omega^\dagger\big). \tag{2}$$
Notice that $\rho(t) \succeq 0$ and $\operatorname{Tr}(\rho(t+1)) \le \operatorname{Tr}(\rho(t)) \le 1$ for all $t \ge 0$.

#### 1.2 Quotienting out locally trapped subspaces
For each symbol $\sigma \in \tilde{\Sigma}$, set
$$D_\sigma := I_d - \sum_{\omega \in \Omega_n} S_{\sigma,\omega}^\dagger S_{\sigma,\omega} \succeq 0,$$
and define the *trapped subspace*
$$H_{\mathrm{trap},\sigma} := \bigcap_{k \ge 0} \bigcap_{\omega_1,\dots,\omega_k \in \Omega_n} \ker\!\big(D_\sigma S_{\sigma,\omega_k} \cdots S_{\sigma,\omega_1}\big) \subseteq \mathbb{C}^d.$$
(Here $k = 0$ imposes $D_\sigma u = 0$.) Set $V_\sigma := H_{\mathrm{trap},\sigma}^\perp \subseteq \mathbb{C}^d$, and let $P_\sigma : \mathbb{C}^d \to \mathbb{C}^d$ be the orthogonal projection onto $V_\sigma$.

**Lemma 1 (Trapping-subspace elimination and local contractivity).**
1. *For every $\sigma \in \tilde{\Sigma}$ and $u \in H_{\mathrm{trap},\sigma}$: $S_{\sigma,\omega} u \in H_{\mathrm{trap},\sigma}$ and $R_{\sigma,\omega} u = 0$ for all $\omega \in \Omega_n$, and $S_{\sigma,\omega} u = R_{\sigma,\omega} u = 0$ for all $\omega \in \Omega_a \cup \Omega_r$.*
2. *Define $\widetilde{S}_{\sigma,\omega} := P_\sigma S_{\sigma,\omega} P_\sigma$ and $\widetilde{R}_{\sigma,\sigma',\omega} := P_{\sigma'} R_{\sigma,\omega} P_\sigma$ (for $\omega \in \Omega_n$), and $\widetilde{S}_{\sigma,\omega} := S_{\sigma,\omega} P_\sigma$, $\widetilde{R}_{\sigma,\omega} := R_{\sigma,\omega} P_\sigma$ (for $\omega \in \Omega_a \cup \Omega_r$). Let $\widetilde{E}_\omega$ be the corresponding tape operators on $\mathbb{C}^N \otimes \mathbb{C}^d$ (with $\Pi := \bigoplus_{h=0}^{N-1} |h\rangle\langle h| \otimes P_{\tilde{w}_h}$). Then for all $\omega \in \Omega_n$ we have $\Pi E_\omega = \widetilde{E}_\omega$, for all $\omega \in \Omega_a \cup \Omega_r$ we have $E_\omega = \widetilde{E}_\omega$, and the density matrices $\widetilde{\rho}(t+1) = \sum_{\omega \in \Omega_n} \widetilde{E}_\omega \widetilde{\rho}(t) \widetilde{E}_\omega^\dagger$ with $\widetilde{\rho}(0) = \Pi \rho(0) \Pi$ satisfy $\widetilde{\rho}(t) = \Pi \rho(t) \Pi$ and*
   $$f_{\mathcal{M}}(w) = \sum_{t=0}^\infty \sum_{\omega \in \Omega_a} \operatorname{Tr}\!\big(\widetilde{E}_\omega \widetilde{\rho}(t) \widetilde{E}_\omega^\dagger\big).$$
3. *For each $\sigma \in \tilde{\Sigma}$, define the completely positive map $\Phi_\sigma(X) := \sum_{\omega \in \Omega_n} \widetilde{S}_{\sigma,\omega} X \widetilde{S}_{\sigma,\omega}^\dagger$ on $\mathbb{C}^{d \times d}$, with Hilbert–Schmidt adjoint $\Phi_\sigma^*(Y) = \sum_{\omega \in \Omega_n} \widetilde{S}_{\sigma,\omega}^\dagger Y \widetilde{S}_{\sigma,\omega}$. There exists a constant $\eta \in (0, 1]$ depending only on $\mathcal{M}$ such that for all $\sigma \in \tilde{\Sigma}$,*
   $$(\Phi_\sigma^*)^d(P_\sigma) \preceq (1 - \eta) P_\sigma. \tag{3}$$
4. *For every pair $\sigma_1, \sigma_2 \in \tilde{\Sigma}$, the superoperator $T^{(0,0)}_{\sigma_1,\sigma_2}(X) := \sum_{\omega \in \Omega_n} \widetilde{S}_{\sigma_1,\omega} X \widetilde{S}_{\sigma_2,\omega}^\dagger$ on $\mathbb{C}^{d \times d}$ has spectral radius strictly less than $1$ (in particular, $I_{d^2} - T^{(0,0)}_{\sigma_1,\sigma_2}$ is invertible).*
5. *There exists a constant $K < \infty$ depending only on $\mathcal{M}$ (independent of $w, h_1, h_2$) such that for every input $w \in \Sigma^*$ and all $h_1, h_2 \in \{0, \dots, N-1\}$, writing $\widetilde{\rho}_{h_1,h_2}(t) := \langle h_1 | \widetilde{\rho}(t) | h_2 \rangle \in \mathbb{C}^{d \times d}$,*
   $$\sum_{t=0}^\infty \|\widetilde{\rho}_{h_1,h_2}(t)\|_{\mathrm{tr}} \le K. \tag{4}$$

*Proof.*
(1) If $u \in H_{\mathrm{trap},\sigma}$ and $\omega \in \Omega_n$, then for all $k \ge 0$ and $\omega_1,\dots,\omega_k \in \Omega_n$, $D_\sigma S_{\sigma,\omega_k}\cdots S_{\sigma,\omega_1}(S_{\sigma,\omega} u) = 0$, so $S_{\sigma,\omega} u \in H_{\mathrm{trap},\sigma}$. Taking $k = 0$ gives $u^\dagger D_\sigma u = 0$. By (1), $D_\sigma \succeq \sum_{\omega \in \Omega_n} R_{\sigma,\omega}^\dagger R_{\sigma,\omega} + \sum_{\omega \in \Omega_a \cup \Omega_r} (S_{\sigma,\omega}^\dagger S_{\sigma,\omega} + R_{\sigma,\omega}^\dagger R_{\sigma,\omega})$, a sum of positive semidefinite matrices, so every term vanishes on $u$: $R_{\sigma,\omega} u = 0$ ($\omega \in \Omega_n$) and $S_{\sigma,\omega} u = R_{\sigma,\omega} u = 0$ ($\omega \in \Omega_a \cup \Omega_r$).

(2) By (1), the subspace $\mathcal{H}_{\mathrm{trap}} := \ker \Pi = \bigoplus_{h=0}^{N-1} |h\rangle \otimes H_{\mathrm{trap},\tilde{w}_h}$ satisfies $E_\omega(I - \Pi) = (I - \Pi) E_\omega(I - \Pi)$ for $\omega \in \Omega_n$ and $E_\omega(I - \Pi) = 0$ for $\omega \in \Omega_a \cup \Omega_r$. Multiplying on the left by $\Pi$ gives $\Pi E_\omega = \Pi E_\omega \Pi = \widetilde{E}_\omega$ ($\omega \in \Omega_n$), and for $\omega \in \Omega_a \cup \Omega_r$ we get $E_\omega = E_\omega \Pi = \widetilde{E}_\omega$. Induction gives $\widetilde{\rho}(t) = \Pi \rho(t) \Pi$, and hence $\operatorname{Tr}(E_\omega \rho(t) E_\omega^\dagger) = \operatorname{Tr}(\widetilde{E}_\omega \widetilde{\rho}(t) \widetilde{E}_\omega^\dagger)$ for all $\omega \in \Omega_a$ and $t \ge 0$. Also $\sum_{\omega \in \Omega_n} \widetilde{E}_\omega^\dagger \widetilde{E}_\omega = \sum_{\omega \in \Omega_n} \Pi E_\omega^\dagger \Pi E_\omega \Pi \preceq \Pi \preceq I$.

(3) If $V_\sigma = \{0\}$ then $P_\sigma = 0$ and (3) holds for any $\eta \in (0, 1]$. Assume $V_\sigma \neq \{0\}$. For every $v \in V_\sigma$, $\sum_{\omega \in \Omega_n} \|\widetilde{S}_{\sigma,\omega} v\|_2^2 \le \sum_{\omega \in \Omega_n} \|S_{\sigma,\omega} v\|_2^2 = \|v\|_2^2 - v^\dagger D_\sigma v \le \|v\|_2^2$. Iterating $d$ times yields
$$u^\dagger (\Phi_\sigma^*)^d(P_\sigma) u = \sum_{\omega_1,\dots,\omega_d \in \Omega_n} \|\widetilde{S}_{\sigma,\omega_d}\cdots \widetilde{S}_{\sigma,\omega_1} u\|_2^2 \le \|u\|_2^2 \qquad (\forall u \in V_\sigma).$$
Suppose equality holds for some unit vector $u \in V_\sigma$. Since no step can lose norm either by projecting via $P_\sigma$ or via $D_\sigma$, induction on $\ell = 0, 1, \dots, d-1$ shows that for every word $\omega_1\cdots\omega_\ell \in \Omega_n^\ell$, setting $v_{\omega_1\cdots\omega_\ell} := \widetilde{S}_{\sigma,\omega_\ell}\cdots \widetilde{S}_{\sigma,\omega_1} u$, we have $v_{\omega_1\cdots\omega_\ell} = S_{\sigma,\omega_\ell}\cdots S_{\sigma,\omega_1} u$, $S_{\sigma,\omega} v_{\omega_1\cdots\omega_\ell} \in V_\sigma$ for all $\omega \in \Omega_n$, and $D_\sigma v_{\omega_1\cdots\omega_\ell} = 0$ (because $v^\dagger D_\sigma v = 0$ and $D_\sigma \succeq 0$). Define $W_\ell := \operatorname{span}\{S_{\sigma,\omega_r}\cdots S_{\sigma,\omega_1} u : 0 \le r \le \ell\} \subseteq \mathbb{C}^d$ for $0 \le \ell \le d$. Then $W_0 \subseteq W_1 \subseteq \cdots \subseteq W_d$ and $\dim W_0 = 1$, $\dim W_d \le d$, so there exists $\ell \in \{0, \dots, d-1\}$ with $W_{\ell+1} = W_\ell$. Thus $W_\ell$ is invariant under all $S_{\sigma,\omega}$ ($\omega \in \Omega_n$) and satisfies $W_\ell \subseteq \ker D_\sigma$. Hence $u \in W_\ell \subseteq H_{\mathrm{trap},\sigma}$, contradicting $0 \neq u \in V_\sigma = H_{\mathrm{trap},\sigma}^\perp$. By compactness of the unit sphere in $V_\sigma$ and finiteness of $\tilde{\Sigma}$, there exists $\eta \in (0, 1]$ such that $(\Phi_\sigma^*)^d(P_\sigma) \preceq (1 - \eta) P_\sigma$ for all $\sigma \in \tilde{\Sigma}$.

(4) For any $X \in \mathbb{C}^{d \times d}$, $T^{(0,0)}_{\sigma_1,\sigma_2}(X) = T^{(0,0)}_{\sigma_1,\sigma_2}(P_{\sigma_1} X P_{\sigma_2})$ and takes values in $P_{\sigma_1}\mathbb{C}^{d \times d} P_{\sigma_2}$. Consider the Hilbert–Schmidt adjoint $(T^{(0,0)}_{\sigma_1,\sigma_2})^*(Y) = \sum_{\omega \in \Omega_n} \widetilde{S}_{\sigma_1,\omega}^\dagger Y \widetilde{S}_{\sigma_2,\omega}$, which likewise vanishes outside $P_{\sigma_1}\mathbb{C}^{d \times d} P_{\sigma_2}$. For any word $x = \omega_1\cdots\omega_d \in \Omega_n^d$, write $\widetilde{S}_{\sigma, x} := \widetilde{S}_{\sigma,\omega_d}\cdots \widetilde{S}_{\sigma,\omega_1}$. Then for any $Y \in \mathbb{C}^{d \times d}$ and any unit vectors $u_1 \in V_{\sigma_1}$, $u_2 \in V_{\sigma_2}$, Cauchy–Schwarz and (3) give
$$\begin{aligned}
\big|u_1^\dagger \big((T^{(0,0)}_{\sigma_1,\sigma_2})^*\big)^d(Y) u_2\big|
&= \left|\sum_{x \in \Omega_n^d} (\widetilde{S}_{\sigma_1,x} u_1)^\dagger Y (\widetilde{S}_{\sigma_2,x} u_2)\right| \\
&\le \|Y\|_{\mathrm{op}} \sqrt{\sum_{x \in \Omega_n^d} \|\widetilde{S}_{\sigma_1,x} u_1\|_2^2} \sqrt{\sum_{x \in \Omega_n^d} \|\widetilde{S}_{\sigma_2,x} u_2\|_2^2} \\
&= \|Y\|_{\mathrm{op}} \sqrt{u_1^\dagger (\Phi_{\sigma_1}^*)^d(P_{\sigma_1}) u_1} \sqrt{u_2^\dagger (\Phi_{\sigma_2}^*)^d(P_{\sigma_2}) u_2}
\le (1 - \eta) \|Y\|_{\mathrm{op}}.
\end{aligned}$$
Taking the supremum over unit vectors gives $\big\|\big((T^{(0,0)}_{\sigma_1,\sigma_2})^*\big)^d(Y)\big\|_{\mathrm{op}} \le (1-\eta)\|Y\|_{\mathrm{op}}$ (trivially $0$ if $V_{\sigma_1} = \{0\}$ or $V_{\sigma_2} = \{0\}$). Hence $\rho(T^{(0,0)}_{\sigma_1,\sigma_2}) = \rho((T^{(0,0)}_{\sigma_1,\sigma_2})^*) \le (1-\eta)^{1/d} < 1$.

(5) Let $P_h := |h\rangle\langle h| \otimes I_d$, $P_{\le h-1} := \sum_{j=0}^{h-1} P_j$, $P_{\ge h} := \sum_{j=h}^{N-1} P_j$, and write $s_h(t) := \operatorname{Tr}(P_h \widetilde{\rho}(t)) = \operatorname{Tr}(\widetilde{\rho}_{h,h}(t))$ and $Q_{h}(t) := \operatorname{Tr}(P_{\le h-1} \widetilde{\rho}(t))$ (with $Q_0(t) := 0$). Because every $\widetilde{E}_\omega$ moves the head by $0$ or $+1$, for every word $x = \omega_1\cdots\omega_d \in \Omega_n^d$ (writing $\widetilde{E}_x := \widetilde{E}_{\omega_d}\cdots \widetilde{E}_{\omega_1}$), we have $P_{\le h-1}\widetilde{E}_x = P_{\le h-1}\widetilde{E}_x P_{\le h-1}$ and $P_h \widetilde{E}_x = P_h \widetilde{E}_x P_h + P_h \widetilde{E}_x P_{\le h-1}$. Also $\sum_{x \in \Omega_n^d} \widetilde{E}_x^\dagger \widetilde{E}_x \preceq I$ by induction on $d$. Hence
$$\begin{aligned}
Q_h(t) - Q_h(t+d)
&= \operatorname{Tr}\!\left(P_{\le h-1}\Big(I - \sum_{x \in \Omega_n^d} \widetilde{E}_x^\dagger P_{\le h-1} \widetilde{E}_x\Big) P_{\le h-1} \widetilde{\rho}(t)\right) \\
&\ge \operatorname{Tr}\!\left(P_{\le h-1}\Big(\sum_{x \in \Omega_n^d} \widetilde{E}_x^\dagger P_{\ge h} \widetilde{E}_x\Big) P_{\le h-1} \widetilde{\rho}(t)\right) \\
&\ge \sum_{x \in \Omega_n^d} \operatorname{Tr}\!\big(P_h \widetilde{E}_x P_{\le h-1} \widetilde{\rho}(t) P_{\le h-1} \widetilde{E}_x^\dagger P_h\big).
\end{aligned}$$
Meanwhile, $P_h \widetilde{E}_x P_h = |h\rangle\langle h| \otimes \widetilde{S}_{\tilde{w}_h, x}$, so by (3),
$$\sum_{x \in \Omega_n^d} \operatorname{Tr}\!\big(P_h \widetilde{E}_x P_h \widetilde{\rho}(t) P_h \widetilde{E}_x^\dagger P_h\big) = \operatorname{Tr}\!\big((\Phi_{\tilde{w}_h}^*)^d(P_{\tilde{w}_h}) \widetilde{\rho}_{h,h}(t)\big) \le (1 - \eta) s_h(t).$$
For any $\delta > 0$ and matrices $A, B$, $(\sqrt{\delta} A - \delta^{-1/2} B)(\sqrt{\delta} A - \delta^{-1/2} B)^\dagger \succeq 0$ gives $(A + B)(A + B)^\dagger \preceq (1 + \delta) AA^\dagger + (1 + \delta^{-1}) BB^\dagger$. Applying this to $A = P_h \widetilde{E}_x P_h \widetilde{\rho}(t)^{1/2}$ and $B = P_h \widetilde{E}_x P_{\le h-1} \widetilde{\rho}(t)^{1/2}$, taking trace, and summing over $x \in \Omega_n^d$:
$$s_h(t+d) \le (1 + \delta)(1 - \eta) s_h(t) + (1 + \delta^{-1})\big(Q_h(t) - Q_h(t+d)\big).$$
If $\eta = 1$, letting $\delta \to \infty$ gives $s_h(t+d) \le Q_h(t) - Q_h(t+d)$ directly, so summing over $t = 0, \dots, T$ yields $\sum_{t=0}^T s_h(t) \le \sum_{t=0}^{d-1} s_h(t) + \sum_{t=0}^{d-1} Q_h(t) \le 2d$. If $\eta \in (0, 1)$, choose $\delta := \frac{\eta}{2(1-\eta)}$, so $(1+\delta)(1-\eta) = 1 - \frac{\eta}{2}$ and $1 + \delta^{-1} = \frac{2-\eta}{\eta}$. Summing over $t = 0, \dots, T$ and using $\sum_{t=0}^{d-1} s_h(t) \le d$ and $\sum_{t=0}^T (Q_h(t) - Q_h(t+d)) \le \sum_{t=0}^{d-1} Q_h(t) \le d$ gives
$$\frac{\eta}{2} \sum_{t=0}^T s_h(t) \le d + \frac{2-\eta}{\eta} d = \frac{2d}{\eta} \implies \sum_{t=0}^T s_h(t) \le \frac{4d}{\eta^2}.$$
Setting $K := \frac{4d}{\eta^2} \ge 2d$, we get $\sum_{t=0}^\infty s_h(t) \le K$ for all $h$. Finally, writing $\widetilde{\rho}(t) = \sum_\ell p_\ell |\psi_\ell\rangle\langle \psi_\ell|$ with $|\psi_\ell\rangle = \sum_h |h\rangle \otimes |u_{\ell,h}\rangle$, the triangle inequality and Cauchy–Schwarz give $\|\widetilde{\rho}_{h_1,h_2}(t)\|_{\mathrm{tr}} \le \sum_\ell p_\ell \|u_{\ell,h_1}\|_2 \|u_{\ell,h_2}\|_2 \le \sqrt{s_{h_1}(t) s_{h_2}(t)}$, and summing over $t \ge 0$ with Cauchy–Schwarz again yields $\sum_{t=0}^\infty \|\widetilde{\rho}_{h_1,h_2}(t)\|_{\mathrm{tr}} \le K$. $\square$

---

### Step 2: 2D Causal Transfer System on $\cent a^p b a^m \dollar$

Use the standard row-stacking vectorization $\mathrm{vec} : \mathbb{C}^{d \times d} \to \mathbb{C}^{d^2}$ ($\mathrm{vec}(X)_{(i,j)} = X_{ij}$), which satisfies $\mathrm{vec}(AXB^\dagger) = (A \otimes B^*)\mathrm{vec}(X)$. For source-target pairs $(\sigma_1, \sigma_1'), (\sigma_2, \sigma_2') \in \tilde{\Sigma}^2$ and moves $d_1, d_2 \in \{0, 1\}$, set $\widetilde{E}^0_{\sigma,\sigma,\omega} := \widetilde{S}_{\sigma,\omega}$ and $\widetilde{E}^1_{\sigma,\sigma',\omega} := \widetilde{R}_{\sigma,\sigma',\omega}$, and define the $d^2 \times d^2$ matrix
$$T^{(d_1, d_2)}_{(\sigma_1,\sigma_1'),\,(\sigma_2,\sigma_2')} := \sum_{\omega \in \Omega_n} \widetilde{E}^{d_1}_{\sigma_1,\sigma_1',\omega} \otimes \big(\widetilde{E}^{d_2}_{\sigma_2,\sigma_2',\omega}\big)^*.$$
(For $d_1 = d_2 = 0$, this is the matrix of $T^{(0,0)}_{\sigma_1,\sigma_2}$ from Lemma 1(4), so $I - T^{(0,0)}_{(\sigma_1,\sigma_1),(\sigma_2,\sigma_2)}$ is invertible for all $\sigma_1, \sigma_2 \in \tilde{\Sigma}$.)

For acceptance probabilities, define the $\mathbb{C}$-linear functionals $\ell_{\sigma_1,\sigma_2}, \ell^{\mathrm{cr}}_{\sigma_1,\sigma_2} : \mathbb{C}^{d^2} \to \mathbb{C}$ by
$$\ell_{\sigma_1,\sigma_2}(\mathrm{vec}(X)) := \sum_{\omega \in \Omega_a} \operatorname{Tr}\!\big(\widetilde{S}_{\sigma_1,\omega} X \widetilde{S}_{\sigma_2,\omega}^\dagger + \widetilde{R}_{\sigma_1,\omega} X \widetilde{R}_{\sigma_2,\omega}^\dagger\big),$$
$$\ell^{\mathrm{cr}}_{\sigma_1,\sigma_2}(\mathrm{vec}(X)) := \sum_{\omega \in \Omega_a} \operatorname{Tr}\!\big(\widetilde{R}_{\sigma_1,\omega} X \widetilde{S}_{\sigma_2,\omega}^\dagger\big).$$
Since a halting move from $(h_1, h_2)$ with displacements $(d_1, d_2) \in \{0, 1\}^2$ lands on the diagonal iff $h_1 + d_1 = h_2 + d_2$, and $\widetilde{\rho}_{h+1,h}(t) = \widetilde{\rho}_{h,h+1}(t)^\dagger$, equation (2) expands exactly on $\tilde{w}$ of length $N$ as
$$f_{\mathcal{M}}(w) = \sum_{h=0}^{N-1} \ell_{\tilde{w}_h,\tilde{w}_h}(v_{p,m}(h, h)) + \sum_{h=0}^{N-2} 2\operatorname{Re}\,\ell^{\mathrm{cr}}_{\tilde{w}_h,\tilde{w}_{h+1}}(v_{p,m}(h, h+1)), \tag{5}$$
where, for $w = a^p b a^m$ ($p \ge 1$, $m \ge 0$, $N = p + m + 3$), we define
$$v_{p,m}(h_1, h_2) := \sum_{t=0}^\infty \mathrm{vec}(\widetilde{\rho}_{h_1,h_2}(t)) \in \mathbb{C}^{d^2} \qquad (0 \le h_1, h_2 \le p+m+2).$$
By Lemma 1(5), this series converges absolutely and $\|v_{p,m}(h_1, h_2)\|_2 \le K$ uniformly in $p, m, h_1, h_2$. (Note: $\|\mathrm{vec}(X)\|_2 = \|X\|_F \le \|X\|_{\mathrm{tr}}$.) Summing the one-step evolution equation over $t = 0, 1, 2, \dots$ yields the exact linear system:
$$\big(I - T^{(0,0)}_{(\tilde{w}_{h_1},\tilde{w}_{h_1}),(\tilde{w}_{h_2},\tilde{w}_{h_2})}\big) v_{p,m}(h_1, h_2) = \delta_{h_1,0}\delta_{h_2,0}\, v_{\mathrm{init}} + \sum_{\substack{(d_1,d_2) \in \{0,1\}^2 \setminus \{(0,0)\} \\ h_1 - d_1 \ge 0,\; h_2 - d_2 \ge 0}} T^{(d_1,d_2)}_{(\tilde{w}_{h_1-d_1},\tilde{w}_{h_1}),(\tilde{w}_{h_2-d_2},\tilde{w}_{h_2})} v_{p,m}(h_1 - d_1, h_2 - d_2), \tag{6}$$
where $v_{\mathrm{init}} := \mathrm{vec}(P_{\cent}|q_1'\rangle\langle q_1'|P_{\cent})$ and $\widetilde{R}_{\dollar,\cdot,\omega} = 0$ for $\omega \in \Omega_n$.

Fix $p \ge 1$. On $\tilde{w} = \cent a^p b a^m \dollar$, we have $\tilde{w}_0 = \cent$, $\tilde{w}_1 = \dots = \tilde{w}_p = a$, $\tilde{w}_{p+1} = b$, $\tilde{w}_{p+2} = \dots = \tilde{w}_{p+m+1} = a$, and $\tilde{w}_{p+m+2} = \dollar$. Because (6) is strictly causal in $(h_1, h_2)$ and every $I - T^{(0,0)}$ is invertible, for all $0 \le h_1, h_2 \le p + m + 1$ the vector $v_{p,m}(h_1, h_2)$ never depends on $m$ (nor on $\dollar$); we therefore denote it by $v_p(h_1, h_2)$, defined for all $h_1, h_2 \in \mathbb{Z}_{\ge 0}$ via the infinite tape $\sigma_p(0)=\cent$, $\sigma_p(1)=\dots=\sigma_p(p)=a$, $\sigma_p(p+1)=b$, $\sigma_p(h)=a$ for all $h \ge p+2$. Moreover, $\|v_p(h_1, h_2)\|_2 \le K$ for all $h_1, h_2 \ge 0$ (since for any $h_1, h_2$, take any $m \ge \max(h_1, h_2)$).

Introduce the following fixed (i.e., **$p$-independent**) matrix polynomials and determinants:
$$\begin{aligned}
Q(x, y) &:= I - T^{(0,0)}_{(a,a),(a,a)} - x T^{(1,0)}_{(a,a),(a,a)} - y T^{(0,1)}_{(a,a),(a,a)} - xy T^{(1,1)}_{(a,a),(a,a)}, & q_0(x, y) &:= \det Q(x, y), \\
Q_{1,\sigma}(x) &:= I - T^{(0,0)}_{(a,a),(\sigma,\sigma)} - x T^{(1,0)}_{(a,a),(\sigma,\sigma)}, & q_1(x) &:= \prod_{\sigma \in \{\cent,a,b\}} \det Q_{1,\sigma}(x), \\
Q_{2,\sigma}(y) &:= I - T^{(0,0)}_{(\sigma,\sigma),(a,a)} - y T^{(0,1)}_{(\sigma,\sigma),(a,a)}, & q_2(y) &:= \prod_{\sigma \in \{\cent,a,b\}} \det Q_{2,\sigma}(y), \\
Q_3(y) &:= I - T^{(0,0)}_{(\dollar,\dollar),(a,a)} - y T^{(0,1)}_{(\dollar,\dollar),(a,a)}, & q_3(y) &:= \det Q_3(y).
\end{aligned}$$
Since every $I - T^{(0,0)}$ is invertible, all four determinants are nonzero at $(0, 0)$. Choose $\varepsilon \in (0, 1)$ small enough (depending only on $\mathcal{M}$) that $Q(x, y)$, $Q_{1,\sigma}(x)$, $Q_{2,\sigma}(y)$, and $Q_3(y)$ are all invertible for $|x| \le \varepsilon$, $|y| \le \varepsilon$, and furthermore $\varepsilon \big\|(I - T^{(0,0)}_{(\dollar,\dollar),(a,a)})^{-1} T^{(0,1)}_{(\dollar,\dollar),(a,a)}\big\|_{\mathrm{op}} \le \frac{1}{2}$.

Define the generating functions (for $i, j, m \ge 2$):
- **Left boundary strips** ($0 \le h_2 \le p+2$): $B_{p,h_2}(x) := \sum_{i=2}^\infty v_p(p+1+i, h_2) x^i$, converging absolutely on $|x| < 1$. From (6), since $\sigma_p(p+1+i) = \sigma_p(p+i) = a$ for all $i \ge 2$:
  - $Q_{1,\cent}(x) B_{p,0}(x) = x^2 T^{(1,0)}_{(a,a),(\cent,\cent)} v_p(p+2, 0)$;
  - for $1 \le h_2 \le p+2$:
    $$Q_{1,\sigma_p(h_2)}(x) B_{p,h_2}(x) = x^2 T^{(1,0)}_{(a,a),(\sigma_p(h_2),\sigma_p(h_2))} v_p(p+2, h_2) + \big(T^{(0,1)}_{(a,a),(\sigma_p(h_2-1),\sigma_p(h_2))} + x T^{(1,1)}_{(a,a),(\sigma_p(h_2-1),\sigma_p(h_2))}\big) B_{p,h_2-1}(x) + x^2 T^{(1,1)}_{(a,a),(\sigma_p(h_2-1),\sigma_p(h_2))} v_p(p+2, h_2-1).$$
  By induction on $h_2 = 0, \dots, p+2$ and Cramer's rule, every $B_{p,h_2}(x)$ (in particular $D_p^{(2)}(x) := B_{p,p+2}(x)$) is a vector of rational functions in $\mathbb{C}(x)$ whose denominator divides $q_1(x)^{m_1}$ for some integer $m_1$ (at most $p+3$).

- **Bottom boundary strip**: $D_p^{(1)}(y) := \sum_{j=2}^\infty v_p(p+2, p+1+j) y^j = \sum_{j=2}^\infty \tau(v_p(p+1+j, p+2)) y^j$, where $\tau(\mathrm{vec}(X)) := \mathrm{vec}(X^\dagger)$ is conjugate-linear. Since $Q_{2,\sigma}(y)$ is conjugate-similar to $Q_{1,\sigma}(\overline{y})$ (via $\tau$), every entry of $D_p^{(1)}(y)$ is a rational function in $\mathbb{C}(y)$ whose denominator divides $q_2(y)^{m_2}$ (with $m_2 \le p+3$).

- **Interior $(a, a)$ quadrant**: $F_p(x, y) := \sum_{i=2}^\infty \sum_{j=2}^\infty v_p(p+1+i, p+1+j) x^i y^j$, converging absolutely on $\{|x| < 1, |y| < 1\}$. Since $\sigma_p(p+1+i) = \sigma_p(p+i) = \sigma_p(p+1+j) = \sigma_p(p+j) = a$ for all $i, j \ge 2$, multiplying (6) by $x^i y^j$ and summing over $i, j \ge 2$ yields
  $$Q(x, y) F_p(x, y) = x^2\big(T^{(1,0)}_{(a,a),(a,a)} + y T^{(1,1)}_{(a,a),(a,a)}\big) D_p^{(1)}(y) + y^2\big(T^{(0,1)}_{(a,a),(a,a)} + x T^{(1,1)}_{(a,a),(a,a)}\big) D_p^{(2)}(x) + x^2 y^2 T^{(1,1)}_{(a,a),(a,a)} v_p(p+2, p+2). \tag{7}$$
  Hence, by Cramer's rule, every entry of $F_p(x, y)$ is a rational function in $\mathbb{C}(x, y)$ whose denominator divides $q_0(x, y) q_1(x)^{m_1} q_2(y)^{m_2}$.

- **Right-endmarker $(\dollar, \cdot)$ strip**: For each $m \ge 2$, define $u_p(m, h_2) \in \mathbb{C}^{d^2}$ for all $h_2 \ge 0$ by the causal recurrence:
  $$\begin{aligned}
  \big(I - T^{(0,0)}_{(\dollar,\dollar),(\cent,\cent)}\big) u_p(m, 0) &= T^{(1,0)}_{(a,\dollar),(\cent,\cent)} v_p(p+1+m, 0), \\
  \big(I - T^{(0,0)}_{(\dollar,\dollar),(\sigma_p(h_2),\sigma_p(h_2))}\big) u_p(m, h_2) &= T^{(0,1)}_{(\dollar,\dollar),(\sigma_p(h_2-1),\sigma_p(h_2))} u_p(m, h_2-1) \\
  &\quad + T^{(1,0)}_{(a,\dollar),(\sigma_p(h_2),\sigma_p(h_2))} v_p(p+1+m, h_2) \\
  &\quad + T^{(1,1)}_{(a,\dollar),(\sigma_p(h_2-1),\sigma_p(h_2))} v_p(p+1+m, h_2-1) \qquad (h_2 \ge 1).
  \end{aligned}$$
  Comparing with (6), induction on $h_2 = 0, \dots, p+m+1$ gives $u_p(m, h_2) = v_{p,m}(p+m+2, h_2)$ for all $0 \le h_2 \le p+m+1$; in particular, $u_p(m, p+1+m) = v_{p,m}(p+m+2, p+m+1)$ and $\tau(u_p(m, p+1+m)) = v_{p,m}(p+m+1, p+m+2)$.
  Set $U_{p,h_2}(x) := \sum_{m=2}^\infty u_p(m, h_2) x^m$ (for $0 \le h_2 \le p+2$) and $U_p(x, y) := \sum_{m=2}^\infty \sum_{j=2}^\infty u_p(m, p+1+j) x^m y^j$.
  Because $\|v_p(h_1, h_2)\|_2 \le K$ uniformly, induction on $h_2 = 0, \dots, p+2$ gives $\|u_p(m, h_2)\|_2 \le C_p$ uniformly in $m$, so each $U_{p,h_2}(x)$ converges absolutely on $|x| < 1$ and is a rational vector whose denominator divides $q_1(x)^{m_1}$.
  For $U_p(x, y)$, let $M := (I - T^{(0,0)}_{(\dollar,\dollar),(a,a)})^{-1}$, and for each integer $J \ge 2$ consider the finite partial sum $r_{m,J} := \sum_{j=2}^J \|u_p(m, p+1+j)\|_2 \varepsilon^j < \infty$. Multiplying the norm bound of the recurrence for $h_2 = p + 1 + j$ by $\varepsilon^j$ and summing over $j = 2, \dots, J$, using $\varepsilon \|M T^{(0,1)}_{(\dollar,\dollar),(a,a)}\|_{\mathrm{op}} \le \frac{1}{2}$, $\|u_p(m, p+2)\|_2 \le C_p$, and $\|v_p(\cdot,\cdot)\|_2 \le K$, we obtain
  $$r_{m,J} \le \frac{1}{2}\big(C_p \varepsilon + r_{m,J}\big) + \big(\|M T^{(1,0)}_{(a,\dollar),(a,a)}\|_{\mathrm{op}} + \|M T^{(1,1)}_{(a,\dollar),(a,a)}\|_{\mathrm{op}}\big) \frac{K \varepsilon^2}{1 - \varepsilon}.$$
  Setting $C'_p := \frac{1}{2} C_p + \big(\|M T^{(1,0)}_{(a,\dollar),(a,a)}\|_{\mathrm{op}} + \|M T^{(1,1)}_{(a,\dollar),(a,a)}\|_{\mathrm{op}}\big) \frac{K}{1 - \varepsilon}$ (independent of $m$ and $J$), subtracting $\frac{1}{2} r_{m,J} < \infty$ yields $r_{m,J} \le 2 C'_p \varepsilon$ for all $m, J \ge 2$, and letting $J \to \infty$ gives $\sum_{j=2}^\infty \|u_p(m, p+1+j)\|_2 \varepsilon^j \le 2 C'_p \varepsilon$ uniformly in $m$. Hence $U_p(x, y)$ converges absolutely on $\{|x| < 1,\; |y| \le \varepsilon\}$ (which in particular contains $\{|x| \le \varepsilon,\; |y| \le \varepsilon\}$, justifying uniform convergence of $U_p(x, w/x)$ on $|x| = \varepsilon$ for $|w| < \varepsilon^2$) and satisfies
  $$Q_3(y) U_p(x, y) = y^2 T^{(0,1)}_{(\dollar,\dollar),(a,a)} U_{p,p+2}(x) + \big(T^{(1,0)}_{(a,\dollar),(a,a)} + y T^{(1,1)}_{(a,\dollar),(a,a)}\big) F_p(x, y) + y^2 T^{(1,1)}_{(a,\dollar),(a,a)} D_p^{(2)}(x). \tag{8}$$
  Hence every entry of $U_p(x, y)$ is a rational function in $\mathbb{C}(x, y)$ whose denominator divides $q_0(x, y) q_1(x)^{m_1} q_2(y)^{m_2} q_3(y)$.

- **Corner $(\dollar, \dollar)$**: For $m \ge 2$, (6) gives
  $$\big(I - T^{(0,0)}_{(\dollar,\dollar),(\dollar,\dollar)}\big) v_{p,m}(p+m+2, p+m+2) = T^{(1,0)}_{(a,\dollar),(\dollar,\dollar)} \tau(u_p(m, p+1+m)) + T^{(0,1)}_{(\dollar,\dollar),(a,\dollar)} u_p(m, p+1+m) + T^{(1,1)}_{(a,\dollar),(a,\dollar)} v_p(p+1+m, p+1+m). \tag{9}$$

Now substitute (5) and (9) into $G_p(w) = g_p(0) + g_p(1) w + \sum_{m=2}^\infty (f_{\mathcal{M}}(a^p b a^m) - \lambda) w^m$. For $m \ge 2$, separating the $m$-independent prefix $0 \le h \le p+2$ (and cross-terms $0 \le h \le p+2$), the interior sums $\sum_{i=2}^m \ell_{a,a}(v_p(p+1+i, p+1+i))$ and $\sum_{i=2}^{m-1} 2\operatorname{Re}\ell^{\mathrm{cr}}_{a,a}(v_p(p+1+i, p+2+i))$, the corner term $(p+m+2, p+m+2)$, and the final cross-term $(p+m+1, p+m+2)$ gives, for $|w| < \varepsilon^2$:
$$G_p(w) = \mathrm{Poly}_p(w) + \frac{\kappa_p w^2}{1 - w} + \frac{1}{1 - w}\Big(I_p^{(1)}(w) + I_p^{(2)}(w) + \overline{I_p^{(2)}(\overline{w})}\Big) + I_p^{(3)}(w) + I_p^{(4)}(w) + \overline{I_p^{(4)}(\overline{w})}, \tag{10}$$
where $\mathrm{Poly}_p(w) \in \mathbb{R}[w]$ has degree $\le 1$, $\kappa_p \in \mathbb{R}$, and each $I_p^{(r)}(w)$ ($r = 1, 2, 3, 4$) is a contour integral of the form
$$I_p^{(r)}(w) = \frac{1}{2\pi i} \oint_{|x| = \varepsilon} \frac{A_p^{(r)}(x, w)}{B_p^{(r)}(x, w)}\, dx$$
coming from the diagonal extractions (converging uniformly on $|x| = \varepsilon$ for $|w| < \varepsilon^2$):
- $\operatorname{diag}(F_p)(w) = \frac{1}{2\pi i}\oint_{|x|=\varepsilon} F_p(x, w/x)\frac{dx}{x} = \sum_{m=2}^\infty v_p(p+1+m, p+1+m) w^m$ (giving $I_p^{(1)}$ from $\frac{1}{1-w}\ell_{a,a}$ and $I_p^{(3)}$ from the $v_p(p+1+m, p+1+m)$ term in (9)),
- $\frac{1}{2\pi i}\oint_{|x|=\varepsilon} x F_p(x, w/x)\frac{dx}{x} = \sum_{i=2}^\infty v_p(p+1+i, p+2+i) w^{i+1}$ (so multiplying by $\frac{1}{1-w}$ yields $\sum_{m=3}^\infty \big(\sum_{i=2}^{m-1} v_p(p+1+i, p+2+i)\big) w^m$, giving $I_p^{(2)}$ and $\overline{I_p^{(2)}(\overline{w})}$),
- $\operatorname{diag}(U_p)(w) = \frac{1}{2\pi i}\oint_{|x|=\varepsilon} U_p(x, w/x)\frac{dx}{x} = \sum_{m=2}^\infty u_p(m, p+1+m) w^m$ (giving $I_p^{(4)}$ and, using $\ell(\tau(u)) = \overline{\ell^\tau(u)}$ for the $\mathbb{C}$-linear functional $\ell^\tau(u) := \overline{\ell(\tau(u))}$, $\overline{I_p^{(4)}(\overline{w})}$ for the $\tau(u_p(m, p+1+m))$ terms in (9) and the cross-term at $(p+m+1, p+m+2)$).

---

### Step 3: Algebraicity and a $p$-Independent Finite Singularity Set $S$

Define the four polynomials in $\mathbb{C}[x, w]$ (depending **only on $\mathcal{M}$**, completely independent of $p$):
$$P_0(x, w) := x^{d^2} q_0(x, w/x), \quad P_1(x) := q_1(x), \quad P_2(x, w) := x^{3d^2} q_2(w/x), \quad P_3(x, w) := x^{d^2} q_3(w/x).$$
Each $P_j$ is nonzero (at $w = 0$, $P_0(x, 0) = x^{d^2}\det Q_{1,a}(x)$, $P_1(0) = q_1(0) \neq 0$, $P_2(x, 0) = x^{3d^2} q_2(0) \neq 0$, $P_3(x, 0) = x^{d^2} q_3(0) \neq 0$). Factor out the content in $\mathbb{C}[w]$ of each: $P_j(x, w) = c_j(w) \widetilde{P}_j(x, w)$, where $c_j(w) \in \mathbb{C}[w] \setminus \{0\}$ and $\widetilde{P}_j(x, w)$ is primitive as a polynomial in $x$ over $\mathbb{C}[w]$. Let $E(x, w) \in \mathbb{C}[x, w]$ be the squarefree part of $x \cdot \widetilde{P}_0(x, w) \widetilde{P}_1(x) \widetilde{P}_2(x, w) \widetilde{P}_3(x, w)$ (primitive in $x$, with irreducible factorization $E = E_1 \cdots E_t$ where each $E_\ell \in \mathbb{C}[x, w]$ has $\deg_x E_\ell \ge 1$). Note $D := \deg_x E \ge 1$ since $x \mid E$.

Define the finite set $S_0 \subset \mathbb{C}$ (completely **independent of $p$**) to be the union of:
1. $\{0, 1\}$,
2. all roots of $c_0(w) c_1(w) c_2(w) c_3(w)$,
3. all roots of the leading $x$-coefficient $\mathrm{lc}_x(E(x, w)) \in \mathbb{C}[w]$, and
4. all roots of the discriminant $\mathrm{disc}_x(E(x, w)) \in \mathbb{C}[w]$ (which is not identically zero because $E$ is squarefree over $\mathbb{C}(w)$).

Set $S := S_0 \cup \overline{S_0}$ (finite, closed under complex conjugation, containing $\{0, 1\}$, and **independent of $p$**).

**Lemma 2.** *For every $p \ge 1$, the function $G_p(w)$ is algebraic over $\mathbb{C}(w)$ and admits analytic continuation along every path in $\mathbb{C} \setminus S$.*

*Proof.* By (10), it suffices to prove this for each integral $I(w) = I_p^{(r)}(w) = \frac{1}{2\pi i} \oint_{|x|=\varepsilon} \frac{A(x, w)}{B(x, w)}\, dx$, since $\mathbb{C}(w)$-algebraic functions form a field, $\frac{\kappa_p}{1-w}$ has its only pole at $1 \in S$, and $\overline{I(\overline{w})}$ is algebraic with continuation along every path in $\mathbb{C} \setminus \overline{S_0} \supseteq \mathbb{C} \setminus S$.

By construction of the rational expressions (7)–(8), clearing powers of $x$ expresses $A(x, w), B(x, w) \in \mathbb{C}[x, w]$ with $B(x, w)$ dividing a product of powers of $x, P_0, P_1, P_2, P_3$. Thus $B(x, w) = c_p(w) \prod_{\ell=1}^t E_\ell(x, w)^{e_\ell}$ for some integers $e_\ell \ge 0$ and $c_p(w) \in \mathbb{C}[w]$ all of whose roots lie in $S_0$.

Choose $r_0 \in (0, \varepsilon^2)$ such that $\{0 < |w| < r_0\} \cap S_0 = \emptyset$, and fix $w_0$ with $0 < |w_0| < r_0$. For every $w \in \mathbb{C} \setminus S_0$, since $\mathrm{lc}_x(E)(w) \neq 0$ and $\mathrm{disc}_x(E)(w) \neq 0$, the polynomial $x \mapsto E(x, w)$ has exactly $D$ distinct finite simple roots $\alpha_1(w), \dots, \alpha_D(w) \in \mathbb{C}$, varying holomorphically along every path in $\mathbb{C} \setminus S_0$ by the implicit function theorem. For $|w| < r_0$ and $|x| = \varepsilon$, we have $|w/x| < \varepsilon$, so by our choice of $\varepsilon$ none of $x, P_0, P_1, P_2, P_3$ vanishes on $|x| = \varepsilon$. Let $J \subseteq \{1, \dots, D\}$ index the roots $\alpha_i(w_0)$ lying inside $|x| < \varepsilon$. By the Cauchy residue theorem, for all $w$ in a small neighborhood of $w_0$,
$$I(w) = \sum_{i \in J} \operatorname{Res}_{x = \alpha_i(w)}\!\left(\frac{A(x, w)}{B(x, w)}\right).$$
For each irreducible factor $E_\ell$ and root $\alpha$ of $E_\ell(x, w) = 0$ with $e_\ell \ge 1$, writing $B(x, w) = (x - \alpha)^{e_\ell} \widetilde{B}_\ell(x, w)$ where $\widetilde{B}_\ell(x, w) = c_p(w) \big(\frac{E_\ell(x, w)}{x-\alpha}\big)^{e_\ell} \prod_{\ell' \neq \ell} E_{\ell'}(x, w)^{e_{\ell'}}$, the residue formula gives
$$\operatorname{Res}_{x = \alpha}\!\left(\frac{A(x, w)}{B(x, w)}\right) = \frac{1}{(e_\ell - 1)!} \left.\frac{\partial^{e_\ell - 1}}{\partial x^{e_\ell - 1}}\!\left(\frac{A(x, w)}{\widetilde{B}_\ell(x, w)}\right)\right|_{x = \alpha} = R_\ell(\alpha, w),$$
where $R_\ell(x, w) \in \mathbb{C}(x, w)$ is a rational function whose denominator divides a power of $c_p(w) \cdot \frac{\partial E_\ell}{\partial x}(x, w) \cdot \prod_{\ell' \neq \ell} E_{\ell'}(x, w)$. (When $e_\ell = 0$, set $R_\ell := 0$.) Note that $\left.\frac{E_\ell(x,w)}{x-\alpha}\right|_{x=\alpha} = \frac{\partial E_\ell}{\partial x}(\alpha, w)$, and all higher $x$-derivatives of $\frac{E_\ell(x,w)}{x-\alpha}$ at $x = \alpha$ are $\frac{1}{j+1}\frac{\partial^{j+1} E_\ell}{\partial x^{j+1}}(\alpha, w) \in \mathbb{C}[\alpha, w]$. Because $E(\alpha, w) = 0$ has only simple roots for every $w \in \mathbb{C} \setminus S_0$, we have $c_p(w) \neq 0$, $\frac{\partial E_\ell}{\partial x}(\alpha, w) \neq 0$, and $E_{\ell'}(\alpha, w) \neq 0$ ($\ell' \neq \ell$) everywhere on $\mathbb{C} \setminus S_0$.

Consequently, for any path $\gamma : [0, 1] \to \mathbb{C} \setminus S_0$ starting at $w_0$, analytically continuing $(\alpha_1, \dots, \alpha_D)$ along $\gamma$ analytically continues $I(w)$ as $\sum_{i \in J} R_{\ell(i)}(\alpha_i(w), w)$ (where $E_{\ell(i)}$ is the irreducible factor vanishing at $\alpha_i$). The monodromy action permutes the roots of each $E_\ell$ among themselves, so the analytic continuations of $I(w)$ form a finite set of branches $\mathcal{B} \subseteq \big\{\sum_{i \in J'} R_{\ell(i)}(\alpha_i(w), w) : J' \subseteq \{1, \dots, D\},\; |J'| = |J|\big\}$ of size $|\mathcal{B}| \le \binom{D}{|J|}$. Near every point $s \in S_0 \cup \{\infty\}$, each root $\alpha_i(w)$ admits a convergent Puiseux expansion (so has at most polynomial growth), and each nonzero algebraic denominator factor $c_p(w)$, $\frac{\partial E_\ell}{\partial x}(\alpha_i(w), w)$, $E_{\ell'}(\alpha_i(w), w)$ has a nonzero Puiseux series (hence is bounded below by $C |w - s|^M$ for some $C > 0, M \in \mathbb{R}$, or $C|w|^{-M}$ near $\infty$). Therefore every elementary symmetric polynomial in the branches of $\mathcal{B}$ is single-valued and holomorphic on $\mathbb{C} \setminus S_0$ with at most polynomial growth at $S_0 \cup \{\infty\}$, hence lies in $\mathbb{C}(w)$. Thus $I(w)$ is algebraic over $\mathbb{C}(w)$. $\square$

---

### Step 4: Puiseux Asymptotics on the Circle of Convergence

Fix any $p \ge 1$ with $q := p + c \ge 2$. Since $G_p(w)$ is algebraic over $\mathbb{C}(w)$ and is not a polynomial, its radius of convergence satisfies $1 \le R_p < \infty$ (an entire algebraic function has polynomial growth at $\infty$, so by Liouville's theorem it must be a polynomial). Because $G_p$ is defined by a power series with finite radius of convergence $R_p$, it must have at least one singularity on $|w| = R_p$. By Lemma 2, every finite singularity lies in $S$, so the set
$$S_p := \{w \in S : |w| = R_p,\; G_p \text{ is singular at } w\}$$
is nonempty and finite. Write $S_p = \{w_1, \dots, w_s\}$ ($s \ge 1$) with $w_j = R_p e^{-2\pi i \gamma_j}$ where $\gamma_j \in [0, 1)$. Let $\Gamma_S := \{\gamma \in [0, 1) : \exists w \in S \setminus \{0\},\; w = |w| e^{-2\pi i \gamma}\}$, which is finite and **independent of $p$**.

Because $G_p(w)$ is algebraic over $\mathbb{C}(w)$ and holomorphic on $\{|w| < R_p\}$, at each $w_j \in S_p$ there is a radius $\rho_j > 0$ such that on $D(w_j, \rho_j) \cap \{|w| < R_p\}$ (simply connected), $G_p(w)$ has a convergent Puiseux expansion (with no logarithmic terms):
$$G_p(w) = \sum_{k=k_0}^\infty a_{j,k} \left(1 - \frac{w}{w_j}\right)^{k/q_j},$$
where $k_0 \in \mathbb{Z}$, $q_j \in \mathbb{Z}_{\ge 1}$, and $a_{j,k} \in \mathbb{C}$ (allowing the series to terminate with finitely many nonzero terms). (Here $(1 - w/w_j)^\beta$ uses the principal branch on $\mathbb{C} \setminus \{w_j t : t \ge 1\}$.) Since $G_p$ is singular at $w_j$, not all nonzero terms have $k/q_j \in \mathbb{Z}_{\ge 0}$. Define
$$\alpha_j := \min\{k/q_j : a_{j,k} \neq 0 \text{ and } k/q_j \notin \mathbb{Z}_{\ge 0}\} \in \mathbb{Q} \setminus \mathbb{Z}_{\ge 0}, \qquad \alpha^* := \min_{1 \le j \le s} \alpha_j \in \mathbb{Q} \setminus \mathbb{Z}_{\ge 0},$$
and let $J^* := \{j \in \{1,\dots,s\} : \alpha_j = \alpha^*\} \neq \emptyset$. For $j \in J^*$, denote the coefficient of $(1 - w/w_j)^{\alpha^*}$ by $b_j \in \mathbb{C} \setminus \{0\}$. Set $\delta := 1 / \mathrm{lcm}(q_1, \dots, q_s) > 0$.

**Lemma 3 (Singularity transfer, cf. Flajolet–Sedgewick Theorem VI.5).** *Define $c_j := \frac{b_j}{\Gamma(-\alpha^*)} \in \mathbb{C} \setminus \{0\}$ for $j \in J^*$. Then as $m \to \infty$,*
$$g_p(m) = R_p^{-m} m^{-\alpha^* - 1} \big(\Phi_p(m) + o(1)\big), \qquad \Phi_p(m) := \sum_{j \in J^*} c_j e^{2\pi i \gamma_j m}. \tag{11}$$
*Moreover, $\Phi_p(m) \in \mathbb{R}$ for all $m \in \mathbb{Z}$, and the pairs $(w_j, c_j)$ for $j \in J^*$ are closed under $(w, c) \mapsto (\overline{w}, \overline{c})$.*

*Proof.* Since $\alpha^* \in \mathbb{Q} \setminus \mathbb{Z}_{\ge 0}$, we have $-\alpha^* \in \mathbb{Q} \setminus \mathbb{Z}_{\le 0}$, so $\Gamma(-\alpha^*) \in \mathbb{R} \setminus \{0\}$ is finite and nonzero. By the binomial theorem and Stirling's formula, for each $j \in J^*$,
$$[w^m]\!\left(b_j\left(1 - \frac{w}{w_j}\right)^{\alpha^*}\right) = b_j w_j^{-m} (-1)^m \binom{\alpha^*}{m} = R_p^{-m} m^{-\alpha^*-1}\big(c_j e^{2\pi i \gamma_j m} + O(m^{-1})\big).$$
Let $H(w) := G_p(w) - \sum_{j \in J^*} b_j (1 - w/w_j)^{\alpha^*}$. Shrink the disks $D(w_j, \rho_j)$ so they are pairwise disjoint, omit $0$, and contain no points of $S \setminus \{w_j\}$. For each $j = 1, \dots, s$, on $D(w_j, \rho_j) \setminus \{w_j t : t \ge 1\}$ the function $H(w)$ splits as $H(w) = A_j(w) + R_j(w)$, where $A_j(w)$ is the sum of all terms of the Puiseux series of $G_p(w)$ with $k/q_j \in \mathbb{Z}_{\ge 0}$ (a convergent power series in $1 - w/w_j$, hence analytic on all of $D(w_j, \rho_j)$) minus $\sum_{r \in J^* \setminus \{j\}} b_r (1 - w/w_r)^{\alpha^*}$ (also analytic on $D(w_j, \rho_j)$), and $R_j(w)$ is the sum of all remaining terms of $G_p$ at $w_j$ with exponent $k/q_j \notin \mathbb{Z}_{\ge 0}$ (each nonzero term having exponent $\ge \alpha^* + \delta$). Hence $|R_j(w)| \le C_j |1 - w/w_j|^{\alpha^* + \delta}$ on $D(w_j, \rho_j/2) \setminus \{w_j t : t \ge 1\}$.

Fix $\phi := \pi/4 \in (0, \pi/2)$ (or any smaller $\phi \in (0, \pi/4]$ so that the sectors around distinct $w_j$ are pairwise disjoint). For $\eta > 0$, let $u_{\max}(\eta) > 0$ be the unique positive root of $|1 + u e^{\pm i\phi}|^2 = 1 + 2u\cos\phi + u^2 = (1 + \eta)^2$ (so $\eta \le u_{\max}(\eta) \le \frac{3\eta}{2\cos\phi}$ for $\eta \in (0, 1]$, since $(1+u)^2 \ge 1 + 2u\cos\phi + u^2 = (1+\eta)^2$ gives $u_{\max}(\eta) \ge \eta$, while $1 + 2u\cos\phi \le 1 + 2u\cos\phi + u^2 = 1 + 2\eta + \eta^2 \le 1 + 3\eta$ gives $u_{\max}(\eta) \le \frac{3\eta}{2\cos\phi}$). Choose $\eta \in (0, 1)$ small enough that $R_p(1 + \eta) < \min(\{|w| : w \in S,\; |w| > R_p\} \cup \{\infty\})$, $R_p \cdot u_{\max}(\eta) < \min_j \rho_j / 2$, and the closed sectors $w = w_j(1 + u e^{i\theta})$ ($0 \le u \le u_{\max}(\eta)$, $|\theta| \le \phi$) lie inside $D(w_j, \rho_j/2)$ and are pairwise disjoint. For every integer $m > 1/u_{\max}(\eta)$, define the positively oriented closed contour $\Gamma_m$ consisting of:
- circular arcs on $|w| = R_p(1 + \eta)$ outside the $s$ sectors, and
- for each $j = 1, \dots, s$, a local Hankel detour $\mathcal{H}_{j,m}$ running inward along the ray $w = w_j(1 + \frac{t}{m} e^{-i\phi})$ from $t = m\, u_{\max}(\eta)$ down to $t = 1$, around the circular arc $|w - w_j| = R_p/m$ clockwise from angle $-\phi$ via $\pi$ to $+\phi$ (avoiding the branch cut $t \ge 1$), and outward along $w = w_j(1 + \frac{t}{m} e^{+i\phi})$ back to $t = m\, u_{\max}(\eta)$ on $|w| = R_p(1 + \eta)$.

Because $G_p$ is already holomorphic on $\{|w| < R_p\}$ and extends holomorphically across every point of $(S \setminus S_p) \cap \{|w| = R_p\}$, all points of $S$ inside $\{|w| < R_p\}$ and in $(S \setminus S_p) \cap \{|w| = R_p\}$ have trivial local monodromy and are removable singularities of this branch of $G_p$ (and hence of $H$). Picking $\eta' > \eta$ with $R_p(1+\eta') < \min(\{|w| : w \in S, |w| > R_p\} \cup \{\infty\})$, the monodromy theorem therefore extends $G_p$ (and hence $H$, since each $(1 - w/w_j)^{\alpha^*}$ is single-valued on $\mathbb{C} \setminus \{w_j t : t \ge 1\}$) to a single-valued holomorphic function on the simply connected slit disk $\{|w| < R_p(1+\eta')\} \setminus \bigcup_{j=1}^s \{w_j t : t \ge 1\}$, which contains the entire closed region between $|w| = R_p/2$ and $\Gamma_m$. Cauchy's theorem yields
$$[w^m] H(w) = \frac{1}{2\pi i} \oint_{\Gamma_m} H(w) w^{-m-1}\, dw.$$
- On the outer arcs of $|w| = R_p(1+\eta)$, $H$ is bounded uniformly in $m$, contributing $O((R_p(1+\eta))^{-m})$.
- On each detour $\mathcal{H}_{j,m} \subset D(w_j, \rho_j/2)$, the analytic part $A_j(w)$ is holomorphic throughout $D(w_j, \rho_j/2)$, so by Cauchy's theorem $\int_{\mathcal{H}_{j,m}} A_j(w) w^{-m-1}\, dw$ equals the integral over the short arc of $|w| = R_p(1+\eta)$ joining the endpoints of $\mathcal{H}_{j,m}$, which is also $O((R_p(1+\eta))^{-m})$.
- On the circular portion $|w - w_j| = R_p/m$ of $\mathcal{H}_{j,m}$, we have $|w| \ge R_p(1 - 1/m)$, so $|w|^{-m-1} \le C' R_p^{-m}$, length $\le 2\pi R_p/m$, and $|R_j(w)| \le C_j m^{-\alpha^*-\delta}$, giving $O(R_p^{-m} m^{-\alpha^*-\delta-1})$.
- On the two rays $w = w_j(1 + \frac{t}{m} e^{\pm i\phi})$ ($1 \le t \le m\, u_{\max}(\eta)$), since $\cos\phi > 0$ and $\frac{t}{m} \le u_{\max}(\eta)$, we have $|1 + \frac{t}{m} e^{\pm i\phi}| \ge 1 + c_1 \frac{t}{m}$ for a constant $c_1 > 0$ (depending only on $\phi$), hence $|w|^{-m-1} \le R_p^{-m} e^{-c_0 t}$ for a constant $c_0 > 0$ (depending only on $\phi, \eta$), and $|R_j(w)| \le C_j (t/m)^{\alpha^*+\delta}$, $|dw| = R_p\, dt/m$. Thus the ray integrals are bounded by
  $$C_j R_p^{-m} m^{-\alpha^*-\delta-1} \int_1^\infty t^{\alpha^*+\delta} e^{-c_0 t}\, dt = O(R_p^{-m} m^{-\alpha^*-\delta-1}).$$

Combining all terms gives $[w^m] H(w) = O(R_p^{-m} m^{-\alpha^*-\delta-1}) = o(R_p^{-m} m^{-\alpha^*-1})$, proving (11).

Finally, since $g_p(m) \in \mathbb{R}$ for all $m \ge 0$, we have $\overline{G_p(\overline{w})} = G_p(w)$ on $|w| < R_p$. By uniqueness of the Puiseux expansion, $S_p$ is closed under complex conjugation, and for every $j \in J^*$ the conjugate $\overline{w_j} = w_{\overline{j}}$ also lies in $J^*$ with $b_{\overline{j}} = \overline{b_j}$, hence $c_{\overline{j}} = \overline{c_j}$ (since $\Gamma(-\alpha^*) \in \mathbb{R}$). Therefore $\overline{\Phi_p(m)} = \sum_{j \in J^*} \overline{c_j} e^{-2\pi i \gamma_j m} = \sum_{j \in J^*} c_{\overline{j}} e^{2\pi i \gamma_{\overline{j}} m} = \Phi_p(m) \in \mathbb{R}$ for all $m \in \mathbb{Z}$. $\square$

---

### Step 5: Kronecker Density and Contradiction

Let $g_1 := (e^{2\pi i \gamma})_{\gamma \in \Gamma_S} \in \mathbb{T}^{|\Gamma_S|}$ (where $\mathbb{T} = \{z \in \mathbb{C} : |z| = 1\}$), and let $K := \overline{\langle g_1 \rangle} \subseteq \mathbb{T}^{|\Gamma_S|}$ be the compact monothetic abelian Lie group generated by $g_1$. Crucially, $K$ depends **only on $S$** (hence only on $\mathcal{M}$), **not on $p$**. Its identity component $K^\circ$ is a closed normal subgroup of finite index (since $K$ is a compact Lie group, its connected components are open and finitely many); let $M_0 := |K / K^\circ| \in \mathbb{Z}_{\ge 1}$.

Choose any **prime** $q > \max(M_0, c, 1)$, and set $p := q - c \ge 1$. (For $L_{div}$, $c = 0$, so $p = q$ is simply a prime $> M_0$; for $L_{YS}$, $c = 1$, so $p = q - 1 \ge 1$.)

1. **$\overline{\langle g_1^q \rangle} = K$:** Set $H := \overline{\langle g_1^q \rangle} \subseteq K$. The quotient $K/H$ is a compact abelian group generated by the image of $g_1$, which satisfies $(g_1 H)^q = H$. Hence $|K/H|$ divides $q$. Since $q$ is prime, either $H = K$ or $|K/H| = q$. In the latter case $H$ is an open subgroup of $K$ containing $1$, so by connectedness $K^\circ \subseteq H$; therefore $K/H$ is a quotient of $K/K^\circ$, implying $q = |K/H|$ divides $M_0 = |K/K^\circ|$, contradicting $q > M_0$. Thus $H = K$.

2. **For every $a \in \{0, 1\}$ and every $N \in \mathbb{Z}_{\ge 1}$, the set $\{g_1^{kq + a} : k \ge N\}$ is dense in $K$:** First, $S_+ := \{g_1^{jq} : j \ge 0\}$ is dense in $H = K$: given any $\varepsilon' > 0$ (in a translation-invariant metric $\mathrm{dist}$ on $K$), compactness of $K$ yields integers $0 \le u < v$ with $\mathrm{dist}(g_1^{uq}, g_1^{vq}) < \varepsilon'$, hence $\mathrm{dist}(1, g_1^{(v-u)q}) < \varepsilon'$; if $v - u \ge 2$ then $\mathrm{dist}(g_1^{-q}, g_1^{(v-u-1)q}) < \varepsilon'$ with $v - u - 1 \ge 0$, and if $v - u = 1$ then $\mathrm{dist}(g_1^{-q}, 1) = \mathrm{dist}(1, g_1^q) < \varepsilon'$. Thus $g_1^{-q} \in \overline{S_+}$, so $\overline{S_+}$ is a closed subgroup containing $g_1^q$, giving $\overline{S_+} = H = K$. Since left multiplication by $g_1^{Nq + a}$ is a homeomorphism of $K$, $\{g_1^{kq + a} : k \ge N\} = g_1^{Nq + a} \cdot S_+$ is dense in $K$.

3. **Properties of $\widetilde{\Phi}_p$ on $K$:** Define the continuous function $\widetilde{\Phi}_p : K \to \mathbb{C}$ by
   $$\widetilde{\Phi}_p(t) := \sum_{j \in J^*} c_j t_{\gamma_j} \qquad \big(t = (t_\gamma)_{\gamma \in \Gamma_S} \in K\big),$$
   so that $\widetilde{\Phi}_p(g_1^m) = \Phi_p(m)$ for all $m \in \mathbb{Z}$.
   - Since $\Phi_p(m) \in \mathbb{R}$ for all $m \in \mathbb{Z}$ and $\langle g_1 \rangle$ is dense in $K$, continuity gives $\widetilde{\Phi}_p(t) \in \mathbb{R}$ for all $t \in K$.
   - The coordinate characters $\chi_{\gamma_j}(t) := t_{\gamma_j}$ ($j \in J^*$) are pairwise distinct because the values $\gamma_j \in [0, 1)$ are pairwise distinct, so $\chi_{\gamma_j}(g_1) = e^{2\pi i \gamma_j}$ are pairwise distinct. Distinct characters of $K$ are linearly independent over $\mathbb{C}$ (equivalently, $\lim_{M\to\infty} \frac{1}{M}\sum_{m=0}^{M-1} |\Phi_p(m)|^2 = \sum_{j \in J^*} |c_j|^2 > 0$, since for $j \neq j'$, $e^{2\pi i(\gamma_j - \gamma_{j'})} \neq 1$). Since $J^* \neq \emptyset$ and every $c_j \neq 0$, there exists $x_0 \in K$ with $\widetilde{\Phi}_p(x_0) \neq 0$.

4. **Contradiction:** Set $\delta' := |\widetilde{\Phi}_p(x_0)| / 2 > 0$. By continuity of $\widetilde{\Phi}_p$, pick an open neighborhood $U \subseteq K$ of $x_0$ on which $|\widetilde{\Phi}_p(t) - \widetilde{\Phi}_p(x_0)| < \delta'$. By (11), pick $N \in \mathbb{Z}_{\ge 1}$ such that the $o(1)$ error term in (11) has absolute value $< \delta'$ for all $m \ge Nq$.
   - **Case 1: $\widetilde{\Phi}_p(x_0) > 0$.** By (2) with $a = 1$, there exists $k \ge N$ with $g_1^{kq + 1} \in U$. Then $\Phi_p(kq + 1) = \widetilde{\Phi}_p(g_1^{kq + 1}) > \delta'$, so by (11), $g_p(kq + 1) > 0$, i.e., $f_{\mathcal{M}}(a^p b a^{kq+1}) > \lambda$. Since $q \ge 2$ and $k \ge 1$, $q \nmid (kq + 1)$, so $a^p b a^{kq+1} \notin L^{(c)}$, contradicting both strict and nonstrict cutpoint recognition.
   - **Case 2: $\widetilde{\Phi}_p(x_0) < 0$.** By (2) with $a = 0$, there exists $k \ge N$ with $g_1^{kq} \in U$. Then $\Phi_p(kq) = \widetilde{\Phi}_p(g_1^{kq}) < -\delta'$, so by (11), $g_p(kq) < 0$, i.e., $f_{\mathcal{M}}(a^p b a^{kq}) < \lambda$. Since $p = q - c \ge 1$ and $k \ge 1$, $a^p b a^{kq} \in L^{(c)}$, contradicting both strict and nonstrict cutpoint recognition.

In both cases we obtain a contradiction. This proves Theorem 1. $\square$

---

### Section 6: Verification of $L_{YS} \in \mathrm{PrQSPACE}(1)$ (for Corollary 3)

For completeness, we recall the explicit 2KWQFA $\mathcal{M}_{YS} = (Q, \{a, b\}, \delta, q_0, Q_a, Q_r)$ of Yakaryılmaz and Say (`arXiv:1007.3624v2`, lines 1483–1592) recognizing $L_{YS} = \{a^{n-1} b a^{kn} \mid n > 1, k > 0\}$ with strict cutpoint $\frac{1}{2}$:
- $Q_n = \{\rightstate{q_0}, \rightstate{q_1}, \stopstate{w_1}, \stopstate{w_2}, \leftstate{p_1}, \rightstate{p_2}, \rightstate{r_1}, \rightstate{r_2}, \leftstate{r_3}\}$, $Q_a = \{A_1,\dots,A_5\}$, $Q_r = \{R_1,\dots,R_5\}$ (all halting states stationary).
- Transition rules (`1007.3624v2` Figure `L-YS`):
  - $U_{\cent} \rightstate{q_0} = \rightstate{q_0}$, $U_{\cent} \leftstate{p_1} = \rightstate{p_2}$;
  - $U_a \rightstate{q_0} = \frac{1}{\sqrt{2}}\rightstate{q_1} + \frac{1}{2}\stopstate{A_1} + \frac{1}{2}\stopstate{R_1}$, $U_a \rightstate{q_1} = \frac{1}{\sqrt{2}}\rightstate{q_1} - \frac{1}{2}\stopstate{A_1} - \frac{1}{2}\stopstate{R_1}$, $U_a \leftstate{p_1} = \leftstate{p_1}$, $U_a \rightstate{p_2} = \rightstate{p_2}$, $U_a \rightstate{r_1} = \frac{1}{\sqrt{2}}\rightstate{r_2} + \frac{1}{2}\stopstate{A_2} + \frac{1}{2}\stopstate{R_2}$, $U_a \rightstate{r_2} = \frac{1}{\sqrt{2}}\rightstate{r_2} - \frac{1}{2}\stopstate{A_2} - \frac{1}{2}\stopstate{R_2}$, $U_a \leftstate{r_3} = \leftstate{r_3}$;
  - $U_b \rightstate{q_0} = \frac{1}{\sqrt{2}}\stopstate{A_1} + \frac{1}{\sqrt{2}}\stopstate{R_1}$, $U_b \rightstate{q_1} = \frac{1}{\sqrt{2}}\stopstate{w_1} + \frac{1}{\sqrt{2}}\rightstate{r_1}$, $U_b \stopstate{w_1} = \stopstate{w_2}$, $U_b \stopstate{w_2} = \frac{1}{\sqrt{2}}\leftstate{p_1} - \frac{1}{2\sqrt{2}}(\stopstate{A_2}+\stopstate{R_2}+\stopstate{A_3}+\stopstate{R_3})$, $U_b \rightstate{p_2} = \frac{1}{\sqrt{2}}\leftstate{p_1} + \frac{1}{2\sqrt{2}}(\stopstate{A_2}+\stopstate{R_2}+\stopstate{A_3}+\stopstate{R_3})$, $U_b \rightstate{r_1} = \frac{1}{\sqrt{2}}\stopstate{A_4} + \frac{1}{\sqrt{2}}\stopstate{R_4}$, $U_b \rightstate{r_2} = \frac{1}{\sqrt{2}}\stopstate{A_5} + \frac{1}{\sqrt{2}}\stopstate{R_5}$, $U_b \leftstate{r_3} = \frac{1}{\sqrt{2}}\stopstate{A_2} - \frac{1}{\sqrt{2}}\stopstate{R_2}$;
  - $U_{\dollar} \rightstate{q_0} = \frac{1}{\sqrt{2}}\stopstate{A_1} + \frac{1}{\sqrt{2}}\stopstate{R_1}$, $U_{\dollar} \rightstate{q_1} = \frac{1}{\sqrt{2}}\stopstate{A_2} + \frac{1}{\sqrt{2}}\stopstate{R_2}$, $U_{\dollar} \rightstate{r_1} = \frac{1}{\sqrt{2}}\stopstate{A_3} + \frac{1}{\sqrt{2}}\stopstate{R_3}$, $U_{\dollar} \rightstate{r_2} = \leftstate{r_3}$.
  All specified columns are orthonormal (hence each $U_\sigma$ extends to a unitary matrix on $\mathbb{C}^{|Q|}$, and $\mathcal{M}_{YS}$ is a well-formed 2KWQFA, hence in $\mathrm{PrQSPACE}(1)$). On input $w = a^{n-1} b a^m$ ($n \ge 2, m \ge 1$), $\mathsf{path}_{\mathrm{left}}$ hits $b$ (completing $U_b \rightstate{p_2}$) at steps $t = 2nk + n + 3$ ($k \ge 1$) with amplitudes $+\frac{\alpha_k}{2}(|A_2, n\rangle + |R_2, n\rangle + |A_3, n\rangle + |R_3, n\rangle)$ where $\alpha_k = 2^{-(n+k+1)/2}$, while $\mathsf{path}_{\mathrm{right}}$ completes $U_b \leftstate{r_3}$ at step $t = n + 2m + 3$ with amplitudes $\beta_m(|A_2, n\rangle - |R_2, n\rangle)$ where $\beta_m = 2^{-(n+m+1)/2}$. (At $t = n+3$, $U_b \stopstate{w_2}$ hits $b$ strictly before $t = n + 2m + 3 \ge n + 5$, so it never interferes with $\leftstate{r_3}$.) All other halting events contribute equally to acceptance and rejection. Hence
  $$f_{\mathcal{M}_{YS}}(w) - p_{\mathrm{rej}}(w) = \begin{cases} \big|\frac{\alpha_k}{2} + \beta_m\big|^2 - \big|\frac{\alpha_k}{2} - \beta_m\big|^2 = 2 \alpha_k \beta_m = 2^{-n - (k+m)/2} > 0 & \text{if } m = kn, \\ 0 & \text{otherwise.} \end{cases}$$
  Since $\mathcal{M}_{YS}$ halts with probability $1$ (each loop of $\mathsf{path}_{\mathrm{left}}$ retains probability $\frac{1}{2}$), $f_{\mathcal{M}_{YS}}(w) + p_{\mathrm{rej}}(w) = 1$, so $f_{\mathcal{M}_{YS}}(w) - \frac{1}{2} = 2^{-n - (k+m)/2 - 1} > 0$ when $m = kn$ and $0$ otherwise. (Note that when $k + m$ is odd, $2^{-n-(k+m)/2} = 2^{-n-(k+m+1)/2}\sqrt{2} \in \mathbb{Q}(\sqrt{2})$; this exact value is checked in [verify.py](verify.py).)

  Thus $f_{\mathcal{M}_{YS}}(w) > \frac{1}{2}$ iff $w \in L_{YS}$ (and $f_{\mathcal{M}_{YS}}(w) = \frac{1}{2}$ iff $w \notin L_{YS}$). Note also that the amplitudes lie in $\mathbb{Q}(\sqrt{2}) \subset \mathbb{A}$, so in fact $L_{YS} \in \mathrm{PrQSPACE}_{\mathbb{A}}(1) \subseteq \mathrm{PrQSPACE}(1)$ (and `1KWQFA` $\subseteq$ `one-way-PrQSPACE(1)`).

---

## Independent Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.0378-ldiv-oneway/verify.py
```
This exact-arithmetic (zero-float, zero-division-operator) script independently verifies:
1. Full column orthonormality of $U_{\cent}, U_a, U_b, U_{\dollar}$ for $\mathcal{M}_{YS}$ over $\mathbb{Q}(\sqrt{2})$, and exact simulation confirming $f_{\mathcal{M}_{YS}}(w) - p_{\mathrm{rej}}(w) = 2^{-n - (k+m)/2}$ (hence $f_{\mathcal{M}_{YS}}(w) - \frac{1}{2} = 2^{-n - (k+m)/2 - 1}$) on $L_{YS}$ and $0$ on non-members (including malformed strings).
2. Exact well-formedness, trapping-subspace invariance & annihilation, strict positive-definiteness of $P_\sigma - (\Phi_\sigma^*)^d(P_\sigma)$ (Sylvester's criterion over $\mathbb{Q}$), and exact equality of $f_{\mathcal{M}}(a^p b a^m)$ before and after trapping-subspace projection on a concrete non-unidirectional general 1QFA over $\mathbb{Q}(i)$ with nonzero $\sum_{\omega \in \Omega_n} R_{\sigma_1,\omega}^\dagger S_{\sigma_2,\omega}$ cross-terms and a non-trivial trapped subspace.
3. Exact 2D causal transfer identities (6), (7), (8), (9), and exact coefficient extraction (10) matching direct machine simulation on $a^p b a^m$ for $p = 1, 2, 3$ and $m = 2, 3, 4$, plus exact computation of the squarefree denominator $E(x, w)$ and its nonzero $p$-independent discriminant $\mathrm{disc}_x(E(x, w))$ over $\mathbb{Q}[w]$.
4. Exact 1KWQFA stay/right interference example verifying our algebraic GF captures genuine quantum time-aligned interference (matching `p = m` on $a^p b a^m$).
5. Exact finite-group torsion-coprime density check and Bohr-mean linear independence identity.
