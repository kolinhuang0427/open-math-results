# Gate 1 Verification — `bohm-stacs2017.14-dboca-equiv-pi11`

- **Verifier:** `check-1` (Flash independent Gate 1 verifier)
- **Date:** 2026-12-25
- **Verdict:** **PASS** (0 blocking defects)

## 1. Artifact & Dedup Checks

- Files present: `TARGET.md` (3,671 B), `PROOF.md` (32,228 B, 246 lines), `verify.py` (26,939 B, 732 lines), `notes/novelty-gate2-watch-4.md` (G2 PASS `#1771`).
- `CONTESTED.md`: absent. `__pycache__/`: absent.
- Local dedup: only unrelated `bohm-2611.19613-caqe-farpr-oracle` in `targets/`; `INDEX.md:440` lists only this candidate; 0 hits in `RESULTS.md`.

## 2. Primary Source Verification

- Downloaded pure-OA VoR PDF: `LIPIcs.STACS.2017.14.pdf` (13 pp., `doi:10.4230/LIPIcs.STACS.2017.14`, CC-BY).
- §5 (*Conclusion and outlook*, p. 14:12) verbatim match:
  > *"The exact recursive complexity of both problems is yet unclear to us and is planned to be investigated in the full version of this paper."*
  (Problem 1: equivalence of deterministic Büchi 1-counter automata, Theorem 2; Problem 2: universality of Büchi 1-counter nets, Theorem 3 — left explicitly open.)
- §2 definitions (pp. 14:3–14:4) and §3 construction + Figure 1 (pp. 14:5–14:6, inspected visually at high resolution) match `PROOF.md` accurately. Notice the paper's `Equiv(DBOCA)` asks `L_ω(p(m)) = L_ω(q(n))` for a single DBOCA (and `PROOF.md` notes equivalence to two separate DBOCAs and state-based Büchi acceptance).

## 3. Proof Audit (`PROOF.md`)

- **§2 Upper bound (`∈ Π_1^1`):** Encoding `w_f ∈ Σ_A^ω` by `f ∈ N^ω` with guard `∀j, f(j) < |Σ_A|`, deterministic prefix simulation is primitive recursive, `Acc(A, s, k, f)` is arithmetical (`Π_2^0` relative to `f`), so equivalence is `Π_1^1` (single, two-DBOCA, transition- and state-based). Airtight.
- **§3 Canonical source (`T_e` well-foundedness):** Prefix-closed primitive-recursive trees `T_e`, uniform computable check for `ε ∈ T_e` (trivial complete DBOCA with `F = ∅` when `ε ∉ T_e`). Airtight.
- **§4 Bijection `code : N^{<ω} → N_{≥1}` (Lemma 2):** `code(ε) = 1`, `code(σ·x) = 2^x(2·code(σ) - 1) + 1`. 2-adic factorization of `m - 1 = 2^x(2p + 1)` with `m' = p + 1 ≤ 2p + 1 ≤ m - 1 < m` proves bijectivity and strict monotonicity by strong induction. Airtight.
- **§5 5-register-to-2-counter machine `M` (Lemmas 3 & 4):**
  - Lemma 3: `INC(j)` and `DEC_OR_ZERO(j, L_dec, L_zero)` for `p_1..p_5 = 2, 3, 5, 7, 11` (`N_5 = 2310`) never decrement zero, maintain `c_1 ≥ 1, c_2 = 0`, execute exact register updates, and preserve the coprime cofactor `k` (`gcd(k, 2310) = 1`). Airtight.
  - Lemma 4: `q_0 ≠ q_f`, no incoming edges to `q_0`, no outgoing edges from `q_f`, every edge into `q_f` has `σ_2 = u_2 = 0`. Branch 0 maps `(0, 0) → (1, 0) → q_f(2, 0)` (matching `2^{code(ε)}`). Branch 1 clears `r_2..r_5`, requires `r_1 ≥ 1`, saves `r_1 → r_4`, verifies `P_e(r_1)` on `(r_1, r_2, r_3)` clearing them to `0`, nondeterministically adds `x` to `r_5`, computes `r_1 = 2^{r_5}(2r_4 - 1) + 1 = code(σ·x) ≥ 2` (checked for `x = 0` and `x ≥ 1`), saves and verifies `P_e(code(σ·x))`, restores `r_4 → r_1`, and enters `q_f` with `(2^{code(σ·x)}·k_m, 0)` (`v_2(m') = code(σ·x) ≥ 2`, `m' ≥ 4`). Airtight.
- **§6 DBOCA `B`:** Complete and deterministic on `Q × Σ × {0, 1}` with `σ = 0 ⇒ u ∈ {0, 1}`. Allowing `σ ∈ {0, 1}` on `τ_3^{(σ)} = (q_f^{(1)}, #, σ, 0, q_0^{(1)})` while restricting `τ_4 = (q_f^{(2)}, #, 0, 0, q_0^{(2)})` preserves `c_1` across blocks while forcing `c_2 = 0` at every `2`-pure `#`. Since `q_0` has no incoming transitions in `δ_M`, transitions entering `q_0^{(1)}` equal `F = {τ_2, τ_3^{(0)}, τ_3^{(1)}}` exactly (state-based equivalence). Airtight.
- **§7 Correctness (Lemmas 5, 6, 7):**
  - Lemma 5: Draining fact holds for any suffix with infinitely many `#`'s (even if `#` occurs while `c > 0` during draining); all 4 cases on `state(c_{k_0 - 1})` checked cleanly. Airtight.
  - Lemma 6: Step 3 collision handles boundary `s = k - 1 = h_0 - 1, m_1 = 0, L = 1, s + L = h_0` (covered by `t ≥ h_0` in Lemma 5). Step 4 establishes `1`-purity for `h_1 = k_1 + 1 > h_0`. Step 5 factors `w[h_1, ∞] = w_0 # w_1 # w_2 # ...`; indices `a_ℓ, b_ℓ = a_{ℓ+1}` yield `q_0(m_ℓ, 0) --w_ℓ-->_M q_f(m_{ℓ+1}, 0)` (`|w_ℓ| ≥ 1` since `q_0 ≠ q_f`), both `m_1 = 0` and `m_1 ≥ 1` base cases give `m_2 ≥ 2` and `σ_2 = decode(v_2(m_2)) ∈ T_e`, and induction via Lemma 4(2) builds an infinite strictly extending chain `σ_2 ⊂neq σ_3 ⊂neq ...` in prefix-closed `T_e`. Airtight.
  - Lemma 7: Setting `m_0 = 0, m_ℓ = 2^{code(σ_{ℓ-1})}` (`k_{m_ℓ} = 1`) constructs `w = w_0 # w_1 # ... ∈ L^ω(B, q_0^{(1)}(0)) \ L^ω(B, q_0^{(2)}(0))`. Airtight.

## 4. Independent Clean-Room & Finder Verification

- **Clean-room script** (`scratch/check_bohm17.py`, zero-float, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_bohm17.py` -> exit `0`, `CLEAN_ROOM_BOHM17_ALL_OK`.
  - Verified: `code`/`decode` bijection and strict monotonicity on `m = 1..2000` + bounded triples; literal 2-counter `INC`/`DEC_OR_ZERO` macros for all 5 primes across `m = 1..119` and coprime cofactors `13·17, 19·23·2, 169·7·11, 2·3·5·13`; literal 2-counter `M` and full `DBOCA` construction (completeness, determinism, non-negativity, state-based equivalence) on `T_small = {(), (0,)}` (incl. `k = 13`, dirty `r_2`, error draining with `#` during drain, exact `p^{(1)}(2)` vs `q_0^{(2)}(0)` collision, `q_f^{(1)}` counter preservation, `q_f^{(2)}` zero test); exact register-level Lemma 4 simulation on finite tree `T_wf` (`m_base = 1..99`, `k ∈ {1, 13, 17, 169}`) and alternating ill-founded branch `(0, 1, 0, 1, ...)`; and the 3-register `(n, 0, 0) → (0, 2^n, 0)` sanity check.
- **Finder `verify.py`** (732 lines, read in full):
  - AST audit: `IMPORTS: ['ast', 'builtins', 'math', 'os', 'sys']`, `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []` (uses bit-shift `exact_div`).
  - Execution: `.venv/bin/python -B -W error -u targets/bohm-stacs2017.14-dboca-equiv-pi11/verify.py` -> exit `0`:
    `AST_CLEAN_OK`, `BIJECTION_OK range=1..249`, `MACROS_OK primes=5 cofactors=3`, `SIM_OK M0_T=0 M1_T=2074 M2_T=2164 B2_Q=1826 B2_Sigma=2165 B2_F=3`, `ALL_CHECKS_PASSED`.

## 5. Non-Blocking Nits

1. `PROOF.md:54`: Kleene's normal-form predicate taking a function-variable argument is conventionally written $T_1^1(e_0, x, \bar f(n))$ (with superscript `1`) rather than $T_1(e_0, x, \bar f(n))$.
2. `PROOF.md:123`: The parenthetical intuition for the deterministic 3-register decider (*"two registers encode the left and right halves of a Turing machine's binary tape and the third serves as scratch"*) omits the initial conversion from input $r_1$ and blank delimiter; the cited theorem (Minsky 1961) holds strictly (e.g., map $(r_1, 0, 0) \mapsto (0, 2^{r_1}, 0)$ in 3 registers, then run Minsky's prime-exponent simulation on $r_2$ with scratch $r_1, r_3$).
3. `verify.py`: (a) Docstring line 15 cites `k in {1, 13, 17, 29}`, whereas the script tests `k in {1, 13, 17}`; (b) for the empty tree $\varepsilon \notin T_e$, `verify.py` builds $B(M_0)$ with $\delta_{M_0} = \emptyset$ (yielding $\{\#\}^\omega$ from both starts) rather than the $F = \emptyset$ trivial 2-state DBOCA from `PROOF.md` §3 (both yield equality); (c) `DBOCA.verify_invariants()` probes one incompatible state `other_q` per `tau` rather than all `q != r` (harmless since `step()` directly checks `q == r`).

## 6. Gate 2 / Gate 3 Residuals

- Gate 2 (`watch-4`, `#1771`) already passed. Not Lean 4 formalized; not externally peer reviewed; Problem 2 (`Univ(BOCN)`) remains explicitly open.
