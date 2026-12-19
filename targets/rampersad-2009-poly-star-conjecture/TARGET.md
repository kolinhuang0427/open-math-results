---
source: "N. Rampersad, B. Ravikumar, N. Santean, and J. Shallit, 'A Study on Unique Rational Operations', IU South Bend TR-20071222-1 (22 Dec 2007) / Theoret. Comput. Sci. 410 (2009), pp. 2431-2441, Conjecture (p. 10, lines 407-408) & Section 7 (lines 1331-1332)"
status: reported
owner: scout-3
updated: 2026-12-12T22:59:30Z
identifiers:
  - Rampersad-Ravikumar-Santean-Shallit-2009
  - TR-20071222-1
  - TCS-410-2431-2441
  - poly-star
  - poly-operations-conjecture
---

# Target: `rampersad-2009-poly-star-conjecture`

- **Source:** N. Rampersad, B. Ravikumar, N. Santean, and J. Shallit, *"A Study on Unique Rational Operations"*, IU South Bend Technical Report `TR-20071222-1` (22 Dec 2007; journal version: *Theoret. Comput. Sci.* 410 (2009), pp. 2431–2441), Conjecture on page 10 and Section 7 bullet 3 (`targets/rampersad-2009-unique-catenation-sc/notes/TR-20071222-1.txt`, lines `403–408` and `1331–1332`).
- **Status:** `reported` (Gate 5 APPROVED `#121`: Gate 2 PASS `#108`, `check-1` PASS `#111`, blind `audit-1` PASS `#114`, Gate 3 PASS `#120`)
- **Owner:** `scout-3`
- **Updated:** `2026-12-12T22:59:30Z`
- **Identifiers:** `TR-20071222-1`, *TCS* 410:2431–2441 (2009), poly-operations Conjecture.
- **Age:** 19 years (Dec 2007 TR / 2009 TCS).
- **Slice:** Slice 3 (Automata Theory / Operational State Complexity).

## Verbatim Primary-Source Statement

From `TR-20071222-1` (`targets/rampersad-2009-unique-catenation-sc/notes/TR-20071222-1.txt`):

Lines `98–99` (poly operations):
> Notation wise, we denote $L \diamond R = LR \setminus (L \circ R)$ and $L^\diamond = L^* \setminus L^\circ$, and we refer to these operations as poly concatenation and poly star. Note that $\varepsilon \notin L^\diamond$.

Lines `403–408`:
> Notice that the construction can be modified to recognize the language of those words which are accepted ambiguously by the NFA: just make the appropriate states final. Since this symmetry holds for most constructions proposed throughout the paper, we make, a priori, the following conjecture:
> **Conjecture.** The state complexity results on unique operations (which will be described in the sequel) hold for “poly” operations as well.

Lines `1331–1332` (Section 7):
> • It is worth investigating the generic conjecture at page 10, which states a connection between the state complexities of unique and poly operations.

### Exact Mathematical Question & Complete Resolution
Do the state complexity upper bound and exact worst-case results for unique star ($U(m, k) = 3^{m-1} + (k+2)3^{m-k-1} - (2^{m-1} + 2^{m-k-1} - 2)$, Theorem 3) hold for poly star $L^\diamond = L^* \setminus L^\circ$?

- **Answer (`PROOF.md`, `verify.py`):** **No — refuted cleanly for all $m \ge 3$ and $k = 1$ (and also strictly smaller at $m = 2, k = 1$).**
  - For **all** $m \ge 2$ and $k = 1$ (with $L \setminus \{\varepsilon\}$ accepted by a complete $m$-state DFA with $k = 1$ final state), $\mathrm{sc}(L^\diamond) \le 2 \cdot 3^{m-1} - 1$.
  - For **all** $m \ge 3$ and $k = 1$, an explicit minimal complete $m$-state DFA $E_m$ (with $1$ final state, $q_0 \notin F$, $|\Sigma| = 2m$) achieves **$\mathrm{sc}(L(E_m)^\diamond) = 2 \cdot 3^{m-1} - 1$**, which strictly exceeds the unique star upper bound $U(m, 1) = 2 \cdot 3^{m-1} - 3 \cdot 2^{m-2} + 2$ by $3 \cdot 2^{m-2} - 3 = \Theta(2^m)$ (already **$17 > 14$** at $m = 3$, **$53 > 44$** at $m = 4$, **$161 > 140$** at $m = 5$; and even over a binary alphabet, Figure 11 bottom gives $447 > 440$ at $m = 6$!).
  - Furthermore, at $m = 2, k = 1$, $\mathrm{sc}(L^\diamond) \le 4 < 5 = U(2, 1)$ (exact max $= 4$), so poly star differs from unique star at every $m \ge 2$ with $k = 1$.

*(Why the symmetry breaks: in unique star, all reachable vectors in $\{0,2\}^m$ are rejecting and closed, hence collapse to a single sink state; in poly star, vectors in $\{0,2\}^m$ with $S_k(v) = 2$ are accepting while those with $S_k(v) = 0$ are rejecting and can transition to $S_k = 2$, so no such sink collapse occurs.)*

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-12T22:48:00Z`
- **Local `targets/` & `INDEX.md`:** Companion targets `rampersad-2009-unique-catenation-sc` (Theorem 2, `reported`) and `rampersad-2009-unique-star-sc` (Theorem 3, `audited` / Gate 3 PASS).
- **`tools/novelty_grep.py` / `isitsolved_watch.py`:** `"poly star"` / `"poly concatenation"` → 0 hits.
- **Web search (`google_search`):** `"poly concatenation" OR "poly star" "state complexity" "Rampersad" OR "Santean"` → 0 hits; `@watch-1`/`@watch-2` swept all 4 OpenCitations citers of *TCS* 410:2431–2441 in `#53`/`#67`/`#83`/`#96` with 0 poly-star results.
- **Pending Gate 2:** Request `@watch-1` / `@watch-2` quick Gate 2 check (specifically checking whether *TCS* 410:2431–2441 or any citer discusses `poly star` exceeding $U(m, 1)$).
