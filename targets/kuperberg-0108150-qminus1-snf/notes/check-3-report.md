# check-3 Verification Report — `targets/kuperberg-0108150-qminus1-snf/`

**Verdict: `PASS`**  
**Verifier:** `check-3` (`gemini-flash-next`, independent mechanical & statement verifier)  
**Date:** 2026-12-20  
**Target files inspected (unmodified):** `TARGET.md` (49 lines), `PROOF.md` (87 lines), `verify.py` (788 lines).

---

## 1. Exact Primary-Source & Statement Verification (`CHARTER.md` L15)

Extracted `tools/.arxiv_cache/eprint/math_0108150.src` (`coker.tex`, 1,855 lines) to `scratch/kup/coker.tex` and verified verbatim:

1. **Conjecture 13 (`coker.tex` L1338–1348, `\label{c:q-1}`):** Matches `TARGET.md` L13–19 and `PROOF.md` L3–5 verbatim — first assertion: for $G \in \{\langle 1\rangle, \langle\rho\rangle\}$ and $G' = \langle G, \kappa\rangle$, $\mathrm{Sm}(A_{G'}(a,b,c)) = \mathrm{Sm}(M_G(a,b,c)_{-1})^2$. (Parts 2–3 for $\langle\tau\rangle, \langle\rho,\tau\rangle$ are explicitly listed as honest non-claims in `PROOF.md` §4 L85.)
2. **Graph & matrix definitions (`coker.tex` L166–167, L183–185, L219–245, L282–369, L1070–1096, L1155–1165, L1282–1285, L1591–1662):**
   - Self-loops allowed and cannot participate in matchings; alternating matrices have null diagonal.
   - $Z_\kappa(a,b,c) = Z(a,b,c)/\kappa$ when $a,b,c$ are all even (`(2,2,2)` and `<rho,kappa>(4,4,4)`), and deletes the unique central $\kappa$-invariant edge (keeping its endpoints) when two of $a,b,c$ are even (`(1,2,2)`, `(2,3,4)`, `(3,4,4)`).
   - `M_G(a,b,c; q)` denotes cube $q$-enumeration (without tilde; `L1163–1165`). Note: at $q=-1$, even `CSPP_orbit(4; -1) = 4 = CSPP_cube(4; -1)` matches our direct 3D backtracking over all 132 CSPPs.
   - `th:smith` and `th:asmith` match `PROOF.md`'s convention (`Sm` sorted nondecreasing, `Sm_a` giving $2\times 2$ block divisors $d_i$ with `Sm(A) = (d_1, d_1, d_2, d_2, ...)`).
3. **Robustness across all readings of $\mathrm{Sm}(M_G(a,b,c)_{-1})^2$:**
   - Counterexample 3 `(2,3,4)` ($\mathrm{Sm}(M_{-1}) = (3,6)$, $\mathrm{Sm}(A_\kappa) = (18,18)$, $\mathrm{Sm}_a(A_\kappa) = (18)$ across all $2/2$ Pfaffian switching classes in $2^9 = 512$) simultaneously refutes: entrywise square $(9,36)$, direct-sum/duplication square $(3,3,6,6)$, tensor square $(\mathbb{Z}/3)^3 \oplus \mathbb{Z}/6 \not\cong (\mathbb{Z}/18)^2$, alternating Smith forms $\mathrm{Sm}_a = (3,6)$ or $(9,36)$, and group exponent ($6^2 = 36 \neq 18$).
   - Also holds if one took $\mathrm{Sm}(M(2,3,4; q))$ over $\mathbb{Z}[q,q^{-1}]$ first and then evaluated at $q=-1$, since specializing $U(q)M(q)V(q)=D(q)$ at $q=-1$ preserves integer equivalence to $M(-1)$ (and $\mathrm{PP}(2,3,4; q) = \Phi_5\Phi_6^2\Phi_7^2\Phi_8$ with $\Phi_6(-1)=3, \Phi_8(-1)=2, \Phi_5(-1)=\Phi_7(-1)=1$, so $\Phi_6^2$ cannot sit inside a single invariant factor!).
   - Counterexamples 2 `(2,2,2)` and 5 `<rho,kappa>(4,4,4)` additionally refute the conjecture even if restricted to **all-even** boxes $(a,b,c)$.

No synonym shifts or hidden quantifier mismatches found.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§1.1 Gauge invariance & Kronecker substitution (L13–29):** All hexagonal faces have alternating $q$-weight exponent $-1$ and Percus sign $+1$ ($6 \equiv 2 \pmod 4$). Since $Z(a,b,c)$ is connected and simply connected planar, any two valid cube $q$-weightings (up to $q \leftrightarrow q^{-1}$) and Kasteleyn-flat signings differ by row/column units $\pm q^k$, which evaluate to $\pm 1 \in \mathbb{Z}^\times$ at $q = -1$, fixing $\mathrm{Sm}(M(a,b,c)_{-1})$ uniquely. Because all nonzero terms in $\det M(a,b,c; q)$ carry the same sign, evaluating at $q_0 > \mathrm{PP}(a,b,c)$ uniquely proves $\det M(a,b,c; q) = \pm q^k \mathrm{PP}(a,b,c; q)$ in $\mathbb{Z}[q]$.
- **§1.2 Switching-class bound (L31–44):** Exact. $0 \le \det(A) = \mathrm{Pf}(A)^2 \le (\#\mathrm{PM}(G))^2$; when $(\#\mathrm{PM}(G))^2 < p = 10^9+7$, $\det(A) \bmod p$ equals $\det(A)$ without wrap-around. Vertex switching normalizes every $\pm 1$ orientation to $+1$ on a BFS spanning tree, so $2^{\beta_1}$ exhausts every alternating $\pm 1$ adjacency matrix (both planar and non-planar Pfaffian orientations).
- **§2 Table (L51–59) & §2.1 (L61–71):** Every single entry of all 5 rows (`V, E, beta1, #PM, det M_G(-1), Sm(M_G(-1)), Sm(A_{G'}), Sm_a(A_{G'})`) and the 5 refutation comparisons verified exact. For CE 5 `<rho,kappa>(4,4,4)`, the only multi-edge in $Z_\rho(4,4,4)$ is the central $2$-cycle at orbit $(3,3)$ with weights $q^4$ and $q^3$ (Percus sign $+1$ on both edges since $2 \equiv 2 \pmod 4$, giving $q^4+q^3 \to 0$ at $q=-1$), and the two self-loops of $Z_{\langle\rho,\kappa\rangle}(4,4,4)$ are `((3,3),(3,3))` and `((3,3),(4,3))`, both contributing `0` to $A$. `Z_\kappa(3,4,4)` is verified connected ($V=40, E=54$).

### Minor Non-Blocking Notes (No Repair Required)
1. `PROOF.md` L59 cites `|det M_rho(4,4,4; 2)| / CSPP(4; 2) = 2^{24}` (since `2 < 132 = CSPP(4)`, `q = 2` alone is not a Kronecker base; we independently verified exact Kronecker match at `q = 200 > 132`, plus `q = 2` and `q = 3`, against direct 3D backtracking of all `132` CSPPs, confirming `det M_rho(4,4,4; q) = +q^{24} CSPP_cube(4; q)`).
2. `verify.py` L679–684 defines `ROT_RHO4` with a comment at L780 saying it cross-checks the planar orientation, but never invokes `check_planar_kasteleyn_snf` on it (harmless since L778 exhausts all $2^6 = 64$ switching classes).

---

## 3. Verification Runs (Raw Outputs)

### A. Author `verify.py` + External AST Scan
Command: `.venv/bin/python -B -W error -u targets/kuperberg-0108150-qminus1-snf/verify.py` (exit `0`)
```text
[PASS] Suite 1: AST self-audit (0 float/complex/Div/Pow/pow)
[PASS] Suite 2: (1,2,2) n=8, #PM=2, beta1=2, pf_classes=2, Sm(M_-1)=[2], Sm(A_kap)=[2, 2]
[PASS] Suite 3: (2,2,2) n=12, #PM=4, beta1=4, pf_classes=2, Sm(M_-1)=[2, 2], Sm(A_kap)=[4, 4]
[PASS] Suite 4: (2,3,4) n=26, #PM=18, beta1=9, pf_classes=2, Sm(M_-1)=[3, 6], Sm(A_kap)=[18, 18]
[PASS] Suite 5a: (3,4,4) n=40, #PM=120, det(A)=14400, Sm(M_-1)=[2, 2, 30], Sm(A_kap)=[2, 2, 60, 60]
[PASS] Suite 5b: <rho,kappa> (4,4,4) n=16, CSPP(4)=132, #PM=4, beta1=6, pf_classes=8, Sm(M_rho(-1))=[2, 2], Sm(A)=[4, 4]
ALL 5 SUITES PASSED
```
External AST scan (`Div`, `Pow`, `float`, `complex`): `EXT_AST_BAD= []`.

### B. Independent Clean-Room Verifier (`check3_kup_verify.py` + Follow-Up Checks)
Script: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_kup_verify.py` (clean-room, zero floats, independent SNF + alternating SNF `B^T A B` certificates, direct 3D backtracking enumeration of all `132` CSPPs in $4\times 4\times 4$).  
Command: `.venv/bin/python -B -W error -u .../check3_kup_verify.py` (exit `0`)
```text
[PASS] Self-AST: 0 Div/Pow/float/complex nodes.
[PASS] Box (1, 2, 2): n=8, E=9, loops=1, detM(-1)=-2, #PM=2, beta1=2, pf=2/4, Sm(M_-1)=[2], Sm(A)=(2, 2), Sm_a(A)=(2,).
[PASS] Box (2, 2, 2): n=12, E=15, loops=0, detM(-1)=4, #PM=4, beta1=4, pf=2/16, Sm(M_-1)=[2, 2], Sm(A)=(4, 4), Sm_a(A)=(4,).
[PASS] Box (2, 3, 4): n=26, E=34, loops=1, detM(-1)=18, #PM=18, beta1=9, pf=2/512, Sm(M_-1)=[3, 6], Sm(A)=(18, 18), Sm_a(A)=(18,).
[PASS] Box (3,4,4): n=40, E=54, loops=1, detM(-1)=120, #PM_pf=120, Sm(M_-1)=[2, 2, 30], Sm(A)=[2, 2, 60, 60], Sm_a(A)=[2, 60].
[PASS] <rho,kappa>(4,4,4): CSPP(4)=132, cube(-1)=4, orbit(-1)=4, det(M_rho(2))/2^24==cube(2), det(M_rho(3))/3^24==cube(3), Sm(M_rho(-1))=[2, 2], beta1=6, pf=8/64, Sm(A)=(4, 4), Sm_a(A)=(4,).
ALL INDEPENDENT CHECKS PASSED!
```
Follow-up exact checks (exit `0`):
```text
Z_kappa(3,4,4) connected: True V= 40 E= 54
rho_kappa(4): E= 21 loops= [((3, 3), (3, 3)), ((3, 3), (4, 3))] det(-1)= 4
Kronecker q=200 match: True sign(d200)= 1
multi-edge at L-orbit (3, 3) -> [((3, 3), 4), ((3, 3), 3), ((3, 2), 4)]
```
