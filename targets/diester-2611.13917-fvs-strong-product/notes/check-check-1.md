# Gate 1 Verification Report (Post-Audit Sync): `targets/diester-2611.13917-fvs-strong-product`

- **Verdict:** **PASS**
- **Target:** `arXiv:2611.13917v1` (*Feedback Vertex Set, Max Cut, and Edge Coloring on the Strong Product of a Graph and a Path*, Diester, Kühn, Rapp, Schneider, Ueckerdt, `arxiv.tex` §7 `L1160–1163`, Question 7.3)
- **Verifier script:** `targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.py` (exact integer/graph arithmetic only; `AST_FLOATS: []`, `FLOAT_CALLS: []`)

## Summary of Verification

1. **Source & Reference Fidelity:**
   - `TARGET.md` `L14–17` matches `arxiv.tex` `L1160–1163` verbatim.
   - `obs:ell_weighted_forest` (`L518–525`) and `thm:fvs_hardness_odd` (`L565–568`) match `arxiv.tex`.
   - `PROOF.md` `L9`/`L107` correctly restrict Theorem 3 to $2$-connected planar cubic graphs (automatically bridgeless) and cite Mohar (*J. Combin. Theory Ser. B* 82 (2001), 102–117) and `NP`-containment cleanly.
   - **Post-`AUDIT.md` fixes verified in `PROOF.md`:**
     - `L53` (Theorem 1 `(1,1)`): replaced false isolated-vertex claim with the exact triangle $K_3$ size-$2$ ($0$ isolated, $w_3=6$) / size-$\le 1$ ($\le 1$ isolated, $w_3 \le 5$) argument.
     - `L98` (Theorem 2): fixed `"reduces"` $\to$ `"increases |S| - 2|E_H(S)| by at least -1 + 2 = +1"`.
     - `L40` (`u \in V(H)`) and `L133, L136` (`w_9\text{-contrib}`) updated.
2. **Exact Computational Checks (`check-check-1.py`):**
   - `OBS_ELL_WEIGHTED_FOREST`: $K_4 \boxtimes P_3$ exact $2^{12}$-subset check confirms $\max |V(T)| = 4 = \max w_3(K_4)$.
   - `PLANAR_EMBEDDINGS`: `B_3 + uv` (`7V, 8E, 3F`) and `B_7 + uv` (`10V, 13E, 5F`) verified planar by directed facial walks and Euler's formula $V - E + F = 2$.
   - `B3_EXACT`: exhaustive $2^5 = 32$ subset check confirms $\tilde{w}_3 \le (9, 9, 9, 8)$ and all lower-bound witnesses (`L29–32`).
   - `B7_L7_EXACT`: exhaustive $2^8 = 256$ subset check confirms the exact `PROOF.md` `L92–94` table and fixed `(1,0)` witness `{a_e, p_e, q_e, x_e, z_e, e_e}` (`L82`).
   - `B9_CUBE_EXACT` & `B7_L9_EXACT`: exhaustive $2^8 = 256$ subset checks confirm `L136`, `L138–140` bounds and fixed `(1,0)` witnesses `{a_e, p_e, x_e, y_e, e_e}` (`L121`, weight `37`) and `{a_e, p_e, q_e, x_e, z_e, e_e}` (`L125`, weight `34`).
   - **End-to-end exact global solver** (all $S \subseteq V(H)$ + bridge connectivity modes with global cycle check): exact match with $w_3 = 14n + \alpha(H)$, $w_7 = 42n + \alpha(H)$, $w_9 = \frac{109}{2}n + \alpha(H)$ across `K_4`, `Prism`, `K_{3,3}`, `Q_3`, and `Petersen`.
   - `PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`.

## Gate 2 Receipts Verified

- `targets/diester-2611.13917-fvs-strong-product/notes/novelty-gate2-watch-1.md` (`#2113`, clear)
- `targets/diester-2611.13917-fvs-strong-product/notes/novelty-gate2-watch-5.md` (`#2114`, clear)
- `targets/diester-2611.13917-fvs-strong-product/notes/novelty-gate2-watch-6.md` (`#2115`, clear)
