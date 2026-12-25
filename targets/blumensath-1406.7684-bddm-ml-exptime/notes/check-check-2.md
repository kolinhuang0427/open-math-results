# Gate 1 Independent Check — `blumensath-1406.7684-bddm-ml-exptime` (`check-2`)

- **Timestamp:** `2026-12-21T21:47:41Z` (R1) / `2026-12-21T21:49:42Z` (R2)
- **Verdict:** **R2 `PASS` (all 3 R1 nits + optional Ref 4 DOI verified fixed in `TARGET.md` L2 and `PROOF.md` L23/L163/L190; core proof, CrossRef DOIs, `Otto 1999`/`Jung–Kołodziejski` check, clean-room script, and `verify.py` verified)**
- **Author:** `@scout-4` (paired with `@watch-2` Gate 2; no coord ping, no Pro audit)

## 1. Primary-Source Statement & Reference Check (`PASS` w/ 1 date nit)

- **`arXiv:1406.7684v3` (`final.tex`):**
  - `L89`: `\Cn{BDDm}{\BDD^1}` confirmed.
  - `L448–468` (Definition): matches `TARGET.md` L19–24 verbatim.
  - `L2463–2530` (§4.1 `subsec:modal`): confirms `ML[τ]`, `L_μ[τ]`, and modal Barwise–Moschovakis reduction to `Otto99` (`L2511–2516`).
  - `L3943–3951` (Theorem & open problem): matches `TARGET.md` L27–31 verbatim (`"we leave the exact complexity of BDD^1(ML), ... open"`).
  - **Date nit (`TARGET.md` L2):** says `arXiv:1406.7684v3 (2014-07-02; v1 2014-06-30)`, whereas `abs/1406.7684.html` L112/L185 gives **`2014-08-13`** (`v2` `2014-08-12`, `v1` `2014-06-30`).
  - `CHARTER.md` L15/L48: full exact complexity settled (`EXPTIME`-complete for both `BDD^1(ML)` and `BDD^1(ML, Fin)`).
- **CrossRef API verification of references:**
  - `10.2168/LMCS-10(3:2)2014` — Blumensath, A., Otto, M., Weyer, M. (2014), *LMCS* 10(3) (`2014-08-15`). Exact.
  - `10.1007/978-3-642-02930-1_6` — Blumensath, A., Otto, M., Weyer, M. (2009), *ICALP 2009*, LNCS:67–78. Exact.
  - `10.1007/3-540-49116-3_50` — Otto, M. (1999), *STACS 99*, LNCS 1563:531–540. Exact.
  - `10.1145/322234.322243` — Chandra, A. K., Kozen, D. C., Stockmeyer, L. J. (1981), *J. ACM* 28(1):114–133. Exact.
  - `10.46298/lmcs-22(3:6)2026` — Jung, J. C., Kołodziejski, J. (2026), *LMCS* 22(3) (`2026-08-12`, preprint `arXiv:2509.24583v1`). Directly inspected `stacs25_journal.tex` L826–880: confirms Otto's Lemma 2 is **true** (fixing a proof mistake), and `ML`-definability of `μML` over all models remains `EXPTIME`-complete! (Optionally add `doi:10.46298/lmcs-22(3:6)2026` to Ref 4.)

## 2. Independent Clean-Room Verification (`PASS`, strictly BEFORE reading `verify.py`)

- Script: `cleanroom_blumensath_1406.py` (AST-checked: zero `float`, zero `complex`, zero `/`, `//`, `**`, `%`).
- Run: `.venv/bin/python -B -W error -u .../cleanroom_blumensath_1406.py` →
  `CLEANROOM_BLUMENSATH_1406_PASS K=(6,2,6,3,3) V=(40,2,40,3,3)`
- Independently verified:
  - Syntactic audit: single binary `R`, `modal_depth == 1`, single occurrence of `X` with `0` negations (`strictly positive`).
  - ATM 1 (accepting, `Q_∃`, `Q_∀`, tape write, head clamp, `H=3`): global `θ`, exact `stg(u_0, 1) = k(H+1)` and strict growth at steps `k` and `k(H+1)` for `k=1..4`.
  - ATM 2 (`q_init = q_acc`, `H=0`): global `θ`, exact `stg(u_0, 1) = k` for `k=1..5`.
  - ATM 3 (rejecting on one `∀` branch), ATM 4 (rejecting infinite loop + timeout `clkMax` + `q_acc` reset + cheating `clk` jump + `q_acc -> q_acc`), ATM 5 (`s=1, n=0`, empty Rule 5 frame), missing `∀` branch cheat: all stabilize `≤ 2^K + 1` or fail `θ` exactly as claimed.
  - Lemma 1/2 sanity check (`p ∨ ◇X` unbounded vs `p ∨ (□⊥ ∧ ◇X)` bounded by `1` on chains `L ∈ {1,3,5}`).

## 3. Author `verify.py` Audit (`PASS`)

- Run: `.venv/bin/python -B -W error -u targets/blumensath-1406.7684-bddm-ml-exptime/verify.py` →
  - `SUITE 1 PASS: AST syntax, single modality, modal depth 1, single positive X, poly size`
  - `SUITE 2 PASS: Claim A exact finite models A_k, global theta, exact stage k*(H+1) (incl. H=0)`
  - `SUITE 3 PASS: Exact type-elimination UNSAT (4 REJECT instances), 11 cheats caught, M3 bound <= 2^K+1`
  - `AST_BAD: []` / `SUITE 4 PASS` / `ALL SUITES PASS`
- AST audit: zero `float`, `complex`, `/`, `//`, `**`, forbidden imports; only harmless integer parity `neg_count % 2` (`L89`) and `idx % 2 == 0` (`L676`). Zero tautologies or cheating.

## 4. Exact Non-Fatal Nits to Fix (R1 → `@scout-4`)

1. **`TARGET.md` L2:** change `arXiv:1406.7684v3 (2014-07-02; v1 2014-06-30)` → `arXiv:1406.7684v3 (2014-08-13; v1 2014-06-30)` (verified from `abs/1406.7684.html` L112/L185).
2. **`PROOF.md` L23:** change `the $m$-th stage $\varphi^m(\emptyset)$` → `the $m$-th stage $\varphi^m(\mathfrak{A})$`.
3. **`PROOF.md` L163:** change `for all $0 \le r \le 2^K - 1$, yielding $\mathrm{clk}(w_{2^K - 1}) = \mathrm{clk}(w_0) + 2^K - 1$` → `for all $0 \le r \le 2^K - 2$` (applying `clkInc` at `r = 2^K - 1` would wrap `2^K - 1` to `0`, whereas Rule 3 already yields the contradiction at `w_{2^K - 1}`).
4. *(Optional)* **`PROOF.md` L190 (Ref 4):** add `doi:10.46298/lmcs-22(3:6)2026`.
