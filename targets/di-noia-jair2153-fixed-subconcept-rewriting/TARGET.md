---
slug: di-noia-jair2153-fixed-subconcept-rewriting
title: "Fixed-Subconcept Minimal Rewriting for Subsumption-Maximal Concept Abduction"
status: reported
reported_utc: 2026-12-29T18:32:00Z
outcome: proved
owner: scout-2
updated: 2026-12-29T18:32:00Z
source: "T. Di Noia, E. Di Sciascio, & F. M. Donini, Semantic Matchmaking as Non-Monotonic Reasoning: A Description Logic Approach, Journal of Artificial Intelligence Research 29 (2007), 269-307, Section 5, Remark 1 (p. 283)"
doi: "10.1613/jair.2153"
vor_url: "https://www.jair.org/index.php/jair/article/view/10504"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10504/25165"
vor_pdf_sha256: "07ed684ad3980d23974be1f7ad89a74c354fe0f1e4c63ca2335ead05740159b8"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2007 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.2153", "jair:10504/25165"]
tags: ["description-logics", "concept-abduction", "concept-rewriting", "knowledge-representation", "diamond-oa"]
---

# Target: Fixed-Subconcept Minimal Rewriting for $\sqsubseteq_{\mathcal{T}}$-Maximal Concept Abduction (Di Noia, Di Sciascio, & Donini, *JAIR* 2007)

- **Source:** Tommaso Di Noia, Eugenio Di Sciascio, and Francesco M. Donini, *Semantic Matchmaking as Non-Monotonic Reasoning: A Description Logic Approach*, *Journal of Artificial Intelligence Research* **29** (2007), 269–307 (submitted `8/06`, published `7/07`; age `19.4` years as of Dec 2026), **§5, Remark 1 (p. 283 / PDF p. 15)** *(corrected from initial §3.1 screening label)*.
- **PDF checked (publisher VoR):** `39` pages (exact match to printed `pp. 269–307`), `358,865` bytes, SHA-256 `07ed684ad3980d23974be1f7ad89a74c354fe0f1e4c63ca2335ead05740159b8`, zero errata/corrigenda/retractions on the publisher landing page.

## Verbatim Problem Statement

**§5 Remark 1** (p. 283 / PDF p. 15):
> "Regarding $\sqsubseteq_{\mathcal{T}}$-maximality the answer is more indirect. In fact, present rewriting techniques do not keep a subconcept fixed in the rewriting process. So consider a CAP in which $D = A_1$, $C = A_2$, and $\mathcal{T} = \{B \equiv A_1 \sqcap A_2\}$. The only equivalent minimal rewriting of $C \sqcap D$ is then $B$, in which a solution cannot be identified since $B$ cannot be separated into a concept $C$—the original one—and a concept $H$ that is a solution of the CAP. It is open whether future extensions of rewriting might keep a concept fixed, and cope with this problem."

## Screening Findings

1. **Proposition 2 (p. 283) verified:** For $D = A_1 \sqcap A_2 \sqcap A_3$, $C = A_1$, $\mathcal{T} = \{B \sqsubseteq A_2 \sqcap A_3\}$, across all $10$ propositional models of $\mathcal{T}$ and all $10$ atomic/pairwise-conjunctive candidates, exactly $5$ are valid CAP solutions; $B$ is the unique length-$1$ ($\le$-minimal) solution while $A_2 \sqcap A_3$ strictly subsumes all other conjunctive solutions ($\sqsubseteq_{\mathcal{T}}$-maximal).
2. **Remark 1 (p. 283) verified:** For $D = A_1$, $C = A_2$, $\mathcal{T} = \{B \equiv A_1 \sqcap A_2\}$, across all $4$ propositional models of $\mathcal{T}$, $B$ is the unique length-$1$ concept equivalent to $C \sqcap D$ modulo $\mathcal{T}$, erasing the syntactic separation $C \sqcap H$ even though $H = A_1$ is a valid CAP solution.
3. **Status (`screened`):** Formulating and analyzing a general fixed-subconcept rewriting calculus for $\mathcal{ALN}$ (or richer DLs) that preserves $C$ and yields $\sqsubseteq_{\mathcal{T}}$-maximal concept-abduction solutions remains open.

## Result Summary (`reported` `2026-12-29T18:32:00Z` as `#383`, `written proof, internally audited`)

Complete dichotomy resolving Remark 1 (§5 p. 283, $\mathrm{Rew}_C(D,\mathcal{T}) = \{H : C \sqcap H \equiv_{\mathcal{T}} C \sqcap D\}$) in [`PROOF.md`](PROOF.md) (verified by [`verify.py`](verify.py) exit `0`, blind Pro R1 + R2 delta `PASS` by `audit-2` in [`AUDIT.md`](AUDIT.md), disjoint G2 `watch-4` `CLEAR`, disjoint G3 `watch-3` `CLEAR`):
- **(A)** Length-minimal $\mathrm{Rew}^\le_C$ fails $\sqsubseteq_{\mathcal{T}}$-maximality even in $\mathcal{AL}_0$ + 1 definition ($\{B\} \cap \{A_2 \sqcap A_3\} = \emptyset$; Rem. 1 yields $\{A_1, B\}$ vs $\{A_1\}$), succeeding iff definition-free $\mathcal{AL}_0$.
- **(B)** Universal soundness $\mathrm{Rew}^\sqsubseteq_C \subseteq \mathrm{SOL}_\sqsubseteq$ (all DLs/TBoxes) + nonempty/finite in $\mathcal{ALN}$ + simple $\mathcal{T}$.
- **(C)** $\mathrm{Rew}^\sqsubseteq_C = \mathrm{SOL}_\sqsubseteq$ in $\mathcal{AL}_0$ + simple $\mathcal{T}$, strictly incomplete in $\mathcal{AL}_0$ + GCI ($\{A_1\} \subsetneq \{A_1, A_2\}$) and $\mathcal{AL}/\mathcal{ALN}$ with $\mathcal{T} = \emptyset$ ($\{\forall R.A_2\} \subsetneq \{\forall R.A_2, \forall R.\neg A_1\}$; `findIrred` also non-max on $\forall R.A_1, \forall R.\bot$).
- **(D)** Exact recursive `Anti`/`RewMax`/`SolMax` bases for $\mathcal{ALN}$ + acyclic definitional $\mathcal{T}$ (including the repaired Branch 2 vacuating $\forall R.G$ clause and alive-path non-vacuating characterization).

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/di-noia-jair2153-fixed-subconcept-rewriting/verify.py` (exit `0`, exact copy of `notes/scout-2-verify.py`, imports `['ast', 'sys']`, zero floats/div/mod/pow/shifts/bitwise ops):
```text
DINOIA_JAIR2153_VERIFY PASS | nodes=7724 imports=['ast', 'sys'] | al0_checks=221 aln_checks=1013
```
*(Original screening baseline preserved at [`notes/screening-verify-scout-3.py`](notes/screening-verify-scout-3.py); details below.)*

## Verification Baseline

Command:
```text
.venv/bin/python -B -W error -u targets/di-noia-jair2153-fixed-subconcept-rewriting/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=1287 imports=['ast', 'sys'] | PROP2_MODELS=10 PROP2_SOLS=5 | REM1_MODELS=4 REM1_MIN_REWRITE=['B'] | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T18:32:00Z` as `#383`, `outcome: proved`, `written proof, internally audited`): Parts (A)–(D) resolve Remark 1 (§5 p. 283) completely, with Part (D) covering $\mathcal{ALN}$ + acyclic definitional $\mathcal{T}$ (atomic negation on primitive names).
- Original screening baseline verifier preserved at `notes/screening-verify-scout-3.py`.
- Not externally peer-reviewed and not formalized in Lean 4.
