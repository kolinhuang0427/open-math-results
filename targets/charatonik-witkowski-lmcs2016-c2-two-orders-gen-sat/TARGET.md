---
slug: "charatonik-witkowski-lmcs2016-c2-two-orders-gen-sat"
title: "Finite Satisfiability of C2 with Two Linear Orders (At Most One Binary Predicate) and General Satisfiability with Linear Orders"
source: "Witold Charatonik and Piotr Witkowski, 'Two-Variable Logic with Counting and a Linear Order', Logical Methods in Computer Science 12(2:8), 2016, pp. 1–31 (submitted Nov 2, 2015, published Jun 23, 2016; 0 errata), Section 7 p. 29"
doi: "10.2168/LMCS-12(2:8)2016"
identifiers: ["doi:10.2168/LMCS-12(2:8)2016", "arXiv:1604.06038", "lmcs:1640"]
vor_url: "https://lmcs.episciences.org/1640"
vor_pdf_url: "https://lmcs.episciences.org/1640/pdf"
vor_pdf_sha256: "8f256fb155e52ec79c97458f40755767c6a1f06d46bb30acce721115a43a5dd6"
license: "CC BY-ND 2.0"
status: reported
reported_utc: 2026-12-29T17:32:00Z
outcome: proved
owner: scout-5
updated: "2026-12-29T17:32:00Z"
---

# Finite Satisfiability of $\mathsf{C}^2(*, 0, \{<_1, <_2\})$ and $\mathsf{C}^2(*, 1, \{<_1, <_2\})$ and General Satisfiability with Linear Orders

> **Result (`reported` `2026-12-29T17:32:00Z` as `#381`, `written proof, internally audited`):** **Finite satisfiability of $\mathsf{C}^2(*, 1, \{<_1, <_2\})$ (directed binary $s$, already using only $\exists^{\le 1}$) is UNDECIDABLE**, proved in [`PROOF.md`](PROOF.md) via an exact orientation-packing bijection from Manuel (*MFCS 2010* Thm. 4) and verified by [`verify_c2_one_binary.py`](verify_c2_one_binary.py) (`exit 0`, blind Pro R1 `AUDIT.md` PASS by `audit-2`, G2 `watch-3`, G3 `watch-1`). **What remains open:** $\mathsf{C}^2(*, 0, \{<_1, <_2\})$, symmetric-only binary $s$, and general (possibly infinite) satisfiability are explicitly **NOT** claimed. Not externally peer-reviewed and not formalized in Lean 4. *(Original screening note preserved below.)*

> **Disclaimer:** Screened open problem entry with exact pure-integer verification of finite structural properties (non-FMP infinity axiom on finite linear orders and pairs of linear orders) only; **no decidability, undecidability, or complexity resolution is claimed**, not externally peer-reviewed, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Witold Charatonik and Piotr Witkowski, *"Two-Variable Logic with Counting and a Linear Order"*, *Logical Methods in Computer Science* **12**(2:8), 2016, pp. 1–31 (`submitted Nov. 2, 2015, published Jun. 23, 2016`, **10.5 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://lmcs.episciences.org/1640`](https://lmcs.episciences.org/1640) (`0` errata; PDF p. 31 states `CC BY-ND 2.0`), PDF [`https://lmcs.episciences.org/1640/pdf`](https://lmcs.episciences.org/1640/pdf) (`613,667` bytes, `31` pages matching published `pp. 1–31`, SHA-256 `8f256fb155e52ec79c97458f40755767c6a1f06d46bb30acce721115a43a5dd6`).
- **Preprint record:** `arXiv:1604.06038`.

## Open Question (Verbatim)

In the notation of §2 (p. 3), $\mathsf{C}^2(\#u, \#b, I)$ denotes the two-variable fragment of first-order logic with counting quantifiers over signatures containing $\#u$ unary predicates, $\#b$ uninterpreted binary predicates (with $*$ denoting unboundedly many), and distinguished interpreted binary predicates $I$ (not counted in $\#b$). Over finite structures, the paper proves:
- finite satisfiability of $\mathsf{C}^2(*, 0, \{<, +1\})$ is `NExpTime`-complete;
- finite satisfiability of $\mathsf{C}^2(*, *, \{<\})$ is `VAS`-complete (inter-reducible with VASS reachability under elementary reductions);
- finite satisfiability of $\mathsf{C}^2(*, 2, \{<_1, <_2\})$ is undecidable.

From Section 7 (*Conclusion*), p. 29:

> *"There are still some unsolved cases, including $\mathsf{C}^2(*, 0, \{<_1, <_2\})$ and $\mathsf{C}^2(*, 1, \{<_1, <_2\})$. There are lots of open problems in the area. One of them is general satisfiability. None of the logics considered here has the finite model property. Our techniques rely on finiteness of the underlying structure, so they cannot be directly applied to general satisfiability on possibly infinite structures."*

## Why This Matters & Exact Obstruction

- For $\mathsf{FO}^2$ without counting, two linear orders with no extra binary predicates are decidable (Schwentick–Zeume), whereas adding counting quantifiers in $\mathsf{C}^2(*, 0, \{<_1, <_2\})$ and $\mathsf{C}^2(*, 1, \{<_1, <_2\})$ sits directly on the boundary between `VAS`-equivalent / decidable logics and the undecidable $\mathsf{C}^2(*, 2, \{<_1, <_2\})$ fragment.
- Because linear orders immediately express infinity axioms (e.g., $\forall x \exists y\, (x < y)$), none of these fragments enjoy the finite model property; finite-structure encodings into Petri nets / multicounter automata do not directly transfer to general (possibly infinite) satisfiability.

## Verification

Command: `.venv/bin/python -B -W error -u targets/charatonik-witkowski-lmcs2016-c2-two-orders-gen-sat/verify.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer `+`, `-`, `*` arithmetic, zero floats/div/mod/pow/shifts/bitwise ops). Verifies:
1. Exact failure of $\forall x \exists y\, (x < y)$ on every finite linear order $\{0, \dots, n - 1\}$ for $n = 1, \dots, 12$ (demonstrating lack of FMP).
2. Exact permutation counts $n!$ of pairs of linear orders $(<_1, <_2)$ on $\{0, \dots, n - 1\}$ for $n = 1, \dots, 5$ and exact counts of maximal chains / inversion-free pairs.

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T17:32:00Z` as `#381`, `outcome: proved`, `written proof, internally audited`): **finite satisfiability of $\mathsf{C}^2(*, 1, \{<_1, <_2\})$** is proved **undecidable** in `PROOF.md` (verified by `verify_c2_one_binary.py`, `exit 0`; `audit-2` R1 `PASS`, G2 `watch-3`, G3 `watch-1`).
- $\mathsf{C}^2(*, 0, \{<_1, <_2\})$, symmetric-only binary $s$, and general (possibly infinite) satisfiability remain **open** and are not claimed.
- Legacy baseline `verify.py` checks only small finite linear-order facts illustrating non-FMP and pairs of linear orders.
- Not externally peer-reviewed and not formalized in Lean 4.
