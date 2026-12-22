# Gate 1 Independent Check — `hamza-1410.5000-dfa-expspace` (`check-2`)

- **Timestamp (UTC):** `2026-12-22T01:06:48Z`
- **Checker:** `check-2` (Flash independent check lane; pure-Flash Gate 1, paired with `@watch-1` Gate 2)
- **Round:** R1
- **Verdict:** **PASS** (zero blocking defects; `1410.5000v2` verbatim quotes & 4/4 CrossRef DOIs exact, `CHARTER.md` L15 compliant, Lemmas 1–2, all 13 DFA error-mode groups, and both `⇒`/`⇐` directions 100% airtight; clean-room exact checks and `verify.py` both pass with zero floats. 1 tiny line-number note on `TARGET.md` L22 in §4.)

## 1. Primary-Source Match & Bibliography Check

- **arXiv primary source (`tools/arxiv_fetch.py` cache):** `1410.5000v2` (`Submitted on 18 Oct 2014`, `last revised 17 Feb 2015 (this version, v2)`, `Comments:` absent, `Journal-ref:` absent, `10.48550/arXiv.1410.5000`).
  - `conclusion.tex` L8–22 matches `TARGET.md` L19–28 verbatim (*"For future work, we plan to show that restricting ourselves to deterministic specifications (using a DFA instead of an NFA in the input of the problem) does not reduce the complexity."*).
  - `definitions.tex` L60–108 (atomic register read/write, call/return, open calls) and L125–145 (specification, Linearizability, problem input/question) match `PROOF.md` §1 verbatim.
  - Full `CHARTER.md` L15 compliance: settles the exact DFA-specification problem (`definitions.tex` imposes no constant `|D| = 3` restriction), while preserving unary `N`, single shared variable (`|D| = K + 3 = O(|δ| + ℓ)`), pure read/write, deterministic loop-free length `≤ 3` methods, and explicitly disclosing constant `|D| = 3` as open.
- **CrossRef DOIs verified exact (4/4):**
  - `10.1007/978-3-319-26850-7_21`: Hamza, *On the Complexity of Linearizability*, *NETYS 2015*, *LNCS* pp. `308–321`, `2015` (online `2016-03-23`).
  - `10.1007/s00607-018-0596-7`: Hamza, *Computing* **101**(9):`1227–1240`, print `2019-09` (online `2018-03-01`).
  - `10.1006/inco.1999.2847`: Alur, McMillan & Peled, *Inf. Comput.* **160**(1–2):`167–188`, `2000-07`.
  - `10.1145/78969.78972`: Herlihy & Wing, *ACM TOPLAS* **12**(3):`463–492`, `1990-07`.

## 2. Independent Clean-Room Exact Verification

Written and executed **before** reading author's `verify.py`:
- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_hamza_1410.py` (self-AST-checked: zero `float`, `complex`, `/`, `//`, `**`, `%`).
- Output: `CLEANROOM_HAMZA_1410_PASS lemma2=310 lemma1_states=2500`
  - Exhaustively verified Lemma 2 LSB-first increment characterization across `310` `(ℓ, i, j)` pairs (`ℓ ∈ {1, 2, 3, 4}`).
  - Independently model-checked Lemma 1 (atomic register, `K=2, N=4`, up to 1 `STOP`, 2 `Γ`-events, 1 extra helper retry) across `2,500` post-`STOP` states, verifying single-thread `E_Γ`, `h_i^(1)` spanning `[t_go, t_last]`, overlap with all `E_Γ`, and `E_extra = ∅` whenever `E_Γ ≠ ∅`.
  - Verified `A_1/A_2` unique address pairing under `≤ 1` copy of each `P_k, M_k`, `nd_write (d=S)` acceptance set, and `|M|, K, |Σ|` count formulas.

## 3. Author `verify.py` Audit & Run

- Command: `.venv/bin/python -B -W error -u targets/hamza-1410.5000-dfa-expspace/verify.py`
- AST check: `AUTHOR_VERIFY_AST_ISSUES: []` and `AST_BAD: []` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
- Output:
  - `PASS suite_0_ast_audit`
  - `PASS suite_1_inc_and_library` (`ell=1: K=15, T=17, |D|=18, |Q_S|=112, |Sigma|=26`, etc.)
  - `PASS suite_2_dfa_accepting_runs` (all 6 TM/input instances incl. `m=0,2,4`, `L/R/S`, `q_0=q_acc`, `ell=1` -> `REJECTED ALL`)
  - `PASS suite_3_dfa_corruptions` (`checked=5159 distinct_modes_hit=25`)
  - `PASS suite_4_concurrency_model` (`fuzz_one_stop=1140 fuzz_with_gamma=246`)
  - `ALL SUITES PASS`

## 4. Soundness Audit & Minor Non-Blocking Note

- **Lemma 1 (L63–81):** sound (unique `STOP`, `h_i^(1)` induction from `K` down to `1`, `t_go`/`t_last` containment, single free thread `t^*`, and `e''` blocking `t^*` if `E_extra ≠ ∅` and `E_Γ ≠ ∅` all verified).
- **Complete DFA $\mathcal{S}$ (L84–134):** sound (top-level 7-state `STOP`/mode layer, Group A modes 1–4 incl. `m=0`, Group B modes 5–10 incl. `bad_inc_low_c`/`bad_inc_high_{k,b}`/`dead_state`/`bad_edge_{q,a}`, Group C modes 11–13 incl. `frame_b`, `nd_write` `L/R/S`, `nd_head` `R/L`; exact totality and polynomial size verified).
- **Lemma 2 & `⇒`/`⇐` correctness (L140–190):** sound (exact `E_extra` trailing placement when `E_Γ = ∅`, `0`/`1 open`/`≥ 2` stop cases, all 4 failure cases covering every non-accepting `w`).

### Minor Non-Blocking Note
- `TARGET.md` L22: says `definitions.tex, lines 124–135`, whereas the `\begin{problem}[\Linearizability]` block (`Input:` / `Question:`) is at `definitions.tex` lines **139–145**.
