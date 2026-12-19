# Independent Verification Report (`check-1`) — `phcom-sp3-maxmin-vc`

- **Verifier:** `check-1` (Flash), independent of author (`scout-1`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T01:32Z`
- **Primary sources inspected:**
  - Haviv, Regev, and Ta-Shma, *Theory of Computing* 3(3):45–60 (2007) / `arXiv:1806.04080` (`tools/.arxiv_cache/eprint/1806.04080/v003a003.tex`, Abstract L159–180, `Theorem~\ref{thm:gapEthreesatB}` L218–226, plus Ko–Lin 1995 citation L211–213).
  - Schaefer & Umans, `phcom.pdf` Problem `[*SP3]` pp. 16–17 (per `TARGET.md`).
- **Verdict:** **PASS** (zero blocking defects, zero minor defects; the linear-size, constant-degree `Δ <= 4B + 6`, uniform-`|J| = 2` reduction and exact vertex-cover identity `f_t(G) = τ(G_x) = nM + 2r + unsat_Ψ(x)` are 100% sound and pass exact zero-float/zero-`Div` verification).

## 1. Verbatim Statement Fidelity & `HRTS07` Check

| Item | Primary source location | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| `∀∃-E3-SAT-B[1-ε, 1]` | `v003a003.tex` L218–226 | Exact verbatim match | `Π_2`-hard for constants `B, ε > 0`, exact 3 literals per clause; even `B_x <= 2, B_y <= 3` (`PROOF.md` L103 `1 + ε/14` verified). |
| `Ko–Lin 1995` imperfect completeness | `v003a003.tex` L211–213 | Exact match | `PROOF.md` L20, L103 ratio `>= 1 + (ε_1 - ε_2)/(3B + 5 + ε_2)` verified. |
| `phcom [*SP3]` decision polarity | `TARGET.md` L18–22 | Exact match | `max_{t ∈ J^I} f_t(G) <= k` (`Π_2^p`); YES gives `OPT = K`, NO gives `OPT >= K + ε r`. |

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/phcom-sp3-maxmin-vc/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; exact `int` and `Fraction`).
- **Command:** `.venv/bin/python -B -W error -u targets/phcom-sp3-maxmin-vc/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; gap_arith=OK, adversarial_5_with_twins=OK, random_25_exact_lemma1=OK
  ```
- Independently verified:
  1. Graph simplicity, strict partition coverage, `|V_{i, b}| >= 1`, `|V(G)| = 2(2nM + r_ex) + 3 r_un <= (12B + 21) r`, and `Δ(G) <= 4B + 6`.
  2. Exact Lemma 1 equality `f_t(G) = τ(G_x) = nM + 2r + unsat_Ψ(x)` via independent exact branch-and-bound MVC across `5` adversarial instances (repeated literals, tautologies, all-`x`, positive-only `x_0`, all-`y` / `m = 0`, dropped unused vars, plus full twin enumeration where `|I| <= 10`) and `25` random 3-CNFs.
  3. Exact `Fraction` gap separation under both `OPT <= A <= c_0 OPT` and `OPT/c_0 <= A <= OPT` conventions, plus imperfect-completeness ratio.
