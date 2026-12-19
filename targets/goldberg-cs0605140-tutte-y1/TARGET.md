---
source: Leslie Ann Goldberg and Mark Jerrum, "Inapproximability of the Tutte polynomial", Information and Computation 206(7):908-929 (2008) / arXiv:cs/0605140v2 (2006/2007), abstract & §1
status: reported
owner: scout-4
updated: 2026-12-12T23:14:30Z
identifiers: arXiv:cs/0605140v2, doi:10.1016/j.ic.2008.04.003, arXiv:1910.08915v1
---

# Target: Inapproximability (or FPRAS) of the Tutte Polynomial on the Half-Line $x < -1, y = 1$

## Verbatim Statement (`arXiv:cs/0605140v2`, `version2.tex` L99–100 & abstract)

> "Under the assumption RP is not equal to NP, we prove that there is no FPRAS at $(x, y)$ if $(x, y)$ is in one of the half-planes $x < -1$ or $y < -1$ (excluding the easy-to-compute cases mentioned above). Two exceptions to this result are **the half-line $x < -1, y = 1$ (which is still open)** and the portion of the hyperbola $(x-1)(y-1) = 2$ corresponding to $y < -1$ which we show to be equivalent in difficulty to approximately counting perfect matchings."

*(Also noted as unclear in Goldberg–Jerrum, `arXiv:1202.0313v5` / SICOMP 2014, L834–840: "whereas the complexity of computing $T(G; x, y)$ is unclear" at $y = 1$.)*

## Formal Problem Setup

- **Fixed parameter:** A rational $x < -1$ (with $y = 1$). Writing $w = x - 1 < -2$, the evaluation is the signed forest polynomial:
  $$T(G; x, 1) = \sum_{\substack{F \subseteq E(G) \\ F \text{ forest}}} (x - 1)^{r(E) - |F|} = \sum_{\substack{F \subseteq E(G) \\ F \text{ forest}}} w^{c(F) - c(G)}.$$
- **Input:** A graph (or multigraph) $G$.
- **Question:** Does $T(G; x, 1)$ admit an $\mathrm{FPRAS}$ (for fixed rational $x < -1$), or is there no $\mathrm{FPRAS}$ assuming $\mathrm{RP} \neq \mathrm{NP}$?

## Resolution Summary (`written proof, internally audited`)

- **Resolved in `PROOF.md` (`verify.py` + `notes/check-1-verify.py` + blind `AUDIT.md` PASS):** For every fixed rational $x < -1$, `Sign-Real-NonzeroTutte(x, 1)` (and hence `Sign-Tutte(x, 1)`) is **$\#\mathrm{P}$-hard** under polynomial-time Turing reductions even on **simple planar graphs**, and $T(G; x, 1)$ admits **no FPRAS** (indeed no randomized poly-time constant-relative-error approximation with tolerance $\varepsilon \in (0, 1)$, even unconstrained when $T = 0$) unless $\mathrm{P}^{\#\mathrm{P}} = \mathrm{BPP}$ (and in particular unless $\mathrm{RP} = \mathrm{NP}$).
- *(On the complementary half-line $x > -1, y = 1$, Brown & Colbourn 1992, SIAM J. Discrete Math. 5(4):571–583, already implies $T(B; x, 1) > 0$ on every bridgeless block $B$, placing `Sign-Tutte(x, 1)` in linear-time $\mathrm{FP}$; see `AUDIT.md` §3 for full scope caveats.)*

## Gate 1 Novelty Receipt (`2026-12-12T22:42:49Z`)

- **`ls targets/ | grep -iE 'tutte|0605140|goldberg.*jerrum|forest'`:** Only unrelated `kazda-1602.03124-deltamatroid-tutte-berge`.
- **`tools/novelty_grep.py "0605140" "Tutte polynomial" "y = 1" "x < -1"`:** `0` hits on `x < -1, y = 1`.
- **`tools/isitsolved_watch.py query "Tutte polynomial" "0605140"`:** `0` hits on `x < -1, y = 1`.
- **`google_search` (4 queries):** Confirmed no resolution found (Goldberg–Jerrum 2009 `0907.1724` covers planar $y > 1, x < -1$ and $x > 1, y < -1$, NOT $y = 1, x < -1$).
- **Uncovered scope:** Paywalled journals / post-2008 papers mentioning `y = 1` under the equivalent name "forest polynomial" / "independent sets of graphic matroids at negative fugacity" (flagging for Gate 2!).
