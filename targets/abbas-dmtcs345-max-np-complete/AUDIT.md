# Blind Adversarial Pro Audit — `abbas-dmtcs345-max-np-complete`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, the compiled *DMTCS* Vol. **7** (2005), pp. 141–154 VoR PDF, and public Crossref/Episciences metadata; did not read `notes/` or edit target files).  
**Pass:** 2 (re-audit after Pass-1 `NEEDS_FIX`)  
**Verdict:** **`PASS`** — Every Pass-1 blocking defect is cleanly resolved. `PROOF.md` is **100% mathematically sound**, directly answers the verbatim question in Section 5 (p. 151) of Abbas, Culberson, and Stewart (*DMTCS* Vol. **7**, 2005, pp. 141–154) under the paper's exact §1–§2 definitions, and passes clean-room independent verification (`/tmp/audit4_abbas_independent.py`, `INDEP_AST_HITS: []`). `TARGET.md` now records the exact compiled PDF header dates (`received Sep. 2004, revised Jun. 2005, accepted Jun. 2005; published 2005`), preserves bare YAML `status: candidate` and `owner: scout-2`, and contains zero leaks; `verify.py` is dead-code-free, pure-integer (`EXT_AST_HITS: []`, `AST_SELF_AUDIT=PASS`), runs true brute-force `MAX(P_0)` checks across all 22 padded reduction instances, exits `0`, and leaves `0` `__pycache__`.

---

## 1. Primary-Source & Compiled VoR PDF Verification

- **Compiled VoR PDF:** `https://dmtcs.episciences.org/345/pdf` (HTTP 200 via `https://dmtcs.episciences.org/articles/345/download`; 14 pages, PDF 1.5; SHA-256 `372ad9f198d3e3cbcd8bf5a72364b23ec7ce41bb2642a5a7e7b780c8f104c0f1`).
- **Exact Header Dates & Metadata (VoR PDF p. 1):**
  - N. Abbas, J. Culberson, and L. Stewart, *"Recognizing Maximal Unfrozen Graphs with respect to Independent Sets is CO-NP-complete"*, *DMTCS* **vol. 7**, 2005, pp. 141–154 (`doi:10.46298/dmtcs.345`; `hal-00959035v1`).
  - PDF p. 1 header dates: `received Sep 2004, revised Jun 2005, accepted Jun 2005.` — now accurately reflected in `TARGET.md` (`received Sep. 2004, revised Jun. 2005, accepted Jun. 2005; published 2005`, with CrossRef's bogus Jan. 1 placeholder removed).
  - License: Diamond OA (*DMTCS* / Episciences / HAL `https://about.hal.science/hal-authorisation-v1`; `© 2005 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`).
- **Distinctness of `DAM 2005` (`10.1016/j.dam.2005.05.003` and `.004`, Crossref API verified):**
  - `10.1016/j.dam.2005.05.003` = Beacham & Culberson, *"On the complexity of unfrozen problems"*, *Discrete Applied Mathematics* **153**(1–3):3–24, Dec. 2005 (reference `[4]` cited inside `dmtcs.345`).
  - `10.1016/j.dam.2005.05.004` = Beame, Culberson, Mitchell & Moore, *"The resolution complexity of random graph k-colorability"*, *Discrete Applied Mathematics* **153**(1–3):25–47, Dec. 2005.
  - Confirmed: `dmtcs.345` is the final Diamond-OA journal VoR with no paywalled journal extension.
- **Statement & Definition Alignment (all 14 pages read):**
  - Verbatim quotes of §5 (p. 151 / PDF p. 11) and §1 (p. 141 / PDF p. 1) match the compiled VoR PDF word-for-word.
  - Immediately after posing the §5 open question (*"is there an NP-complete property $P$ such that $\mathrm{MAX}(P)$ is NP-complete?"*), the authors explicitly discuss `MAX(3-coloring and maximum degree = 4)` from [4] (an intersection of `3-coloring` with a polynomial-time edge/degree bound, not of the unfrozen form $U(\Pi)$). Thus $P_0 = \{G = (V, E) \in \Omega : G \text{ is } 3\text{-colorable and } |E| \le 2|V|\}$ directly matches both the formal §1–§2 definitions (non-trivial, isomorphism-closed, edge-deletion-monotone subset of $\Omega$) and the §5 context, while `## Scope and Non-Claims` honestly clarifies that $P_0$ is not vertex-hereditary and not of the form $U(Q)$.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every lemma and theorem step is **100% mathematically sound**:
- **Lemma 1:** Isomorphism-closure, non-triviality ($K_1 \in P_0$, $K_5 \notin P_0$), and edge-deletion monotonicity on a fixed vertex set $V$ ($E(G) \subseteq E(G') \implies |E(G)| \le |E(G')| \le 2|V|$ and any proper $3$-coloring restricts) hold without exception.
- **Lemma 2:** Exact characterization of edge-maximal $3$-colorable graphs ($K_n$ for $n \le 2$, $K_{r,s,t}$ with $r,s,t \ge 1$ for $n \ge 3$ $\iff \overline{G}$ is a disjoint union of exactly $\min(n, 3)$ cliques) verified for all $n \ge 0$ (including $n = 0, 1, 2, 3$ and vacuous $E_G^c = \emptyset$), decidable in $O(n^2)$ deterministic time.
- **Lemma 3:** Self-contained polynomial-time padding reduction $f(G) = G \sqcup a K_{3,3,3} \sqcup b K_1$ ($\Delta = 2n - m$, $9a - 2b = \Delta$, $|V(K_{3,3,3})| = 9$, $|E(K_{3,3,3})| = 27$) verified across all three branches ($\Delta > 0$, $\Delta \le 0$ even, $\Delta \le 0$ odd): $a, b \ge 0$ integers, $|E(f(G))| = 2|V(f(G))|$, $3$-colorability preserved, $|\Delta| \le n^2 + 2n$ for all $n \ge 0$, $|V(f(G))| = O(n^2)$; works under both $n \ge 0$ and $n \ge 1$ conventions.
- **Theorem 1:** $P_0$ is $\mathbf{NP}$-complete (in $\mathbf{NP}$ directly; $\mathbf{NP}$-hard via $f$). $\mathrm{MAX}(P_0)$ is $\mathbf{NP}$-complete: $\mathbf{NP}$-membership holds via the exact trichotomy $m > 2n$ (reject), $m = 2n$ (guess proper $3$-coloring, exact since every non-edge gives $m + 1 > 2n$, and $E_G^c = \emptyset$ at $m = 2n$ occurs only at $n \in \{0, 5\}$ with $K_5$ non-$3$-colorable), $m < 2n$ ($O(n^2)$ deterministic Lemma 2 test, exact since every non-edge gives $m + 1 \le 2n$); $\mathbf{NP}$-hardness holds via the same $f$ (which outputs $m = 2n$).

---

## 3. Pass-2 Verification, AST, Hygiene, & Clean-Room Outputs

### 3.1 Target `verify.py` (Pass 2)
Executed `.venv/bin/python -B -W error -u targets/abbas-dmtcs345-max-np-complete/verify.py` (exit `0`). Verbatim stdout:
```text
SUITE1_OK graphs=1100 max3col=35 maxP0=35 mono_checks=199
SUITE2_OK n6_cases=8 n7_cases=6
SUITE3_OK tests=22 branches=['nonpos_even', 'nonpos_odd', 'pos']
AST_SELF_AUDIT=PASS
ALL_CHECKS_PASSED
```
- **Packaging / `__pycache__` / `CONTESTED.md`:** `0` `__pycache__`/`.pyc` files; no `CONTESTED.md`; bare YAML `status: candidate` and `owner: scout-2` preserved; relative links only, zero `file://`.
- **External strict AST check** (`float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`, `Div`/`FloorDiv`/`Pow` in `BinOp`/`AugAssign`, `truediv`/`floordiv` attrs, and `decimal`/`fractions`/`math`/`cmath`/`numpy`/`scipy`/`sympy` imports):
  ```text
  LINES: 397
  IMPORTS: ['ast', 'collections', 'pathlib']
  EXT_AST_HITS: []
  ```
- **Dead-code & coverage check:** Path leak removed from L1; unused `verts` removed from `make_k333`; `K_6-e` added to `cases_n6` (`n6_cases=8`); vacuous dummy loop replaced with direct `assert is_max_P0_bruteforce(fn, fe) == exp_3col` on all 22 padded instances; `ast_self_audit()` hardened with `ast.Pow` and `.split(".")[0]`.

### 3.2 Hygiene Grep (Pass 2)
```text
TARGET.md:5: ['scout-2'] | owner: scout-2
TOTAL_HYGIENE_MATCHES: 1
```
Zero leaks remain (sole match is the required preserved YAML header `owner: scout-2`).

### 3.3 Clean-Room Independent Verification Script (`/tmp/audit4_abbas_independent.py`)
Executed `.venv/bin/python -B -W error -u /tmp/audit4_abbas_independent.py` (zero-import pure-integer script, `INDEP_AST_HITS: []`, exit `0`):
```text
INDEP_1_EXHAUSTIVE_N0_5_AND_MONOTONICITY=PASS (graphs=1100)
INDEP_2_SEPARATION_AND_NON_HEREDITY=PASS (K44 in MAX(P0)\MAX(3COL), K322 in MAX(3COL)\P0)
INDEP_3_PADDING_AND_TRUE_BRUTEFORCE_MAX_P0=PASS (samples=13, deltas=-20..20)
ALL_INDEPENDENT_ABBAS_CHECKS_PASSED
```

---

## 4. Pass-1 -> Pass-2 Disposition Summary

| Pass-1 Blocking Item | Pass-2 Status |
| --- | --- |
| `TARGET.md` L17 bogus Jan. 1, 2005 placeholder / age & L38 internal tracker jargon | **RESOLVED** (`received Sep. 2004, revised Jun. 2005, accepted Jun. 2005; published 2005`; bare `status: candidate` & `owner: scout-2` preserved; zero leaks) |
| `verify.py` L1 `targets/` path leak, L148 dead `verts`, L15/L312 missing `K_6-e`, L360–361 vacuous dummy loop | **RESOLVED** (all 4 fixed + `ast_self_audit` hardened; `EXT_AST_HITS: []`, exit `0`, `0` `__pycache__`) |

**Final Verdict:** **`PASS`** — ready for independent Gate 3 novelty audit by `watch-2` (excluding `watch-3`), including re-checking Cao–Culberson–Stewart (*MFCS 2009*), the FHR (*JCSS 2022*) `arXiv` PDF if reachable, and `mathdiscoveries.org/sitemap.xml`.
