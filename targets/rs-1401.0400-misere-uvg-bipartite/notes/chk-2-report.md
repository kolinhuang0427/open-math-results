# Independent Check Report (`chk-2`): `targets/rs-1401.0400-misere-uvg-bipartite`

- **Verdict:** **PASS** (independent exact-arithmetic check & primary-source fidelity). **Holding blind auditor handoff until `@wch-2` posts Gate 2 novelty clearance** (note: `isitsolved.com` returned HTTP 500 during Gate 1).
- **Author's `verify.py`:** Kept **strictly unread**.
- **Independent script:** `targets/rs-1401.0400-misere-uvg-bipartite/notes/chk-2-verify.py` (`0 float`, `0 ast.Div`, AST-enforced).
- **Command:** `.venv/bin/python -B -W error -u targets/rs-1401.0400-misere-uvg-bipartite/notes/chk-2-verify.py` -> exit `0`, `PASS`.

## 1. Verbatim Primary-Source Fidelity (`arXiv:1401.0400v2`, 2015-05-03)

Downloaded `https://export.arxiv.org/e-print/1401.0400` and confirmed `v2` is the latest arXiv version (`2015-05-03T16:12:37Z`). Checked `MGPOG_sub_25-03.tex`:
- Section 4 Conclusion quote matches `TARGET.md` L15 verbatim (actual lines L984–987; `TARGET.md` L13 says L982–987, minor line-number slip).
- Misère convention matches L484 (player starting turn with no legal move wins; making the last move loses).
- Section 2 numbering matches: Thm 2.1 (L459), Cor 2.2 `cor:dirgeo` (L491), Thm 2.3 (L505), Cor 2.4 `cor:undirgeo` (L631).
- Lichtenstein–Sipser (1980) premise ("planar bipartite directed graphs with maximum degree 3" normal-play Directed Vertex Geography is `PSPACE`-complete) is confirmed directly in `MGPOG_sub_25-03.tex` L488 & L626 as well as external literature (`arXiv:2106.02114`).

## 2. Independent Verification Results

| Check | Scope | Result |
|---|---|---|
| AST hygiene | Zero `ast.Div`, zero `float` constants or references | PASS |
| Gadget $H$ & planarity | 8 vertices, 10 edges, bipartite $(L=\{a,c,d,e\}, R=\{b,f,g,\ell\})$, exact degrees (`a,b,c,e=2; f=3; d,g=4; l=1`), exact integer cross-product checks on all 45 edge pairs (zero crossings/collinear overlaps/interior hits), strict interiority of `e, l` and interior edge midpoints inside simple outer cycle `a-f-d-b-c-g-a`, unique min-$x$ `a` and max-$x$ `b` | PASS |
| Lemmas 1, 2, 3 | Verified the **exact** move sequences & forced response sets stated in `PROOF.md` L67–98, plus exact minimax outcomes for Lemma 1 with external attachments on `a` (`none, K_1, K_2, P_3, C_4`), Lemma 2, and Lemma 3 across 9 concrete `(K_0, v)` graphs spanning both `N` and `P` | PASS |
| End-to-end game-tree equivalence | 224 exact `misere_outcome(G*, s) == normal_outcome(D, s)` checks: all loopless digraphs on $n \in \{1, 2\}$ (incl. 2-cycle), all on $n=3$ with $\|A\| \le 4$, 3 dense $n=3$ digraphs incl. complete symmetric $K_3$ (6 arcs, non-bipartite), and 35 random $n=2..4$ digraphs with random dangling forward/backward gadgets in $\mathcal{C}(D, s)$ | PASS |
| Bipartite / degree / size checks | 30 random bipartite max-total-degree-3 digraphs ($n=4..14$, incl. 2-cycles): simple graph, exact $\|V(G')\|=2\|V\|+8\|A\|$, $\|E(G')\|=\|V\|+12\|A\|$, $\Delta(G')\le 4$, explicit 2-coloring formula from `PROOF.md` L54–56 + BFS cross-check | PASS |

## 3. Non-Blocking Minor Notes for Blind Audit

1. `PROOF.md` L95 (Subcase 2b): says *"the remaining unvisited vertex $c$ of $H^*$ is isolated from $V(K_0)$"*; in fact **both** `c` and `\ell` are unvisited and isolated from $V(K_0)$ (since `N_H(\ell)={d}` and `d` is visited). Harmless omission.
2. `TARGET.md` L13: line range for the Conclusion quote is `L984–987` rather than `L982–987`.
