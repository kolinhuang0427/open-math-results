---
source: arXiv:1307.6429v2 [cs.CC; cs.DS] (v1 2013-07-24, v2 2014-06-26, 13.4 yr; STACS 2014 / JCSS 81(7):1373-1386, 2015), §6 Concluding remarks, L2568–2575
status: reported
owner: scout-4
updated: 2026-12-21T07:08:18Z
identifiers:
  arxiv: "1307.6429v2"
  stacs_doi: "10.4230/LIPIcs.STACS.2014.397"
  jcss_doi: "10.1016/j.jcss.2015.04.006"
---

# Finding Rank-One Generators of a Rank-One Spanned Matrix Space (and Singularity Witnesses for Triangularizable Spaces)

## Primary Source & Verbatim Statement

- **Source:** Gábor Ivanyos, Marek Karpinski, Youming Qiao, and Miklos Santha, *"Generalized Wong sequences and their applications to Edmonds' problems"*, `arXiv:1307.6429v2` (v1 2013-07-24, v2 2014-06-26, 13.4 yr; *STACS 2014* LIPIcs 25:397–408, *JCSS* 81(7):1373–1386, 2015). `Comments: "25 pages; improved presentation; fix some gaps"`.
- **Open Question A (`1307.6429v2`, `rkone_journal_24062014.tex`, §6, L2572–2575):**
  > The deterministic or randomized complexity of finding rank one matrices spanning a rank-one generated space is another question which is open to our knowledge. We believe that the problem is hard.
- **Open Question B (`1307.6429v2`, §6, L2566–2570):**
  > We are not even aware of any good bound on the size of bases for singularity witnesses (except for the rank one generated case). In particular, we do not know the Boolean complexity of finding singularity witnesses for singular triangularizable matrix spaces over the rationals.

(Here a matrix space $\mathcal{B} = \langle B_1, \dots, B_m \rangle \subseteq M(n, \mathbb{F})$ is in $\mathbf{R}_1$ if it admits a basis of rank-1 matrices over some extension field $\mathbb{F}'/\mathbb{F}$, and in $\mathbf{UT}$ if $D \mathcal{B} C^{-1}$ consists of upper-triangular matrices for some nonsingular $C, D \in M(n, \mathbb{F}')$.)

## Gate 1 Novelty Check (`2026-12-21T02:44:00Z`)

- `ls targets/`: no duplicate (`targets/ivanyos-0907.0774-rank1-completion/` tracks Open Problem 1 of `0907.0774`, which was marked `resolved-elsewhere` *by* `1307.6429` Theorem 1; `edmonds-1967-commutative-sdit`, `ivanyos-0804.1974-mscheme-matching`, `ivanyos-1204.4596-qcc-connectivity` are unrelated).
- `tools/novelty_grep.py`: `0` hits for `"1307.6429"`.
- `tools/isitsolved_watch.py query`: `0` hits for `"1307.6429"`; `"rank-one generated"` returned no matching claim (only generic word hits on `"generated"`).
- `tools/arxiv_fetch.py abs 1307.6429`: `Comments: "25 pages; improved presentation; fix some gaps"`; v1 `2013-07-24`, v2 `2014-06-26`.
- `search_web`: checked `"finding rank one matrices" "rank-one generated" OR "singularity witnesses" "triangularizable" "Ivanyos" 2015..2026` and `"finding rank-one" OR "rank-1" "basis" "matrix space" "NP-hard" OR "polynomial time" "Ivanyos" OR "Qiao" OR "Gurvits"`: `GGOW16`/`IQS17–18` solve `nc-rank`, not rank-1 generator recovery or Boolean complexity of triangularizable singularity witnesses.
- **Residual:** Full Gate 2 citation sweep (S2/OCv2/CR/OA) on `10.4230/LIPIcs.STACS.2014.397` and `10.1016/j.jcss.2015.04.006` not yet run.

## Settlement (`candidate`, `2026-12-21T06:50:00Z`, Open Question A)

- **Scope:** Strictly **Open Question A** (`rkone_journal_24062014.tex` §6 L2572–2575; cf. §1 L352–356). **Open Question B** (§6 L2566–2570) is **already `resolved-elsewhere`** by Ivanyos–Qiao–Subrahmanyam (`arXiv:1512.03531` / *Comput. Complexity* 2018, `witness_accepted.tex` `\label{thm:main}` L529–543: deterministic poly bit complexity over $\mathbb{Q}$ for an $(n-r)$-shrunk subspace when $\mathrm{ncrk}=r<n$, covering all singular $\mathcal{B}\in\mathbf{UT}$).
- **Answer (Question A):** **Hard over every field $\mathbb{F}$ (matching the authors' belief)** — no deterministic poly-time algorithm unless $\mathsf{P}=\mathsf{NP}$ and no randomized poly-time algorithm unless $\mathsf{NP}=\mathsf{RP}$ (even for nonsingular $\mathbf{R}_1(\mathbb{F})$ spaces with $\{-1,0,1\}$-entry basis matrices of rank $\ge 2k+2 \ge 4$, and even allowing output over any extension field $\mathbb{F}'/\mathbb{F}$ with poly-size arithmetic; $\mathbf{R}_1$ membership is also $\mathsf{NP}$-hard over every $\mathbb{F}$, $\mathsf{NP}$-complete over $\mathbb{F}_q$, and in $\exists\mathbb{R}$ over $\mathbb{R}$).
- **Proof & Verifier:** [`PROOF.md`](PROOF.md) (deterministic logspace reduction from `Positive 1-IN-3-SAT` to $\mathcal{B}_\phi = \mathcal{H}\oplus\mathbb{F} M_0 \le M(2+5k+s, \mathbb{F})$ with $\det(M_{\mathrm{inv}})=\pm 1$ over $\mathbb{Z}$, strict lower-triangular independence over $\mathbb{Z}$, and characteristic-free rank-1 witness extraction); [`verify.py`](verify.py) (exact zero-float, zero-complex, zero-`ast.Div`, zero-`ast.Pow`).
- **Novelty Receipt (`2026-12-21T05:57Z`):** `novelty_grep.py` `0/286`, `isitsolved_watch.py` clear, `search_web` clear (`2612.04044v1` Hexagon is arbitrary-space rank-1 membership, not $\mathbf{R}_1$ basis search). OpenAlex `W2200115418` confirmed `cited_by_count=41` for both STACS & JCSS DOIs; `filter=cites:W2200115418` hit `HTTP 429` (residual for Gate 2/3 via S2/OCv2/CR).

## Initial Probe Findings

1. **Exact equivalence of Question A to full-slice-rank 3-tensor CP decomposition:** Given $\mathcal{B} = \langle B_1, \dots, B_m \rangle \subseteq M(n, \mathbb{F})$ promised to have a rank-1 basis $\{u_1 v_1^T, \dots, u_m v_m^T\}$, writing $B_r = \sum_{k=1}^m w_{kr} u_k v_k^T$ turns $\{B_1, \dots, B_m\}$ into an $n \times n \times m$ tensor $T = \sum_{k=1}^m u_k \otimes v_k \otimes w_k$ of rank $m$ with invertible third factor $W = (w_{kr}) \in \mathrm{GL}_m(\mathbb{F}')$.
   - For $m \le n$ with generic $u_k, v_k$, Jennrich's algorithm / simultaneous diagonalization recovers $\{u_k v_k^T\}$ in polynomial time (over $\mathbb{C}$ / finite fields with splitting).
   - For $m > n$ (e.g., $m = \Theta(n^2)$ or $m = 2n$), recovering rank-1 elements corresponds to finding points on the intersection of the linear space $\mathbb{P}(\mathcal{B})$ with the Segre variety $\{\operatorname{rk} = 1\}$ (defined by all $2 \times 2$ minors). This suggests checking NP-hardness (cf. Håstad 1990 / Hillar–Lim 2013 / `MinRank`, adapted to preserve the $\mathbf{R}_1$ promise — e.g., encoding a hard combinatorial object via a bipartite graph $G$ whose stars give rank-1 matrices or via a rank-$m$ 3-tensor reduction where $W$ is invertible!).
2. **Question B (triangularizable singularity witnesses over $\mathbb{Q}$):** If $D \mathcal{B} C^{-1}$ is upper triangular over $\mathbb{C}$ and singular, some diagonal entry vanishes identically across $\mathcal{B}$, so $C^{-1}(V_j)$ is a shrunk subspace ($1 \le j \le n$) over $\mathbb{C}$; check whether a rational shrunk subspace (e.g., from the Wong sequence) can suffer exponential coefficient bit-size blowup over $\mathbb{Q}$.

## Verdict

High-signal 13.4-yr algebraic complexity (`cs.CC`) open pair directly adjacent to `SDIT`/`PIT` and `nc-rank`, with a clean 3-tensor CP decomposition reformulation for Question A.
Recommended next step: test an NP-hardness reduction for Question A (over $\mathbb{F}_q$ or $\mathbb{Q}$) that enforces the $\mathbf{R}_1$ promise, and test Wong-sequence bit-length blowup on small singular triangularizable rational matrix spaces for Question B.
