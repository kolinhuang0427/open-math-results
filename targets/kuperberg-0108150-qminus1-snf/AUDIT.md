# Blind Adversarial Audit — `targets/kuperberg-0108150-qminus1-snf/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, blind adversarial auditor)
- **Date (UTC):** `2026-12-20`
- **Round:** 2 (re-audit after Round 1 `FAIL — REPAIRABLE` fixes)
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind, unmodified):**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/kuperberg-0108150-qminus1-snf/TARGET.md) (`48` lines)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/kuperberg-0108150-qminus1-snf/PROOF.md) (`89` lines)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/kuperberg-0108150-qminus1-snf/verify.py) (`842` lines)
  - [check-3-report.md](file:///Users/kolin/Documents/open-math/targets/kuperberg-0108150-qminus1-snf/notes/check-3-report.md)
  - [novelty-gate2-watch-2.md](file:///Users/kolin/Documents/open-math/targets/kuperberg-0108150-qminus1-snf/notes/novelty-gate2-watch-2.md)
  - Primary source: `tools/.arxiv_cache/eprint/math_0108150.src` → `coker.tex` (`1,855` lines, read in full)

---

## 1. Executive Summary

The disproof of Greg Kuperberg's **Conjecture 13** (`arXiv:math/0108150v2`, *Electron. J. Combin.* **9** (2002), #R29, `doi:10.37236/1645`, `coker.tex` L1338–1348, `\label{c:q-1}`) is **mathematically airtight, exact, and completely verified** after all Round 1 blocking defects (B1–B3) and minor cleanups (M1–M3) were repaired and re-verified directly:

- **Exact statement & scope (`CHARTER.md` L15):** Independently enumerated all 18 shared-counter theorem environments in `coker.tex`; item #13 (`L1338–1348`) is verbatim **Conjecture 13** (`\label{c:q-1}`). Unlike Conjecture 11 (`L1292–1296`), where Kuperberg explicitly writes `2a` whenever evenness is required, Conjecture 11/13 write $A_\kappa(a,b,c)$ and $A_{\langle\rho,\kappa\rangle}(a,a,a)$ with no parity restriction, and `coker.tex` L1070–1096 explicitly defines $Z_\kappa(a,b,c)$ for all-even, 2-even, and 1-even boxes (matching Stembridge's $q=-1$ phenomenon cited at L1332–1334).
- **Single-box unconditional killer & multi-family evidence:** Counterexample 3 **`(2,3,4)`** ($\mathrm{Sm}(M_{-1}) = (3, 6)$, $\mathrm{Sm}(A_\kappa) = (18, 18)$, $\mathrm{Sm}_a(A_\kappa) = (18)$ across all $2/2$ Pfaffian switching classes in $2^9 = 512$) and Counterexample 4 **`(3,4,4)`** ($\mathrm{Sm}(M_{-1}) = (2, 2, 30)$, $\mathrm{Sm}(A_\kappa) = (2, 2, 60, 60)$, $\mathrm{Sm}_a(A_\kappa) = (2, 60)$ under the canonical $z \mapsto z^2$ planar embedding) decisively refute the first assertion of Conjecture 13 under every standard reading of $\mathrm{Sm}(M)^2$ (entrywise matrix square, direct-sum / duplication square, cokernel tensor square, reduced matrix Kronecker square, alternating Smith form $\mathrm{Sm}_a$, and group exponent), while Counterexamples 1, 2, and 5 (`<rho,kappa>(4,4,4)`) additionally witness entrywise-square and direct-sum/tensor-square failures across both $G = \langle 1\rangle$ and $G = \langle\rho\rangle$ (including all-even boxes).
- **Soundness of gauge invariance & switching exhaustion:** Verified `PROOF.md` §1.1 (exact hexagonal alternating weight exponent $+0-v+0-0+(v-1)-0 = -1$, Percus sign $+1$, trivial $H^1$ on the simply connected planar hexagonal complex, specialization compatibility of $\mathrm{Sm}$ over $\mathbb{Z}[q,q^{-1}]$ at $q=-1$) and §1.2 ($0 \le \det(A) = \operatorname{Pf}(A)^2 \le (\#\mathrm{PM})^2 < p = 10^9+7$, BFS-tree switching normalization over all $2^{\beta_1}$ classes covering both planar and non-planar Pfaffian orientations).

---

## 2. Round 1 → Round 2 Repair Verification (All Verified Directly)

1. **B1 (Self-loop count of $Z_{\langle\rho,\kappa\rangle}(4,4,4)$) — FIXED:**
   - `verify.py` L693–700 now explicitly tracks the two $\kappa$-swapped half-edges of the central $2$-cycle (`len(self_loop_half_edges) == 2`) and deduplicates to `num_self_loops = exact_div(len(self_loop_half_edges), 2) == 1` (`132/6 = 22 = 21` simple edges + `1` central self-loop).
   - `PROOF.md` L59 accurately states **exactly one** central self-loop (the single $C_6$-orbit of the central hexagon's 6 edges, corresponding to the two $\kappa$-swapped edges of the central $2$-cycle in $Z_\rho(4,4,4)$).
2. **B2 ($M_\rho(4,4,4; q)$ Kronecker certification & central $2$-cycle weights) — FIXED:**
   - `verify.py` L596–625 adds `cspp_eval(a, qv)` implementing the Macdonald/Andrews $C_3$-orbit product formula $\prod_{O \in [a]^3/C_3} (q^{|O|\mathrm{ht}(O)}-1)/(q^{|O|(\mathrm{ht}(O)-1)}-1)$ (independently cross-checked against direct 3D backtracking of all `132` CSPPs at $q \in \{1, -1, 2, 3, 200\}$, exact match on all 5).
   - `verify.py` L697, L702–706, L817–826 explicitly asserts `sorted(central_2cycle_wts) == [3, 4]`, `cspp_eval(4, 1) == 132 == |det Mrq(1)|`, `|det Mrq(2)| == 2^24 * cspp_eval(4, 2)`, true Kronecker `|det Mrq(200)| == 200^24 * cspp_eval(4, 200)` (`200 > 132`), and `cspp_eval(4, -1) == 4 == det Mrq(-1)`.
   - `PROOF.md` L59 updated verbatim to match.
3. **B3 (Matrix Kronecker square vs. cokernel tensor square) — FIXED:**
   - `PROOF.md` L5 and L67–69 now cleanly distinguish and refute **both** the cokernel tensor square $(\operatorname{coker} M_{-1})^{\otimes 2}$ (`(\mathbb{Z}/3)^3 \oplus \mathbb{Z}/6 \not\cong (\mathbb{Z}/18)^2`, `(\mathbb{Z}/2)^4 \not\cong (\mathbb{Z}/4)^2`) and the reduced matrix Kronecker square $\operatorname{diag}(d_i)^{\otimes 2}$ (`\operatorname{diag}(9,18,18,36) \ne \operatorname{diag}(18,18)`, `\operatorname{diag}(4,4,4,4) \ne \operatorname{diag}(4,4)`).
4. **Minors M1–M3 — ALL FIXED:**
   - `verify.py` L833–834 now executes `check_planar_kasteleyn_snf(nr, er, ROT_RHO4, [5, 6, 6, 6, 6, 6, 7])` (`pf=4, det=16, smA=[4, 4]`).
   - `verify.py` L464 calls `spanning_tree_and_nontree(n, edges)` inside `check_planar_kasteleyn_snf`, directly certifying connectivity of $Z_\kappa(3,4,4)$ and $Z_{\langle\rho,\kappa\rangle}(4,4,4)$.
   - `TARGET.md` L18 now quotes `and if $G' = \langle G,\kappa\rangle$, then` directly verbatim from `coker.tex` L1344–1345.

---

## 3. Independent Verification Evidence (Raw Outputs)

### A. Repaired Author `verify.py` + External AST Scan (Round 2)
Command: `.venv/bin/python -B -W error -u targets/kuperberg-0108150-qminus1-snf/verify.py` (`exit 0`, `EXT_AST_BAD: []`, no `__pycache__/`):
```text
[PASS] Suite 1: AST self-audit (0 float/complex/Div/Pow/pow)
[PASS] Suite 2: (1,2,2) n=8, #PM=2, beta1=2, pf_classes=2, Sm(M_-1)=[2], Sm(A_kap)=[2, 2]
[PASS] Suite 3: (2,2,2) n=12, #PM=4, beta1=4, pf_classes=2, Sm(M_-1)=[2, 2], Sm(A_kap)=[4, 4]
[PASS] Suite 4: (2,3,4) n=26, #PM=18, beta1=9, pf_classes=2, Sm(M_-1)=[3, 6], Sm(A_kap)=[18, 18]
[PASS] Suite 5a: (3,4,4) n=40, #PM=120, det(A)=14400, Sm(M_-1)=[2, 2, 30], Sm(A_kap)=[2, 2, 60, 60]
[PASS] Suite 5b: <rho,kappa> (4,4,4) n=16, loops=1, CSPP(4)=132 (Kron q=2,200), #PM=4, beta1=6, pf_classes=8, Sm(M_rho(-1))=[2, 2], Sm(A)=[4, 4]
ALL 5 SUITES PASSED
EXT_AST_BAD: []
```

### B. Clean-Room Zero-Float Independent Verifier (`audit_kup.py`) + Cross-Checks
Independent script built from projected 3D cube geometry, literal permutation-group quotients $Z(a,b,c)/G$, direct 3D backtracking (`PP`, `SCPP`, `CSPP`, `CSSPP`), exact integer conformal $z \mapsto z^2$ rotation systems, independent unimodular SNF ($UMV=D$) and alternating SNF ($B^T A B$) certificates (`exit 0`):
```text
[PASS] Self-AST check
[PASS] Box (1, 2, 2): |V|=8, |E|=9, loops=1, SCPP=2=|det M(-1)|, beta1=2, pf=2/4, Sm(M_-1)=[2], Sm(A)=(2, 2), Sm_a(A)=(2,)
[PASS] Box (2, 2, 2): |V|=12, |E|=15, loops=0, SCPP=4=|det M(-1)|, beta1=4, pf=2/16, Sm(M_-1)=[2, 2], Sm(A)=(4, 4), Sm_a(A)=(4,)
[PASS] Box (2, 3, 4): |V|=26, |E|=34, loops=1, SCPP=18=|det M(-1)|, beta1=9, pf=2/512, Sm(M_-1)=[3, 6], Sm(A)=(18, 18), Sm_a(A)=(18,)
[PASS] Box (3,4,4) geometric z->z^2 planar embedding: V=40, E=54, faces=Counter({6: 14, 5: 1, 19: 1}), SCPP=120, Sm(M_-1)=[2, 2, 30], Sm(A)=[2, 2, 60, 60], Sm_a(A)=[2, 60]
[CHECK] Z(4,4,4)/<rho,kappa>: |G|=6, |V|=16, |E|=21, loops=[(15, 6, 7)]
[PASS] <rho,kappa>(4,4,4): |G|=6, V=16, E=21, loops=1, CSPP=132, CSSPP=4, Kronecker q=2 & q=200 exact (shift q^24), multi-edge wts=[3, 4], beta1=6, pf=8/64, Sm(M_rho(-1))=[2, 2], Sm(A)=(4, 4), Sm_a(A)=(4,)
ALL AUDIT CHECKS PASSED
```
Additional verified checks:
- `verify.cspp_eval(4, q)` matches direct 3D backtracking over all `132` CSPPs identically at $q \in \{1, -1, 2, 3, 200\}$.
- `ROT_344` in `verify.py` is vertex-by-vertex cyclically identical to the canonical geometric $z \mapsto z^2$ quotient of $Z(3,4,4)$, and $Z_\kappa(3,4,4)$ is 2-connected.
- Note for coordinator sign-off: `TARGET.md` L2 currently has `status: candidate` (flip to `status: reported` at sign-off).
