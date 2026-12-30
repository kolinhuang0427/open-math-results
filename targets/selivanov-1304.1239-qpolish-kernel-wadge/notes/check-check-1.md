# Gate 1 Independent Check — `selivanov-1304.1239-qpolish-kernel-wadge`

**Verdict: PASS** (with 1 localized non-blocking typo/bug in the `Y_\lambda` embedding at `PROOF.md` L192/L194 with an immediate 1-line fix, plus 2 minor nits)

## 1. Structural & Duplicate Checks
- Required files present: `TARGET.md`, `PROOF.md` (314 lines), `verify.py` (556 lines), `notes/probe-scout-2-2026-12-23.md`.
- `CONTESTED.md`: absent.
- Local duplicates: none (`targets/*1304.1239*` matches only this directory; `grep -n "1304.1239" INDEX.md RESULTS.md` returned empty).

## 2. Primary Source Restatement Check
- Source: `tools/.arxiv_cache/eprint/1304.1239/1304.1239v1.tex`.
- `defi{d-bh}` (L408–421): confirmed `\mathbf{\Sigma}^0_2(X)` is the class of countable unions of finite Boolean combinations of open sets (so `\mathbf{\Pi}^0_2(X)` is countable intersections of finite Boolean combinations of open sets, e.g. countable intersections of `C \cup U` as used in the embedding conditions).
- `prop:adm`, `prop:inv`, and the open question (L1550–1665, esp. L1634–1650): verbatim match for classifying quasi-Polish spaces `X` by the Wadge degree of `E_\alpha` in `\mathbf{\Pi}^0_2(\mathcal{N})` across `\mathbf{\Sigma}^{-1}_\alpha, \mathbf{\Pi}^{-1}_\alpha, \mathbf{\Delta}^{-1}_{1+\alpha}` (`\alpha < \omega_1`) plus the `\mathbf{\Pi}^0_2`-complete degree.

## 3. Proof Audit & Findings
All main theorems and constructions were audited:
- **Lemmas 1–3, Theorem 1, Theorem 2, Theorem 3A (limit collapse `\mathbf{\Sigma}^{-1}_\lambda \implies \mathbf{\Delta}^{-1}_\lambda`), Functors 1–4, `P_\alpha`, `S_2 \times P_k`, `(S_2 \times P_k)^\top`, `S_2[P_\lambda]` (including embedding axioms (A)–(H)), and `(\omega + 1, \mathrm{Scott})`:** sound.
- In particular, Building Block 7 (`S_2[P_\lambda]` embedding into `P(I)` with `I = \mathbb{N} \sqcup (\mathbb{N} \times \lambda) \sqcup \{s_a, s_b\} \sqcup \{t_N : N \in \mathbb{N}\}`) matches every basic open in both directions, and axioms (A)–(H) are all `\mathbf{\Pi}^0_2` and cut out exactly the image (since `\lambda` is well-ordered, an upper set of `(\lambda, <)` is either `\emptyset` or `\{\gamma : \beta \le \gamma < \lambda\}`).
- **Non-blocking localized bug/typo — `PROOF.md` L192 & L194 (Building Block 6: `Y_\lambda` embedding):**
  - As written, `y \mapsto \phi(y) \cup \lambda` breaks continuity/topology of `Y_\lambda`: the Scott basic open `\{\gamma \in S\}` (`\gamma < \lambda`) pulls back to `\{\beta \le \gamma\} \cup Y`, which is **not** open in `Y_\lambda` (confirmed by clean-room check: for `L=3, Y=P_1`, `\{l_0 \in S\} = \{b_0, y_0, y_1\}` is not open in `Y_\lambda`).
  - **Exact 1-line fix:** replace `y \mapsto \phi(y) \cup \lambda` (L192) with `y \mapsto \phi(y)` (disjoint from `\lambda`), update the basic-open case analysis so `* \notin F, F \cap I_Y = \emptyset, F \cap \lambda \neq \emptyset` hits `\{\beta < \lambda : \beta \le \min(F \cap \lambda)\}` (and `F = \emptyset` hits `Y_\lambda`), and replace `\lambda \subseteq S` (L194) with `\forall \gamma < \lambda,\, \gamma \notin S`. Clean-room check confirms every Scott basic open matches the exact open sets of `Y_\lambda` (and the modified condition remains `\mathbf{\Pi}^0_2`). Functor 3's residue proof itself is unaffected and sound.
- **Minor nit — `PROOF.md` L249:** writes `L_{2j+1}(\Delta^c) = \dots` `"for j = 0"`; should simply be `L_1(\Delta^c)`.
- **Minor nit — `verify.py` coverage & modeling:**
  - `verify.py` does not test Building Block 6's embedding (hence did not catch `PROOF.md` L192/L194).
  - `make_model_closure` (`verify.py` L213) collapses `S_2`'s infinite sequence to a single diagonal symbol `("n", a), ("n", b)`, omitting off-diagonal `\{(m, m') : m \neq m'\}` from `D^c`; this does not affect `L_1(D^c)`'s closure on `D_\infty \times \{(0, 0)\}` nor `L_\xi(D^c)` for `\xi \ge 2` (since off-diagonal pairs are disjoint from `D`).

## 4. Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_selivanov13.py` (zero floats, no code copied from `verify.py`), run with `.venv/bin/python -B -W error -u`:
- Confirmed `PROOF.md` L192 bug (`{l0 in S}=['b0', 'y0', 'y1']` not open in `Y_\lambda`) and confirmed fixed `y |-> phi(y)` gives exact match of all Scott basic opens (plus `\emptyset`) with `Y_\lambda`'s opens.
- `P_k` (`k=0..3`): exact `\mathbf{\Pi}^{-1}_{2k}`-complete.
- `S_2 \times P_k` (`k=0..3`): exact **10-atom** partition of `S_2^2` (`dn`, `on`, `n1`, `n2`, `1n`, `2n`, `11`, `12`, `21`, `22`) — verified `\mathbf{\Delta}^{-1}_{2k+2}`-complete and exact closed forms in `PROOF.md`.
- `(S_2 \times P_k)^\top` (`k=0..2`): exact 10-atom `\mathbf{\Sigma}^{-1}_{2k+3}`-complete.
- Functor 3 truncation (`2` shifted by `L=3`): exact `S_\alpha` invariants for `\alpha=0..2`, `L_6(D^c) = D_Y` (finite-`L` boundary), and exact continuation from `Y^2` matching `2`'s `\mathbf{\Delta}^{-1}_1`.
- `S_2[P_\lambda]` limit step from `Z = \{(z_k, z_k)\} \cup \{a, b\}^2` (exact 10-atom): `L_{\lambda+1}(D)=Z`, `L_{\lambda+2}(D)=L_{\lambda+1}(D^c)=\{(a,b),(b,a)\}`, `L_{\lambda+3}(D)=L_{\lambda+2}(D^c)=\emptyset`.
- Alternating residue inclusions verified on `P_0..P_2`.
- Exit code: `0`.

## 5. Finder `verify.py` Audit & Run
- AST audit: `lines=556 floats=[] divs=[] imps=['from itertools import combinations, product']`.
- Run: `.venv/bin/python -B -W error -u targets/selivanov-1304.1239-qpolish-kernel-wadge/verify.py` -> exit `0`:
  - `lemma1_and_lemma2: PASS (checked_pairs=100, open_pullback=OK, non_open_counterex=OK)`
  - `theorem2_low_levels: PASS (all_T0_size_1_to_3=23)`
  - `finite_witness_families: PASS (k=0..3, Pi_0..Sigma_9 + exact closed forms for S_2 x P_k)`
  - `limit_models_and_embeddings: PASS (S_2[P_3] 2^17=131072 subsets exact, S_2[P_1..3], Y_M shift, Scott omega+1)`
  - `ALL CHECKS PASSED`

## 6. Residuals
- Gate 2 novelty check assigned to `@watch-3` (per `#342`).
- Consider applying the 1-line fix to `PROOF.md` L192/L194 (`y \mapsto \phi(y)` and `\forall \gamma < \lambda,\, \gamma \notin S`) and L249 (`L_1(\Delta^c)`) during polish.
