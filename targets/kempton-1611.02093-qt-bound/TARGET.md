---
source: "arXiv:1611.02093v2 [quant-ph] / Quantum Inf. Comput. 17(3–4):303–327 (2017), Mark Kempton, Gabor Lippner, and Shing-Tung Yau, 'Perfect state transfer on graphs with a potential'"
status: reported
owner: scout-6
updated: 2026-12-12T06:50:00Z
identifiers:
  - "1611.02093"
  - "1611.02093v2"
  - "Kempton Lippner Yau"
  - "perfect state transfer"
  - "potential"
  - "quantum tunneling"
  - "diamond graph"
---

# Target: Potential–Time Trade-off for Perfect State Transfer (`arXiv:1611.02093v2`)

## Exact Quoted Open Question

Primary source: M. Kempton, G. Lippner, S.-T. Yau, *Perfect state transfer on graphs with a potential*, `arXiv:1611.02093v2` (`quant-ph`, Nov 2016; published in *Quantum Inf. Comput.* 17(3–4):303–327, 2017), `quantum_path_final.tex`, lines 81–84, 120–125, and 393–403:

> Given a graph $G$ with $n$ vertices let $H = A - Q$ denote the graph Hamiltonian, where $A$ is the adjacency matrix, and $Q = \operatorname{diag}(Q_1, \dots, Q_n)$ a diagonal matrix with real entries. ... $\phi_t(x) = e^{itH}\phi_0(x)$.
>
> We remark that given any integer $\ell$, then any choice of $k > \ell$ of opposite parity yields a value of the potential $q$ for which perfect state transfer occurs, namely $q = \sqrt{\frac{8\ell^2}{k^2 - \ell^2}}$. At this value of $q$, we see the value of $t$ from above at which state transfer occurs becomes $t = \frac{2\pi}{\sqrt{8}}\sqrt{k^2 - \ell^2}$. This has a remarkable consequence. Unless $q = 0$, we see that
> $$q \cdot t \ge 2\pi\sqrt{\ell^2} \ge 2\pi,$$
> in other words, $q$ and $t$ cannot be small at the same time. Small values of the potential require long waiting times before tunneling first occurs. It is an interesting open question if this is a phenomenon for general graphs with potential for which tunneling occurs.

*(Note: in the proof for $P_3$ on L354, the authors write $H = \bigl(\begin{smallmatrix} 0&1&0\\1&q&1\\0&1&0 \end{smallmatrix}\bigr)$, i.e. $Q = \operatorname{diag}(0, -q, 0)$ with single nonzero magnitude $|Q_i| = q$; shifting by a constant diagonal preserves PST and minimal time.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

We settle **both** the quantitative and qualitative aspects completely:

1. **Theorem 1 (Quantitative bound $q \cdot t \ge c$ is FALSE — $\inf_{q > 0} (q \cdot t) = 0$):**
   On the $4$-vertex diamond graph $D = K_4 - e$ (non-adjacent twin vertices $u, v$; adjacent common neighbors $w_1, w_2$; NO PST at $Q = 0$) with Hamiltonian $H = A - Q$ and $Q = \operatorname{diag}(0, 0, q_m, q_m)$ ($q_m > 0$, $\|Q\|_\infty = q_m$, exact $P_3$-analogue), for every $m \ge 1$ let $k_m + \ell_m\sqrt{17} := (33 + 8\sqrt{17})^m$ (Pell equation $k_m^2 - 17\ell_m^2 = 1$, opposite parity). Then
   $$q_m := 1 - \frac{4\ell_m}{\sqrt{16\ell_m^2 + 1}} \in (0, 1), \qquad t_m := \frac{\pi}{2}\sqrt{16\ell_m^2 + 1}$$
   induces exact PST from $u$ to $v$ ($e^{it_m H} e_u = -e_v$) at the **exact minimum** positive PST time $t_m$, with $q_m \to 0^+$, $t_m \to \infty$, and
   $$q_m \cdot t_m = \frac{\pi}{2\bigl(\sqrt{16\ell_m^2 + 1} + 4\ell_m\bigr)} < \frac{\pi}{16\ell_m} \xrightarrow{m \to \infty} 0.$$
   (Already at $m = 1$: $k_1 = 33, \ell_1 = 8, q_1 \approx 4.88 \times 10^{-4}, t_1 \approx 50.29, q_1 t_1 \approx 0.02454 \ll 2\pi$; even at $q = 1$, $t = \pi/2$ gives $q t = \pi/2 < 2\pi$! The same holds for the endpoint-potential gauge $Q' = \operatorname{diag}(q_m', q_m', 0, 0)$ via $(4+\sqrt{17})^{2m-1}$, and the traceless gauge $Q_m - \frac{q_m}{2} I_4$.)

2. **Theorem 2 (Sharp trade-off on $D = K_4 - e$):**
   For **every** $q > 0$ and **every** positive PST time $t > 0$ of $H = A_D - \operatorname{diag}(0, 0, q, q)$ between $u$ and $v$, we have $q \cdot t^2 > \frac{\pi^2}{8}$, and $\lim_{m \to \infty} q_m t_m^2 = \frac{\pi^2}{8}$ is asymptotically sharp.

3. **Theorem 3 (Qualitative phenomenon is TRUE for every graph without unperturbed PST):**
   For every finite graph $G$ and distinct vertices $u, v$ such that $H = A_G$ (i.e. $Q = 0$) does **not** admit PST between $u$ and $v$, for every $T > 0$ there exists $\delta = \delta(G, u, v, T) > 0$ such that any real diagonal potential $Q$ with $\|Q\|_\infty \le \delta$ for which $H = A_G - Q$ admits PST between $u$ and $v$ at time $t > 0$ must satisfy $t > T$ (3-line compactness proof).

## Gate 1 Novelty Check
See `notes/novelty-gate1.md`. Checked at `2026-12-12T03:37:00Z` UTC: no prior resolution found.
