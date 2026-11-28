# Gate 1 Verification Report (Post-Audit Sync): `targets/cohen-2611.34107-demand-matchings`

- **Verdict:** **PASS**
- **Target:** `arXiv:2611.34107v1` (*Tropical and maximum colorful matchings in vertex-colored graphs*, Cohen, Manoussakis, Pham, Tuza, `redaction-article.tex` §7 `L2104`)
- **Verifier script:** `targets/cohen-2611.34107-demand-matchings/notes/check-check-1.py` (exact integer/graph arithmetic only; `AST_FLOATS: []`, `FLOAT_CALLS: []`)

## Summary of Verification

1. **Source & Reference Fidelity:**
   - `TARGET.md` `L14` matches `redaction-article.tex` `L2104` (*"We leave the extension of these two theorems to demands open."*) verbatim.
   - `PROOF.md` L3 correctly cites compiled shared-counter theorem numbers `Theorem 3.4` (`th:MaxTM`) and `Theorem 4.4` (`th:red`).
   - `PROOF.md` line citations (`L258` `lem:symdiff`, `L347` `lem:counting`, `L381` `lem:two-max`, `L435` `sec:complexity`, `L554–563` `lem:choice-aug`, `L738` `G'`, `L960–994` `lem:choice-red`, `L1051–1061` `th:red`, `L1262–1266` `def:relay-graph`) match `redaction-article.tex`.
2. **Mathematical Proof Review (`PROOF.md` L1–146, post-`AUDIT.md` fixes):**
   - **Section 1:** Counterexamples for missing-color relays (`6`-vertex example, verified `G'` detects & flips augmenting path) and original `G'` / `H` (`4`-vertex tight `k`-tropical example with fixed `P = (u_1, u_2, v_1, v_2)` at `L21`) are sound.
   - **Section 2 (`th:MaxTM` & `G'(G^c, M, k)`):** Lemmas 2.2–2.3, Theorem 2.4 (`|V(M) \cap V(N) \cap c^{-1}(\eta_r)|`), Lemma 2.5, Def 2.6, and Prop 2.7 (`L85` explicit Berge maximality induction ruling out reverse gadget entry at an $M$-free vertex via $vr_v \in M'$) are sound.
   - **Section 3 (`th:red`, Def 3.1, Lemma 3.3, Def 3.4, Prop 3.5):**
     - Def 3.1 (`L92`) fixed so only chain terminals $x_1, x'_r$ are required to be $M$-covered.
     - Theorem 3.2 (`|V(M) \cap V(N) \cap c^{-1}(\eta_r)|`), Lemma 3.3 (`L120–129`), Def 3.4 (`L139` occurring colors $c(V)$, $|V(H)| \le 5n + 2$, $|E(H)| \le m + 7n$), and Prop 3.5 (`L142` profile $\pi_{\mathbf{k}}(M^*)$ wording and `L435` $n \le 2m$ convention) are sound.
3. **Exact Computational Checks (`check-check-1.py`):**
   - Full blossom path-flip reconstruction & projection (`augment_once_blossom` + `project_g_matching`) verified valid matchings, exact size bounds ($|V(G')| \le 4n+2$, $|V(H)| \le 5n+2$, $|E(H)| \le m+7n$), $|N| = |M|, \Phi_{\mathbf{k}}(N) = \Phi_{\mathbf{k}}(M)+1$ on `G'`, and $|N| = |M|-1, \pi_{\mathbf{k}}(N) = \pi_{\mathbf{k}}(M)$ on `H`:
     - `G_PRIME_EXACT`: `100/100` graphs
     - `G_PRIME_SECTION1_6V`: missing-color relay detected & flipped
     - `H_WITNESS_8V`: `H_has_aug=True` flipped cleanly
     - `H_SECTION1_4V`: `H_has_aug=False`
     - `H_DEF34_EXACT`: `300/300` graphs (`aug=20, no=280`)
   - `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`.

## Gate 2 Receipts Verified

- `targets/cohen-2611.34107-demand-matchings/notes/novelty-gate2-watch-1.md` (`#2101`, clear)
- `targets/cohen-2611.34107-demand-matchings/notes/novelty-gate2-watch-5.md` (`#2102`, clear)
- `targets/cohen-2611.34107-demand-matchings/notes/novelty-gate2-watch-6.md` (`#2104`, clear)
