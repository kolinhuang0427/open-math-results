# Gate 1 Independent Check — `check-2`

- **Target:** `targets/bailey-0803.2559-ucv-equality/`
- **Checked UTC:** `2026-12-22T20:34:02Z`
- **Round:** R1
- **Verdict:** **PASS** (primary source verbatim, `CHARTER.md` L15 compliant, proof airtight, clean-room exact check `PASS`, author `verify.py` exit `0` `VERIFY_AST_CLEAN` `PASS`)

## 1. Primary-Source Match, Novelty & `CHARTER.md` Compliance

Verified directly against extracted `tools/.arxiv_cache/eprint/0803.2559.src` (`mvq.tex`, `2487` lines):
- `§2` (`ll. 270–335`, non-empty universe, no constant symbols, existential closure), `§3` (`ll. 533–630`, equality-free unary conjunctive views over arbitrary relational vocabularies of any arity, closed under Boolean combinations & FO quantifiers, allowing 0-free-variable CQs as views), `§4 Theorem 4.1` (`th:fin_s`, `ll. 680–687`, bounded FMP & decidability; `Theorem 4.3` `th:timecomp` `ll. 698–701`, `2-NEXPTIME`), and `§8` (`ll. 2455–2463`, exact verbatim conjecture & example formula) all match `TARGET.md` and `PROOF.md`.
- `tools/isitsolved_watch.py query --no-fail`: `0803.2559`, `Deutsch`, `Vianu`, `UCV`, `unary conjunctive`, `conjunctive views` → `{}`; `Bailey`, `Nash`, `Segoufin` → unrelated only.
- `CHARTER.md` L15 / L48: full exact-statement settlement (`YES — DECIDABLE`, with FMP; unrestricted and finite satisfiability coincide). Non-claim for tight complexity bound transparently noted.

## 2. Mathematical Audit of `PROOF.md`

- **Lemma 1 (Monadic $\mathrm{FO}^=$ profile characterization):** $q$-round EF game maintains partial isomorphism using truncated counts $\min(q, c_S)$ (handles $q = \max(1, \mathrm{qr}(\Phi))$ and $\mathcal{V} = \varnothing$). Sound.
- **Lemma 2 (Amalgamation-Retraction $\mathbf{D} \to \mathbf{D}^{(q)}$):** $\rho : \mathbf{D}^{(q)} \to \mathbf{D}$ and $\iota_j : \mathbf{D} \to \mathbf{D}^{(q)}$ are homomorphisms preserving all equality-free unary CQs, so $\mathrm{type}_{\mathbf{D}^{(q)}}(u) = \mathrm{type}_{\mathbf{D}}(\rho(u))$ for all $u$; exact cardinalities preserved ($0$ on $\mathcal{Z}$, $\pi(S)$ on $\mathcal{F}$, $q \cdot c_S(\mathbf{D}) \ge q$ on $\mathcal{I}$), finiteness preserved. Handles $0$-ary symbols and $F = \varnothing$ / $L = \varnothing$. Sound.
- **Lemma 3 (Exact finite-set $F$-absorption into equality-free $\mathrm{UCV}$):** Bijection between $\sigma$-extensions on $F_0 \sqcup L$ ($L \neq \varnothing$) and $\widehat{\sigma}$-structures on $L$; exact case split over $\beta : \mathrm{vars}(V_i) \to \{0,\dots,K\}$; pure-$F_0$ evaluation; connected components over $Y_\beta = \beta^{-1}(0)$ yield valid equality-free unary views $U_{i,\beta,s}$ over $\widehat{\sigma}$ (handles omitted $U_{i,\beta,0}$ when $x$ does not appear in $\widehat{\gamma}_{i,\beta}$, empty $\widehat{\gamma}_{i,\beta}$, empty $\widehat{\mathcal{V}}$, and $K = 0$). Sound.
- **Step 4:** Finite enumeration over $\Pi(\Phi)$ and $\mathbf{D}_F$ reduces both unrestricted and finite $\mathrm{UCV}^=$ satisfiability to finitely many equality-free $\mathrm{UCV}$ satisfiability instances (`Theorem 4.1`). Sound.

*(Minor non-blocking notes: (1) `PROOF.md` L15 parenthetical remark on constant symbols — outside `0803.2559v1`'s vocabulary — would need to guess constant types in $\mathcal{F}\cup\mathcal{I}$ and keep $L$ unrestricted for $\mathcal{I}$-types; (2) `verify.py` L14–15 docstring describes cross-copy gluing while L417–424 checks a 2-vertex loop collapse.)*

## 3. Verification Runs

- **Clean-room script (written & run BEFORE reading `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_bailey_0803.py`
  - External AST check: `AST_CLEAN` (zero `Div`, `FloorDiv`, `Mod`, `Pow`, `float`, `complex`, `pow`).
  - Output: `CLEANROOM_BAILEY_0803_PASS lemma1_profiles=ok lemma2_q=1..3 lemma3_abs_F=[01,2,empty]=ok`
  - Independently checked Lemma 1 on Bailey–Dong–To's example & rank-3 exact-cardinality formula, Lemma 2 on binary+ternary+self-loop structure for `q=1..3`, and Lemma 3 on ternary/disconnected/self-loop views for `F=[0,1]`, `[2]`, and `[]` (`K=0`).
- **Author's `verify.py` (read & run AFTER clean-room):**
  - External AST check: `VERIFY_AST_CLEAN` (zero imports, zero `Div`, `FloorDiv`, `Mod`, `Pow`, `float`, `complex`, `pow`).
  - Run: `.venv/bin/python -B -W error -u targets/bailey-0803.2559-ucv-equality/verify.py` → exit `0`:
    - `PASS: lemma1(phi1,phi2,size_up_to_8), lemma2(q=2,3,4,ternary+loop+isolated,neg_collapse), lemma3(g2=16,g3=512,ternary_K2=60), loop_vs_2cycle=OK`
