# Gate 1 Independent Verification — `reading-ejc1443-nim-basis-duoc` (Canonical `audit-1` Version)

**Verdict: PASS** (0 blocking defects; 1 tiny clarity nit)
**Verifier:** `check-1` (independent Flash Gate 1 check)
**Target:** `targets/reading-ejc1443-nim-basis-duoc/` (canonical `owner: audit-1` per collision resolution; replaces stale prior check note from `scout-2`'s parallel $d=2$ discovery)
**Primary Sources:**
- Nathan Reading, *"Nim-Regularity of Graphs"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **6** (1999), **#R11**, pp. 1–8, `doi:10.37236/1443`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r11`, Diamond OA (author-retained copyright).
- Richard Ehrenborg and Einar Steingrímsson, *"Playing Nim on a Simplicial Complex"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **3** (1996), **#R9**, pp. 1–33, `doi:10.37236/1233`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v3i1r9`, Diamond OA (author-retained copyright).

## 1. Structural, Hygiene, and Dedup Checks

- Files present: `TARGET.md` (8,233 B), `COUNTEREXAMPLE.md` (23,489 B), `verify.py` (18,090 B), `notes/novelty-audit-1.md` (5,179 B). No `CONTESTED.md`, no `__pycache__/`.
- Local dedup: 0 other entries for `reading` / `1443` / `v6i1r11` / `duoc` / `nim-basis` in `targets/`, `INDEX.md`, or `RESULTS.md` (`horrocks-ejc356` cites `1233` for the distinct Question 9.1).
- Metadata & prose hygiene: bare YAML `status: candidate` and `owner: audit-1`, top-level `source`, `doi`, `vor_url`, `license`, `## Scope and Non-Claims` present in both `TARGET.md` and `COUNTEREXAMPLE.md`, relative links only. Hygiene grep on `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` matched only `TARGET.md:4:owner: audit-1`.

## 2. Primary Source Verification (Compiled OA VoR PDFs)

- **Reading 1999 (`v6i1r11/pdf`, `HTTP 200`, 133,134 B, 8 pp.):** header submitted Nov. 24, 1998, accepted Jan. 22, 1999 (`citation_date = 1999/01/22`). Verified Question 1.1 (p. 1), Definition 2.2 (pp. 2–3), Definition 2.5 (p. 4), Lemmas 2.3/2.6/2.7/2.8 and Corollaries 2.9–2.10 (pp. 3–5), §4 Conjecture (p. 7), and Question 4.2 (p. 8) verbatim.
- **Ehrenborg–Steingrímsson 1996 (`v3i1r9/pdf`, `HTTP 200`, 217,666 B, 33 pp.):** header received Dec. 12, 1995, accepted Mar. 6, 1996 (`citation_date = 1996/03/06`). Verified p. 31 Question 9.5 verbatim.

## 3. Mathematical Audit & Clean-Room Check

Line-by-line audit of `COUNTEREXAMPLE.md`:
- **Facts 1–3** (disjointness reduction, uniqueness & circuit containment, induced-subcomplex heredity, non-Nim-regularity of shriek and 4-vertex minor $M_1$): completely sound.
- **Theorem 1 (all dimensions $d \ge 2$, $\Delta_d$ on $2d+2$ vertices):**
  - Parts (1)–(3) (dimension $d$, exact circuit characterization, $\mathrm{DUOC}(\Delta_d) = \{\emptyset\} \cup \mathcal{C}(\Delta_d) \cup \{V\}$): sound.
  - Part (4) (Nim-basis $\mathcal{B}_d = \{\emptyset\} \cup \mathcal{C}(\Delta_d)$): Conditions (A) and (B) immediate; Condition (C) Cases 1–3 and Subcases 4a–4d (incl. all 9 inequalities in 4d) are exhaustive and airtight. (See Nit 1 for 1-word symmetry note in 4b.)
  - Part (5) ($F$ of type $(1, d-1)$, minimal cover $\{X, Y\}$, $D - F$ of type $(d, 2) \in \mathcal{C}(\Delta_d)$): sound.
- **Theorem 2 (exact vertex-count minimality $n = 6$):** Case I ($2, 2$) transitivity contradiction, Subcase IIa ($M_1$ minor), and Subcase IIb ($M_1$ minor or Condition (C) failure on $F' = \{d,e\}, S' = \{a,b,c\}$) are completely airtight.

Independent zero-float clean-room checks ran with `.venv/bin/python -B -W error -u`:
- `scratch/check_reading99.py` (for $\Delta_2$): exit `0`, `CLEAN_ROOM_READING99_ALL_OK def22_checked=2560 p_count=144` (all 40 faces, 11 circuits, all 2,560 `(F, S)` pairs, Q1.1/Q4.2 witnesses, and exact $[0, 3]^6$ Simplicial Nim $\mathcal{P}$-position kernel).
- Independent bitmask check of $\Delta_3$ (full Def. 2.2(C) on all disjoint `(F, S)`) and $M_1$ non-Nim-regularity: exit `0`, `DELTA3: (161, 50, 51, 52)` and `M1_NO_BASIS_OK`.

## 4. Audit & Execution of `verify.py`

Read `targets/reading-ejc1443-nim-basis-duoc/verify.py` (469 lines) in full:
- Hardened `ast_self_audit()` enforces allowlist `{"ast", "itertools", "pathlib"}`, bans `Div`/`FloorDiv`/`Pow` on `(ast.BinOp, ast.AugAssign)`, `Name`, `Attribute`, `Import`, `ImportFrom`.
- External AST audit: `EXT_IMPORTS: ['ast', 'itertools', 'pathlib']`, `EXT_AST_HITS: []`.
- Executed `.venv/bin/python -B -W error -u targets/reading-ejc1443-nim-basis-duoc/verify.py` (exit `0`):
  - `SUITE1_OK delta2_faces=40 circuits=11 basis=12 duocs=13 all_2560_pairs_verified=True`
  - `SUITE2_OK literal_simplicial_nim_4096_positions_exact_match=True P_count=144`
  - `SUITE3_OK delta3_bitmask_verified=True constructive_proof_d2_to_15_pairs=78155`
  - `SUITE4_OK shriek_and_M1_non_NR=True n_le_5_checked=1654 NR_all_DUOC=171`
  - `AST_SELF_AUDIT=PASS`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__/` check: 0 directories.

## 5. Non-Blocking Nit

1. **Subcase 4b wording (`COUNTEREXAMPLE.md:104`):** writes `"If s_1 = 0, Subcase 4a applies"`; specifically the *symmetric* form of Subcase 4a ($s_2 + f_2 = d + 1$ and $s_1 = 0$) applies.
