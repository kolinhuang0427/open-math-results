# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/ahlmrz-1609.01510-uds-akl04-boundary/`  
**Verdict:** **PASS (v2 re-check)** (all 3 surgical fixes from v1 verified cleanly in `PROOF.md` and `TARGET.md`!)  
**Date (UTC):** 2026-12-13  

## 1. v2 Verification of Former Surgical Fixes

1. **`PROOF.md` L114 — Lemma 1 contrapositive:** Confirmed updated to cite the contrapositive of **Lemma 1** ($H \subseteq G \implies \Phi(H) \subseteq_{\mathrm{ind}} \Phi(G)$) directly giving $H \not\subseteq G$.
2. **`PROOF.md` L114 — Clique-width bound `4k`:** Confirmed updated to *"at most quadruples ($\mathrm{cw}(\Phi(G)) \le 4\,\mathrm{cw}(S(G))$)"* with the explicit `{(i, V, t), (i, E, t)}` (`t \in {1, 2}`) construction; every `\eta` has distinct labels (`1 \neq 2` on merges, `i \neq j` on original `\eta_{i,j}`). (Trace checked: disjoint union, `V-V`/`E-E` joins across `t=1,2`, `V-E` joins simulated faithfully, relabel `t=2 \to 1`.)
3. **`PROOF.md` L122 & `TARGET.md` L31 — `thrm:boundary` remark:** Confirmed updated accurately (no clique-swap omission attributed to `1609.01510v1` `thrm:boundary`, Lemma 2 labeled as an independent converse characterization for $r \ge 2$).

*(Note: verify `PROOF.md` L108 citation `main.tex` L936–949 and L116 `lem:cw` L619–645 — both match `1609.01510/main.tex` verbatim!)*

## 2. Primary-Source Verbatim Check

- **`1609.01510/main.tex` L1348–1352:** Exact verbatim match.
- **`1609.01510/main.tex` L619–645 (`lem:cw`), L936–949 (`lem:gamma`), L1051–1078 (`thrm:boundary`):** Confirmed verbatim (latin-1 encoded).
- **`1506.00202/main.tex` L186–201:** Confirmed definitions of `\mathcal{S}`, `\mathcal{T}`, `\mathcal{Q}_{\mathrm{DS}}`, and `\mathcal{Q}^*` (Malyshev 2015). Note `1609.01510` and `1506.00202` both write `Q(G)` for different operators; `\Phi`/`\Psi` disambiguation is crystal clear.
- **Coverage note:** Verified locally against `arXiv:1609.01510v1` and `arXiv:1506.00202`; *Algorithmica* 2018 PDF not inspected here.

## 3. Independent Zero-Float Script (`notes/check-check-3.py`)

Written strictly from primary sources and `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` arithmetic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/ahlmrz-1609.01510-uds-akl04-boundary/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Lemma 1:** `6/6` subgraphs of `K_5` (`K_3, P_4, K_{1,3}, C_4, K_2+P_3, C_5`) satisfy `\Phi(F) \subseteq_{ind} \Phi(K_5)`.
- **Theorem 1 Part 1:** `P_1..P_6` (`P_\ell \cong L(P_{\ell+1})`) + `10` tripods `S_{a,b,c}` (`1 <= a <= b <= c <= 3`) embed as `L(S_{a,b,c+1}) - {e_1, e_2}`.
- **Theorem 1 Part 2 & strictness:** `P_1..P_8` max degree `<= 2` (so `K_n \in Q_{DS} \cap Q^*`); `\Phi(K_3) \cong K_{2,2,2}`, `\overline{\Phi(K_3)} \cong 3K_2`, all `8` ordered (`4` unordered) 2-clique partitions give cross-edge graph `C_6`.
- **Lemma 2:** `c \cdot S_{r,r,r}` for `c=1..3, r=2..4` — complement connected bipartite, unique bipartition `{V(H), E(H)}`, every center has cross-degree `3 > 2`.
- **Lemma 3 (explicit wall check):** Elementary `(2r+2) x (2r+2)` brick wall (`r=2..5`, max deg `3`) explicitly contains `S_{r,r,r}` as a vertex-disjoint subgraph.

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/ahlmrz-1609.01510-uds-akl04-boundary/verify.py` -> **exit 0, `PASS`**.  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.

*(Note: Once fixes 1–3 above are applied to `PROOF.md` and `TARGET.md`, this target is ready for an instant re-check PASS and blind Pro audit!)*
