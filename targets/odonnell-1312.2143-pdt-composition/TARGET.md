---
source: "Ryan O'Donnell, Xiaorui Sun, Li-Yang Tan, John Wright, and Yu Zhao, 'A composition theorem for parity kill number' (arXiv:1312.2143v1, cs.CC, 7 Dec 2013; IEEE CCC 2014, DOI:10.1109/CCC.2014.22), Section 6 (Future directions), line 993"
status: reported
owner: attack-291
updated: 2026-12-10T08:50:00Z
identifiers:
  - "arXiv:1312.2143"
  - "arXiv:1312.2143v1"
  - "DOI:10.1109/CCC.2014.22"
  - "PDT-composition"
  - "parity-decision-tree"
---

# Composition Theorem for Parity Decision Tree Depth $\mathrm{DT}^{\oplus}[f^{\circ k}]$

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/1312.2143/PTD3-arxiv.tex` (Section 6, Future directions, line 993):
> With respect to function composition, $\DT[f]$ is a more nicely behaved complexity measure than $\Cmin[f]$. This is because $\DT[f^{\circ k}] = \DT[f]^k$ exactly, whereas $\Cmin[f^{o k}]$ is only $\geq \Cmin[f]^k$. On the other hand, our paper shows a composition theorem for $\pCmin[f]$ but leaves as an open problem proving a similar composition theorem for $\PDT[f]$. We have shown that $\PDT[f]$ is supermultiplicative in $\Cmin[f]$, but it is trivial to construction functions for which $\Cmin[f]$ is small but $\PDT[f]$ is quite large. Thus, a composition theorem for $\PDT[f]$ might prove to be useful.

(Exact definitions: $\mathrm{DT}^{\oplus}[f]$ is the minimum depth of a parity decision tree computing $f : \mathbb{F}_2^n \to \mathbb{F}_2$, where each internal node queries $\langle x, \alpha \rangle \in \mathbb{F}_2$ for some $\alpha \in \mathbb{F}_2^n \setminus \{0\}$. For $f : \mathbb{F}_2^n \to \mathbb{F}_2$ and $g : \mathbb{F}_2^m \to \mathbb{F}_2$, $(f \circ g)(y^{(1)},\dots,y^{(n)}) = f(g(y^{(1)}),\dots,g(y^{(n)}))$, and $f^{\circ k} = f \circ f^{\circ (k-1)}$. Main theorem of `1312.2143` proves $\mathrm{C}_{\min}^\oplus[f^{\circ k}] \ge \Omega(\mathrm{C}_{\min}[f]^{k-1})$ for all non-parity $f$ and $\mathrm{C}_{\min}^\oplus[f^{\circ k}] \ge \frac{\mathrm{C}_{\min}[f]^k - \mathrm{C}_{\min}[f]}{\mathrm{C}_{\min}[f] - 1} + \mathrm{C}_{\min}^\oplus[f]$ whenever $\mathrm{C}_{\min}^\oplus[f] \ge 2$.)

## Origin Year & P vs NP Relevance

- **Origin year:** **2013** (`arXiv:1312.2143v1`, 7 Dec 2013; *IEEE CCC 2014*, `DOI:10.1109/CCC.2014.22`).
- **Connection to P vs NP:** Parity decision tree complexity $\mathrm{DT}^\oplus[f]$ equals the deterministic communication complexity of $\mathrm{XOR}$ functions $f(x \oplus y)$ up to polynomial factors and drives the Log-Rank Conjecture for XOR functions (and learning theory of sparse monotone functions). Composition theorems for query measures ($\mathrm{DT}$, $\mathrm{R}$, $\widetilde{\deg}$, $\mathrm{DT}^\oplus$) are the primary engine for amplifying base separations into asymptotic communication and proof-complexity lower bounds (`Res(\oplus)`).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-09T20:51Z` – `2026-12-09T20:55Z`
- **Deduplication (`targets/`):** Distinct from `tsang-2013-twxz-conj27-parity-kill` and `montanaro-0909.3392-fourier-folding` (and note we explicitly excluded Montanaro–Osborne from `1312.2143` since `1312.2143` disproved it itself!).
- **Local snapshots (`tools/novelty_grep.py "1312.2143"`):** `0` lines across `0/172` files.
- **isitsolved (`tools/isitsolved_watch.py query "1312.2143"`):** `counts={}` (`0` hits).
- **Literature search (2013–2026):** Checked `web` for `"composition theorem" "parity decision tree"`, `arXiv:2412.06552v2` (*Direct Sums for Parity Decision Trees*, CCC 2025 — parallel instances, not composition $f^{\circ k}$), and `arXiv:2607.04850` (*Subcube Stifling*, July 2026 — proves $\mathrm{PDT}(f \circ g) \ge \mathrm{DT}(f) \cdot k$ for $k$-stifled inner $g$). No general composition theorem $\mathrm{DT}^\oplus[f^{\circ k}] \ge \Omega(\mathrm{DT}^\oplus[f]^k)$ (or $\Omega(\mathrm{DT}[f]^k)$ / counterexample!) was found.

## Tractability & Attack-Angle Note

**Razor-sharp two-sided target!** Look at the two natural formulations:
1. **Strong (true/false?):** Does $\mathrm{DT}^\oplus[f^{\circ k}] \ge \Omega(\mathrm{DT}^\oplus[f]^k)$ hold for all non-parity Boolean functions $f$ (or $\mathrm{DT}^\oplus[f^{\circ k}] \ge \Omega(\mathrm{DT}[f]^k)$ for all $f$ with $\mathrm{C}_{\min}^\oplus[f] \ge 2$)? Wait — test **counterexamples** immediately on small functions where $\mathrm{DT}^\oplus[f] = \Omega(n)$ but $\mathrm{C}_{\min}[f] = 1$ (like $f = \mathrm{OR}_n$! Wait: $\mathrm{OR}_n^{\circ k} = \mathrm{OR}_{n^k}$ has $\mathrm{DT}^\oplus = n^k$, trivially tight! What about **$\mathrm{AND}_n \circ \mathrm{OR}_n$** or **$\mathrm{XOR}_m$-disguised functions** like $f(x) = \mathrm{OR}_n(x) \oplus \bigoplus_i x_i$ or **pointer/addressing/Bent functions** where $\mathrm{DT}^\oplus[f] = \Omega(n)$ but $\mathrm{DT}^\oplus[f \circ f] \ll \mathrm{DT}^\oplus[f]^2$?!).
2. **Positive direction:** For a general outer $f$ and inner $g$, try adversary/subspace-restriction strategies: whenever a parity query $\langle y, \alpha \rangle$ mixes multiple blocks $y^{(i)}$, if block $i$ is not killed (since $\mathrm{C}_{\min}^\oplus[g]$ is large!), fixing one linear constraint per block can preserve $g$'s bias/range, lifting an adversary strategy for $\mathrm{DT}[f]$ (or $\mathrm{DT}^\oplus[f]$) to $f \circ g$! (Check whether $\mathrm{DT}^\oplus[f \circ g] \ge \mathrm{DT}[f] \cdot \mathrm{C}_{\min}^\oplus[g]$, or $\mathrm{DT}^\oplus[f^{\circ k}] \ge \Omega(\mathrm{DT}[f]^k)$ when $\mathrm{C}_{\min}^\oplus[f] \ge 2$, holds unconditionally!)
