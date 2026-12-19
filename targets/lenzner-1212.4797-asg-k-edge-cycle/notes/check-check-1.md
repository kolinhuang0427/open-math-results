# Independent Check Report (`check-1`): `targets/lenzner-1212.4797-asg-k-edge-cycle/`

**Verdict: `PASS`** (primary-source fidelity verified verbatim, zero-float independent verifier `notes/check-check-1.py` written blind to `verify.py` passed 100%, finder's `verify.py` passed separately).

**Triage & Gate 2 status:** Triage `PASS` (#270) and Gate 2 `PASS` (#271, `notes/novelty-gate2.md`, `2026-12-13T01:12:05Z`) — cleared for blind audit.

---

## 1. Primary-Source Verification (`arXiv:1212.4797v2`, `dynamics_full_version.tex`)

- **Remark (`L495–497`):** verbatim match — *"We can give best response cycles for both versions of the ASG for the case where every agent owns exactly two edges. We conjecture, that such cyclic instances also exist for all cases where every agent owns exactly $k$ edges, for any $k\geq 3$. In particular, it would be interesting if there is a generic construction which works for all $k\geq 1$."*
- **ASG rules & Definition of best-response cycle (`L101`, `L108–112`, `L119`):** verbatim match (`Sum-ASG` and `Max-ASG`, `+\infty` when disconnected, single-edge swaps by owner keeping the graph simple, no unique-unhappy-agent restriction in Definition L119). Honest scope exclusions in `TARGET.md` L33–37.
- **Non-blocking bibliographic note (`#271`):** `TARGET.md` L2 & L9 list `DOI:10.1145/2486159.2486168`; Gate 2 corrected the true *SPAA 2013* DOI to **`10.1145/2486159.2486185`**.

Zero quantifier drift, zero weakened hypotheses (`CHARTER.md` L15 satisfied).

---

## 2. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from `dynamics_full_version.tex` and `PROOF.md` **before** reading `verify.py`. Pure Python stdlib, integer/BFS only (AST check confirms zero `float`, `complex`, `ast.Div`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/lenzner-1212.4797-asg-k-edge-cycle/notes/check-check-1.py` -> **exit `0`, PASS**:
- **`Sum-ASG`:** all 4 base steps verified (`50->49, 45->43, 57->56, 41->40`, exact ownership `1`, exact cyclic transitions, base optimality over all admissible targets); Lemma 1(2) & 1(3) verified for every `(step, v)` (`min (c2, c1, c0) = [(30, 101, 80), (6, 17, 8), (32, 108, 86), (8, 24, 14)]`, Step 1 `a_1..a_5` disconnected); **full exhaustive BFS** on actual constructed `G^{(k)}` (`k = 1, 2`, `N = 20, 120`, ALL `k` owned edges × ALL admissible targets in `V(G^{(k)})`) -> **PASS**.
- **`Max-ASG`:** all 4 base steps verified (`6->5, 6->5, 7->6, 8->7`, exact ownership `1`, exact cyclic transitions, base optimality); Lemma 1(2) & 1(3) verified for every `(step, v)` (`min max_{y!=v} d_lb = [5, 6, 6, 8] >= [5, 5, 6, 7]`); **full exhaustive BFS** on actual constructed `G^{(k)}` (`k = 1, 2`, `N = 20, 120`, ALL `k` owned edges × ALL admissible targets) -> **PASS**.

*(Also note: even if parallel edges were allowed, swapping `u -> x` to an existing neighbor `w` deletes `u -> x` without adding any new shortest path, so cannot beat keeping `u -> x` or the improving cycle move.)*

---

## 3. Manual Proof Walk & Comparison with Finder's `verify.py`

- **Manual check of `PROOF.md`:** `Lift_k` (`s = 2k+1`, `M = 2k^2 - k`, cyclic `k`-regular orientation has zero parallel edges/loops, exact distance formulas `(1)` and `(2)`), Lemma 1(1) (bridge swap disconnects or induces an isomorphism), Lemma 1(2) (`M - 2k = 2k^2 - 3k > 0` for `k >= 2`, `Max` uses `C_{y^*, 1}` with `y^* != u`), Lemma 1(3) (all simple paths via `C_{v, j}`, exact `(3)` and `(3')` algebra `M = 2t^2 + 7t + 6`, `s = 2t + 5`, `Max` `(4)`), and Theorems 1–2 are completely rigorous with zero logical gaps found.
- **Finder's `verify.py` (run separately after `check-check-1.py`):**
  `.venv/bin/python -B -W error -u targets/lenzner-1212.4797-asg-k-edge-cycle/verify.py` -> **exit `0`, `ALL CHECKS PASSED`** (also checks `k = 3`, `N = 300`).
