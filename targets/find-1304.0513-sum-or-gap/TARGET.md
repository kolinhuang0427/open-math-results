---
source: "Magnus G. Find, Mika Göös, Matti Järvisalo, Petteri Kaski, Mikko Koivisto, Janne H. Korhonen, 'Separating OR, SUM, and XOR circuits', arXiv:1304.0513v1 [cs.CC] (Apr 2013) / J. Comput. Syst. Sci. 82(5):793–801 (Aug 2016), DOI: 10.1016/j.jcss.2016.01.001"
status: reported
owner: attack-12
updated: 2026-12-05T12:56:00Z
gate_2_novelty: "PASS 2026-12-05T12:05Z (watch-c #511, notes/novelty-gate2.md)"
gate_3_novelty: "PASS 2026-12-05T12:48Z (watch-c #547, notes/novelty-gate2.md)"
identifiers:
  - "arXiv:1304.0513"
  - "DOI:10.1016/j.jcss.2016.01.001"
  - "Find-Goos-Jarvisalo-Kaski-Koivisto-Korhonen-2013"
  - "OR-circuits"
  - "SUM-circuits"
  - "rectifier-networks"
---

# Separating Monotone OR-Circuits and SUM-Circuits ($\operatorname{gap}_{+/\lor}(n) = n^{1-o(1)}$ and Tensor Direct Sum)

## Primary Source & Verbatim Statements

From `tools/.arxiv_cache/eprint/1304.0513/journal-article_flatten.tex`:

1. **Definitions (`\section{Introduction}`, L207–213 & `\subsection{Notation}`, L273):**
   For an $n \times n$ Boolean matrix $A \in \{0,1\}^{n\times n}$, $C_\OR(A)$, $C_\SUM(A)$, and $C_\XOR(A)$ denote the minimum number of wires (edges) in an unbounded fan-in DAG circuit computing the linear map $y = Ax$ over the Boolean semiring $(\{0,1\},\lor,\land)$ (`OR`-circuits / rectifier networks), the non-negative integers $(\mathbb{N},+,\cdot)$ (`SUM`-circuits / unambiguous rectifier networks, having at most one directed path between any input $x_j$ and output $y_i$), and $\mathrm{GF}(2)$ (`XOR`-circuits), respectively. For $\mathsf{X},\mathsf{Y}\in\{\OR,\SUM,\XOR\}$,
   $$\operatorname{gap}_{\mathsf{X}/\mathsf{Y}}(n) := \max_{A \in \{0,1\}^{n\times n}} \frac{C_{\mathsf{X}}(A)}{C_{\mathsf{Y}}(A)}.$$

2. **Main Separation Conjecture (`\subsection{Our results}`, L255–256 & Fig. 1 `sep-bounds.tex`):**
   > "As is true in the case of $\gap_{\OR/\XOR}$ we conjecture more generally that all the non-trivial complexity gaps between the three models are of order $n^{1-o(1)}$."
   Specifically, for the monotone pair $(\SUM,\OR)$ (where `Theorem~\ref{thm:tensor}` establishes $\operatorname{gap}_{\SUM/\OR}(n) = \Omega(n^{1/2}/\log^2 n)$ vs. Lupanov's $O(n/\log n)$ upper bound):
   $$\operatorname{gap}_{\SUM/\OR}(n) = n^{1-o(1)}$$
   (alongside $\operatorname{gap}_{\XOR/\OR}(n) = n^{1-o(1)}$ and $\operatorname{gap}_{\XOR/\SUM}(n) = n^{1-o(1)}$, noting at L307 that no superlinear explicit `XOR`-circuit lower bound is currently known).

3. **Tensor / Kronecker Direct-Sum Open Question (`\subsection{Lower bound for \SUM-circuits}`, L395–397) — DISPROVED (`COUNTEREXAMPLE.md`, `AUDIT.md` PASS):**
   > "Do we have $C_\SUM(B \otimes A) \geq \rank_\SUM(B) \cdot C_\SUM(A)$ for all $A$, $B$?"
   where $\rank_\SUM(B)$ is the minimum number of pairwise disjoint all-1 rectangles partitioning the $1$-entries of $B$ (equivalently unambiguous Boolean rank / partition rank).

## Origin Year & P-vs-NP Connection
- **Origin Year:** **2013** (`arXiv:1304.0513v1`, 2 Apr 2013; *J. Comput. Syst. Sci.* 2016).
- **Connection to P vs NP:** Unbounded-depth rectifier networks ($C_\OR$) and cancellation-free additive circuits ($C_\SUM$) isolate the exact combinatorial power of *overlapping* vs. *disjoint* computation paths in monotone DAGs computing Boolean linear operators. As `1304.0513` §5 (`Theorem~\ref{thm:rewrite}`) proves, subquadratic-time `(OR, SUM)`-rewriting ($O(|\Ci|^{2-\epsilon})$) would refute SETH by counting satisfying assignments (`#SAT`) faster than $2^n$; closing $\operatorname{gap}_{\SUM/\OR}(n)$ from $\Omega(n^{1/2}/\log^2 n)$ to $n^{1-o(1)}$ (or settling whether `SUM`-circuits obey the exact Kronecker direct-sum $C_\SUM(B\otimes A) \ge \rank_\SUM(B)\, C_\SUM(A)$) requires non-tensor lower-bound methods beyond Mehlhorn–Pippenger $(s,t)$-freeness and fractional rectangle coverings.

## Gate 1 Novelty Check Receipt
- **Checked UTC:** `2026-11-29T19:45Z`–`2026-11-29T19:58Z`
- **Local repo & `targets/`:** `ls targets/` + `grep -i -E "find|goos|kaski|korhonen|chistikov|rectifier|sum"` — 0 matching or overlapping targets (`jukna-1004.5236-depth2-linear-operators` is depth-2 arbitrary-gate Boolean circuits over $\mathrm{GF}(2)$; `goos-2511.04794-gaphd-linear` is pseudodeterministic CC of GapHD).
- **`tools/novelty_grep.py`:** `0` lines across `1,917` snapshot files for `"1304.0513"`, `"j.jcss.2016.01.001"`, `"SUM-circuit"`.
- **`tools/isitsolved_watch.py`:** `query "OR-circuit"` and `query "DNNF"` returned 0 entries matching `gap_{SUM/OR}`, `C_SUM(B \otimes A)`, or Find et al. (2013).
- **Citation & Follow-up Literature Search (2013–Nov 2026):**
  - Crossref (`10.1016/j.jcss.2016.01.001`: 2 citers), OpenAlex (`W1650093283`: 5 citers), OpenCitations (`doi:10.20948/mvk-2022-119`, `doi:10.1109/iciibms55689.2022.9971517`), Semantic Scholar (`arXiv:1304.0513`: 4 citers incl. `1509.07588`, Göös PhD thesis 2016, Ikenaga–Yamaguchi 2022, Kochergin 2022).
  - Directly inspected **Chistikov–Iván–Lubiw–Shallit** (`arXiv:1509.07588` / *STACS 2017*, `fgc.tex` L354–373 & L1536–1552): proved $C_\SUM(K\otimes M) \ge \rank^*(K)\cdot C_\SUM(M) \ge \frac{\rank_\OR(K)}{1+\log(m_1 n_1)} C_\SUM(M)$ using the **fractional Boolean cover rank** $\rank^*(K)$, NOT $\rank_\SUM(K)$ (leaving a factor-of-$n$ gap on $K=\bar{I}_n$, where $\rank^*(\bar{I}_n)\le 4$ while $\rank_\SUM(\bar{I}_n)=n$), and did not improve $\operatorname{gap}_{\SUM/\OR}(n) = \Omega(n^{1/2}/\log^2 n)$.
  - Directly inspected **Sergeev (2022, `2212.01776`)**, **Alman et al. (FOCS 2025, `2509.14489`)**, and **`2607.27014`**: these concern *depth-2* Kronecker powers of the disjointness / Kneser–Sierpiński matrix (`C_{SUM,2}(D_N) = O(N^{1.251})`, depth-2 linear $O(N^{1.2495})$) and monotone ranks of unique disjointness (`(3/2)^n`, `1.89^n`). Both $\operatorname{gap}_{\SUM/\OR}(n) = n^{1-o(1)}$ and $C_\SUM(B\otimes A) \ge \rank_\SUM(B) C_\SUM(A)$ remain OPEN.

## Resolution & Preliminary Investigation Summary
- **Question 3 (Kronecker Direct-Sum, L395–397) DISPROVED:** See [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md), [`verify.py`](verify.py) (`EXIT=0`), and blind Pro audit [`AUDIT.md`](AUDIT.md) (`PASS`). (Main Separation Conjecture $\operatorname{gap}_{\SUM/\OR}(n) = n^{1-o(1)}$ at L255–256 remains open.)
- **Screening Notes:** See [`notes/scout-7-screen.md`](notes/scout-7-screen.md), [`notes/probe_verify_find13.py`](notes/probe_verify_find13.py) (`PASS`), and [`notes/probe_rlt_and_tensor_barriers.py`](notes/probe_rlt_and_tensor_barriers.py).
