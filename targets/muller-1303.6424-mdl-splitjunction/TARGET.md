---
source: Julian-Steffen Müller and Heribert Vollmer, "Model Checking for Modal Dependence Logic: An Approach Through Post's Lattice", WoLLIC 2013 (LNCS 8071) / arXiv:1303.6424v1 (`mdlpost.tex` L828–831)
status: reported
owner: scout-12
updated: 2026-12-02T13:45:00Z
identifiers: arXiv:1303.6424v1 | doi:10.1007/978-3-642-39992-3_21 | WoLLIC 2013
---

# Müller–Vollmer (2013): Complexity of Modal Dependence Logic Model Checking with Splitjunction ($\CloneN$ and $\CloneL$)

## Verbatim Statement (`arXiv:1303.6424v1`, `mdlpost.tex` L828–831)

> "What we did not address here is formulas that besides the arbitrary sets of Boolean connectives also involve dependence connectives, e.g., splitjunction, intuitionistic implication, linear implication, etc. While partial results, at least for the first two mentioned connectives, are known, a full classification is still missing. For the case of splitjunction combined with the diamond modality it is known that the classification shown in Figure~\ref{diamond} is still valid expect for the $\CloneN$ case. In this case no result is known. The classification of splitjucntion combined with the $\lAll$ modality misses the cases $\CloneL$ and $\CloneN$."

*(Note: in `mdlpost.tex` macros L87–91, `\lAll` renders $\Box$ and `\lSJ` renders the team-splitting disjunction $\otimes$, called splitjunction.)*

## Resolution Scope

We **completely settle** the second missing classification (`splitjunction` $\otimes$ with $\Box$):
1. **$\MDLMC(\CloneN, \{\Box, \lDep, \otimes\})$ is $\mathbf{P}^{\mathbf{NP}[1]}$-complete** (`Theorem 1`), matching the $\otimes$-free $\mathrm{P}^{\mathrm{NP}[1]}$-completeness of $\CloneN$ with $\Diamond$ via a 4-state structural closure collapse (`T0`, `T1`, `DC1`, `UC0`) and a one-pass $\NPTIME$ verifier `CheckDC`.
2. **$\MDLMC(\CloneL, \{\Box, \lDep, \otimes\})$ is $\mathbf{PSPACE}$-complete** across all five affine clones $[B \cup \{0, 1\}] = \CloneL$ (`Theorem 2`), proved via an $O(n+m)$-size reduction from $\QBF$ using the exact linear/splitjunction algebraic identities $D \sqcap U \equiv U \oplus (U \otimes (D \oplus \mathbf{1}))$ and $D_1 \sqcap D_2 \equiv \lNeg((\lNeg D_1) \otimes (\lNeg D_2)) \oplus D_1 \oplus D_2$ (with exact $\mathbf{0}$ synthesis for non-1-preserving $\CloneL, \CloneL_0, \CloneL_3$, and a trailing-$\forall$-clause-selector reduction using $\oplus_0, \lNeg_0$ and non-empty teams for 1-preserving $\CloneL_1, \CloneL_2$).

For the remaining $\Diamond$ open case ($\MDLMC(\CloneN, \{\Diamond, \lDep, \otimes\})$), we also prove **$\mathbf{\Theta}_2^p$-hardness** ($\mathbf{P}^{\mathbf{NP}[O(\log n)]}$-hardness, `Theorem 3`) and membership in $\mathbf{PSPACE}$, showing that adding $\otimes$ to $(\CloneN, \{\Diamond, \lDep\})$ pushes complexity strictly above $\mathbf{P}^{\mathbf{NP}[1]}$ (unless $\mathbf{P}^{\mathbf{NP}[1]} = \mathbf{\Theta}_2^p$) and breaks downward/upward closure (`non-(co)convex` witnesses on 3-world structures), while leaving the gap between $\mathbf{\Theta}_2^p$ and $\mathbf{PSPACE}$ explicitly open.

## Gate 1 Novelty Receipt

See [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/muller-1303.6424-mdl-splitjunction/notes/lit-check.md): checked repo `targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py` (`0` hits), all `3` OpenCitations citers of `doi:10.1007/978-3-642-39992-3_21`, all `20` OpenCitations citers of `eblo12` (`doi:10.1007/978-3-642-27660-6_19`), `arXiv:2603.05055` (*Modal Fragments*, 2026), `arXiv:2611.21287v1`, and Müller's 2014 dissertation. **OPEN** prior to this resolution (`2026-12-01`).

## Verification & Audit Receipts

- **Verification scripts:**
  - `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/muller-1303.6424-mdl-splitjunction/verify.py` (`1,027` lines) -> `exit 0`, Suites `0–4` + `2b` (`ALL VERIFICATION SUITES PASS`).
  - `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/muller-1303.6424-mdl-splitjunction/notes/indep_check_check-3.py` (`668` lines) -> `exit 0`, Suites `1–3` (`INDEP_CHECK_3_MULLER_1303_6424_PASS (226 ms)`).
- **Audits:**
  - Prior-art & exact-model audit (`notes/watch-3-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-3` (`notes/check-check-3.md`), and blind Pro Gate 3 Pass-2 audit (`notes/audit-attack-3.md`, `PASS`, `0` blockers; pre-promotion typo fix `#2422` verified) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
