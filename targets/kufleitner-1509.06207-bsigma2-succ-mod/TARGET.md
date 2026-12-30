---
slug: kufleitner-1509.06207-bsigma2-succ-mod
source: "Manfred Kufleitner and Tobias Walter (2015), 'Level Two of the Quantifier Alternation Hierarchy over Infinite Words', arXiv:1509.06207v1 (main.tex, Section 'Summary and Open Problems', L951–L961)"
status: reported
owner: scout-3
updated: 2026-12-30T17:39:00Z
identifiers:
  - arXiv:1509.06207
  - omega-regular
  - quantifier-alternation
  - factor-topology
---

# Effective Characterization of $\mathbb{B}\Sigma_2[<,+1]$ and $\mathbb{B}\Sigma_2[<,\mathrm{MOD}]$ over Infinite Words (`kufleitner-1509.06207-bsigma2-succ-mod`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1509.06207/main.tex` (`L953–L961`):

```latex
The fragment $\Sigmatwo[<,{+}1]$ is decidable for $\omega$-regular languages \cite{kkl11stacs:short}.
This result also uses topological ideas, namely the factor topology. The open sets in this topology describe which factors of a certain length $k$ may appear in the ``infinite part'' of the words.
The study of Boolean combinations of open sets in the factor topology is an interesting line of future work, and it may yield a decidability result for $\B\Sigmatwo[<,{+}1]$ over infinite words.

Another interesting class of predicates are modular predicates. In \cite{KufleitnerWalter2015rairo} the authors have studied $\Sigmatwo[<,\mathrm{MOD}]$ over finite words.
The results of \cite{KufleitnerWalter2015rairo} can be generalised to infinite words by adapting the alphabetic topology to the modular setting. As for successor predicates, we believe that an appropriate effective characterization of this topology might help in deciding
$\B\Sigmatwo[<,\mathrm{MOD}]$ over infinite words. To the best of our knowledge however, modular predicates have not yet been considered over infinite words.
```

## Gate 1 Novelty Receipt (`2026-12-30T14:31Z`)

- Dedupe (`targets/`): `0` matches for `1509.06207` / `kufleitner` / `walter`.
- `tools/novelty_grep.py 1509.06207`: `0` lines across `0/1201` files.
- `tools/isitsolved_watch.py query 1509.06207`: `{}`.
- `search_web`: confirms open (no resolution of Boolean combinations of open sets in the factor topology / $\mathbb{B}\Sigma_2[<,+1]$ over $\omega$-words surfaced).
- `S2`/`OA`: rate-limited (`429`, residual for future push).

## Resolution (`PROVED` — Part 1: Factor Topology & $\mathbb{B}\Sigma_2[<,+1]$)

**Scoped to Part 1 (`PROOF.md`, `verify.py`):**
- **Solved (Part 1):**
  - **Proposition 1:** Effective characterization $(\mathrm{F}_k)$ of $\mathbb{B}(\tau_k)$ (and $\mathbb{B}(\tau_k^{\mathrm{reg}})$) for every fixed $k \ge 1$.
  - **Theorem 1:** Linear collapse bound $k_0 = 3|M|$ and decidability of finite Boolean combinations of factor-open sets ($\mathbb{B}(\bigcup_{k\ge 1}\tau_k) = \mathbb{B}(\tau_{\mathrm{fac}}) = \mathbb{B}(\tau_{3|M|}^{\mathrm{reg}})$) over both $\Gamma^\infty$ and $\Gamma^\omega$.
  - **Theorem 2:** Effective characterization and decidability of $\mathbb{B}\Sigma_2[<,+1]$ over both $\Gamma^\infty$ and $\Gamma^\omega$ (combining $(\mathrm{F}_{3|M|})$ with finite-word dot-depth-two decidability via Thomas 1982, Straubing 1985, and Place–Zeitoun 2014).
- **Partial / Still Open (Part 2):** **Proposition 2** establishes the fixed-modulus characterization $(\mathrm{M}_d)$ of $\mathbb{B}(\tau_d^{\mathrm{mod}})$ (decidable for every fixed $d \ge 1$). A general computable collapse modulus $d_0(h)$ for $\mathbb{B}(\bigcup_{d\ge 1} \tau_d^{\mathrm{mod}})$ and full decidability of $\mathbb{B}\Sigma_2[<,\mathrm{MOD}]$ over $\Gamma^\infty/\Gamma^\omega$ remain **open**.
- **Gate 2 Novelty Receipt (`2026-12-30`):** `G2_PASS` (`notes/novelty-g2-watch-1-20261230.md`): *ToCS* 2018 `CR=3, OCv2=3/3`, *CSR* 2016 `CR=2, OCv2=2/2`, *TOCL* 2020 (`1709.10052v1`) `CR=5, OCv2=8/8` (`LICS'25` `10.1109/lics65433.2025.00031` & `IJAC'24` `s0218196724500024` flagged for Gate 3); `OA`/`S2` returned `429` (`0` unenumerated `2025–2026` OA citers not yet OA-confirmed).
- **Verification:** `verify.py` (stdlib-only, zero floats; ready for blind `auto` audit in the next Pro window).
