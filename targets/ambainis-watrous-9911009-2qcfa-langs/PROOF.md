# Exponential Expected-Time Lower Bounds for Two-Way Quantum/Classical Finite Automata on $L_{\mathrm{ge}}$ and $L_{\mathrm{balanced}}$

## 1. Exact Problem Statement and Scope Disclosure

From Andris Ambainis and John Watrous, *"Two-way finite automata with quantum and classical states"*, `arXiv:cs/9911009` (`main.tex`, §`\ref{sec:conclusion}` *"Conclusion"*, L795–811; published in *Theoretical Computer Science* **287**(1):299–311, 2002, `DOI:10.1016/S0304-3975(02)00138-X`):

> "In this paper we have introduced 2-way finite automata with quantum and classical states, and given two examples of languages for which 2qcfa's outperform classical probabilistic 2-way finite automata: $L_{pal} = \{x \in \{a,b\}^* \mid x = x^R\}$ and $L_{eq} = \{a^n b^n \mid n \in \mathbb{N}\}$. It is natural to ask what other languages can be recognized by 2qcfa's. For instance, can any of the following languages be recognized by 2qcfa's?
> - $L_{\mathrm{middle}} = \{xay \mid x, y \in \{a, b\}^*,\; |x| = |y|\}$.
> - $L_{\mathrm{balanced}} = \{x \in \{(, )\}^* \mid \text{parentheses in } x \text{ are balanced}\}$.
> - $L_{\mathrm{square}} = \{a^n b^{n^2} \mid n \in \mathbb{N}\}$.
> - $L_{\mathrm{power}} = \{a^n b^{2^n} \mid n \in \mathbb{N}\}$.
>
> If so, can any of these languages be recognized by polynomial time 2qcfa's?"

### Explicit Scope Disclosure and Full Status Map

- **What is proved unconditionally here (new):** We prove that **no** standard 1-head 1-tape bounded-error `2QCFA` (even with arbitrary—possibly uncomputable—complex transition amplitudes, and even in the generalized superoperator / quantum-instrument model) can recognize $L_{\mathrm{ge}} = \{a^n b^m \mid n, m \in \mathbb{N},\; n \ge m\}$ (Theorem 1) or $L_{\mathrm{balanced}}$ (Theorem 2) in **subexponential expected time $2^{o(N)}$**—and in particular, **not in polynomial expected time**. This settles the **polynomial-time `2QCFA` recognition question for $L_{\mathrm{balanced}}$** from Ambainis–Watrous (`cs/9911009` §Conclusion, L795–811) in the **negative**, and strengthens the lower bound to $2^{\Omega(N)}$ expected time. Corollary 3 extends this immediately to every Dyck language $D_k$ ($k \ge 1$), every threshold language $L_{c\text{-}\mathrm{ge}} = \{a^n b^m \mid n \ge c m\}$ ($c \in \mathbb{R}_{>0}$, rational or irrational), and $L_{\mathrm{square\text{-}le}} = \{a^n b^m \mid m \le n^2\}$ (requiring $2^{\Omega(\sqrt{N})}$ expected time).
- **Relation to prior art (explicitly excluded from our claims):**
  - **$L_{\mathrm{square}}$ and $L_{\mathrm{power}}$ in arbitrary ($2^{O(N)}$) expected time:** Solved affirmatively by Yakaryılmaz and Say (*Discrete Mathematics & Theoretical Computer Science* **12**(4):19–40, 2010, `arXiv:0903.0050v2`, Theorem 2 and Lemma 6), who showed that every language in $\mathcal{S}^=_{\mathbb{Q}}$ (including $L_{\mathrm{square}}$ and $L_{\mathrm{power}}$) is recognized with bounded error by a `2QCFA` in $2^{O(N)}$ expected time.
  - **$L_{\mathrm{middle}}$ in polynomial / subexponential expected time:** Ruled out by Remscrim (*ITCS 2021*, `LIPIcs.ITCS.2021.39`, `arXiv:2003.09877`), who proved $T(N) = \Omega(D_L(N)^c)$ in terms of the dissimilarity measure $D_L(N)$; since $D_{L_{\mathrm{middle}}}(N) = 2^{\Omega(N)}$, $L_{\mathrm{middle}}$ requires $2^{\Omega(N)}$ expected time.
  - **Why our result goes strictly beyond Remscrim (*ITCS 2021*):** Both $L_{\mathrm{balanced}}$ and $L_{\mathrm{ge}}$ have **linear** dissimilarity ($D_{L_{\mathrm{balanced}}}(N) \le N + 2$ and $D_{L_{\mathrm{ge}}}(N) \le 2N + 4$), for which Remscrim's bound yields only a vacuous $\Omega(N^c)$ bound. Our Weierstrass–Puiseux damped boundary-flux method establishes the first $2^{\Omega(N)}$ expected-time `2QCFA` lower bound for languages with linear dissimilarity. For $L_{\mathrm{ge}}$, the $2^{\Omega(N)}$ lower bound is **asymptotically tight**, matching Freivalds's (1981) classical $2^{O(N)}$-time `2PFA` and showing zero subexponential quantum speedup for $L_{\mathrm{ge}}$ (contrasting starkly with $L_{\mathrm{eq}} = \{a^n b^n\}$, which drops from $2^{\Theta(N)}$ on `2PFA` to $O(N^3)$ on `2QCFA`).
- **What remains open:**
  - Whether $L_{\mathrm{balanced}}$ or $L_{\mathrm{middle}}$ can be recognized by a bounded-error `2QCFA` in arbitrary (e.g., exponential) expected time.
  - Whether $L_{\mathrm{square}}$ or $L_{\mathrm{power}}$ can be recognized by a polynomial-time bounded-error `2QCFA`.

---

## 2. Formal Definitions (`cs/9911009` §2) and Main Theorems

Following Ambainis and Watrous (`cs/9911009` §2, L188–305), a **two-way finite automaton with quantum and classical states (`2QCFA`)** is a 9-tuple
$$M = (Q, S, \Sigma, \Theta, \delta, q_0, s_0, S_{\mathrm{acc}}, S_{\mathrm{rej}}),$$
where:
- $Q$ is a finite set of orthonormal quantum basis states ($q := |Q| \ge 1$);
- $S$ is a finite set of classical states partitioned into disjoint sets $S_{\mathrm{non}} := S \setminus (S_{\mathrm{acc}} \cup S_{\mathrm{rej}})$, $S_{\mathrm{acc}}$ (accepting), and $S_{\mathrm{rej}}$ (rejecting);
- $\Sigma$ is a finite input alphabet, and $\Gamma := \Sigma \cup \{\cent, \$\}$ is the tape alphabet with endmarkers $\cent, \$ \notin \Sigma$;
- $q_0 \in Q$ and $s_0 \in S$ are the initial quantum and classical states.

An input $x \in \Sigma^*$ of length $N = |x|$ is written on a read-only tape of $N + 2$ cells indexed $0, 1, \dots, N + 1$ as $\cent x \$$. Computation begins at cell $0$ in classical state $s_0$ and quantum state $\ket{q_0} \in \ell_2(Q)$. At each step, when the head is scanning $\sigma \in \Gamma$ in classical state $s \in S_{\mathrm{non}}$:
- either $\Theta(s, \sigma)$ is a unitary operator $U_{s, \sigma} \in U(\ell_2(Q))$ applied to the quantum register and $\delta(s, \sigma) = (s', d) \in S \times \{-1, 0, +1\}$ deterministically updates the classical state to $s'$ and moves the head by $d$;
- or $\Theta(s, \sigma)$ is a projective measurement $\mathcal{O}_{s, \sigma} = \{P_1, \dots, P_r\}$ on $\ell_2(Q)$ ($\sum_{k=1}^r P_k = I_q$, $P_k^\dagger = P_k = P_k^2$, $P_j P_k = 0$ for $j \neq k$), and upon observing outcome $k$ the classical transition $\delta(s, \sigma)(k) = (s'_k, d_k) \in S \times \{-1, 0, +1\}$ updates the classical state and head position.

The head never moves off the tape ($d \in \{0, +1\}$ when scanning $\cent$; $d \in \{-1, 0\}$ when scanning $\$$). Computation halts immediately upon entering a state in $S_{\mathrm{acc}}$ (accept) or $S_{\mathrm{rej}}$ (reject). Transition amplitudes in $U_{s,\sigma}$ and $P_k$ may be **arbitrary complex numbers** (no algebraic or computability restriction is assumed).

*(Generalization remark: Every lemma in §4–§7 uses only the fact that each step on symbol $\sigma$ is a finite quantum instrument—a finite collection of trace-non-increasing completely positive maps summing to a trace-preserving map—so all results hold identically for the generalized superoperator `2QCFA` model with classical randomness.)*

A `2QCFA` $M$ recognizes a language $L \subseteq \Sigma^*$ with **bounded error** $\varepsilon \in [0, 1/2)$ in **expected time** $T : \mathbb{N} \to \mathbb{R}_{\ge 1}$ if for every $x \in \Sigma^*$:
1. $x \in L \implies p_{\mathrm{acc}}(x) := \Pr[M \text{ accepts } x] \ge 1 - \varepsilon$;
2. $x \notin L \implies \Pr[M \text{ rejects } x] \ge 1 - \varepsilon$ (hence $p_{\mathrm{acc}}(x) \le \varepsilon$);
3. the expected number of computational steps before halting satisfies $\mathbb{E}[\tau(x)] \le T(|x|)$.

We write $T(N) = 2^{o(N)}$ if $\lim_{N \to \infty} \frac{\log_2 T(N)}{N} = 0$, and $T(N) = 2^{o(\sqrt{N})}$ if $\lim_{N \to \infty} \frac{\log_2 T(N)}{\sqrt{N}} = 0$.

---

**Theorem 1 (Exponential expected-time lower bound for $L_{\mathrm{ge}}$).**
*Let $L_{\mathrm{ge}} := \{a^n b^m \mid n, m \in \mathbb{N},\; n \ge m\} \subseteq \{a, b\}^*$. No bounded-error `2QCFA` recognizes $L_{\mathrm{ge}}$ in expected time $T(N) = 2^{o(N)}$. In particular, no polynomial-time `2QCFA` recognizes $L_{\mathrm{ge}}$.*

**Theorem 2 (Exponential expected-time lower bound for $L_{\mathrm{balanced}}$).**
*Let $L_{\mathrm{balanced}} \subseteq \{(, )\}^*$ be the Dyck-1 language of strings of balanced parentheses. No bounded-error `2QCFA` recognizes $L_{\mathrm{balanced}}$ in expected time $T(N) = 2^{o(N)}$. In particular, $L_{\mathrm{balanced}}$ cannot be recognized by any polynomial-time `2QCFA`.*

**Corollary 3 (Dyck languages and general two-block thresholds).**
1. *For every integer $k \ge 1$, the $k$-type Dyck language $D_k$ cannot be recognized by any bounded-error `2QCFA` in expected time $2^{o(N)}$.*
2. *For every real constant $c > 0$ (rational or irrational), the threshold language $L_{c\text{-}\mathrm{ge}} := \{a^n b^m \mid n, m \in \mathbb{N},\; n \ge c m\}$ cannot be recognized by any bounded-error `2QCFA` in expected time $2^{o(N)}$.*
3. *The threshold-square language $L_{\mathrm{square\text{-}le}} := \{a^n b^m \mid n, m \in \mathbb{N},\; m \le n^2\}$ cannot be recognized by any bounded-error `2QCFA` in expected time $2^{o(\sqrt{N})}$ (in particular, not in polynomial expected time).*

---

## 3. Exact Virtual-Tape Reduction from $L_{\mathrm{ge}}$ to $L_{\mathrm{balanced}}$

**Lemma 1 (Exact virtual-tape reduction).**
*If $L_{\mathrm{balanced}}$ is recognized by a bounded-error `2QCFA` $M_{\mathrm{bal}}$ with error $\varepsilon$ in expected time $T(N)$, then $L_{\mathrm{ge}}$ is recognized by a bounded-error `2QCFA` $M_{\mathrm{ge}}$ with the same error $\varepsilon$ in expected time at most $2 T(2N) + 2N + 3$.*

*Proof.*
We construct $M_{\mathrm{ge}}$ over $\Sigma = \{a, b\}$ using the same quantum register $Q$ as $M_{\mathrm{bal}}$ and $O(1)$ additional classical states. On input $x \in \{a, b\}^*$ of length $N$:

1. **Deterministic preprocessing ($O(N)$ steps, quantum register untouched).**
   Starting at cell $0$ ($\cent$), $M_{\mathrm{ge}}$ sweeps right applying $I_q$ to the quantum register to check whether $x \in a^* b^*$ and whether both $n = |x|_a \ge 1$ and $m = |x|_b \ge 1$:
   - If $x \notin a^* b^*$, halt and reject immediately (within $N + 2$ steps).
   - If $x = a^n$ ($m = 0$, including $x = \varepsilon$), halt and accept immediately ($N + 2$ steps).
   - If $x = b^m$ ($n = 0, m \ge 1$), halt and reject immediately ($N + 2$ steps).
   - Otherwise $x = a^n b^m$ with $n, m \ge 1$ and $N = n + m$. $M_{\mathrm{ge}}$ sweeps left (still applying $I_q$) back to cell $0$ ($\cent$) in $N + 1$ steps and enters the simulation start state $(s_0, \mathrm{FWD})$ with the quantum register still in $|q_0\rangle$. Total preprocessing takes exactly $2N + 3$ steps.

2. **Exact virtual-tape simulation on $v(x) := (^n \, )^m \, (^m \, )^n \in \{(, )\}^{2N}$.**
   First observe that $v(x) \in L_{\mathrm{balanced}} \iff n \ge m$. Indeed, $v(x)$ contains $n + m$ occurrences of `(` and $n + m$ occurrences of `)`, and its prefix balance $h(j) := \#_{(}(v(x)[1..j]) - \#_{)}(v(x)[1..j])$ satisfies:
   - $h(j) = j \ge 0$ for $0 \le j \le n$;
   - $h(j) = 2n - j$ decreases from $n$ to $n - m$ for $n \le j \le n + m$;
   - $h(j) = j - 2m$ increases from $n - m$ to $n$ for $n + m \le j \le n + 2m$;
   - $h(j) = 2n + 2m - j$ decreases from $n$ to $0$ for $n + 2m \le j \le 2N$.
   Hence $\min_{0 \le j \le 2N} h(j) = \min(0, n - m) \ge 0 \iff n \ge m$.

   Let the virtual tape $\cent_v v(x) \$_v$ have cells indexed $p \in \{0, 1, \dots, 2N + 1\}$. The classical states of $M_{\mathrm{ge}}$ during simulation are $S \times \{\mathrm{FWD}, \mathrm{REV}\}$, with accepting states $S_{\mathrm{acc}} \times \{\mathrm{FWD}, \mathrm{REV}\}$ and rejecting states $S_{\mathrm{rej}} \times \{\mathrm{FWD}, \mathrm{REV}\}$. Define the bijection
   $$\phi : \{0, 1, \dots, 2N + 1\} \xrightarrow{\;\sim\;} \big(\{0, \dots, N\} \times \{\mathrm{FWD}\}\big) \cup \big(\{0, \dots, N\} \times \{\mathrm{REV}\}\big)$$
   by
   $$\phi(p) := \begin{cases} (p, \mathrm{FWD}) & \text{if } 0 \le p \le N, \\ (2N + 1 - p, \mathrm{REV}) & \text{if } N + 1 \le p \le 2N + 1. \end{cases}$$
   At every $\phi(p) = (r, \mathrm{mode})$, the virtual symbol $\sigma_v(p)$ is uniquely determined by the real symbol $\sigma_r \in \{\cent, a, b\}$ at cell $r$ and $\mathrm{mode}$:
   - in mode $\mathrm{FWD}$: $\cent \mapsto \cent_v$ ($p = 0$), $a \mapsto \text{`(`}$ ($1 \le p \le n$), $b \mapsto \text{`)`}$ ($n + 1 \le p \le N$);
   - in mode $\mathrm{REV}$: $b \mapsto \text{`(`}$ ($N + 1 \le p \le N + m$), $a \mapsto \text{`)`}$ ($N + m + 1 \le p \le 2N$), $\cent \mapsto \$_v$ ($p = 2N + 1$).

   **Transition rules of $M_{\mathrm{ge}}$:**
   - **On real symbol $\sigma_r \in \{\cent, a, b\}$ in non-halting state $(s, \mathrm{mode})$:** Let $\sigma_v$ be the mapped virtual symbol above. Apply the exact quantum operation $\Theta(s, \sigma_v)$ of $M_{\mathrm{bal}}$; given the resulting classical state $s' \in S$ and virtual head move $d_v \in \{-1, 0, +1\}$ of $M_{\mathrm{bal}}$, transition to $(s', \mathrm{mode})$ and move the real head by
     $$d_r := \begin{cases} d_v & \text{if } \mathrm{mode} = \mathrm{FWD}, \\ -d_v & \text{if } \mathrm{mode} = \mathrm{REV}. \end{cases}$$
   - **On real symbol $\$$ (cell $N + 1$) in non-halting state $(s', \mathrm{mode})$ (midpoint bounce):** Apply the identity unitary $I_q$ to the quantum register, flip $\mathrm{mode}$ ($\mathrm{FWD} \leftrightarrow \mathrm{REV}$), keep $s'$, and move left ($d_r = -1$) back onto real cell $N$.

   **Step-by-step exactness and head safety:** Assume the simulation invariant holds at virtual step $t$: $M_{\mathrm{bal}}$ is at virtual position $p$ in classical state $s \in S_{\mathrm{non}}$ with quantum state $|\psi\rangle$, and $M_{\mathrm{ge}}$ is at $\phi(p) = (r, \mathrm{mode})$ in state $(s, \mathrm{mode})$ with identical quantum state $|\psi\rangle$. After executing one step of $M_{\mathrm{bal}}$ yielding $(s', d_v)$ and updated quantum state $|\psi'\rangle$:
   - *Stationary move ($d_v = 0$):* $d_r = 0$, so $M_{\mathrm{ge}}$ stays at $(r, \mathrm{mode}) = \phi(p)$ in $(s', \mathrm{mode})$ with quantum state $|\psi'\rangle$ (1 real step).
   - *Endmarker safety ($p = 0$ or $p = 2N + 1$):* At $p = 0$ ($\phi(0) = (0, \mathrm{FWD})$, virtual $\cent_v$), $M_{\mathrm{bal}}$ has $d_v \in \{0, +1\}$, so $d_r = d_v \in \{0, +1\}$. At $p = 2N + 1$ ($\phi(2N + 1) = (0, \mathrm{REV})$, virtual $\$_v$), $M_{\mathrm{bal}}$ has $d_v \in \{-1, 0\}$, so $d_r = -d_v \in \{0, +1\}$. Thus $M_{\mathrm{ge}}$ never steps left of cell $0$.
   - *Non-midpoint moves ($d_v \in \{-1, +1\}$ with $\{p, p + d_v\} \neq \{N, N + 1\}$):* Both $p$ and $p + d_v$ lie in the same half ($\le N$ or $\ge N + 1$), and $r + d_r = \phi_1(p + d_v) \in \{0, \dots, N\}$, so $M_{\mathrm{ge}}$ lands directly on $\phi(p + d_v)$ in $(s', \mathrm{mode})$ with quantum state $|\psi'\rangle$ (1 real step).
   - *Midpoint crossing ($p = N, d_v = +1$):* $M_{\mathrm{ge}}$ moves from $(N, \mathrm{FWD})$ by $d_r = +1$ onto real cell $N + 1$ (`$`) in $(s', \mathrm{FWD})$ with quantum state $|\psi'\rangle$. If $s' \in S_{\mathrm{acc}} \cup S_{\mathrm{rej}}$, $M_{\mathrm{ge}}$ halts immediately with the same verdict (1 real step). If $s' \in S_{\mathrm{non}}$, the midpoint bounce on `$` applies $I_q$, flips to $(s', \mathrm{REV})$, and steps left ($d_r = -1$) onto $(N, \mathrm{REV}) = \phi(N + 1)$ with unchanged quantum state $|\psi'\rangle$ (2 real steps total).
   - *Midpoint crossing ($p = N + 1, d_v = -1$):* $M_{\mathrm{ge}}$ moves from $(N, \mathrm{REV})$ by $d_r = -d_v = +1$ onto real cell $N + 1$ (`$`) in $(s', \mathrm{REV})$ with quantum state $|\psi'\rangle$. If $s' \in S_{\mathrm{acc}} \cup S_{\mathrm{rej}}$, it halts immediately (1 real step); otherwise the midpoint bounce flips to $(s', \mathrm{FWD})$ and steps left onto $(N, \mathrm{FWD}) = \phi(N)$ with quantum state $|\psi'\rangle$ (2 real steps total).

   By induction on $t$, $M_{\mathrm{ge}}$ has the exact same acceptance and rejection probabilities on $x = a^n b^m$ as $M_{\mathrm{bal}}$ on $v(x)$, and every virtual step takes at most $2$ real steps. Hence $\mathbb{E}[\tau_{M_{\mathrm{ge}}}(x)] \le (2N + 3) + 2 \mathbb{E}[\tau_{M_{\mathrm{bal}}}(v(x))] \le 2 T(2N) + 2N + 3$. $\square$

---

## 4. Operator Formulation, Trace-Norm Contractivity, and Boundary-Flux Decoupling

For the proof of Theorem 1, suppose for contradiction that a `2QCFA` $M = (Q, S, \{a, b\}, \Theta, \delta, q_0, s_0, S_{\mathrm{acc}}, S_{\mathrm{rej}})$ recognizes $L_{\mathrm{ge}}$ with error $\varepsilon \in [0, 1/2)$ in expected time $T(N) = 2^{o(N)}$. Set $\delta_0 := \frac{1}{2} - \varepsilon > 0$. Necessarily $s_0 \in S_{\mathrm{non}}$ (otherwise $M$ accepts or rejects every string with probability $1$).

Let $\mathcal{V} := \bigoplus_{s \in S_{\mathrm{non}}} \mathcal{L}(\mathbb{C}^q)$ be the complex vector space of block-diagonal operators $X = \bigoplus_{s \in S_{\mathrm{non}}} X_s$ ($X_s \in \mathbb{C}^{q \times q}$), of finite dimension $D := |S_{\mathrm{non}}| q^2 \ge 1$. Equip $\mathcal{V}$ with the trace norm
$$\|X\|_1 := \sum_{s \in S_{\mathrm{non}}} \|X_s\|_1 = \sum_{s \in S_{\mathrm{non}}} \mathrm{Tr}\sqrt{X_s^\dagger X_s},$$
and write $\mathrm{Tr}(X) := \sum_{s \in S_{\mathrm{non}}} \mathrm{Tr}(X_s)$.

For each tape symbol $\sigma \in \{\cent, a, b, \$\}$, one step of $M$ on symbol $\sigma$ defines linear superoperators $E_{\sigma, d} : \mathcal{V} \to \mathcal{V}$ ($d \in \{-1, 0, +1\}$) and linear functionals $E_{\sigma, \mathrm{acc}}, E_{\sigma, \mathrm{rej}} : \mathcal{V} \to \mathbb{C}$ via finite Kraus representations
$$\big(E_{\sigma, d}(X)\big)_{s'} = \sum_{s \in S_{\mathrm{non}}} \sum_{\ell} K_{s', s, d, \ell} \, X_s \, K_{s', s, d, \ell}^\dagger \qquad (s' \in S_{\mathrm{non}}),$$
$$E_{\sigma, \mathrm{acc}}(X) = \sum_{s \in S_{\mathrm{non}}} \mathrm{Tr}\big(M_{\sigma, s, \mathrm{acc}} X_s\big), \qquad E_{\sigma, \mathrm{rej}}(X) = \sum_{s \in S_{\mathrm{non}}} \mathrm{Tr}\big(M_{\sigma, s, \mathrm{rej}} X_s\big),$$
where for each $s \in S_{\mathrm{non}}$, $M_{\sigma, s, \mathrm{acc}}, M_{\sigma, s, \mathrm{rej}} \succeq 0$ and
$$\sum_{s' \in S_{\mathrm{non}}} \sum_{d \in \{-1, 0, +1\}} \sum_{\ell} K_{s', s, d, \ell}^\dagger K_{s', s, d, \ell} + M_{\sigma, s, \mathrm{acc}} + M_{\sigma, s, \mathrm{rej}} = I_q. \tag{1}$$
Explicitly, if $\Theta(s, \sigma) = U_{s,\sigma}$ and $\delta(s, \sigma) = (s', d')$, then there is a single Kraus operator $K_{s', s, d', 1} = U_{s,\sigma}$ when $s' \in S_{\mathrm{non}}$ (or $M_{\sigma, s, \mathrm{acc}} = I_q$ when $s' \in S_{\mathrm{acc}}$, or $M_{\sigma, s, \mathrm{rej}} = I_q$ when $s' \in S_{\mathrm{rej}}$); if $\Theta(s, \sigma) = \{P_1, \dots, P_r\}$ and $\delta(s, \sigma)(k) = (s'_k, d'_k)$, then each outcome $k$ with $s'_k \in S_{\mathrm{non}}$ contributes $K_{s'_k, s, d'_k, k} = P_k$ while accepting/rejecting outcomes contribute $P_k = P_k^\dagger P_k$ to $M_{\sigma, s, \mathrm{acc}}$ or $M_{\sigma, s, \mathrm{rej}}$. By endmarker safety, $E_{\cent, -1} = 0$ and $E_{\$, +1} = 0$. In particular, for every $\rho \in \mathcal{V}$:
$$\mathrm{Tr}\Big(\sum_{d \in \{-1, 0, +1\}} E_{\sigma, d}(\rho)\Big) + E_{\sigma, \mathrm{acc}}(\rho) + E_{\sigma, \mathrm{rej}}(\rho) = \mathrm{Tr}(\rho). \tag{2}$$

**Lemma 2 (Trace-norm contractivity with complex phases and per-step damping).**
1. *For every $\sigma \in \{\cent, a, b, \$\}$ and all complex numbers $\alpha_{-1}, \alpha_0, \alpha_{+1} \in \mathbb{C}$ with $|\alpha_d| \le 1$, the linear operator $\Phi := \sum_{d \in \{-1, 0, +1\}} \alpha_d E_{\sigma, d}$ on $\mathcal{V}$ satisfies $\|\Phi\|_{1 \to 1} \le 1$ (on all of $\mathcal{V}$, including non-Hermitian elements).*
2. *Any completely positive map $\Psi : \mathcal{V} \to \mathcal{V}$ satisfying $\mathrm{Tr}(\Psi(\rho)) \le \gamma \mathrm{Tr}(\rho)$ for all positive semidefinite $\rho \in \mathcal{V}$ ($\gamma \ge 0$) satisfies $\|\Psi\|_{1 \to 1} \le \gamma$. Any positive linear functional $\beta : \mathcal{V} \to \mathbb{C}$ satisfying $0 \le \beta(\rho) \le \gamma \mathrm{Tr}(\rho)$ for all positive semidefinite $\rho \in \mathcal{V}$ satisfies $|\beta(X)| \le \gamma \|X\|_1$ for all $X \in \mathcal{V}$.*
3. *On input $x = a^n b^m$ (tape $\sigma_0 \cdots \sigma_{n+m+1} = \cent a^n b^m \$$), let $\mathbf{T}_{n,m}$ be the 1-step operator on $\mathcal{V}^{n+m+2}$ defined by $(\mathbf{T}_{n,m} v)_j = E_{\sigma_{j-1}, +1} v_{j-1} + E_{\sigma_j, 0} v_j + E_{\sigma_{j+1}, -1} v_{j+1}$ (dropping out-of-range terms). Then $\|\mathbf{T}_{n,m}\|_{1 \to 1} \le 1$ (with norm $\|v\|_1 := \sum_j \|v_j\|_1$). For every $\eta \in (0, 1)$, $I - (1-\eta)\mathbf{T}_{n,m}$ is invertible with $\|(I - (1-\eta)\mathbf{T}_{n,m})^{-1}\|_{1 \to 1} \le \eta^{-1}$, and setting $u^{(\eta)} := (I - (1-\eta)\mathbf{T}_{n,m})^{-1} u_{\mathrm{init}}$ (where $u_{\mathrm{init}} = (\rho_0, 0, \dots, 0)$ with $\rho_0 = \ket{q_0}\bra{q_0}$ in block $s_0$), the damped acceptance probability*
   $$p_{\mathrm{acc}}^{(\eta)}(n, m) := \sum_{j = 0}^{n+m+1} E_{\sigma_j, \mathrm{acc}}\big(u_j^{(\eta)}\big)$$
   *satisfies*
   $$0 \;\le\; p_{\mathrm{acc}}(n, m) - p_{\mathrm{acc}}^{(\eta)}(n, m) \;\le\; \eta \, T(n + m). \tag{3}$$

*Proof.*
For (1), take any $X = \bigoplus_{s \in S_{\mathrm{non}}} X_s \in \mathcal{V}$ and compute the singular value decomposition $X_s = \sum_{i=1}^q \lambda_{s, i} |u_{s, i}\rangle\langle v_{s, i}|$ ($\lambda_{s, i} \ge 0$, $\|u_{s, i}\|_2 = \|v_{s, i}\|_2 = 1$), so $\|X\|_1 = \sum_{s, i} \lambda_{s, i}$. For any matrix $K \in \mathbb{C}^{q \times q}$ and vectors $|u\rangle, |v\rangle \in \mathbb{C}^q$, the rank-1 matrix $K |u\rangle\langle v| K^\dagger$ has trace norm $\|K |u\rangle\|_2 \|K |v\rangle\|_2$. Applying the triangle inequality in each target block $s' \in S_{\mathrm{non}}$, using $|\alpha_d| \le 1$, summing over $s' \in S_{\mathrm{non}}$, and applying Cauchy–Schwarz over the triple index $(s', d, \ell)$ for each fixed $(s, i)$:
\begin{align*}
\|\Phi(X)\|_1 &= \sum_{s' \in S_{\mathrm{non}}} \Big\|\sum_{s, i} \lambda_{s, i} \sum_{d, \ell} \alpha_d K_{s', s, d, \ell} \ket{u_{s, i}}\bra{v_{s, i}} K_{s', s, d, \ell}^\dagger\Big\|_1 \\
&\le \sum_{s, i} \lambda_{s, i} \sum_{s', d, \ell} \|K_{s', s, d, \ell} \ket{u_{s, i}}\|_2 \, \|K_{s', s, d, \ell} \ket{v_{s, i}}\|_2 \\
&\le \sum_{s, i} \lambda_{s, i} \sqrt{\sum_{s', d, \ell} \bra{u_{s, i}} K_{s', s, d, \ell}^\dagger K_{s', s, d, \ell} \ket{u_{s, i}}} \, \sqrt{\sum_{s', d, \ell} \bra{v_{s, i}} K_{s', s, d, \ell}^\dagger K_{s', s, d, \ell} \ket{v_{s, i}}} \\
&\le \sum_{s, i} \lambda_{s, i} \sqrt{\bra{u_{s, i}} I_q \ket{u_{s, i}}} \, \sqrt{\bra{v_{s, i}} I_q \ket{v_{s, i}}} = \sum_{s, i} \lambda_{s, i} = \|X\|_1,
\end{align*}
where the last inequality uses $\sum_{s', d, \ell} K_{s', s, d, \ell}^\dagger K_{s', s, d, \ell} \preceq I_q$ from (1).

For (2), any CP map $\Psi$ on $\mathcal{V}$ has Kraus representation $(\Psi(X))_{s'} = \sum_{s, \ell} L_{s', s, \ell} X_s L_{s', s, \ell}^\dagger$, and $\mathrm{Tr}(\Psi(\rho)) \le \gamma \mathrm{Tr}(\rho)$ for all $\rho \succeq 0$ is equivalent to $\sum_{s', \ell} L_{s', s, \ell}^\dagger L_{s', s, \ell} \preceq \gamma I_q$ for all $s$; the exact same SVD + Cauchy–Schwarz calculation yields $\|\Psi(X)\|_1 \le \gamma \|X\|_1$. Similarly, any positive linear functional $\beta$ on $\mathcal{V}$ has Riesz representation $\beta(X) = \sum_s \mathrm{Tr}(M_s X_s)$ with $0 \preceq M_s \preceq \gamma I_q$, so $|\beta(X)| \le \sum_{s, i} \lambda_{s, i} |\langle v_{s,i}| M_s |u_{s,i}\rangle| \le \gamma \sum_{s, i} \lambda_{s, i} = \gamma \|X\|_1$.

For (3), $\mathbf{T}_{n,m}$ is CP on $\mathcal{V}^{n+m+2}$ and trace-non-increasing by (2), so $\|\mathbf{T}_{n,m}\|_{1 \to 1} \le 1$ by (2) applied to $\mathcal{V}^{n+m+2}$. Hence $(I - (1-\eta)\mathbf{T}_{n,m})^{-1} = \sum_{t=0}^\infty (1-\eta)^t \mathbf{T}_{n,m}^t$ converges absolutely with norm $\le \sum_{t=0}^\infty (1-\eta)^t = \eta^{-1}$. By induction on $t \ge 0$, $\mathbf{T}_{n,m}^t u_{\mathrm{init}}$ is the sub-normalized configuration state after $t$ steps prior to halting, so $a_t := \sum_{j=0}^{n+m+1} E_{\sigma_j, \mathrm{acc}}((\mathbf{T}_{n,m}^t u_{\mathrm{init}})_j)$ is the exact probability that $M$ halts and accepts on step $t + 1$. Thus $p_{\mathrm{acc}}(n, m) = \sum_{t=0}^\infty a_t$ and $p_{\mathrm{acc}}^{(\eta)}(n, m) = \sum_{t=0}^\infty (1-\eta)^t a_t$. Using $0 \le 1 - (1-\eta)^t \le \eta t$ (Bernoulli's inequality) and $a_t \le \Pr[\tau(a^n b^m) = t + 1]$:
$$0 \;\le\; p_{\mathrm{acc}}(n, m) - p_{\mathrm{acc}}^{(\eta)}(n, m) = \sum_{t=0}^\infty \big(1 - (1-\eta)^t\big) a_t \;\le\; \eta \sum_{t=0}^\infty t \Pr[\tau(a^n b^m) = t + 1] \;\le\; \eta \, \mathbb{E}[\tau(a^n b^m)] \;\le\; \eta \, T(n + m). \qquad \square$$

---

We now decouple $(I - (1-\eta)\mathbf{T}_{n,m}) u^{(\eta)} = u_{\mathrm{init}}$ across the single cut between cell $n$ (last $a$) and cell $n + 1$ (first $b$).

Split $\mathcal{V}^{n+m+2} = \mathcal{V}^{n+1} \oplus \mathcal{V}^{m+1}$ into the **left block** $\cent a^n$ (cells $0, \dots, n$) and the **right block** $b^m \$$ (re-indexed as cells $1, \dots, m + 1$, corresponding to global cells $n + 1, \dots, n + m + 1$). Let $T_n^a$ and $T_m^b$ be the restrictions of $\mathbf{T}_{n,m}$ to the left and right blocks (omitting transitions crossing between cell $n$ and cell $n + 1$), and define $\mathcal{M}_n^a(\eta) := I - (1-\eta) T_n^a$ and $\mathcal{M}_m^b(\eta) := I - (1-\eta) T_m^b$. By Lemma 2(2), $\|T_n^a\|_{1\to 1}, \|T_m^b\|_{1\to 1} \le 1$, so $\|(\mathcal{M}_n^a(\eta))^{-1}\|_{1\to 1}, \|(\mathcal{M}_m^b(\eta))^{-1}\|_{1\to 1} \le \eta^{-1}$.

Let $\iota_n^a : \mathcal{V} \to \mathcal{V}^{n+1}$ inject a state into cell $n$ of the left block, $\iota_1^b : \mathcal{V} \to \mathcal{V}^{m+1}$ inject a state into cell $1$ of the right block, and $u_{\mathrm{init}, L} := (\rho_0, 0, \dots, 0) \in \mathcal{V}^{n+1}$. Define the boundary-flux and block-acceptance maps:
\begin{align*}
r_0^{(\eta)}(n) &:= (1-\eta) E_{a, +1} \Big((\mathcal{M}_n^a(\eta))^{-1} u_{\mathrm{init}, L}\Big)_n \in \mathcal{V}, \\
\mathcal{R}_a^{(\eta)}(n)(\ell) &:= (1-\eta) E_{a, +1} \Big((\mathcal{M}_n^a(\eta))^{-1} \iota_n^a(\ell)\Big)_n \quad (\ell \in \mathcal{V}), \\
\mathcal{L}_b^{(\eta)}(m)(r) &:= (1-\eta) E_{b, -1} \Big((\mathcal{M}_m^b(\eta))^{-1} \iota_1^b(r)\Big)_1 \quad (r \in \mathcal{V}), \\
\alpha_a^{(\eta)}(n) &:= \sum_{j=0}^n E_{\sigma_j, \mathrm{acc}}\Big((\mathcal{M}_n^a(\eta))^{-1} u_{\mathrm{init}, L}\Big)_j \in \mathbb{C}, \\
\beta_a^{(\eta)}(n)(\ell) &:= \sum_{j=0}^n E_{\sigma_j, \mathrm{acc}}\Big((\mathcal{M}_n^a(\eta))^{-1} \iota_n^a(\ell)\Big)_j \quad (\ell \in \mathcal{V}), \\
\beta_b^{(\eta)}(m)(r) &:= \sum_{j=1}^{m+1} E_{\sigma_{n+j}, \mathrm{acc}}\Big((\mathcal{M}_m^b(\eta))^{-1} \iota_1^b(r)\Big)_j \quad (r \in \mathcal{V}).
\end{align*}

**Lemma 3 (Exact boundary-flux decoupling and contraction bounds).** *For all $n, m \ge 1$ and $\eta \in (0, 1)$:*
1. *$\|\mathcal{R}_a^{(\eta)}(n)\|_{1\to 1} \le 1 - \eta$, $\|\mathcal{L}_b^{(\eta)}(m)\|_{1\to 1} \le 1 - \eta$, $\|r_0^{(\eta)}(n)\|_1 \le 1 - \eta$, $|\alpha_a^{(\eta)}(n)| \le 1$, $\|\beta_a^{(\eta)}(n)\|_{1\to 1} \le 1$, and $\|\beta_b^{(\eta)}(m)\|_{1\to 1} \le 1$.*
2. *The operator $I - \mathcal{L}_b^{(\eta)}(m) \mathcal{R}_a^{(\eta)}(n)$ on $\mathcal{V}$ is invertible with $\|(I - \mathcal{L}_b^{(\eta)}(m)\mathcal{R}_a^{(\eta)}(n))^{-1}\|_{1\to 1} \le \eta^{-1}$, and*
   $$p_{\mathrm{acc}}^{(\eta)}(n, m) = \alpha_a^{(\eta)}(n) + \beta_a^{(\eta)}(n)(\ell) + \beta_b^{(\eta)}(m)(r), \tag{4}$$
   *where $\ell := \big(I - \mathcal{L}_b^{(\eta)}(m)\mathcal{R}_a^{(\eta)}(n)\big)^{-1} \mathcal{L}_b^{(\eta)}(m)\, r_0^{(\eta)}(n)$ and $r := r_0^{(\eta)}(n) + \mathcal{R}_a^{(\eta)}(n)(\ell)$.*

*Proof.*
For (1), $\mathcal{R}_a^{(\eta)}(n) = \sum_{t=0}^\infty (1-\eta)^{t+1} E_{a,+1} ((T_n^a)^t \iota_n^a(\cdot))_n$ is CP. For any positive semidefinite $\rho \in \mathcal{V}$, set $v^{(t)} := (T_n^a)^t \iota_n^a(\rho) \succeq 0$. Summing (2) over cells $0, \dots, n$ at step $t$ gives
$$\mathrm{Tr}(v^{(t+1)}) + \mathrm{Tr}\big(E_{a,+1} v_n^{(t)}\big) + \sum_{j=0}^n \big(E_{\sigma_j, \mathrm{acc}}(v_j^{(t)}) + E_{\sigma_j, \mathrm{rej}}(v_j^{(t)})\big) = \mathrm{Tr}(v^{(t)}),$$
so $\mathrm{Tr}(E_{a,+1} v_n^{(t)}) \le \mathrm{Tr}(v^{(t)}) - \mathrm{Tr}(v^{(t+1)})$ and $\sum_{j=0}^n E_{\sigma_j, \mathrm{acc}}(v_j^{(t)}) \le \mathrm{Tr}(v^{(t)}) - \mathrm{Tr}(v^{(t+1)})$. Multiplying the first inequality by $(1-\eta)^{t+1}$ and telescoping:
$$\mathrm{Tr}\big(\mathcal{R}_a^{(\eta)}(n)(\rho)\big) \le \sum_{t=0}^\infty (1-\eta)^{t+1}\big(\mathrm{Tr}(v^{(t)}) - \mathrm{Tr}(v^{(t+1)})\big) = (1-\eta)\mathrm{Tr}(v^{(0)}) - \eta \sum_{t=1}^\infty (1-\eta)^t \mathrm{Tr}(v^{(t)}) \le (1-\eta)\mathrm{Tr}(\rho).$$
Multiplying the second inequality by $(1-\eta)^t$ and telescoping gives $0 \le \beta_a^{(\eta)}(n)(\rho) \le \mathrm{Tr}(\rho)$. By Lemma 2(2), $\|\mathcal{R}_a^{(\eta)}(n)\|_{1\to 1} \le 1 - \eta$ and $\|\beta_a^{(\eta)}(n)\|_{1\to 1} \le 1$. Identical telescoping bounds give $\|r_0^{(\eta)}(n)\|_1 \le 1 - \eta$, $|\alpha_a^{(\eta)}(n)| \le 1$, $\|\mathcal{L}_b^{(\eta)}(m)\|_{1\to 1} \le 1 - \eta$, and $\|\beta_b^{(\eta)}(m)\|_{1\to 1} \le 1$.

For (2), $\|\mathcal{L}_b^{(\eta)}(m)\mathcal{R}_a^{(\eta)}(n)\|_{1\to 1} \le (1-\eta)^2 \le 1 - \eta$, so $\|(I - \mathcal{L}_b^{(\eta)}(m)\mathcal{R}_a^{(\eta)}(n))^{-1}\|_{1\to 1} \le \eta^{-1}$ via the Neumann series. Writing $u^{(\eta)} = (u_L, u_R) \in \mathcal{V}^{n+1} \oplus \mathcal{V}^{m+1}$ and setting $r := (1-\eta) E_{a,+1} u_{L, n}$ and $\ell := (1-\eta) E_{b,-1} u_{R, 1}$, the global system $(I - (1-\eta)\mathbf{T}_{n,m}) u^{(\eta)} = u_{\mathrm{init}}$ is equivalent to
$$\mathcal{M}_n^a(\eta) u_L = u_{\mathrm{init}, L} + \iota_n^a(\ell), \qquad \mathcal{M}_m^b(\eta) u_R = \iota_1^b(r).$$
Inverting $\mathcal{M}_n^a(\eta)$ and $\mathcal{M}_m^b(\eta)$ yields $r = r_0^{(\eta)}(n) + \mathcal{R}_a^{(\eta)}(n)(\ell)$ and $\ell = \mathcal{L}_b^{(\eta)}(m)(r)$, giving $\ell = (I - \mathcal{L}_b^{(\eta)}(m)\mathcal{R}_a^{(\eta)}(n))^{-1} \mathcal{L}_b^{(\eta)}(m) r_0^{(\eta)}(n)$ and (4). $\square$

---

## 5. Weierstrass–Puiseux Structure of a Homogeneous Block

We now express the block maps $(r_0^{(\eta)}(n), \mathcal{R}_a^{(\eta)}(n), \alpha_a^{(\eta)}(n), \beta_a^{(\eta)}(n))$ and $(\mathcal{L}_b^{(\eta)}(m), \beta_b^{(\eta)}(m))$ in closed finite-dimensional form using the Weierstrass canonical form over convergent Puiseux series.

**Lemma 4 (Weierstrass–Puiseux decomposition of a homogeneous block).**
*There exist a positive integer $m_a \ge 1$, a radius $\eta_a \in (0, 1)$, a decay constant $\rho_a \in (0, 1)$, real angles $\phi_1, \dots, \phi_r \in \mathbb{R}$ ($r \ge 0$), and constants $p_a, C_a > 0$ (all depending only on $M$) with the following property. Let $\tau_a := \eta^{1/m_a}$. For every integer $n \ge 2D + 2$ and every $\eta \in (0, \eta_a)$, there is an invertible $2D \times 2D$ matrix $C_a(n, \eta)$ satisfying $\|C_a(n, \eta)^{-1}\|_2 \le C_a \eta^{-p_a}$, together with $2D \times D$ input matrices and $D \times 2D$ (or $1 \times 2D$) output matrices expressing $(r_0^{(\eta)}(n), \mathcal{R}_a^{(\eta)}(n), \alpha_a^{(\eta)}(n), \beta_a^{(\eta)}(n))$ via $C_a(n, \eta)^{-1}$, such that:*
1. *Every entry of $C_a(n, \eta)$ and of the input/output matrices is a finite sum of $n$-independent Laurent terms $g(\tau_a)$ together with terms of the form*
   $$g(\tau_a) \cdot \binom{n - 2}{d} \mu(\eta)^{n - 2 - d} \quad \text{or} \quad g(\tau_a) \cdot \binom{n - 1}{d} \mu(\eta)^{n - 1 - d} \qquad (0 \le d < 2D),$$
   *where each $g(\tau_a)$ is a Laurent series in $\tau_a$ convergent on $0 < |\tau_a| < \eta_a^{1/m_a}$ (with pole order at $\tau_a = 0$ bounded by $p_a$), and each $\mu(\eta)$ is either:*
   - *(Type D — decaying) a convergent Puiseux series satisfying $|\mu(\eta)| \le \rho_a < 1$ for all $\eta \in (0, \eta_a)$, or*
   - *(Type U — unit-circle limit) of the form $\mu(\eta) = e^{\pm i \phi_\nu} \exp(h(\tau_a))$ for some $\nu \in \{1, \dots, r\}$, where $h(\tau_a) = \sum_{s \ge 1} c_s \tau_a^s$ is a power series convergent on $|\tau_a| < \eta_a^{1/m_a}$ with $h(0) = 0$.*
2. *An analogous decomposition holds for the right block $(\mathcal{L}_b^{(\eta)}(m), \beta_b^{(\eta)}(m))$ for all $m \ge 2D + 2$ and $\eta \in (0, \eta_b)$, with parameters $m_b \ge 1$, $\eta_b \in (0, 1)$, $\rho_b \in (0, 1)$, angles $\theta_1, \dots, \theta_s \in \mathbb{R}$ ($s \ge 0$), constants $p_b, C_b > 0$, and invertible $2D \times 2D$ matrix $C_b(m, \eta)$ satisfying $\|C_b(m, \eta)^{-1}\|_2 \le C_b \eta^{-p_b}$.*

*Proof.*
**Part 1 (Left block $\cent a^n$).** Fix $n \ge 2D + 2$ and $\eta \in (0, 1)$, and consider the general boundary-forced left-block system $\mathcal{M}_n^a(\eta) u = (b_0, b_1, 0, \dots, 0, b_n)$ with $b_0, b_1, b_n \in \mathcal{V}$. By Lemma 2(1), $I_D - (1-\eta) E_{\cent, 0}$ and $I_D - (1-\eta) E_{a, 0}$ are invertible for every $\eta \in (0, 1)$; set $F_\cent(\eta) := (I_D - (1-\eta) E_{\cent, 0})^{-1}$ and $F_a(\eta) := (I_D - (1-\eta) E_{a, 0})^{-1}$, whose entries lie in $\mathbb{C}(\eta)$. Writing out the cell equations of $\mathcal{M}_n^a(\eta) u = (b_0, b_1, 0, \dots, 0, b_n)$:
- Cell $0$ ($\cent$): $(I_D - (1-\eta) E_{\cent, 0}) u_0 - (1-\eta) E_{a, -1} u_1 = b_0$, which eliminates $u_0$ as
  $$u_0 = F_\cent(\eta)\big(b_0 + (1-\eta) E_{a, -1} u_1\big). \tag{5}$$
- Cell $1$ ($a$): substituting (5) into $(I_D - (1-\eta) E_{a, 0}) u_1 - (1-\eta) E_{\cent, +1} u_0 - (1-\eta) E_{a, -1} u_2 = b_1$ yields
  $$H_1(\eta) u_1 - (1-\eta) E_{a, -1} u_2 = b_1 + (1-\eta) E_{\cent, +1} F_\cent(\eta) b_0, \tag{6}$$
  where $H_1(\eta) := I_D - (1-\eta) E_{a, 0} - (1-\eta)^2 E_{\cent, +1} F_\cent(\eta) E_{a, -1} \in \mathbb{C}(\eta)^{D \times D}$.
- Interior cells $j = 2, \dots, n - 1$ ($a$): setting $A_a(\eta) := (1-\eta) F_a(\eta) E_{a, +1}$ and $B_a(\eta) := (1-\eta) F_a(\eta) E_{a, -1}$,
  $$u_j = A_a(\eta) u_{j-1} + B_a(\eta) u_{j+1} \qquad (2 \le j \le n - 1). \tag{7}$$
- Cell $n$ ($a$):
  $$\big(I_D - (1-\eta) E_{a, 0}\big) u_n - (1-\eta) E_{a, +1} u_{n-1} = b_n. \tag{8}$$

Set $w_j := \binom{u_j}{u_{j-1}} \in \mathcal{V}^2 \cong \mathbb{C}^{2D}$ for $j = 2, \dots, n$, and define the $2D \times 2D$ companion matrices over $\mathbb{C}(\eta)$:
$$M_a(\eta) := \begin{pmatrix} B_a(\eta) & 0 \\ 0 & I_D \end{pmatrix}, \qquad N_a(\eta) := \begin{pmatrix} I_D & -A_a(\eta) \\ I_D & 0 \end{pmatrix}.$$
A sequence $w_2, \dots, w_n \in \mathbb{C}^{2D}$ satisfies $M_a(\eta) w_{j+1} = N_a(\eta) w_j$ for all $j = 2, \dots, n - 1$ if and only if $(w_{j+1})_{\mathrm{bot}} = (w_j)_{\mathrm{top}}$ (consistency) and $B_a(\eta) (w_{j+1})_{\mathrm{top}} = (w_j)_{\mathrm{top}} - A_a(\eta) (w_j)_{\mathrm{bot}}$ (equation (7)).

**Step 1: Regularity and absence of unit-circle eigenvalues for every $\eta \in (0, 1)$.**
For any $z \in \mathbb{C}^*$ and $\eta \in (0, 1)$, block row elimination on $z M_a(\eta) - N_a(\eta) = \begin{pmatrix} z B_a(\eta) - I_D & A_a(\eta) \\ -I_D & z I_D \end{pmatrix}$ gives
$$\det\big(z M_a(\eta) - N_a(\eta)\big) = \det\big(z^2 B_a(\eta) - z I_D + A_a(\eta)\big).$$
For any $z = e^{i\theta}$ ($\theta \in \mathbb{R}$) and any $\eta \in (0, 1)$,
$$z^2 B_a(\eta) - z I_D + A_a(\eta) = -z F_a(\eta)\Big(I_D - (1-\eta)\big(E_{a, 0} + e^{-i\theta} E_{a, +1} + e^{i\theta} E_{a, -1}\big)\Big).$$
By Lemma 2(1), $\|(1-\eta)(E_{a,0} + e^{-i\theta} E_{a,+1} + e^{i\theta} E_{a,-1})\|_{1 \to 1} \le 1 - \eta < 1$, so the matrix on the right is invertible. Therefore:
$$\det\big(z M_a(\eta) - N_a(\eta)\big) \neq 0 \qquad \forall z \in \mathbb{C} \text{ with } |z| = 1,\; \forall \eta \in (0, 1). \tag{9}$$
Evaluating (9) at $z = 1$ proves that the matrix pencil $z M_a(\eta) - N_a(\eta)$ is **regular** over $\mathbb{C}(\eta)$ (even if the $\eta = 0$ pencil is identically singular, e.g., due to a 2-cell periodic loop).

**Step 2: Weierstrass canonical form over convergent Puiseux series.**
Let $K / \mathbb{C}(\eta)$ be the finite splitting field of the nonzero polynomial $\det(z M_a(\eta) - N_a(\eta)) \in \mathbb{C}(\eta)[z]$. By the Newton–Puiseux theorem, there exist a positive integer $m_a \ge 1$ and a radius $\eta'_a \in (0, 1)$ such that $K$ embeds into the field of Laurent series in $\tau_a = \eta^{1/m_a}$ convergent on the punctured disk $0 < |\tau_a| < (\eta'_a)^{1/m_a}$ (each element of $K$ having only finitely many negative powers of $\tau_a$).

Because the Weierstrass canonical form of a regular matrix pencil over any field is constructed using only rational operations over the splitting field of its determinant (see Gantmacher, *The Theory of Matrices*, Vol. 2, Ch. XII), there exist $P_a(\eta), Q_a(\eta) \in \mathrm{GL}_{2D}(K)$ such that
$$P_a(\eta)\big(z M_a(\eta) - N_a(\eta)\big) Q_a(\eta) = (z I_{r_1} - J_<(\eta)) \;\oplus\; (z I_{r_2} - J_>(\eta)) \;\oplus\; (z N_\infty(\eta) - I_{r_3}), \tag{10}$$
where $r_1 + r_2 + r_3 = 2D$, $N_\infty(\eta)$ is strictly upper-triangular nilpotent ($N_\infty^{r_3} = 0$), and $J_<(\eta), J_>(\eta)$ are in Jordan normal form over $K$. For every finite generalized eigenvalue $\mu(\eta) \in K$ of the pencil, the real convergent Laurent series $|\mu(\eta)|^2 - 1 = \mu(\eta)\overline{\mu(\eta)} - 1$ (for real $\tau_a > 0$) cannot vanish identically by (9); hence it has a unique nonzero leading term $c \tau_a^\gamma$ ($c \in \mathbb{R}^*$) and therefore maintains constant sign on $(0, \eta_a)$ for a sufficiently small $\eta_a \in (0, \eta'_a]$. Placing all Jordan blocks with $|\mu(\eta)| < 1$ on $(0, \eta_a)$ into $J_<(\eta)$ and all Jordan blocks with $|\mu(\eta)| > 1$ on $(0, \eta_a)$ into $J_>(\eta)$, notice that:
- $J_>(\eta)$, $I_{r_1} - J_<(\eta)$, and $I_{r_2} - J_>(\eta)^{-1}$ are all invertible over $K$ (since no eigenvalue equals $0$ in $J_>$ or $1$ in $J_<, J_>^{-1}$);
- shrinking $\eta_a > 0$ further, all finitely many entries of $P_a, P_a^{-1}, Q_a, Q_a^{-1}, J_<, J_>, J_>^{-1}, (I - J_<)^{-1}, (I - J_>^{-1})^{-1}, F_\cent, F_a, H_1$ converge on $0 < \tau_a < \eta_a^{1/m_a}$.

Every eigenvalue $\mu(\eta)$ of $J_<(\eta)$ and every inverted eigenvalue $\tilde{\mu}(\eta) := \mu(\eta)^{-1}$ of $J_>(\eta)^{-1}$ satisfies $|\mu(\eta)| < 1$ (resp. $|\tilde{\mu}(\eta)| < 1$) on $(0, \eta_a)$, so its convergent Laurent series in $\tau_a$ has no negative powers of $\tau_a$ and approaches a limit $\mu_0 \in \mathbb{C}$ with $|\mu_0| \le 1$ as $\tau_a \to 0^+$:
- If $|\mu_0| < 1$, shrinking $\eta_a$ yields $|\mu(\eta)| \le \rho_a < 1$ on $(0, \eta_a)$ for a constant $\rho_a \in (0, 1)$ (Type D).
- If $|\mu_0| = 1$, write $\mu_0 = e^{i \phi_\nu}$ ($\phi_\nu \in \mathbb{R}$); then $\mu(\eta) = e^{i \phi_\nu}(1 + \sum_{s \ge 1} \alpha_s \tau_a^s)$, and shrinking $\eta_a$ so $|\sum_{s \ge 1} \alpha_s \tau_a^s| < 1/2$ on $(0, \eta_a)$, the convergent power series $h(\tau_a) := \log(1 + \sum_{s \ge 1} \alpha_s \tau_a^s)$ satisfies $h(0) = 0$ and $\mu(\eta) = e^{i \phi_\nu} \exp(h(\tau_a))$ (Type U).

**Step 3: Explicit Jordan-block powers and exact $2D \times 2D$ boundary system.**
For any Jordan block $J_b(\mu) = \mu I_b + S_b$ of size $b \le 2D$ in $J_<(\eta)$ (where $S_b$ is the $b \times b$ superdiagonal shift, $S_b^b = 0$) and any integer $k \ge 2D$ (so $k - d \ge 1$ for $0 \le d < b$, avoiding $0^0$ even if $\mu \equiv 0$):
$$(J_b(\mu))^k = \sum_{d = 0}^{b - 1} \binom{k}{d} \mu(\eta)^{k - d} S_b^d.$$
For any Jordan block $J_b(\mu)$ of size $b \le 2D$ in $J_>(\eta)$ (with $\tilde{\mu}(\eta) := \mu(\eta)^{-1}$ satisfying $|\tilde{\mu}(\eta)| < 1$), its inverse is $J_b(\mu)^{-1} = \tilde{\mu}(\eta) I_b + N_b(\eta)$, where $N_b(\eta) := \sum_{t = 1}^{b - 1} (-1)^t \tilde{\mu}(\eta)^{t + 1} S_b^t$ commutes with $\tilde{\mu}(\eta) I_b$, satisfies $N_b(\eta)^b = 0$, and has entries analytic at $\tau_a = 0$. Therefore, for every integer $k \ge 2D$:
$$(J_b(\mu))^{-k} = \big(\tilde{\mu}(\eta) I_b + N_b(\eta)\big)^k = \sum_{d = 0}^{b - 1} \binom{k}{d} \tilde{\mu}(\eta)^{k - d} N_b(\eta)^d.$$
Thus every entry of $J_<(\eta)^{k}$ and $J_>(\eta)^{-k}$ ($k \in \{n - 2, n - 1\}$) is a finite sum of $g(\tau_a) \binom{k}{d} \mu(\eta)^{k - d}$ ($0 \le d < 2D$) with $\mu(\eta)$ of Type D or Type U!

Now set $w_j = Q_a(\eta) y_j$ ($2 \le j \le n$) and split $y_j = (y_j^{(1)}, y_j^{(2)}, y_j^{(3)})^T \in \mathbb{C}^{r_1} \oplus \mathbb{C}^{r_2} \oplus \mathbb{C}^{r_3}$. Equating powers of $z$ in (10) gives $P_a M_a Q_a = I_{r_1} \oplus I_{r_2} \oplus N_\infty$ and $P_a N_a Q_a = J_< \oplus J_> \oplus I_{r_3}$, so $M_a w_{j+1} = N_a w_j$ ($2 \le j \le n - 1$) decouples into $y_{j+1}^{(1)} = J_< y_j^{(1)}$, $y_{j+1}^{(2)} = J_> y_j^{(2)}$, and $N_\infty y_{j+1}^{(3)} = y_j^{(3)}$. Parameterizing by $x = (x^{(1)}, x^{(2)}, x^{(3)})^T := (y_2^{(1)}, y_n^{(2)}, y_n^{(3)})^T \in \mathbb{C}^{2D}$, the unique general solution is
$$y_j^{(1)} = J_<^{j - 2} x^{(1)}, \qquad y_j^{(2)} = J_>^{-(n - j)} x^{(2)}, \qquad y_j^{(3)} = N_\infty^{n - j} x^{(3)} \qquad (2 \le j \le n). \tag{11}$$
Because $n \ge 2D + 2 \ge r_3 + 2$, we have $N_\infty^{n - 2} = 0$, hence
$$w_2 = Q_a(\eta)\,\mathrm{diag}\big(I_{r_1},\; J_>^{-(n - 2)},\; 0_{r_3}\big)\, x, \qquad w_n = Q_a(\eta)\,\mathrm{diag}\big(J_<^{n - 2},\; I_{r_2},\; I_{r_3}\big)\, x.$$
Writing the boundary equations (6) and (8) as $L_a(\eta) w_2 = b_1 + (1-\eta) E_{\cent,+1} F_\cent(\eta) b_0$ and $R_a(\eta) w_n = b_n$ with
$$L_a(\eta) := \big[\, -(1-\eta) E_{a,-1} \;\big|\; H_1(\eta) \,\big], \qquad R_a(\eta) := \big[\, I_D - (1-\eta) E_{a,0} \;\big|\; -(1-\eta) E_{a,+1} \,\big],$$
we obtain the $2D \times 2D$ system
$$C_a(n, \eta)\, x = \begin{pmatrix} b_1 + (1-\eta) E_{\cent,+1} F_\cent(\eta) b_0 \\ b_n \end{pmatrix}, \qquad C_a(n, \eta) := \begin{pmatrix} L_a(\eta) Q_a(\eta)\,\mathrm{diag}(I_{r_1}, J_>^{-(n-2)}, 0_{r_3}) \\ R_a(\eta) Q_a(\eta)\,\mathrm{diag}(J_<^{n-2}, I_{r_2}, I_{r_3}) \end{pmatrix}. \tag{12}$$

**Step 4: Invertibility of $C_a(n, \eta)$ and polynomial inverse norm bound.**
Set $b_0 = 0$ and take arbitrary $(b_1, b_n) \in \mathcal{V}^2$. Any solution $x \in \mathbb{C}^{2D}$ to $C_a(n, \eta) x = (b_1, b_n)$ generates $w_j = Q_a(\eta) y_j$ via (11) satisfying $M_a w_{j+1} = N_a w_j$; setting $u_1 := (w_2)_{\mathrm{bot}}$, $u_j := (w_j)_{\mathrm{top}}$ ($2 \le j \le n$), and $u_0 := (1-\eta) F_\cent(\eta) E_{a,-1} u_1$ yields a solution $u$ of $\mathcal{M}_n^a(\eta) u = (0, b_1, 0, \dots, 0, b_n)$. Conversely, the unique solution $u = (\mathcal{M}_n^a(\eta))^{-1}(0, b_1, 0, \dots, 0, b_n)$ defines $w_j = (u_j, u_{j-1})^T$ and $y_j = Q_a(\eta)^{-1} w_j$ solving (11) and (12). This bijection proves $C_a(n, \eta)$ is invertible, and since $\|(\mathcal{M}_n^a(\eta))^{-1}\|_{1\to 1} \le \eta^{-1}$, we have $\sum_{j=0}^n \|u_j\|_1 \le \eta^{-1}(\|b_1\|_1 + \|b_n\|_1)$. Because $x^{(1)} = (Q_a(\eta)^{-1} w_2)^{(1)}$ and $(x^{(2)}, x^{(3)}) = (Q_a(\eta)^{-1} w_n)^{(2, 3)}$,
$$\|x\|_2^2 = \|x^{(1)}\|_2^2 + \|x^{(2)}\|_2^2 + \|x^{(3)}\|_2^2 \;\le\; \|Q_a(\eta)^{-1}\|_2^2 \big(\|w_2\|_2^2 + \|w_n\|_2^2\big).$$
By equivalence of $\|\cdot\|_1$ and $\|\cdot\|_2$ on $\mathcal{V} \cong \mathbb{C}^D$ and the finite pole order of $Q_a(\eta)^{-1}$ at $\tau_a = 0$, we conclude $\|C_a(n, \eta)^{-1}\|_2 \le C_a \eta^{-p_a}$ (choosing $p_a$ large enough to bound both this exponent and the pole orders of all finitely many Laurent series in $C_a$ and the input/output maps).

**Step 5: Outputs and closed-form interior acceptance sum.**
Taking $(b_0, b_1, b_n) = (\rho_0, 0, 0)$ yields $(r_0^{(\eta)}(n), \alpha_a^{(\eta)}(n))$ and $(b_0, b_1, b_n) = (0, 0, \ell)$ yields $(\mathcal{R}_a^{(\eta)}(n), \beta_a^{(\eta)}(n))$, via:
- $r = (1-\eta) E_{a,+1} u_n = (1-\eta) E_{a,+1} \Pi_{\mathrm{top}} w_n$;
- $u_1 = \Pi_{\mathrm{bot}} w_2$ and $u_0 = F_\cent(\eta)(b_0 + (1-\eta) E_{a,-1} u_1)$;
- summing (11) over $j = 2, \dots, n$ (using $N_\infty^{n - 1} = 0$ since $n - 1 \ge 2D + 1 > r_3$):
  $$\sum_{j = 2}^n w_j = Q_a(\eta)\,\mathrm{diag}\Big((I - J_<)^{-1}(I - J_<^{n-1}),\; (I - J_>^{-1})^{-1}(I - J_>^{-(n-1)}),\; (I - N_\infty)^{-1}\Big)\, x, \tag{13}$$
  giving total left-block acceptance $E_{\cent, \mathrm{acc}}(u_0) + E_{a, \mathrm{acc}}(u_1) + E_{a, \mathrm{acc}}(\Pi_{\mathrm{top}} \sum_{j=2}^n w_j)$.

**Part 2 (Right block $b^m \$$).**
Re-indexing global cells $n + 1, \dots, n + m + 1$ as $1, \dots, m + 1$ (with $\$$ at cell $m + 1$), the system $\mathcal{M}_m^b(\eta) v = (b_1, 0, \dots, 0, b_m, 0)$ satisfies:
- Cell $m + 1$ ($\$$): $v_{m+1} = F_\$(\eta)((1-\eta) E_{b, +1} v_m)$, where $F_\$(\eta) := (I_D - (1-\eta) E_{\$, 0})^{-1}$;
- Cell $m$ ($b$): $H_m(\eta) v_m - (1-\eta) E_{b, +1} v_{m-1} = b_m$, where $H_m(\eta) := I_D - (1-\eta) E_{b, 0} - (1-\eta)^2 E_{\$, -1} F_\$(\eta) E_{b, +1}$;
- Interior cells $j = 2, \dots, m - 1$ ($b$): $v_j = A_b(\eta) v_{j-1} + B_b(\eta) v_{j+1}$;
- Cell $1$ ($b$): $(I_D - (1-\eta) E_{b, 0}) v_1 - (1-\eta) E_{b, -1} v_2 = b_1$.
With $\tilde{w}_j = (v_j, v_{j-1})^T$ ($2 \le j \le m$), $L_b(\eta) := [-(1-\eta) E_{b,-1} \mid I_D - (1-\eta) E_{b,0}]$, and $R_b(\eta) := [H_m(\eta) \mid -(1-\eta) E_{b,+1}]$, Steps 1–5 apply identically (setting $(b_1, b_m) = (r, 0)$ to extract $\ell = (1-\eta) E_{b,-1} v_1$ and total right-block acceptance $E_{b,\mathrm{acc}}(v_1) + E_{b,\mathrm{acc}}(\Pi_{\mathrm{top}} \sum_{j=2}^m \tilde{w}_j) + E_{\$,\mathrm{acc}}(v_{m+1})$). $\square$

---

## 6. Uniform Rational–Trigonometric Approximation for Subexponential Time

Define $\widetilde{T}(n) := \max_{N \le 3n} T(N)$. Since $\lim_{N \to \infty} \frac{\log_2 T(N)}{N} = 0$, we also have $\widetilde{T}(n) = 2^{o(n)}$ (for any $\alpha > 0$, $T(N) \le 2^{\alpha N}$ for all $N \ge N_\alpha$, so $\widetilde{T}(n) \le \max(\max_{N < N_\alpha} T(N), 2^{3\alpha n})$). Set
$$\eta(n) := \min\left(2^{-\sqrt{n}},\; \frac{1}{n \, \max(\widetilde{T}(n), 1)}\right), \qquad m_* := \mathrm{lcm}(m_a, m_b), \qquad \tau_*(n) := \eta(n)^{1/m_*}. \tag{14}$$
Then $\tau_a = \tau_*^{m_*/m_a}$ and $\tau_b = \tau_*^{m_*/m_b}$ are positive integer powers of $\tau_*$, and as $n \to \infty$:
1. $\eta(n) \, \widetilde{T}(n) \le \frac{1}{n} \to 0$;
2. $\tau_*(n) \le 2^{-\sqrt{n}/m_*}$, so $n^R \tau_*(n) \to 0$ for every fixed $R > 0$;
3. $\eta(n) = 2^{-o(n)}$, so $\tau_*(n)^{-R} \rho^n \to 0$ for every fixed $R > 0$ and every $\rho \in (0, 1)$.

**Lemma 5 (Uniform rational–trigonometric approximation on $\frac{n}{2} \le m \le 2n$).**
*There exist fixed polynomials $A, B \in \mathbb{C}[n, m, \tau_*, z_{a,1}^{\pm 1}, \dots, z_{a,r}^{\pm 1}, z_{b,1}^{\pm 1}, \dots, z_{b,s}^{\pm 1}]$ and an integer $n_0 \ge 4D + 4$ such that for every integer $n \ge n_0$ and every integer $m \in [n/2, 2n]$:*
1. *$B\big(n, m, \tau_*(n);\; e^{i n \boldsymbol{\phi}}, e^{i m \boldsymbol{\theta}}\big) \neq 0$, and*
2. *$\displaystyle \left|\frac{A\big(n, m, \tau_*(n);\; e^{i n \boldsymbol{\phi}}, e^{i m \boldsymbol{\theta}}\big)}{B\big(n, m, \tau_*(n);\; e^{i n \boldsymbol{\phi}}, e^{i m \boldsymbol{\theta}}\big)} - p_{\mathrm{acc}}(n, m)\right| \;\le\; \frac{2}{n}$.*

*Proof.*
Let $p_* := \max(p_a, p_b)$, $\rho_* := \max(\rho_a, \rho_b) \in (0, 1)$, and let $p_{\mathrm{tot}} \ge 1$ bound all pole orders (in $\tau_*$) of the combined Laurent series appearing in $C_a, C_b$ and the input/output matrices of Lemma 4. Fix the truncation order
$$K := 4 p_{\mathrm{tot}} + 4 m_* (p_* + 2) + 10.$$
For $n \ge 4D + 4$ (so $m \ge n/2 \ge 2D + 2$) and $\eta = \eta(n)$ (with $n$ large enough that $\eta(n) < \min(\eta_a, \eta_b)$):
- Replace every Type D decaying mode $\mu(\eta)^{n - c}$ or $\mu'(\eta)^{m - c}$ by $0$. Since $m \ge n/2$, the entrywise error is $O(n^{2D} \rho_*^{n/2})$.
- Truncate every convergent Laurent series $g(\tau_*)$ at degree $K$ in $\tau_*$, incurring error $O(\tau_*^{K+1})$.
- For every Type U unit-circle-limit mode $\mu(\eta) = e^{\pm i \phi_\nu} \exp(h(\tau_a))$ (with $h(0) = 0$), let $h^{(K)}(\tau_*)$ be the truncation of $h(\tau_a)$ at $\tau_*^K$, and replace $\exp((n - c) h(\tau_a))$ by the polynomial $\sum_{j=0}^K \frac{((n - c) h^{(K)}(\tau_*))^j}{j!}$ (and analogously for $b^m$ with $m - c \le 2n$). Because $|(n - c) h(\tau_a)| = O(n \tau_*) \to 0$ and $|(m - c) h'(\tau_b)| = O(n \tau_*) \to 0$, Taylor's theorem gives entrywise error $O(n \tau_*^{K+1} + (n \tau_*)^{K+1})$.

Denote the resulting truncated matrices and maps by $\widehat{C}_a, \widehat{C}_b, \widehat{r}_0, \widehat{\mathcal{R}}_a, \widehat{\mathcal{L}}_b, \widehat{\alpha}_a, \widehat{\beta}_a, \widehat{\beta}_b$. Every entry of $\widehat{C}_a, \widehat{C}_b$ and the pre-inversion input/output matrices is a fixed Laurent polynomial in $(n, m, \tau_*, e^{i n \boldsymbol{\phi}}, e^{i m \boldsymbol{\theta}})$.

By properties (2)–(3) of $\tau_*(n)$ and our choice of $K$, uniformly over $m \in [n/2, 2n]$:
$$\|\widehat{C}_a - C_a\|_2 \;\le\; O\Big(\tau_*^{-p_{\mathrm{tot}}} n^{2D}\big(\rho_*^{n/2} + n^{K+1} \tau_*^{K+1}\big)\Big) = o\big(\tau_*^{3 p_{\mathrm{tot}} + 4 m_* (p_* + 2)}\big).$$
Since $\|C_a^{-1}\|_2 \le C_a \eta^{-p_a} \le C_a \tau_*^{-m_* p_*}$, we have $\|C_a^{-1}\|_2 \|\widehat{C}_a - C_a\|_2 = o(1) \le 1/2$ for all large $n$; hence $\widehat{C}_a$ is invertible and $\|\widehat{C}_a^{-1} - C_a^{-1}\|_2 \le 2 \|C_a^{-1}\|_2^2 \|\widehat{C}_a - C_a\|_2 = o(\tau_*^{3 p_{\mathrm{tot}} + 2 m_* p_* + 8 m_*})$. Combining this with the $O(n^{2D}\tau_*^{-p_{\mathrm{tot}}})$ norm bounds (or $O(n^{4D}\tau_*^{-p_{\mathrm{tot}}})$ in the quadratic scaling of Corollary 3(3), absorbed since $n^{4D}\tau_* = o(1)$) and $o(\tau_*^{3 p_{\mathrm{tot}} + 4 m_*(p_* + 2)})$ truncation errors of the input/output maps (and performing the identical estimate for the right block $\widehat{C}_b$) yields
$$\|\widehat{r}_0 - r_0\|_1,\; \|\widehat{\mathcal{R}}_a - \mathcal{R}_a\|_{1\to 1},\; \|\widehat{\mathcal{L}}_b - \mathcal{L}_b\|_{1\to 1},\; |\widehat{\alpha}_a - \alpha_a|,\; \|\widehat{\beta}_a - \beta_a\|_{1\to 1},\; \|\widehat{\beta}_b - \beta_b\|_{1\to 1} \;=\; o(\eta^3)$$
uniformly over $m \in [n/2, 2n]$ (since $\eta^3 = \tau_*^{3 m_*}$ and every residual exponent exceeds $8 m_*$).

By Lemma 3, $\|(I - \mathcal{L}_b \mathcal{R}_a)^{-1}\|_{1\to 1} \le \eta^{-1}$ and all block operators/vectors have norm $\le 1$. Thus $\|\widehat{\mathcal{L}}_b \widehat{\mathcal{R}}_a - \mathcal{L}_b \mathcal{R}_a\|_{1\to 1} = o(\eta^3)$, so for all sufficiently large $n$:
- $I - \widehat{\mathcal{L}}_b \widehat{\mathcal{R}}_a$ is invertible with $\|(I - \widehat{\mathcal{L}}_b \widehat{\mathcal{R}}_a)^{-1} - (I - \mathcal{L}_b \mathcal{R}_a)^{-1}\|_{1\to 1} \le 2 \eta^{-2} \cdot o(\eta^3) = o(\eta)$;
- setting $\widehat{\ell} := (I - \widehat{\mathcal{L}}_b \widehat{\mathcal{R}}_a)^{-1} \widehat{\mathcal{L}}_b \widehat{r}_0$, $\widehat{r} := \widehat{r}_0 + \widehat{\mathcal{R}}_a \widehat{\ell}$, and $\widehat{p}_{\mathrm{acc}}(n, m) := \widehat{\alpha}_a + \widehat{\beta}_a(\widehat{\ell}) + \widehat{\beta}_b(\widehat{r})$, we obtain $|\widehat{p}_{\mathrm{acc}}(n, m) - p_{\mathrm{acc}}^{(\eta(n))}(n, m)| = o(\eta(n)) \le \frac{1}{n}$ uniformly over $m \in [n/2, 2n]$.

Combined with Lemma 2(3) ($|p_{\mathrm{acc}}(n, m) - p_{\mathrm{acc}}^{(\eta(n))}(n, m)| \le \eta(n) T(n + m) \le \eta(n) \widetilde{T}(n) \le \frac{1}{n}$), this gives $|\widehat{p}_{\mathrm{acc}}(n, m) - p_{\mathrm{acc}}(n, m)| \le \frac{2}{n}$. Finally, expressing $\widehat{C}_a^{-1}$, $\widehat{C}_b^{-1}$, and $(I - \widehat{\mathcal{L}}_b \widehat{\mathcal{R}}_a)^{-1}$ by Cramer's rule and multiplying numerator and denominator by a single fixed power $\tau_*^{S_0}$ to clear negative powers of $\tau_*$ produces polynomials $A, B \in \mathbb{C}[n, m, \tau_*, \mathbf{z}_a^{\pm 1}, \mathbf{z}_b^{\pm 1}]$ with $B = \tau_*^{S_0} (\det \widehat{C}_a)^{k_1} (\det \widehat{C}_b)^{k_2} \det(I - \widehat{\mathcal{L}}_b \widehat{\mathcal{R}}_a) \neq 0$ for all $n \ge n_0$ and $m \in [n/2, 2n]$, and $\widehat{p}_{\mathrm{acc}}(n, m) = A / B$. $\square$

---

## 7. Torus-Closure Density and Continuity Contradiction

**Lemma 6 (Connected torus subgroup and ratio-prescribed density).**
*Let $G_a := \overline{\{e^{i n \boldsymbol{\phi}} : n \in \mathbb{Z}\}} \le \mathbb{T}^r$ and $G_b := \overline{\{e^{i m \boldsymbol{\theta}} : m \in \mathbb{Z}\}} \le \mathbb{T}^s$ (with $\mathbb{T}^0 = \{1\}$). Let $Z_a := G_a^\circ$ and $Z_b := G_b^\circ$ be their identity connected components.*
1. *There exist integers $u \in \{0, \dots, r\}$, $v \in \{0, \dots, s\}$, $L \ge 1$, and Lie group isomorphisms (monomial maps) $\psi_a : \mathbb{T}^u \xrightarrow{\sim} Z_a$ and $\psi_b : \mathbb{T}^v \xrightarrow{\sim} Z_b$ such that $e^{i k L \boldsymbol{\phi}} \in Z_a$ and $e^{i k L \boldsymbol{\theta}} \in Z_b$ for all $k \in \mathbb{N}$, and the forward semigroups $\{e^{i k L \boldsymbol{\phi}} : k \in \mathbb{N}\}$ and $\{e^{i k L \boldsymbol{\theta}} : k \in \mathbb{N}\}$ are dense in $Z_a$ and $Z_b$, respectively.*
2. *For every $\lambda > 0$ and every $(\mathbf{z}_a^*, \mathbf{z}_b^*) \in Z_a \times Z_b$, there exists a sequence $(n_j, m_j) \in (L \mathbb{N})^2$ with $n_j \to \infty$, $m_j / n_j \to \lambda$, and $(e^{i n_j \boldsymbol{\phi}}, e^{i m_j \boldsymbol{\theta}}) \to (\mathbf{z}_a^*, \mathbf{z}_b^*)$. Likewise, there exists $(n_j, m_j) \in (L \mathbb{N})^2$ with $n_j \to \infty$, $m_j / n_j^2 \to \lambda$, and $(e^{i n_j \boldsymbol{\phi}}, e^{i m_j \boldsymbol{\theta}}) \to (\mathbf{z}_a^*, \mathbf{z}_b^*)$.*

*Proof.*
For (1), $G_a$ is a closed subgroup of the compact abelian Lie group $\mathbb{T}^r$, so its identity component $Z_a = G_a^\circ$ is a compact connected abelian Lie group (hence isomorphic to $\mathbb{T}^u$ via a monomial homomorphism $\psi_a$, where each coordinate of $\psi_a(\mathbf{w}_a)$ is a Laurent monomial in $\mathbf{w}_a$), and the quotient $G_a / Z_a$ is finite of order $L_a \ge 1$. Similarly $Z_b \cong \mathbb{T}^v$ via a monomial isomorphism $\psi_b$ and $|G_b / Z_b| = L_b \ge 1$. Set $L := \mathrm{lcm}(L_a, L_b)$. Then $g_a := e^{i L \boldsymbol{\phi}} \in Z_a$, and $\overline{\langle g_a \rangle}$ is a closed subgroup of finite index in $G_a$, hence open in $Z_a$; since $Z_a$ is connected, $\overline{\langle g_a \rangle} = Z_a$. Because $Z_a$ is compact, the closure $H := \overline{\{g_a^k : k \in \mathbb{N}\}}$ is a closed subsemigroup of a compact group and hence a subgroup: by compactness, $\{g_a^k : k \ge 1\}$ has a Cauchy subsequence $g_a^{k_j}$, so $g_a^{k_{j+1} - k_j} \to 1$; hence for any $k \ge 1$, taking $k_{j+1} - k_j > k$ yields $g_a^{-k} = \lim g_a^{k_{j+1} - k_j - k} \in H$. Thus $H = \overline{\langle g_a \rangle} = Z_a$, and identically $\overline{\{e^{i k L \boldsymbol{\theta}} : k \in \mathbb{N}\}} = Z_b$.

For (2), fix $\lambda > 0$ and $(\mathbf{z}_a^*, \mathbf{z}_b^*) \in Z_a \times Z_b$. By (1) and compactness of $Z_b$, for every integer $j \ge 1$ there exists $K_j \in \mathbb{N}$ such that $\{e^{i k L \boldsymbol{\theta}} : 0 \le k \le K_j\}$ is $(1/j)$-dense in $Z_b$ (in Euclidean norm on $\mathbb{C}^s$). By (1), choose $n_j \in L \mathbb{N}$ with $n_j \ge \max(j, j L K_j)$ such that $\|e^{i n_j \boldsymbol{\phi}} - \mathbf{z}_a^*\| \le 1/j$. Setting $m_j^{(0)} := L \lfloor \lambda n_j / L \rfloor \in L \mathbb{N}$, multiplication by $e^{i m_j^{(0)} \boldsymbol{\theta}}$ is an isometry of $Z_b$, so $\{e^{i (m_j^{(0)} + k L) \boldsymbol{\theta}} : 0 \le k \le K_j\}$ is also $(1/j)$-dense in $Z_b$. Pick $k_j \in \{0, \dots, K_j\}$ so that $m_j := m_j^{(0)} + k_j L \in L \mathbb{N}$ satisfies $\|e^{i m_j \boldsymbol{\theta}} - \mathbf{z}_b^*\| \le 1/j$. Since $-L < m_j - \lambda n_j \le L K_j$,
$$\left|\frac{m_j}{n_j} - \lambda\right| \;\le\; \frac{L + L K_j}{n_j} \;\le\; \frac{L + 1}{j} \;\longrightarrow\; 0 \qquad (j \to \infty).$$
For the quadratic scaling $m_j / n_j^2 \to \lambda$, replace $m_j^{(0)}$ by $L \lfloor \lambda n_j^2 / L \rfloor$; then $|m_j / n_j^2 - \lambda| \le (L + L K_j) / n_j^2 \le (L + 1) / (j n_j) \to 0$. $\square$

---

*Proof of Theorem 1.*
Pull back the polynomials $A, B$ from Lemma 5 along the monomial isomorphism $(\psi_a, \psi_b) : \mathbb{T}^u \times \mathbb{T}^v \xrightarrow{\sim} Z_a \times Z_b$ to obtain elements
$$\tilde{A}, \tilde{B} \in \mathbb{C}\big[n, m, \tau_*, \mathbf{w}_a^{\pm 1}, \mathbf{w}_b^{\pm 1}\big],$$
where $\tilde{A}(n, m, \tau_*; \mathbf{w}) := A(n, m, \tau_*; \psi_a(\mathbf{w}_a), \psi_b(\mathbf{w}_b))$ and similarly for $\tilde{B}$.

First, neither $\tilde{B}$ nor $\tilde{A}$ is identically zero in the integral domain $\mathbb{C}[n, m, \tau_*, \mathbf{w}^{\pm 1}]$. Indeed, for any $n \in L\mathbb{N}$ with $n \ge \max(n_0, \lceil 4 / \delta_0 \rceil)$, taking $m = n \in L\mathbb{N}$ gives $(e^{i n \boldsymbol{\phi}}, e^{i n \boldsymbol{\theta}}) \in Z_a \times Z_b$, so there is a unique $\mathbf{w} \in \mathbb{T}^u \times \mathbb{T}^v$ with $(\psi_a(\mathbf{w}_a), \psi_b(\mathbf{w}_b)) = (e^{i n \boldsymbol{\phi}}, e^{i n \boldsymbol{\theta}})$; by Lemma 5, $\tilde{B}(n, n, \tau_*(n); \mathbf{w}) \neq 0$, and since $a^n b^n \in L_{\mathrm{ge}}$,
$$\operatorname{Re}\!\left(\frac{\tilde{A}(n, n, \tau_*(n); \mathbf{w})}{\tilde{B}(n, n, \tau_*(n); \mathbf{w})}\right) \;\ge\; p_{\mathrm{acc}}(n, n) - \frac{2}{n} \;\ge\; \frac{1}{2} + \delta_0 - \frac{\delta_0}{2} \;>\; 0,$$
so $\tilde{A}(n, n, \tau_*(n); \mathbf{w}) \neq 0$ as well.

Expand $\tilde{A}$ and $\tilde{B}$ in powers of $\tau_*$:
$$\tilde{A}(n, m, \tau_*; \mathbf{w}) = \sum_{r = r_A}^{R_A} \tau_*^r \, \tilde{A}^{(r)}(n, m; \mathbf{w}), \qquad \tilde{B}(n, m, \tau_*; \mathbf{w}) = \sum_{r = r_B}^{R_B} \tau_*^r \, \tilde{B}^{(r)}(n, m; \mathbf{w}),$$
where $r_A, r_B \ge 0$ are the **minimum** exponents of $\tau_*$ with $\tilde{A}^{(r_A)} \not\equiv 0$ and $\tilde{B}^{(r_B)} \not\equiv 0$ in $\mathbb{C}[n, m, \mathbf{w}^{\pm 1}]$. Next decompose $\tilde{A}^{(r_A)}$ and $\tilde{B}^{(r_B)}$ by total homogeneous degree in $(n, m)$:
$$\tilde{A}^{(r_A)}(n, m; \mathbf{w}) = \sum_{d = 0}^{D_A} \tilde{A}_d^{(r_A)}(n, m; \mathbf{w}), \qquad \tilde{B}^{(r_B)}(n, m; \mathbf{w}) = \sum_{d = 0}^{D_B} \tilde{B}_d^{(r_B)}(n, m; \mathbf{w}),$$
where $D_A, D_B \ge 0$ are the **maximum** total degrees with $\tilde{A}_{D_A}^{(r_A)} \not\equiv 0$ and $\tilde{B}_{D_B}^{(r_B)} \not\equiv 0$. Setting
$$P(\lambda; \mathbf{w}) := \tilde{A}_{D_A}^{(r_A)}(1, \lambda; \mathbf{w}), \qquad Q(\lambda; \mathbf{w}) := \tilde{B}_{D_B}^{(r_B)}(1, \lambda; \mathbf{w}),$$
both $P$ and $Q$ are nonzero in the integral domain $\mathbb{C}[\lambda, \mathbf{w}^{\pm 1}]$, so $F(\lambda; \mathbf{w}) := P(\lambda; \mathbf{w}) Q(\lambda; \mathbf{w}) \not\equiv 0$. Multiplying $F$ by a monomial in $\mathbf{w}$ clears negative powers to yield a nonzero polynomial in $\mathbb{C}[\lambda, w_1, \dots, w_{u+v}]$. By induction on the number of variables—each variable ranging over the infinite set $(1/2, 2)$ or $\mathbb{T}$, while a nonzero univariate polynomial over $\mathbb{C}$ has only finitely many roots—there exists $(\lambda_0, \mathbf{w}^*) \in (1/2, 2) \times \mathbb{T}^u \times \mathbb{T}^v$ such that $P(\lambda_0; \mathbf{w}^*) Q(\lambda_0; \mathbf{w}^*) \neq 0$.

Fix this $\mathbf{w}^*$, set $(\mathbf{z}_a^*, \mathbf{z}_b^*) := (\psi_a(\mathbf{w}_a^*), \psi_b(\mathbf{w}_b^*)) \in Z_a \times Z_b$, and define the nonzero univariate polynomials
$$p(\lambda) := P(\lambda; \mathbf{w}^*) \in \mathbb{C}[\lambda] \setminus \{0\}, \qquad q(\lambda) := Q(\lambda; \mathbf{w}^*) \in \mathbb{C}[\lambda] \setminus \{0\}.$$
Let $Z_q := \{\lambda \in (1/2, 2) : q(\lambda) = 0\}$ and $Z_p := \{\lambda \in (1/2, 2) : p(\lambda) = 0\}$ (both finite sets).

Now fix **any** $\lambda \in (1/2, 2) \setminus Z_q$, and let $(n_j, m_j) \in (L\mathbb{N})^2$ be the sequence from Lemma 6(2) with $n_j \to \infty$, $\lambda_j := m_j / n_j \to \lambda$, and $(e^{i n_j \boldsymbol{\phi}}, e^{i m_j \boldsymbol{\theta}}) \to (\mathbf{z}_a^*, \mathbf{z}_b^*)$. Because $(\psi_a, \psi_b)$ is a homeomorphism, $\mathbf{w}^{(j)} := (\psi_a^{-1}(e^{i n_j \boldsymbol{\phi}}), \psi_b^{-1}(e^{i m_j \boldsymbol{\theta}})) \to \mathbf{w}^*$. For all sufficiently large $j$, $n_j \ge n_0$ and $m_j \in [n_j/2, 2n_j]$. Let $D_{\max}$ be the maximum total $(n, m)$-degree across all $\tilde{A}^{(r)}$ and $\tilde{B}^{(r)}$. Since $\tau_*(n_j) \le 2^{-\sqrt{n_j}/m_*}$ decays faster than every power of $1/n_j$, all terms with $r > r_A$ contribute $O(\tau_*(n_j)^{r_A + 1} n_j^{D_{\max}}) = o(\tau_*(n_j)^{r_A})$, and all terms of $\tilde{A}^{(r_A)}$ with $d < D_A$ contribute $O(n_j^{D_A - 1}) = o(n_j^{D_A})$. Therefore:
$$\tilde{A}\big(n_j, m_j, \tau_*(n_j); \mathbf{w}^{(j)}\big) = \tau_*(n_j)^{r_A} n_j^{D_A} \big(p(\lambda) + o(1)\big), \qquad \tilde{B}\big(n_j, m_j, \tau_*(n_j); \mathbf{w}^{(j)}\big) = \tau_*(n_j)^{r_B} n_j^{D_B} \big(q(\lambda) + o(1)\big).$$
Since $q(\lambda) \neq 0$, the denominator never vanishes for large $j$, and dividing yields
$$\frac{\tilde{A}\big(n_j, m_j, \tau_*(n_j); \mathbf{w}^{(j)}\big)}{\tilde{B}\big(n_j, m_j, \tau_*(n_j); \mathbf{w}^{(j)}\big)} = \tau_*(n_j)^{r_A - r_B} n_j^{D_A - D_B} \cdot \frac{p(\lambda) + o(1)}{q(\lambda) + o(1)}. \tag{15}$$
By Lemma 5, the left-hand side of (15) satisfies $\big|\text{LHS}(15) - p_{\mathrm{acc}}(n_j, m_j)\big| = O(1/n_j) = o(1)$ (so its imaginary part is $o(1)$ and its real part lies in $[0, 1] + o(1)$), and specifically:
- if $\lambda \in (1/2, 1) \setminus Z_q$, then $m_j < n_j$ for all large $j$, so $a^{n_j} b^{m_j} \in L_{\mathrm{ge}}$ and $\operatorname{Re}(\text{LHS}(15)) \ge \frac{1}{2} + \delta_0 - o(1)$;
- if $\lambda \in (1, 2) \setminus Z_q$, then $m_j > n_j$ for all large $j$, so $a^{n_j} b^{m_j} \notin L_{\mathrm{ge}}$ and $\operatorname{Re}(\text{LHS}(15)) \le \frac{1}{2} - \delta_0 + o(1)$.

We compare the dominant orders $(r_A, D_A)$ and $(r_B, D_B)$ using $\tau_*(n_j) \le 2^{-\sqrt{n_j}/m_*}$:
- If $r_A > r_B$, or if $r_A = r_B$ and $D_A < D_B$, then $\tau_*(n_j)^{r_A - r_B} n_j^{D_A - D_B} \to 0$. Choosing any $\lambda \in (1/2, 1) \setminus Z_q$, (15) yields $0 \ge \frac{1}{2} + \delta_0$, impossible.
- If $r_A < r_B$, or if $r_A = r_B$ and $D_A > D_B$, then $\tau_*(n_j)^{r_A - r_B} n_j^{D_A - D_B} \to +\infty$. Choosing any $\lambda \in (1/2, 2) \setminus (Z_p \cup Z_q)$ (nonempty as $Z_p, Z_q$ are finite), the RHS of (15) diverges in modulus, contradicting boundedness in $[0, 1] + o(1)$.

Hence **$r_A = r_B$ and $D_A = D_B$**. Taking $j \to \infty$ in (15), the univariate rational function $r(\lambda) := p(\lambda) / q(\lambda) \in \mathbb{C}(\lambda)$ satisfies:
- $r(\lambda) \in [0, 1]$ (in particular strictly real) for all $\lambda \in (1/2, 2) \setminus Z_q$;
- $r(\lambda) \ge \frac{1}{2} + \delta_0$ for all $\lambda \in (1/2, 1) \setminus Z_q$;
- $r(\lambda) \le \frac{1}{2} - \delta_0$ for all $\lambda \in (1, 2) \setminus Z_q$.

Reduce $r(\lambda) = \tilde{p}(\lambda) / \tilde{q}(\lambda)$ to lowest terms in $\mathbb{C}[\lambda]$. If $\tilde{q}(1) = 0$, then $\tilde{p}(1) \neq 0$, so $|r(\lambda)| \to +\infty$ as $\lambda \to 1$ ($\lambda \notin Z_q$), contradicting $r(\lambda) \in [0, 1]$. Therefore $\tilde{q}(1) \neq 0$, so $r(\lambda)$ is continuous at $\lambda = 1$, giving
$$\frac{1}{2} + \delta_0 \;\le\; \lim_{\substack{\lambda \to 1^- \\ \lambda \notin Z_q}} r(\lambda) \;=\; \frac{\tilde{p}(1)}{\tilde{q}(1)} \;=\; \lim_{\substack{\lambda \to 1^+ \\ \lambda \notin Z_q}} r(\lambda) \;\le\; \frac{1}{2} - \delta_0,$$
contradicting $\delta_0 > 0$. This proves Theorem 1. $\square$

---

*Proof of Theorem 2.*
If a bounded-error `2QCFA` recognizes $L_{\mathrm{balanced}}$ in expected time $T(N) = 2^{o(N)}$, then by Lemma 1 there is a bounded-error `2QCFA` recognizing $L_{\mathrm{ge}}$ in expected time $2 T(2N) + 2N + 3 = 2^{o(N)}$, contradicting Theorem 1. $\square$

---

*Remark (Sanity check: why the proof does NOT falsely rule out Ambainis–Watrous's polynomial-time `2QCFA` for $L_{\mathrm{eq}} = \{a^n b^n\}$).*
In Ambainis–Watrous's $O(N^4)$-time `2QCFA` for $L_{\mathrm{eq}}$, the acceptance probability on $a^n b^m$ has the exact form $p_{\mathrm{acc}}(n, m) = \frac{c(1 - \sin^2((n-m)\sqrt{2}\pi))}{c(1 - \sin^2((n-m)\sqrt{2}\pi)) + \Theta((n + m + 1)^2)\sin^2((n - m)\sqrt{2}\pi)}$ (`main.tex` L778, $c > 0$). Here $Z_a \times Z_b = \mathbb{T}^1 \times \mathbb{T}^1$, and for generic $(z_a^*, z_b^*) \in \mathbb{T}^1 \times \mathbb{T}^1$ (with $z_a^* \neq z_b^*$), the denominator grows as $\Theta(n^2)$ while the numerator is $O(1)$, so $D_A = 0 < 2 = D_B$ and the limit along $m_j / n_j \to \lambda$ is $r(\lambda) \equiv 0$ on **both** $(1/2, 1)$ and $(1, 2)$—perfectly continuous at $\lambda = 1$! The acceptance probability jumps to $1$ only on the measure-zero resonant diagonal $n = m$, where $z_a = z_b$ cancels $\sin^2((n - m)\sqrt{2}\pi)$ identically. By contrast, $L_{\mathrm{ge}}$ forces $r(\lambda)$ to separate two **open** intervals $(1/2, 1)$ and $(1, 2)$ across $\lambda = 1$, which is impossible for a bounded univariate rational function. Similarly, Freivalds's $2^{O(N)}$-time `2PFA` for $L_{\mathrm{ge}}$ evades Theorem 1 because its $2^{-n}$ and $2^{-m}$ coin-flip probabilities reside in the Type D decaying modes ($\rho_* = 1/2$), which are wiped out by subexponential damping $\eta(n) \gg 2^{-n}$.

---

*Proof of Corollary 3.*
1. **Dyck languages $D_k$ ($k \ge 1$):** Since $D_k \cap \{(, )\}^* = L_{\mathrm{balanced}}$, restricting any bounded-error `2QCFA` for $D_k$ to the sub-alphabet $\{(, )\}$ yields a bounded-error `2QCFA` for $L_{\mathrm{balanced}}$ with the same expected time bound. Apply Theorem 2.
2. **Threshold languages $L_{c\text{-}\mathrm{ge}} = \{a^n b^m \mid n \ge c m\}$ for any real $c > 0$ (rational or irrational):** Set $\lambda_* := 1/c > 0$ and work on the interval $m \in [\frac{n}{2c}, \frac{2n}{c}]$ (so $N = n + m \le (1 + \frac{2}{c}) n$). Defining $\widetilde{T}_c(n) := \max_{N \le \lceil (1 + 2/c) n \rceil} T(N) = 2^{o(n)}$ and $\eta(n) := \min(2^{-\sqrt{n}}, \frac{1}{n \max(\widetilde{T}_c(n), 1)})$, we have $\rho_b^m \le (\rho_b^{1/(2c)})^n$ (exponentially decaying in $n$) and $m \tau_*(n) \le \frac{2}{c} n \tau_*(n) \to 0$. Thus Lemma 5 holds uniformly on $m \in [\frac{n}{2c}, \frac{2n}{c}]$. To confirm $\tilde{A} \not\equiv 0$ even when $c$ is irrational, for large $n \in L \mathbb{N}$ pick $m_0 := L \lfloor \frac{n}{c L} \rfloor \in L \mathbb{N}$; then $\frac{n}{c} - L < m_0 \le \frac{n}{c}$, so for large $n$ we have $m_0 \in [\frac{n}{2c}, \frac{n}{c}]$ and $n \ge c m_0$, whence $a^n b^{m_0} \in L_{c\text{-}\mathrm{ge}}$ and $\operatorname{Re}(\tilde{A}/\tilde{B}) \ge \frac{1}{2} + \delta_0 - 2/n > 0$. Repeating the proof of Theorem 1 on $\lambda \in (\frac{1}{2c}, \frac{2}{c})$ yields $r(\lambda) \ge \frac{1}{2} + \delta_0$ on $(\frac{1}{2c}, \frac{1}{c}) \setminus Z_q$ and $r(\lambda) \le \frac{1}{2} - \delta_0$ on $(\frac{1}{c}, \frac{2}{c}) \setminus Z_q$, contradicting continuity of $r(\lambda)$ at $\lambda = 1/c$.
3. **Threshold-square language $L_{\mathrm{square\text{-}le}} = \{a^n b^m \mid m \le n^2\}$:** Suppose a bounded-error `2QCFA` recognizes $L_{\mathrm{square\text{-}le}}$ in expected time $T(N) = 2^{o(\sqrt{N})}$. Consider inputs $a^n b^m$ with $m \in [n^2 / 2, 2 n^2]$, of length $N = n + m \in [n^2 / 2, 3 n^2]$. Define $\widetilde{T}_{\mathrm{sq}}(n) := \max_{N \le 3 n^2} T(N) = 2^{o(n)}$ and $\eta(n) := \min(2^{-\sqrt{n}}, \frac{1}{n \max(\widetilde{T}_{\mathrm{sq}}(n), 1)})$. Then $\eta(n) \widetilde{T}_{\mathrm{sq}}(n) \le 1/n$, $m \tau_*(n) \le 2 n^2 \cdot 2^{-\sqrt{n}/m_*} \to 0$, and $\rho_b^m \le \rho_b^{n^2/2} \le \rho_b^n$, so Lemma 5 applies verbatim uniformly over $m \in [n^2/2, 2n^2]$. For large $n \in L\mathbb{N}$, taking $m = n^2 \in L\mathbb{N}$ gives $a^n b^{n^2} \in L_{\mathrm{square\text{-}le}}$, so $\tilde{A}, \tilde{B} \not\equiv 0$. Extract the minimum $\tau_*$-exponents $r_A, r_B$, then decompose $\tilde{A}^{(r_A)}$ and $\tilde{B}^{(r_B)}$ by **weighted homogeneous degree** $\deg_{\mathrm{wt}}(n^i m^j) := i + 2j$, so that setting $m = \lambda n^2$ gives $\tilde{A}_{D_A}^{(r_A)}(n, \lambda n^2; \mathbf{w}) = n^{D_A} P(\lambda; \mathbf{w})$ and $\tilde{B}_{D_B}^{(r_B)}(n, \lambda n^2; \mathbf{w}) = n^{D_B} Q(\lambda; \mathbf{w})$. Applying the quadratic-scaling part of Lemma 6(2) ($m_j / n_j^2 \to \lambda \in (1/2, 2) \setminus Z_q$), all higher $\tau_*$-terms contribute $O(\tau_*(n_j)^{r_A+1} n_j^{2 D_{\max}}) = o(\tau_*(n_j)^{r_A})$ and all lower weighted-degree terms contribute $O(n_j^{D_A - 1}) = o(n_j^{D_A})$. Thus (15) holds identically, forcing $r_A = r_B$, $D_A = D_B$, and $r(\lambda) \ge \frac{1}{2} + \delta_0$ on $(1/2, 1) \setminus Z_q$ versus $r(\lambda) \le \frac{1}{2} - \delta_0$ on $(1, 2) \setminus Z_q$, contradicting continuity of $r(\lambda)$ at $\lambda = 1$. $\square$

---

## 8. Mechanical Verification

The pure-stdlib exact-arithmetic script `verify.py` (using only `int` and `fractions.Fraction`, with Gaussian rationals $\mathbb{Q}(i)$ and zero floating-point, `complex`, `/`, negative exponentiation, or randomness) mechanically verifies:
1. **Lemma 1:** Exact language equivalence $v(a^n b^m) \in L_{\mathrm{balanced}} \iff n \ge m$ for all $1 \le n, m \le 20$, and exact zero-error (`== 0`) identity of acceptance probabilities and step-count bound $\mathbb{E}[\tau_{M_{\mathrm{ge}}}(a^n b^m)] \le 2 \mathbb{E}[\tau_{M_{\mathrm{bal}}}(v(a^n b^m))]$ on a concrete 2-classical-state, 1-qubit `2QCFA` with Pythagorean unitary rotations, projective measurements, and stationary moves ($d = 0$);
2. **Lemma 2:** Exact rational verification of Schatten-1 trace-norm contractivity $\|\sum_d \alpha_d E_{\sigma, d}(X)\|_1 \le \|X\|_1$ on non-Hermitian block-diagonal operators $X \in \mathcal{V}$ with Pythagorean unit-circle phases $\alpha_d$, exact regularity $\det(z^2 B(\eta) - z I + A(\eta)) \neq 0$ at Pythagorean unit-circle points $z$ even when the $\eta = 0$ pencil is identically singular (2-cell oscillator with $\det = 0$), and exact damping bound $0 \le p_{\mathrm{acc}} - p_{\mathrm{acc}}^{(\eta)} \le \eta \mathbb{E}[\tau]$;
3. **Lemma 3:** Exact (`== 0`) identity $p_{\mathrm{acc,global}}^{(\eta)} = p_{\mathrm{acc,coupled}}^{(\eta)}$ between the full $(n+m+2)D \times (n+m+2)D$ damped linear system and the decoupled boundary-flux formula (4), plus exact rational verification of the flux contraction bounds $\|\mathcal{R}_a^{(\eta)}(n)\|_{1\to 1} \le 1 - \eta$ and $\|\mathcal{L}_b^{(\eta)}(m)\|_{1\to 1} \le 1 - \eta$;
4. **Lemma 4:** Exact (`== 0`) identity between the $4 \times 4$ Weierstrass boundary system (12) + closed-form geometric-sum interior acceptance formula (13) and the full $(n+1)D \times (n+1)D$ linear system at $\eta = 1/5$ (where Gambler's Ruin roots are exact rationals $z_- = 1/2, z_+ = 2$) on a coupled system featuring a singular $B_a$ (nilpotent $N_\infty$ mode), Gambler's Ruin double root, and irrational-angle unitary phase $(3 + 4i)/5$;
5. **Corollary 3 & Litmus Tests:** Exact verification of the weighted-degree scaling for $L_{\mathrm{square\text{-}le}}$ and continuity of $L_{\mathrm{eq}}$'s rational limit off the resonant diagonal $n = m$.

*Label: written proof, internally audited (pending Gate 4) with exact-arithmetic lemma verification (`verify.py`); not peer-reviewed.*
