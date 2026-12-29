---
slug: balaguer-chatain-lmcs2013-shared-clocks-ctx
status: reported
reported_utc: 2026-12-29T22:08:36Z
outcome: disproved
owner: scout-2
updated: "2026-12-29T22:08:36Z"
title: "Criterion for avoiding shared clocks in symmetric networks of timed automata via contextual TTS"
identifiers:
  - "doi:10.2168/LMCS-9(4:13)2013"
  - "arXiv:1310.5558v2"
  - "lmcs:933"
vor_pdf_sha256: "0e33baa4f8e3697a450255a5225a7eb424278cc9fb738084bc40a91c117fb044"
source: "S. Balaguer and T. Chatain, Avoiding Shared Clocks in Networks of Timed Automata, Logical Methods in Computer Science 9(4:13), 2013, pp. 1–26 (§5, p. 24)"
venue: "Logical Methods in Computer Science 9(4:13), 2013, pp. 1–26 (published 2013-11-14, CC BY-ND 2.0)"
tags:
  - timed-automata
  - concurrency
  - distributed-systems
  - bisimulation
  - verification
---

# Criterion for avoiding shared clocks in symmetric networks of timed automata via contextual TTS

## Primary Source & Verbatim Statement

Sandie Balaguer and Thomas Chatain, *"Avoiding Shared Clocks in Networks of Timed Automata"*, *Logical Methods in Computer Science* **9**(4:13), 2013, pp. 1–26 (`doi:10.2168/LMCS-9(4:13)2013`, `arXiv:1310.5558v2`, `lmcs:933`; served VoR PDF `335,137` B, `26` pp., `0` errata, license `CC BY-ND 2.0`, special issue of CONCUR 2012).

Section 5 ("Discussion and Extensions — Perspectives"), p. 24:

> "Notice that the set $\mathrm{UR}(s_1)$ used in the definition of contextual TTS is always put in parallel with a state $s_2$. Therefore, it can be extended to $\mathrm{UR}_{s_2}(s_1)$ that represents the set of states that $\mathcal{A}_1$ can immediately reach from $s_1$ while $\mathcal{A}_2$ is in $s_2$. This means that the TTS of $\mathcal{A}_2$ in the context of $\mathcal{A}_1$ can still be defined when $\mathcal{A}_1$ also reads clocks from $\mathcal{A}_2$. However, we do not know whether Theorem 3.10 is still true with this definition of contextual TTS, because most of the intermediate lemmas and propositions to prove this theorem use $\mathrm{TTS}(\mathcal{A}_1)$ that is not defined when $\mathcal{A}_1$ reads clocks from $\mathcal{A}_2$."

## Problem Setup

In the paper's one-way setting, $\mathcal{A}_1 \parallel \mathcal{A}_2$ is a network of two timed automata (NTAs) where $\mathcal{A}_1$ owns clocks $X_1$, $\mathcal{A}_2$ owns clocks $X_2$ (with $X_1 \cap X_2 = \emptyset$ on resets), $\mathcal{A}_2$ may read clocks from $X_1$, and $\mathcal{A}_1$ does **not** read clocks from $X_2$. Writing $S = \Sigma_1^{\neq \varepsilon} \cap \Sigma_2^{\neq \varepsilon}$ for the shared synchronization actions and $Q_1$ for states of $\mathrm{TTS}(\mathcal{A}_1)$:

- Definition 3.1 (p. 7): $\mathrm{UR}(s) = \{s' \in Q_1 \mid \exists w \in \mathrm{TW}_0(\Sigma_1 \setminus \Sigma_2^{\neq \varepsilon}) : s \xrightarrow{w}_1 s'\}$.
- Definition 3.2 (p. 8): $\mathrm{TTS}_{\mathcal{A}_1}(\mathcal{A}_2)$ tracks contextual states $(S_1, s_2)$ representing the set $S_1$ of states of $\mathcal{A}_1$ compatible with $\mathcal{A}_2$'s observations (local actions, synchronizations labeled $(a, s'_1) \in S \times Q_1$, and delays).
- Definition 3.3 (p. 8): $\mathrm{noRestriction}_{\mathcal{A}_1}(\mathcal{A}_2)$ holds iff for every reachable contextual state $(S_1, s_2)$ of $\mathrm{TTS}_{\mathcal{A}_1}(\mathcal{A}_2)$, every local action $a \in \Sigma_2 \setminus S$ and every delay $d \in \mathbb{R}_{\ge 0}$ enabled from some $s_1 \in S_1$ in parallel with $s_2$ is enabled from **all** $s_1 \in S_1$ in parallel with $s_2$.
- Definition 3.8 (p. 12): $\mathcal{A}_2$ does not need to read the clocks of $\mathcal{A}_1$ iff there exists $\mathcal{A}'_1 \parallel \mathcal{A}'_2$ without shared clocks (allowing clock copies during synchronizations) and $\psi : S' \times Q'_1 \to S \times Q_1$ such that (1) $\psi(\mathrm{TTS}_{Q'_1}(\mathcal{A}'_1 \parallel \mathcal{A}'_2)) \sim \mathrm{TTS}_{Q_1}(\mathcal{A}_1 \parallel \mathcal{A}_2)$, (2) $\psi(\mathrm{TTS}_{Q'_1}(\mathcal{A}'_1)) \sim \mathrm{TTS}_{Q_1}(\mathcal{A}_1)$, and (3) $\psi(\mathrm{TTS}_{\mathcal{A}'_1}(\mathcal{A}'_2)) \sim \mathrm{TTS}_{\mathcal{A}_1}(\mathcal{A}_2)$.
- Theorem 3.10 (p. 13): When $\mathrm{noRestriction}_{\mathcal{A}_1}(\mathcal{A}_2)$ holds, $\mathcal{A}_2$ does not need to read the clocks of $\mathcal{A}_1$; when $\mathcal{A}_2$ is deterministic, this condition is also necessary.

When $\mathcal{A}_1$ is also allowed to read clocks from $X_2$, $\mathrm{UR}(s_1)$ is replaced by $\mathrm{UR}_{s_2}(s_1)$ in Definition 3.2. The question asks whether the criterion of Theorem 3.10 still holds under this extended definition of contextual TTS (the proof in §3 relies on $\mathrm{TTS}(\mathcal{A}_1)$ in Proposition 3.6, Proposition 3.7, Lemma 3.5, and Lemma 3.9, which is not standalone-defined when $\mathcal{A}_1$ reads $X_2$). Note that the exact symmetric reformulation of Definition 3.8 (whether $\mathcal{A}'_1 \parallel \mathcal{A}'_2$ eliminates both directions of clock reading vs. only $\mathcal{A}_2$'s reading of $X_1$) should be fixed explicitly in any proof or counterexample.

## Related Context

- Subsequent work citing *LMCS* 9(4:13) includes Herrera, Westphal, and Podelski (TACAS 2014) on quasi-equal clock reduction, André (FSFMA 2013) on dynamic clock elimination in parametric timed automata, Wang et al. (*IEEE TSE* 2015) on non-zenoness checking, and Ortiz, Amrani, and Schobbens (NFM 2017) on multi-timed bisimulation for distributed timed automata with independently evolving clocks. None of the scanned citing titles or abstracts resolve the $\mathrm{UR}_{s_2}(s_1)$ extension of Theorem 3.10.

## Result Summary (`reported` `2026-12-29T22:08:36Z` as `#401`, `written proof, internally audited`)

**NO — complete three-way resolution of the §5 p. 24 $\mathrm{UR}_{s_2}(s_1)$ extension of Theorem 3.10** in [`PROOF.md`](PROOF.md) (exact copy of repaired `notes/scout-2-proof.md`, kept verbatim after R2 audit; promoted [`verify.py`](verify.py) exit `0`; original screening baseline archived at `notes/screening-verify-scout-1.py` `7c452983…`; cross-model blind `audit-1` R1 FAIL caught `B1`–`B3` + `N1`–`N2`, repaired and **R2 PASS** in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-2` `CLEAR`):
1. **Version C (main — intended §5 p. 24 extension: repaired $\mathrm{UR}_{s'_2}$, $\mathrm{inv}_2$ ignores $X_1$, weak local-action `noRest`, one-way elimination):** **NO (FALSE)** via an 8-location/4-clock non-Zeno $\mathcal{A}_1$ and 8-location/4-clock deterministic non-Zeno $\mathcal{A}_2$ ($S = \emptyset$) + 1-periodic $\varphi$ + $Z_0$-max non-Zeno contradiction.
2. **Version A (literal Def. 3.2 + Def. 3.3, even one-way):** **NO (FALSE)** via a 3-location $\mathcal{A}_1$ and 2-location $\mathcal{A}_2$ ($\mathrm{inv}_2(q_0) = (x \le 2)$).
3. **Version B (repaired $\mathrm{UR}_{s'_2}$, $\mathrm{inv}_2$ ignores $X_1$, strong Def. 3.3 delay clause, one-way elimination, $\mathcal{A}_2$ sync guards ignore $X_1$):** **Sufficiency TRUE**; local-action necessity holds for **$\varepsilon$-free $\mathcal{A}_1$** and deterministic ($\varepsilon$-free) $\mathcal{A}_2$.

## Verification

Promoted zero-float pure-integer verifier: `.venv/bin/python -B -W error -u targets/balaguer-chatain-lmcs2013-shared-clocks-ctx/verify.py` (exit `0`, exact copy of `notes/scout-2-verify.py`, pure stdlib `['ast', 'sys']`, `435` lines, `3,596` AST nodes):

```text
AST_SELF_AUDIT=PASS nodes=3596
VERSION_C_OK cases=33 abort_alive=True
VERSION_A_OK S1_3_sz=1 prop36_viol=True lem42_sad=True
PERIODIC_PHI_OK diff_checks=35775 init_checks=25440
ALL_CHECKS_PASSED
```

## Baseline Exact Verification (Historical Screening — `notes/screening-verify-scout-1.py`)

Command:

```bash
.venv/bin/python -B -W error -u targets/balaguer-chatain-lmcs2013-shared-clocks-ctx/verify.py
```

Pure exact-integer script (imports only `ast` and `sys`; only `+`, `-`, `*`, zero floats/division/exponentiation/modulo/bitwise/shift ops) checking discrete-time (unit integer-tick) models of:
- Figure 3 (p. 7, analyzed p. 8): $\mathrm{noRestriction}_{\mathcal{A}_1}(\mathcal{A}_2)$ fails (`viol=4`), global strong timed bisimulation $\mathrm{TTS}(\mathcal{A}_1 \parallel \mathcal{A}_2) \sim \mathrm{TTS}(\mathcal{A}_1 \parallel \mathcal{A}'_2)$ holds (`g_pairs=34`), and contextual bisimulation $\mathrm{TTS}_{\mathcal{A}_1}(\mathcal{A}_2) \sim \mathrm{TTS}_{\mathcal{A}_1}(\mathcal{A}'_2)$ fails;
- Figure 5 (p. 12): $\mathrm{noRestriction}_{\mathcal{A}_1}(\mathcal{A}_2)$ fails (`viol=2`), contextual bisimulation $\mathrm{TTS}_{\mathcal{A}_1}(\mathcal{A}_2) \sim \mathrm{TTS}_{\mathcal{A}_1}(\mathcal{A}'_2)$ holds (`c_pairs=7`), and global bisimulation fails;
- Minimal symmetric toy automaton where $\mathcal{A}_1$ reads clock $y$ owned by $\mathcal{A}_2$: $\mathrm{UR}_{(q_0, 1)}(p_0, 0) \neq \mathrm{UR}_{(q_0, 2)}(p_0, 0)$, confirming directly why $\mathrm{TTS}(\mathcal{A}_1)$ cannot be defined independently of $\mathcal{A}_2$.

Verbatim stdout (exit code `0`):

```text
FIG_3_OK global_bisim=True ctx_bisim=False g_states=14 gp_states=14 g_pairs=34 viol=4
FIG_5_OK global_bisim=False ctx_bisim=True c_states=5 cp_states=5 c_pairs=7 viol=2
SYM_UR_DEP_OK card_y1=2 card_y2=2 sets_differ=True
AST_SELF_AUDIT=PASS nodes=3099
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Status:** `reported` (`#401`, `written proof, internally audited`; dense-time impossibility argument in §1.3 is pen-and-paper, `verify.py` checks finite/scaled-integer models and grid invariants).
- **Versions A/B/C scope:** Preserved verbatim above (including $\varepsilon$-free $\mathcal{A}_1$ requirement for Version B local-action necessity and §4 p. 13 sync-guard assumption).
- **Distinction:** This target covers the $\mathrm{UR}_{s_2}(s_1)$ extension of Theorem 3.10 in §5 p. 24, **not** the separate perspectives on minimizing transmitted information, finite-precision approximation, or networks of more than two automata.
- **Peer-review / formalization status:** Not external peer review and not formalized in Lean 4.
