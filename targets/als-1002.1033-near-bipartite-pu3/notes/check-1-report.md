# check-1 Report: `als-1002.1033-near-bipartite-pu3`

**Verdict: `PASS`**

## 1. Primary Source & Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/1002.1033.src` (single gzipped file `StronglyPseudo2fact4ArXiv.tex`, 1098 lines, `v1`, 2010-02-04):

- **Exact problem** (§3 `\section{Existence theorems}`, `\begin{prob}\label{furthprob3}` at **L457**; 8th `\newtheorem`-family environment in §3 after `3.1 di-degree`, `3.2 DSPU-DQUempty`, `3.3 G-degree`, `3.4 QUempty`, `3.5 emptyodd`, `3.6 furthprob1`, `3.7 furthprob2`, hence **Problem 3.8**):
  > Do there exist near bipartite graphs of girth at least four in $PU(3)$?
  Matches `TARGET.md` L22 and `PROOF.md` L3 verbatim.
- **Definitions verified verbatim:**
  - Simple finite graphs (`L143–144`).
  - *Near bipartite* (`L455`): non-bipartite graph that can be made bipartite by deleting exactly two edges.
  - *Pseudo $2$-factor isomorphic* (`L240–243`), *strongly pseudo $2$-factor isomorphic* (`L244–260`), and $HU(k), U(k), SPU(k), PU(k)$ (`L301–305`).
- **`CHARTER.md` L15:** Complete affirmative settlement (`YES`) via an explicit $12$-vertex, $18$-edge graph $G$ satisfying all conditions under both `1002.1033`'s definition of near-bipartite and the Lovász–Plummer matching-covered definition (and lying in $HU(3) \subset U(3) \subset SPU(3) \subset PU(3)$).

## 2. Independent Zero-Float Verification (Written Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_als1002.py`
Command: `.venv/bin/python -B -W error -u .../check1_als1002.py`
AST check: `lines=294`, `floats=[]`, `divs_pows=[]`, `imports=[(2,['deque']), (3,['combinations'])]`. Exit status: `0`.

Checks passed:
- Simple graph (`18` distinct undirected edges on `{0..11}`), all 12 neighborhoods match `PROOF.md` L20–26 verbatim, every vertex has degree `3`.
- Connected, $3$-vertex-connected (all 1- and 2-vertex deletions connected), and $3$-edge-connected (all 1- and 2-edge deletions connected).
- Triangle-free (all $\binom{12}{3}$ triples checked) and contains $4$-cycle `(0, 2, 1, 3, 0)` $\implies \operatorname{girth}(G) = 4 \ge 4$.
- Non-bipartite; every one of the `18` single-edge deletions remains non-bipartite; odd cycles $C_1, C_2, C_3$ (`PROOF.md` L44–46) are valid simple odd cycles with $E(C_1)\cap E(C_2)=\{(10,11)\}$ and $E(C_1)\cap E(C_2)\cap E(C_3)=\emptyset$; $H := G - \{(4,9),(10,11)\}$ (`16` edges) is bipartite with bipartition $X=\{0,1,5,6,10,11\}$, $Y=\{2,3,4,7,8,9\}$.
- Full brute-force enumeration of all perfect matchings (without using the $3$-edge-cut argument): exactly `12` perfect matchings; all `12` complement $2$-factors are single Hamilton `12`-cycles ($t_0(F)=1, t_1(F)=0$ constant across all $2$-factors), so $G \in HU(3) \subset U(3) \subset SPU(3) \subset PU(3)$.
- Matching-coveredness: all `18/18` edges of $G$ are covered by its `12` perfect matchings; all `16/16` edges of $H$ are covered by the `8` perfect matchings avoiding $\{(4,9),(10,11)\}$.
- Every explicit matching, Hamilton cycle edge list, automorphism $\sigma$, and Case 2/3 edge-coverage list in `PROOF.md` L60–79 verified verbatim.

Manual verification of the star-product description (`K_{3,3} * K_{3,3}` with cut edges `(2,7)` and `(3,8)` subdivided by `10,11` and joined by `(10,11)`) and Case 1–3 proofs: exact, zero gaps.

## 3. Author `verify.py` Audit & Run

Command: `.venv/bin/python -B -W error -u targets/als-1002.1033-near-bipartite-pu3/verify.py`
AST audit: `lines=218`, `floats=[]`, `divs=[]`, `imports=[]`, `bad_names=[]`. Exit status: `0`.

Output: `12-vertex cubic graph G verified: 3-vertex-connected, girth=4, near-bipartite (G & H matching-covered)` / `All 12 perfect matchings enumerated: all 12 complement 2-factors are single Hamilton 12-cycles` / `ALL CHECKS PASSED`.

## 4. Minor Non-Blocking Notes

None. (Zero discrepancies in primary statement, numbering, proof, or verifier.)
