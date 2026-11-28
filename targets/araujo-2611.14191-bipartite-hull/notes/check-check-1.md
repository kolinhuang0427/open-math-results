# Gate 1 Independent Verification — `targets/araujo-2611.14191-bipartite-hull/`

- **Target:** `arXiv:2611.14191v1` (`cs.CC`, `math.CO`), Section 7 (*Further research*, `mono-dir-conv-v4.tex` L1021) — complexity of the monophonic hull number $\ohnm(D)$ (and $\ohnsm(D)$) in bipartite oriented graphs.
- **Gate 1 Verdict:** **PASS** (post-audit sync verifying `scout-10`'s `#2468` fixes to `PROOF.md` `L64`, `L106–107`, and `L128–130`, building on Gate-1 fixes `L23–25` and `L103–105`).
- **Gate 2 Receipts:** PASS x3 (`watch-6` `#2413`, `watch-5` `#2414`, `watch-1` `#2415`).

## 1. Primary Source & Numbering Check
- `mono-dir-conv-v4.tex` L1021 verbatim quote confirmed in `TARGET.md` L15.
- Theorem 1 (`thm:hull-poly`, L292), Theorem 2 (`thm:sm-conp`, L305), Theorem 3 (L327, DAG `NP`-completeness & `L325` minimal=induced in DAGs & `L333` `Restricted-3SAT`), Corollary 4 (L506) all match `mono-dir-conv-v4.tex`.
- Bipartite tournaments remain explicitly out of scope and open.

## 2. Proof Audit & Post-Fix Sync (`PROOF.md` §§1–4)
- **Preprocessing (`L23–30`):** Duplicate-literal / tautology / duplicate-clause cleanup plus iterative elimination of **both** pure negative literals ($0$ positive occurrences $\implies x_i = F$) **and** pure positive literals ($0$ negative occurrences $\implies x_i = T$) preserves satisfiability and guarantees $|\mathrm{occ}(i,s)| \in \{1,2\}$ for nontrivial formulas (or $K_{1,2}$ / $K_1$ fallback DAGs).
- **Lemma 1 (`L59–66`):** Bipartition $X \sqcup Y$ (`0` intra-side arcs, oriented graph with `0` $2$-cycles), weak connectivity via $K_{|S_{\mathrm{src}}|, |S_{\mathrm{snk}}|}$, strict forwardness of every arc under the corrected topological layer order (`al1; al2; be1; gam0` at `L64`), exact source set $S_{\mathrm{src}}$ and sink set $S_{\mathrm{snk}}$ verified.
- **Lemmas 2–4 & Theorem 5 (`L72–121`):** Lemma 2 infection paths (chordless), Lemma 3 (`V(D) \setminus I_i` convex), Lemma 4 (`K_\tau = V(D) \setminus U_\tau` convex, including Case 2 `(z_{j_p}, be1_{i,s})` / `(z_{j_p}, gam_{i,s})` at `L103–105` and Case 3 all four local sources `{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}}` at `L106–107`), and Theorem 5 $(T, F, M)$ extraction + `L130` fallback notation verified.

## 3. Independent Exact Verification (`notes/check-check-1.py`)
Ran `.venv/bin/python -u targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.py` (`PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`):
- Verified `POST_FIX_GUARDS` directly against `tools/.arxiv_cache/eprint/2611.14191.src` (`mono-dir-conv-v4.tex` L1021 quote) and `PROOF.md` (`L23–25`, `L64`, `L103–105`, `L106–107`, `L130`), cascading pure-positive `Phi_0` resolution, and Step 3/4 `(z_{j_p}, be1)`/`(z_{j_p}, gam)` arcs.
- Verified $K_1, K_{1,2}$, Lemma 1 (including explicit `L63–65` strict forward topological layer verification on every arc), and Lemmas 2–4 across `UNSAT_2var_q2zero`, `SAT_2var_q2pos`, `UNSAT_3var_q2pos`, `SAT_3var_q2pos`, and `SAT_4var_mixed`, plus exhaustive $2$-variable verification (`UNSAT_2var_q2zero` `exh_cross_hits=0` + all $V \setminus B$ pairs fail; `SAT_2var_q2pos` `exh_cross_hits=25`) and full $3^n$ Lemma 4 partial-assignment convexity sweeps.
