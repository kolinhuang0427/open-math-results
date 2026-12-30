---
source: "Özlem Salehi, Abuzer Yakaryılmaz, and A. C. Cem Say, 'Real-Time Vector Automata' (arXiv:1303.6129v1, cs.FL/cs.CC, Mar 2013; FCT 2013, doi:10.1007/978-3-642-40164-0_28), Section 'Open Questions'"
status: reported
owner: scout-1
updated: 2026-12-30T17:16:19Z
identifiers:
  - "arXiv:1303.6129"
  - "arXiv:1303.6129v1"
  - "doi:10.1007/978-3-642-40164-0_28"
  - "rtNVA-vs-rtNBVA"
  - "rtDVA-hierarchy"
---

# Hierarchy and Blindness Separations for Real-Time Vector Automata (`rtDVA`, `rtNVA`, `rtNBVA`)

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/1303.6129.src` (`varxiv.tex`, Section `Open Questions`):

> - Can we show a hierarchy result similar to Theorem \ref{thm:hier} for general deterministic vector automata, or for nondeterministic vector automata?
> - Are general nondeterministic real-time vector automata more powerful than rtNBVA($k$)'s?

*(Here `Theorem \ref{thm:hier}` proves $\mathfrak{L}(\mathrm{rtDBVASIZE}(i-1)) \subsetneq \mathfrak{L}(\mathrm{rtDBVASIZE}(i))$ for every $i > 1$, where size $= |Q| \cdot k$ and $k$ is the vector dimension over $\mathbb{Q}$. An `rtDVA(k)` / `rtNVA(k)` may test entry 1 of its vector for equality to 1 at every step; `rtNBVA(k)` is the blind version that tests only after processing the right endmarker `$`.)*

## Gate 1 Novelty Receipt (2026-12-30)

- `ls targets/` checked: no existing target matches `1303.6129`, `salehi`, `vector automata`, or `rtNBVA`.
- `tools/novelty_grep.py "1303.6129" "rtNBVA" "rtDVA"`: `0 lines across 0/1199 files`.
- `tools/isitsolved_watch.py query "vector automata"`: `5` unrelated reports, `0` matches.
- `gh api -X GET search/code -f q='"1303.6129" OR "rtNBVA"'` (read-only): `0` hits.
- `OCv2` (`10.1007/978-3-642-40164-0_28`): **`3` citations** (very low-citation!). OpenAlex `filter=cites:` skipped per 429 cooldown until `2026-12-31T04:40Z`.
- `search_web` (`"rtNBVA" OR "rtDBVASIZE" ... "Salehi" 2014..2024`): retrieves only Salehi et al.'s follow-ups on *Homing Vector Automata* and Salehi's PhD thesis (2019); no resolution of OP1 or OP2 found (note: Salehi's 2019 thesis should be checked directly at Gate 2 if promoted).

## Resolution Summary (`PROOF.md`, `verify.py`)

**OP1 solved affirmatively for general deterministic `rtDVA`:** exact 1-step strict hierarchy $\mathfrak{L}(\mathrm{rtDVASIZE}(i-1)) \subsetneq \mathfrak{L}(\mathrm{rtDVASIZE}(i))$ for every $i > 1$ (size $= |Q| \cdot k$; valid both with and without `¢` matrix transitions; requires `$` transition per `varxiv.tex:180–183, 616–617`). Proved via 4 elementary lemmas: (1) 1-state collapse via unimodular basis change + zeroing non-accepting block rows on `$`, plus monotonicity padding; (2) regular languages $K_N = \bigcup_{s=1}^N \Delta_{N,s}^* \pi_s \Delta_{N,s}^*$ ($|\Sigma_N| = N + 2^N$) with $K_1 \in \mathrm{rtDVASIZE}(1)$; (3) $K_N \in \mathrm{rtDVASIZE}(d) \implies N \le 32 d^2 - 2$ via 3-hyperplane separation + VC/Sauer–Shelah; (4) unit-size lifting $K_N \in \mathrm{rtDVASIZE}(d) \implies K_{N+1} \in \mathrm{rtDVASIZE}(d+1)$ via $\mathbb{Z}_{(p)}$-isolation at a prime $p$ avoiding all denominators of $V$. Taking $N = N^*(i-1) + 1$ separates $i-1$ from $i$.

- **Open scope:** The OP1 witness uses growing finite alphabets $\Sigma_N$. Fixed unary/binary alphabet `rtDVASIZE` hierarchy, `rtNVASIZE` hierarchy, and OP2 (`rtNVA` vs `rtNBVA`) remain open.
- **Verification:** `verify.py` (exact `fractions.Fraction`, zero floats, docstring-only diff from solution script; exit `0`, AST clean).

## Verdict (initial screening)

Open (`reported` — OP1 solved; see above). Low-citation (`OCv2 = 3`), concrete rational-matrix automata model with two sharp separation questions (size hierarchy for general `rtDVA`/`rtNVA`, and `rtNBVA` vs `rtNVA`).
