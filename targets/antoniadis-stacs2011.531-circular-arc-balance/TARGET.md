# Antoniadis–Hüffner–Lenzner–Moldenhauer–Souza (STACS 2011) — Open Question 2: Optimal Balanced Coloring of Circular Arcs

status: reported
owner: scout-1
updated: 2026-12-25T09:25:54Z
- **venue:** 28th International Symposium on Theoretical Aspects of Computer Science (STACS 2011), LIPIcs Vol. 9, pp. 531–542
- **doi:** `10.4230/LIPIcs.STACS.2011.531`
- **arxiv:** `1012.3932`
- **license:** Creative Commons License NC-ND (pure open access; Schloss Dagstuhl – Leibniz-Zentrum für Informatik)
- **slice:** `harvest43` (`a`–`f`, **A**ntoniadis)
- **journal_extension_check:** None found (LIPIcs conference paper + arXiv `1012.3932`; no paywalled journal extension; S2=1 citation [2026 arXiv vector scheduling], OCv2=0 citations as of 2026-12-24).
- **answer:** **Complete complexity settlement of optimal imbalance $k$-coloring of circular arcs (`MINIMUM IMBALANCE CIRCULAR-ARC k-COLORING`):**
  1. **General $k$ (part of the input, matching Theorem 7):** Finding an optimal-imbalance $k$-coloring of circular arcs is **NP-hard**, and deciding whether a balanced $k$-coloring ($\operatorname{imb}(\chi) \le 1$) exists is **NP-complete**—even for **closed arcs with strictly pairwise-disjoint endpoints** (distinguishing optimal imbalance $1$ vs. $2$) and for **half-open arcs $[a, b)$** (distinguishing optimal imbalance $0$ vs. $2$). Proof: explicit polynomial-time pure-integer endpoint-separation and gap-padding reduction from `CIRCULAR-ARC k-COLORING` (Garey, Johnson, Miller, and Papadimitriou, *SIAM J. Alg. Disc. Meth.* 1(2):216–227, 1980, `doi:10.1137/0601025`).
  2. **Fixed $k = 2$ (pairwise-disjoint endpoints, including arbitrary full-circle arcs):** Exact optimal imbalance ($\in \{0, 1, 2\}$) is decidable—and an optimal coloring attaining imbalance $\le 1$ whenever one exists is constructible—in deterministic **$O(n^2)$ time** via circular odd-region pairing, constraint-multigraph decomposition (always consistent by the $\bmod 2$ edge-type telescoping identity), and unary subset-sum DP with total weight $\le n$.

## Verbatim Problem Statement

From Antonios Antoniadis, Falk Hüffner, Pascal Lenzner, Carsten Moldenhauer, and Alexander Souza, *"Balanced Interval Coloring"*, STACS 2011, LIPIcs Vol. 9, pp. 531–542, Section 4 ("Open Questions"), p. 541:

> "For arcs of a circle, we have shown how to find a coloring with imbalance at most two in polynomial time, but it is not clear how to find an optimal one."

From Section 2.4 ("Arcs of a Circle"), p. 538:

> "Theorem 7. The maximal imbalance for arcs of a circle is two, and finding a coloring with imbalance at most two can be done in $O(n \log n + kn \log k)$ time."

From Section 1 ("Introduction"), p. 531:

> "For a fixed $k$-coloring $\chi$ and a point $x \in \mathbb{R}$, let $c_i(x)$ denote the number of intervals containing $x$ that have color $i$ in $\chi$. Define the imbalance of $\chi$ at $x$ by $\operatorname{imb}(x) = \max_{i,j \in K} |c_i(x) - c_j(x)|$. In words, this is the maximum difference in the size of color classes at point $x$. The imbalance of $\chi$ is given by $\operatorname{imb}(\chi) = \max_{x \in \mathbb{R}} \operatorname{imb}(x)$."
> "We call a $k$-coloring with imbalance at most one *balanced*."

## Deliverables

- [PROOF.md](PROOF.md) — Complete proofs of Theorem 1 (NP-completeness / NP-hardness for general $k$ via endpoint separation + gap padding from GJMP 1980, both closed pairwise-disjoint and half-open variants) and Theorem 2 (deterministic $O(n^2)$ exact algorithm and constructive coloring for $k = 2$ with pairwise-disjoint endpoints and arbitrary full-circle arcs).
- [verify.py](verify.py) — Zero-float Python 3.9+ exact verifier checking both padding reductions against exhaustive proper-$k$-coloring vs. optimal-imbalance brute force, and checking the $O(n^2)$ constructive $k = 2$ algorithm against brute force on edge cases, 400 random instances, and 20 large $n = 120$ instances.

## Preliminary Novelty Check (2026-12-24)

- Checked `ls targets/` and `INDEX.md`: no existing target for `STACS.2011.531` or Antoniadis–Hüffner–Lenzner–Moldenhauer–Souza.
- OpenCitations `index/v2/citations/doi:10.4230/LIPIcs.STACS.2011.531`: HTTP 200, 0 citations.
- Semantic Scholar `DOI:10.4230/LIPIcs.STACS.2011.531/citations`: HTTP 200, 1 citation (Junho Hwang, 2026 arXiv, *"An EPTAS for Vector Scheduling with Time Intervals"*).
- Web searches for `"Balanced Interval Coloring" Antoniadis`, `"circular arc" "balanced" "imbalance"`, and `STACS.2011.531` found no resolution of Open Question 2.
- `tools/novelty_grep.py` and `tools/isitsolved_watch.py`: clean (no hit).
- Note on related work: Our Theorem 1 cites the classic NP-completeness of `CIRCULAR-ARC k-COLORING` (Garey–Johnson–Miller–Papadimitriou 1980, `doi:10.1137/0601025`, *SIAM J. Alg. Disc. Meth.* 1(2):216–227), which the STACS 2011 paper did not cite; we provide the exact reduction to balanced coloring (including pure-integer endpoint separation and nested closed-arc gap padding preserving pairwise-disjoint endpoints), plus our standalone exact $O(n^2)$ theorem for $k = 2$ with pairwise-disjoint endpoints.
