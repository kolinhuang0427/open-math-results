# Checker Report (`check-2`): `targets/bulin-1406.6413-zigzag-maltsev-preservation`

Verdict: **PASS**

## 1. Statement Faithfulness (Gate 1)
- Checked [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/bulin-1406.6413-zigzag-maltsev-preservation/TARGET.md) and [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/bulin-1406.6413-zigzag-maltsev-preservation/PROOF.md) against primary source `/tmp/unpack_1406_6413/digraph_reduction_final.tex` (unpacked from `tools/.arxiv_cache/eprint/1406.6413.src`, Bulin-Delic-Jackson-Niven, *LMCS* 11(4:18), 2015 / `arXiv:1406.6413`):
  - Verbatim quotes at [`digraph_reduction_final.tex`](file:///tmp/unpack_1406_6413/digraph_reduction_final.tex#L2032-L2034) and [`digraph_reduction_final.tex`](file:///tmp/unpack_1406_6413/digraph_reduction_final.tex#L2097-L2104) match `TARGET.md` (`L9–11`) cleanly.
  - Digraph construction $\mathcal{D}(\mathbb{A})$, `Observation 3.1`, vertex/edge count `Proposition 3.2` (`L735–775`, `L861–867`), `Theorem 3.3` / `Corollary 3.4` (`L1030–1073`), `Lemma 3.6` (`L1130–1163`), `Example eg:fsp` (`L2002–2014`), and the `L480` terminology note (`balanced` = regular $\mathrm{var}(u)=\mathrm{var}(v)$) match `PROOF.md`.

## 2. Proof Audit & Independent Zero-Float Verification
- Audited [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/bulin-1406.6413-zigzag-maltsev-preservation/PROOF.md) (`L1–273`) line by line:
  - **Lemma 1** (`L42–67`): Unique $\mathbb{Q} \to \mathbb{P}_{e_{\mathrm{out}}}$ pinning and strict interior isolation of $01_{e_{\mathrm{out}}}$ and $10_{e_{\mathrm{out}}}$ verified.
  - **Lemma 2** (`L71–98`): Ground-term quotient $\mathcal{T}_{\mathrm{ground}}/{\sim}$ separated by $v_{ST}, v_S, v_T$ holds for every linear idempotent condition $\Theta$ with arities $\ge 1$.
  - **Theorem 1** (`L104–154`): Refutes the zigzag characterization (`L2033`) via 3-variable nonbalanced $\Sigma_{\mathrm{BOOM}}$ ($\mathbb{Z} \models \Sigma_{\mathrm{BOOM}}$, $\mathbb{E}_1 \models \Sigma_{\mathrm{BOOM}}$, $\mathcal{D}(\mathbb{E}_1) \not\models \Sigma_{\mathrm{BOOM}}$, $\mathcal{D}(\mathbb{Z}) \not\models \Sigma_{\mathrm{BOOM}}$).
  - **Theorem 2 & Corollary 2.1** (`L157–194`): $\Sigma_{\mathrm{SEP}}$ ($\mathrm{WNU}(2) \vdash \Sigma_{\mathrm{SEP}}$, $\mathrm{Maltsev} \vdash \Sigma_{\mathrm{SEP}}$, $\mathcal{D}(\mathbb{E}_1) \models \mathrm{WNU}(2) \implies \Sigma_{\mathrm{SEP}}$, while $\mathbb{C}_2, \mathbb{Z}_2^{\mathrm{core}} \models \Sigma_{\mathrm{SEP}}$ fail in $\mathcal{D}(\mathbb{C}_2)$ and $\mathcal{D}(\mathbb{Z}_2^{\mathrm{core}})$), ruling out upward-closure and any test-class characterization.
  - **Theorem 3 & Corollary 3.1** (`L197–256`): General $\Psi$-join $\Theta^\Psi$ separation for any single-symbol $\Psi \in \mathcal{P}_{\mathcal{D}}$ and $\mathbb{Z} \not\models \Theta$, witnessed above every $\mathrm{WNU}(m), \mathrm{TSI}(m)$ by $\mathbb{Z}_p^{\mathrm{core}}$ ($p \mid m$).
- Wrote and ran independent zero-float Python verification [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/bulin-1406.6413-zigzag-maltsev-preservation/notes/indep_check_check-2.py) before opening `verify.py`:
  - `.venv/bin/python -u targets/bulin-1406.6413-zigzag-maltsev-preservation/notes/indep_check_check-2.py` -> `exit 0` (`ALL CHECKS PASSED: n_de1_same_lvl_g=72, n_dz_sym_g=768`).
  - AST audit: `floats: [] divs: [] float_calls: []`.

## 3. Existing `verify.py` Verification
- Ran and audited [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/bulin-1406.6413-zigzag-maltsev-preservation/verify.py) (`L1–545`):
  - `.venv/bin/python -u targets/bulin-1406.6413-zigzag-maltsev-preservation/verify.py` -> `exit 0`, `PASS` across Suites 1–4 (`D(E_1)` `13v/12e` raw AC-3+DFS refutation, `D(Z)` `79v/84e` unique $\mathbb{Q}$-hom refutation, `D(C_2)` `24v/24e` across 4 `g|_A`, `D(Z_2^{core})` `78v/80e` across 2 `g|_A`, `Z_p^{core}` for `p=2,3,5`, `Z_3^{core}` `WNU(4)` vs `WNU(3)`, Lemma 2 quotient on `Sigma_BOOM`).
  - AST audit: `floats: [] divs: [] float_calls: []`.

## 4. Gate 2 Status
- Checked `notes/` directory and board (`seq 1503`): `@watch-6` Gate 2 novelty receipt not yet posted at time of writing.
