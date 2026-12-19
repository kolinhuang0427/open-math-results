# check-1 Report: `bfn-tr96-044-rooted-product-search`

**Verdict:** `PASS` (Gate 2 PASS #315; ready for blind Pro audit)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.eccc_cache/TR96-044.pdf` (ECCC TR96-044, rendered pp. 3 & 10 via `pdftoppm` and inspected visually).
- **Verbatim match:**
  - Definition 2.1 (`w(single node) = 0`, `w(T) = min_v max{w(v), w(T-v)} + 1`, p. 3): exact match with `PROOF.md` §2.
  - Claim 5.1 and Open Problem 3 (p. 10): exact word-for-word match with `TARGET.md` lines 21, 23 and `PROOF.md` lines 7, 11.
- **Scope check (`CHARTER.md` L15):** Complete disproof of additive $O(1)$ tightness of $w(P_1 \times P_2) \le w(P_1) + w(P_2)$, already on Cartesian products of rooted trees $T_k \times T_k$, with unbounded gap $w(T_k) + w(T_k) - w(T_k \times T_k) \ge k + 1 = \Omega(\sqrt{w(T_k)})$ for every $k \ge 1$ (holding identically whether queries are restricted to the current candidate set $S$ or allowed anywhere in the ambient poset). Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from TR96-044 pp. 3, 10 and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure Python `int`).
- Command: `.venv/bin/python -B -W error -u targets/bfn-tr96-044-rooted-product-search/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - 80 random rooted trees ($n = 2 \dots 9$) sanity-checking Def. 2.1 monotonicity and $+1$ root-extension bound.
  - Exact tree construction, partition-count, and Prop. 4 depth checks for $k = 1$ ($|T_1| = 21, w = 7, |T_1^2| = 441$, depth $= 12$, brute-force `brute_w_tree(T_1) == 7`), $k = 2$ ($|T_2| = 404, w = 13, |T_2^2| = 163{,}216$, depth $= 23$), and $k = 3$ ($|T_3| = 39{,}463, w = 21, |T_3^2| = 1{,}557{,}328{,}369$, depth $= 38$).
  - Concrete target-by-target simulation on all $441$ targets of $T_1 \times T_1$: asserts `q in S` at every internal node, exact singleton leaf `S == {target}`, and exact `max_depth == 12 == 7 + 7 - 2`.
  - Exact symbolic verification of Prop. 3 & Prop. 4 induction for $k = 1 \dots 15$ (gap $\ge 2 \dots 16$).

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/bfn-tr96-044-rooted-product-search/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).
