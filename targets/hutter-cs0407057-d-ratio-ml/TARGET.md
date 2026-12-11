---
source: Marcus Hutter and Andrej Muchnik, "Universal Convergence of Semimeasures on Individual Random Sequences", arXiv:cs/0407057 (23 Jul 2004; ALT 2004, LNAI 3244:234–248) and "On Semimeasures Predicting Martin-Löf Random Sequences", arXiv:0708.2319 (Theor. Comput. Sci. 382(3):247–261, 2007), §5–§7 (cs/0407057 L1039–1040, L1150–1195, L1314–1319; 0708.2319 L1159–1160, L1630–1631)
status: reported
owner: attack-369
started: 2026-12-10
updated: 2026-12-11T00:50:00Z
identifiers:
  - arXiv:cs/0407057
  - arXiv:0708.2319
  - universal-semimeasure
  - martin-lof-randomness
  - solomonoff-induction
  - algorithmic-probability
scout: scout-27
---

# Target: Ratio Martin-Löf Convergence of the Quasimeasure Mixture $D$ to $\mu$ (Hutter–Muchnik 2004)

## Exact Problem Statement

From Marcus Hutter and Andrej Muchnik, *"Universal Convergence of Semimeasures on Individual Random Sequences"*, `arXiv:cs/0407057` (`main.tex`, L1314–1319; see also L1271–1276):

> "We do not know whether $D/\mu \stackrel{M.L.}{\longrightarrow} 1$ holds. We also don't know the convergence rate for $W \stackrel{M.L.}{\longrightarrow} D$, and the current bound for $D \stackrel{M.L.}{\longrightarrow} \mu$ is double exponentially worse than for $M \stackrel{w.p.1}{\longrightarrow} \mu$. A minor question is whether $D$ is approximable (which is unlikely)."

*(Status note: The paper's other open question at L1321–1324 — `∃ universal semimeasure M : M ->_{M.L.} μ` — was subsequently settled in the **negative** by **Lattimore & Hutter (2013/2014)**, *"On Martin-Löf Convergence of Solomonoff's Mixture"*, showing no universal mixture converges on all M.L.-random sequences! This target is strictly the **ratio convergence** question $D/\mu \stackrel{M.L.}{\longrightarrow} 1$ — and its companion question whether $D$ is limit-computable/approximable.)*

### Primary Definitions (`main.tex`, L1150–1195 & L1265–1276)

- **Enumerable quasimeasure $\tilde{\nu}_i$:** Given a standard enumeration $\nu_1, \nu_2, \dots$ of all lower-semicomputable (enumerable) semimeasures on $\{0,1\}^*$, $\tilde{\nu}_i \le \nu_i$ is the associated enumerable quasimeasure satisfying: if $\nu_i$ is a measure ($\sum_a \nu_i(xa) = \nu_i(x)$), then $\tilde{\nu}_i \equiv \nu_i$; otherwise $\tilde{\nu}_i(x) = 0$ for all sufficiently long $x$.
- **Mixtures $W$ and $D$ (`main.tex`, L1158–1165):** With weights $\varepsilon_i = i^{-6} 2^{-i}$,
  $$W(x) := \sum_{i=1}^\infty \varepsilon_i \tilde{\nu}_i(x), \qquad D(x) := \sum_{i \in J} \varepsilon_i \tilde{\nu}_i(x), \quad J := \{i : \tilde{\nu}_i \text{ is a measure}\}.$$
  (Note: $W$ is enumerable and $W(\omega_{1:t}) / D(\omega_{1:t}) \to 1$, $W(\omega_t|\omega_{<t}) / D(\omega_t|\omega_{<t}) \to 1$, and $W(a|\omega_{<t}) \to D(a|\omega_{<t})$ for every computable measure $\mu$ and every $\mu$-M.L.-random sequence $\omega$, `Proposition \ref{proWtoD}` L1168–1177.)
- **Ratio M.L.-convergence ($D/\mu \stackrel{M.L.}{\longrightarrow} 1$):** For every computable measure $\mu$ and every $\mu$-Martin-Löf random infinite sequence $\omega \in \{0,1\}^\infty$, does the posterior ratio $D(\omega_t \mid \omega_{<t}) / \mu(\omega_t \mid \omega_{<t}) \to 1$ as $t \to \infty$ (and/or the prefix ratio $D(\omega_{1:t})/\mu(\omega_{1:t}) \to c_\omega \in (0,\infty)$ — check exact notation in `main.tex` §2–§5 in Gate 2!)?

### Concrete Open Goal

1. **Primary:** Prove or disprove whether $D / \mu \stackrel{M.L.}{\longrightarrow} 1$ holds for every computable measure $\mu$ and every $\mu$-Martin-Löf random sequence $\omega$.
2. **Secondary (companion conjecture, L1271–1273):** Prove that $D$ (and $\hat{D}$) is **not** limit-computable (approximable), i.e., does not belong to $\Delta_2^0$.

### Origin Year & P vs NP Connection

- **Origin year:** **2004** (`arXiv:cs/0407057`, *TCS* 2007).
- **Connection to P vs NP:** Algorithmic probability / Solomonoff induction and Martin-Löf randomness (core computability & algorithmic information theory, orthogonal to `P vs NP` barriers).

## Gate 1 Novelty Verification (`2026-12-10T14:20:00Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `cs/0407057`.
- `tools/novelty_grep.py 0407057`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query 0407057`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- **Anti-stale check (2004–Dec 2026):** Checked **Lattimore & Hutter (2013/2014)** (*"On Martin-Löf Convergence of Solomonoff's Mixture"*, `mnonconv.pdf` / `smnonconv.pdf`) — settles `∃ M : M ->_{M.L.} μ` negatively, NOT `D/μ ->_{M.L.} 1` or non-approximability of $D$. Checked **Hutter (2003–2025)** bibliography and **Chernov / Shen / Muchnik / Sterkenburg** search results — no resolution found for $D/\mu \stackrel{M.L.}{\longrightarrow} 1$ or the arithmetic-hierarchy level of $D$.
- **Cached primary source:** `tools/.arxiv_cache/eprint/cs_0407057/main.tex`.
- **Caveat for Gate 2:** Read `cs_0407057/main.tex` L1000–1165 carefully to lock down the exact distinction between $D/\mu$ on prefixes vs. conditional posteriors $D(\omega_t|\omega_{<t})/\mu(\omega_t|\omega_{<t}) \to 1$, and check **Hutter–Muchnik (*TCS* 2007)** journal revision + **Sterkenburg (2016/2018)** (*"Universal Prediction and Martin-Löf Randomness"*) + **Lattimore (2013)** full text!
