# Independent Zero-Float Check (`check-4`): `cgmmp-1611.04159-spos-two-machines`

**Verdict: PASS** *(with 1 tiny non-blocking typo noted in `PROOF.md` L88)*  
**Checked at:** `2026-12-13T07:21Z`  
**Script:** `targets/cgmmp-1611.04159-spos-two-machines/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1611.04159v4` `main.tex` BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`, zero memoization).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1611.04159/main.tex`:
- **Conjecture (`main.tex` L902–906):** Exact verbatim match with `TARGET.md` L16–18 (*"For two machines, the SPoS is 1."*).
- **Model definitions (`main.tex` §1, §4 L888–906):** Exact match (2 unrelated machines, nonnegative processing times, sequential arrival permutation `sigma in S_n`, pure subgame-perfect equilibria minimizing own final machine load; identical machines are separate in §6 L1002).

## 2. Verification of the 5-Job Counterexample (`PROOF.md`)
Instance: `P = [(78, 65), (117, 107), (98, 86), (81, 66), (140, 128)]` (all strictly positive integers with `p_{1,j} > p_{2,j}` for all `j = 0..4`; sums `514` and `452`).
- **All `2^5 = 32` partitions:** Unique `OPT = 238` at `M_1 = {2, 4}`, `M_2 = {0, 1, 3}` (exact loads `(238, 238)`); second-best makespan is `257`.
- **All `5! = 120` permutations (unmemoized backward induction):** Visits all `120 * 31 = 3,720` internal decision nodes with **`ties = 0`** and **`min |c_1 - c_2| = 1`**. Hence every single node (on-path and off-path) has a strictly unique optimal pure action, refuting `SPoS = 1` simultaneously under every tie-breaking convention (and mixed SPE too).
- **Exact 9-class outcome table (`PROOF.md` L75–84):** Exact match (`40+30+6+14+6+14+4+4+2 = 120`, `min = 257`, `max = 299`).
- **All `120/120` rows of `notes/certificate-120-perms.md`:** Every choice string, load pair, makespan, and first strict deviation from OPT matches exactly.
- **Conclusion:** `SPoS >= 257/238 > 1` unconditionally.

### Tiny Non-Blocking Typo
- **`PROOF.md` L88 (parenthetical example):** Writes *"on `sigma = (0, 1, 4, 3, 2)`, player `J_0` strictly prefers `M_1` (`257 < 259`)"*. In fact, on `(0, 1, 4, 3, 2)`, `J_0` at pos 0 stays on `M_2` (`217 < 218`), and **`J_1` at pos 1** strictly prefers `M_1` (`257 < 258`, matching `notes/certificate-120-perms.md` L13!). (On `(0, 1, 2, 3, 4)`, `J_0` at pos 0 prefers `M_1` with `257 < 259`.) The other two L88 examples (`(2,0,3,1,4)` and `(0,3,4,2,1)`) are exact.

## 3. Verification Runs
1. **Independent zero-float unmemoized script:** `.venv/bin/python -B -W error -u targets/cgmmp-1611.04159-spos-two-machines/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`.
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/cgmmp-1611.04159-spos-two-machines/verify.py` → exit `0`, `ALL CHECKS PASSED`.
