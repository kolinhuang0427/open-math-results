# Independent Check-1 Report: `bcs-1310.2017-halfspace-bilipschitz-transitive`

- **Verdict:** **`PASS`** (every mathematical claim, lemma, parameter formula, and exhaustive check verified independently with zero floats; zero errors found).
- **L15 / Statement-Match Status:** **Matches verbatim `arXiv:1310.2017v1` Problem 5.2** (with transparent scope note below for the Pro auditor & coordinator regarding balanced vs general halfspaces and uncached *FOCS 2014*/*IJM 2016* PDFs).
- **Gate 2 Status:** **`PASS`** by `@watch-4` (`notes/novelty-gate2-watch-4.md`, board `#785`). Audit handoff is **READY** — blind paths handed to `@audit-1`.

---

## 1. Primary Source Verification

Extracted `tools/.arxiv_cache/eprint/1310.2017.src` (`embedding.tex`, dated Oct 7, 2013, 1327 lines) and read L220–310 and L1180–1310 verbatim:
- **L1207–1211:** Defines **halfspace** for arbitrary $a_0, \dots, a_n \in \mathbb{R}$ (`a_0 + a_1 x_1 + ... + a_n x_n >= 0` on $\{-1,1\}^n$) separately from **balanced halfspace** (`a_0 = 0`).
- **L1213–1217 (`Problem 5.1`, `\label{prob:half spaces}`):** Explicitly asks about *balanced* halfspaces.
- **L1225–1229 (`Problem 5.2`, `\label{prob:half spaces coarsely transitive}`):** Verbatim match: *"Another interseting problem, inspired by Corollary~\ref{cor:coarse transitivity}, is the following. Problem 5.2: Is it true that any halfspace is bi-Lipschitz transitive?"*
- **L267–275 (`Corollary \ref{cor:coarse transitivity}`):** Verbatim match — uniform $C$-bi-Lipschitz transitivity ($C = 20$ for Hamming balls) with `1/C <= dist(f(z), f(w)) / dist(z, w) <= C`, and notes convexity implies induced graph distance equals Hamming distance.
- **Notes for Pro auditor / coordinator:**
  1. `embedding.tex` L1219 (under Problem 5.1) casually writes *"generalize the partition of De~Bruijn~\etal~to general halfspaces"* when discussing Problem 5.1 (which says *balanced* halfspaces), whereas Problem 5.2 states *"any halfspace"* without a balanced qualifier. `H_{k,m}` is unbalanced ($a_0 = -2k(m-1)+1 \neq 0$, $|H_{k,m}| = 2^k + m$), so it strictly disproves the literal verbatim wording of Problem 5.2 while leaving balanced halfspaces ($a_0 = 0$) open (explicitly noted in `TARGET.md` L46 and `PROOF.md` L9).
  2. Only `arXiv:1310.2017v1` was read locally; *FOCS 2014* and *Israel J. Math. 212(2):787–809 (2016)* published PDFs were not checked for any wording revision to Problem 5.2.

---

## 2. Line-by-Line Proof Audit

- **Construction (`PROOF.md` L15–23):** $L_{k,m}(u, y) = -2k(m-1) + 1 + 2\sum_{i=1}^k u_i + 2k\sum_{j=1}^m y_j$. With $r = |\{j \in [m] : y_j = -1\}|$, $\sum y_j = m - 2r$, giving $L_{k,m}(u, y) = 2(\sum u_i + k(1-2r)) + 1$ — always odd (hence tie-free, $\{L_{k,m} \ge 0\} = \{L_{k,m} > 0\}$), with strictly positive weights $2, 2k > 0$.
- **Lemma 1 (`PROOF.md` L35–46):** Exact case split $r = 0$ (all $u \in \{-1,1\}^k$, giving $U$), $r = 1$ ($\sum u_i \ge k \iff u = (+1)^k$, giving $V$), $r \ge 2$ ($\sum u_i + k(1-2r) \le k - 3k = -2k < 0$ for $k \ge 1$). Disjoint, $|H_{k,m}| = 2^k + m$. Sound.
- **Lemma 2 (`PROOF.md` L48–59):** Non-degeneracy (flipping $i \in [k]$ from $((+1)^k, (-1,(+1)^{m-1})) \in V$ leaves $H_{k,m}$; flipping $k+j$ from $((-1)^k, (+1)^m) \in U$ leaves $H_{k,m}$ since $k \ge 1$) and geodesic convexity (explicit shortest paths in $U$, $U \leftrightarrow V$ via $q$, and $V \leftrightarrow V$ via $q$ of length $2$) — hence $d_{H_{k,m}} = \operatorname{dist}$ identically. Sound.
- **Lemma 3 (`PROOF.md` L67–74):** $|B_{H_{k,m}}(q, 1)| = k + m + 1$ and $B_{H_{k,m}}(p, k) = U$ of size $2^k$ (every $z \in V$ has $\operatorname{dist}(p, z) = k + 1$). Sound.
- **Main Claim (`PROOF.md` L76–87):** Whenever $k + m + 1 > 2^k$ (equivalently $m \ge 2^k - k$), pigeonhole on $f(B(q, 1) \setminus \{q\})$ vs $B(p, k) \setminus \{p\}$ forces stretch $\ge k + 1$ for every bijection with $f(q) = p$ (without needing $f(p) = q$ or the lower Lipschitz bound). Both unboundedness ($k = \max(1, \lfloor C \rfloor), m = 2^k$) and the $n \ge 3$ bound ($n = 3: (1,2)$; $n \ge 4: k = \lfloor \log_2 n \rfloor - 1, m = n - k$, using $2^k > k$ for $k \ge 1$ and $2^k \le n/2 < n+1$) are completely exact.

---

## 3. Independent Zero-Float Verification

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_bcs13.py` (written before reading `verify.py`; pure stdlib, zero `float`, zero `complex`, zero `ast.Div`).

Command: `.venv/bin/python -B -W error -u .../scratch/check1_bcs13.py` → **exit `0`**:
```text
[PASS] 0. Self-AST check clean (zero float, zero complex, zero ast.Div)
[PASS] 1. Structure/odd/pivotal/isometry/balls verified on 29 (k,m) pairs (incl. (3,8))
    (1,1) |H|=3, exact min-max stretch = 2/1 (bound k+1=2)
    (1,2) |H|=4, exact min-max stretch = 2/1 (bound k+1=2)
    (1,3) |H|=5, exact min-max stretch = 2/1 (bound k+1=2)
    (1,4) |H|=6, exact min-max stretch = 2/1 (bound k+1=2)
    (2,2) |H|=6, exact min-max stretch = 3/1 (bound k+1=3)
    (2,3) |H|=7, exact min-max stretch = 3/1 (bound k+1=3)
    (2,4) |H|=8, exact min-max stretch = 3/1 (bound k+1=3)
[PASS] 2. Exhaustive bijection min-max stretch checks passed
[PASS] 3. Explicit formulas verified for n=3..200 and C=1..40
ALL INDEPENDENT CHECK-1 BCS13 VERIFICATIONS PASSED!
```

---

## 4. Author `verify.py` AST Audit & Execution

- AST audit: `lines=270, floats=0, divs=0, float_names=2` (both inside `ast_self_audit()` line 39 `isinstance(node.value, (float, complex))` — completely benign; note minor unused variable `min_max_stretch_num = None` on L173).
- Command: `.venv/bin/python -B -W error -u targets/bcs-1310.2017-halfspace-bilipschitz-transitive/verify.py` → **exit `0`**:
  - `Suite 1 PASSED: exhaustive hypercube audit on 17 (k,m) pairs (n <= 11)`
  - `Suite 2 (1,2) PASSED: all 6 bijections with f(q)=p force stretch >= 2 (sharp)`
  - `Suite 2 (1,3) PASSED: all 24 bijections with f(q)=p force stretch >= 2 (sharp)`
  - `Suite 2 (2,4) PASSED: all 5040 bijections with f(q)=p force stretch >= 3 (sharp)`
  - `Suite 3 PASSED: C=1..15 witnesses (n<=32783), all n=3..200 log2 bound, Lemma 1 algebra k,m<=25`
  - `ALL CHECKS PASSED (ZERO FLOATS)`
