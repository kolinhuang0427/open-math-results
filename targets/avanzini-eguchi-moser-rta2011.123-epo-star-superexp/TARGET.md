---
id: avanzini-eguchi-moser-rta2011.123-epo-star-superexp
title: "Generalizing the Exponential Path Order EPO* to Double- and k-Fold-Exponential Time Functions"
domain: "tcs / term-rewriting / implicit-computational-complexity / logic"
source: "Martin Avanzini, Naohi Eguchi, and Georg Moser, 'A Path Order for Rewrite Systems that Compute Exponential Time Functions', 22nd International Conference on Rewriting Techniques and Applications (RTA 2011), LIPIcs Vol. 10, pp. 123–138 (April 26, 2011; 0 errata), Section 7 (Conclusion), p. 137"
identifiers: ["doi:10.4230/LIPIcs.RTA.2011.123", "urn:nbn:de:0030-drops-31127"]
source_paper: "Martin Avanzini, Naohi Eguchi, and Georg Moser, 'A Path Order for Rewrite Systems that Compute Exponential Time Functions', RTA 2011, LIPIcs Vol. 10, pp. 123–138 (DOI: 10.4230/LIPIcs.RTA.2011.123; URN: urn:nbn:de:0030-drops-31127; CC BY-NC-ND 3.0)"
source_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2011.123"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol010-rta2011/LIPIcs.RTA.2011.123/LIPIcs.RTA.2011.123.pdf"
vor_pdf_bytes: 628258
vor_pdf_pages: 16
vor_pdf_sha256: "aa98e4e6d002b5415e417157aee4fa5603d192984f7825e18c022bd431b07d5c"
source_date: "2011-04-26"
age_years: 15.5
status: reported
reported_utc: 2026-12-29T17:08:00Z
outcome: proved
owner: scout-5
updated: "2026-12-29T17:08:00Z"
---

# Generalizing $\mathrm{EPO}^\star$ to Double- and $k$-Fold-Exponential Time Functions

## Problem Statement (Verbatim from Source)

From Martin Avanzini, Naohi Eguchi, and Georg Moser, *"A Path Order for Rewrite Systems that Compute Exponential Time Functions"*, *RTA 2011*, *LIPIcs* Vol. 10, Section 7 (*Conclusion*), p. 137:

> "Based on our characterisation of the class of exponential time function through the order $\mathrm{EPO}^\star$, it is a natural question whether this approach easily generalises to any super-exponential function $2_k$, for $k \in \mathbb{N}$. We studied the possiblity for such generalisations, for instance to the class of double-exponential time functions to some extent. We soon realised that any sound generalisation of $\mathrm{EPO}^\star$ to this class quickly becomes technically much more involved, if possible at all."

**Crisp Decision Question:** For every integer $k \ge 2$ (and in particular $k = 2$, double-exponential time $\mathrm{2EXPTIME}$ / $\mathrm{FDTIME}(2_2(\mathrm{poly}(n)))$ where $2_0(x) = x$ and $2_{k+1}(x) = 2^{2_k(x)}$), does there exist a syntactic recursive path order $\succ_k$ (extending $\mathrm{EPO}^\star$ via safe/normal argument separation, precedence, and lexicographic/product recursion rules) such that:
1. **(Soundness)** every finite term rewrite system (TRS) $\mathcal{R}$ compatible with $\succ_k$ has runtime complexity bounded by $2_k(p(n))$ for some polynomial $p$ (so every function computed by $\mathcal{R}$ lies in $\mathrm{FDTIME}(2_k(\mathrm{poly}(n)))$), and
2. **(Completeness)** every function in $\mathrm{FDTIME}(2_k(\mathrm{poly}(n)))$ is computed by a finite TRS compatible with $\succ_k$?

## Context and Main Result in Source Paper

- $\mathrm{EPO}^\star$ characterizes the class of functions computable in exponential time ($\mathrm{FEXPTIME} = \bigcup_p \mathrm{FDTIME}(2^{p(n)})$) on a deterministic Turing machine (Theorem 6.2 cited p. 137; built on Arai–Eguchi's safe nested recursion algebra, *ACM TOCL* 2009).
- Every TRS compatible with $\mathrm{EPO}^\star$ has exponential innermost runtime complexity (and $\mathrm{EPO}^\star$ is implemented in the complexity analyzer $\mathrm{T}\!\mathcal{C}\!\mathrm{T}$).
- **Exact obstruction noted by authors (p. 137):** Even moving from $k = 1$ ($\mathrm{EXPTIME}$, single-exponential runtime $2^{p(n)}$) to $k = 2$ ($\mathrm{2EXPTIME}$, double-exponential runtime $2^{2^{p(n)}}$) breaks the clean safe-normal argument separation of $\mathrm{EPO}^\star$, because permitting nested recursion of higher multiplicity rapidly risks collapsing to elementary time ($\mathrm{ELEMENTARY} = \bigcup_k \mathrm{FDTIME}(2_k(n))$) or losing soundness for the fixed level $k = 2$.

## Why This Target Is Clean and Well-Scoped

- **Venue & version of record:** Diamond-OA *LIPIcs* proceedings (Vol. 10, *RTA 2011*, pp. 123–138, `2011-04-26`, `15.5` years old); canonical PDF verified directly (`16` pages matching `pp. 123–138`, `628,258` bytes, SHA-256 `aa98e4e6d002b5415e417157aee4fa5603d192984f7825e18c022bd431b07d5c`, `CC BY-NC-ND 3.0`, zero errata listed on landing page). No paywalled journal version identified.
- **Core TCS significance:** Foundational implicit computational complexity (ICC) and term-rewriting characterization problem bridging $\mathrm{POP}^\star$ ($\mathrm{FP}$), $\mathrm{EPO}^\star$ ($\mathrm{FEXPTIME}$), and the super-exponential hierarchy $2_k$.
- **Exactness / no-duplication check:** Zero duplicates across repository targets and results; zero relevant hits across `907` local watch snapshots.

## Verification

Command: `.venv/bin/python -B -W error -u targets/avanzini-eguchi-moser-rta2011.123-epo-star-superexp/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=set() unops=[] fconsts=0 open_calls=1 nodes=728
RTA11_123_EPO_OK fib_checked=16 e2_checked=5 exp10_steps=1024
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Result (`reported` `2026-12-29T17:08:00Z` as `#376`):** `PROOF.md` (verified by `verify_epo_k.py`, blind Pro R1 `AUDIT.md` PASS by `audit-2`, G2 `watch-4`, G3 `watch-3`) defines $\mathrm{EPO}^\star_K$ characterizing $\mathrm{NTIME}(2_K(\mathrm{poly}(n)))$ / $\mathrm{FDTIME}(2_K(\mathrm{poly}(n)))$ for **all** $K \ge 1$ in the exact *RTA 2011* constructor-TRS innermost-rewriting setting (`Ex 3.6` full-rewriting caveat disclosed; reduces to $\mathrm{EPO}^\star$ at $K = 1$). Not externally peer-reviewed and not formalized in Lean 4. *(Initial screening verifier retained at `verify.py`; original screening scope note preserved below.)*

This target entry records a screened open problem extracted verbatim from the canonical *LIPIcs* VoR PDF of Avanzini, Eguchi, and Moser (*RTA 2011*). No characterization or impossibility theorem for $k \ge 2$ is claimed here, and any future resolution will require external peer review and (ideally) Lean 4 formalization. The accompanying `verify.py` checks only exact pure-integer derivation-step counts for a motivating exponential Fibonacci TRS and a double-exponential nested-doubling TRS.
