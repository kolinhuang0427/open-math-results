# Gate 1 Independent Check — `herscovici-0905.3949-gnd-counterexample`

- **Checker:** `check-2` (Flash independent checker)
- **Timestamp:** `2026-12-22T02:37:56Z`
- **Verdict:** **`PASS` (R1 — core disproof, L15 scope, DOIs, clean-room, and `verify.py` are 100% SOUND; 1 tiny non-blocking section-number nit noted)**

## 1. Primary-Source Statement & DOI Check
- **Source fetched:** `tools/arxiv_fetch.py abs 0905.3949` + extracted `tools/.arxiv_cache/eprint/0905.3949v2.src` (single `.tex` file, 1,867 lines).
- **Metadata verified:** *t-Pebbling and Extensions*, D. S. Herscovici, B. D. Hester, G. H. Hurlbert, `arXiv:0905.3949v2` [math.CO] (`v1` `2009-05-25`, `v2` `2011-03-22`, `Comments: 29 pages`).
- **Verbatim quotes verified:**
  - Definitions (`L118–161`), `Proposition \ref{t pebbling cycles}` (`L293–301`), `Conjecture \ref{general diameter}` (`L1135–1141`), `G_{n,d}` construction (`L1146–1165`), `Conjecture \ref{pi(G) <= pi(Gnd)}` (`L1225–1232`): all exact verbatim matches with `TARGET.md`.
- **CHARTER.md L15 compliance:** **FULL MATCH.** `Conjecture \ref{pi(G) <= pi(Gnd)}` has no `"for all n > N"` qualifier (unlike `Conjecture \ref{general diameter}` at L1137) and follows `Proposition \ref{lb for pi(G)}` (`"for all n and d"`). Disproved for every `d >= 5` via `C_{2d+1}` (`n = 2d+1`, `diam = d`), starting at `C_11` (`43 > 42`) and `C_13` (`85 > 78`).
- **Note for Gate 2 / Pro audit:** As flagged in `TARGET.md` L75, confirm (if accessible) whether the paywalled 2013 *Graphs and Combinatorics* VoR (`10.1007/s00373-012-1152-4`) retained `Conjecture \ref{pi(G) <= pi(Gnd)}` unchanged and whether Postle 2014 / Gera et al. 2018 / citers noted `C_{2d+1}`.
- **DOIs verified via CrossRef (4/4 HTTP `200`):**
  - `10.1007/s00373-012-1152-4`: *Graphs and Combinatorics* **29**(4):955–975 (online `2012-03-24`, print `2013-07`). **OK.**
  - `10.1002/jgt.21736`: *Journal of Graph Theory* **75**(4):302–310 (online `2013-02-21`, print `2014-04`). **OK.**
  - `10.1016/0095-8956(92)90043-W`: *J. Combin. Theory Ser. B* **55**(2):244–252 (`1992-07`). **OK.**
  - `10.1007/978-3-319-97686-0_14`: *Problem Books in Mathematics*, pp. 177–281 (`2018-10-26`). **OK.**

## 2. Independent Proof Audit & Clean-Room Verification
- **Lemma 1 (Odd-cycle lower bound):** `D_0(d)=D_0(d+1)=a_d=⌊2^{d+1}/3⌋`. Truncating before the first move into `0`, all 6 move types inside `L ∪ R` satisfy `ΔΦ_1 ≤ 0, ΔΦ_2 ≤ 0` for `Φ_1 = 2W_L + W_R`, `Φ_2 = W_L + 2W_R`. Initial `Φ_1 = Φ_2 = 3a_d ≤ 2^{d+1}-1`, while `D^*(1) ≥ 2 ⇒ Φ_1 ≥ 2^{d+1}` and `D^*(2d) ≥ 2 ⇒ Φ_2 ≥ 2^{d+1}`. `2a_d + 1 = (2^{d+2}-(-1)^d)/3` verified for both parities. **Airtight.**
- **Lemmas 2–3 (Single-leg & path-prefix delivery):** Exact potentials `W_P = Σ 2^{ℓ-i}D(u_i) + 2^ℓ d_0` and `W_A = Σ 2^i D(u_i) + 2^a d_a`, termination variants strictly decreasing, tight bounds `⌊s/2^ℓ⌋`, `2^a - 1`, `2^{m-a} - 1`. **Airtight.**
- **Proposition 4 (Exact `π(G_{2d+1, d})`):**
  - Even `d = 2m` (`n = 4m+1`): `⌊4m/m⌋ = 4`, rem `0` (4 length-`m` legs from `v`). Floored effective-supply invariant `E(D)` checks all 6 move types (incl. `v → u_{j,1}`: `-2 + ≤1 ≤ -1`), `E(D_0) = 2^m - 1 < 2^m`. Upper bound via Lemma 2/3 checks `a = 0`, `a = m`, `1 ≤ a ≤ m-1` for all `m ≥ 1`. **Airtight.**
  - Odd `d = 2m+1` (`n = 4m+3`): `⌊(4m+3)/(m+1)⌋ = 3`, rem `m` (`K_3` w/ 2 legs on `h_0`, 1 on `h_1`, 1 on `h_2`). Invariant `E(D) = W_2 + ⌊F_0/2⌋ + ⌊F_1/2⌋` checks all 7 move types (incl. `h_0 ↔ h_1`: `-1 + ≤1 ≤ 0`, `h_2 → h_i`: `-2 + ≤1 ≤ -1`, `h_i → L`: `ΔF_i ≤ -1`), `E(D_0) = 2^m - 1 < 2^m` (incl. `m = 1`). Upper-bound Subcases 2a & 2b both yield identical `S_rest ≤ 2^{m+1}M^* + 5·2^m - 3`; `a = 0`, `a = m`, `1 ≤ a ≤ m-1` hold for all `m ≥ 1`. **Airtight.**
- **Theorem 1 (Main disproof):** Factorizations `(2^m - 1)(2^m - 5)/3 > 0` (`m ≥ 3`, `d = 2m ≥ 6`) and `(2^m - 1)(2^{m+1} - 7)/3 > 0` (`m ≥ 2`, `d = 2m+1 ≥ 5`) verified exact; asymptotic `(1/3)2^d - Θ(2^{d/2}) → +∞`; small-`d` table `d = 2..10` exact. **Airtight.**
- **Clean-room script** (written & run *before* reading `verify.py`):
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_herscovici_0905.py` (self-AST-checked: zero float/complex/div/floordiv/pow/mod).
  - Run: `.venv/bin/python -B -W error -u .../cleanroom_herscovici_0905.py` → exit `0`:
    `CLEANROOM_HERSCOVICI_0905_PASS diams=2..15 inv_even=1..8 inv_odd=1..8 G52_all6=210 gaps=2..100`
  - Verified exact graph diameters `C_{2d+1}` and `G_{2d+1,d}` for `d = 2..15`; move-by-move `Φ_1, Φ_2` on all edges `d = 1..17`; worst-case-remainder `E_even`/`E_odd` on all edges `m = 1..8`; unpruned pebbling BFS confirming `C_5` (4), `C_7` (10), `G_{5,2}` (5 unsolvable + **all 210 size-6 distributions solvable**), `G_{7,3}` (11 unsolvable); exact gap formulas `d = 2..100` and `d = 2..10` table.
- **Author `verify.py`:**
  - External AST audit: `EXTERNAL_AST_BAD: [('name', 'float', 486), ('name', 'complex', 486)]` (only inside `suite_5_ast_audit()`'s `isinstance` check; uses fixed-seed `random.Random(20261222)` and exact integer `//`, `%` only).
  - Run: `.venv/bin/python -B -W error -u targets/herscovici-0905.3949-gnd-counterexample/verify.py` → exit `0`, `AST_BAD: []`, `ALL SUITES PASS`.

## 3. Non-Blocking Minor Note
- `TARGET.md` L20 says `Section 3 (\label{general diameter} context), lines 1135–1232`. In `0905.3949v2` `main.tex`, L1228–1232 is in **Section 2.5** (`\section{$t$-Pebbling}` L213, `\subsection{Graphs of Larger Diameter}` `\label{GLD}` L1110; Section 3 is `\section{Extensions}` L1234).
