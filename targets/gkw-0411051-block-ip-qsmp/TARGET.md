---
source: Dmitry Gavinsky, Julia Kempe, and Ronald de Wolf, "Quantum Communication Cannot Simulate a Public Coin", arXiv:quant-ph/0411051 (8 Nov 2004), main.tex §4 (L525–546) & §1 (L166–170)
status: reported
owner: "attack-335"
started: 2026-12-10
updated: 2026-12-10T13:33:00Z
identifiers:
  - arXiv:quant-ph/0411051
  - quantum-smp
  - block-inner-product
  - public-coin-vs-quantum
scout: scout-26
---

# Target: Quantum SMP Lower Bound Conjecture for the Block-IP Promise Function (Gavinsky–Kempe–de Wolf 2004)

## Exact Problem Statement

From Dmitry Gavinsky, Julia Kempe, and Ronald de Wolf, *"Quantum Communication Cannot Simulate a Public Coin"*, `arXiv:quant-ph/0411051` (`main.tex`, §4 `\label{secfpcharacterization}` *"Characterization of Quantum Fingerprinting"*, L525–546):

> "Now consider the following promise function, using blocks of inner product functions ($\mathrm{IP}(x, y) = \sum_j x_j y_j \bmod 2$):
>
> > Let $x = x^1 \dots x^m$ and $y = y^1 \dots y^m$, for $m = n/\log n$ and $x^i, y^i \in \{0,1\}^{\log n}$.
> > Promise: there is a $b \in \{0,1\}$ such that $\mathrm{IP}(x^i, y^i) = b$ for at least $2/3$ of the $i$.
> > Output: $f(x, y) = b$.
>
> Clearly, $R^{\parallel,\mathrm{pub}}(f) \le 2\log n$: Alice and Bob just pick a shared random $i$ and send $x^i$ and $y^i$ to the referee, who outputs $\mathrm{IP}(x^i, y^i)$. In contrast, $f$ cannot be computed efficiently by a repeated fingerprinting protocol: ... We actually conjecture that all quantum SMP protocols need $\Omega(\sqrt{n})$ qubits for this function."

### Primary Definitions (`main.tex` §1, §2, §4)

- **Simultaneous Message Passing (SMP) model:** Three parties: Alice (input $x \in \{0,1\}^n$), Bob (input $y \in \{0,1\}^n$), and a referee (no input). Alice and Bob each send a single message independently to the referee, who outputs $f(x, y)$ with worst-case error $\le \varepsilon$ (default $\varepsilon = 1/3$). Complexity is the sum of message lengths.
- **$R^{\parallel, \mathrm{pub}}(f)$:** Classical SMP complexity with an arbitrarily long public random string shared by Alice and Bob (not the referee).
- **$Q^{\parallel}(f)$:** Quantum SMP complexity with **no** public coin and **no** prior entanglement; Alice sends a (possibly mixed) quantum state $\alpha_x$, Bob sends $\beta_y$, and the referee applies a POVM to $\alpha_x \otimes \beta_y$.
- **What `quant-ph/0411051` already proves:**
  - $R^{\parallel, \mathrm{pub}}(f) \le 2\log n$ (using $\log n$-bit blocks, $m = n/\log n$).
  - Every *repeated quantum fingerprinting* protocol (swap-test-based, characterized via margin of homogeneous halfspace realizations and Forster's theorem) requires $\Omega(n)$ qubits (via embedding a single $\IP_{\log n}$ instance in the first $m/3$ blocks and balancing the remaining $2m/3$ blocks).
  - Separately, for a *relational* problem $P$, `quant-ph/0411051` proves $R^{\parallel, \mathrm{pub}}(P) = \Theta(\log n)$ vs $Q^{\parallel}(P) = \Theta(\sqrt{n})$ (in the unambiguous/don't-know setting; extended to bounded error $\Omega(n^{1/3})$ in `quant-ph/0511013`).

### Concrete Open Goals

- **Primary goal (proof):** Prove that every bounded-error (no-entanglement, no-public-coin) quantum SMP protocol computing the block-$\mathrm{IP}$ promise function $f$ communicates $\Omega(\sqrt{n})$ qubits — or even any superpolylogarithmic lower bound $n^{\Omega(1)}$ (which would establish the first exponential separation between $R^{\parallel, \mathrm{pub}}$ and $Q^\parallel$ for a promise Boolean function via this explicit construction!).
- **Alternative (disproof):** Construct a bounded-error quantum SMP protocol (necessarily going outside the repeated fingerprinting framework) computing $f$ using $o(\sqrt{n})$ qubits (e.g., $\mathrm{polylog}(n)$ qubits, refuting the conjecture and improving Yao's exponential simulation on this family).

### Origin Year & P vs NP Connection

- **Origin year:** **2004** (`arXiv:quant-ph/0411051`, 8 Nov 2004).
- **Connection to P vs NP:** Distinguishes whether non-fingerprinting quantum protocols can simulate shared randomness in the weakest communication model (SMP), connecting directly to margin/sign-rank complexity (Forster's theorem) and lower-bound methods for bounded-error quantum communication and depth-2 threshold circuits.

## Gate 1 Novelty Verification (`2026-12-10T11:05:41Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `quant-ph/0411051`.
- `tools/novelty_grep.py "0411051"`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query 0411051`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- Web literature check (2004–Dec 2026): Searched `"Gavinsky" "Kempe" "de Wolf" "Quantum Communication Cannot Simulate a Public Coin" "Omega(sqrt(n))"` and `"block" "inner product" "SMP"`. Confirmed: (i) `quant-ph/0511013` (*STOC 2006*) proved an exponential $R^{\parallel,\mathrm{pub}}$ vs $Q^\parallel$ gap for a *relation*; (ii) Gavinsky–Ito–Wang (*CCC 2013*) proved a promise-function separation $GP_k$ in the *multiparty* ($k \ge 3$) model (and `arXiv:2609.10289v1` Sep 2026 generalized Index Coordination to $k$ parties). No proof or disproof was found for the conjectured $\Omega(\sqrt{n})$ lower bound on the **2-party block-$\mathrm{IP}$ promise function $f$** in `quant-ph/0411051` §4.
- **Cached primary source:** `tools/.arxiv_cache/eprint/quant-ph_0411051/main.tex` (`arXiv:quant-ph/0411051`, 8 Nov 2004).
- **Caveat for Gate 2:** Check Gavinsky–Kempe–de Wolf (*CCC 2006*, *"Strengths and weaknesses of quantum fingerprinting"*), Gavinsky–Ito–Wang (*CCC 2013* at $k=2$), and Gavinsky's later papers on 2-party `R^{||,pub}` vs `Q^{||}` for promise functions (to confirm whether `block-IP` itself was ever lower-bounded, or whether an alternate 2-party promise function separated the classes!).
