# Exponential Lower Bound on Translating $\mathcal{L}^E$ to $\mathcal{L}^{QU}$ Over $\mathcal{M}^{bel}$ and $\mathcal{M}^{poss}$ (`arXiv:cs/0312037v2`)

This settles the open succinctness question posed by Joseph Y. Halpern and Riccardo Pucella in *Characterizing and Reasoning about Probabilistic and Non-Probabilistic Expectation*, `arXiv:cs/0312037v2` (J. ACM 54(3), Art. 15, June 2007, `doi:10.1145/1236457.1236462`), Section 3 (`expectationcorr.tex:L2636–2640`):

> *"However, now the translation from $f$ to $f^T$ can cause an exponential blowup in the size of the formula; we do not know if there is a shorter translation."*

**Answer: NO — an exponential blowup is unavoidable for both $\MBel$ and $\MPoss$ individually.**

---

## 1. Main Theorem

For every integer $n \ge 2$, let $N := 2^n - 1 \ge 3$, let $p_1, \dots, p_n$ be distinct primitive propositions, and define the linear propositional gamble
$$\gamma_n := \sum_{i=1}^n 2^{i-1} p_i$$
and the expectation formula $f_n \in \LE$:
$$f_n :\equiv 2\, e(\gamma_n) \ge 2^n.$$
Note that $f_n$ uses purely integer coefficients (`expectationcorr.tex:L2475–2498`), has symbol length $|f_n| = 3n + 3 = O(n)$ (`L3305–3307`), maximum coefficient binary length $\|f_n\| = n + 1$ (`L3307–3309`), and total binary encoding length $\sum_{i=1}^n i + (n+1) + O(n) = O(n^2)$.

**Theorem.** *For every $n \ge 2$:*
1. *Every formula $\psi \in \LPP$ equivalent to $f_n$ with respect to $\MBel$ contains at least $2^n - 2$ distinct likelihood subformulas $\ell(\phi_j)$ (and hence satisfies $|\psi| \ge 2^n - 2$).*
2. *Every formula $\psi \in \LPP$ equivalent to $f_n$ with respect to $\MPoss$ (whether $\ell$ is interpreted as possibility $\Poss$ or dual necessity $\Nec(\phi) = 1 - \Poss(\neg\phi)$) contains at least $2^n - 2$ distinct likelihood subformulas $\ell(\phi_j)$ (and hence satisfies $|\psi| \ge 2^n - 2$).*

*In both cases, the lower bound holds unconditionally, even if $\psi$ is permitted arbitrary real coefficients $\theta_j, \alpha \in \mathbb{R}$, arbitrary Boolean connectives, and DAG/circuit representations for the propositional formulas $\phi_j$. In particular, $|\psi| = 2^{\Omega(|f_n|)}$ and $|\psi| = 2^{\Omega(\sqrt{\mathrm{bits}(f_n)})}$.*

---

## 2. Proof

Fix $n \ge 2$ and set $N := 2^n - 1$. Consider the finite set of $N$ worlds
$$W_n := \{w_1, w_2, \dots, w_N\},$$
with truth assignment $\pi$ defined so that for each $r \in \{1, \dots, N\}$ and $i \in \{1, \dots, n\}$, $w_r \models p_i$ iff the $(i-1)$-th bit of the binary expansion of $r$ is $1$ (and $w_r \not\models q$ for any primitive proposition $q \notin \{p_1, \dots, p_n\}$). Thus the gamble $\gamma_n$ evaluates to
$$\gamma_n(w_r) = r \qquad \text{for every } r \in \{1, \dots, N\},$$
so the value set of $\gamma_n$ on $W_n$ is $\mathcal{V}(\gamma_n) = \{1, 2, \dots, N\}$.

Let $\Delta_N^{>0} := \{\vec{m} = (m_1, \dots, m_N) \in \mathbb{Q}_{>0}^N \mid \sum_{s=1}^N m_s = 1\}$ be the set of strictly positive rational probability vectors on $\{1, \dots, N\}$. For each $\vec{m} \in \Delta_N^{>0}$, we define a belief structure $M_{\mathrm{bel}}(\vec{m}) \in \MBel$ and a possibility structure $M_{\mathrm{poss}}(\vec{m}) \in \MPoss$ on $(W_n, \pi)$:

### Case 1: Belief structures ($\MBel$)

For each $s \in \{1, \dots, N\}$, let $S_s := \{w_s, w_{s+1}, \dots, w_N\}$. Define the mass assignment $\mu_{\vec{m}} : 2^{W_n} \to [0, 1]$ by $\mu_{\vec{m}}(S_s) := m_s$ for $s = 1, \dots, N$ and $\mu_{\vec{m}}(U) := 0$ for all other $U \subseteq W_n$, and set $\Bel_{\vec{m}}(V) := \sum_{U \subseteq V} \mu_{\vec{m}}(U)$. Since $\mu_{\vec{m}}(\emptyset) = 0$, $\mu_{\vec{m}}(U) \ge 0$, and $\sum_U \mu_{\vec{m}}(U) = \sum_{s=1}^N m_s = 1$, $\Bel_{\vec{m}}$ is a valid (in fact consonant) Dempster–Shafer belief function, so $M_{\mathrm{bel}}(\vec{m}) := (W_n, \Bel_{\vec{m}}, \pi) \in \MBel$.

Because the focal sets are strictly nested ($S_N \subset S_{N-1} \subset \cdots \subset S_1$), for every event $V \subseteq W_n$ we have $S_s \subseteq V$ iff $s \ge \tau_{\mathrm{bel}}(V)$, where
$$\tau_{\mathrm{bel}}(V) := \min\bigl(\{s \in \{1, \dots, N\} \mid S_s \subseteq V\} \cup \{N + 1\}\bigr).$$
Therefore
$$\Bel_{\vec{m}}(V) = \sum_{s = \tau_{\mathrm{bel}}(V)}^{N} m_s \qquad (\text{with the empty sum equal to } 0). \tag{1}$$
In particular, for every $t \in \{1, \dots, N - 1\}$, $\{w \in W_n \mid \gamma_n(w) > t\} = S_{t+1}$, so $\Bel_{\vec{m}}(\gamma_n > t) = \sum_{s=t+1}^N m_s$. By (`Choqueteq'`, `L1662–1664`),
$$E_{\Bel_{\vec{m}}}(\gamma_n) = 1 + \sum_{t=1}^{N-1} \Bel_{\vec{m}}(\gamma_n > t) = \sum_{s=1}^N m_s + \sum_{t=1}^{N-1} \sum_{s=t+1}^N m_s = \sum_{s=1}^N s \cdot m_s, \tag{2}$$
since each index $s \in \{1, \dots, N\}$ appears once in the first sum and $s - 1$ times in the double sum.

### Case 2: Possibility structures ($\MPoss$)

For each $r \in \{1, \dots, N\}$, define $\pi_{\vec{m}}(w_r) := \sum_{s=r}^N m_s$, and for every $V \subseteq W_n$ set
$$\Poss_{\vec{m}}(V) := \max_{w \in V} \pi_{\vec{m}}(w) \qquad (\text{with } \Poss_{\vec{m}}(\emptyset) := 0).$$
Then $\Poss_{\vec{m}}(\emptyset) = 0$ (`Poss1`), $\Poss_{\vec{m}}(W_n) = \pi_{\vec{m}}(w_1) = \sum_{s=1}^N m_s = 1$ (`Poss2`, as $m_s > 0$ implies $\pi_{\vec{m}}(w_1) > \pi_{\vec{m}}(w_2) > \cdots > \pi_{\vec{m}}(w_N) > 0$), and $\Poss_{\vec{m}}(U \cup V) = \max(\Poss_{\vec{m}}(U), \Poss_{\vec{m}}(V))$ (`Poss3`). Thus $M_{\mathrm{poss}}(\vec{m}) := (W_n, \Poss_{\vec{m}}, \pi) \in \MPoss$.

Because $\pi_{\vec{m}}$ is strictly decreasing in $r$, for every event $V \subseteq W_n$ we have
$$\Poss_{\vec{m}}(V) = \sum_{s = \tau_{\mathrm{poss}}(V)}^{N} m_s, \qquad \tau_{\mathrm{poss}}(V) := \min\bigl(\{s \in \{1, \dots, N\} \mid w_s \in V\} \cup \{N + 1\}\bigr). \tag{3}$$
In particular, $\Poss_{\vec{m}}(\gamma_n > t) = \Poss_{\vec{m}}(S_{t+1}) = \pi_{\vec{m}}(w_{t+1}) = \sum_{s=t+1}^N m_s$ for all $t \in \{1, \dots, N - 1\}$. By (`plausex`, `L1669–1675` and `L1977`),
$$E_{\Poss_{\vec{m}}}(\gamma_n) = 1 + \sum_{t=1}^{N-1} \Poss_{\vec{m}}(\gamma_n > t) = \sum_{s=1}^N m_s + \sum_{t=1}^{N-1} \sum_{s=t+1}^N m_s = \sum_{s=1}^N s \cdot m_s. \tag{4}$$
(Moreover, under dual necessity semantics $\Nec_{\vec{m}}(V) = 1 - \Poss_{\vec{m}}(W_n \setminus V) = 1 - \sum_{s=\tau_{\mathrm{poss}}(W_n \setminus V)}^N m_s$, each likelihood term still takes the form $c - \sum_{s=\tau_j}^N m_s$ with a single threshold $\tau_j \in \{1, \dots, N + 1\}$.)

### Indistinguishability argument (both cases simultaneously)

Write $M(\vec{m})$ for $M_{\mathrm{bel}}(\vec{m})$ (Case 1) or $M_{\mathrm{poss}}(\vec{m})$ (Case 2), and $\ell_{M(\vec{m})}(\phi)$ for the corresponding value of $\ell(\phi)$. By (1) and (3) (and the dual necessity remark above), for every propositional formula $\phi$ there exists an integer $\tau(\phi) \in \{1, \dots, N + 1\}$ (independent of $\vec{m}$) and a constant $\sigma \in \{+1, -1\}$, $c \in \{0, 1\}$ such that
$$\ell_{M(\vec{m})}(\phi) = c + \sigma \sum_{s = \tau(\phi)}^{N} m_s \qquad \text{for all } \vec{m} \in \Delta_N^{>0}. \tag{5}$$

Now let $\psi \in \LPP$ be any formula equivalent to $f_n$ over $\MBel$ (Case 1) or over $\MPoss$ (Case 2). Let $\phi_1, \dots, \phi_K$ be all distinct propositional formulas appearing inside $\ell(\cdot)$ in $\psi$. Note that $K \le |\psi|$.

Suppose for contradiction that $K < N - 1 = 2^n - 2$. Then $|\{\tau(\phi_1), \dots, \tau(\phi_K)\} \cap \{2, \dots, N\}| \le K < |\{2, \dots, N\}|$, so there exists some integer
$$t^* \in \{2, \dots, N\} \setminus \{\tau(\phi_1), \dots, \tau(\phi_K)\}.$$

Define two vectors $\vec{m}, \vec{m}' \in \Delta_N^{>0}$ by:
- $m_s := \frac{1}{N}$ for every $s \in \{1, \dots, N\}$;
- $m'_{t^*-1} := \frac{3}{2N}$, $\; m'_{t^*} := \frac{1}{2N}$, and $m'_s := \frac{1}{N}$ for every $s \in \{1, \dots, N\} \setminus \{t^* - 1, t^*\}$.

Both vectors have strictly positive rational entries and sum to $1$ (as $m'_{t^*-1} + m'_{t^*} = \frac{3}{2N} + \frac{1}{2N} = \frac{2}{N} = m_{t^*-1} + m_{t^*}$).

1. **Same evaluation on $\psi$:** For every $j \in \{1, \dots, K\}$, since $\tau(\phi_j) \neq t^*$:
   - if $\tau(\phi_j) \le t^* - 1$, then both $t^* - 1$ and $t^*$ lie in $\{\tau(\phi_j), \dots, N\}$, so
     $$\sum_{s=\tau(\phi_j)}^N m'_s - \sum_{s=\tau(\phi_j)}^N m_s = \frac{1}{2N} - \frac{1}{2N} = 0;$$
   - if $\tau(\phi_j) \ge t^* + 1$, then neither $t^* - 1$ nor $t^*$ lies in $\{\tau(\phi_j), \dots, N\}$, so all summands coincide.
   By (5), $\ell_{M(\vec{m}')}(\phi_j) = \ell_{M(\vec{m})}(\phi_j)$ for all $j = 1, \dots, K$. Hence every basic likelihood inequality (with arbitrary real coefficients $\theta_j, \alpha$) and every Boolean combination of them evaluates identically in $M(\vec{m})$ and $M(\vec{m}')$. In particular,
   $$M(\vec{m}) \models \psi \iff M(\vec{m}') \models \psi.$$

2. **Opposite evaluation on $f_n$:** By (2) and (4),
   $$2 E_{M(\vec{m})}(\gamma_n) = \frac{2}{N} \sum_{s=1}^N s = \frac{2}{N} \cdot \frac{N(N+1)}{2} = N + 1 = 2^n,$$
   so $M(\vec{m}) \models f_n$. On the other hand,
   $$2 E_{M(\vec{m}')}(\gamma_n) = 2 E_{M(\vec{m})}(\gamma_n) + 2\left(\frac{1}{2N}(t^* - 1) - \frac{1}{2N} t^*\right) = 2^n - \frac{1}{N} < 2^n,$$
   so $M(\vec{m}') \not\models f_n$.

This contradicts the equivalence of $\psi$ and $f_n$. Therefore $K \ge N - 1 = 2^n - 2$, and hence $|\psi| \ge 2^n - 2$. $\square$

---

## 3. Remark on Unary vs. Binary Coefficients

In `cs/0312037`, formulas of $\LE$ allow arbitrary integer coefficients inside gambles (`L2475–2479`), and formula length $|f|$ counts each coefficient as one symbol with binary bit-length $\|f\|$ (`L3305–3311`). Under this definition, $|f_n| = O(n)$ and $\|f_n\| = n + 1$ (bit-size $O(n^2)$), while every equivalent $\psi \in \LPP$ has size at least $2^n - 2$ (in fact, even for $\psi$ over $\MBel$ restricted to consonant belief functions).

By contrast, if one restricted gambles $\gamma = \sum_{j=1}^M \alpha_j \phi_j$ to *unary* coefficient weight $U := \sum_{j=1}^M |\alpha_j|$, then $\gamma$ takes at most $2U + 1$ integer values, so $e(\gamma)$ equals $-U + \sum_{t=-U+1}^U \ell(\gamma \ge t)$, and each threshold predicate $\gamma \ge t$ can be expressed as a monotone threshold Boolean formula on $U$ literals (which has $\mathrm{poly}(U)$-size Boolean formulas by Valiant 1984 / Ajtai–Komlós–Szemerédi 1983), eliminating the naive DNF exponential blowup of `f^{T_2}` (`L4905–4922`). Thus the exponential separation proved above is intrinsic to the full logic $\LE$ as defined in `cs/0312037`.

## 4. Verification

[verify.py](verify.py) is a zero-import, zero-float, zero-division exact rational verifier (storing rationals as reduced `(num, den)` integer pairs using an iterative Euclidean `gcd`) that checks, for $n = 2, 3, 4$ ($N = 3, 7, 15$):
1. Exhaustive verification over **all** $2^{2^n - 1}$ events $V \subseteq W_n$ for $n = 2, 3$ (and 62 structured events—empty, full, singletons, suffixes, complements, and single-gap sets—for $n = 4$): exact identity (1) for $\Bel_{\vec{m}}$, exact identity (3) for $\Poss_{\vec{m}}$, and exact dual necessity identity for $\Nec_{\vec{m}}$, plus `Poss1–Poss3` and belief-function non-negativity/normalization.
2. Exact Choquet expectation identities (2) and (4): $E_{\Bel_{\vec{m}}}(\gamma_n) = E_{\Poss_{\vec{m}}}(\gamma_n) = \sum_{s=1}^N s \cdot m_s$ on $\vec{m}$ and on every perturbed vector $\vec{m}'$ ($t^* = 2, \dots, N$).
3. Exact indistinguishability: for every $t^* \in \{2, \dots, N\}$, every Boolean function $\phi$ with $\tau(\phi) \neq t^*$ gives **identical** exact rationals $\ell_{M(\vec{m})}(\phi) = \ell_{M(\vec{m}')}(\phi)$ (for $\Bel$, $\Poss$, and $\Nec$), while $2 E_{M(\vec{m})}(\gamma_n) = 2^n$ and $2 E_{M(\vec{m}')}(\gamma_n) = 2^n - 1/N < 2^n$.
