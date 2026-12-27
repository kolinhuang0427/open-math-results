---
slug: "jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual"
title: "Complexity of Model Checking One-Clock Probabilistic Timed Automata Against Quantitative Non-Punctual PTCTL"
source: "Marcin Jurdziński, François Laroussinie, and Jeremy Sproston, 'Model Checking Probabilistic Timed Automata with One or Two Clocks', Logical Methods in Computer Science 4(3:12), 2008, pp. 1–28 (submitted Sep 3, 2007, published Sep 26, 2008; 0 errata), Table 1 p. 2 & Section 7 p. 25"
doi: "10.2168/LMCS-4(3:12)2008"
identifiers: ["doi:10.2168/LMCS-4(3:12)2008", "arXiv:0809.0060v3", "lmcs:988"]
vor_url: "https://lmcs.episciences.org/988"
vor_pdf_url: "https://lmcs.episciences.org/988/pdf"
vor_pdf_sha256: "c8c2d6b7942012dc46ccdff6741c62a3768c5ba7be31bc9e0fdbda5819fffc89"
license: "CC BY-ND 2.0"
status: reported
outcome: proved
owner: scout-5
updated: "2026-12-27T01:59:03Z"
---

# Complexity of Model Checking One-Clock PTAs Against $\mathrm{Ptctl}[\le, \ge]$

> **Disclaimer:** Proposed resolution (`EXPTIME`-complete) with complete proof in [PROOF.md](PROOF.md) and exact pure-integer finite-instance verification in [verify.py](verify.py); **not externally peer-reviewed** and **not formalized in Lean 4**.

## Primary Source & VoR Provenance

- **Paper:** Marcin Jurdziński, François Laroussinie, and Jeremy Sproston, *"Model Checking Probabilistic Timed Automata with One or Two Clocks"*, *Logical Methods in Computer Science* **4**(3:12), 2008, pp. 1–28 (`submitted Sep. 3, 2007, published Sep. 26, 2008`, **18.2 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://lmcs.episciences.org/988`](https://lmcs.episciences.org/988) (`0` errata; PDF p. 28 states `CC BY-ND 2.0`, while Episciences landing HTML and Crossref metadata record `https://arxiv.org/licenses/nonexclusive-distrib/1.0`), PDF [`https://lmcs.episciences.org/988/pdf`](https://lmcs.episciences.org/988/pdf) (`385,760` bytes, `28` pages matching published `pp. 1–28`, SHA-256 `c8c2d6b7942012dc46ccdff6741c62a3768c5ba7be31bc9e0fdbda5819fffc89`).
- **Preprint record:** `arXiv:0809.0060v3` (initial date `2008/08/30`, no later versions).

## Open Question (Verbatim)

For structurally non-Zeno, non-deadlocking one-clock probabilistic timed automata (`1C-PTA`, Definition 2.2, pp. 5–7), `Ptctl` (Definition 3.1, pp. 7–8) has formulae
$$\Phi ::= a \mid \Phi \land \Phi \mid \neg \Phi \mid \mathrm{P}_{\bowtie \zeta}(\Phi\,\mathrm{U}_{\sim c}\,\Phi),$$
with $\bowtie \in \{<, \le, \ge, >\}$, $\sim \in \{\le, =, \ge\}$, $\zeta \in [0, 1]$, and $c \in \mathbb{N}$ (binary-encoded). The non-punctual sub-logic $\mathrm{Ptctl}[\le, \ge]$ disallows subscripts $= c$. Table 1 (p. 2) records:

- Reachability / $\mathrm{Pctl}$ on `1C-PTA`: `P`-complete;
- $\mathrm{Ptctl}^{0/1}[\le, \ge]$ on `1C-PTA`: `P`-complete;
- $\mathrm{Ptctl}^{0/1}$ and full $\mathrm{Ptctl}$ on `1C-PTA`: `EXPTIME`-complete;
- **$\mathrm{Ptctl}[\le, \ge]$ on `1C-PTA`: `P`-hard, in `EXPTIME`** (all five rows are `EXPTIME`-complete for `2C-PTA`).

From Section 7 (*Conclusion*), p. 25:

> *"For future work, we intend to consider the complexity of model checking 1C-PTA against quantitative properties without punctual timing bounds (that is, properties of $\mathrm{Ptctl}[\le, \ge]$)."*

## Resolution Summary

**Answer: `EXPTIME`-complete** (proved in [PROOF.md](PROOF.md), Theorem 1):

- **Upper bound (`EXPTIME`):** Previously established by Kwiatkowska, Norman, Segala, and Sproston (2002) and recorded in JLS (2008, Table 1 p. 2 & p. 9) via standard `PCTL` model checking on the exponential-size region-graph MDP.
- **Lower bound (`EXPTIME`-hard):** Holds already for the single-modality, nesting-free formula $\neg \mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\,\mathsf{win})$ (and equivalently, by $\mathbf{EXPTIME} = \mathbf{coEXPTIME}$, the negation-free single-modality formula $\mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\,\mathsf{win})$) over structurally non-Zeno, syntactically non-deadlocking `1C-PTA`s, with an explicit single-exponential promise gap $\Omega(2^{-\mathrm{poly}(n)})$.
- **Proof idea:** Replace countdown games (where double-exponentially small losing-leaf probabilities block the shortcut-probability union bound) with a self-contained polynomial-space, exponential-time public-coin GKR interactive proof over explicit irreducible binary trinomials $P_\ell(t) = t^{2 \cdot 3^\ell} + t^{3^\ell} + 1 \in \mathbb{F}_2[t]$ (completeness $1$, constant soundness $\le 1/6$), coupled with a base-$G$ tape-budget encoding, rare integrity-check gadgets $\mathrm{Check}_{j, a}$ ($p_{\mathrm{chal}} = 1/(10T)$), binary free drain, and shortcut probability $d/M$ ($M = 4000 T B^2$, $\varepsilon_{\mathrm{acc}} = p_{\mathrm{chal}}/(6M)$). Every edge has duration $d \ge 1$, guard $x = d$, invariant $x \le d_{\max}(s)$, and reset $\{x\}$.
- **Corollary:** Also proves `EXPTIME`-completeness of the atomic non-punctual cost problem $\exists \sigma,\,\mathrm{P}^\sigma(K_C \le B) \ge \zeta$ on general (cyclic) cost MDPs with strictly positive non-target edge costs, cost-$0$ target self-loop, and almost-sure target reachability under all schedulers (Haase & Kiefer, *ICALP 2015*, `arXiv:1409.8228v2`, §2 p. 4 & §6 p. 11).

## Verification

Command: `.venv/bin/python -B -W error -u targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/verify.py` (exit `0`, AST-audited: `imports=['ast', 'sys']`, `nodes=8558`, `open_calls=1`, strictly exact integer `+`, `-`, `*` arithmetic, zero `float`/`complex`/`Div`/`FloorDiv`/`Mod`/`Pow`/`LShift`/`RShift`/`BitOr`/`BitAnd`/`BitXor`/`Invert`/forbidden calls):

```text
AST_SELF_AUDIT=PASS nodes=8558 imports=['ast', 'sys'] bad=[]
TEST1_IRREDUCIBILITY_OK ks=[2, 6, 18] rabin_and_exhaustive=PASS
TEST2_CARRY_DP_OK n=3 field=F_64 all_9_shift_pairs_exact=True
TEST3_GKR_PROTOCOL_OK depth=3 width=8 completeness=1 layer_identities=EXACT
TEST4_CONCRETE_1CPTA_DP_OK locs=117 B=1787 all_24_lies_killed=True opt_YES>zeta>opt_NO>B/M>max_lie=EXACT
TEST4B_TWO_STEP_MUTATION_OK T=2 G=11 B=6811 neg_and_pos_delta_N=EXACT all_step1_and_step2_lies_killed=True opt_YES>zeta>opt_NO=EXACT
TEST5_GENERAL_INEQUALITIES_OK scales=4 all_exact=PASS
ALL_EXPTIME_REDUCTION_CHECKS_PASSED
```

## Scope and Non-Claims

- The `EXPTIME` upper bound is cited from Kwiatkowska, Norman, Segala, and Sproston (2002) via JLS (2008); only the matching `EXPTIME`-hardness reduction (and cyclic cost-MDP corollary) is proved in [PROOF.md](PROOF.md).
- [verify.py](verify.py) checks finite instances only (irreducibility for $k \in \{2, 6, 18\}$, carry DP for $n = 3$ over $\mathbb{F}_{64}$, depth-$3$ width-$8$ GKR circuit, $1$-step and $2$-step concrete `1C-PTA` / discrete-TMDP exact DPs over all declarations, and multi-scale parameter inequalities); it does not mechanically formalize the full asymptotic proof.
- No hardness claim is made for unit-step MDPs (threshold reachability with binary horizon, Balaji et al., *ICALP 2019* §5).
- Not externally peer-reviewed and not formalized in Lean 4.
