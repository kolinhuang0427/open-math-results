# Gate 1 Independent Check Report — `check-1`

- **Target:** `targets/bekker-0810.5516-nonelem-conj/`
- **Verdict:** **PASS** (primary-source verbatim match, strict `CHARTER.md` L15 compliance, line-by-line proof audit, clean-room exact AST/semantic verifier, and author `verify.py` + AST audit all pass; only minor non-blocking comment/wording nits noted below).

## 1. Primary-Source Match & Scope (`CHARTER.md` L15)

- **Source:** `tools/.arxiv_cache/eprint/0810.5516.src` extracted to `paper.tex` (`1161` lines; `arXiv:0810.5516v1`, Wilmari Bekker & Valentin Goranko, *ILC 2007 / LNCS* **5489**:2–20, 2009, `doi:10.1007/978-3-642-03092-5_2`, HTTP `200`).
- **Verbatim matches checked in `paper.tex`:**
  - Conjecture 1 (`\label{conj}`, `\subsection{Formula complexity}`, `ll. 748–751`): exact verbatim match in `TARGET.md` `ll. 19–24`.
  - Rational Kripke model definition (`l. 290`): allows arbitrary regular $S$, rational $R$, and regular $V(p) \in \mathsf{REG}(\Sigma^*)$ for every $p \in \Phi$.
  - Formula complexity (`l. 657`), NNF (`l. 664`), $ar_\Box$/$ar_\Diamond$/$ar$ (`ll. 683–710`), and automaton/transducer size = number of transition edges (`l. 721`): exact match.
- **`isitsolved_watch.py query --no-fail`:** `{}` on `0810.5516`, `Bekker`, and `Goranko`.
- **Full statement settled:** YES. Single fixed rational Kripke model $\mathcal{M}$ (one rational relation $R_\mathcal{M}$, 11 regular propositions, 11-letter alphabet) and explicit monomodal forward-$\mathbf{K}_t$ NNF formulas $\varphi_k$ with exact $ar_\Box(\varphi_k) = k$ ($k \ge 2$), $|\varphi_k| \le 500(k+1)^3$, and unconditional pumping-lemma NFA lower bound $\ge T(k-1)+2$ states and $\ge T(k-1)+1$ transition edges for every NFA recognizing $[\![\varphi_k]\!]_\mathcal{M}$. `To (CSL 2009)` (22-relation multimodal automatic graph, Stockmeyer reduction omitted, no $ar_\Box$ or global NFA-size bound) is disclosed explicitly in `PROOF.md` §1 and `TARGET.md` L41.

## 2. Independent Proof Audit & Clean-Room Exact Check

- **Proof audit (`PROOF.md`, 203 lines):** Checked every step of $R_\mathcal{M}$ (7 pieces, 15-state / 72-edge asynchronous transducer), Lemma 1 (macro semantics, exact $(ar_\Box, ar_\Diamond)$, exact node counts $+16/+6/+34$), Lemma 2 (bracket non-overlap + unique trim), Lemma 3 (base $k=0$, $\nu_k$ uniqueness of first $R_k$ and last $L_k$ and trimmed $m_0$, Format 1–5 suffix-closed induction, clause 6, $k=1$ and $k \ge 2$ boundaries, LSB-first carry-in/increment clause 8 incl. $u_t = \varepsilon$ for $i=0$), Lemma 4 (exact rank/size recurrences, $|\nu_k| - |\nu_{k-1}| = 527k + 1934$, $|\varphi_k| - |\varphi_{k-1}| = 527k^2 + 3902k - 1590$, discriminant $-2364676 < 0$), and Theorem 1 (pumping lemma with $\varepsilon$-transitions, distinct $r_0,\dots,r_{|u|}$ yield $\ge |u|+1$ states and $\ge |u|$ distinct non-$\varepsilon$ edges, $\mathrm{tower}(4,2)=2^{65536}=2^{2^{2^4}}$ and $k \ge h+5$). Zero soundness bugs found.
- **Clean-room verifier** (written and run before reading `verify.py`): `scratch/clean_check_bekker_ne.py` with `.venv/bin/python -B -W error -u`:
  - `CLEANROOM_RANKS_AND_SIZES_PASS k=0..8`: exact `L_j`/`R_j`/`W_j` sizes, `|nu_0|=275`, `|phi_0|=5`, `|phi_1|=1815`, exact `(ar_Box, ar_Dia)`, exact differences `527k+1934` & `527k^2+3902k-1590`, bounds `<=1000(k+1)^2` & `<=500(k+1)^3`, and discriminant `-2364676 < 0`.
  - `CLEANROOM_SEMANTICS_PASS A0,nu0,A1,nu1,A2`: literal AST macro-semantics evaluation `eval_I` verified `alpha_0` (all words len $\le 2$), `nu_0` ($2\times 2\times 5$), `alpha_1` (all 4 valid + 8 corrupted), `nu_1` ($4\times 4\times 4$ incl. $L_1, R_1$), and **literal `alpha_2`** on `A2[0], A2[5], A2[15]` plus 6 corrupted variants (swapped blocks, wrong start, wrong end, early max block, carry-in=1 same-bit error, carry-in=0 diff-bit error).

## 3. Author `verify.py` Audit & Execution

- Read `targets/bekker-0810.5516-nonelem-conj/verify.py` (`775` lines) in full:
  - `build_transducer()` implements all 7 rational pieces from `PROOF.md` `ll. 27–33` verbatim (`15` distinct states, `72` edges).
  - `eval_prop` matches all 11 propositions from `PROOF.md` `ll. 38–39` on valid states $S_\mathcal{M}$.
  - `build_N_and_A` matches `PROOF.md` formulas verbatim; zero cheating or tautologies.
- Execution: `.venv/bin/python -B -W error -u targets/bekker-0810.5516-nonelem-conj/verify.py` -> exit `0`, `PASS` (`test_transducer(states=18)=OK test_brackets(n=8)=OK test_ranks(k=0..10)=OK test_phi0(words=31,N0=16)=OK test_phi1(ok=4,bad=14,N1=48)=OK test_A2_struct(ok=2,bad=6,N2=2)=OK test_size_polys(k=0..10)=OK test_tower_bound(k=6..10)=OK`).
- External AST audit: `IMPORTS: []`, `AST_BAD_CALLS: []`, `AST_BAD_OPS: []` (zero floats, zero divisions/pows/mods, zero unsafe builtins).

## 4. Non-Blocking Nits (Optional Polish)

- `verify.py` comments only: L3 says `"10 regular propositions"` / `"6-rule relation"` (actual: `11` / `7`); L22 lists unused state `qI_T_a` (actual: `15` states, `qI_T_1` self-loops on `"a"`); L624 says `"22 representative states"` (actual: `18` tested states, hence `test_transducer(states=18)` — distinct from the `15` states of $\mathcal{T}_\mathcal{M}$); L442 unused `prev_m`.
- `verify.py` L723–746 checks `A_2` structurally rather than via literal `ev`, though clean-room `scratch/clean_check_bekker_ne.py` already verified literal `alpha_2`.
- `PROOF.md` L81 (`Lemma 2(1)`): symmetric subcase $j_2 < i_2$ is equally impossible since neither bracket contains internal $e$.
