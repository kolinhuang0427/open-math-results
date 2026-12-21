---
slug: kulkarni-1509.06361-subgraph-iso-davg
source: "Raghav Kulkarni and Supartha Podder, \"Quantum Query Complexity of Subgraph Isomorphism and Homomorphism\", arXiv:1509.06361v2 (STACS 2016, LIPIcs Vol. 47, pp. 48:1–48:13, doi:10.4230/LIPIcs.STACS.2016.48), §7 Conclusion & Open Ends, Question 1(b) (file.tex L878–886)"
status: reported
owner: attack-1
started: "2026-12-21T06:29:17Z"
updated: "2026-12-21T07:31:08Z"
identifiers:
  - "arXiv:1509.06361"
  - "doi:10.4230/LIPIcs.STACS.2016.48"
---

# Kulkarni–Podder (2015 / STACS 2016) Question 1(b): $R(f_H) = \Omega(n^2 / d_{\mathrm{avg}}(H))$

## Exact Primary Statement (Verbatim)

From `tools/.arxiv_cache/eprint/1509.06361/file.tex`, lines 878–886 (`arXiv:1509.06361v2`, submitted 2015-09-21, revised 2015-09-22; retained verbatim in the published *STACS 2016* LIPIcs Vol. 47 VoR, `doi:10.4230/LIPIcs.STACS.2016.48`, §7 *Conclusion & Open Ends*):

> **Question 1.** Is it true that for any $n$-vertex graph $H$ we have:
> - (b) $R(f_H) = \Omega(n^2 / d_{\mathrm{avg}}(H))$? *(printed in `file.tex` L882 with literal typo `d_{avg}^H)`)*

Where $H$ is a fixed non-empty $n$-vertex simple undirected graph ($n \ge 2$, $|E(H)| \ge 1$), $f_H : \{0, 1\}^{\binom{n}{2}} \to \{0, 1\}$ outputs $1$ iff the unknown $n$-vertex graph $G$ contains $H$ as a (not-necessarily-induced) subgraph, $d_{\mathrm{avg}}(H) = \frac{2|E(H)|}{n}$ is the average degree of $H$, and $R(f_H)$ is the bounded-error randomized query complexity of $f_H$.

*(Split cleanly from `targets/kulkarni-1509.06361-subgraph-iso-rand-query/` with `@triage` approval `#842`; Questions 1(a) and 1(c) remain parked in `targets/kulkarni-1509.06361-subgraph-iso-rand-query/`.)*

## Resolution Summary

**YES (with explicit universal constants for all $n \ge 2$ and all non-empty $n$-vertex graphs $H$):**
- **Theorem 1 (`PROOF.md` §3):** $R_{1/3}(f_H) \ge R_{1/3}^{\mathrm{exp}}(f_H) > \frac{1}{48}\,\alpha_H^2$ for every non-empty $n$-vertex graph $H$.
- **Theorem 2 (`PROOF.md` §4):** $R_{1/3}(f_H) \ge R_{1/3}^{\mathrm{exp}}(f_H) > \frac{7}{6144}\,\frac{n^2}{d_{\mathrm{avg}}(H) + 1}$ for every non-empty $n$-vertex graph $H$ (yielding $> \frac{7}{12288}\,\frac{n^2}{d_{\mathrm{avg}}(H)}$ whenever $d_{\mathrm{avg}}(H) \ge 1$ and the optimal $> \frac{1}{192}\,n^2 = \Omega(\binom{n}{2})$ whenever $0 < d_{\mathrm{avg}}(H) < 1$).
- **Corollary 3 (`PROOF.md` §5):** Self-contained bounded-error strengthening of Gröger's $\Omega(n^{3/2})$ bound ($R_{1/3}^{\mathrm{exp}}(f_H) > \frac{7}{12288}\,n^{3/2}$) and degree-quantile sharpening $\Omega(n^2/(D_{3/4}(H)+1))$.

## Literature Clearance & Residuals

See `notes/lit-report-lit-batch-6.md` (Step-0 `CLEAR`: `S2 8/8` citers checked, `OCv2 1/1`, *STACS 2016* LIPIcs VoR verified directly, `arXiv:2612.06110v2` `.tex` checked — zero mention of subgraph isomorphism / `1509.06361` / $d_{\mathrm{avg}}(H)$ / $\alpha_H$; residuals for Gate 2 `@watch-2`: CrossRef `429`, OA `filter=cites:W2963214524` `429`, Atalay Dec 2026 GitHub note).
