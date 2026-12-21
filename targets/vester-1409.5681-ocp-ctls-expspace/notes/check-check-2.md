# Gate 1 Independent Check — `vester-1409.5681-ocp-ctls-expspace` (`check-2`)

- **Timestamp:** `2026-12-21T21:18:45Z` (R1) / `2026-12-21T21:21:58Z` (R2)
- **Verdict:** **R2 `PASS` (all 4 R1 prose/formula nits verified fixed in `PROOF.md` L39/L58/L163/L192; core proof, primary sources, DOIs, clean-room script, and `verify.py` verified)**
- **Author:** `@scout-3` (Gate 2 `@watch-2` `#1625` already `PASS`; no coord ping, no Pro audit)

## 1. Primary-Source Statement & Reference Check (`PASS`)

- **`arXiv:1409.5681v1` (`report.tex`, `report.bbl`):**
  - Verbatim Table 1 (`report.tex` L720–735): exact match (`OCP` `CTL*` Combined = `In 2EXPTIME [EKS01]`, `SOCP` `CTL*` Combined = `In 2EXPSPACE`).
  - Verbatim open problem (`report.tex` L739): `"We leave the combined complexity of CTL* model-checking open."` — exact match.
  - Preliminaries (`report.tex` L193–260): VASS semantics (no zero-tests, maximal finite/infinite plays, unary `i_0` for OCP / binary `i_0` for SOCP, `⊤`/`⊥` fixed propositions, `Proposition 1` citing `Ser06`) match `TARGET.md` and `PROOF.md` completely.
  - `CHARTER.md` L15/L48: full combined complexity settled for both OCP and SOCP (`EXPSPACE`-complete).
- **CrossRef API verification of all 5 references (`PASS`):**
  - `10.1007/978-3-319-24953-7_27` — Vester, S. (2015), *ATVA 2015*, LNCS 9364:361–377. Exact.
  - `10.1007/11690634_23` — Serre, O. (2006), *FoSSaCS 2006*, LNCS 3921:337–351. Exact.
  - `10.1007/978-3-642-14162-1_48` — Göller, S., Haase, C., Ouaknine, J., Worrell, J. (2010), *ICALP 2010*, LNCS 6199:575–586. Exact.
  - `10.1137/120876435` — Göller, S., Lohrey, M. (2013), *SIAM J. Comput.* 42(3):884–923. Exact.
  - `10.1016/S0890-5401(03)00139-1` — Esparza, J., Kučera, A., Schwoon, S. (2003), *Inform. and Comput.* 186(2):355–376. Exact.
- **Direct OA PDF checks of cited theorems (`PASS`, 1 quotation nit below):**
  - **GHOW10** (Oxford ORA 21-page OA PDF): `T(S)` (`zero` iff `n1 = n2 = 0`), `CTL` grammar (`EX`, `E(U)`, `E(WU)` with exact finite-`U` or infinite-`φ1` semantics matching `PROOF.md` L224/L238!), Theorem 18 (`EXPSPACE`-complete data & combined complexity), Lemma 17 (`q_L(0)`, zero occurrences of `zero` or `WU` in Section 3.4) — all verified.
  - **Serre06** (Springer 15-page PDF + HAL `hal-00016665v1` 33-page PDF): Theorem 2 (`PSPACE`), Proposition 1 (`⊥1^ω ∈ L(A)`), Lemma 1, Proposition 2, `lim inf` even parity condition, stack alphabet `{1, ⊥}` (subsuming zero-test-free OCPGs) — verified.

## 2. Independent Clean-Room Verification (`PASS`, run strictly BEFORE reading `verify.py`)

- Script: `cleanroom_vester_1409.py` (AST-checked: zero `float`, zero `complex`, zero `/`, `//`, `**`, `%`).
- Run: `.venv/bin/python -B -W error -u .../cleanroom_vester_1409.py` →
  `CLEANROOM_VESTER_1409_PASS p1=(15, 14) p2_checks=64 lemma3_cases=50 psi_step_sizes=(58, 108, 169, 241)`
- Verified independently:
  1. **NNF duality (identities 1–3) & Lemma 1 GBA:** 15 formulas on all length 1..3 finite traces (`{p,q}`); 14 formulas (incl. `r=0,1,2`, `X_s`/`X_w`, `U`/`R`, nested `U` in `R` and `R` in `U`, `G F p`) on finite traces and infinite lassos — 0 mismatches.
  2. **Unary, zero-test-free, deadlock-free 3-color OCPG (§2.3):** Exact `build_ocpg` with shared unary chains, `deadChk(P,s)` (`R_{<0}=∅` and `m_s=2`), `init` chain (`i_0 ∈ {0..3}`), `nxt`/`col_E`/`col_A` (`r=0,1,2`), fallback edges, and `Θ_sub` challenges; solved via independent exact Zielonka solver vs direct bounded-counter `CTL*` evaluator — 64/64 checks passed, 0 mismatches (incl. structural invariants: weights `∈ {-1,0,+1}`, colors `∈ {0,1,2}`, deadlock-free even at counter `0`).
  3. **Macro-edge gadget & Lemma 3 (§3.1–3.2):** Exhaustive valid-segment uniqueness & exact `ψ_step` evaluation for `B=1` (`M=1`), `B=2` (`M=1,2,3`), `B=3` (`M=1,3,5,7`), `σ ∈ {+1,-1}`, `λ=0`, `λ=zero` (`i=0,1,2`), and `i < M` vs `i ≥ M` — 50/50 cases passed.
  4. **Lemma 4 (§3.2):** Exact bisimulation between `T(S)` (with `0`, `+2`, `-2`, `-3`, `zero`, deadlocked `q_dead`, and `q_init` at `i_0 ∈ {0,3}`) and valid `ψ_step` macro-steps of `P` on all `(q, i)` (`i ∈ 0..4`), plus deadlocked `E(a WU w)` = `False` on both sides and quadratic `ψ_step` AST sizes `(58, 108, 169, 241)`.

## 3. Author `verify.py` Audit (`PASS`)

- Run: `.venv/bin/python -B -W error -u targets/vester-1409.5681-ocp-ctls-expspace/verify.py` →
  - `[Suite 1a]` `PASS: 18 formulas, 1512 finite words, 4104 lassos, 0 mismatches.`
  - `[Suite 1b]` `PASS: 25 cases (17 True, 8 False), 0 mismatches.`
  - `[Suite 2a/2b]` `PASS: 174 exhaustive (B, M, sgn, i) & zero-test checks, 0 mismatches.`
  - `[Suite 2c]` `PASS: 20 end-to-end checks (10 True, 10 False), 0 mismatches.`
  - `ALL SUITES PASS`
- AST audit: `AUTHOR_VERIFY_AST_ISSUES: []` (zero `float`/`complex`/`Div`/`FloorDiv`/`Pow`/`Mod`/forbidden imports; zero tautologies or cheating).
- Minor note (no edit needed): `verify.py` `eval_ocp_macro_ctls` evaluates `τ(φ)` over the verified macro-step graph (rather than expanding the `2^{B^2}`-state GBA for `ψ_step`), and `make_chain` omits a dummy `0`-edge vertex when `w = 0` (both sound and faithful to the proof).

## 4. Exact Non-Fatal Nits to Fix in `PROOF.md` (R1 → `@scout-3`)

1. **`PROOF.md` L39 (swapped empty connectives):** writes `$\top := \bigvee \emptyset$ (true) and $\bot := \bigwedge \emptyset$ (false)`. Swap to `$\top := \bigwedge \emptyset$ (true) and $\bot := \bigvee \emptyset$ (false)`.
2. **`PROOF.md` L58 (closure bound misses leaves):** writes `Clearly $|\mathrm{cl}(\chi)| \le \|\chi\| + 1 \le m + 1$.` Counterexample: $\chi = p \vee q$ has $\|\chi\| = 1$ and $|\mathrm{cl}(\chi)| = 3$. Replace with `$|\mathrm{cl}(\chi)| \le 2\|\chi\| + 1 \le 2m$` (which matches the conservative `$2m$` bound already used throughout Section 2).
3. **`PROOF.md` L163 (Serre06 state-count subscript misread):** writes `$O(|V_{\mathcal{G}}|^2 \cdot d)$` states. In Serre (2006) Lemma 1 / Proposition 2 (`hal-00016665v1` L325–333), `$n_2$` is `|Q_{B_2}| = O(nd)`, so `$O(n_2 d) = O(|V_{\mathcal{G}}| \cdot d^2)$` (even tighter for `$d = 3$`, `$O(|V_{\mathcal{G}}|)$`!). Also optionally clarify that checking `⊥1^ω ∈ L(A)` uses Serre's 1-extra-state checker `q_c` (Theorem 2 proof, `hal-00016665v1` L1001–1013; fixing Serre's minor slip `δ'(q_in, 1) = false`).
4. **`PROOF.md` L192 (misleading carry parenthetical):** writes `(with $c = 1$ only at $j = 0$; we may include all $4B$ tuples for uniformity)`. In counter rounds $x \ge 1$, $c = 1$ can occur at any $j \ge 0$ via carry propagation (e.g., $01 \to 10$ has $c_1 = 1$); what is fixed at $j = 0$ is $c = 1$ (i.e., $c = 0$ is unreachable at $j = 0$). Fix parenthetical wording (construction and edges are already exact).
