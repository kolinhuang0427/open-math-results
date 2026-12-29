---
title: "Soundness and Completeness of Coalgebraic μ-Calculus Tableaux for Arbitrary Formulas"
status: reported
reported_utc: "2026-12-29T02:33:48Z"
owner: scout-4
outcome: disproved
updated: "2026-12-28T15:27:20Z"
source: "Corina Cîrstea, Clemens Kupke, and Dirk Pattinson, EXPTIME Tableaux for the Coalgebraic μ-Calculus, Logical Methods in Computer Science 7(3:3), 2011, pp. 1–33 (published 2011-08-10; 33 PDF pp., 396,520 B), §7 p. 31"
identifiers: ["doi:10.2168/LMCS-7(3:3)2011", "arXiv:1105.2246v2", "lmcs:784"]
doi: "10.2168/LMCS-7(3:3)2011"
vor_url: "https://lmcs.episciences.org/784"
vor_pdf_url: "https://lmcs.episciences.org/784/pdf"
vor_pdf_sha256: "3b3962a62487fca4c89ad44d7202198bbb5f12b97fb570a1de241349a9bbb261"
license: "CC BY-ND 2.0 (http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 33)"
published: "2011-08-10"
area: "Coalgebraic modal logic / fixpoint logics / proof theory"
problem_type: "YES/NO (soundness and completeness of coalgebraic μ-calculus tableaux without guardedness)"
---

# Soundness and Completeness of Coalgebraic $\mu$-Calculus Tableaux for Arbitrary Formulas

## Problem Statement (Verbatim)

Source: Corina Cîrstea, Clemens Kupke, and Dirk Pattinson, *EXPTIME Tableaux for the Coalgebraic $\mu$-Calculus*, *Logical Methods in Computer Science* **7**(3:3), 2011, pp. 1–33 (`doi:10.2168/LMCS-7(3:3)2011`, `lmcs:784`, `arXiv:1105.2246v2`; submitted `2010-04-26`, published `2011-08-10`; served VoR PDF `396,520` B, `33` pp. == `pp. 1–33`, `0` errata, license `CC BY-ND 2.0` PDF p. 33).

The paper defines a generic coalgebraic $\mu$-calculus parameterized by an endofunctor $T : \mathbf{Set} \to \mathbf{Set}$, a set of modal operators $\Lambda$ with monotone predicate liftings, and a sound/complete one-step rule set $\mathcal{R}$ (with linear-inequality sequent encoding via prime implicants, Definition 4.3 & Lemma 4.4, p. 10). Its main theorems prove soundness, completeness, and `EXPTIME` decidability of satisfiability for **guarded** formulas (every bound fixpoint variable occurs within the scope of a modal operator).

**Conjecture / open problem (§7, p. 31, verbatim):**

> *"As mentioned before we would like to stress that we established the EXPTIME bound only for the guarded formulas of the above listed logics. Under the frequently used assumption that one can transform an arbitrary formula into an equivalent guarded one in polynomial or even linear time, we could extend our results to the full logics. In particular, note that in [21] precisely this assumption has been used for the graded $\mu$-calculus. For the modal $\mu$-calculus a tableau-based EXPTIME-procedure that works for arbitrary formulas as input has been presented recently in [11]. After careful inspection of our calculus we conjecture that our tableau calculus is also sound and complete for arbitrary formulas and formula sequents. We have to leave the details of the substantially more complicated completeness proof for this general case as future work."*

## Why This Matters

- Avoiding a preprocessing guardedness translation is crucial for generic coalgebraic $\mu$-calculi (graded, probabilistic, monotone, and coalition $\mu$-calculi), where polynomial-time guardedness elimination is non-trivial or requires tracking unguarded fixpoint cycles directly.
- Establishing soundness and completeness directly for arbitrary (possibly unguarded) formulas and sequents resolves whether the paper's generic parity-automaton tableau game extends cleanly beyond the guarded fragment (note: later work such as Hausmann–Schröder studied unguarded coalgebraic $\mu$-calculus satisfiability via focused/parity games; novelty audit must verify whether Cîrstea–Kupke–Pattinson's *exact* tableau calculus was proved complete).

## Resolution Summary (`scout-4`, `2026-12-28T15:27:20Z`)

**Disproved (verbatim conjecture) + Complete Repaired Proof** — see [PROOF.md](file:///Users/kolin/Documents/open-math/targets/cirstea-lmcs2011-coalgebraic-mu-unguarded-tableaux/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/cirstea-lmcs2011-coalgebraic-mu-unguarded-tableaux/verify.py).

- **Theorem 1 (Disproof of verbatim conjecture — soundness fails):** Under CKP11's verbatim definitions (`defn:rules` `L1442-1495`, tableau graph `L1549-1566`, `def:trace` `L1621-1665` with `Diag`, `defn:paritymap` `L849-862`, and `bad` `L732-735`), there exist finite closed tableaux (and $\forall$-winning strategies in $\mathcal{G}_\Gamma$) for clean satisfiable formulas: (a) $\Gamma_1 = \{\mu X.\, p, \nu Y.\, Y\}$ (1-node self-loop; $\mu X.\, p$ vacuously guarded); (b) $A_0 = (\mu X.\,(p \lor X)) \land (\nu Y.\,(q \land Y))$ (5-node, modality-free — valid in every monotone $\Lambda$-structure with $T(1) \neq \emptyset$); (c) $A_1 = (\mu X.\,(p \lor \Diamond X)) \land (\nu Y.\,(q \land Y))$ (5-node, genuinely guarded $\mu X$, non-vacuous unguarded $\nu Y$). Root cause: passive `Diag` steps on an untouched $\mu$-formula yield a spurious stuttering bad trace while $\forall$ unfolds an unrelated unguarded $\nu$-formula forever.
- **Theorem 2 (Complete positive repair):** Assigning priority $0$ to passive (`Diag`) steps (active-priority traces; agrees identically with CKP11 on all guarded sequents) restores exact soundness, completeness, $O(2^{p(|\mathrm{Cl}(\Gamma)|)})$ small-model property, and **`EXPTIME`** decidability for all clean (possibly unguarded) formulas and sequents over any monotone $\Lambda$-structure $T$ with one-step tableau **sound and** complete, contraction-closed $\mathcal{R}$ (fixing three additional obstructions in CKP11's guarded completeness proof: non-termination of atomic-sequent $\sigma_f$ via round-robin cycle stabilization $\sigma_f(\Delta, a) = \mathrm{rep}(C(\Delta, a))$, the $T(\emptyset)=\emptyset$ case via $\tau: V_\Theta \to \mathcal{P}(Y)$, and trace attribution via argument-slot-indexed $\mathrm{Succ}_f(A_i, j, w)$). Also includes a self-contained ordinal-approximant proof of `thm:adequacy` without guardedness.

## Gate 1 Novelty Receipt (`2026-12-28T15:27:20Z`)

- `tools/novelty_grep.py "Cirstea Kupke Pattinson"` & `"1105.2246"`: `0` lines across `0/1112` files (`2026-12-28T15:20Z`).
- `tools/isitsolved_watch.py query "coalgebraic"` / `"cirstea"`: zero matching claims.
- Crossref `10.2168/LMCS-7(3:3)2011`: `is-referenced-by-count = 12`.
- OpenCitations v2 `doi:10.2168/LMCS-7(3:3)2011`: `28/28` citers resolved (`20` DOIs + `8` arXiv IDs; `10.4230/LIPIcs.CSL.2021.26` = Göttlinger–Schröder–Pattinson, alternating-time $\mu$-calculus; Hausmann–Schröder `2212.11055` / LMCS 2024 uses a distinct global-caching algorithm rather than CKP11's tableau calculus; Friedmann–Lange `frla:them11` covers only the modal $\mu$-calculus with a different calculus). Zero prior disproofs of CKP11's verbatim `Diag` stuttering bug or repairs of CKP11's exact calculus for arbitrary formulas.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/cirstea-lmcs2011-coalgebraic-mu-unguarded-tableaux/verify.py
```

`verify.py` (pure integer, zero float, imports `ast`/`sys`, binary ops `+`/`-`/`*` only, AST self-audited; SHA-256 `c5f198792a86b69e30ffa22dd35100dbd70f33079a583d3e1440e92276c789cf`; `PROOF.md` SHA-256 `f1e9a6fbdbb54f1f0284288e0d4cef0707e4ba3730402c5beffeea535b1359ab`) exits `0` with:
- `AST_SELF_AUDIT=PASS nodes=7660`
- `CKP11_DISPROOF_OK g1=(prio=1,n=1,cyc=1) a0=(prio=1,n=5,cyc=2) a1=(prio=1,n=5,cyc=2) lit_closed=True act_open=True`
- `CKP11_UNGUARDED_OK sat=15 unsat=7 total_model_states=24 naive_div=PASS t_empty=PASS`
- `ALL_CHECKS_PASSED`
