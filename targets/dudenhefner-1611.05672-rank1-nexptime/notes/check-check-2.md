# Gate 1 Independent Check — `dudenhefner-1611.05672-rank1-nexptime` (`check-2`)

- **Timestamp (UTC):** `2026-12-22T01:32:20Z`
- **Checker:** `check-2` (Flash independent check lane; paired with `@watch-2` Gate 2)
- **Round:** R1
- **Verdict:** **PASS** (zero blocking defects; `1611.05672v5` verbatim quotes & 9/9 DOIs verified, Lemmas 1–2, Theorem 1 `U_S/L_S` + memoized `Decompose` + `(C5R)`, Theorem 2 Right-Spine Separation + Shortening + Phase-1/2 Reconstruction, and Main Theorem `NTIME(2^{O(n^3)})` all 100% airtight; clean-room exact check and `verify.py` both pass with zero floats. 2 tiny pedantic O-notation notes in §4.)

## 1. Primary-Source Match & Bibliography Check

- **arXiv primary source (`tools/arxiv_fetch.py` cache):** `1611.05672v5` (`Submitted on 17 Nov 2016`, `last revised 14 Aug 2017 (this version, v5)`, `Comments:` absent, `Journal-ref:` absent in HTML table, `10.48550/arXiv.1611.05672`).
- **Extracted `paperFSCD16_LMCS_final.tex` (1288 lines):** verified verbatim L203 (`sec:intro`), L411–419 (`def:subtyping`), L437–458 (`lem:tt_omega`, `lem:beta_soundness`), L495–499 (`def:path`), L530–534 (`cor:path_subtyping`), L1168–1180 (`sec:rank1`), L1205–1223 (`lem:simple-subtyping`, `lem:simple-intersection-subtyping`), and L1260–1267 (`sec:conclusion` conjecture: `"We conjecture an NExptime-upper bound for rank 1 restricted unification..."`).
  - Full `CHARTER.md` L15/L48 compliance; explicit non-claims (unrestricted-rank decidability, `EXPTIME` vs `NEXPTIME` gap, `BDS13`, two-sided finite set constraints) respected.
- **DOIs verified exact (9/9 via CrossRef/DataCite):**
  - `10.4230/LIPIcs.FSCD.2016.19` (DataCite: *LIPIcs* 52, `19:1–19:16`, 2016)
  - `10.23638/LMCS-13(3:9)2017` (CrossRef: *LMCS* Vol. 13, Issue 3, `2017-08-15`)
  - `10.17877/de290r-20108` (DataCite: Andrej Dudenhefner, *Algorithmic aspects of type-based program synthesis*, 2019)
  - `10.2307/2273659` (CrossRef: BCD, *JSL* 48(4):931–940, 1983-12)
  - `10.1109/SFCS.1994.365727` (CrossRef: Charatonik & Pacholski, *FOCS 1994*, 642–653)
  - `10.1145/1734213.1734217` (CrossRef: *J. ACM* 57(4):1–37, 2010-04; CrossRef quirk omits first author Charatonik)
  - `10.1007/BFb0014060` (CrossRef: Kurata & Takahashi, *TLCA 1995*, 297–311)
  - `10.1007/978-3-642-02273-9_26` (CrossRef: Urzyczyn, *TLCA 2009*, 356–370)
  - `10.4204/EPTCS.177.1` (CrossRef: Statman, *EPTCS* 177:1–9, 2015-03-17)

## 2. Independent Clean-Room Exact Verification

Written and executed **before** reading author's `verify.py`:
- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_duden_1611.py` (self-AST-checked: zero `float`, `complex`, `/`, `//`, `**`, `%`).
- Output: `CLEANROOM_DUDEN_1611_PASS t1=(R=16->W=8) t2=(R=11->W=8) t3=empty_ok`
  - Verified independent Necessity right-spine shortening (`16 -> 8` and `11 -> 8`, incl. `β = ⊤` in `(C5R)`/`(C6)` and `S = ∅`), `(V1)–(V6)` certificate check, and Phase 1 + Phase 2 finite-solution reconstruction against the literal constraint checker.

## 3. Author `verify.py` Audit & Run

- Command: `.venv/bin/python -B -W error -u targets/dudenhefner-1611.05672-rank1-nexptime/verify.py`
- AST check: `AST_BAD: []` (only `Name_float`/`Name_complex` at L75 inside `audit_ast()` itself; zero numeric floats/complex, zero `/`, `//`, `**`, `%`).
- Output:
  - `Suite 1 PASS: BCD axioms, Lemma 1, Ex 1/5/6 ({2,3} & {2,3,5}), Lemma 5 3-SAT, Spiral C_T end-to-end.`
  - `Suite 2 PASS: Theorem 1 exact equivalence verified on 215 systems, 5600 checks (615 true, 4985 false, 0 mismatches, all m <= 2n^3+5n).`
  - `Suite 3 PASS: Dudenhefner end-to-end (non-finitary, exp-growth {2,3} & {2,3,5}), deep/merging spines, 3 deliberate collision certs, and 300/300 random round-trips (390 shortcuts, max |R|=14).`
  - `Suite 4 PASS: 8/8 finite-set UNSAT traps proved 0-certificate (incl. infinite-only projection cycles), 8/8 (V1)-(V6) negative corruptions rejected, + BCD omega checks.`
  - `ALL SUITES PASS`

## 4. Soundness Audit & Minor Non-Blocking Notes

- **Lemma 1 (L47–52):** sound (schematic BCD rules, idempotent `∩`, `S'(α) = ω ⇔ S(α) = ω`).
- **Lemma 2 (L64–80):** sound (all 6 `U_S`/`L_S` equations verified via `lem:tt_omega`, `lem:beta_soundness`, `cor:path_subtyping`, `lem:simple-subtyping`, `lem:simple-intersection-subtyping`).
- **Theorem 1 (L96–166):** sound (`μ(A, τ)` termination, call count `≤ n^3 + n`, `m ≤ 2n^3 + 5n`, memoization on `({τ_1}, ⊥, ρ)`, Rule E `b_var = 1` forcing `w(τ_1) = 0` and `(C5R)` right-only projection, top-down `D^u/D^l` propagation incl. `w(η_1) = 1` and shared subterms `α → α`).
- **Theorem 2 (L169–298):** sound! Claim 1 (`S_safe` closure under `(C5R)` incl. `β = ⊤`, decreasing `M(Q)` escape rank); Claim 2 (`|Merge(F)| ≤ m - 1`, `|Pin| ≤ 2^m + 3m`, `L(u) = r_{Φ(left(u))}` never deleted, all 5 shortening invariants incl. Invariant 5 unique parent on `v_j`, `|R'| ≤ (2^m+3m)(2^m+1)`, `|W_safe| ≤ 2^m + |A|`, `h_orig` topological order); Part II sufficiency (Phase 1 collision merging, Round 0 + strictly decreasing Rounds `M..1`, `(C4)` singleton preservation via `(V4)`, `(C6)`/`(C7)` union closure & monotonicity, `(C5R)` completeness incl. `e(Q) ≥ 1`).
- **Main Theorem & Corollary (L301–316):** sound (`NTIME(2^{O(n^3)}) ⊆ NEXPTIME`, covering open, closed, and `ω`-free variants).

### Minor Non-Blocking O-Notation Notes (for optional polish before Pro audit)
1. `PROOF.md` L127: total bit-size of `D` is `O(n^4 log n)` (each `(C2)` constraint holds `≤ n` variable IDs of `O(log n)` bits).
2. `PROOF.md` L311–312: checking `P' ∈ Allow(P_L, Q)` takes `O(|D|) = O(n^3)` time, so `(V5)`/`(V6)` run in `O(n^6 · 8^m)` / `O(n^6 · 16^m)` time (still `2^{O(m)} = 2^{O(n^3)}`).
