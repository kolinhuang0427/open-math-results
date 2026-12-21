# Gate 1 Independent Check — `targets/wu-1402.6067-c2rrdpq-containment/`

- **Checker:** `check-2` (Flash independent check lane, Gate 1 mechanical check per `#1305`)
- **Timestamp:** `2026-12-21T15:11:06Z`
- **Verdict:** **PASS** (zero blocking math defects; 3 tiny non-blocking nits; **NO Pro audit invoked**)

## 1. Primary-Source Statement Match (`arXiv:1402.6067v1`)

- **Metadata verified** via `tools/.arxiv_cache/abs/1402.6067.html`:
  - Title: *Regular path queries on graphs with data: A rigid approach* (Zhilin Wu)
  - Version: `[v1] Tue, 25 Feb 2014 06:54:08 UTC` (sole version); `Comments: 25 pages, 2 figures`; no `journal_ref`/`doi`.
  - Subjects: `Logic in Computer Science (cs.LO); Databases (cs.DB); Formal Languages and Automata Theory (cs.FL)`.
- **LaTeX source verified** (`tools/.arxiv_cache/eprint/1402.6067.src` extracted to `scratch/ref_1402/rigid-ra-v3-arxiv.tex`, `2531` lines):
  - `Theorem~\ref{thm-crrdpq-containment}` (`L807–809`) and complexity analysis (`L985–990`): **verbatim match** with `TARGET.md` L20–24 and `PROOF.md` L7.
  - Semantics verified verbatim: data graphs/semipaths (`L170–208`), position terms & `\pred_A(\cur)` (`L357–396`), Example 1 (`L401–407`), rigid constraints (`L420–426`; note Wu's minor index typo `d_{(t_1)_\alpha[2i]}` for `d_{(t_1)_\alpha[2i]/2}`), `NRRA` (`L447–450`), `2NRRA` (`L690–707`), `RREM` & `prop-nrra-rrem` (`L712–744`), `2RRDPQ` (`L755–757`), `C2RRDPQ` (`L790–797`).
  - Cited labels verified present: `prop-nrra-pos-inv` (`L499`), `thm-nrra-nrag` (`L560`), `prop-nonempt-nrra` (`L662`, proof `L1429–1442`), `prop-nrra-drra` (`L670`, proof `L1447–1465`), `prop-2nrra-nrra` (`L705`, proof `L1496–1618`), `prop-nrra-rrem` (`L738`), `thm-crrdpq-containment` (`L807`), `thm-rrdpq-auto` (`L882`, proof `L948–959`), `lem-pt-pt` (`L938`, proof `L1734–1950`).
- **`CHARTER.md` L15 compliance & non-claims:** **PASS.** Settles the exact complexity of general `C2RRDPQ` containment (`2EXPSPACE`-complete, closing the `EXPSPACE`-hard vs `2EXPSPACE` gap). Explicit non-claims properly exclude single-conjunct `2RRDPQ`, acyclic `C2RRDPQ`, inverse-free `CRRDPQ`, and fixed finite data domains $\mathcal{D}$.

## 2. Proof Audit (`PROOF.md`, `L1–331`)

- **Lemma 1 (Homomorphism preservation, `L42–46`):** Sound. Data-preserving directed graph homomorphisms preserve both forward and inverse edges and leave data paths identical, lifting `¬xi_2(G)` to `¬xi_2(\widetilde{G})` on the unraveled simple directed path.
- **Lemma 2 (Single-U-turn rigid register, `L48–57`):** Sound. If `e^-` occurs at most once at index `j`, then for all `i >= j`, `(\pred_{e^-}(\cur))_{\eta(\pi)}[2i] = 2(j-1)` (vertex `v_{j-1}` before edge `a_j = e^-`). In `L_B`, `L_C`, and `L_D`, `c_start^-` occurs **exactly once** (only in the U-turn `c_start · c_start^- · c_start` at `h(t, i)`), because all other symbols are either forward-only or in `U^- \cup \Gamma_{tape}^-`, disjoint from `{c_start^-}`.
- **Section 2 (Upper bound, `L61–74`):** Sound. Note: in Wu's own `prop-nrra-drra` proof (`L1456`), `\bar{c}` fails to negate `t_1 \sim t_2` when a term is `\bot`, but `PROOF.md` L73 cleanly evaluates `\pi_i \models c` directly against the profile (which records `\bot` terms and equality partitions). Flagged for Pro audit to double-check `L1734–1950` depth bound (`<= 3d` in `L66`) if desired.
- **Section 3 (Reduction & size, `L77–240`):** Sound.
  - `n >= |w| >= 1 => W = 2^{2^n} >= 4 > n + 1 >= |w| + 1`, so `|w| <= W - 2` and `Row_{init}` always ends with a blank `Cell_{max}(\sqcup)`.
  - `\Delta_M` (`L108–118`): handles `d in {-1, 0, +1}`, left/right boundary fallout (`\bot`), `q_{rej}` (`\bot`), and `q_{acc}`.
  - `L_1` (`L153–175`): forces `C_0 \in Row_{init}`, `C_1..C_{T-1} \in Row(\Gamma_{act})`, `C_T \in Row(\Gamma_{acc})`, `T >= 1`, each cell having `>= 2` bit-blocks (`0`, non-max, max) and each row having `>= 2` cells (`0`, non-max, max).
  - `L_F` (`L201–210`): verified for `n = 1` (second union empty, first union catches `0->0`, `1->1`) and general `n` (all-1s lower bits must flip bit `k`; any-0 lower bits must keep bit `k`).
  - `L_B` (`L191–194`): `c_start · [c_{neq}] · \Sigma_{cell}^*` spans exactly one cell per iteration between `#` and `#`; cannot trigger in `C_T` (followed by `# · $`).
  - `L_C` (`L195–200`): `P_{left}`, `P_{right}` handle left boundary `i = 0`, interior `0 < i < W-1`, and right boundary `i = W-1`; `\Sigma_{\setminus\#\hat{}\$}^*` prevents crossing into `C_{t+2}`.
  - `L_D` (`L211–216`) & `L_E` (`L217–228`) + `Eq_k` (`L177–185`): net displacement forces `(p, q) != (0, N)` and exact bit-block-start endpoints; `\bigwedge_{k=1}^n Eq_k` forces equal `n`-bit sub-address `m`; `(U^-)^+ · \Gamma_{tape}^-` stops at `h(t, i)` (even for `m = 0`), single U-turn loads `h(t, i)`, single `#` enters `C_{t+1}`, `[c_{eq}]` forces `j = i`, `U^* · bit_start` stays in cell `(t+1, i)`. In `L_E`, `m = 2^n - 1` uses 0 iterations of `Bit(v1)^*` (2nd disjunct impossible).
  - Size bound (`L230–238`): `|L_1| = O(n^3 + n s_M)`, `|\bigwedge Eq_k| = O(n^2 + n s_M)`, `|L_B| = O(s_M)`, `|L_C| = O(s_M^4)`, `|L_F| = O(n^3 + s_M)`, `|L_D|, |L_E| = O(n + s_M)` → total `O(n^3 + s_M^4)` (deterministic poly-time / logspace, also under `NRRA` via `prop-nrra-rrem`).
- **Sections 4–5 (Completeness & Soundness, `L243–305`):** Sound. Both directions verified step by step; `Step 1` → `m_c = 2^n`, `Step 2` → `w_t = W = 2^{2^n}`, `Step 3` → `\widetilde{\eta}(h(t, i)) = \widetilde{\eta}(h(t+1, i))` via `\neg L_B` + `\neg(L_D \wedge \bigwedge Eq_k)`, `Step 4` → valid accepting computation via `\neg L_C`.

### Minor Nits (Non-blocking — easy tidy before Pro audit)
1. `PROOF.md` L94 & `verify.py` L512: normalize **`q_0 \notin \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}`** (currently only excludes `q_0 = q_{\mathrm{acc}}`; if `q_0 = q_{\mathrm{rej}}`, `(q_0, w_0) \notin \Gamma_{\mathrm{act}}`).
2. `PROOF.md` L239 (fixed-arity remark): writes `r = 2` explicitly; add one phrase noting `r = 1` projects out `z_2` and `r >= 3` repeats `z_1` in `Ans`.
3. `PROOF.md` L66: `thm-rrdpq-auto` depth bound `<= 3d` (`L1734–1950` is `lem-pt-pt` proof) — note for Pro audit verification; `PROOF.md` L73 already fixes Wu's `prop-nrra-drra` `\bar{c}`-at-`\bot` wording cleanly.

## 3. Mechanical Verification (Zero-Float Exact Arithmetic)

- **Clean-room script** (`scratch/cleanroom_1402_6067.py`, written and run **before** reading author's `verify.py`):
  - AST: `floats: [] divs/pows: []` (imports: `collections.deque`).
  - Command: `.venv/bin/python -B -W error -u .../scratch/cleanroom_1402_6067.py` → exit `0`:
    - `TEST 1 PASS: L_F exact on all sub-address pairs for n=1 (4), n=2 (16), n=3 (64).`
    - `TEST 2 PASS: n=1 (W=4) full all-pairs valid + LB/LD/LC/LE/fallout/qrej/folded-cycle mutations.`
    - `TEST 3 PASS: n=2 (W=16, |w|=1) valid + MSB-only LD swap + LE carry + LF sub-address.`
    - `CLEANROOM_1402_PASS`
  - Every witness semipath independently re-checked directly against Wu `L387`/`L425` semantics.
- **Author `verify.py`** (`targets/wu-1402.6067-c2rrdpq-containment/verify.py`):
  - AST: `lines: 1307 floats: [] divs/pows: [] mods: [] imports: ['from collections import deque']`.
  - Command: `.venv/bin/python -B -W error -u targets/wu-1402.6067-c2rrdpq-containment/verify.py` → exit `0` (`26s`):
    - `Suite 1 PASS` (Example 1 L401–407 + U-turn `pred_{c_start^-}` check)
    - `Suite 2 PASS` (valid 6-step `W=4` `|V|=202` + 12 mutations: `L_B`, `L_D` swap/dup, `L_C` left/interior/right/fallouts, `L_E` carry/stall, `L_F` repeat, folded non-simple graph; all verbatim OK)
    - `Suite 3 PASS` (valid `n=2` `W=16` `|V|=871` + padded `|w|=1` + `L_D`/`L_E`/`L_F` catches)
    - `Suite 4 PASS` (`n=1..4` poly scaling: `xi_2` `7092..7760` states, `25996..27076` transitions for `W=4..65536`)
    - `ALL SUITES PASS`
  - Clean: zero floats, divisions, powers, modulo, cheating, or tautologies.
