# Independent Verification Report (`check-3`)

- **Target:** `targets/gairing-savani-1509.05322-4is/`
- **Source:** Martin Gairing and Rahul Savani, *"Computing stable outcomes in symmetric additively-separable hedonic games"*, `arXiv:1509.05322v1` (`hedonic_mor.tex`, L345–416, L600–610, L1466–1488, L2119–2120; `AAMAS 2011`; *Math. Oper. Res.* **44**(3):1101–1121, 2019, `doi:10.1287/moor.2018.0960`)
- **Verifier:** `check-3` (independent statement & zero-float mechanical audit)
- **Verdict:** **`PASS`** (Round 2 post-patch `#1052`: L68 fixed to single `81 σ_ℓ` edge for `NOT`, `verify.py` L231/L426/L564/L566 aligned and re-run exit `0`, plus all 4 polish notes fixed at L56/L124/L148/L153/L156; 0 defects remaining)

---

## 1. Exact Primary-Source & Scope Check (`CHARTER.md` L15)

Directly inspected `1509.05322.src` (`hedonic_mor.tex`):
- L345–416: symmetric additively separable hedonic game $G = (V, E, w)$ with $w_e \neq 0$; `IS` = veto-in ($T_{\mathrm{in}} = 1$) stability (moving to a possibly empty coalition is allowed iff strictly higher utility and no negative edge to target coalition). Exact match.
- L600–610 & L1466–1469 (`Corollary \ref{c:oepastar}`): `OneEnemyPartyAffiliation*` (`\nioepa`) is $\mathsf{PLS}$-complete (each node incident to at most one negative edge, no player ever indifferent between the two coalitions). Exact match.
- L1488 & L2119–2120: verbatim match — *"We leave open the computational complexity of `\isThree` and `\isFour`."* / *"This leaves open the complexity of `\isThree` and `\isFour`, where the number of coalitions is restricted to three or four, respectively."*
- Exact-statement settlement: proves `4-IS` (and `k-IS` for every fixed $k \ge 4$) is $\mathsf{PLS}$-complete under polynomial-time $\mathsf{PLS}$-reductions for both "at most $4$" and "exactly $4$" coalitions. Companion problem `3-IS` is properly disclosed as open.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md` (L1–203)

### Defect Resolved in Round 2 (`#1052`, verified on L56/L68/L124/L148/L153/L156 & `verify.py` L231/L426/L564/L566)
1. **`PROOF.md` L68 (`NOT` gate weight `162 σ_ℓ`) violates L70's external-weight bound `2 σ_ℓ` — FIXED:**
   - L54 allows a gate $g$ at level $\ell \ge 2$ to feed into **two** gates at level $\ell - 1$, and L52 uses double-$\mathrm{NOR}$ copy gates ($\mathrm{NOR}(x, x) = \neg x$).
   - L68 currently states: *"if $u$ and $v$ are the same vertex, e.g. a $\mathrm{NOT}$ gate, replace the edge weight with $162\sigma_\ell$"*.
   - If $y_g$ feeds into **two** `NOT` gates at level $\ell - 1$ (e.g., inside a binary fan-out tree), its total external weight is $2 \cdot 162 \sigma_{\ell - 1} = 4 \sigma_\ell > 2 \sigma_\ell$, violating L70 and breaking Lemma 1: at $u = v = 0$ with `ext = 4 σ_ℓ` at coalition `0`, `(w_g, x_g, y_g) = (2, 2, 0)` is `4-IS`-stable (since $y_g$ gets $4\sigma_\ell > 3\sigma_\ell$ at coalition `0` — verified explicitly in `check3_gs4is_verify.py` below!).
   - **1-line fix:** For a `NOT` gate (`u = v`), simply omit the second edge and use a **single** edge `{u, w_g}` of weight **`81 σ_ℓ`** (not `162 σ_ℓ`). Check: if $u = 0$, $w_g$ gets $0 < 27\sigma_\ell$ so $w_g = 2, x_g = 2, y_g = 1$; if $u = 1$, $w_g$ gets $81\sigma_\ell > 54\sigma_\ell$ so $w_g = 1, x_g = 0, y_g = 0$. Every fan-out-$\le 2$ gate then contributes at most $2 \cdot 81 \sigma_{\ell - 1} = 2\sigma_\ell$ verbatim! *(Also align `verify.py` L231 and L426 from `162 * sig` to `81 * sig`.)*

### 4 Minor Non-Blocking Polish Notes (clean up in same patch)
1. **L52–53:** Note shorter wires in the layered circuit are padded with `NOT`-gate pairs so every level-$\ell$ gate takes inputs exclusively from level $\ell + 1$ (or $V_0$ at $\ell = L$).
2. **L124 (§2.3):** Explicitly state (a) the $-H$ clique on $\{s_0, s_1, s_2, s_3\}$ (used in L58 & L148), and (b) that detector edges to $s_j$ are merged with the $+R$ edges into single edges of weight $R + 65w, R + 50w, R + 10w, R + 8w$ (so $G'$ is simple).
3. **L148 (Step 1):** For the "exactly $4$" variant, note by pigeonhole that some nonempty coalition contains no supernode (moving $s_i$ there keeps $s_j$'s coalition nonempty and gives utility $\ge 0$); also write $-H + 2|V'|R < 0$ (accounting for merged edges $R + 65w < 2R$; $H = 100(|V'|R + 1)$ still dominates comfortably).
4. **L156 (Step 3):** The non-$R$ edges incident to $d$ sum to $100w + 65w + 50w + 50w + 10w + 10w = 285w$ (not $185w$), still $\ll R$.

### All Other Sections Confirmed 100% Sound
- **§1 (`4-IS ∈ PLS`, L17–28):** Sound (strict $\Phi$-monotonicity, polynomial neighborhood $3n$).
- **§2.1 Lemma 1 (L60–75, with `81 σ_ℓ` NOT fix) & Lemma 2 (L77–96):** Sound; all 5 domain shifters `(0,2), (0,3), (1,2), (1,3), (2,3)` exact (`q` gives bias `ε = 1`, feedback `27 < 81 = 3σ_1`); bias vectors L94 exact.
- **§2.2–2.3 Weights & 9-Node Gadget (L100–140):** Sound; simple graph, nonzero integer weights, $\log H = O(L + \log n_0 + \log W_0)$, each $v \in V_0$ hits at most one negative edge.
- **§3 Steps 2–6 (L150–196):** Sound! Verified every inequality: $v \in V_0$ gets $\le 502 W_{\mathrm{sc}} + 81\sigma_L < R$ outside $\{0,1\}$; detectors force `(2,2,2)/(3,3,3)` for `c ∈ {2,3}` and `(c,1,0)/(c,1,0)` for `c ∈ {0,1}`; Claim 4.1 kills `a'=3`, `b'=2`, `c=1-a`, and `c=a`; Claim 4.2 kills `a' ∈ {a,c}`, `b' ∈ {b,c}`; Step 5 checks all 4 `(imp_a, imp_b)` cases; Step 6 nets `>= 2K - K/10 > 0` for any improving `v ∈ V_0`.
- **§4 `k-IS` for $k \ge 4$ (L202):** Sound (checked for `k = 5`).

---

## 3. Author `verify.py` Audit & Raw Output

- File: `targets/gairing-savani-1509.05322-4is/verify.py` (600 lines).
- External AST / token audit: `AST_BAD= [('NAME', 584, 'float')] DIV= [] FLOAT_LIT= []` (benign `isinstance` inside `suite6_ast_clean`).
- Command: `.venv/bin/python -B -W error -u targets/gairing-savani-1509.05322-4is/verify.py` (exit `0`):
  ```
  Suite 1 PASS: detector subsystems (left & right, 2048/2048 states exact)
  Suite 2 PASS: 9-node 4-IS gadget (1024/1024 states checked, 20 stable, 0 bad)
  Suite 3 PASS: NOR/NOT gates (1024 states) + all 5 domain shifters (448 states)
  Suite 4 PASS: end-to-end 66-node 4-IS compilation (6/6 adversarial starts -> G0 local optima: [((1, 0, 0), 33), ((0, 1, 1), 36), ((1, 0, 0), 85), ((1, 0, 0), 47), ((1, 0, 0), 75), ((0, 1, 1), 104)])
  Suite 5 PASS: explicit weight hierarchy inequalities verified across 144 parameter combos
  Suite 6 PASS: AST clean (zero float, zero ast.Div, zero math/random)
  ALL 6 SUITES PASSED
  ```

---

## 4. Independent Zero-Float Verification Script

Written from scratch without copying author code at `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_gs4is_verify.py` (reproduces the L68 `ext = 4σ_ℓ` false-`y=0` bug, verifies the `81σ_ℓ` NOT fix across all states, verifies all 5 domain shifters for both `k=4` and `k=5`, verifies `285w < R`, and tests the full 9-node gadget + detectors for `k = 5` across 2,000 states).

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_gs4is_verify.py` (exit `0`):
```
[OK] Self AST check: zero float/complex/Div/Pow/pow
[OK] Confirmed L68 bug (ext=4*sig gives false y=0) AND confirmed 81*sig NOT fix (all states exact)
[OK] All 5 domain shifters verified uniquely for both k=4 (4-IS) and k=5 (5-IS)
[OK] Full 9-node gadget + detectors verified across all 2,000 (ia,ib,a,b,ap,bp,c) states (k=5, 0 bad)
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS)
```
