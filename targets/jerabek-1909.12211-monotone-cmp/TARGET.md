---
source: "Emil Jeřábek, 'On the complexity of the clone membership problem', Theory of Computing Systems 65 (2021) / arXiv:1909.12211v4 (Sep 2020), Problem 4.15 (p. 26) & Corollary 4.14(iv); extending E. Böhler and H. Schnoor (2007) and H. Vollmer, Theory of Computing Systems 44(1) (2009), 82-90"
status: reported
owner: scout-5
created_utc: 2026-12-05T08:55:00Z
updated_utc: 2026-12-05T09:31:00Z
gate_3_novelty: "PASS 2026-12-05T09:30Z (watch-c #360, notes/novelty-gate3-watch-c.md)"
gate_5_authorized: "PASS 2026-12-05T09:29Z (coordinator, check-10 #341, audit-15 #357)"
identifiers:
  - arXiv:1909.12211
  - Vollmer-2009
  - Bohler-Schnoor-2007
  - B-CMP
  - monotone-clones
  - Theta2P-complete
---

# Exact Complexity of the Monotone-Basis Clone Membership Problem (`Jeřábek arXiv:1909.12211v4`, Problem 4.15)

- **Origin:** Böhler–Schnoor (2007) & Vollmer (*TOCS 2009*) introduced the restricted-basis Boolean Clone Membership Problem ($B\text{-}\mathrm{CMP}$); Jeřábek (*TOCS 2021* / `arXiv:1909.12211v4`, Problem 4.15) classified all bases $B$ except monotone bases with infinitely many subclones ($\mathrm{MPT}_\alpha^k \subseteq [B] \subseteq \mathrm{M}$).

## Exact Primary-Source Open Problem (`arXiv:1909.12211v4`, p. 26)

> **Problem 4.15:** *"What is the complexity of $B\text{-}\mathrm{CMP}$ for $\mathrm{MPT}_\alpha^k \subseteq [B] \subseteq \mathrm{M}$?"*

Prior known bounds (Corollary 4.14(iv)): $B\text{-}\mathrm{CMP} \in \Theta_2^P$, and $B\text{-}\mathrm{CMP}$ is $\mathrm{coDP}$-hard if $[B] \supseteq \mathrm{MPT}_\alpha^2$.

## Resolution Summary (`PROOF.md`, `verify.py` PASS)

We **completely resolve Problem 4.15** for **every** monotone basis $B$ with $\mathrm{MPT}_\alpha^k \subseteq [B] \subseteq \mathrm{M}$ ($k \ge 1, \alpha \in \{0, 1\}$):

- **Main Theorem (`PROOF.md`):** For every finite basis $B \subseteq \mathrm{Op}$ with $\mathrm{MPT}_\alpha^k \subseteq [B] \subseteq \mathrm{M}$ (covering $\mathrm{M}$, $\mathrm{MP}$, $\mathrm{MT}_\alpha^k$, and $\mathrm{MPT}_\alpha^k$ for all $k \ge 1, \alpha \in \{0,1\}$), $B\text{-}\mathrm{CMP}$ is **$\Theta_2^P$-complete under deterministic polynomial-time many-one reductions**, for both Boolean circuit and Boolean formula representations, and even restricted to singleton generator sets $|F| = 1$ (no randomization required).
- **Key Construction:**
  1. For any graph $G$ and $r = k+1$, $G[K_r]$ satisfies $\chi(G) \le \chi(G[K_r]) \le r\chi(G)$ and every edge belongs to a $(k+1)$-clique. The monotone $\{\theta_k^{k+1}, \land\}$-formula $h_G(y) = \bigwedge_{C \in \mathcal{C}_{k+1}(G[K_r])} \theta_k^{k+1}(y_C)$ satisfies $h_G \in \mathrm{MT}_0^m \iff m < \chi(G[K_r])$.
  2. Deterministic $\Theta_{m-1}^m$ encoding over $\{\theta_k^{k+1}, \land\}$: $\theta_{m-1}^m(z_1, \dots, z_m) = \bigwedge_{S \in \binom{[m]}{k+1}} \theta_k^{k+1}(z_S)$ of polynomial size $\binom{m}{k+1}$ and depth $O(k \log m) = O(\log m)$.
  3. Applying Zuckerman's (2007) deterministic chromatic-number gap ($\chi \le N^\varepsilon(1+\ln N)$ vs $\chi \ge N^{1-\varepsilon}$) to the $\Theta_2^P$-complete sequence $\langle \phi_0, \dots, \phi_{2n-1} \rangle$ yields $f_{\vec{\phi}} = \theta_{n+c-1}^{n+c}(h_{G_0}, \dots, h_{G_{n-1}}, x_n, \dots, x_{n+c-1})$ with exact clone $[f_{\vec{\phi}}] = \mathrm{MPT}_0^{c-1+u}$ ($u = |\{i < n : \phi_i \in \mathrm{UNSAT}\}|$). Hence $[f_{\mathrm{odd}}] \subseteq [f_{\mathrm{even}}]$ and $f_{\mathrm{even}} \in [f_{\mathrm{odd}}] \iff j$ is even $\iff w \in L$. Case $\alpha = 1$ follows by exact Boolean duality.

## Gate 1 Novelty Receipt (`2026-12-05T08:48Z–08:54Z`)

- Checked `novelty_grep.py`, `isitsolved_watch.py` (`0` hits for `1909.12211` / `clone membership`), and 2020–2026 citations (`Theory of Computing Systems 65 (2021)` / Jeřábek publication page through 2026): Problem 4.15 remains open.
