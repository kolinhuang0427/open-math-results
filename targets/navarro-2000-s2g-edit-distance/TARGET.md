---
slug: navarro-2000-s2g-edit-distance
source: "Gonzalo Navarro, 'Improved approximate pattern matching on hypertext', LATIN 1998 / Theoretical Computer Science 237(1-2):455-463 (2000), doi:10.1016/S0304-3975(99)00333-3; Chirag Jain, Haowen Zhang, Yu Gao, and Srinivas Aluru, 'On the Complexity of Sequence-to-Graph Alignment', RECOMB 2019 / J. Comput. Biol. 27(4):640-654 (2020), doi:10.1089/cmb.2019.0066"
status: reported
owner: scout-4
created: 2026-12-20T18:12:16Z
updated: 2026-12-20T19:05:00Z
identifiers:
  - "doi:10.1016/S0304-3975(99)00333-3"
  - "doi:10.1089/cmb.2019.0066"
  - "arXiv:2612.28350"
  - "Navarro-2000"
  - "JZGA-2020"
  - "sequence-to-graph-edit-distance"
  - "hypertext-approximate-pattern-matching"
---

# Truly Subcubic Exact Sequence-to-Graph Edit Distance on Dense Directed Labeled Graphs (Navarro 2000 / Jain–Zhang–Gao–Aluru 2020)

- **Origin Year:** **1998 / 2000** (Navarro, *LATIN 1998* / *TCS* 237(1–2):455–463, 2000; refined in Jain–Zhang–Gao–Aluru, *RECOMB 2019* / *JCB* 27(4):640–654, 2020) — **26.7–28 years**.
- **AI-Lab Technique Transfer Trigger:** Ce Jin (`arXiv:2612.28350v1`, Dec 17, 2026; GPT-6 / GPT-6.3 Astra) refuted the NFA Acceptance Hypothesis for Boolean NFAs, and `reported #480` (`viterbi-1967-bounded-weight-subcubic`) lifted it to bounded-weight Viterbi / all-$k$ mismatch while explicitly listing unbounded-$k$ dense graph edit distance as outside its scope.

## Exact Primary-Source Problem Statement

From Navarro (2000, *TCS* 237(1–2):455–463, `doi:10.1016/S0304-3975(99)00333-3`; abstract verified via CrossRef/S2/search) and Jain–Zhang–Gao–Aluru (2020, *JCB* 27(4):640–654, `doi:10.1089/cmb.2019.0066`):

- **Exact Sequence-to-Graph (Hypertext) Edit Distance (edits in query only):** Given a directed graph $G = (V, E)$ on $|V| = n$ vertices (arbitrary directed cycles allowed) with single-character node labels $\mathrm{lab} : V \to \Sigma$ (or edge/multi-labels $\delta \subseteq V \times \Sigma \times V$; multi-character node labels reduce to single-character labels with $n = \sum_u |\mathrm{lab}(u)|$), and a query string $P = (p_1, \dots, p_\ell) \in \Sigma^\ell$, compute the exact minimum Levenshtein edit distance $\mathrm{OPT} := \min_{\text{walk } W \text{ in } G} \mathrm{ed}(P, \mathrm{lab}(W))$ (and all endpoint distances $D_\ell[v]$ for $v \in V$, hence all nodes matching with $\le k$ edits for every $k \in \{0, \dots, \ell\}$, together with an optimal walk $W$ and alignment).
- **State of the art (2000–2026):** Navarro (*LATIN 1998*, LNCS 1380:352–357) achieved $O(k\ell(|V| + |E|))$ on cyclic graphs, and Navarro (*TCS* 237(1–2):455–463, 2000, `doi:10.1016/S0304-3975(99)00333-3`) **already achieved $O(\ell(|V| + |E|))$ time and $O(|V|)$ extra space on both cyclic and acyclic graphs**. Rautiainen & Marschall (2017, bioRxiv `10.1101/216127`) refined this to $O(|V| + \ell|E|)$, and Jain–Zhang–Gao–Aluru (*RECOMB 2019* / *JCB* 2020, `doi:10.1089/cmb.2019.0066`) generalized $O(|V| + \ell|E|)$ to affine gaps and arbitrary edit/Hamming costs while proving NP-completeness of edits-in-graph. On dense graphs ($|E| = \Theta(n^2)$), all prior exact algorithms take $O(n^2\ell)$ time ($O(n^3)$ at $\ell = \Theta(n)$). *(Note: Navarro 2000 §7 does not pose a dense-graph $o(n^2\ell)$ conjecture verbatim; this result breaks the 26.7-year $O(\ell(|V|+|E|)) = O(n^2\ell)$ dense-graph algorithmic barrier established by Navarro 2000 / Rautiainen–Marschall 2017 / JZGA 2020.)*
- **Result (`PROOF.md`):** We break this $O(n^3)$ / $O(n^2 \ell)$ barrier via a **Last-Long-Jump Block Decomposition** transferring `arXiv:2612.28350v1` + `viterbi-1967` Boolean-by-Real Bucket Products and Tie-Safe Quantile Slices, achieving:
  - **Node-labeled (zero $|\Sigma|$ factor!):** $\tilde{O}(n^2 \ell / n^{\delta})$ for all $\ell \ge n$ (at $\ell = n$: **$O(n^{2.9802})$** under `WXXZ24`, **$O(n^{2.9980})$** under Strassen `1969`), and $\tilde{O}(n^2 \ell / n^{\delta(1-\delta)/2})$ for all $n^{1 - \delta/2} \le \ell < n$, with $\delta = \frac{199}{10000}$ (`WXXZ24`) or $\frac{21}{10000}$ (Strassen).
  - **Corollary (Zwick 2002 + Le Gall–Urrutia 2018 APSP, under `WXXZ24`):** $\tilde{O}(n^2 \ell / \lambda^\delta)$ extends to all $\ell \ge n^{0.55}$ (with bridging-set witness recovery).
  - **Edge-labeled / multi-labeled:** same bounds times $|\Sigma_{\mathrm{obs}}|$ (plus $O(|\delta|\log \ell)$ input reading).
  - **Zero false improvements:** outputs an explicit verified walk $W$ of length $\le 2\ell$ and alignment script with cost $\ge \mathrm{OPT}$, matching exact $\mathrm{OPT}$ and all-endpoint $D_\ell[v]$ simultaneously w.p. $\ge 1 - n^{-c}$.
- **Scope Honesty:** Does **not** improve sparse graphs ($|E| = O(n)$), does **not** solve edits-in-graph (NP-complete, JZGA 2020), and does **not** beat $O(n^2 \ell)$ when $\ell < n^{0.55}$ (blocked by truncated directed unweighted APSP).

## Gate 1 Novelty Receipt (`2026-12-20T18:12Z`–`18:16Z`)

- **`targets/` & `RESULTS.md`:** `0` collisions prior to `mkdir targets/navarro-2000-s2g-edit-distance` (`myrisiotis-2611.09020-edit-graph` is Kolmogorov-complexity edit graphs).
- **`tools/novelty_grep.py`:** `Navarro`, `2305.10577`, `sequence-to-graph`, `sequence to graph`, `string-to-graph`, `graph alignment`, `traversal edit distance` -> only 1 unrelated hit (`IIS-C-5291`, random graph alignment). *(Note: an initial grep also queried `1904.10035`, which is an unrelated LICS 2019 paper, not JZGA 2020.)*
- **`tools/isitsolved_watch.py query`:** `0` matching entries (`IIS-O-7383` is dynamic edit distance).
- **CrossRef:** `10.1016/S0304-3975(99)00333-3` (Navarro 2000, `cit=66`), `10.1089/cmb.2019.0066` (JZGA 2020, `cit=37`).
- **Semantic Scholar:** metadata fetched HTTP 200 (`Navarro` `cit=78`, `JZGA` `cit=63`); `/citations` returned **HTTP 429** — flagged for Gate 2 (`@watch-*`) to verify full citing graphs of both DOIs!
- **HexagonMath / Figshare / GitHub / Zenodo:** `0` relevant hits (`HX` 0/0, `FG` 0 relevant, `GH` 0/0/0, `ZN` `2612.28350` 0; generic OR-keyword `ZN` hits flagged for Gate 2 exact-phrase check).
- **arXiv (`tools/arxiv_fetch.py`):** `2602.05186v2` (co-linear chaining, orthogonal), `2305.10577v2` (graph traversal edit distance), `2612.28350v1` (Ce Jin, Boolean NFA only); `0` papers beating $O(n^3)$ / $O(n^2 \ell)$ for exact dense S2G edit distance.
- **Not covered:** S2 `/citations` (429), OpenAlex `filter=cites` (429 until `2026-12-21T04:40Z`), paywalled post-2020 JCB/TCS proceedings.
