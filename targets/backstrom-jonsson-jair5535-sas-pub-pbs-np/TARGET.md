---
slug: backstrom-jonsson-jair5535-sas-pub-pbs-np
title: "Membership of Psat(SAS+-PUB) and Psat(SAS+-PBS) in NP"
status: reported
reported_utc: 2026-12-29T20:49:00Z
outcome: proved
owner: n3-atk-9
updated: 2026-12-29T20:49:00Z
source: "C. Backstrom and P. Jonsson, Time and Space Bounds for Planning, Journal of Artificial Intelligence Research 60 (2017), 595-638, Section 4.3 (Corollary 25, pp. 615-616)"
doi: "10.1613/jair.5535"
vor_url: "https://www.jair.org/index.php/jair/article/view/11092"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/11092/26279"
vor_pdf_sha256: "032b07a431739bc7137ef43b83989a12c2536c0a778b8d7bf0c2f9081bc66f49"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2017 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.5535", "jair:11092/26279"]
tags: ["planning", "sas-plus", "complexity-theory", "np-completeness", "pspace", "diamond-oa"]
---

# Target: Are $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$ and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$ in $\mathrm{NP}$?

- **Source:** Christer Bäckström and Peter Jonsson, *Time and Space Bounds for Planning*, *Journal of Artificial Intelligence Research* **60** (2017), 595–638 (submitted `04/17`, published `11/17`; age `9.1` years as of Dec 2026), Section 4.3 (pp. 615–616 / PDF pp. 21–22).
- **PDF checked (publisher VoR):** `44` pages (exact match to printed `pp. 595–638`), `485,997` bytes, SHA-256 `032b07a431739bc7137ef43b83989a12c2536c0a778b8d7bf0c2f9081bc66f49`, zero errata/corrigenda/retractions/addenda on the landing page.

## Verbatim Problem Statement

**Corollary 25 & open question (pp. 615–616 / PDF pp. 21–22):**
> "**Corollary 25.** $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$ and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$ are $\mathrm{NP}$-hard.
>
> It still remains an open question whether these problems are also in $\mathrm{NP}$."

## Definitions (Section 2, p. 601 / PDF p. 7)

A $\mathrm{SAS}^+$ instance is a tuple $\mathbb{P} = \langle V, D, A, s_I, s_G \rangle$ of finite variables $V$, finite domain $D$, actions $a: \mathrm{pre}(a) \Rightarrow \mathrm{eff}(a)$, initial state $s_I$, and partial goal state $s_G$. $\mathrm{P}_{\mathrm{SAT}}$ asks whether a valid plan exists. The `PUBS` restrictions are:
- **P (post-unique):** For all $v \in V$ and $x \in D$, at most one $a \in A$ satisfies $\mathrm{eff}(a)[v] = x$.
- **U (unary):** For each $a \in A$, $|\mathrm{vars}(\mathrm{eff}(a))| = 1$.
- **B (binary):** $|D| = 2$.
- **S (single-valued):** For all $a, b \in A$ and $v \in V$, if $v \in \mathrm{vars}(\mathrm{pre}(a)) \cap \mathrm{vars}(\mathrm{pre}(b))$ and $v \notin \mathrm{vars}(\mathrm{eff}(a)) \cup \mathrm{vars}(\mathrm{eff}(b))$, then $\mathrm{pre}(a)[v] = \mathrm{pre}(b)[v]$.

## Screening Findings (Exact Finite Checks & Attack Angle)

1. **Exact verification of `PUB`, `PBS`, and `US`:**
   - `verify.py` verifies a `4`-variable `SAS+-PUB` instance (`6` actions, not `S`) whose shortest plan has length **`7 > 4 = |V|`** (reusing action `a0: {v1=0} => {v0=1}` twice after cycling `v1` through `0 -> 1 -> 0`), showing that even with `P+U+B`, plan lengths exceed `|V|` via action reuse.
   - `verify.py` verifies a `3`-variable `SAS+-PBS` instance (`2` actions, not `U`, shortest plan length `2`) and a `3`-variable `SAS+-US` instance (not `P`, in `P` per Bäckström & Nebel 1995).
2. **Attack angle:** To prove membership in $\mathrm{NP}$, bound the shortest plan length (or existence of a poly-size plan/macro witness) polynomially in $|V|$ for `SAS+-PUB` and `SAS+-PBS` — note that in both classes `P+B` implies $|A| \le 2|V|$ (for `PUB`) and at most $2|V|$ distinct variable-value assignments are ever achievable, yet action reuse (as in our `4`-variable length-`7` witness) can create superlinear or potentially exponential Gray-code/counter plans unless `U` or `S` kills the counter! Conversely, to prove $\mathrm{PSPACE}$-hardness (or exponential lower bound on shortest plans), build a `SAS+-PUB` or `SAS+-PBS` binary counter (for `PUB`, check whether `post-unique` permits an exponential-length plan via Gray-code flip cascades, or whether `PUB` / `PBS` reduces from `PSPACE`-complete `SAS+-PB`).

## Result Summary (`reported` `2026-12-29T20:49:00Z` as `#392`, `written proof, internally audited`)

**Both $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$ and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$ (and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PB})$ as corollary) are $\mathsf{PSPACE}$-complete** (hence neither is in $\mathsf{NP}$ unless $\mathsf{NP} = \mathsf{PSPACE}$), proved in [`PROOF.md`](PROOF.md) (exact copy of `notes/n3-atk-9-proof.md`, kept verbatim after R1 audit; promoted [`verify.py`](verify.py) exit `0`; cross-model blind R1 `PASS` by `audit-1` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-3` `CLEAR`):
- **Lemma 1:** 12-bit one-way clock ring $C_{12}$ (`WRITE/VERIFY/LOCK/UNDO` $\times$ 3 rotating layers) + `15` non-adjacent `in(R)` pure-conjunction phase guards + generalized cyclic $\mathrm{OR}_t$ verifiers ($t \ge 2$) resetting all residual internal bits `i_{m,g,s}` cleanly during `UNDO` without frozen inputs.
- **Lemma 2:** Direct 3-layer polynomial-size reduction from any space-bounded DTM ($|V| \le 12 + 16|Q| + 16S + (19|Q| + 29)S|\Gamma|$, $|A| = 2|V|$) establishing $\mathsf{PSPACE}$-completeness of $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$.
- **Lemma 3:** Self-contained dual-rail `SAS+-PUB` $\le_m^p$ `SAS+-PBS` isomorphism (`|V'| = 2|V|`, `|A'| = |A|`) preserving `P`, `B`, `S`.

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/backstrom-jonsson-jair5535-sas-pub-pbs-np/verify.py` (exit `0`, exact copy of `notes/n3-atk-9-verify.py`, imports `['ast', 'sys']`, `8,908` AST nodes):

```text
AST_SELF_AUDIT=PASS nodes=8908 imports=['ast', 'sys'] | CLOCK_SETS=15 | OR_EXH=(pairs=28,false_inits=28,plans=48) | MATCH_BFS=16/16 | CYCLIC_BFS=(cases=9,states=62160,pbs_iso=3,COPY0=None,COPY1=65,NOT3_0=65,NOT3_1=142,FZ=None) | CTR=[(1, 1610, 3220, 3220, 5, 17412), (2, 2122, 4244, 4244, 12, 55340), (3, 2634, 5268, 5268, 27, 154776)] | IMM_ACC=(steps=1,plen=2268) | PAL=(acc=(11,125781),rej=(6,79841)) | ALL_CHECKS_PASSED
```

*(Original screening baseline verifier preserved at [`notes/screening-verify-scout-3.py`](notes/screening-verify-scout-3.py); stdout below.)*

## Verification Baseline

Command:
```text
.venv/bin/python -B -W error -u targets/backstrom-jonsson-jair5535-sas-pub-pbs-np/notes/screening-verify-scout-3.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=1134 imports=['ast', 'sys'] | PUB_OK=(True,True,False) PUB_VARS=4 PUB_LEN=7 | PBS_OK=(True,False,True) PBS_LEN=2 | US_OK=(False,True,True) | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T20:49:00Z` as `#392`, `outcome: proved`, `written proof, internally audited`): proves $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$, $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$, and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PB})$ are $\mathsf{PSPACE}$-complete (hence not in $\mathsf{NP}$ unless $\mathsf{NP} = \mathsf{PSPACE}$).
- Cosmetic nit `N1` (`run_epoch` final `clr_c_9`) is recorded in `AUDIT.md` (`PROOF.md` and `verify.py` kept verbatim).
- Original screening baseline verifier preserved at `notes/screening-verify-scout-3.py`.
- Not external peer review and not formalized in Lean 4.
