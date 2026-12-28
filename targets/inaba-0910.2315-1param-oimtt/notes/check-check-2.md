# Gate 1 Independent Check — `inaba-0910.2315-1param-oimtt` (R1)

- **Checker:** `check-2`
- **Timestamp:** `2026-12-22T22:01:43Z`
- **Verdict:** **`PASS`** (zero blocking issues; 1 tiny optional wording note below).

---

## 1. Primary-Source & Scope Check (`PASS`)

- **arXiv e-print:** Extracted `tools/.arxiv_cache/eprint/0910.2315.src` (`acm_proc_article-sp.cls`, `main.bbl`, `main.tex`, `1506` lines, `v1`, `2009-10-13`, `Comments: 9 pages, appeared at International Workshop on Programming Language Techniques for XML (PLAN-X 2009)`).
  - `main.tex` `L1486–1494` (1-parameter OI-mtt open problem) matches `TARGET.md` L19 **verbatim**.
  - `main.tex` `L320–404` (`def_mtt` and literal IO/OI semantics), `L483–508` (linear / deterministic / total / data complexity), and `L670–672` (`Theorem \ref{MTTOIn}`: $\mathrm{MTT}_{\mathrm{OI}}^n$ membership in $\mathrm{NP}$) all match `TARGET.md` and `PROOF.md`.
- **`isitsolved_watch.py query --no-fail`:** `0910.2315` (`0`), `Inaba` (`0`), `Maneth` (`0`), `macro tree transducer` (`1` open `IIS-O-7052` = equivalence of deterministic MTTs, unrelated).
- **CHARTER L15/L48 scope:** Complete exact settlement — **YES** to 3-SAT encoding / NP-hardness (**Theorem 1** via Vertex Cover, **Corollary 1** composing Karp `3-SAT -> VC` + `Thm \ref{MTTOIn}` for full **NP-completeness** of 1-parameter $\mathrm{LMTT}_{\mathrm{OI}}$ and $\mathrm{MTT}_{\mathrm{OI}}$ translation membership), hence **NO** to PTIME unless $\mathrm{P} = \mathrm{NP}$. Hole-mtts in IO mode, parameter-linear `y_1`, and non-deletion in `x_i` cleanly disclosed as non-claims.

---

## 2. Independent Mathematical Audit (`PASS`)

- **Lemma 1 (`PROOF.md` L21–34):** Associativity of $\leftarrow_{\mathrm{OI}}$ verified by structural induction on $t \in T_{\Delta \cup Y_1}$, including $r = 0$ and empty $L_0 / L_1$.
- **Transducer $M$ (`PROOF.md` L38–68):** All `16` rules syntactically valid per `def_mtt`; `5` states of rank $\le 1$ (1-parameter); every $x_i$ occurs at most once per RHS (input-linear $\mathrm{LMTT}_{\mathrm{OI}}$); `6` input / `7` output symbols; adding `20` default `-> z` rules for the remaining `20` of `5 x 6 = 30` pairs yields a total transducer (`36` rules) without changing semantics on any constructed input.
- **Lemma 2 (`PROOF.md` L76–84):** `id`, `any`, and `q_add` exact evaluations verified by induction.
- **Lemma 3 (`PROOF.md` L92–120):** Exact `OI`-evaluation of `C_{n,m}` and `Sel_{n,m}(r)` verified, including independent `y_1` substitution in rules (5)–(6), Lemma 1 associativity in rule (2), and exact union `[|S|+1, n-r] U [|S|, n-r-1] = [|S|, n-r]`.
- **Theorem 1 & Corollary 1 (`PROOF.md` L126–150):** Verified `n = 0` / `k >= n` shortcut (`root(end), end`), exact size formulas (`|s_{G,k}| = 2 + n + n(n+1)/2 + m(n+1)`, `|t_{G,k}| <= n + 1 + m(2n+2)`), edge cases (`m = 0`, `k = 0`, self-loops, `z notin V_n`, root never `tick`), Karp `3-SAT -> VC` (`2N + 3M'` vertices, `k = N + 2M'`, handles repeated/complementary literals), and `NP` membership from `Thm \ref{MTTOIn}`.

---

## 3. Clean-Room & Author `verify.py` Verification (`PASS`)

- **Clean-room script (written BEFORE reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_inaba_0910.py` (`CLEANROOM_AST: CLEAN` — zero `float`, `complex`, `/`, `//`, `**`, `%`).
  ```
  LEMMA2_OK: id/any/q_add exact for i=0..4
  LEMMA3_AND_THM1_EXACT_OK: vc_checks=48, full_set_n2_m2_size=142
  COR1_3SAT_TO_VC_OK
  CLEANROOM_INABA_0910_PASS
  ```
  *(Verified literal `main.tex` `L354–404` `OI` semantics matches both the total extension with default `z`-rules and the exact Lemma 3(2) output set of size `142` at `n=2, m=2`.)*
- **Author `verify.py`:** External AST check: `VERIFY_AST: CLEAN` (zero `float`, `complex`, `Div`, `FloorDiv`, `Pow`, `Mod`; imports only `itertools`). Run `.venv/bin/python -B -W error -u targets/inaba-0910.2315-1param-oimtt/verify.py` → `exit 0`:
  ```
  SUITE 1 PASS: M is valid 1-param LMTT_OI (5 states, max_rank=1, 6/7 alpha, 16 rules; total ext=30)
  SUITE 2 PASS: Lemma 1 (OI-subst associativity incl. empty) and Lemma 2 (id, any, q_add, n<=5)
  SUITE 3 PASS: full_set_eval=113, exhaustive_mem_oi=284 (all 74 graphs n=1..3 incl. self-loops, total-M agreement), named_n4=35, n=0 shortcut verified
  SUITE 4 PASS: 3-SAT->VC->M verified on 6 SAT/UNSAT formulas (incl. direct OI membership for n<=8)
  ALL SUITES PASS
  ```

---

## 4. Optional Minor Note (non-blocking)

- `verify.py` L315 prints `"total ext=30"` meaning `30` `(state, symbol)` pairs (`len(t_rules) == 30`, covering `16 + 20 = 36` rules); `TARGET.md` L32 and `PROOF.md` L68 state this accurately.
