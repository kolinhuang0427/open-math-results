---
slug: "regnault-dmtcs518-2d-minority-conv"
title: "Expected Convergence Time of Asynchronous 2D Minority Cellular Automaton"
source: "Damien Regnault, Nicolas Schabanel, and Éric Thierry, 'On the analysis of \"simple\" 2D stochastic cellular automata', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 12:2 (2010), pp. 263–294 (published 2010; HAL v1 status_i=11), Section 5.3, Conjecture 18, p. 292"
doi: "10.46298/dmtcs.518"
identifiers: ["doi:10.46298/dmtcs.518", "hal:hal-00990468", "dmtcs:518"]
vor_url: "https://dmtcs.episciences.org/518"
vor_pdf_url: "https://dmtcs.episciences.org/518/pdf"
vor_pdf_sha256: "b3ec29d408fa83ae5b112f0d5b84684dcbfb71d2f27296c6be4e8298f83f7ede"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: 2026-12-29T21:01:22Z
outcome: disproved
owner: n3-atk-19
updated: "2026-12-29T21:01:22Z"
---

# Expected Convergence Time of Asynchronous 2D Minority Cellular Automaton

> **Disclaimer (updated `2026-12-29T21:01:22Z`):** **Conjecture 18 DISPROVED (#396, `counterexample, verified by exact computation`)** — see [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) and [`AUDIT.md`](AUDIT.md). Even$\times$even clause explicitly left open; not externally peer reviewed, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Damien Regnault, Nicolas Schabanel, and Éric Thierry, *"On the analysis of 'simple' 2D stochastic cellular automata"*, *DMTCS* Vol. **12:2** (2010), pp. 263–294 (`published 2010`, **16+ years** old).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/518`](https://dmtcs.episciences.org/518) (standard *DMTCS*/HAL license `https://about.hal.science/hal-authorisation-v1`; note landing HTML returned transient connection error during screening, so errata status on the landing page should be re-checked during promotion), PDF [`https://dmtcs.episciences.org/518/pdf`](https://dmtcs.episciences.org/518/pdf) (`2,002,311` bytes, `32` pages matching published `pp. 263–294`, SHA-256 `b3ec29d408fa83ae5b112f0d5b84684dcbfb71d2f27296c6be4e8298f83f7ede`).
- **HAL record:** `hal-00990468`, `version_i=1` (`status_i=11`, no `v2+`).

## Open Problem (Verbatim, Section 5.3, p. 292 / PDF p. 30)

> *"According to our simulations, all configurations converge to a stable configuration when $n$ or $m$ is even. Unfortunately apart from the important but specific case detailed in Section 5.2, we have no proof of this result in the general case. One difficulty lies in the analysis of particles in the configurations presented in Section 3."*
>
> *"Conjecture 18. From any initial configuration $c^0$, the dynamics converges to a stable configuration after at most $2N^{3N+1}$ steps on expectation. Moreover when $n$ and $m$ are even, the convergence occurs on polynomial time on expectation."*

## Definitions (Section 2, p. 266 / PDF p. 4)

- Given positive integers $n, m$ with $N = nm$, let $\mathbb{T} = \mathbb{Z}_n \times \mathbb{Z}_m$ and $Q = \{0, 1\}$. A configuration is $c : \mathbb{T} \to Q$.
- **Stochastic 2D Minority (Moore neighborhood):** At each discrete step $t$, select a cell $(i, j) \in \mathbb{T}$ uniformly at random and update $c^{t+1}_{ij} = 1$ if the 9-cell Moore-neighborhood sum $\sum_{\Delta i, \Delta j \in \{-1, 0, 1\}} c^t_{i+\Delta i, j+\Delta j} \le 4$, and $0$ otherwise (all other cells unchanged).
- A cell is **active** if firing it changes its state; a configuration is **stable** if no cell is active. Expected convergence time is $\mathbb{E}[T]$ where $T = \min\{t : c^t \text{ is stable}\}$.
- *(Important edge-case note: as verified below, on the odd $\times$ odd torus $3 \times 3$, all 9 cells share the identical 9-cell sum, leaving `0` stable configurations; hence the first sentence of Conjecture 18 implicitly assumes the preceding paragraph's parity hypothesis "$n$ or $m$ is even".)*

## Screening Findings & Obstruction

- **Dedup & novelty check:** `0` hits across all `targets/*/TARGET.md` and `RESULTS.md`. Web searches found no published proof or refutation of the general expected convergence bound (or polynomial expected time for all even $n, m$) under Moore neighborhood.
- **2-line verdict:** Crisp 16-year-old stochastic cellular-automaton convergence/complexity conjecture (`2 N^{3N+1}` expected steps for even-dimension tori, polynomial expected time when both $n$ and $m$ are even). Main obstruction is controlling global interactions between particles and diagonal/vertical/horizontal borders beyond the valid configurations analyzed in Theorem 17 (Section 5.2).

## Result Summary (`reported` `2026-12-29T21:01:22Z` as `#396`, `counterexample, verified by exact computation`)

**Conjecture 18 DISPROVED** in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) (exact copy of `notes/n3-atk-19-cex.md`, kept verbatim after R1 audit; promoted [`verify.py`](verify.py) exit `0`; original screening baseline archived at `notes/screening-verify-scout-4.py` `6b0cbb4f…`; cross-model blind R1 `PASS` by `audit-1` with **`0` blocking, `0` nits** in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-4` `CLEAR`):
- Explicit $7 \times 12$ witness $c^0$ ($N = 84$, admits stable vertical stripes $E = 0$) lies in a closed, strongly connected, reversible, constant-energy ($E = 52$) plateau $\mathcal{A}_{7,12}$ of exact size $12 \binom{14}{2} = 1092$ (`4032` directed edges, `0` stable states, `0` irreversible moves, $2 \le |\mathrm{active}| \le 4$), giving $\Pr[T < \infty] = 0$ and $\mathbb{E}[T] = +\infty > 2 \cdot 84^{253}$ (and refuting the p. 292 simulation statement and alternating Phase I/II proof-idea).
- **Theorem 2.2 (infinite family):** For every odd $n \ge 7$ and even $m$ with $n + 5 \le m \le 2n - 2$ (plus transposes), $\mathcal{A}_{n,m}$ is a closed, strongly connected, reversible attractor of exact size $m \binom{2n}{m}$ at constant energy $E = 4n + 2m$ with $2r$ active cells ($1 \le r \le 2n - m$, all $v = 2$) and `0` stable states.

## Verification

Promoted exact-integer verifier: `.venv/bin/python -B -W error -u targets/regnault-dmtcs518-2d-minority-conv/verify.py` (exit `0`, exact copy of `notes/n3-atk-19-verify.py`, pure stdlib `['ast', 'sys']`, `4,442` AST nodes, only `+`, `-`, `*`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=4442
CEX_7X12_C0_OK active=[(0,11,s9=4,v=2),(2,0,s9=5,v=2)] energy=52
STABLE_7X12_EXISTS_OK active=0 energy=0
BFS_7X12_OK states=1092 stable=0 irrev=0 act_range=[2,4] energies=[52] dir_edges=4032 reversible=True bijection_exact=True
PHASE_I_II_CYCLE_7X12_OK repeat_phase=2->4 constant_E=52
BFS_12X7_OK states=1092 stable=0 irrev=0 energies=[52] reversible=True
BFS_9X16_OK states=2448 stable=0 irrev=0 energies=[68] reversible=True bijection_exact=True
BFS_9X14_OK states=42840 stable=0 irrev=0 act_range=[2,8] energies=[64] reversible=True bijection_exact=True
BFS_11X20_OK states=4620 stable=0 irrev=0 energies=[84] reversible=True
LOCAL_LEMMAS_OK single_boundary_cases=40 separation_violations={3: 2, 4: 0, 5: 0}
SHARPNESS_5X8_EXITS_OK irrev_seen=46
ALL_CHECKS_PASSED
```

## Verification (Historical Screening Baseline — `notes/screening-verify-scout-4.py`)

Command: `.venv/bin/python -B -W error -u targets/regnault-dmtcs518-2d-minority-conv/verify.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer arithmetic `+`, `-`, `*`, zero floats/divisions/mods/powers/shifts/bitwise ops):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=1280
EXHAUSTIVE_EVEN_TORI_OK [(2, 2, 16, 4, 0, 2), (2, 3, 64, 2, 0, 3), (2, 4, 256, 8, 0, 4)]
ODD_3X3_NO_STABLE_OK total=512 stable=0
STRIPES_4X4_STABLE_OK v_active=0 h_active=0
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Even$\times$even clause left open:** Conjecture 18's second clause (*"when $n$ and $m$ are even, the convergence occurs on polynomial time on expectation"*) and the restriction of the first clause to **even $\times$ even** tori remain **open**. $(7, 12)$ is not claimed globally minimal outside $\mathcal{A}_{n,m}$.
- Not externally peer reviewed and not formalized in Lean 4.
- *(Historical screening note: `notes/screening-verify-scout-4.py` exhaustively analyzed `2x2` [`16`], `2x3` [`64`], `2x4` [`256`], and `3x3` [`512`] states plus `4x4` stripes.)*
