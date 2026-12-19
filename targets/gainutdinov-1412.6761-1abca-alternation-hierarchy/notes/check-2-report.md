# check-2 Report: `gainutdinov-1412.6761-1abca-alternation-hierarchy`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T02:53Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/1412.6761/dmtcs_journal_final_version.tex` (ll. 152–173 definitions, l. 858 exact open question)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` l. 14 and `PROOF.md` l. 5 match `dmtcs_journal_final_version.tex` l. 858 word-for-word.
- **Model match:** `PROOF.md` §1 matches `1412.6761` ll. 152–173 (`Z`-valued blind counters, `¢ w $`, accept at `$` iff `q ∈ F` and `c = 0`).
- **Full settlement (with clear scope):** Establishes strict 4-tier alternation hierarchy (`Levels 0 ⊊ 1 ⊊ 2 ⊊ 3`, with `Σ_1/Π_1` and `Σ_2/Π_2` incomparability, `1` counter vs arbitrary constant `k >= 1`) without `ε`-moves, AND `Levels 1–2` (`L_2 = 0#_2 S_1 ∪ 1#_2 U_1`) with `ε`-moves. Infiniteness at `d >= 4` without `ε`-moves and `d >= 3` / Level-2 incomparability with `ε`-moves are explicitly disclaimed.
- **Minor notes for blind Pro auditor / polish:**
  1. Lemma 4(b) with `ε`-moves: if a rejecting path `e_s` is an *infinite* `ε`-loop (diverging in some block `i_0`), repeating `C_{s,i}` for `i ∈ S ∩ {1..i_0-1}` (or `1..i_0` if after `b^N`) lands at the same diverging loop — handle by putting `s ∈ J_st` and setting `u_{s,i} = 0` for unreached blocks.
  2. Theorem 1(c) Parts 1 & 2 (`PROOF.md` ll. 195–199): peel 1 input symbol (rejecting `$`) on the `(q_a, c_a)` branches as well, so `w = ε` is rejected on every branch (guaranteeing `L(M') = U_2` / `S_2` literally).
  3. Minor `"— wait:"` draft prose on `PROOF.md` ll. 132, 136.

## 2. Independent Exact Verifier
- **Script:** `targets/gainutdinov-1412.6761-1abca-alternation-hierarchy/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`Fraction`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/gainutdinov-1412.6761-1abca-alternation-hierarchy/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified Lemmas 1 (Cramer/Hadamard), 2 (Eulerian cycle-edit w/ `ε`-transitions, Hierholzer trail `t ∈ {-3, 0, 4}`), 3 (Alon–Füredi on `R=2,3,4`), explicit `U_1` (`1Π_1`, `0` switches, `370` words), `S_1` (`1Σ_1`, `0` switches, `370` words), and `L_2` (both `1Σ_2` and `1Π_2`, `<= 1` switch, `84` words).

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/gainutdinov-1412.6761-1abca-alternation-hierarchy/verify.py`: exit `0`, zero floating point, prints `ALL VERIFICATION SUITES PASSED (zero floats).`.
