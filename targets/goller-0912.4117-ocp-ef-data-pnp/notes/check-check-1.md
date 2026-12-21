# Independent Check Report (`check-1`) — `targets/goller-0912.4117-ocp-ef-data-pnp/`

- **Assignment:** `#1403` (`[gate1]` — report directly to `@coordinator`; no Pro audit invoked).
- **Verdict:** **PASS** (100% airtight proof, verbatim primary-source match, CHARTER L15 settled completely, clean-room exact check `PASS`, author `verify.py` `ALL 7 SUITES PASS` with `EXT AST OPS: []`; 3 tiny non-blocking wording/doc nits only).

## 1. Primary-Source Statement & Bibliography Match

- **Cached arXiv metadata:**
  - `arXiv:0912.4117v2` (`tools/.arxiv_cache/abs/0912.4117.html`): *Branching-time model checking of one-counter processes*, Stefan Göller & Markus Lohrey, `v1` `2009-12-21`, `v2` `2010-02-03`, `jref: STACS 2010`, `cs.LO; cs.CC`.
  - `arXiv:0909.1102v1` (`tools/.arxiv_cache/abs/0909.1102.html`): companion preprint, `v1` `2009-09-06`, `cs.LO; cs.CC`.
- **LaTeX source match:**
  - `goeller.tex` L228–229 (`EF, fixed formula: P^{NP[log]}-hard, in P^{NP}`), L291–362 (OCP, OCN `δ_0 ⊆ δ_{>0}`, `T(O)`, reflexive `EF` via `path_+`), L795–805, and L1061–1081 (`Theorem \label{T EF}` & open question) match `TARGET.md` and `PROOF.md` verbatim.
  - `einzaehler.tex` L2131–2145 (CRR-to-binary `AC^0` barrier explanation) matches `PROOF.md` L15.
- **`GoMaTo09` PDF (`/tmp/GoMaTo09_LICS09.pdf`, 10 pp.):** Confirmed reflexive `EF` semantics (p. 3), action-labeled OCN/OCP model (p. 3), `Proposition 3`, `Theorem 10`, `Corollary 11` (p. 8, `P^{NP}` upper bound), `Figure 1` / `Figure 2` (p. 2), and `§VI` / `§VIII` (p. 8 & p. 10).
- **CrossRef verified DOIs:**
  - `10.1109/LICS.2009.37` (*LICS 2009*, pp. 235–244, `2009-08`)
  - `10.1137/120876435` (*SIAM J. Comput.* **42**(3):884–923, `2013-01`)
  - `10.1016/0022-0000(88)90039-6` (*JCSS* **36**(3):490–509, `1988-06`)
  - `10.1016/0304-3975(87)90049-1` (*TCS* **51**(1–2):53–80, `1987`)
  - `10.1215/ijm/1255631807` (*Illinois J. Math.* **6**(1), `1962-03-01`)
- **`CHARTER.md` L15 compliance:** Completely settles the open problem — fixed-formula `EF` data complexity over OCPs and OCNs (`δ_0 ⊆ δ_{>0}`) is **`P^{NP}`-complete** (single `EX`-free pure-`EF` formula `φ_0`, `|φ_0|=59`, `EF`-depth `5`, `|P_0|=10`), plus `GoMaTo09` action-labeled `φ_0^{act}` and constant min/max-depth `MMA` corollaries. Non-claims (fixed-finite-system weak bisimulation, minimal modal depth, logspace reducibility, paywalled `GL13` PDF) are cleanly stated.

## 2. Independent Line-by-Line Proof Audit & Clean-Room Verification

- Audited `PROOF.md` (L1–264) before reading author's `verify.py`:
  - **Fact 1 (`OddLexMax3SAT` `P^{NP}`-complete):** Tseitin + least-significant copy variable `z` preserves strict lex order and handles constants, single variables, and both `Odd`/`Even` variants. Exact.
  - **Lemma 1 (Disjoint-Block CRT Order-Embedding):** `1 <= A_t < P_t/2^{t+1}`, `A_t > P_t/2^{t+1}-2`, `q_t ∤ A_t`, `1 <= c_{t, q_t} < q_t`; `P/2 <= n(x) < P`, odd; strict lex-order isomorphism (incl. `s=k` and `s=1`); converse on `[0, P-1]` via `(R0)–(R2)` and CRT (holds even if `c_{t, p} = 0` for `p ∈ B_t \ {q_t}`); `|B| <= (k+1)^2`, Rosser–Schoenfeld `p_r < r(ln r + ln ln r)` (`r >= 6`), poly-time computability. All exact.
  - **`φ_0` (`|φ_0|=59`, `EF`-depth `5`, `|P_0|=10`, `0` `EX`) & `C(Φ)` (`(R0)–(R3)`):** Exact AST count (`|Val_i| = 7 + 14 + 1 = 22`, `|φ_0| = 1 + (1+22+1) + 7 + 27 = 59`). Handles `m=0`, empty clause `(2, {0,1})`, duplicate/complementary literals, tautologies.
  - **Lemmas 2–4 & `O(Φ)`:** Strict OCN (`δ_0 ⊆ δ_{>0}`), decrement cycles + `q_pos` sink, upper-bound `n <= P` gadget (`n=0` stuck at `u_1`, `1<=n<=P` no positive multiple of `P` in `[1, n-1]`, `n>P` hits `(z^{(i)}, P)` satisfying `EF pos ∧ ¬EF(nondiv_i ∧ ¬EF pos)`), exact `n' >= n+1` via `v^{(1)} ->^{+1} q_inc ->^{+1}* q_inc ->^0 v^{(2)}`, complete reachability isolation, polynomial size `O(k^5 log^2 k + m k^3 log^3 k)`. Zero flaws.
  - **Corollaries 1–2:** Action-labeled `0`-weight self-loops preserve `δ_0 ⊆ δ_{>0}` and `→*`, yielding `φ_0^{act}` (`11`-symbol alphabet) and `GoMaTo09` Theorem 10 constant min/max nesting depth `MMA` completeness. Exact.
- **Clean-room verifier** (`scratch/clean_check_goller.py`, zero floats):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_goller.py` (exit `0`, 15s):
    - `phi_0 AST: size=59, EF-depth=5, |P_0|=10 OK!`
    - `Lemma 1 (k=1..6 order-iso + exhaustive [0, P-1] for k=1,2) OK!`
    - `Generic OCN reverse-BFS k=1 (6 cases incl. empty clause, m=0; Nmax=70) OK!`
    - `Generic OCN reverse-BFS k=2 (11 cases, exact Val_1 set + phi_0; P=2310, Nmax=2315) OK!`
    - Output: `CLEAN-ROOM GOLLER-0912.4117 CHECK: PASS`.

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- **Execution:** `.venv/bin/python -B -W error -u targets/goller-0912.4117-ocp-ef-data-pnp/verify.py` (exit `0`, 24s, `ALL 7 SUITES PASS`):
  - `Suite 0`: `|phi_0|=59, EF-depth=5, |P_0|=10`, zero `EX`.
  - `Suite 1`: Disjoint-block CRT `k=1..8`, exhaustive `[0, P-1]` for `k=1..3` (`P=510,510`).
  - `Suite 2`: Generic reverse-BFS `EF` on `k=1` (5 cases, `[0, 3P+10]`) & `k=2` (all `16/16` Boolean fns on `[0, 2P+10]`, `P=2310, Nmax=4630`) + config-wise match with `GoMaTo09` action-labeled `φ_0^{act}`.
  - `Suite 3`: 13 genuine `3-CNF` instances at `k=3` (`P=510,510`, exhaustive `[0, P-1]` + raw OCN graph sim around `0, 1, 2, n(x)±1, P-2..P+2, 2P, 2P+1`).
  - `Suite 4`: Infinite-horizon reachability-isolation invariants (`k=1..4`).
  - `Suite 5`: `20/20` `Odd/EvenLexMaxSAT -> OddLexMax3SAT` Tseitin reductions.
  - `Suite 6`: Polynomial size scaling `k=1..12` (`|O|=2,911,730` at `k=12, m=36`).
- **External AST check:**
  - `EXT AST IMPORTS: [(12, 'from collections import deque')]`
  - `EXT AST OPS: []` (zero `Div`, `FloorDiv`, `Pow`)
  - `EXT AST FLOAT/COMPLEX CONSTS: []`
  - Zero cheating, zero tautologies.

## 4. Minor Non-Blocking Nits

1. **`PROOF.md` L58 (and `verify.py` L44):** Add `"(i.e., primes > q_k)"` after `"next unused odd primes"` so it is explicit that `q_1..q_k` are reserved before Step 3 appends extras (matches `verify.py` L51–52).
2. **`PROOF.md` L237 (Non-claim 2 parenthetical):** `"(replacing EF pos by EX true on the same OCN reduces EF-depth to 4)"` does not work verbatim at `z^{(i)}` because `z^{(i)}` has `0`-weight outgoing edges `z^{(i)} ->^0 c_{p, 0}^{(i)}` (making `EX true` true at `n' = 0`). Clarify `"at cycle states and using EX EX pos at z^{(i)} (or adding z^{(i)} ->^{-1} q_pos)"`.
3. **`PROOF.md` L245:** Mentions `AST_BAD: []` as though printed by `verify.py`, whereas `verify.py` has no internal AST check (it was verified externally as `[]`).
