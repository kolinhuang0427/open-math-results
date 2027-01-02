---
title: "Decidability of query preservation for copying top-down data tree transducers"
source: "Kazuki Miyahara, Kenji Hashimoto, Hiroyuki Seki, Node Query Preservation for Deterministic Linear Top-Down Tree Transducers, TTATT 2013, EPTCS 134, pp. 27-37; arXiv:1311.5572v1"
status: reported
owner: scout-1
updated: "2027-01-02T03:15:35Z"
identifiers: ["doi:10.4204/EPTCS.134.4", "arXiv:1311.5572"]
doi: "10.4204/EPTCS.134.4"
arxiv: "1311.5572v1"
journal_ref: "EPTCS 134, 2013, pp. 27-37"
vor_url: "https://doi.org/10.4204/EPTCS.134.4"
vor_pdf_url: "https://arxiv.org/pdf/1311.5572"
vor_pdf_bytes: 332615
vor_pdf_sha256: "b77e543b02e4ce169554f5df25f8194d4c2f09f86e5c7d9e5154a1b684c7be40"
arxiv_src_bytes: 136384
arxiv_src_sha256: "05de716a17252b1baf00d946434827246a188f96eeab28ebef743b5ca5e246a1"
license: "CC-BY (Creative Commons Attribution License, verified PDF p. 1)"
published: "2013-11-21"
area: "Tree transducers / XML query preservation / decidability"
problem_type: "YES/NO decidability"
---

# Node Query Preservation for Deterministic Linear Top-Down Tree Transducers
## Target Question

Are the weak and strong run-based $n$-ary node query preservation problems decidable for top-down data tree transformation models that allow a copy operation (non-linear transducers)?

**Source location:** Section 5 ("Conclusion", subsection "Future Work"), EPTCS 134, p. 36 (VoR PDF p. 10)

### Verbatim Quote

```latex
Our model of tree transformations does not allow copying of elements on trees.
Copying elements is one of the fundamental operations for XML, so it would be important
to know whether the query preservation problems are decidable or not
for a transformation model having a copy operation.
```

### Context / Definitions

For deterministic linear top-down data tree transducers ($\mathrm{DLT}^V$) and run-based $n$-ary queries ($n$-RQ), the paper proves weak query preservation is coNP-complete (PTIME for fixed $n$) and strong query preservation is in 2-EXPTIME. Non-linear rules duplicate subtrees along with their data values, breaking direct inverse-regularity constructions.

## Resolution Summary (Weak Query Preservation Only)

- **Scope:** For every fixed integer $n \ge 1$, the **weak run-based $n$-ary node query preservation problem** is **undecidable** for deterministic copying top-down data tree transducers ($\mathrm{DT}^V$), even at copying height $1$ with no regular look-ahead, no nondeterminism, and value copying only at the root and dummy leaves (allowing value-erasing and subtree-deleting rules as in the source model). **Strong** run-based query preservation and proper-output-only $\mathrm{DT}^V$ transducers remain open.
- **Artifacts:** [PROOF.md](PROOF.md) and pure-integer verifier [verify.py](verify.py) (SHA-256 prefix `a85bf0cc`, `627` lines, `23140` B, `5010` AST nodes, `0` `//` ops, `RC=0`).
