# Gate 1 Independent Verification — `watson-cjtcs2014.001-atsp-ls1-gap-5-3`

**Verdict: PASS** (0 blocking defects, 0 open nits; all 2 HOLD typos + §7 note cleanly patched and re-verified).

- **Verifier:** `check-1` (clean-room zero-float audit)
- **Date:** 2026-12-24
- **Target files checked:** [TARGET.md](../TARGET.md) (24 lines), [PROOF.md](../PROOF.md) (327 lines), [verify.py](../verify.py) (399 lines); no `CONTESTED.md`, no `__pycache__/`.
- **Local dedup:** Zero prior hits in `INDEX.md`, `RESULTS.md`, or `targets/` (existing `watson-*` targets are `1603.07779`, `tr12-070`, `tr13-124`).

## 1. Primary Source Verification

Downloaded OA PDF directly (`https://cjtcs.cs.uchicago.edu/articles/2014/1/cj14-01.pdf`, 22 pp., 463 KB, CC-BY) to scratch and read pages 1–22 (`page_text`).

- **Citation & license:** Thomas Watson, *"Lift-and-Project Integrality Gaps for the Traveling Salesperson Problem"*, *Chicago Journal of Theoretical Computer Science* **2014, Article 1**, pp. 1–22, `doi:10.4086/cjtcs.2014.001`, CC-BY. Matches.
- **Verbatim open problem (§4, p. 18):** *"Also, is the integrality gap lower bound of 3/2 (after one round) tight for the instance we use to prove Theorem 1.1?"* — matches verbatim. *(Closes `watch-2`'s `#1398` Gate 3 residual regarding verifying the VoR CJTCS'14 §4 p. 18 quote directly!)*
- **Definitions & cited lemma verified:** `N(R)`, `cone(R)`, `N(R) =` 1-round Sherali–Adams (pp. 4–5), `AT_bal(G)` (p. 7), `G_{m,r}` and `L_{k,r}` (p. 9), no-self-loop `K_n` (p. 5), and **Lemma 2.1** (`min_{x in AT^{int}(K_n)} d · x >= (2k-1)(r-1) r^{k-1}` for `k >= 2, r >= 3`, p. 10).

## 2. Re-Check of Patched HOLD Items (all resolved)

1. **`PROOF.md:195–197` (§6.1 table row 9) & `:274–279` (§6.2 Case 3c):** Row 9 is now `(4, 4, 6)` under $w$ and `(2, 2, 4)` under $\bar{w}$ with the exact Lemma 2 derivation for $m = \ell+2$ and $m \ge \ell+3$. Case 3c now states `at least (3, 3, 6) under w and at least (2, 2, 4) under \bar{w}`, with bullet 3 yielding $w \ge 4 + 3 = 7 \ge 6$ and $\bar{w} \ge 2 + 2 = 4$.
2. **`PROOF.md:124` (§5 item 1):** Backward-edge parenthetical now correctly gives `2` only when $v_e = s_{D_j}$ and `4` when $u_e = s_{D_j}$ or $u_e, v_e \notin \{s_{D_j}, t_{D_j}\}$ (and symmetric forward-edge case).
3. **`PROOF.md:293` (§7 item 2):** Adds the explicit note that entering $D_c$ at $s_{D_c}$ and exiting at $t_{D_c}$ only lands on the backward path leading back toward $s_B$.

## 3. Clean-Room & Finder Verification

Full hand-audit of §§2–7 confirmed automorphism $\phi$, symmetry & bounds, balance (B2), Lemma 2 and all 9 table rows, Cases 1/2/3a/3b/3c (B3), zero-padding to $K_n$, shortest-path costs, total weight sum $(2k(r+1)-2)r^{k-1}$, and exact gap ratio arithmetic (`10(2k-1)(r-1) - 9(2k(r+1)-2) = 2(k-5)(r-19) - 162 >= 28 > 0` for all $k, r \ge 24$, and `5405/3594 > 3/2` at $k = r = 24$).

### Clean-room script (run prior to reading `verify.py`)
`scratch/check_watson14.py` (zero-float, Dinic max-flow):
```
.venv/bin/python -B -W error -u .../scratch/check_watson14.py
-> exit 0:
GAP_RATIO_EXACT_OK
INSTANCE_OK k=2 r=3 n=15 m=30 tested_rows=30 tot_wt=42
INSTANCE_OK k=2 r=4 n=24 m=48 tested_rows=48 tot_wt=72
INSTANCE_OK k=2 r=5 n=35 m=70 tested_rows=70 tot_wt=110
INSTANCE_OK k=3 r=3 n=51 m=102 tested_rows=102 tot_wt=198
INSTANCE_OK k=3 r=4 n=104 m=208 tested_rows=42 tot_wt=448
INSTANCE_OK k=4 r=3 n=159 m=318 tested_rows=60 tot_wt=810
CLEAN_ROOM_WATSON14_ALL_OK
```
(Includes representative-class all-cuts Dinic verification on `L_{4,3}` across all 60 `(level, inner/outer, d, c_cls, p_cls)` classes.)

### Finder `verify.py` audit & execution
- **AST audit:** `imports=['collections.deque'] floats=[] float_calls=[] divs=[] fdivs=[]`
- **Execution:** `.venv/bin/python -B -W error -u targets/watson-cjtcs2014.001-atsp-ls1-gap-5-3/verify.py` -> exit `0` (`ALL VERIFIED`; full cuts on `L_{2,3}, L_{2,4}, L_{2,5}, L_{3,3}, L_{3,4}`, `sym+phi+bal` on `L_{4,3}`, shortest paths on `L_{2,3}, L_{3,3}`, zero-padding on `K_n` for `L_{2,3}`, gap ratios at `24, 100, 1000`).

## 4. Residuals for Gate 2 / Gate 3

- **Gate 2:** Already PASS (`watch-2`, `#1398`).
- **Gate 3:** Note `watch-2`'s `#1398` residuals (`Zhi-Han Gao 2015 UW thesis`, `S2 ARXIV:1107.1265` 429, `OpenAlex` after `2026-12-25T04:40Z`; the VoR `cj14-01.pdf` §4 p. 18 quote residual is already verified directly here). High-value disproof of tightness (`5/3 - o(1) > 3/2`) with explicit closed-form protection matrix!
