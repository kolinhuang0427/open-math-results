---
source: "Frederic Green, Steven Homer, and Christopher Pollett, 'On the Complexity of Quantum ACC', arXiv:quant-ph/0002057v3 (Feb 2000; CCC 2000), §Discussion and Open Problems (main.tex L2187-2190); repeated verbatim in GHMP arXiv:quant-ph/0106017v1 (QIC 2(1):35-65, 2002, L2709-2713)"
slug: ghp-0002057-depth2-qacc
title: "Green–Homer–Pollett (2000): Complexity and Limitations of Fixed-Depth (Especially Depth-2) QACC Circuits"
status: reported
origin: arXiv:quant-ph/0002057v3
venue: "arXiv:quant-ph/0002057v3 (Feb 2000; expanded journal version Green–Homer–Moore–Pollett QIC 2002)"
published: 2000-02-23
age_years: 26.8
priority: PROMISING
owner: scout-2
created: 2026-12-20T00:52Z
updated: 2026-12-20T01:32Z
report: "RESULTS.md #529"
identifiers:
  - arXiv:quant-ph/0002057v3
  - arXiv:quant-ph/0106017v1
  - doi:10.1109/ccc.2000.856756
  - doi:10.26421/QIC2.1-3
  - QACC
  - depth-2-QACC
  - quantum-circuit-complexity
---

# Target: `ghp-0002057-depth2-qacc`

## Source & Verbatim Open Problem (`arXiv:quant-ph/0002057v3`, `main.tex` L2187–2190)

Frederic Green, Steven Homer, and Christopher Pollett, *"On the Complexity of Quantum ACC"*, `arXiv:quant-ph/0002057v3` (`quant-ph`, posted 2000-02-23; predecessor of `quant-ph/0106017` / *QIC* **2**(1):35–65, 2002). **Age: 26.8 yr.**

From §*Discussion and Open Problems* (`main.tex` L2187–2190):

> *"How hard are the fixed levels of QACC? While lower bounds for QACC itself seem impossible at present, it might be fruitful to study the limitations of small depth QACC circuits (depth 2, for example)."*

*(Distinct from `targets/ghmp-0106017-nqacc-tc0/` [resolved-elsewhere] and `targets/ghmp-0106017-qac0-vs-qacwf0/` [resolved-elsewhere via `QAC^0` / `2612.13040` / `2411.04953`]: here circuits are allowed unbounded-arity quantum $\mathrm{MOD}_q$ gates, NOT just Toffoli gates!)*

## Relation to `AI_LAB_TECHNIQUES.md` §9 / `openai/math` `#274`

- `openai/math` `#274` (`Parity ∉ QAC^0`, measured-output, poly ancillas) introduced **product-projection localization + regular trajectories & pruning** for depth-$d$ quantum circuits with Toffoli gates (where `MOD_q` is disallowed).
- For **`QACC`** (with `MOD_q` gates!), the **fixed-depth** case (specifically **depth 2**, e.g. one layer of `MOD_q` + single-qubit unitaries + one layer of `MOD_q`, or `EQACC_2` / `BQACC_2` / `NQACC_2`) asks:
  1. What classical functions (e.g., `AND_n`, `OR_n`, `MAJ_n`, `MOD_r` for $\gcd(r, q) = 1$) can or cannot be computed by **depth-2 `QACC[q]`** circuits (exact, bounded-error, or nondeterministic, poly-size or unbounded-size)?
  2. In particular, does **`openai/math` `#274`'s product-projection localization** or Fourier/stabilizer/phase-polynomial analysis yield an explicit separation showing e.g. `AND_n ∉ QACC_2[2]` or `MOD_3 ∉ QACC_2[2]` (with exact/bounded-error acceptance and poly ancillas)?
- *(Also note `quant-ph/0002057` L2166 asks: "Are there any natural problems in NQACC that are not known to be in ACC?" — check as secondary context.)*

## Gate 1 Status

Logged in [notes/scout-5-screen.md](file:///Users/kolin/Documents/open-math/targets/ghp-0002057-depth2-qacc/notes/scout-5-screen.md). Clear (`S2 11/11 next=None`, `0` hits on HexagonMath, Figshare, GitHub, `novelty_grep` 139 files, `isitsolved`; closest recent citers `2404.18104` & `2407.06012` checked via `abs`).
