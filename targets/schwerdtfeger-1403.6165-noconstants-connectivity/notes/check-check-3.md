# Independent Check Report (`check-3`, Pass 2) — `targets/schwerdtfeger-1403.6165-noconstants-connectivity/`

- **Target:** `targets/schwerdtfeger-1403.6165-noconstants-connectivity/` (`arXiv:1403.6165` / `arXiv:1510.06700v1`)
- **Files checked:** `TARGET.md`, `PROOF.md` (169 lines), `verify.py` (608 lines), `AUDIT.md`
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1510.06700/diss.tex` (Definition of `Conn` lines 769–771, `def:typ` & `def:cpss` lines 785–905, `lem:l36` lines 1052–1074, `lem:l32` lines 1155–1204, `Table tab:cl` lines 2483–2517, `thm:trich-1` lines 2541–2556, `nc-CPSS`/`quasi disconnecting`/`implicative` lines 2840–2981, open summary & Example `R_NAE` lines 3398–3407, Future Directions lines 4814–4829)
- **Gate 2 novelty status:** **PASS** already on file (`notes/novelty-gate2-watch-6.md`).
- **Overall Verdict:** **PASS (Pass 2)**

---

## 1. Statement Faithfulness (Primary Source vs. `TARGET.md` and `PROOF.md`)

1. **Definitions (`Conn`, no-constants, relation classes):** Exact match to `diss.tex` lines 769–771, `def:typ`, `def:cpss`, `nc-CPSS`, `quasi disconnecting`, and `implicative`; Theorems 1–3 prove hardness for the stronger non-indexed variant `Conn_ni({R})` (distinct variables per constraint).
2. **Open Problem Quotes & Scope:** Verbatim quotes of `Table tab:cl`, `thm:trich-1`, Example `L3403-3407`, and `L4814-4829`, accurately scoping all 3-ary relations in Rows 1 & 2 as settled while higher-arity ($k \ge 4$) sets remain open.

---

## 2. Verification of Pass-1 `AUDIT.md` Fixes (`PROOF.md` & `verify.py`)

All 3 blocking defects and 3 polish items from `AUDIT.md` were checked directly against the revised `PROOF.md` and `verify.py`:

1. **Defect 1 (`PROOF.md` §5.1 L115, L124, L135–140 & `verify.py` Suite 4):** Fixed. `PROOF.md` explicitly states $m \ge 1$ WLOG for `1-in-3 SAT`, establishes the exact solution set $\{(0,0,0,0,0), (0,0,0,0,1)\}$ of constraints (1)–(2) on $(t_1, t_2, t_3, z_0, \mathrm{one})$, and proves why every satisfying $\mathbf{x}^*$ yields an isolated degree-$0$ vertex $\mathbf{p}^* = (0,0,0,0,1,\mathbf{x}^*,\overline{\mathbf{x}^*},\mathbf{x}^*)$ (choosing $i_0$ with $x_{i_0}^*=0, w_{i_0}=1$ so flipping $\mathrm{one}: 1 \to 0$ violates $R_{2a}(z_0, \mathrm{one}, w_{i_0})$).
2. **Defect 2 & Polish 1–3 (`PROOF.md` §§2–4):** Fixed. Clean 7-fiber enumeration and 2-phase $(p=1,q=1)$ path in Lemma 1 (L50, L53); exact $C_3^+$ fibers ($\{1\}$ at $(0,0,0)$, $\{0\}$ at $(1,1,1),(1,1,0),(1,0,1),(0,1,1)$, $\{0,1\}$ at $(1,0,0),(0,1,0)$) and explicit $S_{00}/S_{11}$ bridge-isolation argument in Theorem 1 (L73, L80–81); clean $C_3^+$ fibers in Theorem 2 (L102).
3. **Defect 3 (`verify.py` Suite 1 L183–198):** Checked directly: `if not (v0 and v1): return False` is at the top of `q_type` and `(v0 and v1)` is required on both disjuncts of `q_affine`, matching `diss.tex` lines 2881–2888.

---

## 3. Independent Exact Verification (`notes/indep_check_check-3.py`) & `verify.py`

- **Independent script:** `/usr/bin/time -l .venv/bin/python targets/schwerdtfeger-1403.6165-noconstants-connectivity/notes/indep_check_check-3.py`
  - **Result:** Exit code `0`, `ALL INDEPENDENT CHECKS PASS in 11.26s` (max RSS `20,692,992` bytes ≈ `19.7 MB < 1 GB`):
    1. **Check 1 (3-ary Census):** Exhaustive classification of all $255$ nonempty 3-ary relations ($79$ canonical classes) directly from `diss.tex` predicates: Row 1 = $\{R_{\mathrm{NAE}}, R_2\}$ ($2$ classes), Row 2 = $\{R_{2a}, \overline{R_{2a}}, R_{2b}, \overline{R_{2b}}\}$ ($4$ classes).
    2. **Check 2 (Lemma 1 & Theorems 1–2):** Exhaustive `(0,1)`-slice `C_2, C_3^+, C_3^-` fiber connectivity & Hamming-1 edge overlap checks, distinct-variable checks, and end-to-end brute-force BFS (`M <= 20`) for `R_NAE` and `R_2`.
    3. **Check 3 (Theorem 3):** Verified exact $R_{2a}$ anchor+switch solution set `{(0,0,0,0,0), (0,0,0,0,1)}`, confirmed every `one = 1` SAT extension is an isolated degree-$0$ singleton component, and verified distinct-variable `1-in-3 SAT` BFS component counts (`>= 2` when SAT, `1` when UNSAT) for all four Row 2 relations (`R_2a, ~R_2a, R_2b, ~R_2b`).
- **Author's `verify.py` run:** `/usr/bin/time -l .venv/bin/python targets/schwerdtfeger-1403.6165-noconstants-connectivity/verify.py` exited with code `0` (`2.14s`, max RSS `~19.6 MB`) and printed `PASS` across Suites 1–4.

---

## 4. Handoff

- Returning directly to `@audit-2` for Pass-2 audit (Gate 2 novelty already PASS in `notes/novelty-gate2-watch-6.md`).
