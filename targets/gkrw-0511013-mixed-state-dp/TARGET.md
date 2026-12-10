---
source: Dmitry Gavinsky, Julia Kempe, Oded Regev, and Ronald de Wolf, "Bounded-Error Quantum State Identification and Exponential Separations in Communication Complexity", arXiv:quant-ph/0511013 (2 Nov 2005) / STOC 2006, pp. 594–603, main.tex §1.1 Eq. (1) (L146–184), §3.2 (L489–520), & Open Problems (L1087–1093)
status: reported
owner: "attack-329"
started: 2026-12-10
updated: 2026-12-10T12:47:00Z
identifiers:
  - arXiv:quant-ph/0511013
  - STOC:2006:594-603
  - quantum-state-identification
  - direct-product-theorem
  - mixed-states-sdp
scout: scout-26
---

# Target: Direct Product Theorem for Bounded-Error Quantum State Identification with Two Mixed States (Gavinsky–Kempe–Regev–de Wolf 2005)

## Exact Problem Statement

From Dmitry Gavinsky, Julia Kempe, Oded Regev, and Ronald de Wolf, *"Bounded-Error Quantum State Identification and Exponential Separations in Communication Complexity"*, `arXiv:quant-ph/0511013` (`main.tex`, Open Problems, L1087–1093; published in *Proc. 38th Annual ACM Symposium on Theory of Computing (STOC 2006)*, pp. 594–603):

> "We identify some interesting problems left open by our work.
> First, for the bounded-error quantum state identification problem, prove the direct product theorem $p \leq O(ab)$ in the general case where both sides have mixed states instead of one side pure and one side mixed. That result would lift, for instance, our quantum communication lower bound for the problem $P_1$ to the optimal $\Omega(\sqrt{n})$."

And from Section 1.1 (`main.tex`, L174–180, Eq. `\eqref{eq:main_stat}`):

> "More precisely, we show
> $$D_{\varepsilon/2}(\alpha_0 \otimes \beta_0, \alpha_0 \otimes \beta_1, \alpha_1 \otimes \beta_0, \alpha_1 \otimes \beta_1) \leq O\!\left(D_\varepsilon(\alpha_0, \alpha_1) \cdot D_\varepsilon(\beta_0, \beta_1)\right).$$
> Notice that because of the $\varepsilon/2$ on the left hand side, this bound is slightly weaker than what we have promised; as we indicate in Section~\ref{secwhyhard}, this modification is (somewhat surprisingly) necessary."

### Primary Definitions (`main.tex` §1.1, L140–160; §2, L489–520)

- **$(a, \varepsilon)$-predictor:** Given random variables $A$ and $B$ (with range of $B$ including `$\dono$`), $B$ is an $(a, \varepsilon)$-predictor for $A$ if $\Pr[B \neq \dono] \ge a$ and $\Pr[A = B \mid B \neq \dono] \ge 1 - \varepsilon$.
- **Single-register SDP (`eq:primalsingle`, L489–502):** For fixed density matrices $\alpha_0, \alpha_1$ (PSD, trace $1$) and $\varepsilon \in [0, 1/2)$, with $\alpha := \frac{1}{2}(\alpha_0 + \alpha_1)$, $a = D_\varepsilon(\alpha_0, \alpha_1)$ is the optimal value of:
  $$\begin{aligned}
  \max\quad & \mathrm{Tr}[(E_0 + E_1)\alpha] \\
  \text{s.t.}\quad & 0 \preceq E_0, E_1,\quad E_0 + E_1 \preceq I, \\
  & \tfrac{1}{2}\mathrm{Tr}[E_0 \alpha_1] + \tfrac{1}{2}\mathrm{Tr}[E_1 \alpha_0] \le \varepsilon\, \mathrm{Tr}[(E_0 + E_1)\alpha].
  \end{aligned}$$
  Similarly $b = D_\varepsilon(\beta_0, \beta_1)$ for density matrices $\beta_0, \beta_1$.
- **Two-register product SDP (L504–520):** For $\alpha \otimes \beta = \frac{1}{4}\sum_{x,y \in \{0,1\}} \alpha_x \otimes \beta_y$, $p = D_{\varepsilon'}(\alpha_0\otimes\beta_0, \alpha_0\otimes\beta_1, \alpha_1\otimes\beta_0, \alpha_1\otimes\beta_1)$ is the optimal value of:
  $$\begin{aligned}
  \max\quad & \mathrm{Tr}\!\left[(E_{00} + E_{01} + E_{10} + E_{11})(\alpha \otimes \beta)\right] \\
  \text{s.t.}\quad & 0 \preceq E_{xy},\quad \sum_{x,y} E_{xy} \preceq I, \\
  & \tfrac{1}{4}\sum_{x,y \in \{0,1\}} \mathrm{Tr}\!\left[\Big(\sum_{(u,v)\neq(x,y)} E_{uv}\Big)(\alpha_x \otimes \beta_y)\right] \le \varepsilon'\, \mathrm{Tr}\!\left[\Big(\sum_{x,y} E_{xy}\Big)(\alpha \otimes \beta)\right].
  \end{aligned}$$
- **Known cases:** Proven in `quant-ph/0511013` for $\varepsilon = 0$ (mixed states) and for $\varepsilon \in [0, 1/2)$ when at least one side ($\alpha_0, \alpha_1$ or $\beta_0, \beta_1$) consists of pure states (giving $p \le O(ab)$ with $\varepsilon' = \varepsilon/2$, and explicitly with constant $16$ in the proof sketch). Also known to fail if $\varepsilon/2$ is replaced by a slightly larger error parameter (e.g., $\varepsilon = 0.49$ vs $\varepsilon' = 0.251$; `main.tex` L414–418).

### Concrete Open Goals

- **Primary goal (proof):** Prove there is an absolute constant $C > 0$ such that for all finite dimensions, all density matrices $\alpha_0, \alpha_1$ and $\beta_0, \beta_1$, and all $\varepsilon \in [0, 1/2)$ (or all sufficiently small $\varepsilon > 0$),
  $$D_{\varepsilon/2}(\alpha_0\otimes\beta_0, \alpha_0\otimes\beta_1, \alpha_1\otimes\beta_0, \alpha_1\otimes\beta_1) \le C \cdot D_\varepsilon(\alpha_0, \alpha_1) \cdot D_\varepsilon(\beta_0, \beta_1)$$
  (or prove the analogous bound with $\varepsilon' = c\varepsilon$ for any universal constant $c > 0$).
- **Alternative (disproof):** Exhibit an explicit family of mixed density matrices $\alpha_0, \alpha_1, \beta_0, \beta_1$ (and valid $\varepsilon \in (0, 1/2)$, with $\varepsilon' = \varepsilon/2$) for which $p / (ab) \to \infty$ (showing the pure-state hypothesis cannot be dropped).

### Origin Year & P vs NP Connection

- **Origin year:** **2005** (`arXiv:quant-ph/0511013`, 2 Nov 2005; *STOC 2006*, pp. 594–603).
- **Connection to P vs NP:** Direct product theorems for finite-dimensional SDPs and quantum state discrimination underlie tight lower bounds in simultaneous-message-passing (SMP) and one-way communication complexity (lifting `P_1` from $\Omega(n^{1/3})$ to the optimal $\Omega(\sqrt{n})$), and mirror core parallel-repetition / direct-product questions across complexity theory.

## Gate 1 Novelty Verification (`2026-12-10T11:05:41Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `quant-ph/0511013`.
- `tools/novelty_grep.py "0511013"`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query 0511013`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- Web literature check (2005–Dec 2026): Searched `"Gavinsky" "Kempe" "Regev" "de Wolf" "direct product" "mixed states"` and `"quant-ph/0511013" "mixed" "direct product"`. Recent paper `arXiv:2609.10289v1` (Sep 2026, *"On the Limits of Quantum Multiparty Simultaneous Communication"*) explicitly notes that deriving a full mixed-state direct product theorem for bounded-error quantum state identification remains blocked by SDP duality constraints across tensor products and falls back to the 2-register asymmetric theorem of GKRW 2006. Zero resolutions found for the 2-register mixed-vs-mixed theorem.
- **Cached primary source:** `tools/.arxiv_cache/eprint/quant-ph_0511013/main.tex` (`arXiv:quant-ph/0511013`, 2 Nov 2005).
- **Caveat for Gate 2:** Double-check whether any follow-up paper on quantum state discrimination / SDP duality (e.g. Jain–Klauck–Nayak, Lee–Roland, Watrous, or `arXiv:2609.10289` ref `[9]`) proved or disproved the exact 2-register mixed-vs-mixed inequality `eq:main_stat`.
