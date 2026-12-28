---
slug: cohn-li-liu-renz-jair4513-c8-hh-jsp
title: "Tractability of JSP(C8, H x H) Under Weak RCC8 and Strong RCC8'"
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-28T06:23:41Z"
source: "A. G. Cohn, S. Li, W. Liu, & J. Renz, Reasoning about Topological and Cardinal Direction Relations Between 2-Dimensional Spatial Objects, Journal of Artificial Intelligence Research 51 (2014), 493-532, Section 4 (p. 514) and Section 5 (p. 516)"
doi: "10.1613/jair.4513"
vor_url: "https://www.jair.org/index.php/jair/article/view/10914"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10914/26023"
vor_pdf_sha256: "404c2b2595f0e23969f3e8cbeba6fc5c1f55648f98a1578f4cde6297bdc051ba"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2014 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.4513", "jair:10914/26023"]
tags: ["complexity-theory", "csp", "spatial-reasoning", "rcc8", "rectangle-algebra", "tractability", "diamond-oa"]
---

# Target: Tractability of $\mathrm{JSP}(\mathcal{C}_8, \mathcal{H} \times \mathcal{H})$ Under Weak $\mathrm{RCC8}$ and Strong $\mathrm{RCC8}'$

- **Source:** Anthony G. Cohn, Sanjiang Li, Weiming Liu, and Jochen Renz, *Reasoning about Topological and Cardinal Direction Relations Between 2-Dimensional Spatial Objects*, *Journal of Artificial Intelligence Research* **51** (2014), 493–532 (submitted `07/14`, published `10/14`; age `12.2` years as of Dec 2026), §4 (p. 514 / PDF p. 22, after Theorem 29) and §5 (p. 516 / PDF p. 24, after Theorem 34), with weak vs. strong definitions and Lemma 2 in §2 (p. 500 / PDF p. 8).
- **PDF checked (publisher VoR):** `40` pages (exact match to printed `pp. 493–532`), `1,880,661` bytes, SHA-256 `404c2b2595f0e23969f3e8cbeba6fc5c1f55648f98a1578f4cde6297bdc051ba`, zero errata/corrigenda/retractions on the publisher landing page. *(Prior-art check additionally verified the White Rose Published-Version OA copy, `41` pp. = cover + pp. `493–532`, `1,941,982` B, SHA-256 `fb3c6041b143fc9010a6188db3115e4f1f2165e0df4934d59e91f3a1afac12a4`, PDF p. 493 `© 2014 AI Access Foundation. All rights reserved.`, used when `www.jair.org` transiently failed with `curl (7)`.)*
- **Prior-art receipt:** [notes/novelty-g2-watch-4.md](notes/novelty-g2-watch-4.md) (`G2_PASS`, `42/42` Semantic Scholar citations, `41/41` OpenCitations v2 citations, `8` disjoint non-self OA PDFs / `364` pp. scanned, `0` resolutions).

## Verbatim Problem Statement

**§4, after Theorem 29** (weak connectedness `RCC8`, p. 514 / PDF p. 22):
> "The property in the proof of the above theorem does not hold for $\mathcal{C}_8$. It remains open if $\mathbf{JSP}(\mathcal{C}_8, \mathcal{H} \times \mathcal{H})$ is tractable (though this is not very important for practical purposes since either $\widehat{\mathcal{H}}_8$ or $\mathcal{Q}_8$ can be used to backtrack over to find a solution if required)."

**§5, after Theorem 34** (strong connectedness `RCC8'`, p. 516 / PDF p. 24):
> "Again, it remains open whether the above result holds for networks over $\mathcal{C}_8$ in $\mathrm{RCC8}'$, even though in this case $RA(\{\mathbf{NTPP}, \mathbf{EQ}\}) = RA(\mathbf{TPP})$ is a relation in $\mathcal{H} \times \mathcal{H}$."

Here $\widehat{\mathcal{H}}_8, \mathcal{Q}_8, \mathcal{C}_8$ are Renz's (1999) three maximal tractable subclasses of $\mathrm{RCC8}$, and $\mathcal{H}$ is the unique maximal tractable subclass of Allen's Interval Algebra (`IA`). Theorems 29 and 34 prove $\mathbf{JSP}(\widehat{\mathcal{H}}_8, \mathcal{H} \times \mathcal{H})$ and $\mathbf{JSP}(\mathcal{Q}_8, \mathcal{H} \times \mathcal{H})$ are both in $\mathrm{P}$ under weak and strong connectedness respectively, using the $O(n^4)$ `BC-CONSISTENCY` algorithm (Algorithm 1, p. 512).

## Screening Findings (Exact Obstruction Isolated)

1. **Weak vs. strong closure failure for $\mathcal{C}_8$:** By Lemma 2 (p. 500), among relations omitting $\{\mathbf{DC}, \mathbf{EC}, \mathbf{PO}\}$, $\mathcal{C}_8$ extends $\widehat{\mathcal{H}}_8$ by $\{\mathbf{NTPP}, \mathbf{EQ}\}$ and $\{\mathbf{NTPP}^\sim, \mathbf{EQ}\}$. Under weak `RCC8`, $RA(\{\mathbf{NTPP}, \mathbf{EQ}\}) = \{(\mathrm{d}, \mathrm{d}), (\mathrm{eq}, \mathrm{eq})\}$ is **not** a Cartesian product over $\{\mathrm{s}, \mathrm{d}, \mathrm{f}, \mathrm{eq}\}$ (since $(\mathrm{d}, \mathrm{eq})$ realizes $\mathbf{TPP}$, not $\mathbf{NTPP}$ or $\mathbf{EQ}$), so `BC-CONSISTENCY` can escape $\mathcal{H} \times \mathcal{H}$ when updating via rule (17)–(19).
2. **Strong `RCC8'` obstruction:** Under strong `RCC8'`, a region touching its bounding box only at $0$-dimensional points (such as the diamond inscribed in a square verified in `verify.py`) satisfies $\mathbf{NTPP}$ with $\mathrm{MBR}$ relation $(\mathrm{eq}, \mathrm{eq})$, so $RA(\{\mathbf{NTPP}, \mathbf{EQ}\}) = RA(\mathbf{TPP}) \in \mathcal{H} \times \mathcal{H}$. However, Theorem 33's canonical-scenario argument requires $RCC8(D)$ and $T \setminus \{\mathbf{DC}\}$ to keep the network inside a subclass where `BC-CONSISTENCY` implies a separable consistent scenario — and the proof of Theorem 29/33 does not extend directly to $\mathcal{C}_8$ (where $\{\mathbf{NTPP}, \mathbf{EQ}\}$ forces coupled `EQ`/`NTPP` refinement across chains of constraints, potentially either staying in $\mathrm{P}$ via a modified scenario-selection rule or encoding `3SAT` / `NAE-3SAT`).
3. **Sharp decision question:** For both weak `RCC8` and strong `RCC8'`, is $\mathbf{JSP}(\mathcal{C}_8, \mathcal{H} \times \mathcal{H})$ in $\mathrm{P}$ or $\mathrm{NP}$-complete?

## Resolution Summary (`PROOF.md`)

A complete, self-contained proof is presented in [PROOF.md](PROOF.md) establishing that **$\mathbf{JSP}(\mathcal{C}_8, \mathcal{H} \times \mathcal{H}) \in \mathrm{P}$ under both weak $\mathrm{RCC8}$ and strong $\mathrm{RCC8}'$**:

1. **Strong $\mathrm{RCC8}'$ (§5, p. 516) — $O(n^3)$ time (`Theorem A`):** Every non-empty $R \in \mathcal{C}_8$ with $\mathbf{DC} \notin R$, $\mathbf{EC} \in R$, and $|R| \ge 2$ satisfies $\mathbf{PO} \in R$ (Renz, 1999, *IJCAI-99*, pp. 451–452), so $\mathrm{base}_{\mathcal{C}_8}(R) = \{\mathbf{PO}\}$. Queue-based bipath-consistency plus an explicit $\mathbf{EC}$ $0$-meet exclusion rule (handling the fact that $\mathrm{RA}'(\mathbf{EC}) = B_{\neg\mathrm{bb}}^2 \setminus \{\mathrm{m}, \mathrm{mi}\}^2$ omits $0$-meet pairs) yields a fixed point whose `base_{C_8}` refinement and Corollary 5 `point` scenario are bi-closed and hence consistent by Theorem 32 (p. 515).
2. **Weak $\mathrm{RCC8}$ (§4, p. 514) — $O(n^6)$ time (`Theorem B`):** Coupling weak bipath-consistency with a self-contained `ORD-HORN-SAT` SCC solver encoding all `867` non-empty $\mathcal{H}$ relations plus the $4$-clause cyclic Horn implication (equivalently $8$ bidirectional Horn clauses) $x_i^- = x_j^- \to x_i^+ = x_j^+ \to y_i^- = y_j^- \to y_i^+ = y_j^+ \to x_i^- = x_j^-$ for $\{\mathbf{NTPP}, \mathbf{EQ}\}$ / $\{\mathbf{NTPP}^\sim, \mathbf{EQ}\}$, propagating all SCC-entailed endpoint equalities, and applying an exact SCC-bucket conflict-point rule yields a non-degenerate rectangle assignment $z^*$ and `base_{C_8}` scenario satisfying bi-closeness and condition (15), hence consistent by Theorem 22 (p. 510; with an explicit `EQ`-quotient remark).

## Verification Output

Command (exit code `0`):
```text
.venv/bin/python -B -W error -u targets/cohn-li-liu-renz-jair4513-c8-hh-jsp/verify.py
```

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=9834 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | R_COUNTS=(N:72,NP8:76,P8:180,H8:148,C8:158,Q8:160) | H_COUNT=867 H_CNF_EXACT=867 SIG_PAIRS=3025 | NONPROD_WEAK=[['EQ', 'NTPP'], ['EQ', 'NTPPi']] NONPROD_STRONG_NON_M=0 | DIAMOND_MIDS=4 LEMMA2_INNER=(Q8:1,H8:3,C8:4) | GADGETS=10/10_PASS | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Covers $\mathbf{JSP}(\mathcal{C}_8, \mathcal{H} \times \mathcal{H})$ under both weak $\mathrm{RCC8}$ ($O(n^6)$) and strong $\mathrm{RCC8}'$ ($O(n^3)$). Does **not** claim any new result for $\mathcal{Q}_8$ (already settled in Theorems 29 & 34), non-$\mathcal{H} \times \mathcal{H}$ subclasses of $\mathrm{RA}$, $\mathrm{CDC}$/$\mathrm{OIM}$ combinations (§6), or optimizing the $O(n^6)$ weak-$\mathrm{RCC8}$ exponent.
- [verify.py](verify.py) is strictly deterministic, pure-integer, and AST-audited (`imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`; zero `random`, floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops).
- **Disclaimer:** Nothing in this file or in [PROOF.md](PROOF.md) has been externally peer-reviewed or formalized in Lean 4.
