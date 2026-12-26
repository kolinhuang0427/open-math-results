---
id: kahrs-1006.2944-itrs-modularity
title: "Non-modularity of omega-convergence without finite linearity in infinitary rewriting"
source: "Stefan Kahrs, Modularity of Convergence and Strong Convergence in Infinitary Rewriting, Logical Methods in Computer Science 6 (3:18), 2010, pp. 1-27, Section 11, Open Question 2 (p. 26)"
doi: "10.2168/LMCS-6(3:18)2010"
vor_url: "https://lmcs.episciences.org/878"
vor_pdf_url: "https://lmcs.episciences.org/878/pdf"
license: "CC BY-ND 2.0"
identifiers: ["doi:10.2168/LMCS-6(3:18)2010", "arxiv:1006.2944"]
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-26T04:50:08Z
---

# Target: Kahrs (2010), Section 11 Open Question 2 — Non-Modularity of $\omega$-Convergence

## Source and Verbatim Statement

- **Paper:** Stefan Kahrs, *"Modularity of Convergence and Strong Convergence in Infinitary Rewriting"*, *Logical Methods in Computer Science* **6**(3:18):1–27 (submitted 18 September 2009; published 6 September 2010; shorter conference version for $d_\infty$ only: *RTA 2009*, *LNCS* 5595, pp. 179–193).
- **Canonical VoR:** `https://lmcs.episciences.org/878` (PDF: `https://lmcs.episciences.org/878/pdf`, `325,746` B, `27` pp., SHA-256 `fd7c8c0f35604e3b9c6c960ef33233c06af17760f2c784abf9134da2c2b2600f`, `CC BY-ND 2.0`).
- **Verbatim Open Question 2 (Section 11, p. 26):**
  > *"While necessary to repair the proof it is unclear whether that constraint is necessary to repair the theorem: are there $\omega$-convergent iTRSs that are not finitely linear and whose disjoint union fails to be $\omega$-convergent?"*

## Resolution Summary

**Answer: Yes.** Over the standard term metric $d_\infty$, even over **finite signatures** and with **non-collapsing** rules, there exist $\omega$-convergent iTRSs whose disjoint union fails to be $\omega$-convergent:

- **Theorem 1:** Over $\Sigma_R = \{F/2, C/2, P/2, I/2\}$, let $R = (\Sigma_R, d_\infty, \{\rho\})$ have the single non-collapsing, non-finitely-linear rule
  $$\rho : F\bigl(\mathrm{Inf}(x_0),\, C(P(x_0, \mathrm{Inf}(x_1)),\, T_2)\bigr) \longrightarrow F\bigl(\mathrm{Inf}(x_1),\, T_2\bigr),$$
  where $\mathrm{Inf}(t) = I(t, \mathrm{Inf}(t))$ and $T_2 = C(P(x_2, \mathrm{Inf}(x_2)),\, C(P(x_3, \mathrm{Inf}(x_3)), \dots))$. Over the disjoint signature $\Sigma_S = \{Z/0, S/1, Q_0/1, Q_1/1\}$, let $S = (\Sigma_S, d_\infty, \{A_{n+1} \to A_n \mid n \in \mathbb{N}\})$ with $A_{2k} = Q_0(S^{2k}(Z))$ and $A_{2k+1} = Q_1(S^{2k+1}(Z))$.
  - $S$ is ground, non-collapsing, and strongly convergent (hence convergent and $\omega$-convergent; Lemma 1).
  - $R$ is $\omega$-convergent, proved by finite-steps rigidity of $\mathrm{Inf}$ (Lemma 2) and simultaneous strong depth induction establishing both forward and backward $\equiv_d$-stabilization in $R$ (Proposition 4, Corollary 5).
  - Yet $R + S$ admits an explicit divergent $\omega$-reduction sequence $t_0 \to_S t'_0 \to_R t_1 \to_S t'_1 \to_R \cdots$ oscillating between $Q_0$ and $Q_1$ at position $1 \cdot 1$ ($d_\infty(t_n, t_{n+1}) = 1/4$ for all $n \in \mathbb{N}$).
- **Corollary 2:** Adding a single disjoint non-finitely-linear, top-terminating (hence strongly convergent) rule $D(x) \to \mathrm{Inf}_K(x)$ over fresh symbols $\{D/1, K/2\}$ yields $S'$ such that **neither** $R$ nor $S'$ is finitely linear, both are non-collapsing and $\omega$-convergent, and $R + S'$ fails to be $\omega$-convergent.
- **Sanity check (§5):** Consistent with Kahrs's Corollary 9.10 (p. 23), $R$ itself fails full convergence at ordinal $\omega^2$ via an explicit $(\omega + 2)$-step cycle repeated $\omega$ times.

See [PROOF.md](PROOF.md) for the complete proof and [verify.py](verify.py) for the exact-arithmetic verification script.

## Verification

Command: `.venv/bin/python -B -W error -u targets/kahrs-1006.2944-itrs-modularity/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS
SYNTAX_AND_NON_FINITE_LINEARITY=PASS (depth=14, x0_in_L=14, x_in_InfK=14)
OBSERVATION_3_EXHAUSTIVE=PASS (positions=2047, max_depth=10, min_slot_depth=2)
DIVERGENT_OMEGA_RUN_R_PLUS_S=PASS (rounds=25, depth=14, diff_depth_every_round=2)
INF_RIGIDITY_AND_PROP4_INDEX_SHIFTS=PASS
OMEGA2_CYCLE_AND_S_CONVERGENCE=PASS (cycle_depth=12, A15_steps=15)
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Resolves **Open Question 2** (non-modularity of $\omega$-convergence without finite linearity under $d_\infty$) of Kahrs (*LMCS* **6**(3:18)2010, §11 p. 26).
- Does **not** resolve **Conjecture 1** of Section 11 (p. 26) — whether the disjoint union of a convergent iTRS (possibly containing collapsing rules) with a strongly convergent iTRS is convergent under $d_\infty$ — which remains open.
- Does **not** address non-standard (non-$d_\infty$) term metrics or finite-rank restrictions beyond $d_\infty$.
- Written proof verified by exact finite-truncation computation (`verify.py`); not formalized in Lean 4 and not externally peer reviewed.
