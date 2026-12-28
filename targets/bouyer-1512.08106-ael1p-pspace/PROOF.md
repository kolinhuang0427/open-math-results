# Exact Complexity of One-Player Lower-Bounded Average-Energy Games (`AEL`): `PSPACE`-Complete

**Label:** Written proof, mechanically verified on small instances and exact block-potential inequalities (not peer-reviewed).

## 1. Problem Statement and Main Theorem

From P. Bouyer, N. Markey, M. Randour, K. G. Larsen, and S. Laursen, *Average-Energy Games*, `arXiv:1512.08106v3` (*Acta Informatica* **55**(2):91–127, 2018; `doi:10.1007/s00236-016-0274-1`; preliminary version *GandALF 2015*, *EPTCS* **193**:1–15, `arXiv:1509.07205v1`), `defs.tex` (L1–156), `AEL.tex` (Problem `problem:ael`, L3–6; Theorem `thm:ael_one_complexity`, L283–285), and `resultstab.tex` (L15):

- A *turn-based weighted graph game* is a tuple $\mathcal{G} = (S_1, S_2, E, w)$ where $S = S_1 \uplus S_2$ is a finite set of states, $E \subseteq S \times S$ is a deadlock-free edge relation (every $s \in S$ has some $(s, s') \in E$), and $w : E \to \mathbb{Z}$ is a binary-encoded integer weight function. The game is *one-player* if $S_1 = \emptyset$ or $S_2 = \emptyset$.
- For an infinite play $\pi = s_0 s_1 s_2 \cdots$ with $(s_j, s_{j+1}) \in E$, define its energy level at step $m \ge 0$ by $\mathrm{EL}(\pi(m)) = \sum_{j=0}^{m-1} w(s_j, s_{j+1})$ (with $\mathrm{EL}(\pi(0)) = 0$), and its (supremum and infimum) average-energy by
  $$
  \mathrm{AE}_{\sup}(\pi) = \limsup_{m \to \infty} \frac{1}{m} \sum_{j=1}^{m} \mathrm{EL}(\pi(j)),
  \qquad
  \mathrm{AE}_{\inf}(\pi) = \liminf_{m \to \infty} \frac{1}{m} \sum_{j=1}^{m} \mathrm{EL}(\pi(j)).
  $$
- **Problem (`AEL`, `1512.08106v3`, `AEL.tex` L3–6):** *"Given a game $\mathcal{G}$, an initial state $s_{\mathrm{init}}$ and a threshold $t \in \mathbb{Q}$, decide if $\mathcal{P}_1$ has a winning strategy $\sigma_1 \in \Sigma_1$ for objective $\mathrm{LB}(c_0 := 0) \cap \mathrm{AE}(t)$."* Here
  $$
  \mathrm{LB}(0) = \{\pi \in \mathrm{Plays}(\mathcal{G}) \mid \forall m \ge 0,\; \mathrm{EL}(\pi(m)) \ge 0\},
  \qquad
  \mathrm{AE}(t) = \{\pi \in \mathrm{Plays}(\mathcal{G}) \mid \mathrm{AE}_{\sup}(\pi) \le t\},
  $$
  and $t$ (as well as all weights $w(e)$) is encoded in binary.

Previously, `1512.08106v3` (Theorem `thm:ael_one_complexity` and Table `tab:results`) established that one-player `AEL` is in `PSPACE` and is `NP`-hard (via Subset-Sum), leaving its exact complexity open. We settle this problem unconditionally:

> **Theorem 1 (Main Result).** *The one-player `AEL` problem is `PSPACE`-complete. Moreover, `PSPACE`-hardness already holds for simple (no self-loops, no parallel edges) $\mathcal{P}_1$-only graphs ($S_2 = \emptyset$) with $\mathrm{AE}_{\sup}$ or $\mathrm{AE}_{\inf}$, for any fixed initial credit $c_0 \in \mathbb{N}$ (in particular $c_0 = 0$), and even when the threshold is restricted to an integer $t \in \mathbb{N}$ (encoded in binary).*

### Proof Overview

Membership in `PSPACE` follows from `1512.08106v3` Theorem `thm:ael_one_complexity` (which treats $S_2 = \emptyset$; for $S_1 = \emptyset$, the problem is in `P` as noted in `AEL.tex` L15, since $\mathcal{P}_2$ wins iff some play violates $\mathrm{LB}(0)$ or violates $\mathrm{AE}(t)$, both decidable in `P`). For completeness we also give a brief self-contained tightening of the $\mathrm{PSPACE}$ upper bound covering both $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$ in Section 6.

For `PSPACE`-hardness, we give a polynomial-time many-one reduction from **Subset-Sum Games (`SSG`)**, which are `PSPACE`-complete by Fearnley and Jurdziński (*Reachability in two-clock timed automata is PSPACE-complete*, ICALP 2013, LNCS 7966, pp. 212–223; `arXiv:1302.3109v2`, Lemma `lem:qss`, building on Travers, *Theor. Comput. Sci.* 369(1–3):211–229, 2006). We encode a sequential traversal of the $2^n$ plays of an $n$-round `SSG` into a single counter using a base-$R$ counter stack (inspired by Fearnley–Jurdziński), but **without any hard upper bound**:

1. Every pass from $u_1$ back to $u_1$ is padded to the exact same even length $\ell = 20n$, so average energy equals the per-pass average of the $\ell$-step energy sum.
2. Every binary branching choice (`A_i` vs. `B_i`, `E_i` vs. `F_i`) is **energy-symmetrized** via a one-step non-negative spike (added on entry to an intermediate vertex and subtracted immediately on exit), so that:
   - the top sum-checking counter contributes the exact same total energy on every pass regardless of which branch is chosen;
   - every existential strategy for a winning `SSG` produces the exact same $2^n$-pass energy sum $2^n \mu$ (hence average energy $t = \mu / \ell$), and the lower-counter `a_i` vs. `b_i` and `e_i` vs. `f_i` spikes block replacing one high-weight digit with $R$ low-weight digits.
3. For soundness, we prove an **open-path honest-interval decomposition** (Theorem 2) by bottom-up induction on the $3n$ radix scales $R^0, R^1, \dots, R^{3n-1}$, using two elementary $K$-block potential functions: a clamped linear potential $\Psi$ for each single-reset counter (`f_i` and `b_i`, Lemma 1) and a two-value step potential $\Psi_a$ for each paired counter (`a_i`, Lemma 2), plus a single-pass bound for the top sum counter (`c_sum`, Lemma 3). Whenever the `SSG` is a NO-instance, every valid $P$-pass prefix incurs a linear excess $\sum_{p=0}^{P-1}(E_p - \mu) = \Omega(P) - O(1)$, ruling out all winning plays simultaneously for $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$.

---

## 2. Source Problem: Subset-Sum Games (`SSG`)

An `SSG` instance is a pair $(\psi, T)$ where $T \in \mathbb{N}$ and
$$
\psi = \forall \{A_1, B_1\}\; \exists \{E_1, F_1\}\; \cdots\; \forall \{A_n, B_n\}\; \exists \{E_n, F_n\},
$$
with $A_i, B_i, E_i, F_i \in \mathbb{N}$ for all $i \in \{1, \dots, n\}$, all encoded in binary (here $\mathbb{N} = \{0, 1, 2, \dots\}$; to allow $A_i = B_i$ or $E_i = F_i$, we view each round as a choice of bit $x_i \in \{0, 1\}$ selecting $A_i$ if $x_i = 0$ and $B_i$ if $x_i = 1$, and a choice of bit $y_i \in \{0, 1\}$ selecting $E_i$ if $y_i = 0$ and $F_i$ if $y_i = 1$). A strategy for $\exists$ is a tuple of functions $\sigma = (\sigma_1, \dots, \sigma_n)$ with $\sigma_i : \{0, 1\}^i \to \{0, 1\}$. It is *winning* if for every $x = (x_1, \dots, x_n) \in \{0, 1\}^n$, setting $y_i = \sigma_i(x_1, \dots, x_i)$,
$$
\sum_{i=1}^{n} \bigl(u_i(x_i) + e_i(y_i)\bigr) = T,
\quad\text{where }
u_i(0) = A_i,\; u_i(1) = B_i,\; e_i(0) = E_i,\; e_i(1) = F_i.
$$
Deciding whether $\exists$ has a winning strategy is `PSPACE`-complete (`arXiv:1302.3109v2`, Lemma `lem:qss`). (Trivially, if $n = 0$, we map $(\psi, T)$ to the one-state graph $S_1 = \{s_0\}, E = \{(s_0, s_0)\}, w = 0$ with $t = 0$ if $T = 0$ and $t = -1$ if $T > 0$. Assume $n \ge 1$ henceforth.)

---

## 3. Construction of the One-Player `AEL` Game $\mathcal{G}_\psi$

Fix an `SSG` instance $(\psi, T)$ with $n \ge 1$.

### 3.1. Parameters, Radix, and Timing

Define the pass length, block sizes, and radix:
$$
\ell := 20n,
\qquad
K_i := 2^{n - i} \quad (i \in \{1, \dots, n\}),
\qquad
R := 1000\, \ell\, K_1^2 = 20000\, n \cdot 4^{n - 1}.
$$
Note that $\ell$ is divisible by $4$ with $\ell \ge 20$, $K_n = 1$, $K_{i-1} = 2 K_i$ for $2 \le i \le n$, and $K_1 = 2^{n-1} \ge K_i \ge 1$.

Assign $3n$ radix weights corresponding to scales $0, 1, \dots, 3n - 1$:
- For $i \in \{1, \dots, n\}$: $\alpha_i := R^{3i - 3}$ (counter $a_i$) and $\beta_i := R^{3i - 2}$ (counter $b_i$).
- For $i \in \{1, \dots, n - 1\}$: $\varphi_i := R^{3i - 1}$ (counter $f_i$). Set $\varphi_n := 0$ for convenience.
- Top sum counter $c_{\mathrm{sum}}$: $\sigma := R^{3n - 1}$.

Define the exact timing triples $(l_0, l_1, l_2)$ (verified against the vertex layers in Section 3.2):
- For $(a_i, b_i)$, $i \in \{1, \dots, n\}$:
  $$
  t_{\mathrm{add}}^{(a,i)} := 4n + 4i - 2, \qquad
  t_{\mathrm{rst}}^{(a,i)} := 20n + 2 - 3i,
  $$
  $$
  l_0^{(a,i)} := t_{\mathrm{add}}^{(a,i)} - 1 = 4n + 4i - 3, \qquad
  l_1^{(a,i)} := t_{\mathrm{rst}}^{(a,i)} - t_{\mathrm{add}}^{(a,i)} = 16n + 4 - 7i, \qquad
  l_2^{(a,i)} := \ell - t_{\mathrm{rst}}^{(a,i)} + 1 = 3i - 1.
  $$
- For $f_i$, $i \in \{1, \dots, n - 1\}$:
  $$
  t_{\mathrm{add}}^{(f,i)} := 4n + 4i, \qquad
  t_{\mathrm{rst}}^{(f,i)} := 20n - 3i,
  $$
  $$
  l_0^{(f,i)} := t_{\mathrm{add}}^{(f,i)} - 1 = 4n + 4i - 1, \qquad
  l_1^{(f,i)} := t_{\mathrm{rst}}^{(f,i)} - t_{\mathrm{add}}^{(f,i)} = 16n - 7i, \qquad
  l_2^{(f,i)} := \ell - t_{\mathrm{rst}}^{(f,i)} + 1 = 3i + 1.
  $$

**Immediate timing inequalities** (for all $n \ge 1$ and valid $i$):
1. $l_0^{(a,i)} + l_1^{(a,i)} + l_2^{(a,i)} = 20n = \ell$, and $l_0^{(f,i)} + l_1^{(f,i)} + l_2^{(f,i)} = 20n = \ell$.
2. $l_1^{(a,i)} \ge 9n + 4 > 6n - 2 \ge 2 l_2^{(a,i)} \ge 4$, and $l_0^{(a,i)} - l_2^{(a,i)} = 4n + i - 2 \ge 4n - 1 \ge 3$. Also $l_1^{(a,i)} + 2 l_2^{(a,i)} = 16n + 2 - i \ge 15n + 2 > 10n = \ell / 2$.
3. For $i \le n - 1$: $l_1^{(f,i)} \ge 9n + 7 > 6n - 4 \ge 2 l_2^{(f,i)} \ge 8$.
4. In particular, for every $(l_0, l_1, l_2)$ above and corresponding $K \ge 1$, we have $l_2 \ge 2$, $\ell = l_0 + l_1 + l_2 \ge 20$, and $\frac{K \ell}{2} - l_2 \ge \frac{\ell}{2} - l_2 > l_2 \ge 2 > 0$.

### 3.2. Spike Weights and Target Threshold

For each $i \in \{1, \dots, n\}$, define the integer spike coefficients (all strictly positive integers since $\ell$ is even):
$$
S_a^{(i)} := \frac{(K_i - 1)\ell}{2} + l_1^{(a,i)},
\qquad
S_f^{(i)} := \begin{cases} \dfrac{(K_i - 1)\ell}{2} + l_1^{(f,i)} & \text{if } 1 \le i \le n - 1, \\[6pt] 0 & \text{if } i = n. \end{cases}
$$
For the top counter $c_{\mathrm{sum}}$, set for each $i \in \{1, \dots, n\}$:
$$
L_{i,u} := 17n - (4n + 4i - 2) + 1 = 13n - 4i + 3,
\qquad
L_{i,e} := 17n - (4n + 4i) + 1 = 13n - 4i + 1,
$$
$$
M_{i,u} := \max(A_i, B_i), \qquad M_{i,e} := \max(E_i, F_i),
\qquad
H_{\mathrm{play}} := \sum_{i=1}^{n} \bigl(L_{i,u} M_{i,u} + L_{i,e} M_{i,e}\bigr).
$$
Define the four non-negative integer spike amounts for each $i \in \{1, \dots, n\}$:
$$
\begin{aligned}
\mathrm{sp}_{a,i} &:= L_{i,u}(M_{i,u} - A_i)\,\sigma + S_a^{(i)}\,\beta_i, &
\mathrm{sp}_{b,i} &:= L_{i,u}(M_{i,u} - B_i)\,\sigma, \\
\mathrm{sp}_{e,i} &:= L_{i,e}(M_{i,e} - E_i)\,\sigma + S_f^{(i)}\,\varphi_i, &
\mathrm{sp}_{f,i} &:= L_{i,e}(M_{i,e} - F_i)\,\sigma.
\end{aligned}
$$

For each $i \in \{1, \dots, n\}$, define the honest $K_i$-block costs of $a_i$ (in units of $\alpha_i$):
$$
C_{A,i}^* := \frac{K_i(K_i - 1)}{2}\,\ell + K_i\bigl(l_1^{(a,i)} + l_2^{(a,i)}\bigr),
\qquad
C_{B,i}^* := K_i^2\,\ell - K_i\,l_2^{(a,i)},
$$
$$
\mu_{a,i} := \frac{C_{A,i}^* + C_{B,i}^*}{2 K_i} = \frac{3 K_i - 1}{4}\,\ell + \frac{l_1^{(a,i)}}{2},
\qquad
D_{a,i} := \frac{C_{B,i}^* - C_{A,i}^*}{2} = \frac{K_i(K_i + 1)}{4}\,\ell - \frac{K_i\bigl(l_1^{(a,i)} + 2 l_2^{(a,i)}\bigr)}{2}.
$$
Notice that:
- $C_{A,i}^* - K_i \mu_{a,i} = -D_{a,i}$ and $C_{B,i}^* - K_i \mu_{a,i} = +D_{a,i}$.
- Since $l_1^{(a,i)} + 2 l_2^{(a,i)} = \ell - (l_0^{(a,i)} - l_2^{(a,i)}) \le \ell - 3$, we have
  $$
  D_{a,i} \ge \frac{K_i(K_i + 1)}{4}\ell - \frac{K_i(\ell - 3)}{2} = \frac{K_i(K_i - 1)}{4}\ell + \frac{3 K_i}{2} \ge \frac{3 K_i}{2} \ge \frac{3}{2}.
  $$
- Since $l_1^{(a,i)} + 2 l_2^{(a,i)} > \ell / 2$, we have
  $$
  D_{a,i} = \frac{K_i^2 \ell}{4} + \frac{K_i}{2}\!\left(\frac{\ell}{2} - l_1^{(a,i)} - 2 l_2^{(a,i)}\right) < \frac{K_i^2 \ell}{4}.
  $$
- Since $4 \mid \ell$, we have $2 \mu_{a,i} \in \mathbb{Z}_{>0}$, and because $l_1^{(a,i)} < \ell$ and $K_i \ge 1$,
  $$
  \mu_{a,i} < \frac{3 K_i + 1}{4}\,\ell \le K_i \ell, \qquad
  S_a^{(i)} < \frac{K_i + 1}{2}\,\ell \le K_i \ell, \qquad
  S_f^{(i)} < K_i \ell.
  $$

Finally, set the per-pass target energy sum $\mu$ and the rational threshold $t$:
$$
\mu := H_{\mathrm{play}}\,\sigma + \sum_{i=1}^{n-1} S_f^{(i)}\,\varphi_i + \sum_{i=1}^{n} \bigl(S_a^{(i)}\,\beta_i + \mu_{a,i}\,\alpha_i\bigr),
\qquad
t := \frac{\mu}{\ell} = \frac{2\mu}{40n} \in \mathbb{Q}_{\ge 0}.
$$
(For $s \in \{0, \dots, 3n - 1\}$, write $\mu_{\le s}$ for the sum of terms in $\mu$ of scale $R^j$ with $j \le s$, $\mu_{< s} := \mu_{\le s - 1}$, and $\mu_{\le -1} := 0$.)

### 3.3. The Layered Graph $\mathcal{G}_\psi = (S_1, S_2 = \emptyset, E, w)$

Every vertex $v \in S_1$ lies on a unique layer $\mathrm{lay}(v) \in \{0, 1, \dots, 20n - 1\}$, and every edge $(v, v') \in E$ satisfies $\mathrm{lay}(v') \equiv \mathrm{lay}(v) + 1 \pmod{20n}$. Layer $0$ contains the single vertex $u_1 := \mathrm{pre}_0$, which is the initial state $s_{\mathrm{init}} := u_1$.

1. **Prefix chain** (layers $0, \dots, 4n$): vertices $\mathrm{pre}_0, \mathrm{pre}_1, \dots, \mathrm{pre}_{4n}$ with $\mathrm{lay}(\mathrm{pre}_k) = k$ and edges $\mathrm{pre}_k \xrightarrow{0} \mathrm{pre}_{k+1}$ for $0 \le k \le 4n - 1$. Identify $v_1 := \mathrm{pre}_{4n}$.
2. **Play gadget** (layers $4n, \dots, 8n$): for each $i \in \{1, \dots, n\}$, add distinct vertices $p_{i,0}, p_{i,1}$ (layer $4n + 4i - 3$), $e_i$ (layer $4n + 4i - 2$), $q_{i,0}, q_{i,1}$ (layer $4n + 4i - 1$), and $v_{i+1}$ (layer $4n + 4i$), with edges:
   $$
   v_i \xrightarrow{+\mathrm{sp}_{a,i}} p_{i,0} \xrightarrow{-\mathrm{sp}_{a,i} + \alpha_i + A_i \sigma} e_i,
   \qquad
   v_i \xrightarrow{+\mathrm{sp}_{b,i}} p_{i,1} \xrightarrow{-\mathrm{sp}_{b,i} + \beta_i + B_i \sigma} e_i,
   $$
   $$
   e_i \xrightarrow{+\mathrm{sp}_{e,i}} q_{i,0} \xrightarrow{-\mathrm{sp}_{e,i} + E_i \sigma} v_{i+1},
   \qquad
   e_i \xrightarrow{+\mathrm{sp}_{f,i}} q_{i,1} \xrightarrow{-\mathrm{sp}_{f,i} + \varphi_i + F_i \sigma} v_{i+1}.
   $$
3. **Middle padding chain** (layers $8n, \dots, 17n$): identify $\mathrm{mid}_0 := v_{n+1}$, add $\mathrm{mid}_1, \dots, \mathrm{mid}_{9n}$ with $\mathrm{lay}(\mathrm{mid}_k) = 8n + k$, and edges $\mathrm{mid}_k \xrightarrow{0} \mathrm{mid}_{k+1}$ for $0 \le k \le 9n - 1$. Identify $w_1 := \mathrm{mid}_{9n}$ (layer $17n$).
4. **Reset chain and shared exit chain** (layers $17n + 1, \dots, 20n - 1$):
   - Add $r_i$ at layer $17n + 1 + 3(n - i)$ for $i \in \{1, \dots, n\}$ (so $\mathrm{lay}(r_n) = 17n + 1$ and $\mathrm{lay}(r_1) = 20n - 2$).
   - For $i \in \{1, \dots, n - 1\}$, add $r'_i$ at layer $20n - 1 - 3i = \mathrm{lay}(r_{i+1}) + 1$, and $r''_{i,0}, r''_{i,1}$ at layer $20n - 3i = \mathrm{lay}(r_{i+1}) + 2$.
   - Add $t_1$ at layer $20n - 1$, and add shared padding vertices $\mathrm{pad}_{17n+2}, \mathrm{pad}_{17n+3}, \dots, \mathrm{pad}_{20n-1}$ with $\mathrm{lay}(\mathrm{pad}_s) = s$.
   - Add edges:
     - $w_1 \xrightarrow{-T\sigma} r_n$.
     - For each $i \in \{n, n - 1, \dots, 2\}$:
       $$
       r_i \xrightarrow{-K_i(\alpha_i + \beta_i)} r'_{i-1},
       \qquad
       r_i \xrightarrow{0} \mathrm{pad}_{\mathrm{lay}(r_i) + 1},
       $$
       $$
       r'_{i-1} \xrightarrow{0} r''_{i-1,0} \xrightarrow{0} r_{i-1},
       \qquad
       r'_{i-1} \xrightarrow{-K_{i-1}\varphi_{i-1}} r''_{i-1,1} \xrightarrow{0} r_{i-1}.
       $$
     - At $r_1$: $r_1 \xrightarrow{-K_1(\alpha_1 + \beta_1)} t_1 \xrightarrow{0} u_1$ and $r_1 \xrightarrow{0} \mathrm{pad}_{20n-1}$.
     - Exit chain: $\mathrm{pad}_s \xrightarrow{0} \mathrm{pad}_{s+1}$ for $17n + 2 \le s \le 20n - 2$, and $\mathrm{pad}_{20n-1} \xrightarrow{0} u_1$.

**Graph properties and size.** There are $|S_1| = (4n + 1) + 6n + 9n + n + 3(n - 1) + 1 + (3n - 2) = 26n - 3$ vertices, every vertex has out-degree $1$ or $2$ (no deadlocks), and every edge advances the layer by $+1 \pmod{20n}$ to distinct endpoints (no self-loops or parallel edges). Let $M := \max\bigl(\{T\} \cup \{A_i, B_i, E_i, F_i : 1 \le i \le n\}\bigr)$. Since $R = 20000\, n \cdot 4^{n-1}$ has $O(n)$ bits, $\sigma = R^{3n-1}$ has $O(n^2)$ bits, every edge weight has absolute value at most $20n \cdot (M + 1) \cdot R^{3n}$ (hence $O(n^2 + \log(M + 2))$ bits), and $t = (2\mu)/(40n)$ has numerator of $O(n^2 + \log(M + 2))$ bits and denominator $40n$. Thus $(\mathcal{G}_\psi, u_1, t)$ is computable in polynomial time.

### 3.4. Pass Parametrization and Truncated Systems

Because $\mathcal{G}_\psi$ is cyclic-$\ell$-layered with $\{u_1\} = \mathrm{lay}^{-1}(0)$, any path from $u_1$ back to $u_1$ of length $\ell$ (a *pass*) is uniquely specified by a choice tuple
$$
\tau = (x_1, \dots, x_n;\; y_1, \dots, y_n;\; z_1, \dots, z_n;\; w_1, \dots, w_{n-1}) \in \{0, 1\}^{4n - 1}
$$
satisfying the **stack-gating constraints**
$$
z_{i-1} \le z_i \quad\text{and}\quad w_{i-1} \le z_i \qquad \text{for all } i \in \{2, \dots, n\},
$$
where $x_i$ chooses $p_{i, x_i}$, $y_i$ chooses $q_{i, y_i}$, $z_i = 1$ means taking $r_i \to r'_{i-1}$ (or $r_1 \to t_1$ for $i = 1$), and $w_{i-1} = 1$ means taking $r'_{i-1} \to r''_{i-1, 1}$. Write $v(\tau) := \sum_{i=1}^{n} (u_i(x_i) + e_i(y_i))$.

For each $s \in \{-1, 0, 1, \dots, 3n - 1\}$, let $\mathcal{G}_{\le s}$ be the game on the exact same vertex and edge set $(S_1, \emptyset, E)$ obtained by replacing every radix power $R^j$ with $j > s$ by $0$ in all edge weights (so $\mathcal{G}_{\le 3n - 1} = \mathcal{G}_\psi$, and $\mathcal{G}_{\le -1}$ has all edge weights $0$). For a starting energy $c \in \mathbb{Z}_{\ge 0}$ at $u_1$ and a valid pass tuple $\tau$, denote by $c = c^{(0)}, c^{(1)}, \dots, c^{(\ell)}$ the sequence of energies along the $\ell$ edges of pass $\tau$ in $\mathcal{G}_{\le s}$. Call $(c, \tau)$ *feasible* in $\mathcal{G}_{\le s}$ if $c^{(j)} \ge 0$ for all $1 \le j \le \ell$, and define its pass energy sum $E_{\le s}(c, \tau) := \sum_{j=1}^{\ell} c^{(j)}$ (writing $E(c, \tau) := E_{\le 3n - 1}(c, \tau)$).

By linearity, at every step $j \in \{1, \dots, \ell\}$ of pass $\tau$ starting at $c$ in $\mathcal{G}_{\le 3n - 1}$:
- The $\sigma$-contribution to $E(c, \tau)$ from layers $1, \dots, 17n$ is
  $$
  \sum_{i=1}^{n} \Bigl(L_{i,u}(M_{i,u} - u_i(x_i)) + L_{i,u} u_i(x_i) + L_{i,e}(M_{i,e} - e_i(y_i)) + L_{i,e} e_i(y_i)\Bigr)\sigma = H_{\mathrm{play}}\,\sigma,
  $$
  completely independent of $\tau$, and from layers $17n + 1, \dots, 20n$ is $3n \bigl(v(\tau) - T\bigr)\sigma$.
- For each $i \in \{1, \dots, n\}$, $a_i$ (resp. $b_i$) enters at layer $t_{\mathrm{add}}^{(a,i)}$, stays through layer $\ell$ (contributing $(l_1^{(a,i)} + l_2^{(a,i)})(1 - x_i)\alpha_i$, resp. $S_a^{(i)}(1 - x_i)\beta_i + (l_1^{(a,i)} + l_2^{(a,i)}) x_i \beta_i$), and is reduced by $z_i K_i (\alpha_i + \beta_i)$ at layer $t_{\mathrm{rst}}^{(a,i)}$ (removing $l_2^{(a,i)} z_i K_i (\alpha_i + \beta_i)$ from layers $t_{\mathrm{rst}}^{(a,i)}, \dots, \ell$).
- For each $i \in \{1, \dots, n - 1\}$, $f_i$ enters at layer $t_{\mathrm{add}}^{(f,i)}$ (contributing $S_f^{(i)}(1 - y_i)\varphi_i + (l_1^{(f,i)} + l_2^{(f,i)}) y_i \varphi_i$) and is reduced by $w_i K_i \varphi_i$ at layer $t_{\mathrm{rst}}^{(f,i)}$ (removing $l_2^{(f,i)} w_i K_i \varphi_i$).

Thus:
$$
\begin{aligned}
E(c, \tau) = \ell c &+ \Bigl(H_{\mathrm{play}} + 3n\bigl(v(\tau) - T\bigr)\Bigr)\sigma \\
&+ \sum_{i=1}^{n-1} \Bigl(S_f^{(i)}(1 - y_i) + \bigl(l_1^{(f,i)} + l_2^{(f,i)}\bigr) y_i - l_2^{(f,i)} w_i K_i\Bigr)\varphi_i \\
&+ \sum_{i=1}^{n} \Bigl(S_a^{(i)}(1 - x_i) + \bigl(l_1^{(a,i)} + l_2^{(a,i)}\bigr) x_i - l_2^{(a,i)} z_i K_i\Bigr)\beta_i \\
&+ \sum_{i=1}^{n} \Bigl(\bigl(l_1^{(a,i)} + l_2^{(a,i)}\bigr)(1 - x_i) - l_2^{(a,i)} z_i K_i\Bigr)\alpha_i,
\end{aligned}
\tag{1}
$$
and $E_{\le s}(c, \tau)$ is obtained from (1) by dropping all terms multiplying $R^j$ with $j > s$. Similarly, the net energy change of pass $\tau$ in $\mathcal{G}_{\le 3n - 1}$ is
$$
c^{(\ell)} - c = \bigl(v(\tau) - T\bigr)\sigma
+ \sum_{i=1}^{n-1} (y_i - w_i K_i)\varphi_i
+ \sum_{i=1}^{n} (x_i - z_i K_i)\beta_i
+ \sum_{i=1}^{n} (1 - x_i - z_i K_i)\alpha_i.
\tag{2}
$$
We also note the uniform scale bounds for every $s \in \{0, \dots, 3n - 1\}$:
- Each pass adds $\Delta^+_{< s} \le \sum_{j=0}^{s-1} R^j \le 2 R^{s-1}$ and subtracts $\Delta^-_{< s} \le \sum_{j=0}^{s-1} K_1 R^j \le 2 K_1 R^{s-1}$ at scales $< s$ (both $0$ if $s = 0$).
- $\mu_{< s} \le K_1 \ell \sum_{j=0}^{s-1} R^j \le 2 K_1 \ell R^{s-1}$ (and $0$ if $s = 0$).
- For every $s \in \{0, \dots, 3n - 2\}$ belonging to round $i$ (so $s \in \{3i - 3, 3i - 2, 3i - 1\}$), since $R \ge 2 K_1$, we have $\mu_{< s} \le 2 K_1 \ell R^{s-1} \le \ell R^s \le K_i \ell R^s$, hence $\mu_{\le s} \le 2 K_i \ell R^s$.

---

## 4. Completeness (YES-Instance $\implies \mathcal{P}_1$ Wins)

Suppose $\sigma_{\exists} = (\sigma_1, \dots, \sigma_n)$ is a winning strategy for $\exists$ in $(\psi, T)$. We construct a $2^n$-pass cycle $\gamma = \tau_0 \tau_1 \cdots \tau_{2^n - 1}$ in $\mathcal{G}_\psi$ from $u_1$ back to $u_1$ as follows. For each $p \in \{0, 1, \dots, 2^n - 1\}$:
- Let $x_{p,i} := \lfloor p / 2^{n-i} \rfloor \bmod 2 \in \{0, 1\}$ (the $i$-th most significant bit of $p$) for $i \in \{1, \dots, n\}$.
- Let $y_{p,i} := \sigma_i(x_{p,1}, \dots, x_{p,i}) \in \{0, 1\}$ for $i \in \{1, \dots, n\}$.
- Let $z_{p,i} := \mathbf{1}[p \equiv 2^{n - i + 1} - 1 \pmod{2^{n - i + 1}}]$ for $i \in \{1, \dots, n\}$. (Equivalently, $z_{p,i} = 1$ iff $x_{p,i} = x_{p,i+1} = \dots = x_{p,n} = 1$.)
- Let $w_{p,i} := z_{p, i+1} \cdot y_{p,i}$ for $i \in \{1, \dots, n - 1\}$.

Clearly $z_{p, i-1} \le z_{p,i}$ and $w_{p, i-1} \le z_{p,i}$, so every $\tau_p$ is a valid pass tuple. Let $\pi := \gamma^\omega$ starting from $u_1$ with initial credit $c_0 = 0$.

1. **Non-negativity and exact return to $0$:** Start with $c_0 = 0$. By (2), each radix digit evolves independently without borrows or carries:
   - $c_{\mathrm{sum}}$: on every pass $p$, since $\sigma_{\exists}$ is winning, $v(\tau_p) = T$. Thus the $\sigma$-component increases during the play gadget from $0$ to $T\sigma$ (with non-negative intermediate spikes), and drops back to $0$ on $w_1 \to r_n$.
   - $f_i$ ($1 \le i \le n - 1$): partition $\{0, \dots, 2^n - 1\}$ into $2^i$ blocks of length $K_i = 2^{n - i}$ (the *$i$-blocks*). On each $i$-block $J$, $(x_{p,1}, \dots, x_{p,i})$ is constant, so $y_{p,i}$ takes a constant value $y_J \in \{0, 1\}$. If $y_J = 0$, the $\varphi_i$-component stays $0$ throughout $J$ (plus non-negative spikes $S_f^{(i)}\varphi_i$) and $w_{p,i} = 0$. If $y_J = 1$, it counts $0 \to 1 \to \dots \to K_i$ across $J$ and drops by $-K_i\varphi_i$ back to $0$ on the last pass of $J$ (where $z_{p, i+1} = 1$, hence $w_{p,i} = 1$).
   - $(a_i, b_i)$ ($1 \le i \le n$): partition $\{0, \dots, 2^n - 1\}$ into $2^{i-1}$ pairs of consecutive $i$-blocks, each of length $2 K_i$. On the first $K_i$ passes, $x_{p,i} = 0$ and $z_{p,i} = 0$, so the $\alpha_i$-component counts $0 \to 1 \to \dots \to K_i$ while the $\beta_i$-component stays $0$ (plus non-negative spikes $S_a^{(i)}\beta_i$). On the next $K_i$ passes, $x_{p,i} = 1$, so the $\alpha_i$-component stays $K_i$, the $\beta_i$-component counts $0 \to 1 \to \dots \to K_i$, and on the final pass ($z_{p,i} = 1$) both drop by $-K_i(\alpha_i + \beta_i)$ back to $0$.

   Since every spike is non-negative and removed only after being added, and every component remains $\ge 0$ at every intermediate vertex and equals $0$ after pass $2^n - 1$, $\pi$ satisfies $\mathrm{LB}(0)$ and is strictly periodic with expanded period $2^n \ell$.

2. **Exact average energy:** Summing (1) over $p = 0, \dots, 2^n - 1$:
   - The $\sigma$-contribution is $2^n H_{\mathrm{play}} \sigma$.
   - For each $i \in \{1, \dots, n - 1\}$ and each $i$-block $J$: if $y_J = 0$, the $\varphi_i$-contribution is $K_i S_f^{(i)} \varphi_i$; if $y_J = 1$, it is
     $$
     \left(\sum_{r=0}^{K_i - 1} \bigl(\ell r + l_1^{(f,i)} + l_2^{(f,i)}\bigr) - l_2^{(f,i)} K_i\right)\varphi_i
     = K_i\!\left(\frac{(K_i - 1)\ell}{2} + l_1^{(f,i)}\right)\varphi_i
     = K_i S_f^{(i)} \varphi_i.
     $$
     Summing over all $2^i$ blocks gives $2^n S_f^{(i)} \varphi_i$.
   - For each $i \in \{1, \dots, n\}$ and each $2 K_i$-pass pair of $i$-blocks: by the same identity, the first $K_i$ passes contribute $K_i S_a^{(i)} \beta_i$ and the second $K_i$ passes contribute $K_i S_a^{(i)} \beta_i$ (total $2 K_i S_a^{(i)} \beta_i$); the $\alpha_i$-contribution is $C_{A,i}^* \alpha_i$ on the first $K_i$ passes and $C_{B,i}^* \alpha_i$ on the second $K_i$ passes (total $(C_{A,i}^* + C_{B,i}^*)\alpha_i = 2 K_i \mu_{a,i} \alpha_i$). Summing over all $2^{i-1}$ pairs gives $2^n (S_a^{(i)} \beta_i + \mu_{a,i} \alpha_i)$.

   Hence $\sum_{p=0}^{2^n - 1} E(c_p, \tau_p) = 2^n \mu$, and by periodicity $\mathrm{AE}_{\sup}(\pi) = \mathrm{AE}_{\inf}(\pi) = \frac{2^n \mu}{2^n \ell} = t$. Therefore $\mathcal{P}_1$ wins `AEL` (for both $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$).

---

## 5. Soundness (NO-Instance $\implies \mathcal{P}_1$ Loses)

For a finite sequence of $m$ feasible passes $\mathcal{P} = \bigl((c_0, \tau_0), \dots, (c_{m-1}, \tau_{m-1})\bigr)$ in $\mathcal{G}_{\le s}$ (meaning $c_0 \in \mathbb{Z}_{\ge 0}$, each $(c_p, \tau_p)$ is feasible in $\mathcal{G}_{\le s}$ and ends at $c_{p+1}$), define its *excess*
$$
\Delta_{\le s}(\mathcal{P}) := \sum_{p=0}^{m-1} \bigl(E_{\le s}(c_p, \tau_p) - \mu_{\le s}\bigr).
$$
(For an empty sequence $m = 0$, set $\Delta_{\le s}(\mathcal{P}) := 0$.)

We first establish three elementary potential/excess inequalities for a single $K$-block (or single pass).

### Lemma 1 (Single-Counter $K$-Block Potential, for $f_i$ and $b_i$)

*Fix $i \in \{1, \dots, n\}$ and let $s = 3i - 1$ (counter $f_i$, requiring $i \le n - 1$) or $s = 3i - 2$ (counter $b_i$). Write $K := K_i$, $W := R^s$, $(l_0, l_1, l_2)$ for the corresponding timing triple, $S := \frac{(K-1)\ell}{2} + l_1$, and $\kappa := \frac{K\ell}{2} - l_2 > 0$. Define $\Psi : \mathbb{Q}_{\ge 0} \to \mathbb{Q}_{\le 0}$ by*
$$
\Psi(h) := \begin{cases} 0 & \text{if } 0 \le h < \tfrac{1}{2}, \\ -\kappa \min(h, 2K) & \text{if } h \ge \tfrac{1}{2}. \end{cases}
$$
*Let $\mathcal{B} = \bigl((c_0, \tau_0), \dots, (c_{K-1}, \tau_{K-1})\bigr)$ be a feasible $K$-pass block in $\mathcal{G}_{\le s}$ ending at $c_K$, such that for all $p \in \{0, \dots, K - 2\}$, no resets occur at scale $\le s$ (i.e., $z_{p, i} = 0$, and also $w_{p, i} = 0$ when $s = 3i - 1$; by stack-gating this forces $z_{p, j} = 0$ for all $j \le i$ and $w_{p, j} = 0$ for all $j < i$). Let $q_p \in \{0, 1\}$ denote the increment bit of scale $s$ on pass $p$ ($y_{p,i}$ for $f_i$; $x_{p,i}$ for $b_i$), and $r \in \{0, 1\}$ denote the reset bit of scale $s$ on pass $K - 1$ ($w_{K-1, i}$ for $f_i$; $z_{K-1, i}$ for $b_i$). Set $h := c_0 / W$ and $h' := c_K / W$. Then:*

1. **($s$-honest case)** *If $h < \frac{1}{2}$ and $h' < \frac{1}{2}$, then $\Psi(h) = \Psi(h') = 0$, and either $(q_0 = \dots = q_{K-1} = 0,\, r = 0)$ or $(q_0 = \dots = q_{K-1} = 1,\, r = 1)$. Moreover, letting $u_p := c_p - W \sum_{j=0}^{p-1} q_j$ for $0 \le p \le K - 1$ and $u_K := c_K$, the sequence $\mathcal{B}^{\mathrm{low}} := \bigl((u_0, \tau_0), \dots, (u_{K-1}, \tau_{K-1})\bigr)$ is feasible in $\mathcal{G}_{\le s - 1}$, ends at $u_K$, and satisfies $\Delta_{\le s}(\mathcal{B}) = \Delta_{\le s - 1}(\mathcal{B}^{\mathrm{low}})$.*
2. **(Non-$s$-honest case)** *If $h \ge \frac{1}{2}$ or $h' \ge \frac{1}{2}$, then*
   $$
   \Delta_{\le s}(\mathcal{B}) + \bigl(\Psi(h) - \Psi(h')\bigr) W \ge W.
   $$

*Proof.* Set $f := \sum_{p=0}^{K-1} q_p \in \{0, \dots, K\}$. By (2) (truncated to $\le s$), $c_K = c_0 + (f - r K) W + \delta_{< s}$ where $|\delta_{< s}| \le \max(2 K R^{s-1}, 2 K_1 R^{s-1}) = 2 K_1 R^{s-1}$. Thus $h' = h + f - r K + \varepsilon$ with
$$
|\varepsilon| = \frac{|\delta_{< s}|}{W} \le \frac{2 K_1}{R} = \frac{1}{500 \ell K_1} < \frac{1}{1000},
\qquad
K \ell |\varepsilon| \le \frac{1}{500}.
$$

*Part 1.* Suppose $h < \frac{1}{2}$ and $h' < \frac{1}{2}$. Then $|f - r K| \le |h' - h| + |\varepsilon| < \frac{1}{2} + \frac{1}{1000} < 1$. Since $f - r K \in \mathbb{Z}$, we obtain $f = r K$. As $f \in \{0, \dots, K\}$ and $r \in \{0, 1\}$, either $r = 0, f = 0$ (all $q_p = 0$) or $r = 1, f = K$ (all $q_p = 1$). Also $u_0 = c_0 \ge 0$. For $p \le K - 2$, no resets occur at all in $\mathcal{B}$, so on every step of pass $p$ in $\mathcal{G}_{\le s - 1}$ the running energy is at least $u_0 \ge 0$ (every spike is non-negative and immediately cancelled). The same holds on pass $K - 1$ up to layer $t_{\mathrm{rst}} - 1$. At layer $t_{\mathrm{rst}}$ of pass $K - 1$, the scale-$s$ component equals $(f - r K) W = 0$, so from layer $t_{\mathrm{rst}}$ through $\ell$ the running energy of $\mathcal{G}_{\le s - 1}$ coincides with that of $\mathcal{G}_{\le s}$ and is therefore $\ge 0$ (ending at $c_K = u_K$). By (1) and the exact block-sum calculation from Section 4, the scale-$s$ contribution to $\sum_{p=0}^{K-1} E_{\le s}(c_p, \tau_p)$ equals $K S W$ in both cases, cancelling the $K S W$ term in $K \mu_{\le s}$ and leaving $\Delta_{\le s}(\mathcal{B}) = \Delta_{\le s - 1}(\mathcal{B}^{\mathrm{low}})$.

*Part 2.* For every $p \in \{0, \dots, K - 1\}$, no resets occur in passes $0, \dots, p - 1$, so $c_p \ge c_0 + W \sum_{j=0}^{p-1} q_j$. Dropping the non-negative scale-$< s$ increments and spikes in (1) and bounding the scale-$< s$ reset subtraction on pass $K - 1$ by $\ell \Delta^-_{< s} \le 2 \ell K_1 R^{s-1}$, we get
$$
\sum_{p=0}^{K-1} E_{\le s}(c_p, \tau_p)
\ge K \ell c_0 + W\!\left(\ell \sum_{p=0}^{K-1} \sum_{j=0}^{p-1} q_j + (l_1 + l_2) f + S(K - f) - l_2 r K\right) - 2 \ell K_1 R^{s-1}.
$$
Since $\sum_{p=0}^{K-1} \sum_{j=0}^{p-1} q_j = \sum_{j=0}^{K-1} (K - 1 - j) q_j$ is the sum of $f$ distinct elements of $\{0, \dots, K - 1\}$, it is at least $\sum_{m=0}^{f-1} m = \frac{f(f - 1)}{2}$. Using $S = \frac{K-1}{2}\ell + l_1$, check the exact identity
$$
\frac{\ell}{2} f(f - 1) + (l_1 + l_2) f + S(K - f) - l_2 r K
= K S - \frac{\ell}{2} f(K - f) + l_2(f - r K).
$$
Subtracting $K \mu_{\le s} = K S W + K \mu_{< s}$, setting $\eta := \frac{K \mu_{< s} + 2 \ell K_1 R^{s-1}}{W} \le \frac{4 \ell K_1^2}{R} = \frac{1}{250}$, and dividing by $W$ yields
$$
\Lambda := \frac{\Delta_{\le s}(\mathcal{B})}{W} + \Psi(h) - \Psi(h')
\ge K \ell h - \frac{\ell}{2} f(K - f) + l_2(f - r K) - \eta + \Psi(h) - \Psi(h').
$$
Recall $0 < \kappa = \frac{K\ell}{2} - l_2 < \frac{K\ell}{2}$, $l_2 < \frac{K\ell}{2}$, $\frac{f(K-f)}{2} \le \frac{K^2}{8}$, $\ell \ge 20$, and $\frac{3}{2} K \ell |\varepsilon| + \eta < \frac{1}{100}$. We check the four exhaustive cases with $\max(h, h') \ge \frac{1}{2}$:

- **Case 2a ($h \ge 2K$):** Then $h' \ge h - K + \varepsilon \ge K - |\varepsilon| > \frac{1}{2}$, so $\min(h', 2K) \ge K - |\varepsilon|$ and $\Psi(h) - \Psi(h') = -\kappa(2K - \min(h', 2K)) \ge -\kappa(K + |\varepsilon|) > -\frac{K^2 \ell}{2} - \frac{K\ell}{2}|\varepsilon|$. Since $K\ell h \ge 2 K^2 \ell$ and $l_2(f - r K) \ge -l_2 K > -\frac{K^2 \ell}{2}$, we obtain $\Lambda \ge \bigl(2 - \frac{1}{8} - \frac{1}{2} - \frac{1}{2}\bigr) K^2 \ell - \frac{1}{100} = \frac{7}{8} K^2 \ell - \frac{1}{100} > 17 > 1$.
- **Case 2b ($h < 2K$ and $h' \ge 2K$):** Here $\Psi(h) \ge -\kappa h$ and $\Psi(h') = -2 K \kappa$, so $\Psi(h) - \Psi(h') \ge \kappa(2K - h) > 0$.
  - If $r = 0$: $h = h' - f - \varepsilon \ge K - |\varepsilon|$ and $l_2 f \ge 0$, giving $\Lambda \ge \frac{7}{8} K^2 \ell - K\ell|\varepsilon| - \eta > 17 > 1$.
  - If $r = 1$: since $h < 2K$, having $f \le K - 1$ would force $h' < 2K - 1 + |\varepsilon| < 2K$; thus $f = K$ and $h = h' - \varepsilon \ge 2K - |\varepsilon|$, giving $\Lambda \ge 2 K^2 \ell - K\ell|\varepsilon| - \eta > 39 > 1$.
- **Case 2c ($h < 2K$ and $\frac{1}{2} \le h' < 2K$):** Here $\Psi(h) \ge -\kappa h$ and $\Psi(h') = -\kappa h'$, so $\Psi(h) - \Psi(h') \ge \kappa(h' - h) = \bigl(\frac{K\ell}{2} - l_2\bigr)(f - r K) + \kappa \varepsilon$. The $l_2(f - r K)$ terms cancel:
  $$
  \Lambda \ge K \ell h - \frac{\ell}{2} f(K - f) + \frac{K \ell}{2}(f - r K) - \frac{K\ell}{2}|\varepsilon| - \eta.
  $$
  - If $r = 0$: $-\frac{\ell}{2} f(K - f) + \frac{K\ell}{2} f = \frac{\ell}{2} f^2$. If $f \ge 1$, $\Lambda \ge \frac{\ell}{2} - \frac{1}{100} > 9 > 1$. If $f = 0$, then $h = h' - \varepsilon \ge \frac{1}{2} - |\varepsilon| > \frac{1}{4}$, so $\Lambda \ge \frac{K\ell}{4} - \frac{1}{100} > 4 > 1$.
  - If $r = 1$: substituting $h = h' + (K - f) - \varepsilon$ yields
    $$
    K\ell h - \frac{\ell}{2} f(K - f) - \frac{K\ell}{2}(K - f) = K\ell h' + \frac{\ell}{2}(K - f)^2 - K\ell \varepsilon,
    $$
    so $\Lambda \ge K\ell h' - \frac{3}{2} K\ell|\varepsilon| - \eta \ge \frac{K\ell}{2} - \frac{1}{100} > 9 > 1$.
- **Case 2d ($\frac{1}{2} \le h < 2K$ and $h' < \frac{1}{2}$):** Here $\Psi(h) = -\kappa h$ and $\Psi(h') = 0$.
  - If $r = 0$: since $h' = h + f + \varepsilon < \frac{1}{2}$ and $h \ge \frac{1}{2}$, we must have $f = 0$. Thus $\Lambda \ge (K\ell - \kappa) h - \eta > \frac{K\ell}{2} \cdot \frac{1}{2} - \eta > 4 > 1$.
  - If $r = 1$: substituting $h = h' + (K - f) - \varepsilon$ into $(K\ell - \kappa) h$ and using $K\ell - \kappa = \frac{K\ell}{2} + l_2$ yields
    $$
    (K\ell - \kappa) h - \frac{\ell}{2} f(K - f) - l_2(K - f) = (K\ell - \kappa) h' + \frac{\ell}{2}(K - f)^2 - (K\ell - \kappa)\varepsilon.
    $$
    Since $\frac{K\ell}{2} < K\ell - \kappa < K\ell$, we get $\Lambda \ge \frac{K\ell}{2} h' + \frac{\ell}{2}(K - f)^2 - K\ell|\varepsilon| - \eta$. If $f \le K - 1$, $\Lambda \ge \frac{\ell}{2} - \frac{1}{100} > 9 > 1$. If $f = K$, then $h' = h + \varepsilon \ge \frac{1}{2} - |\varepsilon| > \frac{1}{4}$, so $\Lambda \ge \frac{K\ell}{8} - \frac{1}{100} > 2 > 1$.

In every case $\Lambda \ge 1$, completing the proof. $\square$

---

### Lemma 2 (Paired-Counter $K$-Block Potential, for $a_i$)

*Fix $i \in \{1, \dots, n\}$, set $s := 3i - 3$, $K := K_i$, $W_a := R^s = \alpha_i$, $D_a := D_{a,i}$, and $(l_0, l_1, l_2) := (l_0^{(a,i)}, l_1^{(a,i)}, l_2^{(a,i)})$. Define the two-value step potential $\Psi_a : \mathbb{Q}_{\ge 0} \to \{-D_a, 0\}$ by*
$$
\Psi_a(h) := \begin{cases} 0 & \text{if } 0 \le h < K, \\ -D_a & \text{if } h \ge K. \end{cases}
$$
*Let $\mathcal{B} = \bigl((c_0, \tau_0), \dots, (c_{K-1}, \tau_{K-1})\bigr)$ be a feasible $K$-pass block in $\mathcal{G}_{\le s}$ ending at $c_K$, such that no resets at scale $\le s$ occur on passes $0, \dots, K - 2$, and $\mathcal{B}$ is either **Type A** ($x_{p,i} = 0$ for all $p$ and $z_{K-1, i} = 0$) or **Type B** ($x_{p,i} = 1$ for all $p$ and $z_{K-1, i} = 1$). Set $h := c_0 / W_a$ and $h' := c_K / W_a$. Call $\mathcal{B}$ **$a_i$-honest** if either (Type A with $h < \frac{1}{2}$ and $h' < K + \frac{1}{2}$) or (Type B with $K \le h < K + \frac{1}{2}$ and $h' < \frac{1}{2}$). Then:*

1. **($a_i$-honest case)** *Setting $u_p := c_p - p W_a$ ($0 \le p \le K$) for Type A, or $u_p := c_p - K W_a$ ($0 \le p \le K - 1$) and $u_K := c_K$ for Type B, the sequence $\mathcal{B}^{\mathrm{low}} := \bigl((u_0, \tau_0), \dots, (u_{K-1}, \tau_{K-1})\bigr)$ is feasible in $\mathcal{G}_{\le s - 1}$, ends at $u_K$, and satisfies*
   $$
   \Delta_{\le s}(\mathcal{B}) + \bigl(\Psi_a(h) - \Psi_a(h')\bigr) W_a = \Delta_{\le s - 1}(\mathcal{B}^{\mathrm{low}}).
   $$
   *(In particular, an $a_i$-honest Type A block moves $h$ from $[0, \frac{1}{2})$ to $[K, K + \frac{1}{2})$, and an $a_i$-honest Type B block moves $h$ from $[K, K + \frac{1}{2})$ to $[0, \frac{1}{2})$.)*
2. **(Non-$a_i$-honest case)** *Otherwise,*
   $$
   \Delta_{\le s}(\mathcal{B}) + \bigl(\Psi_a(h) - \Psi_a(h')\bigr) W_a \ge \frac{1}{4}\, W_a.
   $$

*Proof.* By (2) (truncated to $\le s$), $h' = h + K + \varepsilon$ for Type A and $h' = h - K + \varepsilon$ for Type B, where $|\varepsilon| \le \frac{2 K_1}{R} < \frac{1}{1000}$ and $K \ell |\varepsilon| \le \frac{1}{500}$; moreover, for Type A no resets occur on pass $K - 1$ either, so $\varepsilon \ge 0$ (and if $s = 0$, $\varepsilon = 0$). Set $\eta_a := \frac{K \mu_{< s} + 2 \ell K_1 R^{s-1}}{W_a}$ (with $\eta_a := 0$ if $s = 0$), so $\eta_a \le \frac{1}{250}$. Recall $\frac{3}{2} \le D_a < \frac{K^2 \ell}{4}$ and $K \ell |\varepsilon| + \eta_a < \frac{1}{100}$.

*Part 1.* If $\mathcal{B}$ is $a_i$-honest Type A, then $u_0 = c_0 \ge 0$, no resets occur anywhere in $\mathcal{B}$, so $\mathcal{B}^{\mathrm{low}}$ stays $\ge u_0 \ge 0$ and ends at $u_K = c_K - K W_a \ge 0$ (as $\varepsilon \ge 0$). Also $h < \frac{1}{2} < K \le h'$, so $\Psi_a(h) - \Psi_a(h') = +D_a$. By (1), the $\alpha_i$-part of $\Delta_{\le s}(\mathcal{B})$ is $(C_{A,i}^* - K \mu_{a,i}) W_a = -D_a W_a$, which cancels $+D_a W_a$ identically. If $\mathcal{B}$ is $a_i$-honest Type B, then $u_0 = c_0 - K W_a \ge 0$; no resets occur before layer $t_{\mathrm{rst}}^{(a,i)}$ of pass $K - 1$, and at that layer the $\alpha_i$-component drops from $K W_a$ to $0$, so from layer $t_{\mathrm{rst}}^{(a,i)}$ onward the energy of $\mathcal{G}_{\le s - 1}$ matches $\mathcal{G}_{\le s}$ and stays $\ge 0$ (ending at $u_K = c_K \ge 0$). Here $h' < \frac{1}{2} < K \le h$, so $\Psi_a(h) - \Psi_a(h') = -D_a$, cancelling $(C_{B,i}^* - K \mu_{a,i}) W_a = +D_a W_a$ identically.

*Part 2.* Let $\Lambda_a := \frac{\Delta_{\le s}(\mathcal{B})}{W_a} + \Psi_a(h) - \Psi_a(h')$.
- **Type A:** Since $c_p \ge c_0 + p W_a$ and no resets occur, (1) gives $\Delta_{\le s}(\mathcal{B}) \ge K \ell c_0 + (C_{A,i}^* - K \mu_{a,i}) W_a - K \mu_{< s} \ge W_a(K \ell h - D_a - \eta_a)$. Since $\varepsilon \ge 0$, $h' \ge K$, so $\Psi_a(h') = -D_a$ and $\Lambda_a \ge K \ell h + \Psi_a(h) - \eta_a$.
  - If $h < \frac{1}{2}$ and $h' \ge K + \frac{1}{2}$: then $h = h' - K - \varepsilon \ge \frac{1}{2} - |\varepsilon| > \frac{1}{4}$ and $\Psi_a(h) = 0$, so $\Lambda_a > \frac{K\ell}{4} - \eta_a > 4$.
  - If $\frac{1}{2} \le h < K$: $\Psi_a(h) = 0$, so $\Lambda_a \ge \frac{K\ell}{2} - \eta_a > 9$.
  - If $h \ge K$: $\Psi_a(h) = -D_a$, so $\Lambda_a \ge K^2 \ell - \frac{K^2 \ell}{4} - \eta_a = \frac{3}{4} K^2 \ell - \eta_a > 14$.
- **Type B:** Since $c_p \ge c_0$ and the scale-$< s$ reset subtraction removes at most $\ell \Delta^-_{< s} \le 2 \ell K_1 R^{s-1}$, (1) gives $\Delta_{\le s}(\mathcal{B}) \ge K \ell c_0 - l_2 K W_a - K \mu_{a,i} W_a - \eta_a W_a = W_a\bigl(K \ell (h - K) + D_a - \eta_a\bigr)$. Since $h' \ge 0$, $h \ge K - \varepsilon \ge K - |\varepsilon|$.
  - If $K - |\varepsilon| \le h < K$: then $h' = h - K + \varepsilon < \varepsilon < \frac{1}{1000} < K$, so $\Psi_a(h) = \Psi_a(h') = 0$, giving $\Lambda_a \ge -K\ell|\varepsilon| + D_a - \eta_a > \frac{3}{2} - \frac{1}{100} > 1$.
  - If $K \le h < K + \frac{1}{2}$ and $h' \ge \frac{1}{2}$: then $h' < \frac{1}{2} + |\varepsilon| < 1 \le K$, so $\Psi_a(h) = -D_a$ and $\Psi_a(h') = 0$; since $h - K = h' - \varepsilon > \frac{1}{4}$, $\Lambda_a \ge K\ell(h - K) - \eta_a > \frac{K\ell}{4} - \eta_a > 4$.
  - If $h \ge K + \frac{1}{2}$ and $h' < K$: $\Psi_a(h) = -D_a$, $\Psi_a(h') = 0$, so $\Lambda_a \ge \frac{K\ell}{2} - \eta_a > 9$.
  - If $h \ge K + \frac{1}{2}$ and $h' \ge K$: $\Psi_a(h) = \Psi_a(h') = -D_a$, so $\Lambda_a \ge \frac{K\ell}{2} + D_a - \eta_a > 10$.

Every case gives $\Lambda_a \ge \frac{1}{4}$. $\square$

---

### Lemma 3 (Single-Pass Top-Counter Bound, for $c_{\mathrm{sum}}$)

*Let $(c, \tau)$ be a feasible pass in $\mathcal{G}_\psi = \mathcal{G}_{\le 3n - 1}$ ending at $c'$. Call $(c, \tau)$ **top-honest** if $c < \frac{1}{2}\sigma$ and $c' < \frac{1}{2}\sigma$ and $v(\tau) = T$. Then:*
1. *If $(c, \tau)$ is top-honest, then $(c, \tau)$ is feasible in $\mathcal{G}_{\le 3n - 2}$, ends at $c'$, and satisfies $E(c, \tau) - \mu = E_{\le 3n - 2}(c, \tau) - \mu_{\le 3n - 2}$.*
2. *If $(c, \tau)$ is not top-honest, then $E(c, \tau) - \mu \ge \frac{1}{2}\sigma$.*

*Proof.* Set $s := 3n - 1$ (so $\sigma = R^s$). Note $\mu_{< s} \le 2 K_1 \ell R^{s-1} \le \frac{1}{500}\sigma$, $\Delta^+_{< s} \le 2 R^{s-1} < \frac{1}{100}\sigma$, and $\Delta^-_{< s} \le 2 K_1 R^{s-1} < \frac{1}{100}\sigma$.

For Part 1, when $v(\tau) = T$, up to layer $17n$ no resets occur so $\mathcal{G}_{\le s - 1}$ stays $\ge c \ge 0$; on $w_1 \to r_n$ the $\sigma$-component drops from $T\sigma$ to $0$, so layers $17n + 1, \dots, 20n$ of $\mathcal{G}_{\le s - 1}$ match $\mathcal{G}_\psi$ and stay $\ge 0$ (ending at $c'$). The $H_{\mathrm{play}}\sigma$ term in (1) cancels directly.

For Part 2, along layers $1, \dots, 17n$, no resets occur and all lower-scale increments and spikes are non-negative, so the energy sum over layers $1, \dots, 17n$ is at least $17n c + H_{\mathrm{play}}\sigma$, while the energy sum over layers $17n + 1, \dots, 20n$ is at least $0$ (by feasibility). Thus always $E(c, \tau) - \mu \ge 17n c - \mu_{< s}$.
- If $c \ge \frac{1}{2}\sigma$: $E(c, \tau) - \mu \ge \frac{17n}{2}\sigma - \frac{1}{500}\sigma > \sigma$.
- If $c < \frac{1}{2}\sigma$ and $v(\tau) \le T - 1$: the energy at layer $17n + 1$ ($r_n$) is $c + (v(\tau) - T)\sigma + \Delta^+_{< s} < \frac{1}{2}\sigma - \sigma + \frac{1}{100}\sigma < 0$, contradicting feasibility.
- If $c < \frac{1}{2}\sigma$ and $v(\tau) \ge T + 1$: at layer $17n + 1$ ($r_n$), the energy is $c + (v(\tau) - T)\sigma + \Delta^+_{< s} \ge \sigma$ (and all later layers are $\ge 0$). Hence $E(c, \tau) - \mu \ge \sigma - \mu_{< s} > \frac{1}{2}\sigma$.
- If $c < \frac{1}{2}\sigma$, $v(\tau) = T$, and $c' \ge \frac{1}{2}\sigma$: since $c' = c + \Delta^+_{< s} - \Delta^-_{< s} \le c + \frac{1}{100}\sigma$, we have $c \ge \frac{1}{4}\sigma$, so $E(c, \tau) - \mu \ge \frac{17n}{4}\sigma - \frac{1}{500}\sigma > \sigma$. $\square$

---

### Theorem 2 (Open-Path Honest-Interval Decomposition)

Define the constants $B_s := 8 \ell K_1^2 R^s$, $C_s := (4 + s) K_1$, and $E_s := 2 s K_1$ for $s \in \{0, \dots, 3n - 1\}$.

For each $i \in \{1, \dots, n\}$, call a finite non-empty contiguous sequence of passes $\mathcal{I}$ (a subinterval of pass indices) **honest up to round $i$** (aligned with a residue $a_0 \in \{0, \dots, K_i - 1\}$) if $|\mathcal{I}| = q K_1$ for some integer $q \ge 1$, partitioning into consecutive $K_1$-blocks $U_0, \dots, U_{q-1}$ each ending at an index $\equiv a_0 - 1 \pmod{K_i}$, such that:
- *(H1)* $U_0, \dots, U_{q-1}$ strictly alternate between Type A and Type B for $(a_1, b_1)$ (where Type A means $x_{p,r} = z_{p,r} = 0$ throughout the block, and Type B means $x_{p,r} = 1$ throughout with $z_{p,r} = 1$ only at the last pass);
- *(H2)* when $i \ge 2$, for every $r \in \{1, \dots, i\}$, subdividing each $K_1$-block $U_j$ into its $2^{r-1}$ consecutive $r$-blocks of length $K_r = 2^{n-r}$ (indexed $0, 1, \dots, 2^{r-1} - 1$):
  - if $r \ge 2$, even-indexed $r$-blocks are Type A for $(a_r, b_r)$ and odd-indexed $r$-blocks are Type B for $(a_r, b_r)$;
  - if $r \le i - 1$, on each $r$-block, $y_{p,r}$ is constant and $w_{p,r}$ equals that constant at the last pass of the $r$-block (and $0$ elsewhere).

We claim two statements by simultaneous induction on $i = 1, 2, \dots, n$:

- **$\mathbf{P}_{\mathrm{ab}}(i)$** ($s = 3i - 2$, $1 \le i \le n$): Let $\mathcal{P}$ be any feasible $m$-pass path ($m \ge 1$) in $\mathcal{G}_{\le 3i - 2}$ indexed by $\{0, \dots, m - 1\}$ such that for some $a_0 \in \{0, \dots, K_i - 1\}$, $z_{p,i} = 1$ occurs only when $p \equiv a_0 - 1 \pmod{K_i}$. Then:
  1. $Y := \Delta_{\le 3i - 2}(\mathcal{P}) + B_{3i - 2} \ge 0$;
  2. there exist $r \ge 0$ pairwise-disjoint contiguous subintervals $\mathcal{I}_1, \dots, \mathcal{I}_r \subseteq \{0, \dots, m - 1\}$ such that each $\mathcal{I}_j$ is honest up to round $i$ (aligned with $a_0$), with
     $$
     m - \sum_{j=1}^{r} |\mathcal{I}_j| \le C_{3i - 2} Y + E_{3i - 2},
     \qquad
     r \le C_{3i - 2} Y + 1.
     $$
- **$\mathbf{P}_{\mathrm{f}}(i)$** ($s = 3i - 1$, $1 \le i \le n - 1$): Let $\mathcal{P}$ be any feasible $m$-pass path ($m \ge 1$) in $\mathcal{G}_{\le 3i - 1}$ indexed by $\{0, \dots, m - 1\}$ such that for some $a_0 \in \{0, \dots, K_i - 1\}$, neither $w_{p,i}$ nor $z_{p,i}$ equals $1$ unless $p \equiv a_0 - 1 \pmod{K_i}$. Then:
  1. $Y := \Delta_{\le 3i - 1}(\mathcal{P}) + B_{3i - 1} \ge 0$;
  2. there exist $r \ge 0$ pairwise-disjoint contiguous subintervals $\mathcal{I}_1, \dots, \mathcal{I}_r \subseteq \{0, \dots, m - 1\}$ such that each $\mathcal{I}_j$ is honest up to round $i$ (aligned with $a_0$) *and*, on every $K_i$-block of $\mathcal{I}_j$ (ending at $p \equiv a_0 - 1 \pmod{K_i}$), $y_{p,i}$ is constant and $w_{p,i}$ equals that constant at the last pass (and $0$ elsewhere), with
     $$
     m - \sum_{j=1}^{r} |\mathcal{I}_j| \le C_{3i - 1} Y + E_{3i - 1},
     \qquad
     r \le C_{3i - 1} Y + 1.
     $$

*Proof.* First record the elementary arithmetic of the constants for all $s \in \{1, \dots, 3n - 1\}$:
- $B_{s-1} = \frac{8 \ell K_1^2}{R} R^s = \frac{1}{125} R^s < \frac{1}{100} R^s$.
- $B_s - 5 \ell K_1^2 R^s - B_{s-1} > 2 \ell K_1^2 R^s > 0$.
- $8(K_1 + E_{s-1}) \le 8(1 + 6n) K_1 \le 56 n K_1 < 20000 n K_1^2 = R \le R^s$.

**Step 1: Helper for $\mathbf{P}_{\mathrm{a}}(i)$ (scales $\le s - 1 = 3i - 3$, for any $i \in \{1, \dots, n\}$).**
Suppose $\mathcal{R}$ is a feasible path in $\mathcal{G}_{\le 3i - 3}$ consisting of $M \ge 1$ consecutive $K_i$-blocks $\mathcal{B}_0, \dots, \mathcal{B}_{M-1}$ (total length $m' = M K_i$), each either Type A or Type B for $(a_i, b_i)$, with no resets at scale $\le 3i - 3$ outside the last pass of each block. Let $h_b := c_{b K_i} / \alpha_i$. By Lemma 2, if $D \ge 0$ of these blocks are non-$a_i$-honest, they partition the remaining $a_i$-honest blocks into $q \in \{0, \dots, D + 1\}$ maximal non-empty contiguous runs $\mathcal{Q}_1, \dots, \mathcal{Q}_q$. On each $\mathcal{Q}_c$, the $a_i$-honest blocks strictly alternate Type A and Type B (since $[0, \frac{1}{2}) \cap [K_i, K_i + \frac{1}{2}) = \emptyset$), and their truncated versions $\mathcal{Q}_c^{\mathrm{low}}$ are feasible in $\mathcal{G}_{\le 3i - 4}$. Summing Lemma 2 over $b = 0, \dots, M - 1$ telescopes $\Psi_a(h_b) - \Psi_a(h_{b+1})$ to $\Psi_a(h_0) - \Psi_a(h_M) \le D_{a,i} < \frac{1}{4} K_i^2 \ell$, giving
$$
\Delta_{\le 3i - 3}(\mathcal{R}) \ge \frac{1}{4} D \alpha_i - \frac{1}{4} \ell K_i^2 \alpha_i + \sum_{c=1}^{q} \Delta_{\le 3i - 4}(\mathcal{Q}_c^{\mathrm{low}}).
$$
- *If $i = 1$:* $\alpha_1 = 1$ and $\Delta_{\le -1} \equiv 0$, so $Y' := \Delta_{\le 0}(\mathcal{R}) + B_0 \ge \frac{1}{4} D + \bigl(8 - \frac{1}{4}\bigr)\ell K_1^2 \ge \frac{1}{4} D \ge 0$. Taking the intervals $\{\mathcal{Q}_1, \dots, \mathcal{Q}_q\}$ (each already an alternating run of $K_1$-blocks of Type A / Type B!), the uncovered passes are $D K_1 \le 4 K_1 Y' = C_0 Y' + E_0$ and $q \le D + 1 \le 4 Y' + 1 \le C_0 Y' + 1$.
- *If $i \ge 2$:* On each $\mathcal{Q}_c$, because the $K_i$-blocks strictly alternate Type A and Type B, the index set $\{p \in \mathcal{Q}_c : z_{p,i} = 1\}$ consists of the last passes of the Type B blocks, which is strictly periodic of period $2 K_i = K_{i-1}$! Moreover, the full $K_{i-1}$-blocks aligned with that set are precisely the pairs (Type A $K_i$-block, Type B $K_i$-block):
  - if $\mathcal{Q}_c$ starts with Type A, then $a_0' = 0$ and the full $K_{i-1}$-blocks are $(0\text{-th A}, 1\text{-st B}), (2\text{-nd A}, 3\text{-rd B}), \dots$;
  - if $\mathcal{Q}_c$ starts with Type B, then $a_0' = K_i$, the prefix is the $0$-th B block, and the full $K_{i-1}$-blocks are $(1\text{-st A}, 2\text{-nd B}), (3\text{-rd A}, 4\text{-th B}), \dots$.
  Adding $B_{3i - 3}$ and using $q \le D + 1$ yields (with $s' := 3i - 3 \ge 3$ and $\alpha_i = R^{s'}$):
  $$
  Y' := \Delta_{\le s'}(\mathcal{R}) + B_{s'}
  \ge D\!\left(\frac{1}{4} R^{s'} - B_{s'-1}\right) + \bigl(B_{s'} - \tfrac{1}{4}\ell K_i^2 R^{s'} - B_{s'-1}\bigr) + \sum_{c=1}^{q} \underbrace{\bigl(\Delta_{\le s'-1}(\mathcal{Q}_c^{\mathrm{low}}) + B_{s'-1}\bigr)}_{=: Y_c \ge 0\text{ by }\mathbf{P}_{\mathrm{f}}(i-1)}.
  $$
  Hence $Y' \ge 0$, $\sum_{c=1}^{q} Y_c \le Y'$, and $D \le \frac{8}{R^{s'}} Y'$ (as $\frac{1}{4} R^{s'} - B_{s'-1} > \frac{1}{8} R^{s'}$). Applying $\mathbf{P}_{\mathrm{f}}(i - 1)$ to each $\mathcal{Q}_c^{\mathrm{low}}$ and taking the union of all returned subintervals (every $K_{i-1}$-block in each returned subinterval is a pair (Type A, Type B) of $K_i$-blocks, so condition (H2) holds up to round $i$!), the total number of uncovered passes is at most
  $$
  D K_i + \sum_{c=1}^{q} (C_{s'-1} Y_c + E_{s'-1})
  \le C_{s'-1} Y' + D(K_i + E_{s'-1}) + E_{s'-1}
  \le (C_{s'-1} + 1) Y' + E_{s'-1}
  \le C_{s'} Y' + E_{s'},
  $$
  and the total number of intervals is at most $\sum_{c=1}^{q}(C_{s'-1} Y_c + 1) \le C_{s'-1} Y' + D + 1 \le C_{s'} Y' + 1$, using $\frac{8(K_i + E_{s'-1})}{R^{s'}} < 1$.

**Step 2: Proof of $\mathbf{P}_{\mathrm{ab}}(i)$ from Step 1, and $\mathbf{P}_{\mathrm{f}}(i)$ from $\mathbf{P}_{\mathrm{ab}}(i)$.**
Both follow the exact same argument using Lemma 1! Let $s = 3i - 2$ (for $\mathbf{P}_{\mathrm{ab}}(i)$) or $s = 3i - 1$ (for $\mathbf{P}_{\mathrm{f}}(i)$), $K := K_i$, and $W := R^s$. Let $\mathcal{P}$ be a feasible $m$-pass path ($m \ge 1$) in $\mathcal{G}_{\le s}$ with resets allowed only at $p \equiv a_0 - 1 \pmod K$ ($a_0 \in \{0, \dots, K - 1\}$).

- If $m < a_0 + K$, take $r = 0$ (no intervals). Since every energy in $\mathcal{P}$ is $\ge 0$ and $m \le 2K - 2$, we have $\Delta_{\le s}(\mathcal{P}) \ge -m \mu_{\le s} \ge -2(K - 1) \cdot 2 K \ell R^s \ge -4 \ell K^2 R^s > -B_s$, so $Y \ge 0$; uncovered passes $= m \le 2 K_1 \le E_s$ (as $s \ge 1$); and $r = 0 \le 1$.
- Otherwise, let $B := \lfloor (m - a_0) / K \rfloor \ge 1$, splitting $\{0, \dots, m - 1\}$ into: a prefix of length $a_0 \le K - 1$, $B$ full $K$-blocks $\mathcal{B}_0, \dots, \mathcal{B}_{B-1}$ (each $\mathcal{B}_b = \{a_0 + bK, \dots, a_0 + (b+1)K - 1\}$ allowing resets only on its last pass), and a suffix of length $m - a_0 - BK \le K - 1$. The prefix and suffix together have at most $2(K - 1)$ passes, contributing $\ge -4 \ell K^2 R^s$ to $\Delta_{\le s}(\mathcal{P})$.

  Let $h_b := c_{a_0 + bK} / W$ ($0 \le b \le B$), and let $D \in \{0, \dots, B\}$ be the number of non-$s$-honest full $K$-blocks, splitting the $s$-honest full $K$-blocks into $q \in \{0, \dots, D + 1\}$ maximal non-empty contiguous runs $\mathcal{R}_1, \dots, \mathcal{R}_q$. Since $\Psi(h) \in [-\kappa \cdot 2K, 0] \subseteq [-K^2 \ell, 0]$, telescoping Lemma 1 over $b = 0, \dots, B - 1$ gives
  $$
  \Delta_{\le s}(\mathcal{P})
  \ge -4 \ell K^2 R^s + D R^s - \bigl(\Psi(h_0) - \Psi(h_B)\bigr) R^s + \sum_{a=1}^{q} \Delta_{\le s - 1}(\mathcal{R}_a^{\mathrm{low}})
  \ge D R^s - 5 \ell K^2 R^s + \sum_{a=1}^{q} \Delta_{\le s - 1}(\mathcal{R}_a^{\mathrm{low}}).
  $$
  (Note that for $s = 3i - 2$, each $b_i$-honest block is either Type A or Type B by Lemma 1(1), so $\mathcal{R}_a^{\mathrm{low}}$ satisfies the hypothesis of Step 1. For $s = 3i - 1$, each $f_i$-honest block has constant $y_{p,i}$ and matching $w_{p,i}$ at its last pass, and re-indexing $\mathcal{R}_a^{\mathrm{low}}$ from $0$ puts resets only at indices $\equiv K - 1 \equiv 0 - 1 \pmod K$, so $\mathcal{R}_a^{\mathrm{low}}$ satisfies the hypothesis of $\mathbf{P}_{\mathrm{ab}}(i)$ with $a_0' = 0$.)

  Adding $B_s$ and using $q \le D + 1$:
  $$
  Y := \Delta_{\le s}(\mathcal{P}) + B_s
  \ge D(R^s - B_{s-1}) + \bigl(B_s - 5 \ell K^2 R^s - B_{s-1}\bigr) + \sum_{a=1}^{q} \underbrace{\bigl(\Delta_{\le s - 1}(\mathcal{R}_a^{\mathrm{low}}) + B_{s-1}\bigr)}_{=: Y_a \ge 0}.
  $$
  Thus $Y \ge 0$, $\sum_{a=1}^{q} Y_a \le Y$, and $D \le \frac{2}{R^s} Y$ (since $R^s - B_{s-1} > \frac{1}{2} R^s$). Applying Step 1 (if $s = 3i - 2$) or $\mathbf{P}_{\mathrm{ab}}(i)$ (if $s = 3i - 1$) to each $\mathcal{R}_a^{\mathrm{low}}$ and collecting all returned subintervals, the total uncovered passes are at most
  $$
  2(K - 1) + D K + \sum_{a=1}^{q} (C_{s-1} Y_a + E_{s-1})
  \le C_{s-1} Y + D(K + E_{s-1}) + E_{s-1} + 2 K
  \le C_s Y + E_s,
  $$
  and the number of intervals is at most $\sum_{a=1}^{q}(C_{s-1} Y_a + 1) \le C_{s-1} Y + D + 1 \le C_s Y + 1$, using $\frac{2(K + E_{s-1})}{R^s} < 1$ (since $s \ge 1$). This completes the induction. $\square$

---

### Corollary (Soundness for $\mathrm{AE}_{\inf}$ and $\mathrm{AE}_{\sup}$)

*Suppose $(\psi, T)$ is a NO-instance of `SSG`. Then for every $c_0 \in \mathbb{N}$ and every infinite play $\pi$ in $\mathcal{G}_\psi$ from $u_1$ satisfying $\mathrm{LB}(c_0)$, we have*
$$
\mathrm{AE}_{\sup}(\pi) \ge \mathrm{AE}_{\inf}(\pi) \ge t + \frac{1}{\ell (2^n + 1) C_{3n-1}} > t.
$$

*Proof.* Consider the first $P \ge 1$ passes $\mathcal{P}$ of $\pi$ starting at $c_0 \in \mathbb{Z}_{\ge 0}$, and apply Lemma 3 (at $s = 3n - 1$, $\sigma = R^{3n-1}$). Let $D$ be the number of non-top-honest passes, splitting the top-honest passes into $q \in \{0, \dots, D + 1\}$ maximal non-empty contiguous runs $\mathcal{R}_1, \dots, \mathcal{R}_q$. Since $K_n = 1$, each $\mathcal{R}_a^{\mathrm{low}}$ trivially satisfies the hypothesis of $\mathbf{P}_{\mathrm{ab}}(n)$ (with $a_0 = 0$). By Lemma 3 and $\mathbf{P}_{\mathrm{ab}}(n)$:
$$
Y := \Delta_{\le 3n - 1}(\mathcal{P}) + B_{3n - 1}
\ge D\!\left(\tfrac{1}{2} R^{3n-1} - B_{3n-2}\right) + (B_{3n-1} - B_{3n-2}) + \sum_{a=1}^{q} \underbrace{\bigl(\Delta_{\le 3n-2}(\mathcal{R}_a^{\mathrm{low}}) + B_{3n-2}\bigr)}_{=: Y_a \ge 0}.
$$
Thus $Y \ge 0$, $\sum_{a=1}^{q} Y_a \le Y$, and $D \le \frac{4}{R^{3n-1}} Y$. Collecting the pairwise-disjoint intervals $\mathcal{I}_1, \dots, \mathcal{I}_r$ returned by $\mathbf{P}_{\mathrm{ab}}(n)$ on $\mathcal{R}_1^{\mathrm{low}}, \dots, \mathcal{R}_q^{\mathrm{low}}$, we obtain (since $\frac{4(1 + E_{3n-2})}{R^{3n-1}} < 1$):
$$
P - \sum_{j=1}^{r} |\mathcal{I}_j| \le C_{3n-1} Y + E_{3n-1},
\qquad
r \le C_{3n-1} Y + 1.
$$
**Claim:** $|\mathcal{I}_j| \le 2 K_1 = 2^n$ for every $j \in \{1, \dots, r\}$.
Indeed, suppose for contradiction that some $\mathcal{I}_j$ has $|\mathcal{I}_j| \ge 3 K_1$ (recall $|\mathcal{I}_j|$ is a multiple of $K_1$). Then $\mathcal{I}_j$ consists of at least $3$ consecutive $K_1$-blocks strictly alternating between Type A and Type B for $(a_1, b_1)$, so it contains a Type A $K_1$-block immediately followed by a Type B $K_1$-block, say $\{p_0, p_0 + 1, \dots, p_0 + 2^n - 1\}$. By the full-honesty property of $\mathcal{I}_j$ (and the fact that every pass in $\mathcal{I}_j$ lies inside some top-honest run $\mathcal{R}_a$, so $v(\tau_p) = T$):
- For every $k \in \{0, \dots, 2^n - 1\}$ and every $i \in \{1, \dots, n\}$, $x_{p_0 + k, i} = \lfloor k / 2^{n-i} \rfloor \bmod 2$ (the $i$-th most significant bit of $k$).
- For every $i \in \{1, \dots, n - 1\}$, $y_{p_0 + k, i}$ is constant across every $i$-block of length $2^{n-i}$, so it depends only on $(x_{p_0 + k, 1}, \dots, x_{p_0 + k, i})$.
- For every $k \in \{0, \dots, 2^n - 1\}$, $v(\tau_{p_0 + k}) = T$.

Defining $\sigma_i(b_1, \dots, b_i) := y_{p_0 + k, i}$ for the unique (or any, for $i < n$) $k \in \{0, \dots, 2^n - 1\}$ whose first $i$ bits are $(b_1, \dots, b_i)$ gives a well-defined winning strategy for $\exists$ in $(\psi, T)$, contradicting that $(\psi, T)$ is a NO-instance!

Therefore $|\mathcal{I}_j| \le 2^n < 2^{n+1}$ for all $j$, whence
$$
P = \sum_{j=1}^{r} |\mathcal{I}_j| + \left(P - \sum_{j=1}^{r} |\mathcal{I}_j|\right)
\le 2^n (C_{3n-1} Y + 1) + (C_{3n-1} Y + E_{3n-1})
= (2^n + 1) C_{3n-1} Y + 2^n + E_{3n-1}.
$$
Thus $\Delta_{\le 3n-1}(\mathcal{P}) = Y - B_{3n-1} \ge \frac{P - 2^n - E_{3n-1}}{(2^n + 1) C_{3n-1}} - B_{3n-1}$. Now let $m \ge \ell$ be arbitrary, and write $m = P \ell + \rho$ with $P = \lfloor m / \ell \rfloor \ge 1$ and $0 \le \rho < \ell$. Because every energy level along $\pi$ is $\ge 0$ (and $m \le (P + 1)\ell$), dropping the last $\rho$ steps gives
$$
\frac{1}{m} \sum_{j=1}^{m} \mathrm{EL}(\pi(j))
\ge \frac{1}{(P + 1)\ell} \bigl(P \mu + \Delta_{\le 3n-1}(\mathcal{P})\bigr)
\ge \frac{P}{P + 1}\!\left(t + \frac{1}{\ell (2^n + 1) C_{3n-1}}\right) - \frac{2^n + E_{3n-1} + B_{3n-1}}{(P + 1)\ell}.
$$
Taking $\liminf_{m \to \infty}$ yields $\mathrm{AE}_{\inf}(\pi) \ge t + \frac{1}{\ell (2^n + 1) C_{3n-1}} > t$. (Note: for general initial credit $c_0 \ge 0$, replace $\mathrm{EL}(\pi(j))$ by $c_0 + \mathrm{EL}(\pi(j))$, which equals the running energy starting from $c_0$.) $\square$

*(Remarks on integer thresholds and arbitrary initial credit.)*
1. **Integer thresholds:** Multiplying every edge weight of $\mathcal{G}_\psi$ by $40n$ scales every energy level along every play by $40n$, preserving $\mathrm{LB}(0)$ identically and multiplying $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$ by $40n$. The threshold becomes $40n \cdot t = 2\mu \in \mathbb{N}$ (an exact non-negative integer of polynomial bit-length). Hence one-player `AEL` is `PSPACE`-complete even when $t$ is restricted to $\mathbb{N}$.
2. **Arbitrary fixed initial credit $c_0 \in \mathbb{N}$:** Prepending a single new initial state $s_{\mathrm{init}}'$ with a unique outgoing edge $s_{\mathrm{init}}' \xrightarrow{-c_0} u_1$ (keeping the same threshold $t$) forces any play starting with credit $c_0$ to arrive at $u_1$ with energy $0$, while shifting $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$ by $0$. Thus `PSPACE`-hardness holds for every fixed $c_0 \in \mathbb{N}$.

---

## 6. `PSPACE` Upper Bound (Including $\mathcal{P}_2$-Only and $\mathrm{AE}_{\inf}$)

Let $(\mathcal{G}, s_{\mathrm{init}}, t)$ be a one-player `AEL` instance with $\mathcal{G} = (S_1, S_2, E, w)$, maximal absolute weight $W = \max_{e \in E} |w(e)|$, and $t = p_t / q_t \in \mathbb{Q}$ ($q_t \ge 1$). If $t < 0$, the answer is trivially NO because $\mathrm{LB}(0)$ forces $\mathrm{AE}_{\sup}(\pi) \ge \mathrm{AE}_{\inf}(\pi) \ge 0$. Assume $t \ge 0$.

- **Case $S_1 = \emptyset$ ($\mathcal{P}_2$-only):** $\mathcal{P}_1$ has a winning strategy iff *every* play from $s_{\mathrm{init}}$ lies in $\mathrm{LB}(0) \cap \mathrm{AE}(t)$, equivalently iff $\mathcal{P}_2$ can neither reach negative energy nor achieve $\mathrm{AE}(\pi) > t$. Both are single-objective one-player games (`EL` and `AE`), decidable in `P` (`1512.08106v3`, `AEL.tex` L15, Table `tab:results`).
- **Case $S_2 = \emptyset$ ($\mathcal{P}_1$-only):** By `1512.08106v3` Theorem `thm:ael_one_complexity` (combining Lemma `lem:ael_to_aelu` and Theorem `thm:aelu_reduc`), one-player `AEL` is in `PSPACE` via reduction to `AELU` over the expanded graph on $S \times \{0, \dots, U\}$. For completeness, we note a self-contained argument that simultaneously covers $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$ (and avoids assuming $\mathrm{AE}(\mathcal{C}_i) \le t$ directly for a single cycle in `AEL.tex` L161):

  Set $N := W(|S| + 2)$, $g := \lceil t \rceil + 1$, $U'' := g + W + N^2 + N^3$ (polynomial bit-length), and $\delta := \min\!\bigl(\frac{1}{2},\, \frac{1}{q_t |S| (U'' + 1)}\bigr)$. Suppose $\pi$ is a play from $(s_{\mathrm{init}}, 0)$ satisfying $\mathrm{LB}(0)$ and $\mathrm{AE}_{\inf}(\pi) \le t$ (in particular, this holds whenever $\mathrm{AE}_{\sup}(\pi) \le t$). Notice that $g - (t + \frac{\delta}{2}) \ge \frac{1}{2}$. For any $m \ge 1$ with $\frac{1}{m}\sum_{j=1}^{m} c_j < t + \frac{\delta}{2}$ (which exists for arbitrarily large $m$), let $m' \in \{0, \dots, m\}$ be the largest index with $c_{m'} \le g$ (existing since $c_0 = 0 \le g$). Dropping indices $j \in \{m' + 1, \dots, m\}$ (all satisfying $c_j > g > t + \frac{\delta}{2}$) keeps $\sum_{j=1}^{m'} (c_j - t - \frac{\delta}{2}) < 0$; moreover, $m' \ge 1$ and $m' \to \infty$ as $m \to \infty$ (since $\liminf c_j \le \mathrm{AE}_{\inf}(\pi) \le t < g$). Writing $A := |\{1 \le j \le m' : c_j \le g\}|$, we have
  $$
  0 > \sum_{j=1}^{m'} \bigl(c_j - t - \tfrac{\delta}{2}\bigr) \ge -\bigl(t + \tfrac{\delta}{2}\bigr) A + \tfrac{1}{2}(m' - A),
  $$
  so $A > \frac{m'}{2t + 2}$. Apply `1512.08106v3` Lemma `lemma:bound` (with lower threshold $g$) to every maximal contiguous subpath of $\pi_{\mathrm{exp}}(m')$ whose energies strictly exceed $g$; since the entry and exit energies of each such subpath are at most $g + W$, the compressed expanded path $\rho'$ from $(s_{\mathrm{init}}, 0)$ to $(s_{m'}, c_{m'})$ remains inside $S \times \{0, \dots, U''\}$, preserves all $A$ positions with $c_j \le g$ (so $|\rho'| \ge A > \frac{m'}{2t + 2}$), and satisfies $\mathrm{AE}(\rho') \le \mathrm{AE}(\pi(m')) < t + \frac{\delta}{2}$ (as every removed position has energy $> g > \mathrm{AE}(\pi(m'))$, and surviving energies only decrease). Iteratively removing simple cycles from $\rho'$ in the finite graph $S \times \{0, \dots, U''\}$ leaves a simple path of length $< |S|(U'' + 1)$ whose sum of $(c_j' - t - \frac{\delta}{2})$ is at least $-|S|(U'' + 1)(t + 1)$. If every removed simple cycle had average energy $\ge t + \delta$, each edge of every removed cycle would contribute $\ge \frac{\delta}{2}$ on average, yielding
  $$
  0 > \sum_{j=1}^{|\rho'|} \bigl(c_j' - t - \tfrac{\delta}{2}\bigr) \ge \bigl(|\rho'| - |S|(U'' + 1)\bigr)\frac{\delta}{2} - |S|(U'' + 1)(t + 1),
  $$
  a contradiction once $m'$ is chosen so that $|\rho'| > |S|(U'' + 1)\bigl(1 + \frac{2(t + 1)}{\delta}\bigr)$. Hence some simple cycle $\gamma$ reachable from $(s_{\mathrm{init}}, 0)$ in $S \times \{0, \dots, U''\}$ has $\mathrm{AE}(\gamma) < t + \delta \le t + \frac{1}{q_t |\gamma|}$, and since $q_t |\gamma| (\mathrm{AE}(\gamma) - t) \in \mathbb{Z}$, we obtain $\mathrm{AE}(\gamma) \le t$. Conversely, any such reachable simple cycle $\gamma$ yields a winning periodic lasso for both $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$. Thus $\mathcal{P}_1$-only `AEL` (for both $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$) reduces to finding a reachable cycle of weight $\le 0$ in the $S \times \{0, \dots, U''\}$ expanded graph with adjusted edge weights $q_t c' - p_t$, which is in `NPSPACE` = `PSPACE` (via `1512.08106v3` Theorem `thm:aelu_reduc`, or directly by guessing a simple cycle's starting vertex $(s^*, c^*)$ and walking step-by-step up to $|S|(U'' + 1)$ steps while tracking the running sum in polynomial space, using Savitch's theorem).

Combining the `PSPACE` upper bound (Section 6) with the polynomial-time reduction from `SSG` (Sections 3–5) proves Theorem 1. $\blacksquare$

---

## 7. Independent Machine Verification

The standalone, zero-float Python standard-library script [`verify.py`](verify.py) runs via:
```bash
.venv/bin/python -B -W error -u targets/bouyer-1512.08106-ael1p-pspace/verify.py
```
and verifies:
1. **Graph structure & parameter inequalities** for $n = 1, \dots, 12$: exact vertex count $26n - 3$, simple directed deadlock-free cyclic-$20n$-layered graph, all weights integer, all spikes non-negative, all timing bounds ($l_1 \ge 2 l_2$, $l_0 \ge l_2 + 3$, $\frac{3}{2} K_i \le D_{a,i} < \frac{1}{4} K_i^2 \ell$), and all inductive constant bounds ($B_s, C_s, E_s$).
2. **Exact vertex-by-vertex forward simulation** on winning and losing `SSG` instances ($n = 1, 2, 3, 4$, exhaustively checking all strategies for $n = 1, 2$ — including $A=B=E=F=T=0$ and multi-strategy instances — confirming every winning strategy stays $\ge 0$, returns to $0$ after $2^n \ell$ steps, and hits average energy *identically* equal to $t$).
3. **Exact `Fraction` verification** of Lemma 1 and Lemma 2 inequalities across all $(n, i, f, r/w, \text{Type}, \varepsilon)$ and piecewise breakpoints for $n = 1, 2, 3, 4$.
4. **End-to-end exact integer Bellman-Ford soundness checks** on the expanded pass graph for TRUE and FALSE `SSG` instances (including the $T - 1 / T + 1$ averaging trap for $n = 1$ and the quantifier-order trap $\forall\{0,0\}\exists\{0,1\}\forall\{0,1\}\exists\{0,0\}, T = 1$ for $n = 2$), cross-checking the pass formula (1)–(2) directly against vertex-by-vertex simulation of $\mathcal{G}_\psi$.
