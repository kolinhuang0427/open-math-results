# Gate 1 Independent Check — `stiebe-0907.5136-spn-ch-matfin`

**Verdict: PASS** (zero blocking defects; 2 tiny non-blocking clarity notes)

## 1. Structural & Duplicate Checks
- Required files present: `TARGET.md` (39 lines), `PROOF.md` (147 lines), `verify.py` (321 lines), `notes/probe-scout-2-2026-12-23.md`.
- `CONTESTED.md`: absent.
- Local duplicates: none (`targets/*0907.5136*` matches only this directory; `grep -n "0907.5136" INDEX.md RESULTS.md` returned empty).

## 2. Primary Source Restatement Check
- Source extracted cleanly to scratch from `tools/.arxiv_cache/eprint/0907.5136.src` (`e20_stiebe.tex`; cache untouched).
- Checked verbatim:
  - `e20_stiebe.tex:117-155` (Petri nets, chains `\rho = t_1 p_1 \cdots p_{k-1} t_k`, `cf` Petri nets, `\beta, \gamma` bijections, `h`-Petri nets with `Q \cap P = \emptyset`, `\tau \equiv 0`, strong place capacity `\kappa : P \cup Q \to \nat` with `\kappa \ge 1`).
  - `e20_stiebe.tex:253-275` (weak vs strong capacity, `K`-copy trick for `CF_{cb} = CF_{cb}^1`).
  - `e20_stiebe.tex:507, 523, 526` (Theorem `lem:VfinInwPNch`, Corollary `lem:wPNx=sPNx`, and verbatim conjecture `\mathbf{sPN}^{[\lambda]}_{ch} = \mathbf{MAT}_{\mathrm{fin}}`).

## 3. Proof Audit & Non-Blocking Notes
- **Section 1 (Upper Inclusion):** Immediate from forgetting capacities on `Q` and Theorem `lem:VfinInwPNch` (`e20_stiebe.tex:507`).
- **Section 2 (Lower Inclusion, both non-erasing `\mathbf{sPN}_{ch}` and erasing `\mathbf{sPN}^\lambda_{ch}`):** Completely airtight!
  - Embedding the lock token inside one marked nonterminal (`\widehat{X}`, `L_{\gamma, j}`, `T_{\gamma, j}`) keeps every rule strictly non-erasing when `G` is non-erasing.
  - Strict rule distinctness (`\gamma : T \to R'` bijection), zero self-loops, pairwise disjoint directed chains `\rho_\gamma` partitioning `T`, and `Q \cap P = \emptyset` all hold (each `L_{\gamma, j'}` is consumed exactly once; each `T_{\gamma, j}` and `L_{\gamma, j}` is unique to `(\gamma, j)`).
  - Lock invariant (Idle / Active`(\gamma, s)` / Terminated) forces every successful run to `\tau \equiv 0` to be a concatenation of complete chains `\sigma_{\gamma_1} \cdots \sigma_{\gamma_t}` with only `\gamma_t` terminating.
  - Edge case `handoff(Z)` when `Z = A_j` (two copies of the same nonterminal `A_j` in the sentential form): `Z \to L_{\gamma, j}` consumes a plain copy of `Z` while `curr = L_{\gamma, j'} \to \alpha_j` consumes the marked copy (`j' < j`, distinct nonterminals), so there is zero conflict; explicitly verified in clean-room BFS below.
  - Edge case `j = \ell_i` with `handoff(Z)`: cleanly followed by `L_{\gamma, \ell_i} \to \widehat{Z}`, returning to Idle.
  - Capacity check: `\mu(p) \le K` on `V` and `\mu(p) \le 1` on `V' \setminus V` and `Q` at every intermediate marking (including the midpoint of `handoff(Z)` where `curr` and `L_{\gamma, j}` are distinct).
- **Section 3 (Corollary: uniform capacity `\kappa \equiv \mathbf{1}`):** Sound.
  - *Minor note 1 (`PROOF.md` L129):* worth clarifying in one clause that duplicate occurrences of the same `A \in V` in a RHS must pick distinct free copy indices in `\{1, \dots, K\}` (any collision is automatically blocked by strong capacity `1`, and free indices always exist in the completeness direction because the plain count of `A` is always `\le K`).
  - *Minor note 2 (`verify.py` coverage):* `verify.py` does not test the Corollary's `G''` expansion or an explicit `Z == A_j` benchmark (the latter is covered in our clean-room script below).

## 4. Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_stiebe09.py` (zero floats, no code copied from `verify.py`), run with `.venv/bin/python -B -W error -u` -> exit `0`:
- `PASS a^n b^n c^n (non-erasing, K=3, <=9): rules=364, |Q|=314, bfs=546, words=3`
- `PASS ww (non-erasing, K=2, <=6): rules=240, |Q|=197, bfs=656, words=14`
- `PASS a^n b^n (erasing sPN^lambda_ch, K=2, <=6): rules=132, |Q|=107, bfs=212, words=4`
- `PASS handoff with Z == A_j (S->XX, [X->a, X->b]): rules=72, |Q|=58, bfs=65, words=2`

## 5. Finder `verify.py` Audit & Run
- AST audit: `lines=321 floats=[] divs=[] imps=['from collections import Counter, deque', 'from itertools import product']`.
- Run: `.venv/bin/python -B -W error -u targets/stiebe-0907.5136-spn-ch-matfin/verify.py` -> exit `0`:
  - `PASS: a^n b^n c^n (non-erasing) | |chains|=50, |R'|=364, |Q|=314, reachable=730, max_q=1, |L<=12|=4`
  - `PASS: a^n b^n c^n d^n (non-erasing) | |chains|=106, |R'|=990, |Q|=884, reachable=1719, max_q=1, |L<=12|=3`
  - `PASS: ww over {a,b}+ (non-erasing) | |chains|=43, |R'|=240, |Q|=197, reachable=656, max_q=1, |L<=6|=14`
  - `PASS: a^n b^n c^n (erasing, n>=0) | |chains|=51, |R'|=366, |Q|=315, reachable=731, max_q=1, |L<=9|=4`
  - `ALL CHECKS PASSED`

## 6. Residuals
- Gate 2 already **PASS** (`#382`, `watch-3`; full OA PDF of `10.5772/50637` cleared; high-priority G3 residuals noted there: `Turaev 2010` PhD thesis, `Stiebe & Turaev 2010` *JALC*, `Selamat & Turaev 2010`).
