# Gate 1 Independent Check Report — `check-3`

- **Target:** `targets/hampson-1509.02060-k-dprod-alt1-exptime/`
- **Primary source:** `arXiv:1509.02060v1` (decompressed single-file gzip `tools/.arxiv_cache/eprint/1509.02060.src` → `/tmp/1509_02060/main.tex`, 2365 lines; `tools/.arxiv_cache/abs/1509.02060.html`: `[v1] Mon, 7 Sep 2015`, `doi:10.1007/s11225-015-9647-7`) + CrossRef `10.1007/s11225-015-9647-7` (*Studia Logica* **104**(3):455–486, print `2016-06` / online `2016-02-18`).
- **Verdict:** **PASS (R2)** — all 4 R1 citation/section-number fixes verified (`TARGET.md` L3/L16/L26 → `Section 8`, L41 VoR unread clarified; `PROOF.md` L5 → `Section 7, lines 1954–2056`, L77 → `Section 8`); **0 defects** (`verify.py` unchanged from R1 PASS run: exit `0`, `AST_BAD: []`, `ALL SUITES PASS`).

## 1. Primary-Source Statement & Metadata Match

- **Verbatim problem (`TARGET.md` L18 vs `main.tex` L2088–2091):** Exact match (with `\cite[Thm.6.6]{gkwz03}` rendered as `[gkwz03, Thm.6.6]` and `{\sc ExpTime}` as `\textsc{ExpTime}`):
  > `\item It can be proved using 2D type-structures called quasimodels that the diagonal-free product logic $\K\mprod\Alt(1)$ is decidable in {\sc ExpTime} \cite[Thm.6.6]{gkwz03}. Is $\K\dprod\Alt(1)$ also decidable in {\sc ExpTime}?`
- **Definitions (`TARGET.md` L20, `PROOF.md` L5–13 vs `main.tex` L472–565, L2047–2053):** Exact match for grammar (`p`, `delta`, `not`, `and`, `Bh`, `Bv`), $\delta$-product (`id = {<x,x> : x in W_h cap W_v}`), non-empty domains (`main.tex` L494), $\mathbf{Alt}(1)$ (`main.tex` L392/L1979), and serial $\mathbf{DAlt}(n)$ (`main.tex` L2047–2053).
- **Ref `[2]` (`PROOF.md` L165 vs `main.tex` L2154–2158):** Exact match (`gkwz03`: D. Gabbay, A. Kurucz, F. Wolter, M. Zakharyaschev, *Many-Dimensional Modal Logics: Theory and Applications*, *Studies in Logic and the Foundations of Mathematics* **148**, Elsevier, 2003).
- **`CHARTER.md` L15 compliance:** Pass. Full statement of Open Problem 3 is settled unconditionally (deterministic `EXPTIME`, explicitly $2^{O(|\varphi|^3)}$, plus bonus $\mathbf{DAlt}(1)$, equal-domain $W_h = W_v$, and finite-frame decidability; non-claims accurately exclude $\mathrm{EXPTIME}$-hardness and Open Problems 1, 2, 4).
- **Blocking Fix (citation metadata — off by one section number):**
  In `arXiv:1509.02060v1` (`main.tex`), there are **8** unstarred `\section{...}` headings (no `\setcounter{section}`):
  - L236: Section 1 `Introduction` (`\label{intro}`)
  - L465: Section 2 `$\delta$-product logics` (`\label{dprod}`)
  - L651: Section 3 `Decidability of $\delta$-products: what to expect?` (`\label{conn}`)
  - L833: Section 4 `Reliable counter machines and faulty approximations` (`\label{cm}`)
  - L1002: Section 5 `Undecidable $\delta$-products with a $\K$-component` (`\label{kprod}`)
  - L1491: Section 6 `Undecidable $\delta$-products with a 'linear' component` (`\label{linprod}`)
  - L1954: **Section 7** `Decidable $\delta$-products` (`\label{dec}`)
  - L2057: **Section 8** `Open problems` (`\label{disc}`)
  Fix:
  1. `TARGET.md` L3, L16, L26: change `Section 7` → **`Section 8`** (and L16/L26: `Open Problem 3` is in Section 8, `main.tex` L2088–2091).
  2. `TARGET.md` L41: clarify that the VoR PDF (`10.1007/s11225-015-9647-7`) was unread, so do not leave "numbering confirmed identical" mismatched with `Section 7` vs `Section 8`.
  3. `PROOF.md` L5: change `Section 6, lines 1960–2053` → **`Section 7, lines 1954–2056`** (noting `DAlt(n)` is L2047–2053; `Alt(n)` at L392/L1979).
  4. `PROOF.md` L77: change `Section 7, Open Problem 3` → **`Section 8, Open Problem 3`**.

## 2. Independent Proof Audit (`PROOF.md` L1–165)

Line-by-line check passed with **zero defects**:
- Vertical skeletons (`lasso`, `dead`, `trunc`, $\ell \le d$), slices $\mathrm{sub}_j(\mathcal{S})$, and closure properties (1)–(6) are exact.
- Local coherence (C1)–(C2), $i$-diagonal / off-diagonal tags, and $\tau \Rightarrow \tau'$ are exact; crucially, property (6) guarantees $\mathrm{sub}_d(\mathcal{S})$ has no $\Box_v \chi$ in the `trunc` case, so adding the self-loop $\langle y_d, y_d \rangle$ for `serial=true` preserves the Truth Lemma.
- Edge cases verified: $d = 0$ (`trunc`, $\ell = 0$, no $\Box_v$); $I = \emptyset$ or $T^* = \emptyset$ ((A2) keeps $W_{\mathrm{act}} \ne \emptyset$ and $y_0 \in W^*_v$ keeps $W^*_h = W^*_v \ne \emptyset$); $\delta$-free formulas where $\tau_i = \tau_{i'}$ for $i \ne i'$ (points $y_i$ remain distinct and $\mathrm{tp}$ is indexed by $i$).
- Soundness (`Truth Lemma`), completeness (`I := {i : y_i \in W_h}`, $T_{\mathrm{real}} \subseteq T^*$, (A1)–(A2)), finite model size bound $|W^*_h| = |W^*_v| \le |\varphi| + 1 + 2^{(|\varphi|+1)|\varphi|}$, and deterministic $2^{O(|\varphi|^3)}$ runtime bound are all completely sound.

## 3. Clean-Room & Author Verification

- **Clean-room script** (written and run before reading author `verify.py`): `scratch/clean_check_hampson.py` (exact zero-float) exited `0` in 11s:
  - `CURATED PASS: 9/9 formulas (both Alt(1) and DAlt(1))`
  - `RANDOM SOUNDNESS/BF PASS: 58 checks (0 contradictions)`
  - `CLEAN-ROOM CHECK: ALL PASS`
- **Author `verify.py`** run via `.venv/bin/python -B -W error -u targets/hampson-1509.02060-k-dprod-alt1-exptime/verify.py`: exited `0`:
  - `AST_BAD: []` / `PASS suite_0_ast_audit`
  - `STATS suite_1: cases=12 alt2_sep=PASS` / `PASS suite_1_diagnostic_formulas`
  - `STATS suite_2: formulas=67 valid=41 nonvalid=93` / `PASS suite_2_exhaustive_vs_bruteforce`
  - `STATS suite_3: checked=132 kinds=['dead', 'lasso', 'trunc'] diff_dom=123 rh_outside_Wv=45` / `PASS suite_3_completeness_on_random`
  - `ALL SUITES PASS`
- **External AST audit** of `verify.py`: `IMPORTS: [('ast', 21), ('itertools', 22), ('os', 23), ('random', 24)]`, `AST_BAD: []` (zero floats/complex/div/floordiv/pow/mod/augop/eval/exec/compile/round/`__import__`/`globals`/`locals`; `random` is PRNG-only for test generation).
- **Logic spot-check of `verify.py` L275–281 (`lasso` back-edge):** Verified exact for both `_c < ell` and `_c == ell` (`Bv` indices at row `ell` sit in `free_bv`, and `mask` is fully computed in topological order before checking `((mell >> bv_i) & 1) == ((mask >> ch_i) & 1)`).

## 4. Non-Blocking Optional Nits

- `verify.py` unused leftovers: `a, b` (L680), `enumerate_local_slice_types` (L150–187), no-op `if kind == "lasso" ...: pass` (L273–274), `all_diag_bits` (L447).
- `verify.py` L75 defines `BOT = AND(DELTA, NOT(DELTA))` vs `main.tex` L480 `\bot := p \land \neg p` (equivalent on all $\delta$-frames).
