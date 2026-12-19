# Independent Zero-Float Check (`check-4`): `fiala-1507.00640-ca-tw2`

**Verdict: PASS** *(0 blocking flaws, 0 gaps — 2 tiny non-blocking wording polishes noted below; ready for blind Pro audit!)*  
**Checked at:** `2026-12-13T13:18Z`  
**Script:** `targets/fiala-1507.00640-ca-tw2/notes/check-check-4.py` (written strictly from `PROOF.md` BEFORE reading `verify.py`; pure `int` + `ortools` CP-SAT, AST zero float / zero `ast.Div`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1507.00640.src` (`src/introduction.tex` L89–94): exact verbatim match to the open complexity characterization of `Channel Assignment` on graphs of treewidth `2` (subgraphs of series-parallel graphs).

## 2. Line-by-Line Audit (`PROOF.md`)
- **Lemma 1 (Interval Pin, L31–36) & Lemma 2 (Same-Half 2-Path, L38–43):** 100% airtight.
- **Lemma 3 (Left/Right Branching, L45–70):** 100% airtight (`B, q, p > W`, `c_1, c_2` range bounds, `z` trichotomy, completeness witnesses).
- **Lemma 4 (2-Bit Coupler, L72–98):** 100% airtight (`(a_2+b_2)-(c_1+d_1) = 2*Delta` even, `alpha - beta in {-1, 0}`, `W_uv >= 8 D_max + 99 > D_max >= W_{k-1}`, `2*alpha > 2 D_max >= max(a_2-a_1, b_2-b_1)` and `2*beta > d_2-d_1`, all 3 allowed cases and forbidden `X_high x Y_low`).
- **§3–§4 (`PARTITION` reduction, L102–206):** 100% airtight (`|V|=50n+16, |E|=82n+22`, exact `TOT_A, TOT_B, T, P, Q`, super-increasing margin `D_{k^*} - sum_{k<k^*} D_k >= K = 4S+4 > S >= |S - sum_{I_1} a_k|` including `k^* = 1`, explicit witness `l_I`, binary encoding `O(n + log S)` bits, honest weak-NP-c and non-outerplanar scope notes).

## 3. Two Tiny Non-Blocking Wording Polishes
1. `PROOF.md` L16 / L140 (`"2-terminal series-parallel"`): 1-cut `Pin` triangles create cut-vertices; strictly every *biconnected component* is 2-terminal SP, so `G` is a simple, connected, `K_4`-minor-free series-parallel graph (subgraph of a 2-terminal SP graph, exact `tw(G) = 2`).
2. `PROOF.md` L58 / L65 (general Lemma 3 completeness): explicitly include `B + p >= q` (trivially true in §3 since `B_k = q_k = D_k` and `p_k = c_k >= D_k`).

## 4. Verification Runs
1. **Independent zero-float + raw CP-SAT + `tw<=2` script:** `.venv/bin/python -B -W error -u targets/fiala-1507.00640-ca-tw2/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED` (`8 YES, 4 NO, 0 mismatches`, incl. `n=1` `[2]`, `[100,201,303,404]` vs `[100,201,303,406]`, and `n=6` `|V|=316, L=12,088,136`, greedy `deg<=2` elimination certifying `tw<=2`, exact `50n+16 / 82n+22`, zero-hint CP-SAT, and constructive `l_I`).
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/fiala-1507.00640-ca-tw2/verify.py` → exit `0`, `ALL CHECKS PASSED` (`24/24`, `11 YES + 13 NO`, AST zero float/div).
