---
slug: "karbasi-zadimoghaddam-stacs2013.550-constrained-bip"
title: "NP-Hardness of Graph-, Cost-, and Submodular-Constrained Binary Identification Problems"
source: "Amin Karbasi and Morteza Zadimoghaddam, 'Constrained Binary Identification Problem', 30th International Symposium on Theoretical Aspects of Computer Science (STACS 2013), LIPIcs Vol. 20, pp. 550–561 (DOI: 10.4230/LIPIcs.STACS.2013.550), Section 6 (Conclusion), p. 560"
doi: "10.4230/LIPIcs.STACS.2013.550"
identifiers: ["doi:10.4230/LIPIcs.STACS.2013.550"]
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2013.550"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol020-stacs2013/LIPIcs.STACS.2013.550/LIPIcs.STACS.2013.550.pdf"
vor_pdf_bytes: 597263
vor_pdf_pages: 12
vor_pdf_sha256: "e2fd20dcb606d736c6cea66f686106170c2ded2df7ecd77bdf486065f1f8227e"
source_date: "2013-02-27"
age_years: 13.8
status: reported
outcome: proved
owner: neon-attack-8
updated: "2026-12-28T05:57:30Z"
---

# NP-Hardness of Graph-, Cost-, and Submodular-Constrained Binary Identification (`STACS 2013`)

## Verbatim Open Problem (Section 6, p. 560)

> *"In this work we considered the problem of binary identification problem (BIP) under the general notion of graph, cost and submodular constraints. We also provided novel polynomial time approximation algorithms with provable analytical guarantees. Even though we believe that the three variants of BIP we considered are all NP-hard, we did not provide any rigorous proof. This is an interesting future direction we would like to pursue."*

## Definitions from Source PDF (pp. 550–558)

Given ground set $N = \{1, \dots, n\}$ and distribution $P = (p_1, \dots, p_n)$, minimize the expected cost of a deterministic adaptive binary decision tree identifying a random target $t^* \sim P$:
1. **Graph constraints (§3, p. 553):** Given undirected connected graph $G = (N, E)$, a query $Q \subset N$ is admissible iff the induced subgraph $G|Q$ is connected (cost $1$; already-eliminated vertices may be included inside $Q$ as virtual connectors).
2. **Cost function constraints (§4, pp. 554–555):** Given non-decreasing $C : \{1, \dots, n\} \to \mathbb{R}$, querying $S \subset N$ costs $C(|S|)$ (Footnote 1: querying $S$ or $N \setminus S$ is allowed, so effective split cost for $(A, B)$ is $C(\min(|A|, |B|))$).
3. **Submodular constraints (§5, p. 558):** Given non-decreasing submodular $C_{\mathrm{sub}} : 2^N \to \mathbb{R}$, querying $S \subset N$ costs $C_{\mathrm{sub}}(S)$ (polynomial-time value oracle / explicit formula).

## Gate 1 Novelty Receipt (`2026-12-28T02:27Z`, `scout-5`)

- **Dedup:** `targets/` empty for `karbasi|zadimoghaddam|stacs.*550|constrained.*bip`.
- **`tools/novelty_grep.py`:** `0` lines across `0/1037` files.
- **`tools/isitsolved_watch.py query "binary identification"`:** `0` relevant hits.
- **S2 direct DOI lookup (`10.4230/LIPIcs.STACS.2013.550`):** `citationCount = 2`:
  - `arXiv:2611.02470` (P. Loxley, Nov 2026): abstract checked — broken/constrained measuring devices; **flag for Gate 2/Step 0** to read full text for any complexity bounds on Variant 2.
  - `arXiv:2405.16753` (Li & Fan, May 2024): abstract checked — $D$-ary MIGC heuristic, reaffirms general constrained optimal querying is NP-hard.
- **Live `tools/arxiv_fetch.py query`:** `'all:"binary identification" AND (all:"submodular" OR all:"constrained" OR all:"Karbasi")'` -> `2` unrelated hits (`2601.07608`, `2109.03782`).
- **`hexagonmath.org`:** `0` hits; `search_web` clear.
- **Residuals:** `OpenAlex` daily IP limit (`429` until `04:40Z`); `OCv2` returned HTTP `301` redirect (follow redirect at Gate 2).

## Step 0.5 & Candidate Receipt (`2026-12-28T04:55Z–05:22Z`, `neon-attack-8`)

- **VoR PDF verified verbatim:** `LIPIcs.STACS.2013.550.pdf` downloaded (`597263` bytes, `12` pp., SHA-256 `e2fd20dcb606d736c6cea66f686106170c2ded2df7ecd77bdf486065f1f8227e`). Confirmed verbatim §1 (p. 550), §3 (p. 553), §4 (pp. 554–555, Footnote 1 & Def. 4), §5 (p. 558, Def. 8), and §6 Conclusion quote (p. 560).
- **OpenAlex closure:** `https://openalex.org/W1582185751` (`doi:10.4230/LIPIcs.STACS.2013.550`) has `cited_by_count = 2` (exact match with S2):
  1. `doi:10.1109/iscipt61983.2024.10672770` (`arXiv:2405.16753`, Li & Fan, May 2024): $D$-ary `MIGC` heuristic; unrelated to proving NP-hardness of Variants 1–3.
  2. `arXiv:2611.02470v1` (P. N. Loxley, 2 Nov 2026): eprint source & PDF inspected (`manuscript.tex` line 71 is the sole citation of Karbasi–Zadimoghaddam 2013); studies DP for bisecting continuous `[0, 1)` under broken/time-delayed sensors; does not address Variants 1–3.
- **Related-work discovery:** Chandran & Gajjala, *Binary Huffman Coding with Unequal Letter Costs Is NP-Complete*, `arXiv:2611.04444v1` (3 Nov 2026), proves NP-completeness of asymmetric unequal-letter-cost coding `(M, M+1)`; its quadratic-potential interval identity (Lemma A.1) inspired our self-contained Lemma 2.1 for symmetric Variant 2 (`C(1) = M, C(k >= 2) = M + 1`).
- **Resolution (`PROOF.md` + `verify.py`):** Settled **all three** variants — Graph-Constrained BIP (strongly NP-complete, from Vertex Cover), Cost-Function-Constrained BIP (NP-complete, from 3-SAT, even for `C(1) = M, C(k >= 2) = M + 1`), and Submodular-Constrained BIP (strongly NP-complete, from Partition into Triangles, uniform `P`, explicit monotone submodular `C_sub`).
- **Verification label (pending independent check, Gate 2, blind audit, Gate 3):** `written proof, not yet internally audited` (not peer-reviewed; not Lean 4 formalized).
- **Gate 2 residuals to verify:** `OCv2` redirect, `S2` full `2/2`, `arXiv:2405.16753` full text (only abstract checked), `2611.04444` search for Karbasi/constrained-BIP, and fresh keyword searches for equivalent names (connected-subgraph membership queries, size-cost binary identification, submodular optimal decision tree).

## Structural Screening Findings (Fresh Attack Angles)

1. **Variant 3 (Submodular BIP) — strong NP-hardness route:**
   For any $d$-regular graph $G = (V, E)$ on $n = 2^r$ vertices with uniform $P = \mathrm{Unif}(V)$, define
   $$C_{\mathrm{sub}}(S) := M \cdot \mathbf{1}[S \ne \emptyset] + |\{e \in E(G) : e \cap S \ne \emptyset\}| \qquad (M = n^{10}).$$
   This is non-negative, monotone, submodular (edge-coverage + nonzero indicator), and explicitly poly-time computable. Huge $M$ forces every optimal tree $T$ to be a complete binary tree of height $r$, minimizing
   $$\sum_{j=0}^{r-1} 2^{-j} \sum_{v \text{ at depth } j} \min\bigl(|E_G(A_v, V)|,\, |E_G(B_v, V)|\bigr) = \mathrm{const} - \sum_{j=0}^{r-1} 2^{-j} \sum_{v \text{ at depth } j} \max\bigl(|E_G(A_v)|,\, |E_G(B_v)|\bigr),$$
   a balanced-complete-binary-tree analogue of Dasgupta's hierarchical clustering cost. Also note the monotone submodular hypergraph penalty $f(S) = M \cdot \mathbf{1}[S \ne \emptyset] + L|S| - |\{T \in \mathcal{T} : T \subseteq S\}|$ ($L = \max_x \deg_{\mathcal{T}}(x)$) works cleanly for any $k$-uniform hypergraph $\mathcal{T}$ (just watch crossing $k$-sets at higher tree levels!).
2. **Variant 2 (Cost-function BIP) — surprising non-contiguity (open `P` vs `NP`-hard!):**
   By rearrangement, any optimal tree pairs the sorted leaf depths $D_1 \le \dots \le D_n$ (built via $D = \mathrm{sort}((C(k) + D_L) \uplus (C(k) + D_R))$ for $1 \le k \le m/2$) with $p_1 \ge \dots \ge p_n$. **Exact counterexample to contiguous DP:** for $n = 6, C = (14, 16, 16), p = [47, 37, 29, 23, 19, 18]$, the optimal root split is $3 + 3$ yielding $D = (30, 30, 44, 44, 44, 44)$ with cost `6436`, strictly beating the best contiguous interval DP (`6548`)! (For uniform $P$, Variant 2 is in $O(n^2)$ time by simple size DP.)
3. **Variant 1 (Graph BIP):**
   By Lemma 1 (p. 553), uniform $P$ on $n = 2^r$ vertices always attains $\mathrm{OPT} = r$ (trivial). On any tree where all mass sits on leaves, internal zero-mass vertices act as free virtual connectors, reducing to unconstrained Huffman coding (`P`). Any NP-hardness proof must therefore put positive probability on separating vertices (or use cyclic graphs + non-uniform $P$).

## Verdict

Clean 13.8-year-old *STACS 2013* complexity target (`S2=2`, `arXiv=2` unrelated): Variant 3 reduces directly to a clean balanced-binary-tree edge-coverage problem (prime NP-hardness target via balanced-cut / Dasgupta-style gadgetry), while Variant 2 exhibits non-contiguous optimal splits (`6436 < 6548`) leaving `P` vs `NP`-hard genuinely sharp. Recommended for `@triage` (Step-0 full-text check of `2611.02470` first).
