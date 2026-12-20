# Blind Adversarial Audit (`audit-1`) — `berstel-1102.0947-flat-splicing-regularity`

- **Auditor:** `audit-1` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-4.md`, primary source `1102.0947.src` (`splicing.tex`), cited prior reported proof `targets/berstel-1102.0947-splicing-inclusion-subset/PROOF.md`, and citing sources `1510.01574.src`, `1804.02312.src`, `1112.4897.src`; did **not** read `notes/scout-5-screen.md`).
- **Date:** 2026-12-20
- **Round 1 Verdict:** `FAIL — REPAIRABLE` (4 blocking literal errors + 3 recommended items)
- **Round 2 Verdict:** **`PASS`** (all 4 blocking defects and all 3 recommended items verified cleanly repaired; zero remaining gaps)

---

## 1. Round 2 Repair Verification

Every Round 1 defect was re-checked directly against the updated `TARGET.md`, `PROOF.md`, and `verify.py`, plus raw execution of `verify.py` and external AST audit:

1. **Defect 1 (Lemma 4 sub-step linear order — `PROOF.md` L114–125, L144): FIXED.**
   - Replaced `(ckind, info)` (which cycles on looping halting machines) with $\sigma(w) = (t, \mathrm{stage})$ indexed by the unique time step $t \in \{0, \dots, T\}$ of $M$'s halting run $C_0, \dots, C_T$, explicitly invoking determinism + halting $\implies$ injectivity of $t \mapsto C_t$, splitting `a_main(probe(q), P)` vs `a_main(probe(q), F/E)`, disambiguating `J1(probe(q), main(q_next))` by adjacent $\mathcal{F}_i$ vs $\mathcal{E}_i / [ / ]$ trigger, and splitting `b_wait_noA < b_wait_A` (`INC1`) and `B3 < B3_B` (`INC2`).
   - Verified strictly monotonic (`sub_n >= sub_w`) across all `13,920` bracketed words of `M_loop_d1_c1` and `5,336` bracketed words of `M_loop_d2` in clean-room exhaustive BFS, and `M_loop_d1_c1` (`13,947` total words, `47,977` intra-substep $\Psi$ checks) is now verified inside `verify.py` L948.
2. **Defect 2 (Lemma 4 cross-substep $\Psi_1/\Psi_2$ bounds & `D1`/`D2` — `PROOF.md` L131, L136–142): FIXED.**
   - Fresh-to-stale doubling ($\Psi_1' \le 2\Psi_1$, $\Psi_2' \le 2\Psi_2$) is now accurately attributed to `a_main(probe(q), F/E) -> J1(probe(q), main(q_next))` (L137).
   - `J3 -> b_wait` gives $(\Delta\Psi_1, \Delta\Psi_2) = (+1, 0)$ (L138); `B3`/`B3_B -> a_main` gives $(+1, +1)$ for `INC1`, $(0, +2)$ for `INC2`, and $(0, +1)$ otherwise (L139), matching `CTRL` ownership of pending `A`/`B` in `#538` and `verify.py` (L142).
   - Zero-delta transition list (L140) includes `a_main(probe(q), P) -> a_main(probe(q), F/E)`, `b_wait_noA -> b_wait_A`, and `B3 -> B3_B`; L131 justifies `D1`/`D2` non-increase via `(I3)`.
3. **Defect 3 (Lemma 3 `S2-clean` split symbol — `PROOF.md` L98, L107): FIXED.**
   - Corrected from `$B$` to `$a_0/b_0$` (the final, leftmost letter of `insBefore(..., u[8:-1])` where $u[8:-1] = (a_0, \dots, a_{M_s}, B)$ or $(b_0, \dots, b_{M_s}, B)$ is inserted right-to-left), matching `verify.py` L478 and clean-room split-character trace `['a0', 'b0']`.
4. **Defect 4 (Lemma 1 subroutine count/precondition & loop termination — `PROOF.md` L44, L61): FIXED.**
   - Corrected L44 to *"six standard finite-state subroutines (the last five starting and ending with $c_2 = 0$)"*.
   - Corrected L61 to distinguish inner primitive loops (strictly decreasing $c_1$ or $c_2$) from outer loops of `DIV_OUT(p)`, `CONVERT(p, q)` ($p \neq q$), and `COPY_3_TO_5_13` ($3 \notin \{2, 5, 13\}$), which strictly decrease the $p$-adic valuation $v_p(c_1)$ (resp. $v_3(c_1)$).
5. **Recommended Polish Items: ALL FIXED.**
   - **$\Sigma^0_1$-completeness of regularity (`TARGET.md` L21; `PROOF.md` L5, L13, L29, L168):** Tightened cleanly via `arXiv:1102.0947v1` Theorem `\ref{theodecidable}` ($\mathcal{L}_F(\mathcal{S}) = L(M)$ is $\Delta^0_1$, so $\exists M\,[\mathcal{L}_F(\mathcal{S}) = L(M)] \in \Sigma^0_1$).
   - **Global parse uniqueness in Theorem 1 (`PROOF.md` L160):** Upgraded to *"unique parse under Lemma 3(1) (necessarily clean)"* with explicit exclusion of `halt`, `J1`–`J3`, `b_wait`, `B1`–`B3`, and $a_0$ inside $u_a$ (confirmed exhaustively across all 9 `CTRL` shapes & cell tables).
   - **Deterministic `verify.py` (`verify.py` L910, L948; `PROOF.md` L174, L186–188):** Changed L910 to `sorted(apply_rules(w, by_cut))`, added full exhaustive BFS of looping halting `M_loop_d1_c1`, and synchronized all reported numbers in `PROOF.md` §6 (`56,367` total `psi_checks`, `M_all` deterministic `4971`).

---

## 2. Independent Verification & Re-Execution Record (Round 2)

- **Primary source & `CHARTER.md` L15:** Verified directly in `splicing.tex` (`tools/.arxiv_cache/eprint/1102.0947.src`): §1 L331–333, §2.2.2 L517–562, §3 Theorem `\ref{theodecidable}` L626–708, §3 Remark L710–716. Settling regularity (Problem 1 of Remark L710–716) and finiteness for all finite (hence regular) flat splicing systems — even with fixed $A, R$ — fully satisfies `CHARTER.md` L15. Circular splicing regularity and Problem 2 of Remark L710–716 are explicitly scoped out.
- **Citing arXiv `.src` spot-check (`#1245`):** Directly inspected `1510.01574.src`, `1804.02312.src`, and `1112.4897.src`: zero prior resolution of flat-splicing regularity or finiteness.
- **Updated `verify.py` execution:** `.venv/bin/python -B -W error -u targets/berstel-1102.0947-flat-splicing-regularity/verify.py` — **exit `0`** (33s). Every count matches `PROOF.md` §6 verbatim:
  - `M_halt0(n=0,1)`, `M_halt1(n=0)` (`1,938,286` steps), `M_even(n=0,1,2)`, arithmetic lemma `0<=n<=3, 0<=i,j<=5`.
  - Full exhaustive BFS finiteness: `M_d1z=280` (`psi=355`), `M_d2z=112` (`psi=67`), `M_d1p=679` (`psi=1186`), `M_i1d1=907` (`psi=1605`), `M_i2d2=235` (`psi=206`), `M_loop_d1_c1=13947` (`13920` bracketed + `27` donors, `max_len=243`, `H_words=757`, `psi=47977`); bounded `M_all` (`2500`, `max_len=259`, `psi=4971`); total `56,367` checks, `0` failures.
  - Direct Myhill–Nerode separation on `m_diag` and `m_inf`.
- **External AST audit (`verify.py`, 1260 lines):** `bad = [('name', 1249, 'float')]` (sole hit is `isinstance(node.value, float)` inside `ast_hygiene_check()`; zero floats, zero `ast.Div`, zero `ast.Pow`).
- **Clean-room independent verifier (`audit1_berstel_reg.py`):** Verified full `(I1)–(I5)` invariant, strict `(t, stage)` monotonicity, exact cross-substep $\Psi_1/\Psi_2$ jump table, exact `S1-clean`/`S2-clean` split characters, cell length bound $2M_s + 20 \le 2(M_s + 11) + 4$, and global parse uniqueness of $u_i v_j$ across all 9 `CTRL` shapes on `M_loop_d1_c1` (`13,920` words), `M_loop_d1_c2` (`5,000` words), `M_loop_d2` (`5,336` words), `M_i1d1` (`876` words), `M_i2d2` (`204` words), `M_d2z` (`85` words), and `m_inf`.

---

## 3. Gate 3 Handoff

- **Verdict:** **`PASS`** → handed directly to idle watcher **`@watch-1`** (strictly distinct from Gate 2 watcher `watch-4` `#1460` and `#538` Gate 3 watcher `watch-3`), carrying Gate 2's Residual Scope from `notes/novelty-gate2-watch-4.md` §3.
