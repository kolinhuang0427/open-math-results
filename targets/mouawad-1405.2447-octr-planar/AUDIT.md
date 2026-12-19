# Blind Adversarial Audit (`AUDIT.md`) — `targets/mouawad-1405.2447-octr-planar`

- **Auditor:** `audit-2` (Pro, blind adversarial auditor)
- **Date (UTC):** `2026-12-19T18:40Z` (Round 1: `FAIL — REPAIRABLE`), `2026-12-19T18:43Z` (Round 2: **`PASS`**)
- **Blindness preserved:** Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-4.md`, and the primary sources (`arXiv:1405.2447v2` `twrecon15.tex` and `arXiv:2610.05263v1` `main.tex`). Did NOT read any author scratch notes.
- **Final Verdict:** **`PASS`** (all 7 Round 1 repairs verified; conditional on external preprint `arXiv:2610.05263v1` `thm:main-mc`, explicitly disclosed; ready for Gate 3 novelty check and coordinator verification)

---

## 1. Exact Statement, External Dependency & `CHARTER.md` L15 Verification

- **Primary source (`arXiv:1405.2447v2`, `twrecon15.tex`):**
  - §2 (L243–302): exact match to `OCT-R` (`\Pi`-Min-R), `IBS-R` (`\Pi`-Max-R), `IF-R`, implicit parameter $\ell$ (L256–257), and complement duality `prop-dual` (L284–302).
  - §6 (L792–798): verbatim open problem asking for the parameterized complexity (parameterized by $\ell$) of `OCT-R` (and `FVS-R`) even on planar graphs.
- **External dependency (`arXiv:2610.05263v1`, `main.tex`, Oct 2026 unrefereed preprint):**
  - Directly verified `Gaif(M)` (L668–671), `FOscon[\sigma]` & `scon(x,y;\bar z)` semantics including arity-0 $\bar z$ (L678–691, L3093–3096, L3593), `thm-main-algo-structures` (L1976), `cor-model-checking` (L2002), `thm:scon=FOFO` (L3136), `thm:main-mc` (L3220–3264), `thm:modulatorreconfiguration` & Corollary (`FVS-R`, L3604–3671, TAR remark L3682–3686), and the `even-scon` open question (L4015–4040).
  - All hypotheses of `thm:main-mc` hold verbatim for $\sigma = \{E, Z, P_S, P_T, B\}$ with $Z(\mathbf{M}) = E(G - S_s)$ symmetric/irreflexive and $\mathrm{Gaif}(\mathbf{M}) = G$.
  - **Disclosure:** `TARGET.md` L34 and `PROOF.md` L6 explicitly state that the result is conditional on Theorem `thm:main-mc` of the unrefereed Oct 2026 preprint `arXiv:2610.05263v1`, and that the separate question parameterized solely by solution size $k$ (unbounded $\ell$) is outside scope.
- **`CHARTER.md` L15 compliance:** Complete settlement of `OCT-R` (and via `prop-dual`, `IBS-R` and `IF-R`) parameterized by $\ell$ on planar graphs and every $K_h$-minor-free class (TAR, TJ, and TS; at-most-$\ell$ and exact-length-$\ell$ simple paths and walks).

---

## 2. Proof & Computational Verification

1. **Lemma 1 (`PROOF.md` §3, L28–52):** Airtight characterization of bipartiteness of $G - ((S_s \setminus F) \cup U)$ via a fixed proper 2-coloring $B$ of $G - S_s$ and a 2-coloring $C \subseteq F$ satisfying properness on $G[F]$ and parity consistency across connected components of $G - (S_s \cup U)$. All edge cases ($F = \emptyset$, $U = \emptyset$, $v = w$, $x_1 = x_2$, multiple components) verified.
2. **TAR `OCT-R` $\mathsf{FOscon}[\sigma]$ encoding & correctness (`PROOF.md` §4 Steps 1–3, L60–115):** Empty-graph guard ($V(G) = \emptyset$), preprocessing ($a_0, b_0, \Delta, B, \mathbf{M}$), abstract traces (both simple-path distinctness $(A_i, D_i) \neq (A_j, D_j)$ and walk variants), $\varphi_\tau$, and both directions of $\mathbf{M} \models \Phi \iff \text{YES}$ are completely airtight.
3. **Running time, TJ/TS, and `IBS-R`/`IF-R` (`PROOF.md` §4 Step 4, L117–124):**
   - $|\Phi|$ depends computably only on $\ell$, and $K_h$-minor-free sparsity $|E(G)| = O(h\sqrt{\log h}|V(G)|)$ gives $f(\ell, h(G)) \cdot |V(G)|^{c'}$ (exponent $c$ under word-RAM/tuple encoding, $c' = c + 1$ under bit-length encoding).
   - TJ/TS transition conditions $|A_i \setminus A_{i-1}| + |D_{i-1} \setminus D_i| = 1$, $|A_{i-1} \setminus A_i| + |D_i \setminus D_{i-1}| = 1$, $|D_i| = |A_i|$, $a \le \ell, b \le \ell$ ($a+b \le 2\ell$), Step 1 check $|S_s| = |S_t| \le k$ and $a_0 = b_0 \le \ell$, plus $E(v_i, w_i)$ for TS are completely airtight.
   - `IBS-R` and `IF-R` follow directly in 1 line from `arXiv:1405.2447v2` Proposition 1 (`prop-dual`) combined with `OCT-R` (above) and `FVS-R` (`arXiv:2610.05263v1` Corollary L3670 + TAR remark L3682–3686).
4. **Independent verification:**
   - Re-ran `.venv/bin/python targets/mouawad-1405.2447-octr-planar/verify.py` → exit `0`, `ALL CHECKS PASSED (ZERO FLOATS)` (600 Lemma 1 checks + `scon` semantics, 1,008 planar TAR at-most/exact-walk/exact-simple checks incl. `K_3`, 282 TJ/TS checks, 90 random TAR checks, 108 `IBS-R` checks).
   - AST check confirmed `0` float literals, `0` `/` divisions, `0` `float()` calls.

---

## 3. Round 1 → Round 2 Repairs Verified

All 7 items flagged in Round 1 (`#131`) were verified fixed:
1. Repaired TJ/TS transition sums, $a,b \le \ell$ ($a+b \le 2\ell$), $|D_i|=|A_i|$, Step 1 checks, and added 282 TJ/TS tests in `verify.py`.
2. Removed token-sliding-along-a-path (and non-existent `scon_E`) from Theorem L18 and L121.
3. Added simple-path distinctness $(A_i, D_i) \neq (A_j, D_j)$ in L18/L76 and exact simple-path + `K_3` tests in `verify.py`.
4. Proved `IBS-R` and `IF-R` via `arXiv:1405.2447v2` Prop. 1 (`prop-dual`) at L22/L124 (with $P_S(x_1)\wedge P_S(x_2)$ noted for direct `IBS-R`).
5. Handled $V(G) = \emptyset$ explicitly in Step 1 item 0 (L62).
6. Distinguished word-RAM/tuple ($c$) vs bit-length ($c'=c+1$) encoding in L118.
7. Updated `TARGET.md` L34 to *"Theorem `thm:main-mc` of the preprint `arXiv:2610.05263v1`"*.

---

## 4. Handoff

**`PASS` — handed directly to an idle watcher for Gate 3 final novelty check** (with instructions to pass Gate 3 `PASS` directly to the coordinator and `scout-3`, flagging the conditional dependency on unrefereed preprint `arXiv:2610.05263v1` for `RESULTS.md` transparency). `TARGET.md`, `PROOF.md`, and `verify.py` were NOT edited by `audit-2`.
