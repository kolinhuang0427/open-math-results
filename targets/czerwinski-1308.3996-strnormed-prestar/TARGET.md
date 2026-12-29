---
id: czerwinski-1308.3996-strnormed-prestar
title: "Effective computability of the backward reachability set of a regular set for strongly normed MPDAs"
source: "Czerwiński, Hofman, and Lasota, LMCS 9(3:13):1-29 (2013), arXiv:1308.3996, §9 Bullet 5, VoR p. 28 (doi:10.2168/LMCS-9(3:13)2013)"
origin_year: 2013
status: reported
reported_utc: "2026-12-29T02:33:48Z"
owner: scout-3
updated: 2026-12-28T08:03:00Z
identifiers:
  arxiv: "1308.3996"
  doi: "10.2168/LMCS-9(3:13)2013"
tags:
  - "multi-pushdown automata"
  - "strongly normed"
  - "backward reachability"
  - "effectivity"
  - "well-quasi-order"
---

# `czerwinski-1308.3996-strnormed-prestar` — Effective Backward Reachability Set for Strongly Normed MPDAs

## Primary Source & Open Question

- **Source:** W. Czerwiński, P. Hofman, and S. Lasota, *"Reachability Problem for Weak Multi-Pushdown Automata"*, *Logical Methods in Computer Science* **9**(3:13):1–29, 2013 (`arXiv:1308.3996`, `doi:10.2168/LMCS-9(3:13)2013`, published Sep. 11, 2013, pure diamond-OA journal, VoR `https://lmcs.episciences.org/857/pdf`; **13.3 years old**).
- **Exact open question (§9 Conclusions, Bullet 5, `main.tex:2104–2105`, VoR p. 28):**
  > "Finally, we do not know whether the construction of backward reachability set of a regular set for strongly normed MPDAs, even in the weak case, could be performed effectively."
- **Relationship to `czerwinski-1308.3996-weak-2stack-np` (`IIS-C-6604`):** That published result settled **Bullet 3** ($2$-stack `NP`-completeness for weak strongly normed MPDAs). This target settles **Bullet 5** in full generality (for **all** strongly normed MPDAs, both weak and unrestricted control states).

## Result Summary (`status: candidate`)

- **Theorem 1 (Effective backward reachability set):** There is an algorithm that, given **any** strongly normed MPDA $\mathcal{A}$ (weak or unrestricted finite control-state set $Q$, any finite number of stacks $k \ge 1$) and any regular set $L$ of configurations (represented by tuples of NFAs and accepting tuple sets per state), **effectively computes** a regular representation (explicit finite union of products of regular word languages, equivalently tuples of NFAs and accepting tuple sets) of $\mathrm{Pre}^*_{\mathcal{A}}(L) = \{c \mid c \leadsto_{\mathcal{A}} L\}$.
- **Key idea (self-contained, 4 steps):**
  1. Convert each $L_q$ to its finite product transition-monoid morphism $h_q : \Sigma_1^* \times \dots \times \Sigma_k^* \to M_q$, $L_q = h_q^{-1}(N_q)$, decomposing $B_{p,q} = \{p\} \times \bigcup_{m \cdot n \in N_q} F_{p,q,m} \cdot h_q^{-1}(n)$ (where $F_{p,q,m}$ is the set of stack tuples with a **fully active** path from $p$ to $\{q\} \times h_q^{-1}(m)$).
  2. Partition each $F_{p,q,m}$ by the set $I \subseteq \{1,\dots,k\}$ of nonempty stacks and their bottom letters $b = (b_i)_{i \in I}$; prove (handling empty stacks cleanly) that $U_{p,q,m,I,b} \subseteq (\prod_{i \in I} \Sigma_i^*, \sqsubseteq_H)$ is upward-closed under the componentwise Higman subword order.
  3. Build the **hatted MPDA** $\mathcal{A}'$ (stack alphabets $\Sigma_j \cup \widehat{\Sigma}_j$, rules popping $X$ or $\hat{X}$ and pushing hatted $\hat{\alpha}_j$), proving that $\mathcal{A}'$ remains **strongly normed** (and weak if $\mathcal{A}$ is weak) and that $(p, x) \leadsto_{\mathcal{A}'} (q, \hat{y}) \iff (p, x) \leadsto_{\mathcal{A}} (q, y)$ via a **fully active** path.
  4. Apply a generalized Valk–Jantzen loop with the explicit regular complement $C_I(M) = (\prod_{i \in I} \Sigma_i^*) \setminus \uparrow M$ (built from $(\ell+1)$-state subword-avoiding DFAs $\mathcal{D}_v$) and the non-circular `reg ❀ reg` decidability procedure of CHL13 Theorem `thm:decid_mpda` (proved self-containedly via coordinate-wise reachable-pair separator checking) to compute the exact finite basis $M$ of $U_{p,q,m,I,b}$ in finitely many steps (by Higman's + Dickson's Lemmas). Reconstruct $\mathrm{Pre}^*_{\mathcal{A}}(L)$ as an explicit finite union of products of regular word languages.
- **Corollary 1 (Weak case):** For weak strongly normed MPDAs, the reachability oracle calls in Step 4 can be answered by the `NP` procedure of CHL13 Theorem `thm:np1` without separator enumeration.

**Explicit scope & caveats:**
- Strong normedness is assumed as a promise on the input MPDA (matching CHL13's formulation of Bullet 5 and Theorem `thm:decid_mpda`).
- This theorem proves **effective computability (decidability)** — no elementary or primitive-recursive complexity bound is claimed (separator enumeration is used in the general unrestricted case).
- Not claimed for non-strongly-normed MPDAs or relaxed regular sets (where CHL13 Example `example_backward_set` proves non-regularity).
- Finite `verify.py` checks corroborate the construction and do not substitute for the general proof; not externally peer-reviewed; not Lean 4 formalized.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-28T08:00:39Z` – `2026-12-28T08:01:23Z`
- **Local repo (`targets/`):** `czerwinski-1308.3996-weak-2stack-np` (`reported`, `IIS-C-6604`, Bullet 3 only).
- **`tools/novelty_grep.py`:** `0` hits for Bullet 5 (only `IIS-C-6203` Bansal–Demri context-bounded MPDS).
- **`tools/isitsolved_watch.py query --no-fail`:** only `IIS-C-6604` (Bullet 3 self-claim).
- **Live `tools/arxiv_fetch.py` (`--no-cache`):**
  - `all:"strongly normed" AND all:"multi-pushdown"` → `0`.
  - `all:"backward reachability" AND all:"multi-pushdown"` → `2` (first: `1510.03278v1`, ordered tree-pushdown systems — distinct model; second truncated at line 30 — note for Gate 2 to view entry 2!).
  - `all:"1308.3996"` → `0`.
- **Crossref (`10.2168/lmcs-9(3:13)2013`):** `CR_CITES=2`, `update-to=None`.
- **Semantic Scholar (`DOI:10.2168/LMCS-9(3:13)2013`):** `13` citations (2012–2018), all titles checked — none claim effective backward reachability for strongly normed MPDAs. (`ARXIV:1308.3996` returned `0`.)
- **HAL:** `0`. **Zenodo:** `0`.
- **`search_web`:** 4 queries covering `"backward reachability" "strongly normed" "multi-pushdown"`, `"weak multi-pushdown automata" "backward reachability set"`, `"Valk-Jantzen"`, and `"Czerwiński" "Hofman" "Lasota" 2014..2026` — no solution found.
- **Residuals disclosed for Gate 2:** `OCv2` returned empty/non-JSON, `DataCite` timed out (15s), `GH` returned `total_count=None`, `OA` daily `429`; also verify entry 2 of `arxiv_fetch.py "backward reachability" AND "multi-pushdown"` and post-2013 citing papers in full text (esp. `Android Stack Machine`, `Reachability Analysis of First-order Definable Pushdown Systems`).

## Files

- [`PROOF.md`](PROOF.md) — Complete self-contained proof of Theorem 1 (and Lemmas 1–4 + Corollary 1).
- [`verify.py`](verify.py) — Zero-float pure-stdlib AST-audited end-to-end implementation & verifier.
