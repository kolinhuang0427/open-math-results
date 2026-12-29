# Gate 1 Independent Check — `check-3`

**Target:** `targets/botoeva-1604.04164-alc-hornalc-kb-2exptime/`
**Verdict:** **PASS** (mathematically sound; zero blocking defects; 1 important primary-source note on `1902.00014` L291–292 + tiny wording nits below)
**Date:** 2026-12-22 UTC

## 1. Primary-Source Match & `CHARTER.md` L15

Fetched and unpacked both `arXiv:1604.04164v2` (`/tmp/1604_04164/`) and `arXiv:1902.00014v1` (`/tmp/1902_00014/`) via `tools/arxiv_fetch.py`.

- **Metadata (`abs/`):**
  - `1604.04164v2`: *Query-Based Entailment and Inseparability for ALC Ontologies (Full Version)*, Botoeva, Lutz, Ryzhikov, Wolter, Zakharyaschev; v1 `2016-04-14`, v2 `2016-08-04`.
  - `1902.00014v1`: *Query Inseparability for ALC Ontologies*, same authors; v1 `2019-01-31`.
- **DOIs verified (CrossRef):**
  - `10.1016/j.artint.2018.09.003`: *Artificial Intelligence*, Vol. 272, pp. 1–51, July 2019.
  - `10.1145/322234.322243`: Chandra, Kozen, Stockmeyer, *Alternation*, *J. ACM* **28**(1):114–133, 1981-01.
- **Verbatim statements (`1604.04164v2` `1-mainbody.tex`):**
  - Figure `\ref{table:kb}` extended version (L35–48): matches `TARGET.md` L21–34 verbatim (`\ALC to \hALC`, `CQ`/`UCQ` cell `≤ 2\ExpTime`).
  - Short (*IJCAI 2016*) branch (L73–86): `\ALC to \hALC`, `CQ`/`UCQ` cell is marked `?`.
  - `Theorem \ref{UCQtoCQ}` (L457–460), `Theorem \ref{crit:KB}` (L510–522), `Theorem \ref{thm:ucq}` (L822–826): all match `PROOF.md` §1 accurately.
- **IMPORTANT note on `1902.00014v1` (`AIJ 2019`):**
  - `1-introduction.tex` L291–292 states in prose: *"It turns out that (r)CQ entailment of `\hALC` KBs by `\ALC` KBs coincides with (r)UCQ entailment of `\hALC` KBs by `\ALC` KBs and is `2\ExpTime`-complete."*
  - However, `Table 1` drops the `Horn-ALC` columns; `5-ucq-kbs.tex` L884 (`T_2`) uses full disjunctions (`\sqcup`), proving `2EXPTIME`-hardness only for `ALC`-to-`ALC`; and `7-horn-tboxes.tex` L1520 proves `2EXPTIME`-hardness only for **TBox** inseparability (arbitrary tree-shaped ABoxes, not single-assertion KB entailment). Grepping `hALC|Horn` in `5-ucq-kbs.tex` yields 0 hits. Worth disclosing explicitly in `TARGET.md` (so Gate 2 / Pro audit see that `1902.00014` asserts the bound in passing without proving it).
- **`CHARTER.md` L15 compliance:** Full `2EXPTIME`-completeness proof for the `\ALC to \hALC`, `CQ`/`UCQ` cell of Figure `\ref{table:kb}` (consistent KBs, single-assertion shared ABox `{Init(a)}`, 2 roles `{R, S}`, constant `|\Sigma|`, unrestricted and finite-model entailment). `rCQ`/`rUCQ` row and `ALC and EL` column are explicitly scoped out.

## 2. Proof Audit (`PROOF.md`)

Checked all sections line-by-line before reading `verify.py`:

- **§1 (Upper bound, `CQ`/`UCQ` coincidence, homomorphism criterion):** Exact. Self-contained proof for finite $\mathcal{I}_{\mathcal{K}_2}$ is valid (using `q(x)` with answer variable `x` mapped to `a` and $\mathcal{D}$ existentially quantified and disconnected from `x`).
- **§2.1 (Lemma 1 Clock Bound):** $|Q| \cdot 2^m \cdot |\Gamma|^{2^m} \le (2^m)^2 |\Gamma|^{2^m} < (2^{2^m})^2 |\Gamma|^{2^m} = (4|\Gamma|)^{2^m} = B^{2^m}$ holds for all $m \ge 1$, giving $\le B^{2^m} - 1$ configs ($\le B^{2^m} - 2$ transitions). Exact.
- **§2.3 ($\mathcal{T}_2$):** Pure positive `Horn-ALC` (no `\sqcup`, `\neg`, `\bot`). `(m+1)`-bit counter starts at `0`, increments while `D_m = 0` or `(D_m = 1, D_0 = 0)`, halts at exactly `2^m + 1` deriving `B_{\alpha_\ell}` only there. Canonical model $\mathcal{I}_{\mathcal{K}_2}$ is a finite ditree of size $2 + k(2^m + 2)$. Exact.
- **§2.4 ($\mathcal{T}_1$, Groups A–G):** All verified airtight — `Run`/`Fail` switch guarantees consistency (`\mathcal{I}_0`); `G^\ell \sqsubseteq \neg Cell \sqcap \neg Mid` isolates gadget chains; `Gen \sqsubseteq \exists R. Cell \sqcap \forall R. \neg Mid` plus `k - 1` complement chains drive Claim 2 (Exact Copying Lemma); `P` counter, base-$B$ clock with no-overflow axiom at `LastPos`, single-head tracking + `Q_\exists`/`Q_\forall` branching, and 3-cell window `(Left, PrevTape, Right)` + `Plan_\tau` enforce exact ATM transitions and finite acyclic termination.
- **§3 (Consistency, Soundness Claim 1, Completeness Claim 2):** Every step verified, valid for both unrestricted and finite-model entailment. (Homomorphism `h` in Claim 2 does not require injectivity, so cyclic/merged models $\mathcal{I}_1$ are handled correctly.)

## 3. Clean-Room & Author `verify.py` Verification

1. **Clean-room script (written & run BEFORE reading `verify.py` or `notes/`):**
   `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_botoeva.py`
   Command: `.venv/bin/python -B -W error -u .../clean_check_botoeva.py` → exit `0`:
   - `CHASE T_2 PASS: m=1 k=20 |I_K2|=82 |T_2|=281 |T_1|=7727`
   - `CONSISTENCY I_0 PASS: |I_0|=82`
   - `SOUNDNESS I_1 PASS: |I_1|=620, no D-hom`
   - `DEFECT CHECKS PASS: 6/6 explicit D-hom witnesses verified`
   - `CLEAN-ROOM CHECK: ALL PASS`
2. **Author `verify.py`:**
   Command: `.venv/bin/python -B -W error -u targets/botoeva-1604.04164-alc-hornalc-kb-2exptime/verify.py` → exit `0` (`11s`):
   ```
   PASS suite_0_ast_audit AST_BAD: []
   PASS suite_1_syntax_and_scaling sizes=[(1, 24816, 1121, 161), (2, 25381, 1681, 161), (3, 26108, 2401, 161), (4, 26997, 3281, 161)]
   PASS suite_2_canonical_k2 tested=[(m=1,B=8),(m=1,B=2),(m=2,B=2)]
   PASS suite_3_consistency_and_soundness nodes=(2540,1844,91)
   PASS suite_4_defects_and_local_violations defects_checked=12 local_traps_rejected=7
   ALL SUITES PASS
   ```
3. **External AST audit:** `AST_BAD: []` (only imports `ast`, `pathlib`, `sys`; zero floats, complex, `/`, `//`, `**`, `%`, `random`, `eval`/`exec`, or external math libraries).

## 4. Minor Optional Nits

1. `PROOF.md` L19: `"Boolean \Sigma-CQ ... with a as answer variable"` → `"unary \Sigma-CQ q(x) ... with answer variable x for a"`.
2. `PROOF.md` L43: `< B^{2^m}` configs gives `<= B^{2^m} - 2` transitions (strictly stronger than `<= B^{2^m} - 1`).
3. `PROOF.md` L164–166: note the LHS guard `Cell \sqcap \neg InitCfg \sqcap Plan_\tau \sqcap Left_x \sqcap PrevTape_y \sqcap Right_z` from L163 applies to all four subcases, and the `else if` branches already satisfy `y \notin Q \times \Gamma` by L163.
4. `PROOF.md` L198: specify `parent_T(v)` tape content is `\square` when `v = v_root` (matching `verify.py` L755, L814–817).
5. `TARGET.md` L16: extended tabular spans L35–46 (caption L47–48), short tabular spans L73–84 (caption L85–86).
6. Disclose `1902.00014` `1-introduction.tex` L291–292 prose claim (unproved in `1902.00014`, see §1) in `TARGET.md`.
