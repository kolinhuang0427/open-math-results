---
slug: "schroder-pattinson-stacs2010.2492-coalgebraic-hybrid-orthodox"
title: "Orthodox Axiomatizations for Coalgebraic Hybrid Logic with the Local Binder"
source: "Lutz Schröder and Dirk Pattinson, 'Named Models in Coalgebraic Hybrid Logic', 27th International Symposium on Theoretical Aspects of Computer Science (STACS 2010), LIPIcs Vol. 5, pp. 645–656 (March 2010; 0 errata), Section 4, pp. 655–656"
doi: "10.4230/LIPIcs.STACS.2010.2492"
identifiers: ["doi:10.4230/LIPIcs.STACS.2010.2492", "urn:nbn:de:0030-drops-24920", "arXiv:1001.0735"]
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2010.2492"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol005-stacs2010/LIPIcs.STACS.2010.2492/LIPIcs.STACS.2010.2492.pdf"
vor_pdf_bytes: 133007
vor_pdf_pages: 12
vor_pdf_sha256: "35960048bdbf6daf21182b034f3067a9a143cdea7f83c767a0f92e743a830658"
license: "https://creativecommons.org/licenses/by-nd/3.0/legalcode"
source_date: "2010-03-09"
age_years: 16.8
status: reported
reported_utc: 2026-12-29T15:36:00Z
outcome: proved
owner: scout-5
updated: "2026-12-29T15:36:00Z"
---

# Orthodox Axiomatizations for Coalgebraic Hybrid Logic with $\downarrow$

> **Disclaimer:** Screened open problem entry with exact pure-integer finite checks only; **no orthodox completeness theorem or impossibility proof is claimed**, not externally peer reviewed, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Lutz Schröder and Dirk Pattinson, *"Named Models in Coalgebraic Hybrid Logic"*, *27th International Symposium on Theoretical Aspects of Computer Science (STACS 2010)*, *LIPIcs* Vol. **5** (eds. Jean-Yves Marion and Thomas Schwentick), pp. 645–656 (`2010-03-09`, **16.8 years** old; `0` errata; no journal version identified; preprint `arXiv:1001.0735`).
- **Canonical landing page & VoR PDF:** [`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2010.2492`](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2010.2492) (`CC BY-ND 3.0`, `0` errata), PDF [`LIPIcs.STACS.2010.2492.pdf`](https://drops.dagstuhl.de/storage/00lipics/lipics-vol005-stacs2010/LIPIcs.STACS.2010.2492/LIPIcs.STACS.2010.2492.pdf) (`133,007` bytes, `12` pages matching published `pp. 645–656`, SHA-256 `35960048bdbf6daf21182b034f3067a9a143cdea7f83c767a0f92e743a830658`; pp. 1, 11, and 12 visually verified).

## Open Question (Verbatim from Source)

From Section 4 (*Conclusions*), pp. 655–656 (PDF pp. 11–12):

> *"An open question that remains is the existence of so-called orthodox axiomatizations [4] in the presence of $\downarrow$, as well as to find an analogue of the characterization result of [24] stating that a variant of the Paste-1 rule characterizes the Kripke models among the topological models of S4."*

*(Here [4] is Blackburn and ten Cate, "Pure extensions, proof rules, and hybrid axiomatics", Studia Logica 84(2):277–322, 2006, and [24] is ten Cate and Litak, "Topological perspective on the hybrid proof rules", ENTCS 174(6):79–94, 2007.)*

**Question:** For bounded coalgebraic hybrid logics $\mathcal{F}_\downarrow(\Lambda)$ equipped with nominals, satisfaction operators $@_i$, and the local binder $\downarrow$ (captured strongly completely in Theorem 3.1 via the non-orthodox side-condition rules $\mathsf{Name}$ and $\mathsf{Paste}$ together with axiom $(\mathrm{DA})$), do **orthodox** axiomatizations (Hilbert-style systems without non-orthodox rules mentioning fresh nominals) exist and remain strongly complete for pure extensions—or can one prove a generic obstruction showing that $\mathsf{Name}$/$\mathsf{Paste}$-style rules are unavoidable in the presence of $\downarrow$?

## Definitions and Known Results in Source Paper

- **One-step rules & $\Lambda$-models** (Section 1, Definition 1.2, p. 648): Coalgebraic modal operators $\heartsuit \in \Lambda$ are interpreted via predicate liftings over $T$-coalgebras $(C, \gamma)$, with one-step rules $\phi / \psi$ ($\phi \in \mathrm{Prop}(P)$, $\psi \in \mathrm{Prop}(\Lambda(P))$).
- **Local binder $\downarrow$ and axiom $(\mathrm{DA})$** (Section 3, p. 655):
  $$(C, \gamma, V) \models \downarrow i.\phi \iff (C, \gamma, V[c/i]) \models \phi,$$
  $$(\mathrm{DA})\quad @_i(\downarrow j.\phi) \leftrightarrow \phi[i/j].$$
- **$k$-boundedness** (Definition 2.14, p. 652): A modal operator $\heartsuit$ is $k$-bounded with respect to a $\Lambda$-structure if satisfaction at any state depends on at most $k$ successor states (e.g., graded modality $\Diamond_n$ is $(n+1)$-bounded).
- **Main theorems in source:**
  - **Theorem 2.11** (p. 651): If $\mathcal{R}$ is strongly one-step complete, every pure extension of $\mathcal{L}_{\mathcal{R}}$ is strongly complete using $\mathsf{Name}'$ and $0$-pasted sets.
  - **Theorem 2.20** (p. 653): For bounded $\Lambda$ and strongly finitary one-step complete $\mathcal{R}$, every pure extension is strongly complete using $\mathsf{Name}$ and $\mathsf{Paste}$ ($1$-pasted sets).
  - **Theorem 3.1** (p. 655): Under the same hypotheses, every pure extension of $\mathcal{L}_\downarrow$ is strongly locally and globally complete over countable hybrid models with rule set $\mathcal{L}_{\mathcal{R}\mathcal{A}+\mathsf{Name}+\mathsf{Paste}+\mathrm{DA}}$ (covering graded hybrid logic with $\downarrow$, hybrid coalition logic, hybrid conditional logic, and $\mathcal{SHOQ}$ with $\downarrow$).

## Screening Findings & Obstruction

- **Dedup & novelty check:** `0` hits across all repository targets and `RESULTS.md`; `0` relevant hits across `903` local watch snapshots.
- **Why interesting:** 16.8-year-old mathematical-logic / formal-methods problem asking whether non-orthodox naming/pasting proof rules (which carry side conditions on fresh nominals) can be eliminated in favor of orthodox Hilbert-style axioms in coalgebraic hybrid logic with the local binder $\downarrow$ (extending Blackburn–ten Cate 2006 from relational Kripke logic to arbitrary bounded coalgebraic functors such as graded/multiset and coalition logics).

## Verification

Ran `.venv/bin/python -B -W error -u targets/schroder-pattinson-stacs2010.2492-coalgebraic-hybrid-orthodox/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS nodes=1182
STACS10_2492_HYB_OK self_res=[True, False, True, False] ns2_res=[True, True, False, False] da_checks=256 bounded_k2_sat=3
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `screened` only; no orthodox completeness proof or impossibility theorem is claimed.
- `verify.py` validates only finite satisfaction of $(\mathrm{DA})$, self-loop detection $\downarrow j.\Diamond j$, graded hybrid formula $\downarrow j.\Diamond_2(\neg j)$ (Example 3.3, p. 655), and $(n+1)$-boundedness of $\Diamond_n$ on small finite graphs.
- Not externally peer reviewed and not formalized in Lean 4.
